---
subject: llm-for-genai
source_type: slides
original_file: "raw_sources/llm-for-genai/sem3/LLM session6.pdf"
sha256: e0f27189fb4c1788d73ac7640553e6984835d5c04e1727dc2d27ee6caeb6a6e5
page_count: 3
---

# LLM session6

## [Slide 1]

LLM Companion
Session 6 · Serving: Production Acceleration
LLMS FOR GENERATIVE AI
LLM Serving: Production & Ac-
celeration
Model compression, speculative decoding, production serving patterns (continuous
batching, chunked prefill, paged attention), and serving economics.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Making serving cheaper and faster
Serving big models is expensive, so we optimise it. This session covers three levers: making the
model smaller (compression), making generation faster (acceleration), and running the server
efficiently (production patterns) — plus the economics that decide if it is worth it.
2
Model compression
Quantization stores weights in fewer bits. Going from float32 (4 bytes) to int8 (1 byte)
is about 4× smaller; int4 is about 8×. Pruning removes weights that barely matter. A
compression pipeline combines these with care, re-checking quality after each step.
✎Worked example: Quantizing a model
A 1-billion-parameter model in float32 needs about 4 GB just for weights. In int8 that
drops to about 1 GB (4×); in int4, about 0.5 GB (8×). Smaller weights mean less memory
to read, so decode also speeds up — usually with only a small accuracy loss.
3
Generation acceleration: speculative decoding
Decode is slow because it is one token at a time. Speculative decoding fixes this. A small,
fast draft model proposes several tokens ahead. The big target model then checks them all
in one parallel pass and keeps the ones it agrees with. When the draft is often right, you get
several tokens for the cost of one check — a real speedup with identical output quality.
☞The intuition
Speculative decoding is a junior drafting a sentence and a senior approving it in one read.
If the junior is usually right, the senior reviews whole sentences at once instead of writing
word by word.
1

## [Slide 2]

LLM Companion
Session 6 · Serving: Production Acceleration
Figure 1: Quantization shrinks the model: int8 is 4× and int4 is 8× smaller than float32.
Figure 2: Speculative decoding: a small model drafts tokens, the big model verifies them in
parallel, and the accepted ones are kept. Read left to right.
2

## [Slide 3]

LLM Companion
Session 6 · Serving: Production Acceleration
4
Production serving patterns
Good servers batch cleverly. Continuous (in-flight) batching adds and removes requests
from a batch as they arrive and finish, keeping the GPU busy. Chunked prefill breaks a long
prompt into pieces so one big prefill does not block others. Paged attention stores the KV
cache in small pages (like virtual memory), avoiding waste and fragmentation. These are what
systems like vLLM do.
5
Metrics and economics
Serving is judged by numbers. Throughput is tokens per second across all users. Latency has
two parts: time-to-first-token (TTFT, the prefill wait) and time-per-output-token (TPOT,
the decode speed). Cost is usually quoted per million tokens. Optimisation is about more
tokens per second per dollar.
✎Worked example: Cost per million tokens
A GPU costs $2 per hour and serves 100 tokens per second, so 100 × 3600 = 360,000 tokens
per hour. The cost is
$2
360,000 per token × 106 ≈$5.6 per million tokens.
Doubling throughput halves this cost — which is why batching and compression matter.
✗Watch out
Compression and acceleration must not change outputs much. Speculative decoding is
exact (same distribution), but aggressive quantization can lower quality. Always measure
accuracy and latency together.
✓Key takeaway
Serving is optimised three ways. Compression: quantization (int8 ∼4×, int4 ∼8×
smaller) and pruning. Acceleration: speculative decoding (a draft model proposes,
the target verifies in parallel — faster, same quality). Production patterns: continuous
batching, chunked prefill, paged attention. Economics: throughput, latency
(TTFT, TPOT), and cost per million tokens (worked: ∼$5.6).
3
