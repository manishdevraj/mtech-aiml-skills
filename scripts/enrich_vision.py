#!/usr/bin/env python3
"""Targeted Gemini Vision enrichment for M.Tech AI/ML Semester 3 course notes.

Handles ONLY two targeted tasks across the 4 allowlisted subjects:
  1. Mode `ocr`: Full OCR of scanned / low-text PDF pages listed in
     config/ocr_needed_report.md (rendered at 220 DPI via pymupdf).
  2. Mode `diagrams`: Concise technical captioning of non-boilerplate diagrams,
     flowcharts, math derivations, and plots inside `slides` and `companion_notes`.

Usage:
    python3 scripts/enrich_vision.py --mode all --dry-run
    python3 scripts/enrich_vision.py --mode ocr --subject all
    python3 scripts/enrich_vision.py --mode diagrams --subject llm-for-genai --limit 10 --rpm 12
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import random
import re
import subprocess
import sys
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parent.parent
REFERENCES_DIR = REPO_ROOT / "references"
DEFAULT_MANIFEST = REPO_ROOT / "config" / "sources_manifest.json"
DEFAULT_OCR_REPORT = REPO_ROOT / "config" / "ocr_needed_report.md"
DEFAULT_CACHE_PATH = REPO_ROOT / "index" / "vision_cache.json"

ALLOWED_SUBJECTS = (
    "conversational-ai",
    "llm-for-genai",
    "nlp-applications",
    "social-media-analytics",
)
DIAGRAM_SOURCE_TYPES = ("slides", "companion_notes")

# Diagram detection thresholds
BOILERPLATE_PAGE_RATIO = 0.25  # ignore images repeated on >25% of pages/slides
MIN_IMAGE_DIM_PX = 200         # ignore images smaller than 200x200 px
MIN_PAGE_AREA_RATIO = 0.08     # ignore images covering <8% of page/slide area
MIN_VECTOR_PATHS = 25          # flag PDF pages with >25 vector drawing paths
RENDER_DPI = 220

PROMPT_PAST_PAPER_OCR = """You are transcribing an M.Tech AI/ML university exam question paper page verbatim.
Rules:
- Transcribe EVERY word, number, option, and instruction accurately.
- Preserve question numbers as Markdown headings: `### Q1`, `### Q2a`, `### Q3(b)`, etc., and include marks inline when shown (e.g., `### Q1 [5M]`).
- Render tables as clean GitHub-flavored Markdown tables.
- Render all mathematical equations, symbols, and probabilities in clean LaTeX (`$...$` inline, `$$...$$` display).
- If a question contains a figure, graph, tree, automaton, or matrix, describe its exact values, labels, nodes, edges, and structure inline so a student can solve the problem from text alone.
- Output ONLY the transcribed Markdown content (no preamble or code fences)."""

PROMPT_SLIDE_OCR = """You are transcribing an M.Tech AI/ML lecture slide or companion note page verbatim.
Rules:
- Transcribe all visible headings, bullet hierarchy, annotations, and handwritten notes accurately.
- Render all mathematical equations, formulas, and tensor shapes in clean LaTeX (`$...$` inline, `$$...$$` display).
- Render any tables as Markdown tables.
- If the page contains a technical diagram, chart, or architecture figure, include a brief inline summary of its components and flow.
- Output ONLY the transcribed Markdown content (no preamble or code fences)."""

PROMPT_DIAGRAM_CAPTION = """Inspect this M.Tech AI/ML lecture slide or companion note visual.
If it contains ONLY decorative stock imagery, a university logo, a plain title slide, or purely text with no technical visual, reply with the exact single token:
NO_TECHNICAL_DIAGRAM

Otherwise, return ONLY a compact structured technical caption (MAX 120 words) covering:
- **Type:** (architecture diagram / flowchart / math derivation / plot / graph topology / table-figure)
- **Components:** named blocks, layers, nodes, or modules
- **Flow:** directional data/control flow (`A -> B -> C`)
- **Math/Dimensions:** exact equations, tensor shapes, or parameter counts shown
- **Axes/Metrics:** axis labels, legends, or key quantitative trends (if a plot)

