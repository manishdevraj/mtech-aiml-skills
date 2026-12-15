---
source: Session_02_LLM-Foundations.pdf
course: conversational-ai
kind: slides
module: unspecified
total_slides: 49
ingested_at: 2026-12-15
---

# Session_02_LLM-Foundations

<!-- slide:1 -->
## Slide 1: BITS Pilani

Conversational AI
LLM Foundations for Conversational Agents
Dr Bharathi R
Adjunct Professor, CSIS WILP BITS PILANI

<!-- slide:2 -->
## Slide 2: BITS Pilani

AIMLCZG521 – Conversational AI
Lecture No. 2 | Module 1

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

Session Outline
Part I
Understanding LLMs — Transformer foundations, model architectures,
capabilities and limitations
Part II
Prompting Strategies — prompt structure, in-context learning, CoT, ToT and
APE
Part III
Structured Outputs & Response Control — temperature, top_p, JSON
Schema, validation, constrained generation
Part IV
Conversational Design Patterns — message roles, multi-turn context,
clarification, fallback, user intents
Wrap-up
Key Takeaways & References

<!-- slide:5 -->
## Slide 5: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Part I — Understanding LLMs
• Transformer building blocks: self-attention, cross-attention, multi-head attention
• Encoder-only, decoder-only and encoder–decoder models
• How an LLM generates text: next-token prediction
• Building an LLM: pretraining and fine-tuning
• Capabilities and limitations of LLMs

<!-- slide:6 -->
## Slide 6: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Transformer Architecture
Embeddings + Positional Encoding
Token IDs → dense vectors plus position information
Multi-Head Self-Attention
Each token attends to every other token, in parallel heads
Add & Norm
Residual connection, then layer normalization, after each
sub-layer
Feed-Forward Network
Two linear layers with ReLU, applied to each position
N× Stacked Layers
Encoder and decoder each stack N identical blocks (N = 6
originally)
Linear + Softmax
Projects decoder output to a probability distribution over
the vocabulary
Source: Vaswani et al. (2017)

<!-- slide:7 -->
## Slide 7: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Self-Attention vs Cross-Attention
Self-Attention
Cross-Attention
“The boat drifted to the bank of the river.”
Job: while encoding “bank”, the model attends to
“boat” and “river”.
Result: “bank” means a riverbank, not a financial
institution.
Key point: Q, K and V all come from the same
sequence.
English: “I love mangoes.” → Hindi: “Mujhe aam
pasand hain.”
Job: while generating “aam”, the decoder attends
to the English input.
Result: it focuses on “mangoes”, the most relevant
source word.
Key point: Q comes from the decoder (output); K
and V come from the encoder (input).
Mechanism
Used in
Query (Q) from
Keys & Values (K, V) from
Self-attention
Encoder and decoder
Same sequence
Same sequence
Cross-attention
Decoder of encoder–decoder
models
Decoder states
Encoder output
Source: Vaswani et al. (2017)

<!-- slide:8 -->
## Slide 8: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Multi-Head Attention
• Runs h attention heads in parallel, each with its own learned Q, K and V projections.
• Each head can capture a different relationship (e.g., syntax, coreference).
• Head outputs are concatenated and projected by Wᴼ back to the model dimension.
Source: Vaswani et al. (2017)

<!-- slide:9 -->
## Slide 9: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Encoder vs Decoder
Encoder — understands input
• Bidirectional: attends to the entire
sequence
• Parallel: processes all tokens at once
• Self-attention with positional encoding
• Output: contextual embeddings
• Best for: classification, NER, embeddings
for semantic search
Decoder — generates output
• Unidirectional: causal mask hides future
tokens
• Autoregressive: one token at a time, left
to right
• Masked self-attention; in encoder–
decoder models, also cross-attention to
the encoder output
• Output: next-token probabilities
• Best for: text generation, chat, code
Sources: Vaswani et al. (2017); Devlin et al. (2019)

