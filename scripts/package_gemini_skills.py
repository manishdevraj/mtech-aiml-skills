#!/usr/bin/env python3
"""Package skills into standalone .zip archives for Gemini Web/Mobile App upload.

Default usage (all 4 courses, excluding raw slides/*.md to stay < 100 files):
    python3 scripts/package_gemini_skills.py

Single-course usage (includes that course's slides/*.md):
    python3 scripts/package_gemini_skills.py --course conversational-ai
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
REFERENCES_DIR = REPO_ROOT / "references"
DEFAULT_OUT_DIR = REPO_ROOT / "dist" / "gemini-skills"

ALLOWED_COURSES = (
    "conversational-ai",
    "llm-for-genai",
    "nlp-applications",
    "social-media-analytics",
)
MAX_ENTRIES = 100
MAX_UNCOMPRESSED_BYTES = 100 * 1024 * 1024  # 100 MB

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")


def parse_frontmatter_stdlib(skill_md: Path) -> tuple[str, str]:
    """Extract and validate YAML frontmatter (name, description) using stdlib only."""
    text = skill_md.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError(f"{skill_md}: missing YAML frontmatter block")

    fm_lines = match.group(1).splitlines()
    fields: dict[str, str] = {}
    i = 0
    while i < len(fm_lines):
        line = fm_lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        key_match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not key_match:
            i += 1
            continue
        key, rest = key_match.group(1), key_match.group(2).strip()
        if rest in (">-", ">", "|-", "|"):
            block_lines: list[str] = []
            i += 1
            while i < len(fm_lines) and (fm_lines[i].startswith("  ") or not fm_lines[i].strip()):
                block_lines.append(fm_lines[i].strip())
                i += 1
            fields[key] = " ".join(part for part in block_lines if part).strip()
        else:
            fields[key] = rest.strip("\"'")
            i += 1

    name = fields.get("name", "")
    description = fields.get("description", "")

    if not NAME_RE.match(name):
        raise ValueError(
            f"{skill_md}: invalid frontmatter 'name' ({name!r}); "
            "must match ^[a-z0-9-]{1,64}$ with no leading/trailing hyphens"
        )
    if name != skill_md.parent.name:
        raise ValueError(
            f"{skill_md}: frontmatter name {name!r} does not match directory {skill_md.parent.name!r}"
        )
    if not description or len(description) > 1024:
        raise ValueError(
            f"{skill_md}: frontmatter 'description' must be 1..1024 chars (got {len(description)})"
        )
    return name, description


def sanitize_skill_md_for_gemini_app(text: str) -> str:
    """Remove script/CLI references from SKILL.md for Gemini Web/Mobile App (no code/scripts allowed)."""
    # Simplify Path Resolution callout to pure relative Markdown paths
    text = re.sub(
        r"^>\s*\*\*Path Resolution:\*\*.*$",
        "> **Path Resolution:** Use relative paths from the skill root (`references/`, `memory/weak-topics.md`).",
        text,
        flags=re.MULTILINE,
    )
    # Replace numbered steps invoking scripts/search_notes.py + bash block + fallback note with pure Markdown lookup
    text = re.sub(
        r"^(\d+\.\s+)[^\n]*\n\s*```bash\n(?:(?!```).)*?scripts/search_notes\.py.*?```\n(?:\s*\*\(If shell execution[^\n]*\n)?",
        r"\1Locate relevant files via `references/<slug>/syllabus-index.md` and `references/<slug>/pyq-index.md`, then read only the matched Markdown sections directly.\n",
        text,
        flags=re.MULTILINE | re.DOTALL,
    )
    return text


def collect_shared_files(course: str | None = None) -> list[tuple[Path, str]]:
    """Collect shared Markdown reference and memory files for packaging (no scripts/code)."""
    files: list[tuple[Path, str]] = []

    weak_topics = REPO_ROOT / "memory" / "weak-topics.md"
    if not weak_topics.is_file():
        raise FileNotFoundError(f"Missing required file: {weak_topics}")
    files.append((weak_topics, "memory/weak-topics.md"))

    courses = (course,) if course else ALLOWED_COURSES
    for slug in courses:
        course_dir = REFERENCES_DIR / slug
        if not course_dir.is_dir():
            raise FileNotFoundError(f"Missing course directory: {course_dir}")

        for idx_name in ("syllabus-index.md", "pyq-index.md"):
            idx_path = course_dir / idx_name
            if idx_path.is_file():
                files.append((idx_path, f"references/{slug}/{idx_name}"))

        buckets = ["companion_notes", "past_papers"]
        if course is not None:
            buckets.append("slides")

        for bucket in buckets:
            bucket_dir = course_dir / bucket
            if not bucket_dir.is_dir():
                continue
            for md_file in sorted(bucket_dir.glob("*.md")):
                if md_file.name == ".gitkeep":
                    continue
                files.append((md_file, f"references/{slug}/{bucket}/{md_file.name}"))

    return files


def package_skill(
    skill_dir: Path,
    shared_files: list[tuple[Path, str]],
    out_dir: Path,
) -> tuple[Path, int, int]:
    """Build and verify a single skill .zip archive (pure Markdown, zero scripts/code)."""
    skill_md = skill_dir / "SKILL.md"
    skill_name, _ = parse_frontmatter_stdlib(skill_md)
    sanitized_skill_md = sanitize_skill_md_for_gemini_app(skill_md.read_text(encoding="utf-8"))

    entries: list[tuple[Path, str]] = []
    for extra in sorted(skill_dir.iterdir()):
        if extra.is_file() and extra.name not in ("SKILL.md", ".gitkeep"):
            entries.append((extra, extra.name))
    entries.extend(shared_files)

    # Deduplicate by archive path while preserving order and filtering .gitkeep / scripts
    seen: set[str] = {"SKILL.md"}
    final_entries: list[tuple[Path, str]] = []
    for src, arcname in entries:
        if src.name == ".gitkeep" or arcname.endswith(".gitkeep"):
            continue
        if arcname.startswith("scripts/") or src.suffix in (".py", ".sh", ".js", ".ts"):
            continue
        if arcname not in seen:
            seen.add(arcname)
            final_entries.append((src, arcname))

    total_entries = 1 + len(final_entries)
    total_bytes = len(sanitized_skill_md.encode("utf-8")) + sum(
        src.stat().st_size for src, _ in final_entries
    )

    if total_entries > MAX_ENTRIES:
        raise ValueError(
            f"{skill_name}: archive has {total_entries} entries, exceeding Gemini App limit of {MAX_ENTRIES}"
        )
    if total_bytes > MAX_UNCOMPRESSED_BYTES:
        mb = total_bytes / (1024 * 1024)
        raise ValueError(
            f"{skill_name}: uncompressed size is {mb:.2f} MB, exceeding Gemini App limit of 100 MB"
        )

    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / f"{skill_name}.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("SKILL.md", sanitized_skill_md)
        for src, arcname in final_entries:
            zf.write(src, arcname=arcname)

    # Verify SKILL.md is at archive root and no .gitkeep or script/code files exist
    with zipfile.ZipFile(zip_path, "r") as zf:
        names = zf.namelist()
        if "SKILL.md" not in names:
            raise RuntimeError(f"{zip_path}: verification failed — SKILL.md missing at archive root")
        if any(n.endswith(".gitkeep") for n in names):
            raise RuntimeError(f"{zip_path}: verification failed — .gitkeep found in archive")
        if any(n.startswith("scripts/") or n.endswith((".py", ".sh", ".js", ".ts")) for n in names):
            raise RuntimeError(f"{zip_path}: verification failed — script/code file found in archive")

    return zip_path, total_entries, total_bytes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Package skills into standalone .zip archives for Gemini Web/Mobile App."
    )
    parser.add_argument(
        "--course",
        choices=ALLOWED_COURSES,
        default=None,
        help="Optional single course slug to package with slides/*.md included.",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=DEFAULT_OUT_DIR,
        help=f"Output directory (default: {DEFAULT_OUT_DIR.relative_to(REPO_ROOT)})",
    )
    args = parser.parse_args(argv)

    out_dir = args.out_dir if args.out_dir.is_absolute() else (REPO_ROOT / args.out_dir)
    if args.course and args.out_dir == DEFAULT_OUT_DIR:
        out_dir = DEFAULT_OUT_DIR / args.course

    if out_dir.exists():
        shutil.rmtree(out_dir)

    shared_files = collect_shared_files(course=args.course)
    skill_dirs = sorted(
        p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")
    )
    if not skill_dirs:
        print(f"Error: no skill directories found in {SKILLS_DIR}", file=sys.stderr)
        return 1

    scope_label = f"course={args.course} (with slides)" if args.course else "all-courses (no raw slides)"
    print(f"Packaging {len(skill_dirs)} Gemini skills [{scope_label}] -> {out_dir}")
    for skill_dir in skill_dirs:
        zip_path, count, size_bytes = package_skill(skill_dir, shared_files, out_dir)
        size_kb = size_bytes / 1024
        print(f"  - {zip_path.name}: {count} entries, {size_kb:.1f} KB uncompressed")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
