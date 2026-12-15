#!/usr/bin/env python3
"""Deterministic corpus ingestion driven by config/sources_manifest.json.

Reads every non-duplicate entry for the 4 allowlisted subjects, extracts text
from .pdf, .pptx (including speaker notes), .docx, .doc, and .md/.txt, writes
location-anchored Markdown to references/<subject>/<source_type>/<slug>.md,
and logs low-text PDF pages (<40 chars) to config/ocr_needed_report.md.

Usage:
    python3 scripts/ingest_corpus.py
    python3 scripts/ingest_corpus.py --force
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = REPO_ROOT / "config" / "sources_manifest.json"
DEFAULT_OCR_REPORT = REPO_ROOT / "config" / "ocr_needed_report.md"
REFERENCES_DIR = REPO_ROOT / "references"

ALLOWED_SUBJECTS = (
    "conversational-ai",
    "llm-for-genai",
    "nlp-applications",
    "social-media-analytics",
)
SOURCE_TYPES = ("slides", "companion_notes", "past_papers")
MIN_PDF_PAGE_CHARS = 40

# Question detection regexes for past question papers
QUESTION_LINE_RE = re.compile(
    r"^(?:Q\.?\s*(\d+)\s*(?:\(([a-z]|[ivx]+)\)|([a-z]))?|(\d+)\s*\(([a-z])\))\s*[\.\):\-]?\s*(.*)$",
    re.IGNORECASE,
)
MARKS_RE = re.compile(
    r"(?:\[\s*(\d+(?:\.\d+)?)\s*(?:M|Marks?|Pts?)\s*\]|\(\s*(\d+(?:\.\d+)?)\s*(?:M|Marks?|Pts?)\s*\))",
    re.IGNORECASE,
)
FRONTMATTER_SHA_RE = re.compile(r"^sha256:\s*([a-f0-9]+)\s*$", re.MULTILINE)


def slugify(name: str) -> str:
    stem = name.strip().lower()
    stem = re.sub(r"[^a-z0-9]+", "-", stem)
    return stem.strip("-") or "document"


def clean_line(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def extract_pdf(path: Path) -> tuple[list[tuple[int, str]], list[int]]:
    """Return ([(page_num, text), ...], low_text_pages)."""
    import pymupdf

    pages: list[tuple[int, str]] = []
    low_text_pages: list[int] = []
    with pymupdf.open(str(path)) as doc:
        for idx, page in enumerate(doc, start=1):
            text = (page.get_text("text") or "").strip()
            if len(text) < MIN_PDF_PAGE_CHARS:
                low_text_pages.append(idx)
            pages.append((idx, text))
    return pages, low_text_pages


def render_pptx_table(table) -> str:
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


def extract_pptx(path: Path) -> list[tuple[int, str]]:
    """Return [(slide_num, text), ...] including tables and speaker notes."""
    from pptx import Presentation

    prs = Presentation(str(path))
    slides: list[tuple[int, str]] = []
    for idx, slide in enumerate(prs.slides, start=1):
        parts: list[str] = []
        if slide.shapes.title and slide.shapes.title.text:
            title = clean_line(slide.shapes.title.text)
            if title:
                parts.append(f"**{title}**")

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
                tbl = render_pptx_table(shape.table)
                if tbl:
                    parts.append(tbl)

        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            notes = slide.notes_slide.notes_text_frame.text.strip()
            if notes:
                parts.append(f"\n> **Speaker Notes:** {notes}")

        slides.append((idx, "\n".join(parts).strip()))
    return slides


def extract_docx(path: Path) -> list[tuple[int, str]]:
    """Extract paragraphs and tables from a .docx file as a single page or section list."""
    from docx import Document

    doc = Document(str(path))
    lines: list[str] = []
    for para in doc.paragraphs:
        text = para.text.strip()
        if text:
            lines.append(text)
    for table in doc.tables:
        rows = []
        for row in table.rows:
            cells = [clean_line(c.text).replace("|", "\\|") for c in row.cells]
            rows.append(cells)
        if rows:
            lines.append("")
            lines.append("| " + " | ".join(rows[0]) + " |")
            lines.append("| " + " | ".join(["---"] * len(rows[0])) + " |")
            for r in rows[1:]:
                lines.append("| " + " | ".join(r) + " |")
            lines.append("")
    return [(1, "\n".join(lines).strip())]


def extract_doc(path: Path) -> list[tuple[int, str]]:
    """Extract text from legacy .doc via antiword."""
    res = subprocess.run(["antiword", str(path)], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"antiword failed on {path}: {res.stderr.strip()}")
    return [(1, res.stdout.strip())]


def extract_text_file(path: Path) -> list[tuple[int, str]]:
    return [(1, path.read_text(encoding="utf-8", errors="replace").strip())]


def tag_pyq_questions(text: str) -> str:
    """Inject ### Q<N> [XM] headings for detected question lines in past papers."""
    out_lines: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            out_lines.append("")
            continue
        m = QUESTION_LINE_RE.match(line)
        if m:
            qnum = m.group(1) or m.group(4)
            sub = m.group(2) or m.group(3) or m.group(5) or ""
            rest = (m.group(6) or "").strip()
            # Guard against false positives like years ("2026 ...") or tiny numbers without Q prefix
            if qnum and int(qnum) <= 30:
                marks_match = MARKS_RE.search(line)
                marks_tag = ""
                if marks_match:
                    val = marks_match.group(1) or marks_match.group(2)
                    marks_tag = f" [{val}M]"
                q_label = f"Q{qnum}{sub.lower()}"
                out_lines.append("")
                out_lines.append(f"### {q_label}{marks_tag}")
                out_lines.append(rest if rest else line)
                continue
        out_lines.append(line)
    return "\n".join(out_lines).strip()


