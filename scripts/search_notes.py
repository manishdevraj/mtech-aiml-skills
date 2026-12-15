#!/usr/bin/env python3
"""Local SQLite FTS5 (BM25) retriever over course notes, slides, and past papers.

Zero external dependencies — uses Python's standard library `sqlite3` with FTS5.

Usage:
    python3 scripts/search_notes.py "scaled dot-product attention" --course llm-for-genai
    python3 scripts/search_notes.py "viterbi" --kind slides --top-k 5
    python3 scripts/search_notes.py --reindex
    python3 scripts/search_notes.py --stats
"""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
REFERENCES_DIR = REPO_ROOT / "references"
INDEX_DIR = REPO_ROOT / ".index"
DB_PATH = INDEX_DIR / "notes.db"

FRONTMATTER_RE = re.compile(r"\A---\s*\n.*?\n---\s*\n", re.DOTALL)
HEADING_RE = re.compile(r"^(#{2,3})\s+(.+?)\s*$")
SLIDE_HEADING_RE = re.compile(r"^(Slide|Page)\s+(\d+)(?:\s*:\s*(.*))?$", re.IGNORECASE)


def infer_course_and_kind(md_path: Path) -> tuple[str, str]:
    """Infer (course, kind) from references/<course>/<kind>/file.md."""
    rel = md_path.relative_to(REFERENCES_DIR)
    parts = rel.parts
    course = parts[0] if len(parts) >= 2 else "general"
    if len(parts) >= 3:
        kind = parts[1]
    elif md_path.name == "syllabus-index.md":
        kind = "syllabus"
    else:
        kind = "notes"
    return course, kind


def format_citation(rel_path: str, section: str) -> str:
    """Format an AGENTS.md-compliant inline citation."""
    m = SLIDE_HEADING_RE.match(section)
    if m:
        label = m.group(1).capitalize()
        num = m.group(2)
        return f"[{rel_path} §{label} {num}]"
    return f"[{rel_path} §{section}]"


def chunk_markdown(md_path: Path) -> list[dict[str, str]]:
    """Split a Markdown file into section/slide chunks for FTS5 indexing."""
    raw = md_path.read_text(encoding="utf-8", errors="replace")
    body = FRONTMATTER_RE.sub("", raw)
    course, kind = infer_course_and_kind(md_path)
    rel_path = md_path.relative_to(REFERENCES_DIR).as_posix()

    chunks: list[dict[str, str]] = []
    current_section = "Overview"
    current_lines: list[str] = []

    def flush() -> None:
        text = "\n".join(current_lines).strip()
        if not text:
            return
        chunks.append(
            {
                "course": course,
                "kind": kind,
                "rel_path": rel_path,
                "section": current_section,
                "citation": format_citation(rel_path, current_section),
                "body": text,
            }
        )

    for line in body.splitlines():
        if line.strip().startswith("<!--") and line.strip().endswith("-->"):
            continue
        match = HEADING_RE.match(line)
        if match:
            flush()
            current_section = match.group(2).strip()
            current_lines = []
        else:
            current_lines.append(line)

    flush()
    return chunks


def init_db(conn: sqlite3.Connection) -> None:
    """Create the FTS5 virtual table and metadata table."""
    conn.execute("DROP TABLE IF EXISTS chunks_fts")
    conn.execute("DROP TABLE IF EXISTS meta")
    conn.execute(
        """
        CREATE VIRTUAL TABLE chunks_fts USING fts5(
            course UNINDEXED,
            kind UNINDEXED,
            rel_path UNINDEXED,
            section,
            citation UNINDEXED,
            body,
            tokenize = 'porter unicode61'
        )
        """
    )
    conn.execute("CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT)")


def build_index(db_path: Path = DB_PATH) -> tuple[int, int]:
    """Scan references/**/*.md and build a fresh SQLite FTS5 index."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    md_files = sorted(REFERENCES_DIR.rglob("*.md")) if REFERENCES_DIR.exists() else []

    conn = sqlite3.connect(str(db_path))
    try:
        init_db(conn)
        chunk_count = 0
        for md_file in md_files:
            for chunk in chunk_markdown(md_file):
                conn.execute(
                    """
                    INSERT INTO chunks_fts (course, kind, rel_path, section, citation, body)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        chunk["course"],
                        chunk["kind"],
                        chunk["rel_path"],
                        chunk["section"],
                        chunk["citation"],
                        chunk["body"],
                    ),
                )
                chunk_count += 1
        conn.execute(
            "INSERT OR REPLACE INTO meta (key, value) VALUES ('files', ?)",
            (str(len(md_files)),),
        )
        conn.execute(
            "INSERT OR REPLACE INTO meta (key, value) VALUES ('chunks', ?)",
            (str(chunk_count),),
        )
        conn.commit()
    finally:
        conn.close()

    return len(md_files), chunk_count


