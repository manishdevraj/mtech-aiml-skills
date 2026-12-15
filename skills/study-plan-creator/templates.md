# Study Plan Creator — Reusable Output Templates

Load this file on demand when rendering a Midterm (`closed-book`) or Endsem (`open-book-slides-only`) study plan.

---

## Template A — Midterm (`closed-book`) Study Plan

```markdown
# <Subject> — Midterm Study Plan (Closed-Book)

> **Exam Date / Days Left:** <date / N days> | **Daily Budget:** <H hrs/day> | **Syllabus Cutoff:** <Sessions X–Y>  
> **Weak-Topics Loaded:** <list Open rows from memory/weak-topics.md or "None">

## 1. ROI Module Tiers
| Tier | Module / Topic | PYQ Evidence | Typical Marks | Target Hours |
|---|---|---|---:|---:|
| Tier 1 (Hotspot) | ... | `[<paper>, Page N / Q#]` | ... | ... |
| Tier 2 (Core) | ... | `[<paper>, Page N / Q#]` | ... | ... |
| Tier 3 (Skim) | ... | `[<syllabus-index.md>]` | ... | ... |

## 2. Day-by-Day Schedule (with Spaced-Repetition Buffers)
| Day | Focus Tier & Modules | Study Blocks (<H hrs>) | Active-Recall Checkpoint (Closed-Book) |
|---|---|---|---|
| Day 1 | Tier 1 — ... | ... | 20-min blank-sheet formula + derivation recall |
| ... | ... | ... | ... |
| Day N-1 | Spaced-Repetition Buffer | Weak topics + missed PYQs | 45-min timed closed-book mini-mock |
| Day N | Final Polish | Tier 1 formulas & pitfalls only | Light recall (no new topics) |

## 3. Module Drill Breakdown
### <Module Name> (Tier 1)
- **Must-Memorize Key Concepts:** ... `[<file>, Slide/Page N]`
- **Priority Slides:** `[<deck>, Slide A]`, `[<deck>, Slide B]`
- **Closed-Book Formula & Derivation Drill List:**
  - `Formula / Equation` — variables: `<var>: <meaning>` `[<file>, Slide/Page N]`
- **PYQ Practice Targets:** `[<paper>, Page N / Q#]` (<marks>, <type>)
```

---

## Template B — Endsem (`open-book-slides-only`) Study Plan

```markdown
# <Subject> — Endsem Study Plan (Open-Book: Watermarked Slides Only)

> **Exam Date / Days Left:** <date / N days> | **Daily Budget:** <H hrs/day> | **Allowed Aid:** Watermarked Lecture Slides ONLY  
> **Strategy:** Minimize rote memorization; maximize numerical execution, trade-off design, cross-module synthesis, and <15s slide lookup.

## 1. Day-by-Day Schedule (Application & Synthesis First)
| Day | Focus Tier & Modules | Numerical / Design / Synthesis Blocks | Timed Open-Book Mock (Slides Only) |
|---|---|---|---|
| Day 1 | Tier 1 — ... | ... | 30-min PYQ numericals using slides only |
| ... | ... | ... | ... |

## 2. Watermarked Slide Locator Map (<15-Second Exam-Hall Lookup)
| Topic / Formula / Algorithm | Exact Slide File & Slide # | 1-Line Exam-Hall Cue |
|---|---|---|
| ... | `[<subject>/slides/<deck>.md, Slide N]` | ... |

## 3. Companion-Notes / PYQ Gap Alert — Must Memorize (Not on Watermarked Slides)
| Item (Formula / Edge Case / Worked Step) | Where It Appears | Why Slides Are Insufficient | Action |
|---|---|---|---|
| ... | `[<subject>/companion_notes/<file>.md, Page N]` or `[<subject>/past_papers/<file>.md, Page N / Q#]` | Missing / under-explained in slides | **Must Memorize** |
```

---

## Template C — Optional YouTube Deep-Dive Block (Max 1–2 per Tier 1 Heavy Topic)

```markdown
> **[Outside Notes — Optional Deep Dive | 15–20 min timebox]**
> - **Topic:** <Tier 1 conceptually heavy topic>
> - **Recommended Creator / Series:** <e.g., Stanford CS224N / Andrej Karpathy / 3Blue1Brown / StatQuest / Umar Jamil>
> - **YouTube Search Query:** `"<exact search query>"`
> - **Intuition Gap to Watch For:** <specific visual/conceptual bottleneck to resolve; stop after 20 min and return to course slides>
```