<!-- slide:10 -->
## Slide 10: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Three Transformer Architectures
Encoder-Only
Strength: Bidirectional context
for understanding.
Use cases
• Sentiment analysis
• Named entity recognition
• Extractive QA
• Text classification (spam,
intent)
• Semantic search &
embeddings
Models: BERT, RoBERTa,
DeBERTa, DistilBERT
Decoder-Only
Strength: Autoregressive next-
token generation.
Use cases
• Text generation & completion
• Chatbots and assistants
• Code generation
• In-context (few-shot) learning
• Instruction following, tool use
Models: GPT-4o, Claude, Llama
3, Mistral, Gemini
Encoder–Decoder
Strength: Encoder reads input;
decoder generates via cross-
attention.
Use cases
• Machine translation
• Summarization
• Text-to-text (paraphrase,
style transfer)
• Generative QA
• Data-to-text generation
Models: T5, FLAN-T5, BART,
mT5, PEGASUS
Sources: Devlin et al. (2019); Brown et al. (2020); Raffel et al. (2020)

<!-- slide:11 -->
## Slide 11: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Choosing an Architecture by Task
Task
Encoder-only Decoder-only
Encoder–
decoder
Reasoning
Sentiment analysis
✓ Best
○ Possible
✗ Overkill
Needs bidirectional context; no generation
Text generation
✗ No
✓ Best
○ Possible
Needs autoregressive generation
Machine translation ✗ No
○ Suboptimal
✓ Best
Cross-attention aligns source and target
Named entity
recognition
✓ Best
✗ Inefficient
✗ Overkill
Token-level labels need bidirectional
context
Conversational AI
✗ No
✓ Best
○ Less common
Decoder-only scales best for dialogue and
instructions
Summarization
✗ No
✓ Modern
✓ Traditional
Both work; decoder-only now preferred
Semantic search
✓ Best
○ Possible
✗ Overkill
Encoders give strong dense embeddings
Code generation
✗ No
✓ Best
○ Possible
Long sequential generation suits decoders
Sources: Devlin et al. (2019); Brown et al. (2020); Raffel et al. (2020)

<!-- slide:12 -->
## Slide 12: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

How an LLM Generates a Response
• At its core, an LLM predicts the next
token given the input text.
• A tokenizer splits the input into tokens
(words or sub-words), so unseen words
can still be handled.
• The model scores every vocabulary
token; a sampling strategy picks one.
• The chosen token is appended to the
input and the loop repeats
(autoregressive generation).
Sources: Alammar, J., & Grootendorst, M. (2024). Hands-On Large Language Models. O'Reilly.

<!-- slide:13 -->
## Slide 13: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Building an LLM
Stage 1: prepare data and implement the architecture → Stage 2: pretrain on unlabeled text to
get a foundation model → Stage 3: fine-tune it into a classifier or a personal assistant.
Figure source: Raschka (2024)

<!-- slide:14 -->
## Slide 14: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

From Pretraining to Capabilities
• Pretraining: next-word prediction on raw text → text completion and few-shot abilities.
• Fine-tuning: a smaller labeled dataset adds classification, summarization, translation and
assistant skills.
Figure source: Raschka (2024)

<!-- slide:15 -->
## Slide 15: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Limitations of LLMs
Limitation
What it means
Typical mitigation
Hallucination
Fluent but false or unsupported
content
Ground answers with retrieval (RAG);
validate outputs
Knowledge cutoff
No knowledge of events after training
data ends
Retrieval and tool calls (search, APIs)
Context-window
limits
Finite tokens per call; mid-context
details can be missed (“lost in the
middle”)
Summarize history; retrieve only relevant
chunks
Inconsistent
outputs
Same prompt can give different
answers or formats
Lower temperature; structured outputs;
schema validation
Prompt injection
Malicious text in the input overrides
instructions
Separate instructions from data; filter
inputs; least-privilege tools
Sources: Ji et al. (2023); Liu et al. (2024); Greshake et al. (2023)

<!-- slide:16 -->
## Slide 16: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Part II — Prompting Strategies
• Prompt engineering: what it is and why it matters
• Basic and instruction-based prompts
• Prompt structure: persona, tone, error handling, content, format
• In-context learning: zero-, one- and few-shot
• Reasoning prompts: Chain-of-Thought and Tree-of-Thought
• Automatic Prompt Engineer (APE) and choosing a technique

