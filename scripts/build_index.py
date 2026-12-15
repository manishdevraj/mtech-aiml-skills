#!/usr/bin/env python3
"""Build SQLite FTS5 index (index/study_index.db) and per-subject reference
indexes (syllabus-index.md and pyq-index.md) from ingested Markdown in references/.

Usage:
    python3 scripts/build_index.py
"""

from __future__ import annotations

import argparse
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
REFERENCES_DIR = REPO_ROOT / "references"
DEFAULT_DB_PATH = REPO_ROOT / "index" / "study_index.db"

ALLOWED_SUBJECTS = (
    "conversational-ai",
    "llm-for-genai",
    "nlp-applications",
    "social-media-analytics",
)
SUBJECT_TITLES = {
    "conversational-ai": "Conversational AI",
    "llm-for-genai": "LLMs for Generative AI",
    "nlp-applications": "NLP Applications",
    "social-media-analytics": "Social Media Analytics",
}
SOURCE_TYPES = ("slides", "companion_notes", "past_papers")

TARGET_MAX_WORDS = 600
WINDOW_WORDS = 450
OVERLAP_WORDS = 60

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
LOC_HEADING_RE = re.compile(r"^##\s+\[(Slide|Page)\s+(\d+)\]\s*$")
PYQ_HEADING_RE = re.compile(r"^###\s+(Q\d+[a-z]*(?:\s+\[[^\]]+\])?)\s*$", re.IGNORECASE)
BOLD_LINE_RE = re.compile(r"^\*\*(.+?)\*\*$")


def parse_frontmatter(raw: str) -> tuple[dict[str, str], str]:
    meta: dict[str, str] = {}
    m = FRONTMATTER_RE.match(raw)
    if not m:
        return meta, raw
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, raw[m.end() :]


def extract_heading_from_body(body: str, fallback: str) -> str:
    """Pick a concise human-readable heading from the first meaningful line of a section."""
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("*[No extractable") or line.startswith("> **Speaker"):
            continue
        m = BOLD_LINE_RE.match(line)
        if m:
            return m.group(1).strip()[:120]
        if len(line) <= 120:
            return line
        return line[:117].rstrip() + "..."
    return fallback


def split_long_section(text: str, max_words: int = TARGET_MAX_WORDS) -> list[str]:
    """Keep sections <= max_words intact; split longer sections with word overlap."""
    words = text.split()
    if len(words) <= max_words:
        return [text.strip()] if text.strip() else []

    chunks: list[str] = []
    step = max(1, WINDOW_WORDS - OVERLAP_WORDS)
    start = 0
    while start < len(words):
        end = min(len(words), start + WINDOW_WORDS)
        chunks.append(" ".join(words[start:end]))
        if end >= len(words):
            break
        start += step
    return chunks


