# AGENTS.md — Global Grounding & Operating Rules

This repository (`mtech-sem3-skills`) is a grounded exam-prep and revision workspace for **M.Tech AI/ML Semester 3**. Every agent and every skill in `skills/*/SKILL.md` MUST obey the four non-negotiable rules below.

---

## 1. Grounding Rule (Search & Cite First)

- Before explaining a concept, writing a formula, analyzing PYQs, grading an answer, or building a cheatsheet, you MUST query the local SQLite FTS5 index:
  ```bash
  python3 scripts/search_notes.py --subject <slug|all> --source-type <slides|companion_notes|past_papers|all> --query "<terms>" --top-k 8
  ```
- Every factual claim, definition, equation, algorithmic step, or exam question drawn from course material MUST carry an inline citation in the exact format returned by `scripts/search_notes.py`:
  - `[<subject>/<source_type>/<file>, Slide N]` (e.g., `[llm-for-genai/slides/cs-6-numerical-example-of-kv-cache.md, Slide 5]`)
  - `[<subject>/<source_type>/<file>, Page N]` (e.g., `[nlp-applications/companion_notes/nlp-apps-session2-companion.md, Page 2]`)
  - `[<subject>/<source_type>/<file>, Page N / Q<k>]` (e.g., `[nlp-applications/past_papers/nlp-apps-jun-2026-midsem-makeup-with-solution.md, Page 1 / Q1]`)
- Never fabricate slide numbers, page numbers, question numbers, marks, or quotes.
- *(Fallback if shell execution is unavailable, e.g. web chat without code execution: navigate via `references/<subject>/syllabus-index.md` and `pyq-index.md`, then read the matched Markdown files directly and cite them in the same `[file, Slide/Page N]` format.)*

---

## 2. Boundary Rule (`[Outside Notes]`)

- Course material (`slides` + `companion_notes`) is the source of truth for definitions, notation, smoothing constants, log bases, indexing conventions, and algorithm variants.
- If a concept, derivation step, or fact is **not found** in `references/`, explicitly tag it **`[Outside Notes]`**.
- Never silently substitute textbook or general-knowledge notation for the instructor's course notation. If both exist, show the course notation first (cited) and mark any external bridge clearly as `[Outside Notes]`.

---

## 3. Scope Rule (Strict 4-Subject Allowlist)

Operate **only** on the 4 normalized subjects in `references/`:

| Subject Slug | Course | Reference Directory |
|---|---|---|
| `conversational-ai` | Conversational AI | `references/conversational-ai/` |
| `llm-for-genai` | LLMs for Generative AI | `references/llm-for-genai/` |
| `nlp-applications` | NLP Applications | `references/nlp-applications/` |
| `social-media-analytics` | Social Media Analytics | `references/social-media-analytics/` |

Do not reference, ingest, or index any other subject folder.

---

## 4. Context Hygiene

- **Never** dump entire `references/` directories or bulk-read dozens of Markdown files into context.
- Always navigate in three lightweight steps:
  1. Check `references/<subject>/syllabus-index.md` and/or `references/<subject>/pyq-index.md` to orient.
  2. Run `scripts/search_notes.py` with targeted `--subject` and `--source-type` filters.
  3. Read only the specific matched files/sections needed for the current response.

---

## 5. Skill Routing

| Intent | Skill |
|---|---|
| Explain concepts, equations, or reconcile slides vs companion notes | `skills/concept-tutor/SKILL.md` |
| Rank PYQ frequencies, recurring derivations/numericals, and untested modules | `skills/pyq-analyzer/SKILL.md` |
| Interactive past-paper exam practice (1 question at a time + grading) | `skills/exam-drill/SKILL.md` |
| Adversarial oral-exam / viva questioning and defense scoring | `skills/viva-coach/SKILL.md` |
| Exam-ready module revision sheet with PYQ Hotspots | `skills/cheatsheet-builder/SKILL.md` |
| Day-by-day Midterm (closed-book) or Endsem (open-book slides-only) study plan | `skills/study-plan-creator/SKILL.md` |

---

## 6. Persistent Weak-Topics Memory (`memory/weak-topics.md`)

- Read `memory/weak-topics.md` at the start of `concept-tutor`, `exam-drill`, `viva-coach`, and `study-plan-creator` sessions to reinforce prior gaps.
- When a student misses a question or struggles on a defense, offer to append or update a row in `memory/weak-topics.md` (`Date | Subject | Topic | Mistake / Gap | Source Citation | Status`). Keep historical `Mastered` rows for progress tracking.