Be strictly grounded in what is visibly shown. Output ONLY the structured caption or `NO_TECHNICAL_DIAGRAM`."""

OCR_ROW_RE = re.compile(
    r"^\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|\s*([^|]+)\|\s*(\d+)\s*\|"
)
FRONTMATTER_ORIG_RE = re.compile(r'^original_file:\s*"?(.+?)"?\s*$', re.MULTILINE)


@dataclass
class VisionCandidate:
    mode: str               # "ocr" or "diagrams"
    subject: str
    source_type: str
    original_file: str      # relative path e.g. raw_sources/...
    page_num: int           # 1-indexed page/slide number
    trigger: str            # "ocr_report" | "image" | "vector" | "image+vector"
    ext: str                # ".pdf" or ".pptx"


def expand_page_ranges(range_str: str) -> list[int]:
    """Parse strings like '13 (28%): 3, 6-7, 14-15, 42' into sorted page ints."""
    part = range_str.split(":", 1)[-1]
    part = re.sub(r"\[RESOLVED\]", "", part, flags=re.IGNORECASE).strip()
    pages: list[int] = []
    for token in part.split(","):
        tok = token.strip()
        if not tok:
            continue
        if "-" in tok:
            a, b = tok.split("-", 1)
            if a.strip().isdigit() and b.strip().isdigit():
                pages.extend(range(int(a.strip()), int(b.strip()) + 1))
        elif tok.isdigit():
            pages.append(int(tok))
    return sorted(set(pages))


def load_ocr_candidates(report_path: Path, subject_filter: str) -> list[VisionCandidate]:
    """Parse unresolved (file, page) candidates from config/ocr_needed_report.md."""
    if not report_path.is_file():
        return []
    candidates: list[VisionCandidate] = []
    for line in report_path.read_text(encoding="utf-8").splitlines():
        if "[RESOLVED]" in line:
            continue
        m = OCR_ROW_RE.match(line.strip())
        if not m:
            continue
        subject, source_type, orig_file, low_pages_col, _total = m.groups()
        if subject not in ALLOWED_SUBJECTS:
            continue
        if subject_filter != "all" and subject != subject_filter:
            continue
        ext = Path(orig_file).suffix.lower()
        for pnum in expand_page_ranges(low_pages_col):
            candidates.append(
                VisionCandidate(
                    mode="ocr",
                    subject=subject,
                    source_type=source_type,
                    original_file=orig_file,
                    page_num=pnum,
                    trigger="ocr_report",
                    ext=ext,
                )
            )
    return candidates


def detect_pdf_diagram_pages(pdf_path: Path) -> list[tuple[int, str]]:
    """Return [(page_num, trigger), ...] for diagram-bearing pages in a PDF."""
    import pymupdf

    results: list[tuple[int, str]] = []
    with pymupdf.open(str(pdf_path)) as doc:
        total_pages = len(doc)
        if total_pages == 0:
            return results

        # Pass 1: fast PDF object table scan (no image decompression/hashing)
        xref_page_counts: Counter[int] = Counter()
        page_candidates: dict[int, list[int]] = {}
        for idx, page in enumerate(doc, start=1):
            seen_on_page: set[int] = set()
            qualifying: list[int] = []
            for img in page.get_images(full=False):
                xref, _smask, w, h = img[0], img[1], img[2], img[3]
                if xref not in seen_on_page:
                    xref_page_counts[xref] += 1
                    seen_on_page.add(xref)
                if w >= MIN_IMAGE_DIM_PX and h >= MIN_IMAGE_DIM_PX:
                    qualifying.append(xref)
            page_candidates[idx] = qualifying

        max_allowed_pages = max(1, int(total_pages * BOILERPLATE_PAGE_RATIO))
        boilerplate_xrefs = {
            xref for xref, cnt in xref_page_counts.items()
            if total_pages >= 4 and cnt > max_allowed_pages
        }

        # Pass 2: check area ratio only on non-boilerplate >=200x200 xrefs, else vector paths
        for idx, page in enumerate(doc, start=1):
            page_area = max(1.0, float(page.rect.get_area()))
            non_bp = [x for x in page_candidates[idx] if x not in boilerplate_xrefs]
            has_diagram_img = False
            if non_bp:
                # Single get_image_info(hashes=False, xrefs=False) avoids decompressing streams
                for info in page.get_image_info(hashes=False, xrefs=False):
                    w = int(info.get("width", 0))
                    h = int(info.get("height", 0))
                    bbox = info.get("bbox")
                    if w < MIN_IMAGE_DIM_PX or h < MIN_IMAGE_DIM_PX or not bbox:
                        continue
                    area_ratio = abs((bbox[2] - bbox[0]) * (bbox[3] - bbox[1])) / page_area
                    if area_ratio >= MIN_PAGE_AREA_RATIO:
                        has_diagram_img = True
                        break
            if has_diagram_img:
                results.append((idx, "image"))
                continue

            drawing_count = len(page.get_cdrawings())
            if drawing_count > MIN_VECTOR_PATHS:
                results.append((idx, "vector"))

    return results


def detect_pptx_diagram_slides(pptx_path: Path) -> list[tuple[int, str]]:
    """Return [(slide_num, trigger), ...] for diagram-bearing slides in a PPTX."""
    from PIL import Image
    from pptx import Presentation

    prs = Presentation(str(pptx_path))
    total_slides = len(prs.slides)
    if total_slides == 0:
        return []

    slide_area = max(1.0, float(prs.slide_width * prs.slide_height))

    # Pass 1: hash picture blobs across slides to filter boilerplate logos (>25% of slides)
    blob_slide_counts: Counter[str] = Counter()
    slide_pics: dict[int, list[tuple[str, bytes, float]]] = defaultdict(list)

    for idx, slide in enumerate(prs.slides, start=1):
        seen_hashes: set[str] = set()
        for shape in slide.shapes:
            try:
                img = shape.image
                blob = img.blob
            except Exception:
                continue
            h = hashlib.sha256(blob).hexdigest()
            if h not in seen_hashes:
                blob_slide_counts[h] += 1
                seen_hashes.add(h)
            area_ratio = float(shape.width * shape.height) / slide_area
            slide_pics[idx].append((h, blob, area_ratio))

    max_allowed = max(1, int(total_slides * BOILERPLATE_PAGE_RATIO))
    boilerplate_hashes = {
        h for h, cnt in blob_slide_counts.items()
        if total_slides >= 4 and cnt > max_allowed
    }

    # Pass 2: check pixel dimensions >= 200x200 and area >= 8%
    results: list[tuple[int, str]] = []
    for idx in range(1, total_slides + 1):
        for h, blob, area_ratio in slide_pics.get(idx, []):
            if h in boilerplate_hashes or area_ratio < MIN_PAGE_AREA_RATIO:
                continue
            try:
                with Image.open(io.BytesIO(blob)) as im:
                    w, height = im.size
            except Exception:
                continue
            if w >= MIN_IMAGE_DIM_PX and height >= MIN_IMAGE_DIM_PX:
                results.append((idx, "image"))
                break
    return results


def load_diagram_candidates(manifest_path: Path, subject_filter: str) -> list[VisionCandidate]:
    """Scan manifest PDF/PPTX files in slides & companion_notes for technical diagrams."""
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    candidates: list[VisionCandidate] = []
    for entry in manifest.get("files", []):
        subject = entry["subject"]
        source_type = entry["source_type"]
        if subject not in ALLOWED_SUBJECTS or source_type not in DIAGRAM_SOURCE_TYPES:
            continue
        if subject_filter != "all" and subject != subject_filter:
            continue
        if entry.get("duplicate_of") is not None:
            continue

        rel_path = entry["relative_path"]
        src_path = REPO_ROOT / rel_path
        ext = src_path.suffix.lower()
        if not src_path.is_file() or ext not in {".pdf", ".pptx"}:
            continue

        hits = (
            detect_pdf_diagram_pages(src_path)
            if ext == ".pdf"
            else detect_pptx_diagram_slides(src_path)
        )
        for pnum, trigger in hits:
            candidates.append(
                VisionCandidate(
                    mode="diagrams",
                    subject=subject,
                    source_type=source_type,
                    original_file=rel_path,
                    page_num=pnum,
                    trigger=trigger,
                    ext=ext,
                )
            )
    return candidates


def render_candidate_png(candidate: VisionCandidate) -> bytes:
    """Render a PDF page at 220 DPI or composite non-boilerplate PPTX diagram images to PNG."""
    src_path = REPO_ROOT / candidate.original_file
    if candidate.ext == ".pdf":
        import pymupdf
        with pymupdf.open(str(src_path)) as doc:
            page = doc[candidate.page_num - 1]
            return page.get_pixmap(dpi=RENDER_DPI).tobytes("png")

    # PPTX: extract non-boilerplate qualifying images on the slide and composite vertically
    from PIL import Image
    from pptx import Presentation

    prs = Presentation(str(src_path))
    slide_area = max(1.0, float(prs.slide_width * prs.slide_height))
    slide = prs.slides[candidate.page_num - 1]

    pil_images: list[Image.Image] = []
    for shape in slide.shapes:
        if (float(shape.width * shape.height) / slide_area) < MIN_PAGE_AREA_RATIO:
            continue
        try:
            blob = shape.image.blob
            im = Image.open(io.BytesIO(blob)).convert("RGB")
        except Exception:
            continue
        if im.width >= MIN_IMAGE_DIM_PX and im.height >= MIN_IMAGE_DIM_PX:
            pil_images.append(im)

    if not pil_images:
        raise RuntimeError(f"No renderable diagram image found on {candidate.original_file} slide {candidate.page_num}")

    if len(pil_images) == 1:
        buf = io.BytesIO()
        pil_images[0].save(buf, format="PNG")
        return buf.getvalue()

    max_w = max(im.width for im in pil_images)
    total_h = sum(im.height for im in pil_images) + 16 * (len(pil_images) - 1)
    canvas = Image.new("RGB", (max_w, total_h), (255, 255, 255))
    y = 0
    for im in pil_images:
        canvas.paste(im, (0, y))
        y += im.height + 16
    buf = io.BytesIO()
    canvas.save(buf, format="PNG")
    return buf.getvalue()


def build_origin_to_md_map() -> dict[str, Path]:
    """Map manifest original_file -> ingested Markdown path in references/."""
    mapping: dict[str, Path] = {}
    for subj in ALLOWED_SUBJECTS:
        for stype in ("slides", "companion_notes", "past_papers"):
            folder = REFERENCES_DIR / subj / stype
            if not folder.is_dir():
                continue
            for md in folder.glob("*.md"):
                head = md.read_text(encoding="utf-8", errors="replace")[:1200]
                m = FRONTMATTER_ORIG_RE.search(head)
                if m:
                    mapping[m.group(1).strip()] = md
    return mapping


def merge_ocr_into_markdown(md_path: Path, page_num: int, ocr_text: str) -> bool:
    """Replace the body of ## [Page N] / ## [Slide N] with <!-- vision-ocr --> content."""
    content = md_path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"(^##\s+\[(?:Page|Slide)\s+{page_num}\]\s*\n)(.*?)(?=^##\s+\[(?:Page|Slide)\s+\d+\]|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    m = pattern.search(content)
    if not m:
        return False
    replacement_body = f"\n<!-- vision-ocr -->\n{ocr_text.strip()}\n<!-- /vision-ocr -->\n\n"
    new_content = content[: m.start(2)] + replacement_body + content[m.end(2) :]
    md_path.write_text(new_content, encoding="utf-8")
    return True


