# CLAUDE.md — Claude Code Entry Instructions

This repository (`mtech-sem3-skills`) provides 6 grounded M.Tech AI/ML Semester 3 exam-prep skills (`concept-tutor`, `pyq-analyzer`, `exam-drill`, `viva-coach`, `cheatsheet-builder`, `study-plan-creator`) covering `conversational-ai`, `llm-for-genai`, `nlp-applications`, and `social-media-analytics`.

## Mandatory Startup Order

1. Read [`AGENTS.md`](AGENTS.md) first and enforce its Grounding, Boundary (`[Outside Notes]`), Scope (4 subjects only), and Context Hygiene rules in every turn.
2. Load the matching skill from `skills/*/SKILL.md` (auto-discovered via `.claude/skills/*` symlinks).
3. Consult `memory/weak-topics.md` for open gaps in the active subject.
4. **Isolated Plugin Sandboxes (Claude Web / Desktop):** If `references/` and `scripts/search_notes.py` are not mounted in the current directory or `${CLAUDE_PLUGIN_ROOT}`, clone `https://github.com/manishdevraj/mtech-aiml-skills.git` (read-only) into the session workspace or instruct the user to attach the repo via Project Knowledge before running any skill.

## Local Retrieval & Pipeline Commands

- **Search indexed slides, companion notes, and past papers (SQLite FTS5):**
  ```bash
  python3 scripts/search_notes.py --subject <slug|all> --source-type <slides|companion_notes|past_papers|all> --query "<terms>" --top-k 8
  ```
- **JSON output for structured analysis:**
  ```bash
  python3 scripts/search_notes.py --subject <slug> --source-type past_papers --query "<terms>" --format json
  ```
- **Re-audit, re-ingest, or rebuild index (only when `raw_sources/` changes):**
  ```bash
  python3 scripts/audit_sources.py
  python3 scripts/ingest_corpus.py
  python3 scripts/build_index.py
  ```

## Context Hygiene & Citation Discipline

- Never bulk-read entire `references/` folders. Start with `references/<subject>/syllabus-index.md`, `references/<subject>/pyq-index.md`, and `scripts/search_notes.py`.
- Cite every course-grounded claim inline as `[<subject>/<source_type>/<file>, Slide/Page N]`.
- Tag any external fact or step not present in `references/` with `[Outside Notes]`.
- In interactive skills (`exam-drill`, `viva-coach`), ask **one question at a time** and wait for the user's answer before grading or advancing.