def parse_document_sections(
    md_path: Path, subject: str, source_type: str
) -> tuple[list[dict[str, str]], list[str], list[tuple[str, str]]]:
    """Parse a Markdown file into FTS5 chunk dicts, top headings, and PYQ stems.

    Returns:
      (chunks, top_headings, pyq_stems)
    """
    raw = md_path.read_text(encoding="utf-8", errors="replace")
    _, body = parse_frontmatter(raw)
    file_path = md_path.relative_to(REFERENCES_DIR).as_posix()

    raw_sections: list[tuple[str, str, str]] = []  # (location_marker, heading_hint, text)
    current_loc = "Overview"
    current_q: str | None = None
    buf: list[str] = []

    def flush() -> None:
        text = "\n".join(buf).strip()
        if not text:
            return
        if current_q:
            loc = f"{current_loc} / {current_q}"
            heading = current_q
        else:
            loc = current_loc
            heading = extract_heading_from_body(text, loc)
        raw_sections.append((loc, heading, text))

    for line in body.splitlines():
        s = line.strip()
        if s.startswith("# ") and current_loc == "Overview" and not buf:
            continue

        loc_m = LOC_HEADING_RE.match(s)
        if loc_m:
            flush()
            current_loc = f"{loc_m.group(1)} {loc_m.group(2)}"
            current_q = None
            buf = []
            continue

        if source_type == "past_papers":
            q_m = PYQ_HEADING_RE.match(s)
            if q_m:
                flush()
                current_q = q_m.group(1).strip()
                buf = []
                continue

        buf.append(line)

    flush()

    chunks: list[dict[str, str]] = []
    top_headings: list[str] = []
    pyq_stems: list[tuple[str, str]] = []
    seen_headings: set[str] = set()

    for loc, heading, text in raw_sections:
        if source_type == "past_papers" and " / Q" in loc:
            q_tag = loc.split(" / ", 1)[1]
            stem = re.sub(r"\s+", " ", text).strip()
            if len(stem) > 180:
                stem = stem[:177].rstrip() + "..."
            pyq_stems.append((q_tag, stem))
        else:
            clean_h = re.sub(r"\s+", " ", heading).strip()
            if (
                clean_h
                and clean_h != loc
                and not clean_h.startswith("*[")
                and clean_h.lower() not in seen_headings
                and len(top_headings) < 12
            ):
                seen_headings.add(clean_h.lower())
                top_headings.append(f"{loc}: {clean_h}")

        sub_chunks = split_long_section(text)
        for idx, piece in enumerate(sub_chunks, start=1):
            marker = loc if len(sub_chunks) == 1 else f"{loc} (part {idx}/{len(sub_chunks)})"
            chunks.append(
                {
                    "subject": subject,
                    "source_type": source_type,
                    "file_path": file_path,
                    "location_marker": marker,
                    "heading": heading,
                    "content": piece,
                }
            )

    return chunks, top_headings, pyq_stems


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute("DROP TABLE IF EXISTS chunks_fts")
    conn.execute("DROP TABLE IF EXISTS meta")
    conn.execute(
        """
        CREATE VIRTUAL TABLE chunks_fts USING fts5(
            subject UNINDEXED,
            source_type UNINDEXED,
            file_path UNINDEXED,
            location_marker UNINDEXED,
            heading,
            content,
            tokenize = 'porter unicode61'
        )
        """
    )
    conn.execute("CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT)")


