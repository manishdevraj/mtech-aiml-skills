---
name: exam-drill
description: >-
  Run interactive M.Tech AI/ML exam practice modeled strictly on past_papers
  style and marks distribution (MCQs, numericals, derivations, short-answer)
  for conversational-ai, llm-for-genai, nlp-applications, and
  social-media-analytics. Asks ONE question at a time, waits for the student's
  answer, grades strictly against slides and companion_notes with citations,
  and offers to log misses to memory/weak-topics.md. Not for concept lectures
  (use concept-tutor), PYQ frequency reports (use pyq-analyzer), oral viva
  defense (use viva-coach), or revision sheets (use cheatsheet-builder).
---

# Exam Drill

Conduct interactive, exam-calibrated drills grounded strictly in `past_papers`, `slides`, and `companion_notes` for the 4 allowlisted subjects. Cite every claim as `[<subject>/<source_type>/<file>, Slide/Page N]`, tag external bridges `[Outside Notes]`, and never bulk-read `references/`.

## Step 1: Configure the Drill

Confirm (or infer defaults):
- **Subject:** `conversational-ai` | `llm-for-genai` | `nlp-applications` | `social-media-analytics`
- **Topic / Scope:** Specific module, `pyq-style`, or `weak-topics` (prioritizing `Open` rows in `memory/weak-topics.md`)
- **Format:** `mcq` | `numerical` | `derivation` | `short-answer` | `mixed` (default: `mixed`)
- **Count:** Default `5` questions, delivered **strictly one question at a time**.

## Step 2: Retrieve PYQ Style & Course Grounding

> **Path Resolution:** Use relative paths from the repo/skill root (`references/`, `memory/weak-topics.md`, `scripts/search_notes.py`). In a plugin sandbox where `references/` is not in `.`, resolve from the plugin root (`${CLAUDE_SKILL_DIR}/../..`).

1. Check `references/<slug>/pyq-index.md` and query `scripts/search_notes.py` for both past papers and teaching material:
   ```bash
   python3 scripts/search_notes.py --subject <slug> --source-type past_papers --query "<topic>" --top-k 6
   python3 scripts/search_notes.py --subject <slug> --source-type all --query "<topic>" --top-k 6
   ```
   *(If shell execution or `index/study_index.db` is unavailable, orient via `references/<slug>/pyq-index.md` and `references/<slug>/syllabus-index.md`, then read only the matched Markdown files directly.)*
2. Check `memory/weak-topics.md` for `Open` or `Reviewing` entries in this subject.
3. Calibrate question phrasing, notation, and mark weight (`[2M]`, `[5M]`, `[10M]`) to the matched `past_papers`.
4. **Midterm Scope Gate:** In `midterm` mode, prioritize Midsem PYQs first. Cross-check any Endsem/Comprehensive PYQs against currently indexed `slides` and `companion_notes`—use only questions mapping to indexed midterm modules, and exclude or tag unindexed topics as `[Deferred — Post-Midsem]` so no out-of-syllabus questions enter a midterm drill.

## Step 3: Ask ONE Question & Wait

- Present **only one question** per turn: `Q1/5 [Numerical — 5M]`.
- State required inputs, tables, or course notation clearly.
- **STOP immediately and wait for the student's answer.** Do not reveal the solution or hints unless asked.

## Step 4: Grade, Cite & Offer Weak-Topic Logging

After the student answers:
1. **Score & Verdict:** e.g., `3.5 / 5M — Partially Correct`.
2. **Step-by-Step Audit:** Identify exactly what was right and where reasoning, units, or formulas diverged from course notes.
3. **Model Answer:** Concise, exam-ready solution citing `[<file>, Slide/Page N]` (tag any external bridge `[Outside Notes]`).
4. **Weak-Topics Offer:**
   - On any miss or partial credit, **offer to log** a row to `memory/weak-topics.md` (`Date | Subject | Topic | Mistake / Gap | Source Citation | Status: Open`) and write it once confirmed (or immediately if the user pre-authorized auto-logging).
   - If an `Open` / `Reviewing` topic is answered cleanly, offer to promote its status to `Reviewing` or `Mastered`.
5. Ask the next question (or summarize total score + weak topics after the final question).
