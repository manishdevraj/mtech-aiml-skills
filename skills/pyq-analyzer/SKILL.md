---
name: pyq-analyzer
description: >-
  Cross-reference past question papers against lecture slides and companion
  notes for conversational-ai, llm-for-genai, nlp-applications, and
  social-media-analytics to rank high-frequency exam topics, recurring
  derivations/numericals, marks patterns, and untested slide modules. Not for
  concept explanations (use concept-tutor), interactive question practice (use
  exam-drill), oral viva questioning (use viva-coach), or compact module
  cheatsheets (use cheatsheet-builder).
---

# PYQ Analyzer

Analyze exam patterns strictly from `references/<subject>/past_papers/`, `pyq-index.md`, and `syllabus-index.md` for the 4 allowlisted subjects. Cite every claim as `[<subject>/<source_type>/<file>, Slide/Page N]`, tag external commentary `[Outside Notes]`, and never bulk-read `references/`.

## Step 1: Load Indexes & Retrieve Evidence

> **Path Resolution:** Use relative paths from the repo/skill root (`references/`, `memory/weak-topics.md`, `scripts/search_notes.py`). In a plugin sandbox where `references/` is not in `.`, resolve from the plugin root (`${CLAUDE_SKILL_DIR}/../..`).

1. Identify the target subject slug (`conversational-ai`, `llm-for-genai`, `nlp-applications`, `social-media-analytics`).
2. Read `references/<slug>/pyq-index.md` and `references/<slug>/syllabus-index.md` first (do **not** bulk-read all files in `references/`).
3. Run targeted queries to verify question stems, marks, and matching lecture slides:
   ```bash
   python3 scripts/search_notes.py --subject <slug> --source-type past_papers --query "<topic>" --top-k 8
   python3 scripts/search_notes.py --subject <slug> --source-type slides --query "<topic>" --top-k 5
   ```
   *(If shell execution or `index/study_index.db` is unavailable, read only the specific `references/<slug>/past_papers/*.md` and `companion_notes/*.md` files identified in the indexes.)*
4. Read only the specific `past_papers/*.md` sections needed to confirm exact marks (`[5M]`, `[10M]`) and question types (numerical, derivation, architecture/design, conceptual comparison).

## Step 2: Cross-Reference & Rank

Produce a structured exam-intelligence report with citations `[<file>, Slide/Page N]` on every claim:

1. **Paper Coverage:** Exact list of past papers analyzed (Midsem / Endsem / Regular / Makeup sets) from `pyq-index.md`.
2. **High-Frequency Topic Ranking Table:**
   | Rank | Topic / Concept | Appearances | Typical Marks | Question Style | PYQ Citations | Slide / Note Citations |
   |---|---|---|---|---|---|---|
3. **Recurring Derivations & Numericals:** Specific calculation templates that repeat across papers (e.g., KV cache memory, Noisy Channel probabilities, centrality/modularity, RAG/agentic flow) with exact PYQ + slide citations.
4. **Untested / Under-Tested Slide Modules (Blind-Spot Risk):** Topics present in `syllabus-index.md` (`slides` / `companion_notes`) that rarely or never appeared in `past_papers` — high-value targets for surprise exam questions.
5. **Prioritized Revision Plan:** Recommended study order weighting frequency × marks × open items in `memory/weak-topics.md`.

## Guardrails

- **Midterm Scope Gate:** When operating in `midterm` mode, prioritize Midsem PYQs first. If `past_papers` also contains Endsem/Comprehensive papers, cross-check each question against currently indexed `slides` and `companion_notes`—include questions mapping to indexed midterm modules, and explicitly exclude or tag unindexed topics as `[Deferred — Post-Midsem]`.
- Never invent past-paper appearances, years, or marks not verified in `references/<slug>/past_papers/`.
- If a paper's marks were not auto-tagged in `pyq-index.md`, inspect the matched section before quoting marks, or mark `Marks: unspecified in text`.
- Tag any general exam-strategy commentary not grounded in the files as `[Outside Notes]`.