def write_subject_indexes(
    subject: str,
    syllabus_entries: dict[str, list[tuple[str, list[str]]]],
    pyq_entries: list[tuple[str, list[tuple[str, str]]]],
) -> None:
    title = SUBJECT_TITLES[subject]
    subj_dir = REFERENCES_DIR / subject

    # 1. syllabus-index.md
    s_lines = [
        f"# {title} — Syllabus Index",
        "",
        f"> **Subject:** `{subject}`  ",
        "> Auto-generated by `scripts/build_index.py` from ingested slides and companion notes.",
        "",
    ]
    for stype, heading in [
        ("slides", "Lecture Slides (`slides/`)"),
        ("companion_notes", "Companion Notes & Handouts (`companion_notes/`)"),
    ]:
        s_lines.append(f"## {heading}")
        s_lines.append("")
        items = syllabus_entries.get(stype, [])
        if not items:
            s_lines.append("- *No files ingested.*")
            s_lines.append("")
            continue
        for rel_file, top_heads in items:
            s_lines.append(f"### [`{rel_file}`]({rel_file})")
            if top_heads:
                for h in top_heads:
                    s_lines.append(f"- {h}")
            else:
                s_lines.append("- *(See file contents)*")
            s_lines.append("")

    (subj_dir / "syllabus-index.md").write_text("\n".join(s_lines).rstrip() + "\n", encoding="utf-8")

    # 2. pyq-index.md
    p_lines = [
        f"# {title} — Past Question Papers Index",
        "",
        f"> **Subject:** `{subject}`  ",
        "> Auto-generated by `scripts/build_index.py` from ingested past exam papers.",
        "",
    ]
    if not pyq_entries:
        p_lines.append("*No past question papers ingested yet.*")
        p_lines.append("")
    else:
        for rel_file, stems in pyq_entries:
            p_lines.append(f"## [`{rel_file}`]({rel_file})")
            p_lines.append("")
            if not stems:
                p_lines.append("- *(No numbered question headings auto-detected — inspect full file)*")
            else:
                for q_tag, stem in stems:
                    p_lines.append(f"- **{q_tag}:** {stem}")
            p_lines.append("")

    (subj_dir / "pyq-index.md").write_text("\n".join(p_lines).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build SQLite FTS5 study_index.db and per-subject syllabus/PYQ indexes."
    )
    parser.add_argument(
        "--db",
        type=Path,
        default=DEFAULT_DB_PATH,
        help="Output SQLite FTS5 database path (default: index/study_index.db).",
    )
    args = parser.parse_args()

    db_path = args.db.resolve()
    db_path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(str(db_path))
    chunk_counts: dict[str, dict[str, int]] = {
        s: {t: 0 for t in SOURCE_TYPES} for s in ALLOWED_SUBJECTS
    }
    file_counts: dict[str, dict[str, int]] = {
        s: {t: 0 for t in SOURCE_TYPES} for s in ALLOWED_SUBJECTS
    }
    total_chunks = 0
    total_files = 0

    try:
        init_db(conn)
        for subject in ALLOWED_SUBJECTS:
            syllabus_entries: dict[str, list[tuple[str, list[str]]]] = defaultdict(list)
            pyq_entries: list[tuple[str, list[tuple[str, str]]]] = []

            for stype in SOURCE_TYPES:
                folder = REFERENCES_DIR / subject / stype
                if not folder.exists():
                    continue
                for md_file in sorted(folder.glob("*.md")):
                    total_files += 1
                    file_counts[subject][stype] += 1
                    chunks, top_heads, pyq_stems = parse_document_sections(md_file, subject, stype)

                    rel_in_subj = f"{stype}/{md_file.name}"
                    if stype in ("slides", "companion_notes"):
                        syllabus_entries[stype].append((rel_in_subj, top_heads))
                    else:
                        pyq_entries.append((rel_in_subj, pyq_stems))

                    for ch in chunks:
                        conn.execute(
                            """
                            INSERT INTO chunks_fts
                                (subject, source_type, file_path, location_marker, heading, content)
                            VALUES (?, ?, ?, ?, ?, ?)
                            """,
                            (
                                ch["subject"],
                                ch["source_type"],
                                ch["file_path"],
                                ch["location_marker"],
                                ch["heading"],
                                ch["content"],
                            ),
                        )
                        chunk_counts[subject][stype] += 1
                        total_chunks += 1

            write_subject_indexes(subject, syllabus_entries, pyq_entries)

        conn.execute(
            "INSERT OR REPLACE INTO meta (key, value) VALUES ('total_files', ?)",
            (str(total_files),),
        )
        conn.execute(
            "INSERT OR REPLACE INTO meta (key, value) VALUES ('total_chunks', ?)",
            (str(total_chunks),),
        )
        conn.commit()
    finally:
        conn.close()

    rel_db = db_path.relative_to(REPO_ROOT).as_posix() if db_path.is_relative_to(REPO_ROOT) else str(db_path)
    print(f"Built FTS5 index: {rel_db} ({total_chunks} chunks from {total_files} files)\n")
    header = f"{'Subject':<25} {'slides':>12} {'companion_notes':>17} {'past_papers':>13} {'Total Chunks':>14}"
    print(header)
    print("-" * len(header))
    for subject in ALLOWED_SUBJECTS:
        row_c = sum(chunk_counts[subject].values())
        print(
            f"{subject:<25} {chunk_counts[subject]['slides']:>12} "
            f"{chunk_counts[subject]['companion_notes']:>17} "
            f"{chunk_counts[subject]['past_papers']:>13} {row_c:>14}"
        )
    print("-" * len(header))
    print(f"{'TOTAL':<25} {'':>12} {'':>17} {'':>13} {total_chunks:>14}")
    print("\nGenerated syllabus-index.md and pyq-index.md for all 4 subjects.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
