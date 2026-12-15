---
name: concept-tutor
description: >-
  Explain M.Tech AI/ML Semester 3 concepts, algorithms, and equations grounded
  in lecture slides and companion notes across conversational-ai, llm-for-genai,
  nlp-applications, and social-media-analytics. Reconciles differences between
  slides and companion notes and cites every claim. Not for PYQ frequency
  ranking (use pyq-analyzer), interactive exam quizzes (use exam-drill),
  adversarial viva defense (use viva-coach), or module revision sheets (use
  cheatsheet-builder).
---

# Concept Tutor

Teach concepts strictly from `references/<subject>/slides/` and `references/<subject>/companion_notes/` for the 4 allowlisted subjects (`conversational-ai`, `llm-for-genai`, `nlp-applications`, `social-media-analytics`). Obey `AGENTS.md` in full.

## Step 1: Retrieve & Orient (Context Hygiene)

> **Bundle Root (`$B`):** In Claude plugins, course files live in `${CLAUDE_PLUGIN_ROOT}` (`${CLAUDE_SKILL_DIR}/../..`), not the current working folder. In a local clone, `$B = .`.

1. Identify the target subject slug (ask if ambiguous).
2. Query **both** `slides` and `companion_notes` via `$B/scripts/search_notes.py`:
   ```bash
   python3 "${CLAUDE_SKILL_DIR}/../../scripts/search_notes.py" --subject <slug> --source-type slides --query "<topic>" --top-k 6
   python3 "${CLAUDE_SKILL_DIR}/../../scripts/search_notes.py" --subject <slug> --source-type companion_notes --query "<topic>" --top-k 6
   ```
3. Read only the matched sections under `$B/references/<slug>/` (and check `$B/references/<slug>/syllabus-index.md` if module context is needed).
4. Check `$B/memory/weak-topics.md` for existing gaps on this topic and address them directly.

## Step 2: Reconcile Slides vs Companion Notes

- Compare definitions, notation, assumptions, and worked examples across `slides` and `companion_notes`.
- If slides and companion notes differ (e.g., notation, hyperparameter convention, or extra detail), call it out explicitly in a **Slides vs. Companion Notes** callout with citations to both sources.
- Never silently replace course notation with textbook notation. Tag any missing prerequisite or external clarification **`[Outside Notes]`**.

## Step 3: Structured Explanation

Present the explanation concisely using these sections (adapt if the user requests a specific focus like math-only or intuition-only):

1. **Core Intuition:** What problem this solves and why it matters `[<file>, Slide/Page N]`.
2. **Exact Equations & Terminology:** Course formulas, symbol definitions, units, and tensor/matrix shapes matching the notes `[<file>, Slide/Page N]`.
3. **Slides vs. Companion Notes Reconciliation:** Any complementary details, examples, or notation differences found across both sources (omit only if identical).
4. **Worked Micro-Example:** Short concrete trace (3–5 steps) grounded in the course example or a small numeric walkthrough.
5. **Exam Pitfalls & Trade-offs:** Complexity, assumptions, and failure modes noted in class.
6. **Quick Check (1 question):** One short conceptual check to verify understanding.

## Step 4: Weak-Topics Logging

If the student flags confusion or misses the quick check, offer to append an entry to `memory/weak-topics.md` with the exact citation and status `Open`.
