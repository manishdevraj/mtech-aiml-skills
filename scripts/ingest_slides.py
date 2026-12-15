#!/usr/bin/env python3
"""Convert PDF and PPTX lecture decks into slide-anchored Markdown files.

Usage:
    python3 scripts/ingest_slides.py path/to/deck.pdf --course llm-for-genai
    python3 scripts/ingest_slides.py path/to/folder/ --course nlp-applications --reindex
    python3 scripts/ingest_slides.py exam-2025.pdf --course conversational-ai --kind past-papers
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
REFERENCES_DIR = REPO_ROOT / "references"
SUPPORTED_EXTENSIONS = {".pdf", ".pptx", ".docx", ".doc", ".vtt"}
VALID_KINDS = ("slides", "notes", "past-papers", "rubrics")


def slugify(name: str) -> str:
    """Convert a filename stem into a clean lowercase slug."""
    stem = name.strip().lower()
    stem = re.sub(r"[^a-z0-9]+", "-", stem)
    return stem.strip("-") or "document"


def extract_pdf(path: Path) -> list[tuple[int, str, str]]:
    """Return list of (page_num, title, body_text) from a PDF file."""
    try:
        import pymupdf as fitz
    except ImportError:
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise SystemExit(
                "Error: PDF extraction requires 'pymupdf' (recommended) or 'pypdf'.\n"
                "Install with: pip install -r requirements.txt"
            ) from exc

        reader = PdfReader(str(path))
        slides: list[tuple[int, str, str]] = []
        for idx, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()
            title, body = split_title_and_body(text)
            slides.append((idx, title, body))
        return slides

    slides = []
    with fitz.open(str(path)) as doc:
        for idx, page in enumerate(doc, start=1):
            text = page.get_text("text").strip()
            title, body = split_title_and_body(text)
            slides.append((idx, title, body))
    return slides


def extract_pptx(path: Path) -> list[tuple[int, str, str]]:
    """Return list of (slide_num, title, body_text) from a PPTX file."""
    try:
        from pptx import Presentation
    except ImportError as exc:
        raise SystemExit(
            "Error: PPTX extraction requires 'python-pptx'.\n"
            "Install with: pip install -r requirements.txt"
        ) from exc

    prs = Presentation(str(path))
    slides: list[tuple[int, str, str]] = []
    for idx, slide in enumerate(prs.slides, start=1):
        title = ""
        if slide.shapes.title and slide.shapes.title.text:
            title = clean_line(slide.shapes.title.text)

        parts: list[str] = []
        for shape in slide.shapes:
            if shape == slide.shapes.title:
                continue
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    line = clean_line(para.text)
                    if not line:
                        continue
                    indent = "  " * para.level
                    prefix = "- " if para.level > 0 else ""
                    parts.append(f"{indent}{prefix}{line}")
            if shape.has_table:
                table_md = render_pptx_table(shape.table)
                if table_md:
                    parts.append(table_md)

        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            notes = slide.notes_slide.notes_text_frame.text.strip()
            if notes:
                parts.append(f"\n> **Speaker Notes:** {notes}")

        body = "\n".join(parts).strip()
        slides.append((idx, title, body))
    return slides


def render_pptx_table(table) -> str:
    """Render a python-pptx table as a GitHub-flavored Markdown table."""
    rows = []
    for row in table.rows:
        cells = [clean_line(cell.text).replace("|", "\\|") for cell in row.cells]
        rows.append(cells)
    if not rows:
        return ""
    header = "| " + " | ".join(rows[0]) + " |"
    sep = "| " + " | ".join(["---"] * len(rows[0])) + " |"
    body_rows = ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n".join(["", header, sep, *body_rows, ""])


def extract_docx(path: Path) -> list[tuple[int, str, str]]:
    """Return list of (section_num, title, body_text) from a DOCX file."""
    try:
        from docx import Document
    except ImportError as exc:
        raise SystemExit(
            "Error: DOCX extraction requires 'python-docx'.\n"
            "Install with: pip install -r requirements.txt"
        ) from exc

    doc = Document(str(path))
    sections: list[tuple[int, str, str]] = []
    cur_title = ""
    cur_lines: list[str] = []
    idx = 0

    def flush() -> None:
        nonlocal idx, cur_title, cur_lines
        body = "\n".join(cur_lines).strip()
        if cur_title or body:
            idx += 1
            sections.append((idx, cur_title, body))
        cur_title = ""
        cur_lines = []

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue
        style_name = (para.style.name or "").lower() if para.style else ""
        if style_name.startswith("heading"):
            flush()
            cur_title = clean_line(text)
        else:
            cur_lines.append(text)

    for table in doc.tables:
        rows = []
        for row in table.rows:
            cells = [clean_line(c.text).replace("|", "\\|") for c in row.cells]
            rows.append(cells)
        if rows:
            cur_lines.append("")
            cur_lines.append("| " + " | ".join(rows[0]) + " |")
            cur_lines.append("| " + " | ".join(["---"] * len(rows[0])) + " |")
            for r in rows[1:]:
                cur_lines.append("| " + " | ".join(r) + " |")
            cur_lines.append("")

    flush()
    return sections or [(1, "", "")]


def extract_doc(path: Path) -> list[tuple[int, str, str]]:
    """Extract text from a legacy .doc file using antiword."""
    res = subprocess.run(
        ["antiword", str(path)],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        raise SystemExit(
            f"Error: Failed to extract '{path.name}' with antiword: {res.stderr.strip()}"
        )
    text = res.stdout.strip()
    title, body = split_title_and_body(text)
    return [(1, title or path.stem, body or text)]


def extract_vtt(path: Path) -> list[tuple[int, str, str]]:
    """Parse a WebVTT lecture transcript into ~5-minute timestamped chunks."""
    raw = path.read_text(encoding="utf-8", errors="replace")
    time_re = re.compile(r"^(\d{2}:\d{2}:\d{2})\.\d+\s*-->\s*")
    cues: list[tuple[int, str]] = []
    cur_sec = 0
    for line in raw.splitlines():
        s = line.strip()
        if not s or s == "WEBVTT" or s.isdigit():
            continue
        m = time_re.match(s)
        if m:
            hh, mm, ss = (int(x) for x in m.group(1).split(":"))
            cur_sec = hh * 3600 + mm * 60 + ss
            continue
        cleaned = re.sub(r"<[^>]+>", "", s).strip()
        if cleaned:
            cues.append((cur_sec, cleaned))

    if not cues:
        return [(1, "Transcript", "")]

    bucket_sec = 300
    buckets: dict[int, list[str]] = {}
    for sec, text in cues:
        b = sec // bucket_sec
        buckets.setdefault(b, []).append(text)

    sections: list[tuple[int, str, str]] = []
    for idx, b in enumerate(sorted(buckets), start=1):
        start_m = b * 5
        end_m = (b + 1) * 5
        title = f"{start_m:02d}:00 - {end_m:02d}:00"
        sections.append((idx, title, " ".join(buckets[b])))
    return sections


def clean_line(text: str) -> str:
    """Collapse internal whitespace/newlines in a single line."""
    return re.sub(r"\s+", " ", text).strip()


def split_title_and_body(text: str) -> tuple[str, str]:
    """Use the first non-empty short line as a slide/page title when plausible."""
    lines = [ln.rstrip() for ln in text.splitlines()]
    non_empty = [ln.strip() for ln in lines if ln.strip()]
    if not non_empty:
        return "", ""
    first = non_empty[0]
    if len(first) <= 120 and not first.endswith("."):
        remaining = "\n".join(non_empty[1:]).strip()
        return first, remaining
    return "", "\n".join(non_empty).strip()


def render_markdown(
    source_path: Path,
    course: str,
    kind: str,
    module: str,
    slides: list[tuple[int, str, str]],
) -> str:
    """Format extracted slides/pages into indexed Markdown with YAML frontmatter."""
    unit_label = "Slide" if kind == "slides" else "Page"
    now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    lines = [
        "---",
        f"source: {source_path.name}",
        f"course: {course}",
        f"kind: {kind}",
        f"module: {module or 'unspecified'}",
        f"total_{unit_label.lower()}s: {len(slides)}",
        f"ingested_at: {now_iso}",
        "---",
        "",
        f"# {source_path.stem}",
        "",
    ]

    for num, title, body in slides:
        lines.append(f"<!-- {unit_label.lower()}:{num} -->")
        heading = f"## {unit_label} {num}: {title}" if title else f"## {unit_label} {num}"
        lines.append(heading)
        lines.append("")
        if body:
            lines.append(body)
        else:
            lines.append("*[No extractable text on this page/slide — image or diagram only]*")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def collect_inputs(target: Path) -> list[Path]:
    """Return sorted list of supported PDF/PPTX files from a file or directory."""
    if target.is_file():
        if target.suffix.lower() not in SUPPORTED_EXTENSIONS:
            raise SystemExit(
                f"Error: Unsupported file type '{target.suffix}'. "
                f"Supported: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
            )
        return [target]
    if target.is_dir():
        files = sorted(
            p for p in target.rglob("*")
            if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS
        )
        if not files:
            raise SystemExit(f"Error: No PDF or PPTX files found under '{target}'.")
        return files
    raise SystemExit(f"Error: Input path not found: '{target}'")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert PDF/PPTX lecture slides into slide-anchored Markdown."
    )
    parser.add_argument(
        "input_path",
        type=Path,
        help="Path to a .pdf/.pptx file or a directory containing them.",
    )
    parser.add_argument(
        "--course",
        required=True,
        help="Course slug under references/ (e.g., llm-for-genai, nlp-applications).",
    )
    parser.add_argument(
        "--kind",
        choices=VALID_KINDS,
        default="slides",
        help="Target subfolder under references/<course>/ (default: slides).",
    )
    parser.add_argument(
        "--module",
        default="",
        help="Optional module label stored in YAML frontmatter (e.g., 'Module 2').",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing Markdown files with the same slug.",
    )
    parser.add_argument(
        "--reindex",
        action="store_true",
        help="Rebuild the local SQLite FTS5 search index after ingestion.",
    )
    args = parser.parse_args()

    out_dir = REFERENCES_DIR / args.course / args.kind
    out_dir.mkdir(parents=True, exist_ok=True)

    files = collect_inputs(args.input_path)
    written = 0

    for src in files:
        out_file = out_dir / f"{slugify(src.stem)}.md"
        if out_file.exists() and not args.overwrite:
            print(f"[skip] {out_file.relative_to(REPO_ROOT)} already exists (use --overwrite)")
            continue

        ext = src.suffix.lower()
        if ext == ".pdf":
            slides = extract_pdf(src)
        elif ext == ".pptx":
            slides = extract_pptx(src)
        elif ext == ".docx":
            slides = extract_docx(src)
        elif ext == ".doc":
            slides = extract_doc(src)
        else:
            slides = extract_vtt(src)

        markdown = render_markdown(src, args.course, args.kind, args.module, slides)
        out_file.write_text(markdown, encoding="utf-8")
        written += 1
        print(
            f"[ok]   {src.name} -> {out_file.relative_to(REPO_ROOT)} "
            f"({len(slides)} slides/pages)"
        )

    if args.reindex and written > 0:
        search_script = Path(__file__).resolve().parent / "search_notes.py"
        subprocess.run([sys.executable, str(search_script), "--reindex"], check=True)
    elif written > 0:
        print("Tip: run `python3 scripts/search_notes.py --reindex` to update the search index.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
