---
source: Session3_System_Architecture_Conversational_AI.pdf
course: conversational-ai
kind: slides
module: unspecified
total_slides: 52
ingested_at: 2026-12-15
---

# Session3_System_Architecture_Conversational_AI

<!-- slide:1 -->
## Slide 1: BITSPilani

Conversational AI
Session 3: System Architecture for Real-
World Conversational AI
Dr Bharathi R
Adjunct Professor, CSIS WILP BITS PILANI

<!-- slide:2 -->
## Slide 2: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

AIMLCZG521 – Conversational AI
Lecture No. 3 | Module 1

<!-- slide:3 -->
## Slide 3: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Disclaimer & Acknowledgement
DISCLAIMER
These materials were developed by the instructor for educational use in this course only. Every
effort has been made to ensure accuracy; learners should consult the original publications for
authoritative reference.
ACKNOWLEDGEMENT
Content has been adapted, with due acknowledgement, from the original publication authors
and the wider academic community, whose openly accessible resources support the learning
objectives of this course.

<!-- slide:4 -->
## Slide 4: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Learning Objectives
•
Describe the layers of a production LLM-based conversational system and trace one request
through them
•
Distinguish context, conversation state, and long-term memory; assemble context within a token
budget
•
Choose between a workflow, a router, and an agent loop for a given use case
•
Evaluate model options on quality, latency, reliability, and cost with back-of-envelope numbers
•
Design and defend a reference architecture for an enterprise scenario
4

<!-- slide:5 -->
## Slide 5: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Where Session 3 Fits in the Course
Module 1 (L1–L3)
L1 Agents and action loops
L2 LLMs, prompting,
structured outputs
L3 System architecture  ◀
today
Module 2 (L4–L8)
L4 Tools and function
calling
L5 Memory
L6 Embeddings and vector
DBs
L7–L8 RAG and agentic RAG
Module 3 (L9–L11)
L9 Planning
L10 Multi-agent
orchestration
L11 Evaluation, reliability,
cost
Module 4 (L12–L16)
L12 Security and guardrails
L13 Deployment and
AgentOps
L14 MCP
L15–L16 Ethics, governance
L3 is the map: each box in today's architecture is opened up in a later session.
5

<!-- slide:6 -->
## Slide 6: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Session Outline
Part A · Building the System
▸  Why architecture matters: demo to production
(7)
▸  Context, conversation state, and memory (9–11)
▸  State types, turn loop, and token budget (12–
21)
▸  Architecture layers and request lifecycle (22–23)
▸  Orchestration: workflow, router, or agent (24–
25)
Part B · Choosing and Running Models
▸  Model selection criteria and landscape (27–28)
▸  Attention, MoE, SSM, SLMs, and routing (29–35)
▸  Precision, KV cache, and GPU memory (36–42)
▸  Latency, token cost, and self-hosting (43–47)
▸  Reliability, case study, and takeaways (48–50)
6

<!-- slide:7 -->
## Slide 7: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Part A
Building the System
▸  Context, conversation state, and memory
▸  Reference architecture and request lifecycle
▸  Orchestration: workflow, router, or agent

<!-- slide:8 -->
## Slide 8: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

From Demo to Production: Why Architecture
Matters
“It forgets my account type”
Cause: no managed state; history
overflows the context window
“Replies take 12 seconds”
Cause: large model on every turn, no
streaming, no timeouts
“Bill is 3× the forecast”
Cause: long histories resent every turn,
no routing or caching
A retail-bank assistant: a good notebook demo does not make a good system.
8
Sources: Vajjala et al. (2020), Ch. 1–2 (from NLP pipeline to deployment and monitoring)

<!-- slide:9 -->
## Slide 9: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Context vs Conversation State vs Memory
Context
Tokens sent to the model on this call
Ephemeral and rebuilt every turn
Limited by window, cost, and latency
Type: short-term (this call)
Conversation state
Kept by the application for the session
History, task progress, collected fields,
identity
Survives between turns
Type: short-term (this session)
Memory
Preferences and facts, recalled later
Type: long-term (across sessions)
LLM APIs are stateless: the app decides what to resend on each call; long-term memory is covered in L5. Sources: Jurafsky & Martin (2025); Packer et al. (2023)
9
TURN 1
User: I want to book a flight to Delhi.
Context: system instructions + this message
State: destination = Delhi,  departure_city = unknown
Memory: saved preference — window seat
↓
TURN 2
User: From Chennai, tomorrow.
Context: instructions + earlier turns + this message
State: destination = Delhi,  departure_city = Chennai,  date = tomorrow
Memory: window-seat preference, if relevant
↓
NEW CONVERSATION LATER
User: Book another flight.
Context: instructions + this message + recalled memory
State: new booking; fields empty
Memory: window-seat preference recalled from the earlier chat
Example: Flight-Booking Chatbot

<!-- slide:10 -->
## Slide 10: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Stateless Model, Stateful System
User message
Conversation manager
LLM (no memory between
calls)
Reply
State store (cache + DB)
load
save
•
Each call must carry everything the model needs:
instructions, state, retrieved text, recent turns
•
Without memory, the model forgets a name given
one turn earlier
•
The model is replaceable; the state store is the
product's memory
Sources: Alammar & Grootendorst (2024), Ch. 7; OpenAI (2025)
10

<!-- slide:11 -->
## Slide 11: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Why State Lives Outside the Model
• LLM APIs are stateless: each call sees
only the messages sent with it.
• App servers are stateless too: any
server can handle the next turn, so we
can add servers freely.
• State goes in shared stores: cache,
database, logs.
• Benefits: resume after a crash or device
switch, audit every decision, scale
horizontally.
User
Load
balancer
Server 1
stateless
Server 2
stateless
Server 3
stateless
LLM API
Shared state stores
Cache · Database · Logs
Every request carries a session ID; state is loaded
per turn
11

