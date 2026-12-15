# M.Tech AI/ML Semester 3 Skills (`mtech-aiml-skills`)

Grounded M.Tech AI/ML Semester 3 exam-prep and revision skills covering `conversational-ai`, `llm-for-genai`, `nlp-applications`, and `social-media-analytics` — backed by a zero-dependency local SQLite FTS5 index (`index/study_index.db`, auto-built on first search), strict `[file, Slide/Page N]` citations, `[Outside Notes]` boundary tagging, and a persistent weak-topics log (`memory/weak-topics.md`). Works across **Claude Web (`claude.ai`)**, **Claude Desktop (macOS / Windows)**, **Claude Code**, **Codex CLI**, **Cursor**, **Hermes**, and any agent supporting the [`SKILL.md`](https://agentskills.io) standard.

---

## Install (Cross-Platform)

### Claude Web (`claude.ai`)
1. Open [claude.ai](https://claude.ai) → click **Customize** in the sidebar → open **Plugins**.
2. Click **Add** → **Add marketplace** → **Add from a repository**.
3. Paste `manishdevraj/mtech-aiml-skills` and click **Sync**.
4. Switch to **Discover**, find **mtech-aiml-skills**, and click **Add**.

> **Note:** Plugins on `claude.ai` require a paid Claude plan with code execution enabled. `scripts/search_notes.py` uses only Python's standard library (`sqlite3` FTS5) and automatically builds `index/study_index.db` on its first query with zero `pip install` needed.

### Claude Desktop (macOS & Windows)
1. Open **Claude Desktop** → **Customize** (left sidebar) → **Plugins**.
2. Click **Add** (top right) → **Add marketplace** → **Add from a repository**.
3. Paste `manishdevraj/mtech-aiml-skills` and **Sync**.
4. Open **Discover**, click **+** on the **mtech-aiml-skills** card, then verify it is enabled under **Yours**.

### Claude Code (CLI / VS Code / JetBrains — macOS, Linux, Windows)
Install via plugin marketplace:
```bash
/plugin marketplace add manishdevraj/mtech-aiml-skills
/plugin install mtech-aiml-skills@mtech-aiml-skills
```
Or clone locally and open as your working directory (`.claude/skills/` symlinks auto-register all 5 skills):
```bash
git clone https://github.com/manishdevraj/mtech-aiml-skills.git
cd mtech-aiml-skills
```
> **Windows note:** If Git checked out `.claude/skills/*` as plain text files (when Developer Mode / `core.symlinks` is off), recreate them as directory junctions in Command Prompt (no admin needed):
> ```cmd
> for /d %s in (skills\*) do mklink /J .claude\skills\%~nxs ..\..\%s
> ```

### Codex CLI
```bash
codex plugin marketplace add manishdevraj/mtech-aiml-skills
codex plugin add mtech-aiml-skills@mtech-aiml-skills
```

### Any Agent (`skills` CLI / Hermes / Cursor)
```bash
npx skills add manishdevraj/mtech-aiml-skills
```

---

## The 5 Skills & Example Prompts

| Skill | What it does | Example Natural-Language Prompt |
|---|---|---|
| [`concept-tutor`](skills/concept-tutor/SKILL.md) | Explains concepts from `slides` + `companion_notes`, reconciles differences, and cites every claim. | *"Explain KV Cache and Grouped-Query Attention from `llm-for-genai` and reconcile any differences between the slides and companion notes."* |
| [`pyq-analyzer`](skills/pyq-analyzer/SKILL.md) | Cross-references `past_papers` vs `slides`/`companion_notes` to rank high-frequency topics, recurring numericals, and untested modules. | *"Analyze all past papers for `nlp-applications` to rank high-frequency topics, recurring numericals, and untested slide modules."* |
| [`exam-drill`](skills/exam-drill/SKILL.md) | Interactive one-question-at-a-time practice modeled on `past_papers` style & marks; grades against notes and logs misses to `memory/weak-topics.md`. | *"Run a 5-question midsem-style numerical and short-answer drill on `social-media-analytics` centrality measures, one question at a time."* |
| [`viva-coach`](skills/viva-coach/SKILL.md) | Adversarial oral-exam questioning on architectures, trade-offs, failure modes, and metrics with a defense scorecard. | *"Put me through a 5-round adversarial viva on RAG and function-calling failure modes in `conversational-ai` and score my precision."* |
| [`cheatsheet-builder`](skills/cheatsheet-builder/SKILL.md) | Builds exam-ready module revision sheets with definitions, formulas, comparison tables, and a **PYQ Hotspots** section. | *"Build a compact exam revision sheet for `llm-for-genai` optimization and quantization with formulas, comparison tables, and PYQ Hotspots."* |

---

## Local Pipeline & Verification

```bash
# Search notes directly (auto-builds index/study_index.db on first run — zero pip deps)
python3 scripts/search_notes.py --subject llm-for-genai --source-type all --query "KV cache" --top-k 5

# Rebuild after adding new files to raw_sources/ (requires: pip install -r requirements.txt)
python3 scripts/audit_sources.py
python3 scripts/ingest_corpus.py
python3 scripts/build_index.py

# Run repository verification suite
pytest -v
```
