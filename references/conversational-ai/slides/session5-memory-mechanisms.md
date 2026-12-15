---
source: Session5_Memory_Mechanisms.pdf
course: conversational-ai
kind: slides
module: unspecified
total_slides: 27
ingested_at: 2026-12-15
---

# Session5_Memory_Mechanisms

<!-- slide:1 -->
## Slide 1: BITSPilani

Session 5: Memory Mechanisms for Conversational
Agents
Module 2  |  Course: AIMLCZG521
Dr Bharathi R
CSIS WILP

<!-- slide:2 -->
## Slide 2: BITSPilani

AIMLCZG521, Conversational AI
Session 5 | Module 2

<!-- slide:3 -->
## Slide 3: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Disclaimer & Acknowledgement
DISCLAIMER
These materials were prepared by the instructor for educational use in this course only. Every effort has been
made to ensure accuracy; please treat the original publications as the authoritative source.
The instructor gratefully acknowledges the authors of the original publications and the wider academic
community, whose openly available resources have been adapted for this course.
ACKNOWLEDGEMENT
3

<!-- slide:4 -->
## Slide 4: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Outline
1.
Why agents need memory — from ReAct to the augmented LLM
2.
Short-term memory — the context window and context retention
3.
Long-term memory — episodic, semantic and procedural
4.
Memory stores — model-native, external and hybrid
5.
Context engineering — bringing the right memory into each call
6.
Personalization and privacy — memory in today’s assistants, and the risks
7.
Key takeaways
Readings (R2): Liu et al. (2024), memory-enhanced conversational agents (RAISE); Du (2026), memory for autonomous LLM agents
4

<!-- slide:5 -->
## Slide 5: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

From ReAct to Memory
Recall the ReAct loop from Session 4. Today we give the agent a memory.
Inside one ReAct episode
Thought
→
Action
→
Observation
↺Repeats until the task is solved
EPISODE ENDS
The gap
When the episode ends, its
Thought/Action/Observation trace is discarded.
The next task starts from zero.
Memory fills the gap
Memory keeps the useful parts of a finished
episode so that future episodes can recall them.
Sources: Yao et al. (2023), ReAct; Du (2026)
5

<!-- slide:6 -->
## Slide 6: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

The Augmented LLM
• LLMs are stateless: nothing persists between calls.
• A locally run LLM cannot recall your name unless you give it memory.
• ChatGPT, Claude and Gemini feel stateful because memory and tools are wrapped around the model.
• Memory is a key component that turns an LLM into an agent.
Figure: Grootendorst (2025), A visual guide to LLM agents. Concept: Anthropic (2024), Building effective agents
6

<!-- slide:7 -->
## Slide 7: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Agent Architecture: LLM, Memory & Tools
Agent = LLM (reasoning core) + three modules:
• Reasoning — plans and reflects step by step
• Memory — short-term tracks this interaction; long-term
keeps past knowledge
• Tools — search, APIs and databases for live data and
actions
Loop: query → reason → act → observe → answer
Figure: R. K. Tiwari (LinkedIn), agent architecture overview. Sources: Sumers et al. (2024); Du (2026)
An agent uses an LLM to reason and decide, tools to act,
and memory to learn from past actions.
7

<!-- slide:8 -->
## Slide 8: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Types of Memory
Short-term memory
Working memory: the conversation history sent with
every call. Limited by the context window.
Long-term memory
Figure: Grootendorst (2025). Memory taxonomy: Sumers et al. (2024), CoALA
Persists across sessions: what happened (episodic),
what is true (semantic) and how to do things
(procedural).
8
Key design choice: keep in short-term memory only what the model needs every step; fetch the rest from long-
term memory when needed.

<!-- slide:9 -->
## Slide 9: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Short-Term Memory & Context Windows
Short-term (working) memory = the conversation history
sent with every call.
Challenge: the window is finite. Even 1M-token windows fill
up, cost more per call, and recall drops as context grows
(“lost in the middle”).
Solutions:
• Trimming — drop the oldest turns
• Summarization — replace old turns with a rolling
summary
• Compaction — APIs now summarize or clear old context
automatically
Figures: Grootendorst (2025). Sources: Liu, N. F. et al. (2024); Anthropic (2026) and OpenAI (2026), compaction docs
9

<!-- slide:10 -->
## Slide 10: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Long-Term Memory
Episodic memory
Specific past events (e.g., your last birthday). For agents: past
interactions and task runs.
Semantic memory
Facts about the world (e.g., the capital of France). For agents: a
knowledge base such as Wikipedia or a codebase.
Procedural memory
How to do things (e.g., writing Python). For agents: the system
prompt, a skill library or model weights.
Common approach: embed past interactions, store them in a
vector database, and retrieve the most relevant ones when
needed.
10
Figures: Grootendorst (2025), incl. the four memory types in one agent session. Sources: Sumers et al. (2024)

