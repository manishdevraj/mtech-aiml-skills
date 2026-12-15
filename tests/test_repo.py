"""Repository verification suite for mtech-sem3-skills."""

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
}

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def test_subject_allowlist() -> None:
    """Verify references/ contains ONLY the 4 allowlisted subject folders."""
    assert REFERENCES_DIR.is_dir(), "references/ directory is missing"
    subdirs = {p.name for p in REFERENCES_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")}
    assert subdirs == ALLOWED_SUBJECTS, (
        f"Unexpected folders in references/: {subdirs - ALLOWED_SUBJECTS}; "
        f"missing: {ALLOWED_SUBJECTS - subdirs}"
    )

    # Also ensure each subject contains only the expected canonical buckets
    expected_buckets = {"slides", "companion_notes", "past_papers"}
    for subj in ALLOWED_SUBJECTS:
        buckets = {
            p.name for p in (REFERENCES_DIR / subj).iterdir()
            if p.is_dir() and not p.name.startswith(".")
        }
        assert buckets == expected_buckets, f"{subj} buckets mismatch: {buckets}"


def test_manifest_coverage() -> None:
    """Verify every non-duplicate manifest entry produced a non-empty .md file (or is in OCR report)."""
    assert MANIFEST_PATH.is_file(), "config/sources_manifest.json is missing"
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    ocr_text = OCR_REPORT_PATH.read_text(encoding="utf-8") if OCR_REPORT_PATH.is_file() else ""

    # Map original_file -> generated markdown path by reading frontmatter across references/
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
        if entry["subject"] not in ALLOWED_SUBJECTS:
            continue
        if entry.get("duplicate_of") is not None:
            continue
        orig = entry["relative_path"]
        md_path = ingested_by_origin.get(orig)
        if md_path is None:
            if orig not in ocr_text:
                missing_or_empty.append(f"missing: {orig}")
            continue
        content = md_path.read_text(encoding="utf-8", errors="replace")
        body = FRONTMATTER_RE.sub("", content).strip()
        if len(body) < 20 and orig not in ocr_text:
            missing_or_empty.append(f"empty: {orig} -> {md_path}")

    assert not missing_or_empty, f"Manifest coverage gaps: {missing_or_empty}"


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
    payload = json.loads(res.stdout)
    return payload["results"]


def test_index_queries() -> None:
    """Verify search_notes.py returns cited hits for all 4 subjects and respects --source-type."""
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

    # Verify strict --source-type filtering for all 3 buckets
    for stype, subj, q in [
        ("past_papers", "nlp-applications", "noisy channel"),
        ("slides", "llm-for-genai", "attention"),
        ("companion_notes", "nlp-applications", "session"),
    ]:
        hits = _run_search(subj, stype, q, top_k=5)
        assert len(hits) >= 1, f"No hits for source_type={stype} ({subj}: {q})"
        assert all(h["source_type"] == stype for h in hits), (
            f"Source type leak in filter '{stype}': {[h['source_type'] for h in hits]}"
        )


def test_skills_schema() -> None:
    """Verify all 5 SKILL.md files have valid YAML frontmatter, <150 lines, and working symlinks."""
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


def test_git_hygiene() -> None:
    """Verify .gitignore blocks raw_sources/ and index/*.db."""
    gitignore = REPO_ROOT / ".gitignore"
    assert gitignore.is_file(), ".gitignore is missing"
    content = gitignore.read_text(encoding="utf-8")
    assert "raw_sources/" in content, "raw_sources/ not listed in .gitignore"
    assert "index/*.db" in content, "index/*.db not listed in .gitignore"

    # Confirm via `git check-ignore`
    for sample_path in ("raw_sources/dummy.pdf", "index/study_index.db"):
        res = subprocess.run(
            ["git", "check-ignore", "-q", sample_path],
            cwd=str(REPO_ROOT),
        )
        assert res.returncode == 0, f"git check-ignore did not ignore '{sample_path}'"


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