<!-- slide:12 -->
## Slide 12: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Conversation State: What and Where
What
Purpose
Examples
Stored in
Lifetime
Dialogue history
Let's the model resolve
references and stay consistent
User turns, assistant replies, tool
results
Cache + database
Session
Task state
Tracks progress toward the
user's goal
Current step, collected fields
(slots), pending confirmation
Database or cache
Task
User profile
Personalizes responses and
enforces permissions
Tier, language, preferences,
consent flags
Database
Long-lived
Runtime metadata
Supports debugging, cost
control and audit
Trace ID, model and prompt
version, token counts, latency
Logs and traces
Audit period
Principle: keep state outside the model, so conversations can be resumed, audited and scaled
across servers.
Sources: Jurafsky & Martin (2025); OpenAI (2025); Wiggins (2017)
12

<!-- slide:13 -->
## Slide 13: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

The Per-Turn State Loop
1 Receive
Message +
session ID;
create trace ID
2 Load
History, task
state, profile
3 Build prompt
System + profile
+ recent history
+ task
4 Generate
Call LLM and
tools
5 Update
Append turn;
update slots and
step
6 Log
Model version,
tokens, latency
Example — course assistant, turn 3
• User: “Yes, the mid-sem one.” (session s-81f2, trace t-5c9a)
• Load: history says the user wants a makeup exam; task step = collect_exam; profile language = English.
• Build prompt: the system prompt plus the last 6 turns plus task state as JSON.
• Generate: the LLM fills exam = mid-sem and asks for a reason.
• Update: slots.exam = "mid-sem", step = collect_reason · Log: model, 1,240 input / 58 output tokens, 820
ms.
Sources: OpenAI (2025); OpenTelemetry (2025)
13

<!-- slide:14 -->
## Slide 14: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Dialogue History
• What: the ordered transcript — user turns,
assistant replies, tool calls and results.
• Why: resolves references (“that exam”) and
keeps answers consistent.
• Where: cache for the active session (fast);
database for the durable transcript.
Stored as a message list
[ {"role": "system", "content": "You are a course assistant…"},
{"role": "user", "content": "I missed the mid-sem."},
{"role": "assistant", "content": "Want a makeup exam?"},
{"role": "tool", "name": "exam_calendar",
"content": "{\"makeup_date\": \"2026-11-14\"}"} ]
History grows every turn — keep what fits the context window  [More details in Session-5]
Sliding window
Keep the last k turns
Summarize
Replace older turns with a
running summary
Retrieve
Embed past turns; fetch only
relevant ones
Cache entries expire with a TTL (e.g., 30 min idle); the database copy supports resume and review.
14

<!-- slide:15 -->
## Slide 15: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Task State: Tracking the User's Goal
• Classic dialogue state tracking: intent + slots
+ current step.
• Explicit state, not inferred from history,
makes the flow reliable, resumable and
testable.
Example task state (JSON)
{
"intent": "register_makeup_exam",
"step": "confirm",
"slots": {
"course": "AIMLCZG521",
"exam": "mid-sem",
"reason": "medical"
},
"pending_confirmation": true,
"expires_at": "2026-10-21T18:00Z"
}
Collect slots
ask for missing fields
Confirm
“Register for mid-sem makeup?”
Execute
call registration API
Done
slot missing
user says “yes”
“no
”
15

<!-- slide:16 -->
## Slide 16: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

User Profile: Long-Lived Memory
• What: stable facts and preferences that
persist across sessions.
• Why: personalization (language, level) and
access control (tier, permissions).
• Load selectively: inject only fields relevant
to this turn.
Example profile record
{ "user_id": "u-2291",
"tier": "M.Tech WILP",
"language": "en-IN",
"preferences": {"answer_style": "concise"},
"consent": {"store_history": true,
"personalize": true, "analytics": false} }
Privacy by design
Consent first
Store or use data only for
purposes the user agreed to
Minimize
Keep only fields the
assistant needs
Erase on request
Support deletion of profile
and history
Never in logs
Mask personal data in traces
Sources: Packer et al. (2023); Govt. of India (2023); European Union (2016)
16

<!-- slide:17 -->
## Slide 17: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Runtime Metadata: Observability
• What: operational data about each turn,
not conversation content.
• Why: debug failures, track cost and latency,
reproduce answers, satisfy audits.
• Standard: OpenTelemetry GenAI
conventions name the attributes (still in
Development status).
Attribute
Example value
trace_id
t-5c9a…
gen_ai.request.model
gpt-6.1-sol
prompt_version
course-assist v12
gen_ai.usage.input_tokens
1240
gen_ai.usage.output_tokens
58
latency_ms
820
One trace per turn, one span per step
turn  (trace t-5c9a)
load_state
retrieve_docs
llm.chat
tool: exam_calendar
save_state + log
0 ms
820 ms
Sources: OpenTelemetry (2025); Kleppmann (2017)
17

<!-- slide:18 -->
## Slide 18: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Worked Example: State After Turn 3
U1: “I missed my mid-sem.”  A1: “Would you like a makeup exam?”  U2: “Yes, for AIMLCZG521.”  A2: “Which exam — mid-sem or
comprehensive?”  U3: “The mid-sem one.”
Dialogue history — cache + DB
•
6 messages (3 user, 3 assistant)
•
Cache TTL renewed: 30 min
•
Copied to DB transcript
Task state — DB
•
intent: register_makeup_exam
•
slots: course = AIMLCZG521, exam = mid-sem
•
step: collect_reason
User profile — DB
•
language: en-IN · tier: M.Tech WILP
•
consent.store_history: true
•
Unchanged this turn
Runtime metadata — traces
•
trace t-5c9a · model + prompt v12
•
1,240 in / 58 out tokens · 820 ms
•
No personal data in logs
If the server restarts now, any server can reload these four records and ask for the reason.
Sources: Jurafsky & Martin (2025); OpenTelemetry (2025)
18