<!-- slide:11 -->
## Slide 11: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Episodic Memory — Stores Experience
Episodic memory records what happened to the agent — events,
observations and dialogue turns, in order. The agent recalls past
experience instead of starting fresh.
Human analog: “I remember yesterday’s meeting” — personal,
time-stamped recall.
The mechanism
Log experiences as they happen; periodically reflect to extract
insights and store them back.
Reference: Generative Agents
Park et al., 2023
Memory stream
Each character logs time-stamped
observations in natural language.
Retrieval
Memories are scored by recency,
importance and relevance.
Reflection
The agent periodically turns memories
into higher-level insights that guide its
plans.
Sources: Park et al. (2023), Generative Agents; Sumers et al. (2024)
11

<!-- slide:12 -->
## Slide 12: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

A Memory Stream in Action
LIVE EXAMPLE
A Generative-Agents-style character’s memory stream for one day, then a query at 6 PM.
MEMORY STREAM
07:00 Woke up and brewed coffee  (imp: 1)
09:30 Discussed the election with Maria  (imp: 8)
11:00 Reviewed the grocery list  (imp: 2)
14:00 Maria mentioned a Friday town hall  (imp: 7)
18:00 Query: “What should I do this week?”
Retrieval (recency + importance + relevance) surfaces the two
Maria memories — not the coffee or groceries.
Reflection
The agent turns the retrieved
memories into an insight:
“I should attend Maria’s town hall
on Friday and offer to help with her
campaign.”
The reflection is written back to the
stream, so future queries can retrieve
it directly.
Illustrative example in the style of Park et al. (2023)
12

<!-- slide:13 -->
## Slide 13: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Semantic Memory — Stores Knowledge
Semantic memory holds facts that stay true regardless of when
they were learned — about the world, the user and key entities.
It is “what I know”, not “what I lived through”.
Human analog: “Paris is the capital of France” — general,
context-free knowledge.
In practice
A searchable notebook of facts. How the lookup works
(embeddings, retrieval) is covered in Sessions 6–8.
What it typically holds
1
User preferences, profile and goals
2
Domain facts and entity
relationships
3
Definitions, policies and reference
documents
4
Prior research outputs that remain
valid
Sources: Sumers et al. (2024); Zhong et al. (2024), MemoryBank
13

<!-- slide:14 -->
## Slide 14: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

LIVE EXAMPLE
Looking Up Facts Mid-Task
Request: “Write a test for normalize_scores().” — no other instructions given.
semantic_memory.json
{
"user.name": "Asha Rao",
"user.role": "ML Engineer",
"user.pref.language": "Python",
"project.repo": "ml-pipeline",
"project.test_framework": "pytest",
"project.style_guide": "PEP8 + type hints"
}
How the agent uses it
1. Retrieve facts: pytest; PEP 8 + type hints.
2. Apply them silently: a pytest test with type
hints, unprompted.
test_normalize_scores.py  (generated)
import pytest
def test_normalize_scores() -> None:
result = normalize_scores([10, 20, 30])
assert result == [0.0, 0.5, 1.0]
Without semantic memory, the agent would have to ask the user for these conventions — or guess.
Illustrative example. Source: Sumers et al. (2024)
14

<!-- slide:15 -->
## Slide 15: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Procedural Memory — Stores Skills
Procedural memory holds how to do things — skills, routines
and procedures the agent can execute.
Human analog: “I know how to ride a bike” — skills used
without conscious recall.
In practice
For language agents: an external library of tested code,
prompts or workflows — not only model weights.
Reference: Voyager
Wang et al., 2023
Skill library
A Minecraft agent writes JavaScript for new
behaviours and saves working programs as
named skills.
Composition
Simple skills (“mine wood”) combine into
complex ones (“craft a stone pickaxe”).
Result
The library grows, so the agent tackles
harder tasks without retraining.
Sources: Wang, G. et al. (2023), Voyager; Sumers et al. (2024)
15

<!-- slide:16 -->
## Slide 16: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Composing Skills, Voyager-Style
LIVE EXAMPLE
Illustrative code in the style of Wang et al. (2023) — not taken from the Voyager codebase.
skills/mineWoodLog.js  (base skill)
async function mineWoodLog(bot) {
const tree = bot.findNearest("oak_log");
await bot.pathfinder.goto(tree);
await bot.dig(tree);
}
skills/craftStonePickaxe.js  (composed skill)
async function craftStonePickaxe(bot) {
await mineWoodLog(bot);
await craftPlanksAndSticks(bot);
await mineCobblestone(bot);
await craftItem(bot, "stone_pickaxe");
}
The library compounds
craftStonePickaxe() reuses mineWoodLog()
instead of relearning how to get wood. Each
new skill can call earlier ones.
Early: a few basic skills
Mid-game: skills combine
Late game: complex tasks via reuse
The skill code is the memory; composing it is
reuse.
Source: Wang, G. et al. (2023), Voyager
16

