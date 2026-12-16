---
name: study-plan-creator
description: >-
  Build marks-maximizing, day-by-day study plans for M.Tech AI/ML Semester 3
  Midterm (closed-book) and Endsem (open-book, watermarked lecture slides only)
  exams across conversational-ai, llm-for-genai, nlp-applications, and
  social-media-analytics. Prioritizes modules by PYQ ROI, builds Endsem Slide
  Locator Maps, flags companion-note/PYQ gaps not on slides, and adds strictly
  non-hallucinated optional YouTube deep dives. Not for concept lectures (use
  concept-tutor), standalone PYQ audits (use pyq-analyzer), interactive exam
  practice (use exam-drill), oral viva prep (use viva-coach), or single-module
  formula sheets (use cheatsheet-builder).
---

# Study Plan Creator

Build high-ROI, exam-format-aware study schedules strictly grounded in `references/` for the 4 allowlisted subjects (`conversational-ai`, `llm-for-genai`, `nlp-applications`, `social-media-analytics`). Cite every claim as `[<subject>/<source_type>/<file>, Slide/Page N]`, tag external bridges `[Outside Notes]`, and never bulk-read `references/`. Load `./templates.md` only when formatting the final plan.

## Step 1: Intake (Ask Once If Missing)

Collect any missing parameters in one concise question before planning:
- **Subject(s):** One or more of the 4 allowlisted slugs.
- **Exam Type:** `midterm` (closed-book) OR `endsem` (open-book — watermarked lecture slides ONLY).
- **Timeline & Budget:** Exam date (or days remaining) and daily study hours.
- **Syllabus Cutoff:** e.g., Sessions 1–8 for Midterm, full syllabus for Endsem.

## Step 2: ROI Prioritization (Mandatory Tool Calls)

> **Path Resolution:** Use relative paths from the repo/skill root (`./templates.md`, `references/`, `memory/weak-topics.md`, `scripts/search_notes.py`). In a plugin sandbox where `references/` is not in `.`, resolve from the plugin root (`${CLAUDE_SKILL_DIR}/../..`).

For each requested subject (never bulk-read `references/`):
1. Read `references/<subject>/pyq-index.md`, `references/<subject>/syllabus-index.md`, and `memory/weak-topics.md`.
2. Query `scripts/search_notes.py` across `past_papers`, `slides`, and `companion_notes` to verify marks weights, recurring stems, and slide coverage:
   ```bash
   python3 scripts/search_notes.py --subject <slug> --source-type past_papers --query "<module>" --top-k 8
   python3 scripts/search_notes.py --subject <slug> --source-type slides --query "<module>" --top-k 6
   python3 scripts/search_notes.py --subject <slug> --source-type companion_notes --query "<module>" --top-k 6
   ```
   *(If shell execution or `index/study_index.db` is unavailable, use `references/<subject>/pyq-index.md` and `references/<subject>/syllabus-index.md` to select and read only the relevant Markdown files directly.)*
3. Classify modules into three ROI tiers:
   - **Tier 1:** High-frequency / high-marks PYQ hotspots + `Open` items in `memory/weak-topics.md`.
   - **Tier 2:** Core concepts and likely exam variations.
   - **Tier 3:** Low-weight or peripheral topics (skim only).
4. **Midterm Scope Gate:** When operating in `midterm` mode, prioritize Midsem PYQs first. If `past_papers` also contains Endsem/Comprehensive papers, cross-check each question against the currently indexed `slides` and `companion_notes`—include questions that map to indexed midterm modules, and explicitly exclude or tag unindexed topics as `[Deferred — Post-Midsem]` so no out-of-syllabus material enters a midterm study plan.

## Step 3: Build Mode-Specific Plan (Use `./templates.md`)

### Mode A — Midterm (`closed-book`)
- Day-by-day schedule heavily weighted toward **Tier 1** + `memory/weak-topics.md` gaps + **spaced-repetition buffer days**.
- For every scheduled module include:
  - **Must-Memorize Key Concepts** (grounded citations).
  - **Priority Slides** (`[<file>, Slide N]`).
  - **Closed-Book Formula & Derivation Drill List** (exact course notation + variable meanings).
  - **PYQ Practice Targets** (`[<paper>, Page N / Q#]`).
- Embed **timed closed-book active-recall checkpoints** (no peeking at notes).

### Mode B — Endsem (`open-book-slides-only`)
- Day-by-day schedule prioritizing **application, numericals, trade-off/architecture design questions, and cross-module synthesis** (minimize rote memorization).
- **Watermarked Slide Locator Map:** Compact lookup table (`Topic / Formula / Algorithm | Exact Slide File & Slide # | 1-Line Cue`) designed for **<15-second** exam-hall lookup.
- **Companion-Notes / PYQ Gap Alert (Critical):** Explicitly list formulas, edge cases, or worked steps present in `companion_notes` or `past_papers` that are *missing or under-explained* in `slides` — mark each **Must Memorize (Not on Watermarked Slides)** with exact citations.
- **Open-Book Mock Blocks:** Timed PYQ solving drills restricting the student strictly to watermarked slides.

## Step 4: Optional YouTube Deep-Dive Rules (Anti-Hallucination)

- Recommend sparingly: **max 1–2 per Tier 1 conceptually heavy topic** (e.g., Attention/KV-cache/LoRA/RLHF, Dialogue State Tracking, BPE/NER/RAG reranking, Modularity/PageRank).
- Tag every entry **`[Outside Notes — Optional Deep Dive]`** with a **15–20 min timebox**.
- **NEVER invent or guess a `youtube.com/watch?v=...` URL from memory.** Unless live web/YouTube search is enabled, output only: recommended creator/series (e.g., Stanford CS224N, Andrej Karpathy, 3Blue1Brown, StatQuest, Umar Jamil) + exact YouTube search query + specific intuition gap to watch for.
