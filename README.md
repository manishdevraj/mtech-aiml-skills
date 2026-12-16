# M.Tech AI/ML Semester 3 Skills (`mtech-sem3-skills`)

Grounded exam-prep and revision skills for **M.Tech AI/ML Semester 3**, built on the [`SKILL.md`](https://agentskills.io) standard with local SQLite FTS5 citation search (`index/study_index.db`, auto-built on first run), strict `[file, Slide/Page N]` citations, `[Outside Notes]` boundary tagging, Midterm Scope Gating, and persistent weak-topics tracking (`memory/weak-topics.md`).

### Covered Subjects (Strict 4-Subject Allowlist)
- `conversational-ai` — Conversational AI ([syllabus](references/conversational-ai/syllabus-index.md) · [PYQs](references/conversational-ai/pyq-index.md))
- `llm-for-genai` — LLMs for Generative AI ([syllabus](references/llm-for-genai/syllabus-index.md) · [PYQs](references/llm-for-genai/pyq-index.md))
- `nlp-applications` — NLP Applications ([syllabus](references/nlp-applications/syllabus-index.md) · [PYQs](references/nlp-applications/pyq-index.md))
- `social-media-analytics` — Social Media Analytics ([syllabus](references/social-media-analytics/syllabus-index.md) · [PYQs](references/social-media-analytics/pyq-index.md))

---

## The 6 Skills — Copy-Pasteable Midterm (Closed-Book) Prompts

| Skill | Role | Midterm (Closed-Book) Prompt |
|---|---|---|
| [`concept-tutor`](skills/concept-tutor/SKILL.md) | Grounded explanations & slide vs. companion-note reconciliation | *"Explain FlashAttention and KV Cache from `llm-for-genai`, highlight exact formulas, and reconcile any differences between slides and companion notes."* |
| [`pyq-analyzer`](skills/pyq-analyzer/SKILL.md) | PYQ frequency ranking, recurring numericals & Midterm Scope Gate | *"Analyze `nlp-applications` past papers in midterm mode: rank high-frequency topics, recurring numericals, and defer post-midsem Endsem topics."* |
| [`exam-drill`](skills/exam-drill/SKILL.md) | One-question-at-a-time closed-book PYQ practice + weak-topic logging | *"Run a 5-question closed-book midterm drill on `conversational-ai` (BM25, RRF, QLoRA VRAM, 7-stage pipeline), one question at a time, and log misses."* |
| [`viva-coach`](skills/viva-coach/SKILL.md) | Adversarial oral-exam questioning & defense scorecard | *"Run a 5-round adversarial viva on `social-media-analytics` centrality measures and community detection trade-offs and score my precision."* |
| [`cheatsheet-builder`](skills/cheatsheet-builder/SKILL.md) | Exam-ready module formula/comparison sheet + PYQ Hotspots | *"Build a closed-book midterm revision sheet for `llm-for-genai` decoding strategies (Greedy, Top-K, Top-P, Temperature) with formulas and PYQ Hotspots."* |
| [`study-plan-creator`](skills/study-plan-creator/SKILL.md) | Day-by-day Midterm (closed-book) & Endsem (open-book slides-only) plans | *"Build a 5-day closed-book Midterm study plan for `llm-for-genai` at 2.5 hrs/day with Tier 1–3 ROI, Priority Slides, Formula Drills, and recall checkpoints."* |

---

## Cross-Platform Install
- **Claude Web (`claude.ai`) & Claude Desktop (macOS / Windows):** Customize → Plugins → Add → Add marketplace → Add from a repository → `manishdevraj/mtech-aiml-skills` → Sync → Discover → **Add**.
- **Claude Code (CLI / VS Code / JetBrains):** `/plugin marketplace add manishdevraj/mtech-aiml-skills` then `/plugin install mtech-aiml-skills@mtech-aiml-skills` (or clone directly; `.claude/skills/*` symlinks auto-register all 6 skills. On Windows without symlinks: `for /d %s in (skills\*) do mklink /J .claude\skills\%~nxs ..\..\%s`).
- **Codex CLI:** `codex plugin marketplace add manishdevraj/mtech-aiml-skills && codex plugin add mtech-aiml-skills@mtech-aiml-skills`.

### Plugin Workaround: If Claude Says `references/` or `scripts/search_notes.py` Is Missing
In **Claude Web (`claude.ai`)** or isolated **Claude Desktop** plugin sessions, the sandbox may load only `SKILL.md` without mounting top-level `references/`, `scripts/`, or `memory/`. Either attach `manishdevraj/mtech-aiml-skills` under **Project Knowledge → Add from GitHub**, **or** prefix your first message with this copy-pasteable bootstrap prompt:

```text
First, clone https://github.com/manishdevraj/mtech-aiml-skills.git (read-only) into this workspace so you have access to references/, scripts/search_notes.py, and memory/weak-topics.md. Then use the study-plan-creator skill to build a 10-day closed-book Midterm study plan for llm-for-genai at 1 hr/day with Tier 1–3 ROI, Priority Slides, Formula Drills, PYQ practice targets, and timed closed-book active-recall checkpoints.
```

*(Replace `study-plan-creator` and `llm-for-genai` with any of the 6 skills and 4 subjects: `conversational-ai`, `llm-for-genai`, `nlp-applications`, `social-media-analytics`.)*

---

## Gemini Setup & Packaging

- **Gemini CLI & Antigravity (Local Workspace):** Clone the repository and open it in Gemini CLI or Antigravity. `GEMINI.md` and `.gemini/skills/*` are loaded automatically, or you can link the repo as a Gemini CLI extension:
  ```bash
  gemini extensions link .
  ```
- **Gemini Web & Mobile App (`Customize > Skills` `.zip` upload):** Generate standalone `.zip` skill packages (each under Gemini App's 100-file and 100 MB limits, with `SKILL.md` at the archive root):
  ```bash
  python3 scripts/package_gemini_skills.py
  ```
  This outputs 6 archives in `dist/gemini-skills/<skill-name>.zip` bundling `memory/weak-topics.md`, `scripts/search_notes.py`, and each subject's `syllabus-index.md`, `pyq-index.md`, `companion_notes/*.md`, and `past_papers/*.md` (excluding raw `slides/*.md`).
  To package a single course **with** its `slides/*.md` included:
  ```bash
  python3 scripts/package_gemini_skills.py --course conversational-ai
  ```
  Upload the resulting `.zip` files in Gemini Web/Mobile via **Customize → Skills → Upload skill**.

---

## Adding Endsem Slides Later (4-Command Refresh)

Drop new Endsem slide decks into `raw_sources/<subject>/` and run:

```bash
python3 scripts/audit_sources.py
python3 scripts/ingest_corpus.py
python3 scripts/enrich_vision.py --mode ocr
python3 scripts/build_index.py
```

Then run `pytest -v` to verify allowlist hygiene, manifest/OCR coverage, FTS5 search, and all 6 skill schemas.