def format_markdown(
    subject: str,
    source_type: str,
    original_file: str,
    sha256: str,
    ext: str,
    pages: list[tuple[int, str]],
) -> str:
    """Render YAML frontmatter + location-anchored Markdown."""
    use_slide_marker = (ext in {".pptx", ".ppt"}) or (source_type == "slides")
    marker_kind = "Slide" if use_slide_marker else "Page"
    title = Path(original_file).stem

    lines = [
        "---",
        f"subject: {subject}",
        f"source_type: {source_type}",
        f'original_file: "{original_file}"',
        f"sha256: {sha256}",
        f"page_count: {len(pages)}",
        "---",
        "",
        f"# {title}",
        "",
    ]

    for num, body in pages:
        lines.append(f"## [{marker_kind} {num}]")
        lines.append("")
        if body:
            if source_type == "past_papers":
                lines.append(tag_pyq_questions(body))
            else:
                lines.append(body)
        else:
            lines.append("*[No extractable text on this page/slide — image or scanned content]*")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def is_unchanged(out_file: Path, expected_sha: str) -> bool:
    if not out_file.exists():
        return False
    head = out_file.read_text(encoding="utf-8", errors="replace")[:1000]
    m = FRONTMATTER_SHA_RE.search(head)
    return bool(m and m.group(1) == expected_sha)


def compress_page_ranges(pages: list[int]) -> str:
    if not pages:
        return ""
    ranges: list[str] = []
    start = prev = pages[0]
    for p in pages[1:]:
        if p == prev + 1:
            prev = p
        else:
            ranges.append(f"{start}" if start == prev else f"{start}-{prev}")
            start = prev = p
    ranges.append(f"{start}" if start == prev else f"{start}-{prev}")
    return ", ".join(ranges)