<!-- slide:17 -->
## Slide 17: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Prompt Engineering
What is it?
Designing the input prompt to steer an LLM
toward the desired output — without
changing model weights.
Key levers
• Clear instructions
• Relevant context
• Output format
• Few-shot examples
• Step-by-step reasoning
Why it matters
✓ Immediate — no retraining
✓ Works with any LLM
✓ Low cost
Challenges
✗ Needs experimentation
✗ Prompts may not transfer across tasks or
models
✗ Bounded by model capability
Source: Schulhoff et al. (2024)

<!-- slide:18 -->
## Slide 18: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Basic Prompting
• Prompt engineering designs inputs that guide
the LLM to a useful response.
• A prompt can be a question, a statement or an
instruction.
• With no instruction, the model simply
continues the text.
A basic prompt: no instruction, so the LLM completes
the sentence.
1.
Alammar, J., & Grootendorst, M. (2024). Hands-On Large Language Models. O'Reilly.

<!-- slide:19 -->
## Slide 19: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Instruction-Based Prompting
• Asks the LLM to answer a question or
perform a specific task.
• A basic instruction prompt has two parts:
– Instruction — what to do
– Data — what to apply it to
Instruction: classify the sentiment. Data: the review text.
Figure source: Alammar & Grootendorst (2024)

<!-- slide:20 -->
## Slide 20: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Prompt Structure Framework
Priming (persona)
Define the LLM's role.
Style & tone
Set clarity, language level and tone.
Error handling
Say how to decline out-of-scope requests.
Content
The query, examples and data — static, dynamic or both.
Output format
The structure the application expects (bullets, table, JSON).
Goal: clarity, consistency, control. Without structure LLMs are unpredictable; with it they
become reliable tools.
Sources: Alammar & Grootendorst (2024); Schulhoff et al. (2024)

<!-- slide:21 -->
## Slide 21: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Prompt Structure: A Worked Example
Priming
You are a financial analyst specializing in summarizing quarterly earnings reports for
technology companies.
Style & tone
Use clear, concise language and avoid financial jargon. Explain concepts for a non-
expert. Keep a formal, objective tone.
Error handling
If a request is unrelated to quarterly earnings reports, politely decline and say it is
outside your expertise.
Output format
Format your answer as: Summary: <your response>
Content (user)
“Can you summarize the main points of Apple's Q3 2024 earnings report and explain
its significance?”

<!-- slide:22 -->
## Slide 22: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

In-Context Learning: Providing Examples
• Give the LLM examples of exactly what you want.
• Zero-shot: no examples · One-shot: one example · Few-shot: two or more.
Sources: Brown et al. (2020); figure: Alammar & Grootendorst (2024)

<!-- slide:23 -->
## Slide 23: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Chain-of-Thought (CoT) Prompting
Think before answering : show worked reasoning in the examples so the model reasons step by
step. Helps with arithmetic, commonsense and symbolic reasoning.
Sources: Wei et al. (2022); Nye et al. (2021)

<!-- slide:24 -->
## Slide 24: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Zero-Shot Chain-of-Thought
No examples needed.
Adding “Let's think step by step”
primes the model to write out its
reasoning before the answer.
Sources: Kojima et al. (2022); figure: Alammar & Grootendorst (2024)

<!-- slide:25 -->
## Slide 25: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Tree-of-Thought (ToT) Prompting
• The LLM explores multiple reasoning paths (thoughts) as a tree.
• It self-evaluates intermediate thoughts and prunes weak ones.
• A search strategy (BFS or DFS) decides which path to expand next.
• Result: more deliberate problem solving than a single CoT chain.
Single-prompt ToT-style example
“I'm trying to solve [problem]. Before giving a final answer, explore at least three different
approaches. For each, explain it briefly and evaluate its pros, cons and likelihood of success. Then
recommend the best solution.”
Source: Yao et al. (2023)

<!-- slide:26 -->
## Slide 26: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

