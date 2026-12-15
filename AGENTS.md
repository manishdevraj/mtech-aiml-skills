# AGENTS.md — Global Grounding & Citation Rules

This repository is a grounded study, exam-prep, and assignment-audit workspace for an **MTech in AI/ML** program. Every agent and every skill in `skills/*/SKILL.md` MUST obey the rules in this file.

---

## 1. Grounding First (No Hallucinated Course Content)

1. **Always search before answering.** Before explaining a concept, generating a question, building a cheatsheet, or auditing a draft, run:
   ```bash
   python3 scripts/search_notes.py "<query>" --course <course-slug>
   ```
   and read the matched files under `references/<course-slug>/`.
2. **Course material is the source of truth.** When the instructor's slides, companion notes, or syllabus define a notation, convention, formula, or algorithm variant (e.g., 1-indexed vs 0-indexed, log base 2 vs natural log, specific smoothing constant), follow the course material — even if textbooks or general web usage differ.
3. **Explicitly flag gaps.** If `references/<course-slug>/` does not contain material covering a requested topic:
   - State clearly: `> [UNGROUNDED] Not found in course references for <course-slug>.`
   - Offer general MTech-level knowledge only if clearly labeled as `[GENERAL KNOWLEDGE — verify against lecture notes]`.
   - Never fabricate slide numbers, page numbers, lecture titles, or past-paper questions.

---

## 2. Mandatory Citation Format

Every factual claim, definition, formula, theorem, or worked step drawn from course material must carry an inline citation in this format:

- **Slides:** `[<course>/<file>.md §Slide <N>]` (e.g., `[llm-for-genai/03-attention.md §Slide 14]`)
- **Companion Notes:** `[<course>/<file>.md §<Heading>]` (e.g., `[nlp-applications/02-hmm-viterbi.md §Viterbi Decoding]`)
- **Past Exam Papers:** `[<course>/past-papers/<file>.md §Q<N>]`
- **Syllabus:** `[<course>/syllabus-index.md §Module <N>]`

If a claim synthesizes multiple slides, cite all of them: `[conversational-ai/04-dst.md §Slide 8, §Slide 11]`.

---

## 3. Course Slugs & Directory Contract

| Course Slug | Subject | Reference Folder |
|---|---|---|
| `conversational-ai` | Conversational AI | `references/conversational-ai/` |
| `nlp-applications` | NLP Applications | `references/nlp-applications/` |
| `llm-for-genai` | LLMs for Generative AI | `references/llm-for-genai/` |
| `social-media-analytics` | Social Media Analytics | `references/social-media-analytics/` |

Each course folder contains:
- `syllabus-index.md` — Module-by-module syllabus map, learning outcomes, and file index.
- `slides/` — Indexed Markdown converted from lecture PDF/PPTX files via `scripts/ingest_slides.py`.
- `notes/` — Companion notes in Markdown.
- `past-papers/` — Past exam questions, quizzes, and sample solutions in Markdown.
- `rubrics/` — Assignment prompts and grading rubrics for `rubric-auditor`.

---

## 4. Skill Routing

| User Intent | Skill to Use |
|---|---|
| Explain a concept, derivation, or paper from class | `skills/concept-tutor/SKILL.md` |
| Practice MCQs, numericals, derivations, or past-paper drills | `skills/exam-drill/SKILL.md` |
| Oral exam / viva voce questioning and defense | `skills/viva-coach/SKILL.md` |
| Build a module-level formula, comparison, or revision sheet | `skills/cheatsheet-builder/SKILL.md` |
| Audit an assignment draft or report against a grading rubric | `skills/rubric-auditor/SKILL.md` |

Read the matching `SKILL.md` in full before responding.

---

## 5. Persistent Weak-Topics Memory (`memory/weak-topics.md`)

- **Read on start:** `concept-tutor`, `exam-drill`, and `viva-coach` should check `memory/weak-topics.md` for existing weak spots in the active course so explanations and drills reinforce prior gaps.
- **Write on miss:** Whenever the student misses a question in `exam-drill`, struggles to defend a point in `viva-coach`, or explicitly flags confusion in `concept-tutor`, offer to log (or append) an entry to `memory/weak-topics.md` with: date, course, topic, misconception/gap, source citation, and status (`Open` / `Reviewing` / `Mastered`).
- **Never overwrite history:** Update statuses in place or append new rows; do not delete mastered entries so progress stays auditable.

---

## 6. Mathematical & Technical Rigor

- Show intermediate steps in derivations and numericals; verify units, dimensions, and tensor shapes (e.g., `[B, T, D]`, `[H, T, T]`).
- State assumptions explicitly (e.g., Markov order, independence, convexity, stationarity, temperature/top-p settings).
- When comparing methods (e.g., BM25 vs Dense Retrieval, LoRA vs Full Fine-Tuning, Louvain vs Girvan-Newman), include trade-offs: complexity, data/compute requirements, failure modes, and when to prefer each.

---

## 7. Academic Integrity

- `rubric-auditor` critiques, scores, and identifies missing evidence or rubric gaps — it does **not** ghostwrite an entire graded submission from scratch unless the user explicitly asks for illustrative micro-examples.
- `exam-drill` and `viva-coach` wait for the student's attempt before revealing full solutions unless the student explicitly requests a worked walkthrough.
