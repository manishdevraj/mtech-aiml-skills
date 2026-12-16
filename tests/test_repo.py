"""Repository verification suite for mtech-sem3-skills (Midterm closed-book focus)."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
REFERENCES_DIR = REPO_ROOT / "references"
SKILLS_DIR = REPO_ROOT / "skills"
CLAUDE_SKILLS_DIR = REPO_ROOT / ".claude" / "skills"
MANIFEST_PATH = REPO_ROOT / "config" / "sources_manifest.json"
OCR_REPORT_PATH = REPO_ROOT / "config" / "ocr_needed_report.md"
SEARCH_SCRIPT = REPO_ROOT / "scripts" / "search_notes.py"
DRY_RUNS_DIR = REPO_ROOT / "tests" / "dry_runs"

ALLOWED_SUBJECTS = {
    "conversational-ai",
    "llm-for-genai",
    "nlp-applications",
    "social-media-analytics",
}

EXPECTED_SKILLS = {
    "concept-tutor",
    "pyq-analyzer",
    "exam-drill",
    "viva-coach",
    "cheatsheet-builder",
    "study-plan-creator",
}

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
OCR_TABLE_ROW_RE = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|")
CITATION_FILE_RE = re.compile(r"\[([a-z0-9\-]+/(?:slides|companion_notes|past_papers)/[^\],\s]+\.md),\s*[^\]]+\]")
SECRET_PATTERNS = [
    re.compile(r"AIza[0-9A-Za-z\-_]{35}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]


def test_subject_allowlist() -> None:
    """Verify references/ contains ONLY the 4 allowlisted subject folders."""
    assert REFERENCES_DIR.is_dir(), "references/ directory is missing"
    subdirs = {p.name for p in REFERENCES_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")}
    assert subdirs == ALLOWED_SUBJECTS, (
        f"Unexpected folders in references/: {subdirs - ALLOWED_SUBJECTS}; "
        f"missing: {ALLOWED_SUBJECTS - subdirs}"
    )

    expected_buckets = {"slides", "companion_notes", "past_papers"}
    for subj in ALLOWED_SUBJECTS:
        buckets = {
            p.name for p in (REFERENCES_DIR / subj).iterdir()
            if p.is_dir() and not p.name.startswith(".")
        }
        assert buckets == expected_buckets, f"{subj} buckets mismatch: {buckets}"


def test_manifest_and_ocr_coverage() -> None:
    """Verify every non-duplicate manifest entry has a non-empty .md file and OCR report has zero unresolved rows."""
    assert MANIFEST_PATH.is_file(), "config/sources_manifest.json is missing"
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    ingested_by_origin: dict[str, Path] = {}
    for subj in ALLOWED_SUBJECTS:
        for bucket in ("slides", "companion_notes", "past_papers"):
            for md_file in (REFERENCES_DIR / subj / bucket).glob("*.md"):
                head = md_file.read_text(encoding="utf-8", errors="replace")[:1200]
                m = re.search(r'^original_file:\s*"?(.+?)"?\s*$', head, re.MULTILINE)
                if m:
                    ingested_by_origin[m.group(1).strip()] = md_file

    missing_or_empty: list[str] = []
    for entry in manifest.get("files", []):
        if entry["subject"] not in ALLOWED_SUBJECTS or entry.get("duplicate_of") is not None:
            continue
        orig = entry["relative_path"]
        md_path = ingested_by_origin.get(orig)
        if md_path is None:
            missing_or_empty.append(f"missing: {orig}")
            continue
        content = md_path.read_text(encoding="utf-8", errors="replace")
        body = FRONTMATTER_RE.sub("", content).strip()
        if len(body) < 20:
            missing_or_empty.append(f"empty: {orig} -> {md_path}")

    assert not missing_or_empty, f"Manifest coverage gaps: {missing_or_empty}"

    # Verify OCR report (if present) has zero unresolved rows
    if OCR_REPORT_PATH.is_file():
        unresolved: list[str] = []
        for line in OCR_REPORT_PATH.read_text(encoding="utf-8").splitlines():
            if OCR_TABLE_ROW_RE.match(line.strip()) and "[RESOLVED]" not in line:
                unresolved.append(line.strip())
        assert not unresolved, f"Unresolved OCR rows in {OCR_REPORT_PATH}: {unresolved}"


def _run_search(subject: str, source_type: str, query: str, top_k: int = 5) -> list[dict]:
    res = subprocess.run(
        [
            sys.executable,
            str(SEARCH_SCRIPT),
            "--subject",
            subject,
            "--source-type",
            source_type,
            "--query",
            query,
            "--top-k",
            str(top_k),
            "--format",
            "json",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(res.stdout)["results"]


def test_index_and_subject_indexes() -> None:
    """Verify syllabus-index.md & pyq-index.md for all 4 subjects and FTS5 search filters."""
    for subj in sorted(ALLOWED_SUBJECTS):
        for fname in ("syllabus-index.md", "pyq-index.md"):
            idx_file = REFERENCES_DIR / subj / fname
            assert idx_file.is_file(), f"Missing {idx_file}"
            assert len(idx_file.read_text(encoding="utf-8").strip()) > 100, f"{idx_file} looks empty"

    subject_queries = {
        "conversational-ai": "function calling",
        "llm-for-genai": "KV cache",
        "nlp-applications": "spell check",
        "social-media-analytics": "centrality",
    }
    citation_re = re.compile(r"^\[[^\[\]]+/.+\.md, .+\]$")

    for subj, query in subject_queries.items():
        hits = _run_search(subj, "all", query, top_k=5)
        assert len(hits) >= 1, f"No search hits for {subj} query '{query}'"
        for hit in hits:
            assert hit["subject"] == subj
            assert citation_re.match(hit["citation"]), f"Invalid citation format: {hit['citation']}"

    for stype, subj, q in [
        ("slides", "llm-for-genai", "attention"),
        ("companion_notes", "nlp-applications", "session"),
        ("past_papers", "nlp-applications", "noisy channel"),
    ]:
        hits = _run_search(subj, stype, q, top_k=5)
        assert len(hits) >= 1, f"No hits for source_type={stype} ({subj}: {q})"
        assert all(h["source_type"] == stype for h in hits), (
            f"Source type leak in filter '{stype}': {[h['source_type'] for h in hits]}"
        )


def test_six_skills_schema() -> None:
    """Verify all 6 SKILL.md files have valid YAML frontmatter, <150 lines, symlinks, and study-plan templates."""
    actual_skills = {
        p.name for p in SKILLS_DIR.iterdir()
        if p.is_dir() and not p.name.startswith(".")
    }
    assert actual_skills == EXPECTED_SKILLS, (
        f"Expected skills {EXPECTED_SKILLS}, found {actual_skills}"
    )

    for name in sorted(EXPECTED_SKILLS):
        skill_md = SKILLS_DIR / name / "SKILL.md"
        assert skill_md.is_file(), f"Missing {skill_md}"
        text = skill_md.read_text(encoding="utf-8")
        line_count = len(text.splitlines())
        assert line_count < 150, f"{skill_md} has {line_count} lines (must be < 150)"

        m = FRONTMATTER_RE.match(text)
        assert m is not None, f"{skill_md} missing YAML frontmatter"
        fm = yaml.safe_load(m.group(1))
        assert isinstance(fm, dict), f"{skill_md} YAML frontmatter is not a mapping"
        assert fm.get("name") == name, f"{skill_md} frontmatter name mismatch: {fm.get('name')}"
        assert isinstance(fm.get("description"), str) and len(fm["description"].strip()) >= 20, (
            f"{skill_md} frontmatter description is missing or too short"
        )

        symlink = CLAUDE_SKILLS_DIR / name
        assert symlink.is_symlink(), f"{symlink} is not a symlink"
        assert (symlink / "SKILL.md").resolve() == skill_md.resolve(), (
            f"{symlink} does not resolve to {skill_md}"
        )

    # Verify study-plan-creator/templates.md has both active closed-book Midterm & dormant open-book Endsem templates
    templates_md = SKILLS_DIR / "study-plan-creator" / "templates.md"
    assert templates_md.is_file(), "skills/study-plan-creator/templates.md is missing"
    tpl_text = templates_md.read_text(encoding="utf-8").lower()
    assert "closed-book" in tpl_text and "midterm" in tpl_text, "Midterm closed-book template missing"
    assert "open-book" in tpl_text and "endsem" in tpl_text, "Dormant Endsem open-book template missing"


def test_git_hygiene_and_secrets() -> None:
    """Verify .gitignore blocks sensitive/large paths and zero secrets exist in tracked files."""
    gitignore = REPO_ROOT / ".gitignore"
    assert gitignore.is_file(), ".gitignore is missing"
    content = gitignore.read_text(encoding="utf-8")
    for required_pattern in (
        "raw_sources/",
        "index/*.db",
        "index/vision_cache.json",
        ".env",
        "tests/dry_runs/",
    ):
        assert required_pattern in content, f"'{required_pattern}' not listed in .gitignore"

    for sample_path in (
        "raw_sources/dummy.pdf",
        "index/study_index.db",
        "index/vision_cache.json",
        ".env",
        "tests/dry_runs/midterm_llm_for_genai.md",
    ):
        res = subprocess.run(["git", "check-ignore", "-q", sample_path], cwd=str(REPO_ROOT))
        assert res.returncode == 0, f"git check-ignore did not ignore '{sample_path}'"

    # Scan all git-tracked files for leaked API keys or private keys
    tracked = subprocess.check_output(["git", "ls-files"], cwd=str(REPO_ROOT), text=True).splitlines()
    leaks: list[str] = []
    for rel in tracked:
        if rel == ".env":
            leaks.append(".env is tracked in git!")
            continue
        fpath = REPO_ROOT / rel
        if not fpath.is_file():
            continue
        text = fpath.read_text(encoding="utf-8", errors="ignore")
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                leaks.append(f"{rel} matched secret pattern {pat.pattern}")
    assert not leaks, f"Potential secrets found in tracked files: {leaks}"


def test_midterm_dry_run_plans() -> None:
    """Validate both generated Midterm (closed-book) dry-run study plans."""
    plan_files = [
        DRY_RUNS_DIR / "midterm_llm_for_genai.md",
        DRY_RUNS_DIR / "midterm_conversational_ai.md",
    ]
    for plan_path in plan_files:
        assert plan_path.is_file(), f"Missing dry-run plan: {plan_path}"
        text = plan_path.read_text(encoding="utf-8")

        # 1. Verify every [file, Slide/Page N] citation maps to a real file in references/
        citations = CITATION_FILE_RE.findall(text)
        assert len(citations) >= 10, f"Too few grounded citations in {plan_path.name}: {len(citations)}"
        missing_refs = [c for c in set(citations) if not (REFERENCES_DIR / c).is_file()]
        assert not missing_refs, f"Broken citations in {plan_path.name}: {missing_refs}"

        # 2. Verify required Midterm closed-book sections
        lower = text.lower()
        for required_phrase in (
            "tier 1",
            "tier 2",
            "tier 3",
            "must-memorize key concepts",
            "priority slides",
            "closed-book formula & derivation drill list",
            "pyq practice targets",
            "active-recall checkpoint",
        ):
            assert required_phrase in lower, (
                f"{plan_path.name} missing required Midterm section: '{required_phrase}'"
            )

        # 3. Verify zero hallucinated youtube.com/watch?v= URLs and proper deep-dive tagging
        assert "youtube.com/watch?v=" not in lower, f"Hallucinated YouTube URL found in {plan_path.name}"
        if "youtube" in lower or "deep dive" in lower:
            assert "[outside notes — optional deep dive" in lower, (
                f"{plan_path.name} missing '[Outside Notes — Optional Deep Dive]' tag"
            )
            assert "youtube search query" in lower, f"{plan_path.name} missing YouTube search query"
            assert "timebox" in lower or "min" in lower, f"{plan_path.name} missing timebox"


def test_cross_platform_manifests() -> None:
    """Verify Claude Web/Desktop/Code and Codex plugin/marketplace JSON manifests are valid."""
    manifest_paths = [
        REPO_ROOT / ".claude-plugin" / "plugin.json",
        REPO_ROOT / ".claude-plugin" / "marketplace.json",
        REPO_ROOT / ".codex-plugin" / "plugin.json",
        REPO_ROOT / ".agents" / "plugins" / "marketplace.json",
    ]
    for path in manifest_paths:
        assert path.is_file(), f"Missing manifest: {path}"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert isinstance(data, dict) and data.get("name") == "mtech-aiml-skills", (
            f"Invalid plugin name in {path}"
        )

    assert (REPO_ROOT / "assets" / "icon.svg").is_file(), "Missing assets/icon.svg"


def test_gemini_local_setup_and_frontmatter() -> None:
    """Verify GEMINI.md, gemini-extension.json, .gemini/skills symlinks, and Gemini frontmatter rules."""
    import zipfile

    gemini_md = REPO_ROOT / "GEMINI.md"
    assert gemini_md.is_file(), "Missing GEMINI.md"
    gemini_text = gemini_md.read_text(encoding="utf-8")
    for subj in ALLOWED_SUBJECTS:
        assert subj in gemini_text, f"GEMINI.md missing subject '{subj}'"

    ext_path = REPO_ROOT / "gemini-extension.json"
    assert ext_path.is_file(), "Missing gemini-extension.json"
    ext_data = json.loads(ext_path.read_text(encoding="utf-8"))
    assert ext_data.get("name") == "mtech-aiml-skills"
    assert ext_data.get("contextFileName") == "GEMINI.md"
    assert ext_data.get("version") and ext_data.get("description")

    gemini_skills_dir = REPO_ROOT / ".gemini" / "skills"
    assert gemini_skills_dir.is_dir(), "Missing .gemini/skills directory"

    name_re = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")
    for name in sorted(EXPECTED_SKILLS):
        skill_md = SKILLS_DIR / name / "SKILL.md"
        fm = yaml.safe_load(FRONTMATTER_RE.match(skill_md.read_text(encoding="utf-8")).group(1))
        assert name_re.match(fm["name"]) and len(fm["name"]) <= 64, (
            f"{skill_md} frontmatter name {fm['name']!r} violates Gemini rules"
        )
        assert len(fm["description"]) <= 1024, (
            f"{skill_md} frontmatter description exceeds 1024 chars ({len(fm['description'])})"
        )

        symlink = gemini_skills_dir / name
        assert symlink.is_symlink(), f"{symlink} is not a symlink"
        assert (symlink / "SKILL.md").resolve() == skill_md.resolve(), (
            f"{symlink} does not resolve to {skill_md}"
        )

    # Verify scripts/package_gemini_skills.py builds all 6 valid .zip archives
    packager = REPO_ROOT / "scripts" / "package_gemini_skills.py"
    assert packager.is_file(), "Missing scripts/package_gemini_skills.py"
    subprocess.run([sys.executable, str(packager)], cwd=str(REPO_ROOT), check=True)

    dist_dir = REPO_ROOT / "dist" / "gemini-skills"
    for name in sorted(EXPECTED_SKILLS):
        zip_path = dist_dir / f"{name}.zip"
        assert zip_path.is_file(), f"Missing packaged archive: {zip_path}"
        with zipfile.ZipFile(zip_path, "r") as zf:
            entries = zf.namelist()
            assert "SKILL.md" in entries, f"{zip_path.name} missing SKILL.md at archive root"
            assert not any(e.endswith(".gitkeep") for e in entries), (
                f"{zip_path.name} contains .gitkeep"
            )
            assert not any(
                e.startswith("scripts/") or e.endswith((".py", ".sh", ".js", ".ts"))
                for e in entries
            ), f"{zip_path.name} contains script/code files: {entries}"
            packaged_skill = zf.read("SKILL.md").decode("utf-8")
            assert "scripts/search_notes.py" not in packaged_skill, (
                f"{zip_path.name} SKILL.md still references scripts/search_notes.py"
            )
            assert len(entries) < 100, f"{zip_path.name} has {len(entries)} entries (must be < 100)"

