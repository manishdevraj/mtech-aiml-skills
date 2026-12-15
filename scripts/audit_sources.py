#!/usr/bin/env python3
"""Audit raw_sources/, enforce the 4-subject allowlist, deduplicate by SHA-256,
classify files into slides / companion_notes / past_papers, and write
config/sources_manifest.json.

Usage:
    python3 scripts/audit_sources.py
    python3 scripts/audit_sources.py --raw-dir raw_sources --out config/sources_manifest.json
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RAW_DIR = REPO_ROOT / "raw_sources"
DEFAULT_MANIFEST = REPO_ROOT / "config" / "sources_manifest.json"

ALLOWED_SUBJECTS = (
    "conversational-ai",
    "llm-for-genai",
    "nlp-applications",
    "social-media-analytics",
)

SOURCE_TYPES = ("slides", "companion_notes", "past_papers")

# Exact normalized folder-name aliases -> canonical subject slug
SUBJECT_ALIASES: dict[str, str] = {
    "conversational ai": "conversational-ai",
    "conversational-ai": "conversational-ai",
    "llm for genai": "llm-for-genai",
    "llms for generative ai": "llm-for-genai",
    "llm-for-genai": "llm-for-genai",
    "nlp applications": "nlp-applications",
    "nlp-applications": "nlp-applications",
    "social media analytics": "social-media-analytics",
    "social medial analytics": "social-media-analytics",
    "social-media-analytics": "social-media-analytics",
}

# Container folder names that may sit above subject folders
CONTAINER_FOLDERS = {"sem3", "sem 3", "elective subjects", "electives"}

# Subfolders always excluded even inside an allowed subject
EXCLUDED_SUBFOLDERS = {"books"}

# Document extensions eligible for classification & ingestion
DOCUMENT_EXTENSIONS = {".pdf", ".pptx", ".ppt", ".docx", ".doc", ".md", ".txt"}

# Classification keyword patterns (evaluated on lowercased folder path + filename stem)
PAST_PAPER_RE = re.compile(
    r"(?:^|[^a-z0-9])(pyq|paper|papers|exam|exams|midsem|endsem|compre|question|questions|qp|test)(?:$|[^a-z0-9])"
)
COMPANION_NOTE_RE = re.compile(
    r"(?:^|[^a-z0-9])(companion|note|notes|handout|handouts|summary|summaries|reading|readings|doc|unit|units)(?:$|[^a-z0-9])"
)
SLIDES_RE = re.compile(
    r"(?:^|[^a-z0-9])(slide|slides|lecture|lectures|session|sessions|week|weeks|module|modules|deck|decks)(?:$|[^a-z0-9])"
)


def normalize_name(name: str) -> str:
    """Normalize a folder name for allowlist matching."""
    return re.sub(r"\s+", " ", name.strip().lower())


def map_subject(folder_name: str) -> str | None:
    """Return canonical subject slug if folder_name is in the 4-subject allowlist."""
    return SUBJECT_ALIASES.get(normalize_name(folder_name))


def sha256_file(path: Path) -> str:
    """Compute SHA-256 hex digest for a file."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def classify_file(rel_path: Path) -> str:
    """Classify a document into past_papers, companion_notes, or slides."""
    ext = rel_path.suffix.lower()
    # Combine parent folder names + filename stem (excluding extension so .docx doesn't match 'doc')
    search_text = " ".join([*rel_path.parts[:-1], rel_path.stem]).lower()

    if PAST_PAPER_RE.search(search_text):
        return "past_papers"
    if COMPANION_NOTE_RE.search(search_text):
        return "companion_notes"
    if ext in {".pptx", ".ppt"} or SLIDES_RE.search(search_text):
        return "slides"
    return "slides"


def sort_key_prefer_sem3(item: tuple[str, Path]) -> tuple[int, str]:
    """Sort so Sem3 files are processed before Elective subjects for canonical dedup."""
    subject, rel_path = item
    lower_parts = [p.lower() for p in rel_path.parts]
    is_elective = 1 if any("elective" in p for p in lower_parts) else 0
    return (is_elective, rel_path.as_posix().lower())