<!-- slide:19 -->
## Slide 19: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Context Assembly: The Token Budget
System prompt and policies
10%
Task state and summary
10%
Retrieved knowledge
30%
Recent turns
30%
User message
5%
Reserved for output
15%
•
Every token sent costs money and adds latency
•
Decide what is mandatory, what is trimmed first, and what is fetched on demand
Illustrative split — tune it on your own evaluation set. Sources: Alammar & Grootendorst (2024), Ch. 3
19

<!-- slide:20 -->
## Slide 20: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Memory types and Strategies
1. Conversation buffer
Whole history in every prompt: nothing is lost, but the prompt grows to the token limit.
2. Windowed conversation buffer
Only the last k turns are sent: a fact given in turn 1 is gone by turn 4.
3. Conversation summary
A second LLM keeps a running summary: few tokens, but two calls per turn and details may be lost.

<!-- slide:21 -->
## Slide 21: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Memory Strategies: Tokens Sent per Turn
0
500
1000
1500
2000
1
2
3
4
5
6
7
8
9
10 11 12
History tokens in prompt
Turn
Full buffer
Window (last 4 turns)
Rolling summary
Full buffer
No loss inside the window; cost and latency grow
every turn
Window of k turns
Bounded cost; forgets anything older than k turns
Rolling summary
Bounded history; one extra LLM call per turn, and
the summary may drop details
Illustrative: 150 tokens per turn. Keep key facts as structured state so a summary cannot drop them. Sources: Alammar & Grootendorst (2024), Ch. 7
21
Memory type
Pros
Cons
Conversation buffer
Simplest. No loss inside the context window.
More tokens and slower. Needs a large context.
Windowed buffer
Small prompts. No loss over the last k turns.
Only the last k turns. No compression.
Conversation summary
Whole history in few tokens. Long chats work.
Extra LLM call per turn. Depends on summary
quality.

<!-- slide:22 -->
## Slide 22: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Reference Architecture: Layers
Channels:  Web, mobile app, WhatsApp, voice
API gateway:  Authentication, rate limits, session ID, streaming
Conversation manager:  Load and save state, assemble context each turn
Orchestrator:  Workflow, router, or agent loop decides next step
LLM layer:  Model router, prompts, structured outputs
Tools and retrieval:  APIs, databases, RAG (L4, L6–L8)
State and memory stores:  Session cache, database, vector store (L5)
Cross-cutting
Guardrails (L12)
Observability and
evaluation (L11, L13)
Security and
governance (L15–L16)
22

<!-- slide:23 -->
## Slide 23: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Request Lifecycle: One Turn End to End
1
Receive and authenticate  identify the user and the session
2
Load state  history, task progress, user profile
3
Assemble context  system prompt, state, retrieved text, recent turns
4
Plan or route  answer directly, retrieve, call a tool, or hand off
5
Call the model  stream tokens; enforce timeout
6
Act and re-call  run tools or retrieval, feed results back
7
Validate and respond  schema and policy checks, then reply
8
Save and log  update state, store trace, token and latency metrics
23

<!-- slide:24 -->
## Slide 24: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Orchestration: Workflow, Router, or Agent
Pattern
How it works
Best for
Watch out
Workflow
Fixed steps; LLM fills slots or drafts text
Regulated, form-like tasks
Rigid when requests vary
Router
LLM or small model picks the flow or
model
Many request types, one entry
point
Misrouting; needs fallback
Agent loop
(deeper in L9–L10)
LLM chooses next action repeatedly
Open-ended, multi-step problems
Variable cost and latency; harder
to test
Rule: start with the simplest pattern that meets the requirement; add autonomy only where the task varies.
24
Sources: Li (2025); Anthropic (2024); Yao et al. (2023); Alammar & Grootendorst (2024), Ch. 7

<!-- slide:25 -->
## Slide 25: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Common LLM Workflow Patterns
Prompt chaining
Output of one call feeds the next
Routing
Classify the request, send to a
specialised path
Parallelization
Run independent calls at once, then
merge
Orchestrator–workers
A lead LLM splits the task and delegates
Evaluator–optimizer
One call drafts, another critiques, loop
Agent loop
LLM plans, acts with tools, observes,
repeats
Pattern names follow Anthropic (2024). Deeper treatment in L9–L10. Sources: Anthropic (2024); Alammar & Grootendorst (2024), Ch. 6–7
25

<!-- slide:26 -->
## Slide 26: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Part B
Choosing and Running Models
▸  Model landscape, architectures, and routing
▸  Precision, KV cache, and GPU memory
▸  Latency, cost, self-hosting, and reliability

<!-- slide:27 -->
## Slide 27: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Model Selection Criteria
Task quality
Measured on your own evaluation set,
not only public benchmarks
Latency
Time to first token and tokens per
second
Cost
Price per input and output token at
your volume
Context length
Enough for state, retrieval, and output
Privacy and residency
Where data goes; contractual and
regulatory limits
Deployment
Managed API or self-hosted open-
weight model
Sources: Tunstall et al. (2022), Ch. 8 (benchmarking quality, latency, and memory)
27

<!-- slide:28 -->
## Slide 28: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