def merge_diagram_into_markdown(md_path: Path, page_num: int, caption: str) -> bool:
    """Append or replace idempotent <!-- vision-diagram --> blockquote in ## [Slide/Page N]."""
    content = md_path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"(^##\s+\[(?:Page|Slide)\s+{page_num}\]\s*\n)(.*?)(?=^##\s+\[(?:Page|Slide)\s+\d+\]|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    m = pattern.search(content)
    if not m:
        return False

    section_body = m.group(2)
    # Remove any previous vision-diagram block for idempotency
    section_body = re.sub(
        r"\n*<!-- vision-diagram -->.*?<!-- /vision-diagram -->\n*",
        "\n",
        section_body,
        flags=re.DOTALL,
    ).rstrip()

    quoted_lines = [f"> {ln}" if ln.strip() else ">" for ln in caption.strip().splitlines()]
    block = (
        "\n\n<!-- vision-diagram -->\n"
        "> **[Diagram Description]**\n"
        + "\n".join(quoted_lines)
        + "\n<!-- /vision-diagram -->\n\n"
    )
    new_content = content[: m.start(2)] + section_body + block + content[m.end(2) :]
    md_path.write_text(new_content, encoding="utf-8")
    return True


def mark_ocr_report_resolved(report_path: Path, resolved_by_file: dict[str, set[int]]) -> None:
    """Mark fully resolved PDF rows in config/ocr_needed_report.md with [RESOLVED]."""
    if not report_path.is_file() or not resolved_by_file:
        return
    out_lines: list[str] = []
    for line in report_path.read_text(encoding="utf-8").splitlines():
        m = OCR_ROW_RE.match(line.strip())
        if m and "[RESOLVED]" not in line:
            subject, source_type, orig_file, low_col, total = m.groups()
            needed = set(expand_page_ranges(low_col))
            done = resolved_by_file.get(orig_file, set())
            if needed and needed.issubset(done):
                out_lines.append(
                    f"| `{subject}` | `{source_type}` | `{orig_file}` | {low_col.strip()} [RESOLVED] | {total} |"
                )
                continue
        out_lines.append(line)
    report_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")


