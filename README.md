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
  - *Claude Web (`claude.ai`) note:* Because `claude.ai` web sandboxes only load each skill's `SKILL.md` folder and do not mount top-level `references/` or `scripts/`, create a **Claude Project** and attach `manishdevraj/mtech-aiml-skills` via **Project Knowledge → Add from GitHub** (2.7 MB total) alongside the plugin. In **Claude Code** and **Claude Desktop**, `${CLAUDE_PLUGIN_ROOT}` (`${CLAUDE_SKILL_DIR}/../..`) resolves automatically from any working directory.
- **Claude Code (CLI / VS Code / JetBrains):** `/plugin marketplace add manishdevraj/mtech-aiml-skills` then `/plugin install mtech-aiml-skills@mtech-aiml-skills` (or clone directly; `.claude/skills/*` symlinks auto-register all 6 skills. On Windows without symlinks: `for /d %s in (skills\*) do mklink /J .claude\skills\%~nxs ..\..\%s`).
- **Codex CLI:** `codex plugin marketplace add manishdevraj/mtech-aiml-skills && codex plugin add mtech-aiml-skills@mtech-aiml-skills`.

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