The LLM Landscape — October 2026
Five model families, Oct 2026 · Dense: all weights active per token · MoE: only routed experts run
Architecture
Key Models (Oct 2026)
Context
Window
MMLU-
Pro
Price / 1M (in /
out)
Best Use Case
Frontier APIs
(architecture
undisclosed)
GPT-6 Astra, GPT-6.1 Sol, Claude
Opus 5.5, Gemini 4 Argon
~1M
89–92%†
$2–10 / $10–50
Hard reasoning,
agents, coding
Mixture-of-Experts
(open)
DeepSeek V4-Pro, Kimi K3,
Qwen3.8, GLM-5.3
1M
87–89%
From $0.30 /
$1.20
Cost-effective at
scale
Dense Transformer
(open)
Gemma 4 31B, Qwen3.8-27B,
Qwen3.5-27B
256K – 1M
84–86%
~$0.80 / $4, or
self-host
Self-hosting, fine-
tuning
Small LMs (≤ 15B)
Gemma 4 E2B–12B, Ministral 3,
Phi-4
128K – 256K
60–77%
~$0.10 / $0.50,
or on-device
Routing, edge,
on-device
Hybrid SSM / Linear
Attention
Nemotron 3, Granite 4, Qwen3.5
(DeltaNet)
Up to 1M
78–87%
Mostly self-
hosted
Long context,
lower memory
MMLU-Pro is mostly vendor self-reported; plain MMLU is now saturated (most top models score above 85%). † Previous generation (Claude Opus 5, Gemini 3.1 Pro); newest
models not yet listed. List prices, Oct 2026 — verify before use. Sources: BenchLM (2026); vendor pricing pages (Nov 2026)
28

<!-- slide:29 -->
## Slide 29: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Attention Mechanism Fundamentals
Understanding the Core of Transformer Architecture
Self-Attention in Transformers
Query (Q): What am I looking for? — compared against all Keys to produce attention scores
Key (K): What do I contain? — matched against queries to score relevance
Value (V): What information do I have? — aggregated by attention weights into the output
Scaled Dot-Product Attention Formula
Attention(Q, K, V)  =  softmax( QKᵀ / √d_k )  ·  V
Step 1: Score
Compute QKᵀ
Dot product → raw
attention scores [n×n]
Step 2: Scale
Divide by √d_k
Stops softmax saturating
when d_k is large
Step 3: Normalise
Softmax over row
Converts to probability
distribution [0,1]
Step 4: Aggregate
Multiply by V
Weighted sum of Values
→ context-aware output
Sources: Vaswani et al. (2017); Tunstall et al. (2022), Ch. 3
29

<!-- slide:30 -->
## Slide 30: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Mixture of Experts
Figures: left — Vaswani et al. (2017), Fig. 1, annotated; right — A. Chawla, Daily Dose of Data Science. Concept: Shazeer et al. (2017)
30

<!-- slide:31 -->
## Slide 31: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Mixture of Experts: Router Mechanism
How Sparse Activation Achieves Efficiency
The Routing Decision
router_logits = W_router · x
top_k_experts = TopK(router_logits, k=2)
weights = softmax(top_k_logits)
output = Σ (wᵢ × Expertᵢ(x))
Example: DeepSeek-V3 (Dec 2024)
• 671B total; 256 routed + 1 shared expert per MoE layer
• Router picks the top-8 routed experts per token
• Active params per token: 37B  (94.5% saving)
• All 671B stay in GPU memory (~700 GB in FP8)
Router Network
Input Token  [d dimensions]
↓
Router Linear Layer  [d → num_experts]
↓
Select Top-K  (K = 2 in Mixtral)
Load Balancing
Challenge: Expert Collapse
Router keeps favouring a few experts; the rest stay idle and
under-trained.
Solution: Auxiliary Load-Balance Loss
L_aux = α × load_balance_loss
DeepSeek-V3 instead adjusts a per-expert bias, plus a tiny
balance loss (α = 0.0001).
Sources: Shazeer et al. (2017); Jiang et al. (2024); DeepSeek-AI (2024)
31

<!-- slide:32 -->
## Slide 32: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Transformer's Quadratic Complexity Problem
Why Attention is Expensive for Long Sequences
The Complexity Challenge
O ( n²  ·  d )
n = sequence length,  d = model dimension
Memory Requirements
512 tokens
→ 512² = 262K attention scores
2K tokens
→ 2,048² = 4.2M scores
8K tokens
→ 8,192² = 67M scores
128K tokens
→ 128,000² = 16.4B scores  ⚠
impractical
Grows quadratically
Why O(n²)?
Every token attends to every other token:
QKᵀ = [n×d] · [d×n] → [n×n] matrix
For L layers: total scores = L × n²
e.g., 96 layers at n = 128K: 96 × 16.4B ≈ 1.6 trillion
scores per head
Naive attention on 100K+ token inputs is impractical.
FlashAttention cuts memory (compute stays O(n²)); sparse attention and SSMs cut compute.
Sources: Vaswani et al. (2017); Dao et al. (2022); Dao (2023); Shah et al. (2024)
32

<!-- slide:33 -->
## Slide 33: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

State Space Models: Linear Complexity Solution
How SSMs Address the Quadratic Complexity Problem
✗  Transformer Attention
Complexity:
O(n²·d)
Token visibility:
Every token sees all tokens
Memory (128K seq):
~33 GB per head per layer (FP16)
Context scaling:
Impractical > 128K tokens
✓  State Space Models (Mamba-2)
Complexity:
O(n·d)
Token visibility:
Sequential state propagation
Memory:
Constant per step, O(d_state)
Context scaling:
1M+ tokens efficiently
State Space Representation — Mamba / S4 / Mamba-2
hₜ = A · h_{t-1} + B · xₜ
yₜ = C · hₜ + D · xₜ
• hₜ  Hidden state — fixed-size summary of history (d_state = 16 in Mamba; 64–256 in Mamba-2)
• xₜ  Current input token embedding (model dimension d)
• A, B, C, D  Learned parameters; Mamba makes B, C and step Δ input-dependent (selective SSM)
Key insight: fixed-size state → O(n) time, O(1) memory per step. Trade-off: lossy recall, so hybrids keep a few attention layers.
Sources: Gu & Dao (2023); Dao & Gu (2024)
33