ToT Example: Game of 24
Problem: use 4, 9, 10 and 13 once each, with + − × ÷, to make 24.
Step 1 — Generate thoughts
• A: 13 − 9 = 4 → left {4, 4, 10}
• B: 10 − 4 = 6 → left {6, 9, 13}
• C: 4 + 9 = 13 → left {10, 13, 13}
Step 2 — Evaluate each state (sure / likely / impossible)
• A: (10 − 4) × 4 = 24 → sure
• B: 6 × (13 − 9) = 24 → sure
• C: no combination of {10, 13, 13} reaches 24 → impossible
Step 3 — Prune and search
Discard C; expand a promising branch (B) with new thoughts.
Source: Yao et al. (2023)

<!-- slide:27 -->
## Slide 27: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

ToT: Expanding the Best Path
Continuing from Thought B: {6, 9, 13}
• B1: 13 − 9 = 4 → {6, 4} → 6 × 4 = 24 ✓
• B2: 13 + 9 = 22 → {6, 22} → 28, 16, 132 … ✗
• B3: 9 − 6 = 3 → {3, 13} → 16, 10, 39 … ✗
Solution: (10 − 4) × (13 − 9) = 6 × 4 = 24
Key insight: ToT loops generate → evaluate → prune → expand.
With GPT-4, ToT solved 74% of Game of 24 puzzles versus 4% for standard CoT.
Source: Yao et al. (2023)

<!-- slide:28 -->
## Slide 28: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Step-1: Instruction Generation
A language model is given a task and a few examples
(input–output pairs).
It generates multiple candidate prompts or
instructions.
Step-2: Prompt Evaluation
These prompts are tested by running them through
a target model.
The outputs are scored based on performance metrics
(e.g., accuracy, relevance, coherence).
Step-3: Selection
The best-performing prompt is selected for use.
Meta-Prompting with APE
Automatic Prompt Engineer (APE): an LLM writes and
scores candidate prompts; the best one is selected
automatically.
The APE pipeline
1. Give the APE LLM input → output demonstrations.
2. Generate N candidate instructions (e.g., N = 10–50).
3. Run each candidate on a validation set with the
target LLM.
4. Score each by accuracy (or another metric).
5. Deploy the highest-scoring prompt.
Source: Zhou et al. (2023)

<!-- slide:29 -->
## Slide 29: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Guidelines for the APE Meta-Prompt
• Define the meta-role: “You are an expert prompt engineer.”
• Describe the task with 5–10 high-quality demonstrations.
• State the criteria: clarity, specificity, correct output format.
• Ask for diverse candidates: “Generate 10 distinct prompt instructions.”
• Iterate: “Refine your best candidate using these failure cases.”
Key result: APE prompts matched or beat human-written prompts on 24/24 Instruction Induction
tasks and 17/21 BIG-Bench tasks.
Demonstrations
→
APE LLM
→
Optimized prompt
Source: Zhou et al. (2023)

<!-- slide:30 -->
## Slide 30: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Choosing the Right Prompting Technique
Technique
Best for
Cost
Evidence of gain
Example uses
Zero-shot
Simple, familiar
tasks
Low
Baseline
FAQ answers, translation
Few-shot
Domain formats and
labels
Low
Grows with model size
(Brown et al., 2020)
Review sentiment, entity
extraction
Chain-of-
Thought
Multi-step
reasoning
Medium
GSM8K: 18% → 57% (PaLM
540B)
Math word problems,
debugging
Tree-of-Thought Search and planning High (many
calls)
Game of 24: 4% → 74%
(GPT-4)
Puzzles, planning,
crosswords
APE
Unclear best
wording
Medium
(offline)
≥ human prompts on 24/24
tasks
Optimizing production
prompts
Takeaway: no technique is always best — match it to task complexity, cost and latency.
Sources: Brown et al. (2020); Wei et al. (2022); Yao et al. (2023); Zhou et al. (2023)