def load_cache(cache_path: Path) -> dict[str, dict[str, str]]:
    if not cache_path.is_file():
        return {}
    try:
        return json.loads(cache_path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_cache(cache_path: Path, cache: dict[str, dict[str, str]]) -> None:
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(cache, indent=2) + "\n", encoding="utf-8")


def call_gemini_with_backoff(
    client,
    model: str,
    prompt: str,
    png_bytes: bytes,
    max_retries: int = 5,
) -> str:
    """Call Gemini Vision API with exponential backoff on HTTP 429 / 5xx errors."""
    from google.genai import types

    part = types.Part.from_bytes(data=png_bytes, mime_type="image/png")
    for attempt in range(max_retries):
        try:
            resp = client.models.generate_content(
                model=model,
                contents=[prompt, part],
            )
            return (resp.text or "").strip()
        except Exception as exc:
            err_str = str(exc)
            is_retryable = any(
                code in err_str
                for code in ("429", "RESOURCE_EXHAUSTED", "500", "502", "503", "504", "UNAVAILABLE")
            )
            if not is_retryable or attempt == max_retries - 1:
                raise
            sleep_s = (2 ** attempt) * 2.0 + random.uniform(0.2, 1.0)
            print(f"  [retry {attempt + 1}/{max_retries}] transient error, sleeping {sleep_s:.1f}s...", file=sys.stderr)
            time.sleep(sleep_s)
    return ""