<!-- slide:34 -->
## Slide 34: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Small Language Models (SLMs)
Efficient models (≤ 15B) for edge devices and request routing — October 2026
Model
Params
Context
MMLU-
Pro
Strengths
Deployment Target
Gemma 4 (Google)
E2B / E4B
/ 12B
128K /
256K
60 / 69
/ 77%
Multimodal (image, audio); Apache 2.0
Phones (LiteRT),
laptops, Jetson
Qwen3.5 (Alibaba)
0.8B – 9B
262K
82.5%
(9B)
Hybrid DeltaNet; text, image, video; 201
languages
Phones, laptops;
Ollama, vLLM
Granite 4.2 (IBM)
3B / 8B
128K
68 /
74%
Dense, explicit reasoning; Apache 2.0
vLLM, watsonx, AWS,
Ollama
Phi-4-mini (Microsoft)
3.8B
128K
~53%
Strong maths and code for its size; MIT
Copilot+ PC NPUs, 4 GB
GPUs
Ministral 3 (Mistral)
3B / 8B /
14B
256K
n/r
Base, instruct and reasoning variants;
Apache 2.0
Edge, local, NVIDIA NIM
Routing tip:
Let an SLM tier handle simple intents (FAQ, classification, slot-filling). If it serves 80% of traffic at 1/20
the price (e.g., Claude Haiku 5.5 vs Sonnet 5.5), total spend drops by ~76%.
MMLU-Pro as reported by developers; n/r = not reported. Sources: Google (2026) Gemma 4; Alibaba (2026) Qwen3.5; IBM (2026) Granite 4.2; Microsoft (2025) Phi-4-mini;
Mistral AI (2025) Ministral 3; BenchLM (2026)
34

<!-- slide:35 -->
## Slide 35: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Model Tiering: Cascade with Fallback
Request
Router (small model)
Small model answers
Validator: schema + confidence
Large model
Reply to user
invalid or low confidence
pass
•
Fallback: switch model or provider on errors, timeouts, or rate limits
•
Self-hosting? Shrink models (distillation, quantization, pruning, ONNX); benchmark quality, latency, and
memory before and after
•
Measure the router itself: it must be cheap and mostly right
35
Sources: Chen et al. (2023); Ong et al. (2024); Tunstall et al. (2022), Ch. 8

<!-- slide:36 -->
## Slide 36: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Floating Point Formats
Understanding Precision Trade-offs — Why BF16 Won the LLM Era
FP32 (Float32)
Sign:1
Exp:8
Mantissa:23
• Standard for pre-training
• Range: ±3.4×10³⁸  |  4 bytes/weight
• 70B model = 280 GB
BF16 (BFloat16)
Sign:1
Exp:8
Mantissa:7
• Same exponent range as FP32 (no overflow risk)
• Preferred LLM inference — H100, A100
• 2 bytes/weight; 70B = 140 GB
FP16 (Float16)
Sign:1
Exp:5
Mantissa:10
• Max value ±65,504 → overflow risk
• Mixed-precision training (with loss scaling)
• 2 bytes but narrower range than BF16
FP8 — Hopper (H100) and Later GPUs
E4M3 (weights, activations): 4-bit exponent, 3-bit mantissa;
max 448. More precision, less range.
E5M2 (gradients): 5-bit exponent, 2-bit mantissa; max
57,344. More range, less precision.
H100 FP8 Tensor Cores: up to 2× BF16 peak throughput
Sweet spot: BF16 as the inference default; FP8 on H100-class GPUs; NF4 for QLoRA or consumer GPUs.
Sources: Micikevicius et al. (2022); NVIDIA (2023)
36

<!-- slide:37 -->
## Slide 37: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Quantization: Making Models Efficient
Lower precision → smaller, faster models
Precision
Bits/Par
am
Memory
(7B)
Memory
(70B)
Quality
Speed
Best Use
FP32
32
28 GB
280 GB
100%
1×
Training from scratch
BF16
16
14 GB
140 GB
~99.9%
1.5–2×
LLM inference standard (H100, A100)
FP8 (E4M3/E5M2)
8
7 GB
70 GB
~99.5%
2–3×
H100/B200 native (Transformer Engine); current
default
INT8 (LLM.int8)
8
7 GB
70 GB
~99%
1–1.5×
Production inference on A10G, V100, A100
NF4 / GPTQ-4bit
4
3.5 GB
35 GB
~98%
3–6×
QLoRA fine-tuning & edge deployment
INT4 / AWQ
4
3.5 GB
35 GB
~98.5%
4–6×
Mobile/edge; best quality at 4-bit
Production rule:
INT8 halves BF16 memory (4× smaller than FP32) for ~1% quality loss; 4-bit halves it again.
4-bit (GPTQ/AWQ) costs ~1–2% quality. Use FP8 on H100-class GPUs; keep BF16 when memory
allows.
Sources: Dettmers et al. (2022); Frantar et al. (2022); Lin et al. (2024); Micikevicius et al. (2022)
37