def discover_allowed_files(raw_dir: Path) -> tuple[list[tuple[str, Path]], list[str]]:
    """Walk raw_sources/ enforcing the 4-subject allowlist.

    Supports both layouts:
      - raw_sources/Sem3/<Subject>/... and raw_sources/Elective subjects/<Subject>/...
      - raw_sources/<subject-slug>/{sem3,electives}/...

    Returns:
      (allowed_files, ignored_folders)
      where allowed_files is a list of (canonical_subject, path_relative_to_raw_dir).
    """
    allowed_files: list[tuple[str, Path]] = []
    ignored_folders: list[str] = []

    if not raw_dir.exists():
        return allowed_files, ignored_folders

    def collect_subject_tree(subject: str, folder: Path) -> None:
        for entry in sorted(folder.iterdir()):
            if entry.name.startswith("."):
                continue
            if entry.is_dir():
                if normalize_name(entry.name) in EXCLUDED_SUBFOLDERS:
                    ignored_folders.append(entry.relative_to(raw_dir).as_posix())
                    continue
                collect_subject_tree(subject, entry)
            elif entry.is_file():
                allowed_files.append((subject, entry.relative_to(raw_dir)))

    for top_entry in sorted(raw_dir.iterdir()):
        if top_entry.name.startswith(".") or not top_entry.is_dir():
            continue

        direct_subject = map_subject(top_entry.name)
        if direct_subject:
            collect_subject_tree(direct_subject, top_entry)
            continue

        if normalize_name(top_entry.name) in CONTAINER_FOLDERS:
            for sub_entry in sorted(top_entry.iterdir()):
                if sub_entry.name.startswith(".") or not sub_entry.is_dir():
                    continue
                mapped = map_subject(sub_entry.name)
                if mapped:
                    collect_subject_tree(mapped, sub_entry)
                else:
                    ignored_folders.append(sub_entry.relative_to(raw_dir).as_posix())
            continue

        # Any other top-level folder is hard-excluded
        ignored_folders.append(top_entry.relative_to(raw_dir).as_posix())

    return allowed_files, sorted(set(ignored_folders))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit raw_sources/ and generate config/sources_manifest.json."
    )
    parser.add_argument(
        "--raw-dir",
        type=Path,
        default=DEFAULT_RAW_DIR,
        help="Path to raw_sources directory (default: raw_sources/).",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_MANIFEST,
        help="Output manifest path (default: config/sources_manifest.json).",
    )
    args = parser.parse_args()

    raw_dir = args.raw_dir.resolve()
    out_path = args.out.resolve()

    if not raw_dir.exists():
        raise SystemExit(f"Error: raw_sources directory not found at '{raw_dir}'.")

    discovered, ignored_folders = discover_allowed_files(raw_dir)
    discovered.sort(key=sort_key_prefer_sem3)

    seen_hashes: dict[str, str] = {}
    manifest_files: list[dict[str, object]] = []
    skipped_non_documents: list[dict[str, object]] = []

    counts_unique: dict[str, dict[str, int]] = {
        s: {t: 0 for t in SOURCE_TYPES} for s in ALLOWED_SUBJECTS
    }
    counts_dup: dict[str, dict[str, int]] = {
        s: {t: 0 for t in SOURCE_TYPES} for s in ALLOWED_SUBJECTS
    }

    for subject, rel_to_raw in discovered:
        full_path = raw_dir / rel_to_raw
        ext = full_path.suffix.lower()
        size_kb = round(full_path.stat().st_size / 1024, 2)
        rel_str = (Path("raw_sources") / rel_to_raw).as_posix()

        if ext not in DOCUMENT_EXTENSIONS:
            skipped_non_documents.append(
                {
                    "subject": subject,
                    "relative_path": rel_str,
                    "extension": ext or "(none)",
                    "size_kb": size_kb,
                }
            )
            continue

        digest = sha256_file(full_path)
        source_type = classify_file(rel_to_raw)
        duplicate_of = seen_hashes.get(digest)
        if duplicate_of is None:
            seen_hashes[digest] = rel_str
            counts_unique[subject][source_type] += 1
        else:
            counts_dup[subject][source_type] += 1

        manifest_files.append(
            {
                "subject": subject,
                "source_type": source_type,
                "relative_path": rel_str,
                "sha256": digest,
                "extension": ext,
                "size_kb": size_kb,
                "duplicate_of": duplicate_of,
            }
        )

    # Sort manifest entries cleanly by subject, source_type, relative_path for easy human review
    manifest_files.sort(key=lambda r: (str(r["subject"]), str(r["source_type"]), str(r["relative_path"])))
    skipped_non_documents.sort(key=lambda r: (str(r["subject"]), str(r["relative_path"])))

    summary = {
        subject: {
            stype: {
                "unique": counts_unique[subject][stype],
                "duplicates": counts_dup[subject][stype],
                "total": counts_unique[subject][stype] + counts_dup[subject][stype],
            }
            for stype in SOURCE_TYPES
        }
        for subject in ALLOWED_SUBJECTS
    }

    payload = {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "raw_sources_root": raw_dir.relative_to(REPO_ROOT).as_posix()
        if raw_dir.is_relative_to(REPO_ROOT)
        else str(raw_dir),
        "allowed_subjects": list(ALLOWED_SUBJECTS),
        "summary": summary,
        "ignored_folders": ignored_folders,
        "skipped_non_documents": skipped_non_documents,
        "files": manifest_files,
    }

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    # Print summary table
    print(f"Manifest written to: {out_path.relative_to(REPO_ROOT) if out_path.is_relative_to(REPO_ROOT) else out_path}\n")
    header = f"{'Subject':<25} {'slides':>12} {'companion_notes':>17} {'past_papers':>13} {'Total (uniq/dup)':>18}"
    print(header)
    print("-" * len(header))

    grand_u = defaultdict(int)
    grand_d = defaultdict(int)
    for subject in ALLOWED_SUBJECTS:
        cols = []
        row_u = 0
        row_d = 0
        for stype in SOURCE_TYPES:
            u = counts_unique[subject][stype]
            d = counts_dup[subject][stype]
            grand_u[stype] += u
            grand_d[stype] += d
            row_u += u
            row_d += d
            cols.append(f"{u} (+{d})" if d else f"{u}")
        print(
            f"{subject:<25} {cols[0]:>12} {cols[1]:>17} {cols[2]:>13} "
            f"{f'{row_u + row_d} ({row_u}/{row_d})':>18}"
        )

    print("-" * len(header))
    tot_u = sum(grand_u.values())
    tot_d = sum(grand_d.values())
    t_cols = [
        f"{grand_u[t]} (+{grand_d[t]})" if grand_d[t] else f"{grand_u[t]}"
        for t in SOURCE_TYPES
    ]
    print(
        f"{'TOTAL':<25} {t_cols[0]:>12} {t_cols[1]:>17} {t_cols[2]:>13} "
        f"{f'{tot_u + tot_d} ({tot_u}/{tot_d})':>18}"
    )

    print(f"\nSkipped non-document files (e.g. .vtt, .ipynb, .py, .sh): {len(skipped_non_documents)}")
    if ignored_folders:
        print("\nIgnored folders:")
        for folder in ignored_folders:
            print(f"  - {folder}")
    else:
        print("\nIgnored folders: none")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