def prompt_for_candidate(candidate: VisionCandidate) -> str:
    if candidate.mode == "ocr":
        if candidate.source_type == "past_papers":
            return PROMPT_PAST_PAPER_OCR
        return PROMPT_SLIDE_OCR
    return PROMPT_DIAGRAM_CAPTION


def print_dry_run_summary(candidates: list[VisionCandidate]) -> None:
    counts: dict[str, dict[str, int]] = {
        s: {"ocr": 0, "diagrams": 0, "img": 0, "vec": 0, "both": 0}
        for s in ALLOWED_SUBJECTS
    }
    for c in candidates:
        counts[c.subject][c.mode] += 1
        if c.mode == "diagrams":
            if c.trigger == "image":
                counts[c.subject]["img"] += 1
            elif c.trigger == "vector":
                counts[c.subject]["vec"] += 1
            elif c.trigger == "image+vector":
                counts[c.subject]["both"] += 1

    print("Dry-Run Candidate Page Counts (no API calls made):\n")
    header = (
        f"{'Subject':<25} {'OCR Pages':>10} {'Diagram Pages':>15} "
        f"{'(img / vec / both)':>20} {'Total':>8}"
    )
    print(header)
    print("-" * len(header))
    tot_ocr = tot_diag = 0
    for subj in ALLOWED_SUBJECTS:
        c = counts[subj]
        tot_ocr += c["ocr"]
        tot_diag += c["diagrams"]
        breakdown = f"({c['img']} / {c['vec']} / {c['both']})"
        print(
            f"{subj:<25} {c['ocr']:>10} {c['diagrams']:>15} "
            f"{breakdown:>20} {c['ocr'] + c['diagrams']:>8}"
        )
    print("-" * len(header))
    print(f"{'TOTAL':<25} {tot_ocr:>10} {tot_diag:>15} {'':>20} {tot_ocr + tot_diag:>8}")