<!-- slide:38 -->
## Slide 38: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Why Do We Need KV-Cache?
Understanding Attention Computation in Autoregressive Generation
Problem: tokens are generated one at a time. Recomputing all earlier K and V at every step costs O(n²).
Without KV-Cache (Naïve)
Token 1: "The" → Compute Q₁, K₁, V₁
Token 2: "cat" → Compute Q₁,K₁,V₁, Q₂,K₂,V₂  (recompute!)
Token 3: "is" → Compute Q₁,K₁,V₁, Q₂,K₂,V₂, Q₃,K₃,V₃
(recompute all)
Token n: Recompute everything for tokens 1 to n-1
✗  Cost grows as O(n²) for n tokens
With KV-Cache (Optimised)
Token 1: "The" → Compute K₁, V₁ → Cache them
Token 2: "cat" → Reuse K₁,V₁; compute K₂,V₂ → Cache
Token 3: "is" → Reuse K₁,K₂,V₁,V₂; compute K₃,V₃
Token n: Reuse all cached K,V — compute only Kₙ,Vₙ
✓  New K,V only → O(n) projection work
Why Only Cache K and V?
Query (Q): Changes with each new token position — must recompute.
Keys (K) & Values (V): Represent previous context — constant once computed.
Compute once, reuse for the rest of the sequence.
Sources: Pope et al. (2023); Alammar & Grootendorst (2024), Ch. 3
38

<!-- slide:39 -->
## Slide 39: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

KV-Cache: The Hidden Memory Consumer
Understanding and Quantifying Key-Value Cache Overhead
KV-Cache Memory Formula
M_KV  =  2  ×  layers  ×  heads  ×  d_head  ×  seq_len  ×  batch_size  ×  bytes_per_element
Example: Llama 2 7B (MHA)
▸  Layers: 32
▸  Attention Heads: 32
▸  d_head: 128
▸  Precision: BF16 (2 bytes)
For 2K context, batch=1:
M_KV = 2 × 32 × 32 × 128 × 2048 × 1 × 2
= 1,073,741,824 bytes
≈  1.07 GB
(1 GiB; the weights are ~13.5 GB)
Scaling Warning:
At 128K context, batch 8: M_KV ≈ 550 GB, about 40× the weights. GQA with 8 KV heads (Llama 3.1
8B) cuts it 4× to ≈ 137 GB.
Sources: Touvron et al. (2023); Ainslie et al. (2023); Kwon et al. (2023)
39

<!-- slide:40 -->
## Slide 40: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

GPU Memory Estimation
Three components decide whether a model fits on a GPU
Total Memory Formula
M_total  =  M_weights  +  M_KV-cache  +  M_activation
Model Weights
Fixed: Parameters ×
bytes_per_param
7B BF16 = 7B × 2 = 14 GB
70B NF4 = 70B × 0.5 = 35 GB
KV-Cache
Dynamic: grows with seq length &
batch
2 × layers × heads × d_head × seq ×
batch × 2 bytes
Llama 2 7B @ 2K ctx ≈ 1 GB
Activations
Temporary: during forward pass only
Short-lived buffers, reused layer by
layer
Rule of thumb: ≤ 10–20% of weights
Example: 7B in BF16 (14 GB) + KV cache at 4K context (~2 GB) + activations (~1–2 GB) ≈ 17–18 GB.
Sources: Pope et al. (2023); Kwon et al. (2023)
40

<!-- slide:41 -->
## Slide 41: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Hands-On: Memory Calculation
Estimate VRAM to serve a GPT-3-class 175B model
Given Configuration:
▸  Parameters: 175B
▸  Precision: BF16 (2 bytes/param)
▸  Sequence Length: 4,096 tokens
▸  Batch Size: 4
▸  Layers / Heads / d_head: 96 / 96 / 128
1. Model Weights
175B × 2 bytes
= 350 GB
2. KV-Cache
2 × 96 × 96 × 128 × 4096 × 4 × 2
≈ 77 GB
3. Activations
batch × seq × hidden × layers × 2
4 × 4,096 × 12,288 × 96 × 2 ≈ 39 GB (upper bound)
Total VRAM Required
350 + 77 + 39  ≈  466 GB
Practical GPU setup:
• BF16: 8× A100/H100 80 GB (640 GB), tensor parallel
• 6× 80 GB (480 GB) fits, with almost no headroom
With FP8 weights: 175 + 77 + 39 ≈ 291 GB → fits on 4× H100 80 GB (320 GB), with little headroom.
Sources: Brown et al. (2020) for the 175B configuration; Pope et al. (2023)
41

<!-- slide:42 -->
## Slide 42: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Memory-Efficient Inference at Scale
Advanced Techniques for Production Deployment — 2026
FlashAttention-3
▸  Tiles attention into on-chip SRAM
▸  1.5–2× faster than FA-2 (H100)
▸  Memory linear in sequence length
▸  Enables long (8K+) contexts
▸  FA-4 (2026) targets Blackwell
PagedAttention (vLLM)
▸  Pages the KV cache in blocks
▸  KV waste: 60–80% → under 4%
▸  2–4× higher serving throughput
▸  Works with continuous batching
▸  Used in vLLM, TGI, TRT-LLM
CPU / NVMe Offloading
▸  Spills weights/KV to CPU or SSD
▸  Fits models beyond GPU memory
▸  Much slower (PCIe-bound)
▸  FlexGen: 175B on one 16 GB GPU
▸  For research / batch workloads
Parallelism Strategies
Tensor Parallelism (TP)
▸  Split weight matrices across GPUs (Megatron-LM style)
▸  Lower latency; all-reduce in every layer
▸  Best within one node (2–8 GPUs, NVLink)
Pipeline Parallelism (PP)
▸  Split transformer layers across GPUs (depth-wise)
▸  Higher throughput via micro-batching
▸  Suits multi-node; idle “bubbles” need scheduling
Recommendation: FlashAttention + PagedAttention as the baseline; tensor parallelism (TP = 4–8) for 70B+.
Sources: Shah et al. (2024); Kwon et al. (2023); Sheng et al. (2023); Shoeybi et al. (2019); Zadouri et al. (2026)
42