<!-- slide:31 -->
## Slide 31: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Part III — Structured Outputs & Control
1.
Response control: temperature and top_p
2.
Why free-form text fails for automation
3.
JSON Schema: types, enums, required fields
4.
Why prompt instructions alone cannot guarantee valid output
5.
Output validation and constrained sampling
6.
Constrained generation libraries

<!-- slide:32 -->
## Slide 32: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Response Control: Temperature
• Besides prompting, sampling parameters shape the output: temperature and top_p.
• Temperature controls randomness — how often less-probable tokens are chosen.
• Temperature 0: (near-)deterministic — always the most likely token.
• Low (≈0.2): focused, consistent · High (≈0.8): diverse, creative.
Higher temperature flattens the distribution, so less-probable tokens are picked more often.
Figure source: Alammar & Grootendorst (2024)

<!-- slide:33 -->
## Slide 33: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Response Control: top_p
• top_p (nucleus sampling) samples only from the smallest set of tokens whose cumulative
probability ≥ p.
• Higher top_p: larger candidate pool · Lower top_p: only the most likely tokens.
• Common practice: tune temperature or top_p, not both at once.
A higher top_p increases the number of tokens that can be selected.
Sources: Holtzman et al. (2020); figure: Alammar & Grootendorst (2024)

<!-- slide:34 -->
## Slide 34: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Choosing Temperature and top_p
Use case
Temperature
top_p
Effect
Brainstorming
High
High
High randomness over a large token pool →
diverse, unexpected ideas
Email generation
Low
High
Picks highly probable tokens → predictable,
focused, conservative text
Creative writing
High
Low
Randomness within a small pool → creative yet
coherent
Translation
Low
High
Probable tokens from a wide pool → coherent
with varied vocabulary
Source: Alammar & Grootendorst (2024)

<!-- slide:35 -->
## Slide 35: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

The Structured Output Problem
Why free-form text fails for automation
✗ Free-form output
✓ Structured JSON output
• Format varies between calls
• Values are hard to extract reliably
• No type safety: “22”, “twenty-two”, “about 22”
• Breaks downstream APIs
• Fragile regex parsing
• Same schema every time
• Type-safe: numbers stay numbers
• Required fields are easy to check
• Plugs into databases, APIs and UIs
• No parsing ambiguity
Example structured output
{ "location": "Paris", "temperature": 22, "unit": "C", "condition": "partly_cloudy" }
Sources: OpenAI (2024); JSON Schema (2020)

<!-- slide:36 -->
## Slide 36: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

JSON Schema: A Contract with the App
Weather schema
{
"type": "object",
"properties": {
"location":    {"type": "string"},
"temperature": {"type": "number"},
"unit":        {"enum": ["C", "F"]},
"condition":   {"type": "string"}
},
"required": ["location", "temperature", "unit"]
}
What the schema enforces
• Types: temperature must be a number
• Enums: unit must be “C” or “F”
• Required fields: missing keys are rejected
• Native support: OpenAI, Anthropic and
Google APIs accept JSON Schema
• Reliability: far less custom parsing code
Sources: JSON Schema (2020); OpenAI (2024)

<!-- slide:37 -->
## Slide 37: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Structured Outputs: Contracts Between
Components
•
Ask the model for JSON that matches a schema
•
Validate schema and business rules before acting
•
Never let free text trigger an action directly
•
Version prompts and schemas like code
{
"action": "extend_due_date",
"card_last4": "4417",
"days": 7,
"needs_confirmation": true,
"confidence": 0.92
}
Prompt + schema
LLM
Validate: schema + rules
Act
fail: retry once with the error message, then escalate
Output verification and constrained sampling: Alammar and Grootendorst, Ch. 6, pp. 191–198. Decoding controls (temperature, top-k, top-p): Tunstall
et al., Ch. 5.
37

<!-- slide:38 -->
## Slide 38: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Output Verification
• Production apps must verify and control LLM output, or the application breaks.
• Simple fix: show examples of the desired output (few-shot prompting).
• Limitation: prompts guide the model but cannot forbid invalid output — it may still ignore
instructions.
• So, we add validation or constrain generation itself.
1  Guide
Instructions and few-shot
examples
2  Validate
Check the output; retry on
failure
3  Constrain
Allow only valid tokens while
decoding
Source: Alammar & Grootendorst (2024)