<!-- slide:17 -->
## Slide 17: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Where Does Agent Memory Live?
Each memory type — short-term (trajectory), episodic, semantic, procedural — can be built in two ways:
Model-native memory
Memory lives inside the model’s context
window or weights — no external system.
Examples: the prompt itself; long-context
models; facts fine-tuned into weights.
External-tool memory
Memory lives in a separate system the
model calls as a tool — a vector DB, key-
value store or file system.
Examples: vector DBs (FAISS, Pinecone),
retrieval APIs, MemGPT archival storage, the
Claude memory tool.
Context windows are finite and costly, so long-term memory is pushed outside the model into external
stores.
Sources: Packer et al. (2023), MemGPT; Anthropic (2025), context management and memory tool
17

<!-- slide:18 -->
## Slide 18: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

A Hybrid Memory Architecture
Each memory type has a natural home. Research agents and today’s assistants combine both.
Memory
Category
Typical home
Why
Trajectory
Short-term
Model-native
The context window is the working memory; no
external call is needed.
Episodic
Long-term
Usually external
A vector DB stores raw experiences; the agent
retrieves the top-k by similarity.
Semantic
Long-term
Usually external
Facts and reflections stored externally; reflections
are distilled from episodes.
Procedural
Long-term
Either
An external skill library (Voyager) or fine-tuned
weights.
Sources: Sumers et al. (2024); Park et al. (2023); Wang, G. et al. (2023); Packer et al. (2023); Du (2026)
18
Rule of thumb: keep what is read every step (the trajectory) model-native; move what must scale, persist
and stay inspectable to external stores.

<!-- slide:19 -->
## Slide 19: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

What Is Context Engineering?
Definition
Context engineering is curating everything an LLM sees before
it responds — instructions, knowledge, tools, history and
memory — so the model has exactly what it needs.
From prompts to context
Prompt engineering polishes one instruction. In long, multi-
step agents the whole context window — what goes in, in
what order, how it is refreshed — becomes the limiting factor.
“The delicate art and science of filling the
context window with just the right
information for the next step.”
— Andrej Karpathy, 2025
2025: from idea to discipline
June: Tobi Lütke and Andrej Karpathy
popularize the term.
September: Anthropic publishes its
engineering guide.
Sources: Willison (2025), quoting Lütke and Karpathy; Anthropic (2025), Effective context engineering for AI agents
19

<!-- slide:20 -->
## Slide 20: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Prompt vs Context Engineering
Figure: Weaviate (2025), Context engineering (weaviate.io/blog/context-engineering), adapted from Anthropic (2025)
20

<!-- slide:21 -->
## Slide 21: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Sources of Context
Every call, the model sees much more than the user’s message:
• System prompt — rules and persona (procedural)
• Conversation history — recent turns (short-term)
• Past experiences — events and tool use (episodic)
• Retrieved information — documents via RAG (semantic)
Sources: Grootendorst (2025); Anthropic (2025), Effective context engineering for AI agents
21
Key techniques
Just-in-time retrieval
Load data only when it is needed.
Compaction
Summarize old turns near the limit.
Structured notes
Save progress outside the window.
Sub-agents
Give subtasks a clean context.
The user’s query is only a small part of the full context.

<!-- slide:22 -->
## Slide 22: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

LIVE EXAMPLE
Assembling a Real Context Window
Task: “Fix the failing test test_login_invalid_password.” What actually reaches the model (illustrative):
System & instructions
~120 tok
Tools
~80 tok
Long-term memory
~60 tok
Conversation history
~300 tok
Retrieved knowledge
~250 tok
Current task
~40 tok
22
Role and rules: “You are a senior QA engineer…”
Schemas for read_file, run_tests, write_file
Top-2 past episodes: similar test fixes
Last 3 turns of Q&A on this codebase
Relevant functions from test_login.py and auth.py
Fix the failing test test_login_invalid_password
Total ≈ 850 tokens — a tiny share of a 1M-token window. Focused context beats a full one.
Illustrative example. Source: Anthropic (2025), Effective context engineering for AI agents

<!-- slide:23 -->
## Slide 23: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