<!-- slide:43 -->
## Slide 43: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Latency: Anatomy of a Streamed Response
Network +
queue
Prefill: all input tokens processed in
parallel
t1
t2
t3
t4
t5
…
Time to first token
Decode: one token per step, cached keys and values
reused
•
Longer prompts mean longer prefill: trim context
•
Report P50 and P99, not only averages
•
Stream tokens to improve perceived speed
•
Parallelize independent calls
Voice assistant step
ms
Speech recognition
300
Retrieval
150
LLM first token
600
Speech synthesis, first audio
200
Network
100
Total
1,350
Decode reuses cached keys and values, so each new token needs one forward step. Sources: Alammar & Grootendorst (2024), Ch. 3; Pope et al. (2023)
43

<!-- slide:44 -->
## Slide 44: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Token Economics: Understanding API Costs
October 2026 pricing — USD per 1M tokens (list prices)
Model
Input
Output
Cached Input
Context
GPT-6.1 Sol (OpenAI)
$2.00
$10.00
$0.10
1.05M
GPT-6 Luna (OpenAI)
$0.10
$0.50
$0.01
1.05M
Claude Opus 5.5 (Anthropic)
$4.00
$20.00
$0.20
1M
Claude Sonnet 5.5 (Anthropic)
$2.00
$10.00
$0.10
1M
Claude Haiku 5.5 (Anthropic)
$0.10
$0.50
$0.01
1M
Gemini 4 Argon (Google)
$2.00†
$10.00†
$0.10
1M
DeepSeek V4.1-Flash (API)
$0.30
$1.20
$0.006
1M
gpt-oss-120b (open, via hosts)
$0.15
$0.60
N/A
128K
Key observation: output ≈ 5× input; cache reads cost 90–95% less. Cap output and cache prompts.
GPT-6.x prices rise above 272K-token prompts; Haiku 5.5 rate is for ≤100K-token prompts; DeepSeek shown at peak rate. † Introductory until 30 Nov 2026, then $4 / $20. Sources:
Anthropic, OpenAI, Google and DeepSeek pricing pages (Nov 2026)
44

<!-- slide:45 -->
## Slide 45: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Prompt Caching: Up to 90% Off Repeated Input
Reuse Repeated Context Across Requests
How It Works
▸  Cache static prompts: System prompts, few-shot
examples, large documents
▸  TTL: 5 min default, 1 h option (Anthropic); varies by
provider
▸  Minimum prefix: 1,024 tokens (Claude Sonnet; OpenAI)
▸  Discount: ~90% on cache reads (Anthropic, OpenAI GPT-
6); 95% (Gemini 4)
Cost Example (illustrative $3 per 1M input)
Without Caching:
10K tokens × 100 requests = 1M tokens × $3 = $3.00
With Caching:
First request (write, 1.25×): 10K × $3.75/1M = $0.0375
Next 99: 10K × $0.30/1M × 99 = $0.297
Total: $0.33  →  89% saving
Optimisation Strategies
1. Prompt Structure:
Static content first (system prompt, examples, docs);
dynamic query last.
2. Cache Invalidation:
Any byte change before the breakpoint = cache miss. Use
fixed, versioned templates; no timestamps up front.
Sources: Anthropic (2025), prompt-caching docs; OpenAI (2025), prompt-caching guide
45

<!-- slide:46 -->
## Slide 46: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Cost Worked Example: Routing at Scale
Option (80,000 turns/day)
Per day
Per month
Large model only
$780
$23,400
Small model only
$78
$2,340
70% small, 30% large
$288.60
$8,658
•
Assumes 2,000 input and 250 output tokens per turn
•
Illustrative prices per million tokens: large $3 in, $15 out; small $0.30 in, $1.50 out
•
Further levers: prompt caching, output caps, history trimming
•
Detailed cost optimization comes in L11
46
Illustrative prices. Sources: Ong et al. (2024); Chen et al. (2023)

<!-- slide:47 -->
## Slide 47: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Self-Hosting vs. API: Break-Even Analysis
Indicative October 2026 costs — verify current pricing before deciding
Factor
Managed API
Self-Hosted (vLLM + H100 / B200)
Upfront Cost
$0
Rent: $0. Buy: $35–40K (H100), $30–50K (B200)
Monthly @ 1B input tokens
~$2,000 (Sonnet 5.5 / GPT-6.1 Sol); ~$100–
300 small tiers
~$1K–4.5K per H100-month + DevOps
Maintenance
Zero — SLAs, updates included
DevOps + on-call (often $8K–12K/month)
Scalability
Instant, within rate limits
Rent: hours–days. Buy: 3–7 month lead times
Data Privacy
Data sent to vendor
Full control — on-prem or private VPC
Latency
Variable; shared capacity
Predictable on dedicated GPUs
Break-Even Point
Wins at most volumes
Steady ≥ 10B tokens/month, residency, custom model
Rule of thumb: start with APIs; self-host for residency, steady volume, or custom models.
GPU rental, Oct 2026: H100 ~$2.90/hr, H200 ~$5.30, B200 ~$8.80 (on-demand). Sources: IntuitionLabs (2026); gpuperhour (2026); vendor pricing pages
47