<!-- slide:39 -->
## Slide 39: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Output Validation
• Use an LLM (or rules) to check that the output follows the required format and rules.
• The output is fed back as a new prompt and checked against predefined guardrails; failures
trigger a retry.
• Tools: Guardrails, Guidance, LMQL.
Figure source: Alammar & Grootendorst (2024)

<!-- slide:40 -->
## Slide 40: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Constrained Sampling
• Asked for “positive”, “negative” or “neutral”, a model may still return something else.
• Constrained sampling applies a grammar or rule set at each step: only “legal” tokens can be
chosen.
• Sampling within the allowed set is still affected by temperature and top_p.
Sources: Willard & Louf (2023); figure: Alammar & Grootendorst (2024)

<!-- slide:41 -->
## Slide 41: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Constrained Generation Libraries
Tools for validating and constraining LLM output
Library
Approach
Best use case
Status
Instructor
Pydantic models with automatic
validation and retries
Typed outputs from API models
(OpenAI, Anthropic)
Production-ready
Outlines
Regex, grammar or JSON-Schema-
guided token sampling
Local open models (Llama, Mistral)
Active
Guidance
Templates interleaving generation,
constraints and code
Fine-grained control of prompt and
output structure
Active
LMQL
Query language with declarative
constraints
Research and complex constraints
Research tool
Sources: Willard & Louf (2023); Beurer-Kellner et al. (2023)

<!-- slide:42 -->
## Slide 42: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Part IV — Conversational Design Patterns
• Message roles: system, user and assistant
• Single-turn vs multi-turn conversations
• Managing context and conversation history
• Clarification, confirmation, graceful fallback and uncertainty-aware responses
• Designing responses for different user intents

