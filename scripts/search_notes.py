#!/usr/bin/env python3
"""Local SQLite FTS5 (BM25) retriever over index/study_index.db.

Usage:
    python3 scripts/search_notes.py --subject llm-for-genai --source-type all --query "KV cache" --top-k 8
    python3 scripts/search_notes.py --subject nlp-applications --source-type past_papers --query "noisy channel" --format json
"""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = REPO_ROOT / "index" / "study_index.db"

ALLOWED_SUBJECTS = (
    "conversational-ai",
    "llm-for-genai",
    "nlp-applications",
    "social-media-analytics",
    "all",
)
ALLOWED_SOURCE_TYPES = ("slides", "companion_notes", "past_papers", "all")


def sanitize_fts_query(query: str) -> str:
    """Convert natural-language terms into a safe FTS5 MATCH expression."""
    tokens = re.findall(r"[A-Za-z0-9_]+", query)
    if not tokens:
        return ""
    if len(tokens) == 1:
        return f'"{tokens[0]}"'
    return " OR ".join(f'"{tok}"' for tok in tokens)


def search_index(
    query: str,
    subject: str = "all",
    source_type: str = "all",
    top_k: int = 8,
    db_path: Path = DEFAULT_DB_PATH,
) -> list[dict[str, object]]:
    if not db_path.exists():
        import subprocess
        import tempfile

        build_script = Path(__file__).resolve().parent / "build_index.py"
        if build_script.is_file():
            target_db = db_path
            try:
                target_db.parent.mkdir(parents=True, exist_ok=True)
                probe = target_db.parent / ".write_probe"
                probe.write_text("", encoding="utf-8")
                probe.unlink(missing_ok=True)
            except OSError:
                target_db = Path(tempfile.gettempdir()) / "mtech_aiml_study_index.db"
            if not target_db.exists():
                subprocess.run(
                    [sys.executable, str(build_script), "--db", str(target_db)],
                    capture_output=True,
                    check=True,
                )
            db_path = target_db
        if not db_path.exists():
            raise SystemExit(
                f"Error: Search index not found at '{db_path}'.\n"
                "Run `python3 scripts/build_index.py` first."
            )

    fts_query = sanitize_fts_query(query)
    if not fts_query:
        return []

    clauses = ["chunks_fts MATCH ?"]
    params: list[object] = [fts_query]

    if subject and subject != "all":
        clauses.append("subject = ?")
        params.append(subject)
    if source_type and source_type != "all":
        clauses.append("source_type = ?")
        params.append(source_type)

    params.append(top_k)
    where_sql = " AND ".join(clauses)

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            f"""
            SELECT
                subject,
                source_type,
                file_path,
                location_marker,
                heading,
                snippet(chunks_fts, 5, '**', '**', ' ... ', 36) AS snippet,
                bm25(chunks_fts, 0.0, 0.0, 0.0, 0.0, 2.0, 1.0) AS score
            FROM chunks_fts
            WHERE {where_sql}
            ORDER BY score ASC
            LIMIT ?
            """,
            params,
        ).fetchall()
    finally:
        conn.close()

    results: list[dict[str, object]] = []
    for r in rows:
        citation = f"[{r['file_path']}, {r['location_marker']}]"
        results.append(
            {
                "subject": r["subject"],
                "source_type": r["source_type"],
                "file_path": r["file_path"],
                "location_marker": r["location_marker"],
                "citation": citation,
                "heading": r["heading"],
                "bm25_score": round(-float(r["score"]), 4),
                "snippet": re.sub(r"\s+", " ", r["snippet"]).strip(),
            }
        )
    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Search indexed MTech AI/ML slides, companion notes, and past papers."
    )
    parser.add_argument(
        "--subject",
        choices=ALLOWED_SUBJECTS,
        default="all",
        help="Subject slug or 'all' (default: all).",
    )
    parser.add_argument(
        "--source-type",
        choices=ALLOWED_SOURCE_TYPES,
        default="all",
        help="Source type filter: slides, companion_notes, past_papers, or all (default: all).",
    )
    parser.add_argument(
        "--query",
        "-q",
        default="",
        help="Search query terms.",
    )
    parser.add_argument(
        "positional_query",
        nargs="?",
        default="",
        help="Optional positional query (if --query is omitted).",
    )
    parser.add_argument(
        "--top-k",
        type=int,
        default=8,
        help="Maximum number of results to return (default: 8).",
    )
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format: markdown or json (default: markdown).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Shorthand for --format json.",
    )
    parser.add_argument(
        "--db",
        type=Path,
        default=DEFAULT_DB_PATH,
        help="Path to SQLite FTS5 index (default: index/study_index.db).",
    )
    args = parser.parse_args()

    query = (args.query or args.positional_query).strip()
    if not query:
        parser.print_help()
        return 1

    results = search_index(
        query=query,
        subject=args.subject,
        source_type=args.source_type,
        top_k=args.top_k,
        db_path=args.db.resolve(),
    )

    output_format = "json" if args.json else args.format
    if output_format == "json":
        print(json.dumps({"query": query, "subject": args.subject, "source_type": args.source_type, "results": results}, indent=2))
        return 0

    if not results:
        print(f"No matches found for `{query}` (subject={args.subject}, source_type={args.source_type}).")
        return 0

    print(f"### Search Results for `{query}` (subject=`{args.subject}`, source_type=`{args.source_type}`)\n")
    for idx, item in enumerate(results, start=1):
        print(f"{idx}. **{item['citation']}** _(bm25={item['bm25_score']})_")
        print(f"   - **Heading:** {item['heading']}")
        print(f"   - **Snippet:** {item['snippet']}")
        print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