def main() -> int:
    load_dotenv(REPO_ROOT / ".env", override=True)

    parser = argparse.ArgumentParser(
        description="Targeted Gemini Vision OCR and technical diagram captioning."
    )
    parser.add_argument(
        "--mode",
        choices=("ocr", "diagrams", "all"),
        default="all",
        help="Enrichment mode: ocr, diagrams, or all (default: all).",
    )
    parser.add_argument(
        "--subject",
        choices=(*ALLOWED_SUBJECTS, "all"),
        default="all",
        help="Target subject slug or 'all' (default: all).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print candidate page counts per subject x mode without calling Gemini API.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Process at most N uncached API calls (0 = no limit).",
    )
    parser.add_argument(
        "--rpm",
        type=float,
        default=12.0,
        help="Max requests per minute throttle for live API calls (default: 12).",
    )
    parser.add_argument(
        "--reindex",
        action="store_true",
        help="Rebuild index/study_index.db via scripts/build_index.py after merging.",
    )
    args = parser.parse_args()

    candidates: list[VisionCandidate] = []
    if args.mode in ("ocr", "all"):
        candidates.extend(load_ocr_candidates(DEFAULT_OCR_REPORT, args.subject))
    if args.mode in ("diagrams", "all"):
        candidates.extend(load_diagram_candidates(DEFAULT_MANIFEST, args.subject))

    if args.dry_run:
        print_dry_run_summary(candidates)
        return 0

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(
            "Error: GEMINI_API_KEY not set. Add it to .env or export it in your environment."
        )
    model_name = os.getenv("GEMINI_VISION_MODEL", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite"

    from google import genai
    client = genai.Client(api_key=api_key)

    cache = load_cache(DEFAULT_CACHE_PATH)
    origin_to_md = build_origin_to_md_map()

    min_interval = 60.0 / max(0.1, args.rpm)
    last_call_ts = 0.0
    api_calls_made = 0

    stats = {
        s: {"ocr_done": 0, "diag_captioned": 0, "diag_skipped": 0, "cache_hits": 0}
        for s in ALLOWED_SUBJECTS
    }
    resolved_ocr_by_file: dict[str, set[int]] = defaultdict(set)

    for cand in candidates:
        md_path = origin_to_md.get(cand.original_file)
        if md_path is None:
            print(f"[warn] No ingested Markdown found for {cand.original_file}", file=sys.stderr)
            continue

        png_bytes = render_candidate_png(cand)
        img_hash = hashlib.sha256(png_bytes).hexdigest()
        cache_key = f"{img_hash}:{cand.mode}"

        if cache_key in cache:
            text = cache[cache_key]["response"]
            stats[cand.subject]["cache_hits"] += 1
        else:
            if args.limit > 0 and api_calls_made >= args.limit:
                continue
            elapsed = time.monotonic() - last_call_ts
            if last_call_ts > 0 and elapsed < min_interval:
                time.sleep(min_interval - elapsed)

            prompt = prompt_for_candidate(cand)
            text = call_gemini_with_backoff(client, model_name, prompt, png_bytes)
            last_call_ts = time.monotonic()
            api_calls_made += 1

            cache[cache_key] = {
                "model": model_name,
                "mode": cand.mode,
                "subject": cand.subject,
                "file": cand.original_file,
                "page": str(cand.page_num),
                "response": text,
            }
            save_cache(DEFAULT_CACHE_PATH, cache)

        if cand.mode == "ocr":
            if merge_ocr_into_markdown(md_path, cand.page_num, text):
                stats[cand.subject]["ocr_done"] += 1
                resolved_ocr_by_file[cand.original_file].add(cand.page_num)
        else:
            if "NO_TECHNICAL_DIAGRAM" in text.strip().upper():
                stats[cand.subject]["diag_skipped"] += 1
            elif merge_diagram_into_markdown(md_path, cand.page_num, text):
                stats[cand.subject]["diag_captioned"] += 1

    if resolved_ocr_by_file:
        mark_ocr_report_resolved(DEFAULT_OCR_REPORT, resolved_ocr_by_file)

    print(f"\nVision Enrichment Summary (model={model_name}, live API calls={api_calls_made}):\n")
    header = (
        f"{'Subject':<25} {'OCR Done':>10} {'Diagrams':>10} "
        f"{'Skipped':>10} {'Cache Hits':>12}"
    )
    print(header)
    print("-" * len(header))
    for subj in ALLOWED_SUBJECTS:
        s = stats[subj]
        print(
            f"{subj:<25} {s['ocr_done']:>10} {s['diag_captioned']:>10} "
            f"{s['diag_skipped']:>10} {s['cache_hits']:>12}"
        )

    if args.reindex:
        subprocess.run([sys.executable, str(REPO_ROOT / "scripts" / "build_index.py")], check=True)
    else:
        print("\nTip: run `python3 scripts/build_index.py` to refresh index/study_index.db.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