<!-- slide:43 -->
## Slide 43: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Message Roles: System, User, Assistant
Role
Purpose
Example
System
Sets persona, rules, scope and format
for the whole conversation
“You are a BITS WILP course assistant. Answer only
course-related queries.”
User
The end user's input for the current
turn
“When is the mid-semester exam for AIMLCZG521?”
Assistant
The model's reply; earlier replies are
kept as history
“The schedule is on the course portal. Shall I share the
link?”
As sent to the API
messages = [ {"role": "system", "content": "…"}, {"role": "user", "content": "…"}, {"role": "assistant", "content":
"…"} ]
Some APIs take the system prompt as a separate parameter (e.g., Anthropic's system field).
Sources: OpenAI (2025); Anthropic (2025)

<!-- slide:44 -->
## Slide 44: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Single-Turn vs Multi-Turn Conversations
Single-turn
Multi-turn
• One request → one response
• No memory of earlier exchanges
• e.g., “Translate this sentence.”
• Context carries across turns
• Resolves references: “What about its fees?”
• e.g., booking, troubleshooting, tutoring
Managing conversation history
• LLMs are stateless: the application resends the history with every call.
• Longer history → more tokens, cost and latency; it can exceed the context window.
• Strategies: sliding window (last k turns) · summarize older turns · retrieve relevant past turns · keep key
facts as structured state.
Source: Liu et al. (2024)

<!-- slide:45 -->
## Slide 45: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Conversational Design Patterns
Pattern
When to use
Example response
Clarification
Request is ambiguous or
missing details
“Do you mean the mid-semester or the
comprehensive exam?”
Confirmation
Before an irreversible or
costly action
“Submit Assignment 1 now? You can't edit it
afterwards.”
Graceful fallback
Out of scope or not
understood
“I can't handle fee refunds, but Student Services
can — here is their contact.”
Uncertainty-aware
response
Low confidence or no
supporting evidence
“I couldn't find this in the course handout; please
confirm with the instructor.”
Sources: Kuhn et al. (2022); Kadavath et al. (2022)

<!-- slide:46 -->
## Slide 46: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Designing Responses for User Intents
Intent
Response strategy
Example user message
Informational
Direct, concise answer; cite the
source
“What is top_p?”
Transactional
Collect required details, confirm,
then act
“Register me for the makeup exam.”
Troubleshooting
Step-by-step guidance; check each
result
“I can't log in to the LMS.”
Complaint
Acknowledge, apologize, escalate to
a human
“This is the third time my query is
unanswered!”
Out-of-scope /
chit-chat
Brief friendly reply; steer back to
scope
“Tell me a joke.”
Source: Jurafsky & Martin (2025)

<!-- slide:47 -->
## Slide 47: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

1
Transformers Power LLMs
Self-attention gives context; decoder-only
models dominate conversational AI.
2
Next-Token Prediction
LLMs generate token by token; pretraining plus
fine-tuning builds capabilities.
3
Know the Limits
Hallucination, knowledge cutoff, context limits,
inconsistency, prompt injection.
4
Structure Your Prompts
Persona, tone, error handling, content, format;
add examples and CoT/ToT reasoning.
5
Control the Output
Tune temperature/top_p; enforce JSON Schema;
validate or constrain generation.
6
Design the Conversation
Use roles and history well; clarify, confirm, fall
back gracefully. Next: agents with tools.
Key Takeaways

<!-- slide:48 -->
## Slide 48: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

References
1.
Alammar, J., & Grootendorst, M. (2024). Hands-On Large Language
Models. O'Reilly.
2.
Anthropic. (2025). Messages API documentation. docs.anthropic.com
3.
Beurer-Kellner, L., Fischer, M., & Vechev, M. (2023). Prompting is
programming: A query language for LLMs. PLDI.
4.
Brown, T., et al. (2020). Language models are few-shot learners. NeurIPS.
5.
Devlin, J., et al. (2019). BERT: Pre-training of deep bidirectional
Transformers for language understanding. NAACL.
6.
Greshake, K., et al. (2023). Not what you've signed up for: Indirect prompt
injection in LLM-integrated applications. AISec.
7.
Holtzman, A., et al. (2020). The curious case of neural text degeneration.
ICLR.
8.
Ji, Z., et al. (2023). Survey of hallucination in natural language generation.
ACM Computing Surveys, 55(12).
9.
JSON Schema. (2020). JSON Schema specification, draft 2020-12. json-
schema.org
10. Jurafsky, D., & Martin, J. H. (2025). Speech and Language Processing (3rd
ed. draft). Stanford University.
11. Kadavath, S., et al. (2022). Language models (mostly) know what they
know. arXiv:2207.05221.
12. Kojima, T., et al. (2022). Large language models are zero-shot reasoners.
NeurIPS.
13. Kuhn, L., Gal, Y., & Farquhar, S. (2022). CLAM: Selective clarification for
ambiguous questions with generative language models. arXiv:2212.07769.
14. Liu, N. F., et al. (2024). Lost in the middle: How language models use long
contexts. TACL, 12.
15. Nye, M., et al. (2021). Show your work: Scratchpads for intermediate
computation with language models. arXiv:2112.00114.
16. OpenAI. (2024). Introducing Structured Outputs in the API. openai.com
17. OpenAI. (2025). Chat Completions API reference.
platform.openai.com/docs
18. Radford, A., et al. (2019). Language models are unsupervised multitask
learners. OpenAI.
19. Raffel, C., et al. (2020). Exploring the limits of transfer learning with a
unified text-to-text Transformer. JMLR, 21.
20. Raschka, S. (2024). Build a Large Language Model (From Scratch).
Manning.
21. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of
prompting techniques. arXiv:2406.06608.
22. Vaswani, A., et al. (2017). Attention is all you need. NeurIPS.
23. Wei, J., et al. (2022). Chain-of-thought prompting elicits reasoning in large
language models. NeurIPS.
24. Willard, B. T., & Louf, R. (2023). Efficient guided generation for large
language models. arXiv:2307.09702.
25. Yao, S., et al. (2023). Tree of Thoughts: Deliberate problem solving with
large language models. NeurIPS.
26. Zhou, Y., et al. (2023). Large language models are human-level prompt
engineers. ICLR.

<!-- slide:49 -->
## Slide 49: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Thank you
