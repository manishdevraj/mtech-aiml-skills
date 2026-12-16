# GEMINI.md — Gemini CLI & Antigravity Entry Instructions

This repository (`mtech-sem3-skills`) provides 6 grounded M.Tech AI/ML Semester 3 exam-prep skills (`concept-tutor`, `pyq-analyzer`, `exam-drill`, `viva-coach`, `cheatsheet-builder`, `study-plan-creator`) covering strictly the 4 allowlisted subjects: `conversational-ai`, `llm-for-genai`, `nlp-applications`, and `social-media-analytics`.

## Mandatory Grounding & Operating Rules

1. **Obey [`AGENTS.md`](AGENTS.md) in full** — enforce its Grounding, Boundary (`[Outside Notes]`), Scope (4 subjects only), and Context Hygiene rules on every turn.
2. **Skill Discovery:** All 6 skills live in `skills/*/SKILL.md` and are auto-discovered locally via `.gemini/skills/*` symlinks (or loaded directly from the skill root in packaged Gemini App `.zip` uploads).
3. **Search & Cite First:**
   - Before explaining a concept, writing a formula, analyzing PYQs, grading an answer, or building a cheatsheet, query the local SQLite FTS5 index:
     ```bash
     python3 scripts/search_notes.py --subject <slug|all> --source-type <slides|companion_notes|past_papers|all> --query "<terms>" --top-k 8
     ```
   - For structured JSON output:
     ```bash
     python3 scripts/search_notes.py --subject <slug> --source-type past_papers --query "<terms>" --format json
     ```
   - *(Fallback if shell execution or `index/study_index.db` is unavailable, e.g., Gemini Web/Mobile App skill packages: orient via `references/<subject>/syllabus-index.md` and `references/<subject>/pyq-index.md`, then read only the matched Markdown files directly.)*
4. **Citation & Boundary Discipline:**
   - Cite every course-grounded claim inline as `[<subject>/<source_type>/<file>, Slide/Page N]` (or `[<subject>/past_papers/<file>, Page N / Q<k>]`). Never fabricate slide numbers, page numbers, question numbers, marks, or quotes.
   - Tag any concept, derivation step, or external clarification not found in `references/` with **`[Outside Notes]`**.
   - Never bulk-read entire `references/` directories.
5. **Persistent Weak-Topics Memory (`memory/weak-topics.md`):**
   - Check `memory/weak-topics.md` at the start of `concept-tutor`, `exam-drill`, `viva-coach`, and `study-plan-creator` sessions for `Open` or `Reviewing` gaps in the active subject.
   - When a student misses a question or struggles on a defense, offer to append or update a row in `memory/weak-topics.md` (`Date | Subject | Topic | Mistake / Gap | Source Citation | Status`).
6. **Interactive Pacing:** In `exam-drill` and `viva-coach`, ask **one question at a time** and wait for the user's answer before grading or advancing.

## Pipeline Maintenance (Only When `raw_sources/` Changes)

```bash
python3 scripts/audit_sources.py
python3 scripts/ingest_corpus.py
python3 scripts/build_index.py
```