def sanitize_fts_query(query: str) -> str:
    """Convert a natural-language query into a safe FTS5 MATCH expression."""
    tokens = re.findall(r"[A-Za-z0-9_]+", query)
    if not tokens:
        return ""
    if len(tokens) == 1:
        return f'"{tokens[0]}"'
    # Match any token (OR) so BM25 naturally ranks chunks matching more terms highest.
    return " OR ".join(f'"{tok}"' for tok in tokens)


def search(
    query: str,
    course: str | None = None,
    kind: str | None = None,
    top_k: int = 8,
    db_path: Path = DB_PATH,
) -> list[dict[str, object]]:
    """Run a BM25-ranked FTS5 search over indexed course chunks."""
    if not db_path.exists():
        build_index(db_path)

    fts_query = sanitize_fts_query(query)
    if not fts_query:
        return []

    where_clauses = ["chunks_fts MATCH ?"]
    params: list[object] = [fts_query]

    if course:
        where_clauses.append("course = ?")
        params.append(course)
    if kind:
        where_clauses.append("kind = ?")
        params.append(kind)

    params.append(top_k)
    where_sql = " AND ".join(where_clauses)

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            f"""
            SELECT
                course,
                kind,
                rel_path,
                section,
                citation,
                snippet(chunks_fts, 5, '>>>', '<<<', ' ... ', 32) AS snippet,
                bm25(chunks_fts, 0.0, 0.0, 0.0, 2.0, 0.0, 1.0) AS score
            FROM chunks_fts
            WHERE {where_sql}
            ORDER BY score ASC
            LIMIT ?
            """,
            params,
        ).fetchall()
    finally:
        conn.close()

    return [
        {
            "course": r["course"],
            "kind": r["kind"],
            "rel_path": r["rel_path"],
            "section": r["section"],
            "citation": r["citation"],
            "score": round(-float(r["score"]), 4),  # higher = better
            "snippet": re.sub(r"\s+", " ", r["snippet"]).strip(),
        }
        for r in rows
    ]


def print_stats(db_path: Path = DB_PATH) -> None:
    """Display indexed file and chunk counts per course."""
    if not db_path.exists():
        build_index(db_path)
    conn = sqlite3.connect(str(db_path))
    try:
        rows = conn.execute(
            """
            SELECT course, kind, COUNT(*) AS chunks
            FROM chunks_fts
            GROUP BY course, kind
            ORDER BY course, kind
            """
        ).fetchall()
    finally:
        conn.close()

    if not rows:
        print("Index is empty. Add Markdown notes or ingest slides under references/.")
        return

    print(f"Index: {db_path.relative_to(REPO_ROOT)}")
    print(f"{'Course':<26} {'Kind':<14} {'Chunks':>6}")
    print("-" * 48)
    for course, kind, chunks in rows:
        print(f"{course:<26} {kind:<14} {chunks:>6}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Search indexed MTech AI/ML slides, notes, and past papers (SQLite FTS5 BM25)."
    )
    parser.add_argument("query", nargs="?", default="", help="Search query.")
    parser.add_argument("--course", help="Filter by course slug (e.g., llm-for-genai).")
    parser.add_argument(
        "--kind",
        choices=("slides", "notes", "past-papers", "rubrics", "syllabus"),
        help="Filter by document kind.",
    )
    parser.add_argument("--top-k", type=int, default=8, help="Max results to return (default: 8).")
    parser.add_argument("--reindex", action="store_true", help="Rebuild the SQLite FTS5 index.")
    parser.add_argument("--stats", action="store_true", help="Show index statistics.")
    parser.add_argument("--json", action="store_true", help="Emit results as JSON.")
    args = parser.parse_args()

    if args.reindex:
        files, chunks = build_index()
        print(f"Indexed {chunks} chunks across {files} Markdown files -> {DB_PATH.relative_to(REPO_ROOT)}")
        if not args.query and not args.stats:
            return 0

    if args.stats:
        print_stats()
        return 0

    if not args.query.strip():
        parser.print_help()
        return 1

    results = search(args.query, course=args.course, kind=args.kind, top_k=args.top_k)

    if args.json:
        print(json.dumps(results, indent=2))
        return 0

    if not results:
        scope = f" in course '{args.course}'" if args.course else ""
        print(f"No matches found for '{args.query}'{scope}.")
        return 0

    for idx, item in enumerate(results, start=1):
        print(f"{idx}. {item['citation']}  (bm25={item['score']})")
        print(f"   {item['snippet']}")
        print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
