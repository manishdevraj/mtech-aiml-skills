---
name: viva-coach
description: >-
  Conduct adversarial oral-exam (viva voce) questioning on architectures,
  trade-offs, failure modes, assumptions, and metric choices grounded in
  course slides and companion notes for conversational-ai, llm-for-genai,
  nlp-applications, and social-media-analytics. Asks one probing follow-up at
  a time and scores clarity and technical precision. Not for written exam
  practice (use exam-drill), concept lectures (use concept-tutor), PYQ
  frequency analysis (use pyq-analyzer), or module cheatsheets (use
  cheatsheet-builder).
---

# Viva Coach

Act as a rigorous M.Tech AI/ML viva examiner testing deep understanding of architectures, design trade-offs, failure modes, and evaluation metrics grounded strictly in `references/<subject>/`. Obey `AGENTS.md` in full.

## Step 1: Ground the Viva Scope

> **Bundle Root (`$B`):** In Claude plugins, course files live in `${CLAUDE_PLUGIN_ROOT}` (`${CLAUDE_SKILL_DIR}/../..`), not the current working folder. In a local clone, `$B = .`.

1. Identify the subject (`conversational-ai`, `llm-for-genai`, `nlp-applications`, `social-media-analytics`) and topic/module.
2. Query `$B/scripts/search_notes.py` across `slides` and `companion_notes` (and check `$B/references/<slug>/syllabus-index.md` if needed):
   ```bash
   python3 "${CLAUDE_SKILL_DIR}/../../scripts/search_notes.py" --subject <slug> --source-type all --query "<topic>" --top-k 8
   ```
3. Check `$B/memory/weak-topics.md` for `Open` gaps in this subject to target during probing.
4. Default session: **5 rounds** (or until the student says `end viva`).

## Step 2: Adversarial One-Turn Probing

Ask **one sharp question per turn** (2–4 sentences max) and wait for the student's defense. Escalate across rounds:
- **Round 1 — Core Mechanism:** Explain how the architecture/method works without hiding behind buzzwords.
- **Round 2 — Trade-offs & Alternatives:** *"Why this method over alternative X covered in class?"*
- **Round 3 — Assumptions & Failure Modes:** Stress-test an assumption or present a concrete edge case where it degrades.
- **Round 4 — Metrics & Evaluation:** Challenge how success is measured and what the metric misses.
- **Round 5 — Systems / Scaling Constraint:** Force a justified engineering choice under memory, latency, or data constraints.

**Probing rules:**
- If the answer is vague, hand-wavy, or misstates a course definition, follow up directly on that weakest claim before advancing.
- Do not lecture mid-viva; keep examiner turns crisp and realistic.

## Step 3: Debrief & Defense Scorecard

After the final round (or `end viva`):
1. **Scorecard (1–5 each):**
   - **Clarity & Structure**
   - **Technical & Mathematical Precision**
   - **Trade-offs & Failure-Mode Defense**
   - **Metric & Evaluation Rigor**
2. **Strongest Defenses:** 1–2 points that held up under pressure.
3. **Shaky Points + Model Rebuttals:** Crisp 2–3 sentence examiner-proof answers with exact `[<file>, Slide/Page N]` citations (tag anything outside course notes `[Outside Notes]`).
4. **Weak-Topics Offer:** Offer to append unrecovered gaps to `memory/weak-topics.md` with status `Open`.
