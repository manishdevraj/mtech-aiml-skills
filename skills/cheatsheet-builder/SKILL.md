---
name: cheatsheet-builder
description: >-
  Build concise, exam-ready M.Tech AI/ML module revision sheets combining
  definitions, exact course formulas, comparison tables, mini-recipes, and a
  PYQ Hotspots section sourced from past_papers across conversational-ai,
  llm-for-genai, nlp-applications, and social-media-analytics. Not for
  interactive tutoring (use concept-tutor), standalone PYQ frequency audits
  (use pyq-analyzer), interactive drills (use exam-drill), or oral viva prep
  (use viva-coach).
---

# Cheatsheet Builder

Compile compact, high-density, exam-ready revision sheets strictly grounded in `slides`, `companion_notes`, and `past_papers` for the 4 allowlisted subjects. Obey `AGENTS.md` in full.

## Step 1: Gather Module & PYQ Sources (Context Hygiene)

> **Bundle Root (`$B`):** In Claude plugins, course files live in `${CLAUDE_PLUGIN_ROOT}` (`${CLAUDE_SKILL_DIR}/../..`), not the current working folder. In a local clone, `$B = .`.

1. Identify the subject (`conversational-ai`, `llm-for-genai`, `nlp-applications`, `social-media-analytics`) and module/topic.
2. Read `$B/references/<slug>/syllabus-index.md` and `$B/references/<slug>/pyq-index.md` to pinpoint relevant files.
3. Query `$B/scripts/search_notes.py` across all three source types:
   ```bash
   python3 "${CLAUDE_SKILL_DIR}/../../scripts/search_notes.py" --subject <slug> --source-type slides --query "<module>" --top-k 8
   python3 "${CLAUDE_SKILL_DIR}/../../scripts/search_notes.py" --subject <slug> --source-type companion_notes --query "<module>" --top-k 6
   python3 "${CLAUDE_SKILL_DIR}/../../scripts/search_notes.py" --subject <slug> --source-type past_papers --query "<module>" --top-k 6
   ```
4. Read only the matched sections needed to capture exact formulas, notation, and past-paper questions.
5. Check `memory/weak-topics.md` for `Open` entries on this module and mark them with `⚠️`.

## Step 2: Build the Revision Sheet

Format as scannable Markdown (omit empty sections rather than padding):

1. **Header:** Subject, Module/Topic, Source Files Cited.
2. **Core Definitions & Notation:** Compact table (`Term / Symbol | Exact Course Definition | Citation`).
3. **Key Formulas & Equations:** Exact lecture equations, assumptions, and tensor/matrix shapes with `[<file>, Slide/Page N]` citations.
4. **Comparison Tables:** Method/architecture trade-offs (`Method | Core Idea | Complexity | Strengths | Failure Modes | Citation`).
5. **Numerical / Derivation Mini-Recipes:** 3–6 step exam checklists for repeatable calculations.
6. **PYQ Hotspots (from `past_papers`):** Top exam-tested subtopics, typical marks (`[5M]`, `[10M]`), and sample past-paper stems with exact `[<file>, Page N / Qk]` citations.
7. **Common Pitfalls & Weak-Topic Alerts (`⚠️`):** High-frequency traps plus any `Open` items from `memory/weak-topics.md`.

## Guardrails

- Every formula, table row, and PYQ hotspot MUST include an inline `[<file>, Slide/Page N]` citation.
- Tag any clarifying bridge not present in `references/` as `[Outside Notes]`.
- Only write the cheatsheet to disk if the user asks to save it.