<!-- slide:48 -->
## Slide 48: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Reliability: Planning for Failure
Timeouts and retries
Bounded retries with backoff and jitter
Fallbacks
Second model or provider; cached or
templated answer
Circuit breakers
Stop calling a failing dependency;
recover gradually
Graceful degradation
If a tool is down, answer from
knowledge base and say so
Safe repeats
Make actions idempotent so retries
never double-charge
Human handoff
Escalate with full context when
confidence is low
48
Sources: Nygard (2018); Kleppmann (2017)

<!-- slide:49 -->
## Slide 49: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Case Study: Retail Bank Assistant
Requirement
Design decision
Web, app, WhatsApp
Gateway with channel adapters
Account information
Authentication first, then tool calls (L4)
Policy questions
RAG over policy documents (L6–L8)
Block a lost card
Fixed workflow with explicit confirmation
Disputes
Human handoff with conversation summary
Budget $15,000 per month
Router: small model for most turns
First reply under 2 seconds
Streaming, timeouts, fallback model
49
Design synthesis of this session. Sources: Anthropic (2024); Nygard (2018); Ong et al. (2024)

<!-- slide:50 -->
## Slide 50: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Key Takeaways
•
The LLM is one component; architecture decides reliability, speed, and cost
•
Models are stateless: manage state and assemble context deliberately
•
Use the simplest orchestration pattern that works
•
Choose models by measured quality, latency, cost, and privacy; route between tiers
•
Size GPUs from weights + KV cache; quantize and cache prompts to cut cost
•
Plan for failure: timeouts, fallbacks, graceful degradation, human handoff
50

<!-- slide:51 -->
## Slide 51: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

References
Textbooks
Alammar & Grootendorst (2024). Hands-On Large Language
Models. O’Reilly.
Jurafsky & Martin (2025). Speech and Language Processing, 3rd ed.
draft.
Kleppmann (2017). Designing Data-Intensive Applications. O’Reilly.
Nygard (2018). Release It!, 2nd ed. Pragmatic Bookshelf.
Tunstall, von Werra & Wolf (2022). NLP with Transformers. O’Reilly.
Vajjala et al. (2020). Practical Natural Language Processing. O’Reilly.
Papers (A–D)
Ainslie et al. (2023). GQA: grouped-query attention. EMNLP.
Brown et al. (2020). Language models are few-shot learners.
NeurIPS.
Budzianowski et al. (2018). MultiWOZ. EMNLP.
Chen, Zaharia & Zou (2023). FrugalGPT. arXiv:2305.05176.
Dao et al. (2022). FlashAttention. NeurIPS.
Dao (2023). FlashAttention-2. arXiv:2307.08691.
Dao & Gu (2024). Transformers are SSMs (Mamba-2). ICML.
DeepSeek-AI (2024). DeepSeek-V3 technical report.
arXiv:2412.19437.
Dettmers et al. (2022). LLM.int8(). NeurIPS.
Dettmers et al. (2023). QLoRA. NeurIPS.
51
Papers (F–S)
Frantar et al. (2022). GPTQ. arXiv:2210.17323.
Gu & Dao (2023). Mamba. arXiv:2312.00752.
Jiang et al. (2024). Mixtral of experts. arXiv:2401.04088.
Kwon et al. (2023). PagedAttention (vLLM). SOSP.
Li (2025). Paradigms for LLM-based agents. COLING.
Lin et al. (2024). AWQ. MLSys.
Liu et al. (2024). Lost in the middle. TACL 12.
Micikevicius et al. (2022). FP8 formats for deep learning. arXiv.
Ong et al. (2024). RouteLLM. arXiv:2406.18665.
Packer et al. (2023). MemGPT. arXiv:2310.08560.
Pope et al. (2023). Efficiently scaling transformer inference. MLSys.
Shah et al. (2024). FlashAttention-3. NeurIPS.
Shazeer et al. (2017). Sparsely-gated mixture of experts. ICLR.
Sheng et al. (2023). FlexGen. ICML.
Shoeybi et al. (2019). Megatron-LM. arXiv:1909.08053.

<!-- slide:52 -->
## Slide 52: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

References (continued)
Papers (T–Z)
Touvron et al. (2023). Llama 2. arXiv:2307.09288.
Vaswani et al. (2017). Attention is all you need. NeurIPS.
Williams et al. (2016). Dialog state tracking challenge. D&D.
Yao et al. (2023). ReAct. ICLR.
Zadouri et al. (2026). FlashAttention-4. arXiv:2603.05451.
Standards, docs and regulation
Anthropic (2024). Building effective agents. anthropic.com
Anthropic (2025). Prompt caching, pricing. platform.claude.com
OpenAI (2025). Conversation state, prompt caching. openai.com
OpenTelemetry (2025). GenAI semantic conventions.
Redis (2025). Key expiration (TTL). redis.io
Wiggins (2017). The Twelve-Factor App. 12factor.net
NVIDIA (2023). Transformer Engine and FP8 on H100.
European Union (2016). GDPR, Regulation 2016/679.
Govt. of India (2023). Digital Personal Data Protection Act.
52
Models, pricing and benchmarks
Google (2026). Gemma 4 model cards. ai.google.dev
Alibaba (2026). Qwen3.5 model cards. Hugging Face.
IBM (2026). Granite 4.2. ibm.com
Microsoft (2025). Phi-4-mini. Hugging Face.
Mistral AI (2025). Ministral 3. mistral.ai
BenchLM (2026). LLM leaderboards (MMLU-Pro). benchlm.ai
Vendor pricing pages: Anthropic, OpenAI, Google, DeepSeek (Nov
2026).
IntuitionLabs (2026); gpuperhour (2026). GPU rental prices.
Figure credit
Chawla, A. Transformer vs MoE. Daily Dose of Data Science.
