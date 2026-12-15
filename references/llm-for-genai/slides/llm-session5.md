---
subject: llm-for-genai
source_type: slides
original_file: "raw_sources/llm-for-genai/sem3/LLM session5.pdf"
sha256: 93bdf4b2e1329a76bb6bafc36c4210313f6d6e3477205c57fbb8bb15bf2bd353
page_count: 3
---

# LLM session5

## [Slide 1]

LLM Companion
Session 5 · Serving: Decoding KV-cache
LLMS FOR GENERATIVE AI
LLM Serving: Decoding & KV-
cache
Two-phase inference, decoding strategies (greedy, beam, top-k, top-p, temperature),
inference bottlenecks, and KV-caching (MQA, GQA, MLA).
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
How an LLM generates: two phases
Serving an LLM has two phases. Prefill reads the whole prompt at once and builds the KV
cache. Decode then generates one token at a time, each time attending to the cache. Prefill is
fast and parallel; decode is the slow part, because it is sequential — one token, then the next.
☞The intuition
Prefill is skimming a question in one glance. Decode is writing the answer word by word,
pausing after each to decide the next. Most of the waiting is in the word-by-word writing.
Figure 1: Two-phase inference: prefill builds the cache, then decode emits tokens one at a time.
Read left to right.
2
Decoding strategies
At each step the model gives a probability over all tokens. A decoding strategy picks one.
• Greedy — always take the single most likely token. Fast but repetitive.
• Beam search — keep the best few partial sequences and extend them. Good for exact
tasks.
1

## [Slide 2]

LLM Companion
Session 5 · Serving: Decoding KV-cache
• Top-k — sample only from the k most likely tokens.
• Top-p (nucleus) — sample from the smallest set whose probability adds up to p.
• Temperature — divide the logits by T before softmax: low T sharpens (safer), high T
flattens (more creative).
✎Worked example: Temperature and top-p
Probabilities (0.50, 0.25, 0.15, 0.10). With top-p = 0.9: running totals are 0.50, 0.75, 0.90,
so we keep the first three tokens and sample among them. Lowering temperature to 0.5
would make the 0.50 token even more dominant; raising it to 2 would even them out.
Figure 2: Decoding strategies, from deterministic (greedy) to diverse (high temperature / top-p).
3
Inference bottlenecks and KV-caching
Decode is limited by memory bandwidth, not maths: each new token must read the whole
KV cache. The cache stores the keys and values of all previous tokens, so attention does not
recompute them. But it grows with sequence length and eats memory.
✎Worked example: KV-cache size
Per token the cache stores a key and a value in every layer:
2 × (layers) × (model dim) × (bytes).
For 32 layers, model dim 4096, in 16-bit (2 bytes): 2 × 32 × 4096 × 2 = 524,288 bytes ≈0.5
MB per token. A 2048-token sequence then needs about 1 GB of cache.
4
Shrinking the KV cache
Because the cache is the bottleneck, we shrink it. Multi-Query Attention (MQA) shares one
key/value across all heads. Grouped-Query Attention (GQA) shares them across groups
of heads — a middle ground used by most modern models. Multi-head Latent Attention
(MLA) compresses the cache further. All cut memory and speed up decode.
2

## [Slide 3]

LLM Companion
Session 5 · Serving: Decoding KV-cache
⋆Everyday picture
The KV cache is your notes from a long meeting. You do not re-listen to the whole meeting
for each new point — you glance at your notes. MQA/GQA are writing shorter, shared
notes so the glance is quicker.
✗Watch out
Greedy and low temperature can make text repetitive or dull; high temperature can make
it incoherent. Most real systems use top-p with a moderate temperature as a balance.
✓Key takeaway
Inference has two phases: prefill (build the KV cache) and sequential decode. De-
coding strategies: greedy, beam, top-k, top-p (worked: p=0.9 keeps 3 tokens), and
temperature (low sharpens, high flattens). Decode is memory-bandwidth bound by
the KV cache (worked: ∼0.5 MB/token, ∼1 GB at 2048 tokens). MQA, GQA and
MLA shrink the cache to speed up decode.
3