def write_ocr_report(report_path: Path, ocr_entries: list[dict[str, object]]) -> None:
    now_iso = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    lines = [
        "# OCR Needed Report",
        "",
        f"> Generated: `{now_iso}`  ",
        f"> Threshold: PDF pages with fewer than **{MIN_PDF_PAGE_CHARS} characters** of extracted text.",
        "",
    ]
    if not ocr_entries:
        lines.append("No low-text or scanned PDF pages were detected.")
    else:
        lines.append(
            f"Detected **{len(ocr_entries)}** PDF file(s) with one or more low-text pages "
            "(may be scanned pages, title/divider slides, or diagram-only slides):"
        )
        lines.append("")
        lines.append("| Subject | Source Type | File | Low-Text Pages | Total Pages |")
        lines.append("|---|---|---|---|---:|")
        for item in ocr_entries:
            low_pages = item["low_text_pages"]
            pct = round(100 * len(low_pages) / max(1, int(item["total_pages"])))
            lines.append(
                f"| `{item['subject']}` | `{item['source_type']}` | `{item['original_file']}` | "
                f"{len(low_pages)} ({pct}%): {compress_page_ranges(low_pages)} | {item['total_pages']} |"
            )
    lines.append("")
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Ingest non-duplicate files from config/sources_manifest.json into references/."
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=DEFAULT_MANIFEST,
        help="Path to sources_manifest.json (default: config/sources_manifest.json).",
    )
    parser.add_argument(
        "--ocr-report",
        type=Path,
        default=DEFAULT_OCR_REPORT,
        help="Path to OCR report Markdown (default: config/ocr_needed_report.md).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Re-ingest all files even if unchanged.",
    )
    args = parser.parse_args()

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    entries = manifest.get("files", [])

    # Track output paths to prevent slug collisions within the same subject/source_type
    used_slugs: dict[tuple[str, str], set[str]] = defaultdict(set)
    counts_written: dict[str, dict[str, int]] = {
        s: {t: 0 for t in SOURCE_TYPES} for s in ALLOWED_SUBJECTS
    }
    counts_skipped: dict[str, dict[str, int]] = {
        s: {t: 0 for t in SOURCE_TYPES} for s in ALLOWED_SUBJECTS
    }
    ocr_entries: list[dict[str, object]] = []
    errors: list[str] = []

    for entry in entries:
        subject = entry["subject"]
        source_type = entry["source_type"]
        if subject not in ALLOWED_SUBJECTS or source_type not in SOURCE_TYPES:
            continue
        if entry.get("duplicate_of") is not None:
            continue

        rel_path = entry["relative_path"]
        src_path = REPO_ROOT / rel_path
        if not src_path.exists():
            errors.append(f"Missing source file: {rel_path}")
            continue

        ext = src_path.suffix.lower()
        base_slug = slugify(src_path.stem)
        slug = base_slug
        if slug in used_slugs[(subject, source_type)]:
            slug = f"{base_slug}-{entry['sha256'][:6]}"
        used_slugs[(subject, source_type)].add(slug)

        out_dir = REFERENCES_DIR / subject / source_type
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / f"{slug}.md"

        # Check idempotency (still scan PDF pages for OCR report if needed only when writing or --force)
        if not args.force and is_unchanged(out_file, entry["sha256"]):
            counts_skipped[subject][source_type] += 1
            if ext == ".pdf":
                _, low_pages = extract_pdf(src_path)
                if low_pages:
                    import pymupdf
                    with pymupdf.open(str(src_path)) as d:
                        total_p = len(d)
                    ocr_entries.append(
                        {
                            "subject": subject,
                            "source_type": source_type,
                            "original_file": rel_path,
                            "low_text_pages": low_pages,
                            "total_pages": total_p,
                        }
                    )
            continue

        try:
            if ext == ".pdf":
                pages, low_pages = extract_pdf(src_path)
                if low_pages:
                    ocr_entries.append(
                        {
                            "subject": subject,
                            "source_type": source_type,
                            "original_file": rel_path,
                            "low_text_pages": low_pages,
                            "total_pages": len(pages),
                        }
                    )
            elif ext == ".pptx":
                pages = extract_pptx(src_path)
            elif ext == ".docx":
                pages = extract_docx(src_path)
            elif ext == ".doc":
                pages = extract_doc(src_path)
            elif ext in {".md", ".txt"}:
                pages = extract_text_file(src_path)
            else:
                errors.append(f"Unsupported extension '{ext}' for {rel_path}")
                continue

            md = format_markdown(
                subject=subject,
                source_type=source_type,
                original_file=rel_path,
                sha256=entry["sha256"],
                ext=ext,
                pages=pages,
            )
            out_file.write_text(md, encoding="utf-8")
            counts_written[subject][source_type] += 1
        except Exception as exc:
            errors.append(f"Failed to ingest {rel_path}: {exc}")

    write_ocr_report(args.ocr_report, ocr_entries)

    # Print summary table
    header = f"{'Subject':<25} {'slides':>10} {'companion_notes':>17} {'past_papers':>13} {'Total':>8}"
    print("Ingestion Summary (converted / total active):")
    print(header)
    print("-" * len(header))
    grand_total = 0
    for subject in ALLOWED_SUBJECTS:
        row_tot = 0
        cols = []
        for stype in SOURCE_TYPES:
            n = counts_written[subject][stype] + counts_skipped[subject][stype]
            row_tot += n
            cols.append(str(n))
        grand_total += row_tot
        print(f"{subject:<25} {cols[0]:>10} {cols[1]:>17} {cols[2]:>13} {row_tot:>8}")
    print("-" * len(header))
    print(f"{'TOTAL':<25} {'':>10} {'':>17} {'':>13} {grand_total:>8}")

    total_written = sum(sum(v.values()) for v in counts_written.values())
    total_skipped = sum(sum(v.values()) for v in counts_skipped.values())
    print(f"\nWritten: {total_written} | Unchanged (skipped): {total_skipped} | OCR-flagged PDFs: {len(ocr_entries)}")
    print(f"OCR report written to: {args.ocr_report.relative_to(REPO_ROOT) if args.ocr_report.is_relative_to(REPO_ROOT) else args.ocr_report}")

    if errors:
        print("\nErrors:")
        for err in errors:
            print(f"  - {err}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
