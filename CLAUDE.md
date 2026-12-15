# CLAUDE.md — Entry Instructions

This repository provides 5 domain-grounded AI/ML study skills for an MTech program (`conversational-ai`, `nlp-applications`, `llm-for-genai`, `social-media-analytics`).

## Required Reading Order

1. Read [`AGENTS.md`](AGENTS.md) first — it defines the non-negotiable grounding, citation, and weak-topic memory rules that apply to every skill.
2. Identify the active skill from `skills/*/SKILL.md` (mirrored at `.claude/skills/` for automatic discovery in Claude Code) and read its full `SKILL.md` before responding.
3. Check `memory/weak-topics.md` for relevant past gaps in the requested course.

## Local Tools & Scripts

- **Search indexed notes & slides (SQLite FTS5 / BM25):**
  ```bash
  python3 scripts/search_notes.py "<query>" --course <course-slug> --top-k 8
  ```
- **Rebuild the search index after adding or editing Markdown files:**
  ```bash
  python3 scripts/search_notes.py --reindex
  ```
- **Ingest new PDF or PPTX lecture slides into indexed Markdown:**
  ```bash
  python3 scripts/ingest_slides.py <input-file-or-dir> --course <course-slug>
  ```

## Operating Conventions

- Never invent slide numbers, formulas, or exam questions that are not present in `references/`.
- Always cite sources using `[<course>/<file>.md §Slide <N>]` or `[<course>/<file>.md §<Heading>]`.
- Keep interactive drills (`exam-drill`, `viva-coach`) one turn at a time: ask, wait for the student's response, evaluate with citations, and log misses to `memory/weak-topics.md`.
- Before modifying `memory/weak-topics.md`, show what you are logging or updating.