One Task, All the Pieces
LIVE EXAMPLE
Task: “Add a /export-csv endpoint to the reports API.” Memory and context engineering work together.
Semantic memory
Recalls conventions: FastAPI,
snake_case routes, pytest tests.
Episodic memory
Recalls: “With /export-pdf, we
also updated the OpenAPI docs.”
Procedural memory
Loads a saved skill:
add_endpoint_with_tests(name,
schema).
JIT retrieval
grep finds the /export-pdf
handler; reads only that function.
ReAct loop
Thought → Action (code, tests) →
Observation (pass) → repeat.
Compaction & notes
Progress saved to notes.md:
“export-csv done, docs updated.”
Context engineering is the glue: at every step it decides which memory, snippet or note enters the context
window.
Sources: Anthropic (2025), context engineering (just-in-time retrieval, compaction, notes); Sumers et al. (2024)
23

<!-- slide:24 -->
## Slide 24: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Personalization in Practice (2026)
How assistants and APIs implement long-term memory (as of November 2026)
Product
What it remembers
User controls
Notes
ChatGPT
Auto-updated memory summary,
saved memories, chat history
View, edit, delete; turn off;
Temporary Chat
Deleting a chat may not
delete memories made from
it
Claude
Categorized memory entries;
separate memory per project
View, edit, delete; pause;
reset; incognito chats
Free on all plans since Mar
2026; deleting a chat keeps
its memories
Gemini
Saved info; Personal Intelligence
(Gmail, Photos, Search, YouTube)
Choose apps to connect; 18+,
personal accounts
Beta; not offered in the EEA,
Switzerland or UK
Developer APIs
Claude memory tool; OpenAI
Conversations API; Gemini
Interactions API
Your app stores and governs
the data
Frameworks: Mem0, Letta
(MemGPT), LangGraph
Features vary by plan and region. Sources: OpenAI, Anthropic and Google help pages and API docs (2026)
24

<!-- slide:25 -->
## Slide 25: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Privacy Concerns for Agent Memory
Consent and purpose — Store personal memories only with consent and for a stated purpose (India’s
DPDP Act; EU GDPR).
Minimise and expire — Keep only what the assistant needs; set retention limits and delete stale
memories.
User control — Let users view, edit, export and delete memories; offer an incognito mode that saves
nothing.
Isolate and redact — Separate memory per user and tenant; mask PII and secrets before writing; never
log raw memories.
Defend against memory poisoning — Injected text can be stored and replayed later (MINJA); filter writes
and record their source.
Sources: Govt. of India (2023, 2025), DPDP Act and Rules; EU (2016), GDPR Art. 5, 17; Dong et al. (2025), MINJA
25

<!-- slide:26 -->
## Slide 26: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Key Takeaways
Short-term memory is the context window — Manage it with trimming, summaries and compaction;
even 1M-token windows degrade with length.
Long-term memory comes in three kinds — Episodic (what happened), semantic (what is true),
procedural (how to do it).
Real systems are hybrid — Working memory stays model-native; long-term memory lives in external
stores.
Context engineering is the glue — At each step it decides which memories, retrievals and notes enter the
window.
Personal memory needs governance — Consent, user control, expiry, isolation and defences against
poisoning.
26

<!-- slide:27 -->
## Slide 27: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

References
Course readings (R2)
Liu, N. et al. (2024). From LLM to conversational agent: A memory-enhanced architecture (RAISE). arXiv:2401.02777.
Du, P. (2026). Memory for autonomous LLM agents: Mechanisms, evaluation, and emerging frontiers. arXiv:2603.07670.
Research papers
Yao, S. et al. (2023). ReAct: Synergizing reasoning and acting in language models. ICLR.
Sumers, T. R. et al. (2024). Cognitive architectures for language agents (CoALA). TMLR.
Park, J. S. et al. (2023). Generative agents: Interactive simulacra of human behavior. UIST.
Packer, C. et al. (2023). MemGPT: Towards LLMs as operating systems. arXiv:2310.08560.
Wang, G. et al. (2023). Voyager: An open-ended embodied agent with large language models. arXiv:2305.16291.
Zhong, W. et al. (2024). MemoryBank: Enhancing large language models with long-term memory. AAAI.
Liu, N. F. et al. (2024). Lost in the middle: How language models use long contexts. TACL.
Dong, S. et al. (2025). A practical memory injection attack against LLM agents (MINJA). arXiv:2503.03704.
Industry sources and figures
Anthropic (2024). Building effective agents. anthropic.com/engineering
Anthropic (2025). Effective context engineering for AI agents; Managing context on the Claude Developer Platform.
Anthropic, OpenAI, Google (2026). Memory help pages and API docs (Claude, ChatGPT, Gemini).
Grootendorst, M. (2025). A visual guide to LLM agents. newsletter.maartengrootendorst.com
Weaviate (2025). Context engineering. weaviate.io/blog  ·  Willison, S. (2025). Context engineering. simonwillison.net
Tiwari, R. K. AI agent architecture (figure). LinkedIn.
Regulation
Govt. of India (2023, 2025). Digital Personal Data Protection Act and Rules.  ·  European Union (2016). GDPR.
27
