---
source: CS 7 LLM Optimization II.pptx
course: llm-for-genai
kind: slides
module: unspecified
total_slides: 54
ingested_at: 2026-12-15
---

# CS 7 LLM Optimization II

<!-- slide:1 -->
## Slide 1: Large Language Models for Generative AI

Dr. Monali Mavani

<!-- slide:2 -->
## Slide 2

Large Language Models for Generative AI
The content for these slides has been obtained from books and various other source on the Internet
I here by acknowledge all the contributors for their material and inputs.
I have provided source information wherever necessary
I have added and modified the content to suit the requirements of the course
Disclaimer and Acknowledgement
Many slides are adopted from course notes of Zhou, S. (2026). Transformers in Practice. DeepLearning.AI

<!-- slide:3 -->
## Slide 3: Agenda

Efficiency in LLM Architectures: FlashAttention, GQA, MQA, MLA
Model Compression Techniques
  - Quantization
  - Distillation

<!-- slide:4 -->
## Slide 4: Quadratic attention in transformers

https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mamba-and-state
O(L) per token, O(L²) total across L tokens

<!-- slide:5 -->
## Slide 5

Standard Softmax Attention
Pros
Cons
Direct global context: Every token looks back at all earlier tokens without losing distant signals.
Fast parallel training: Computes all sequence positions simultaneously in one matrix pass.
Top accuracy ceiling: Sets the quality benchmark that faster approximations try to match.
Quadratic O(L²) cost: Doubling sequence length quadruples attention math and score-matrix memory.
Growing KV cache: Stored keys and values expand linearly with every token, straining VRAM.
Long-context wall: Runs out of GPU memory past 4K–8K tokens without tiling like FlashAttention.
Memory-bound decode: Generating each new token stalls on reading the entire KV cache from HBM.

<!-- slide:6 -->
## Slide 6

Which method attacks which cost
Filled tags = phases where the method helps
Compute · O(n²)
Training & prefill bound
Memory · KV cache
Decode & serving bound
FlashAttention –Exact
Exact, IO-aware — same math, far faster, Cuts HBM I/O, not FLOPs
Train
Prefill
Decode
MQA → GQA → MLA
Shrink what gets cached (GQA in Llama 3)
Train
Prefill
Decode
Sparse attention- Approximate - attend to fewer tokens
sliding window (simple) · NSA, DSA (learned)
Train
Prefill
Decode
PagedAttention
Manage the cache at serving time
Train
Prefill
Decode
Linear attention · KDA (Kimi Linear)
Attacks both — linear compute, and a fixed-size recurrent state replaces the growing cache
Train
Prefill
Decode
Efficiency gains are well established; “beats full attention” quality claims are still being independently verified.

<!-- slide:7 -->
## Slide 7: Memory traffic

Memory VRAM
LLM KV
cache
GPU
Compute units
Compute Units
fast
memory

<!-- slide:8 -->
## Slide 8: Attention data flow

GPU
Compute units
Compute Units
Memory VRAM
LLM
KV
cache
Q K
Q K
Q K
Q
K
Q K
Q K
Q K
Q K
Q K
Q K V
Load QK in compute unit

<!-- slide:9 -->
## Slide 9: Attention data flow

GPU
Compute units
Compute Units
Memory VRAM
LLM
KV
cache
Q
K
Q K V
Q K S
Q K S
Q K S
Q K S
Q K S
Q K S
Q K S
Q K S
Calculate attention score S

<!-- slide:10 -->
## Slide 10: Attention data flow

GPU
Compute units
Compute Units
Memory VRAM
LLM
KV
cache
Q K V
S
Q K S
Q K S
Q K S
Q
K
Q K S
Q K S
Q K S
Q K S
Q K S
Write back Score matrix (s) back to VRAM
S is huge : sequence length square (N2 ) length

<!-- slide:11 -->
## Slide 11: Attention data flow

GPU
Compute units
Compute Units
Memory VRAM
LLM
KV
cache
Q K V
S
S A
S A
S A
S A
S A
S A
S A
S A
Load S back in compute unit to calculate attention weights A : Apply Softmax

<!-- slide:12 -->
## Slide 12: Attention data flow

GPU
Compute units
Compute Units
Memory VRAM
LLM
KV
cache
Q K V
S
S A
S A
S A
S A
S A
S A
S A
S A
A
Write back A back to VRAM
A is huge : sequence length square (N2 ) length

<!-- slide:13 -->
## Slide 13: Attention data flow

GPU
Compute units
Compute Units
Memory VRAM
LLM
KV
cache
Q K V
S
A
A
A
A
A
A
A
A
A
Load A back in compute unit to calculate Final output O

<!-- slide:14 -->
## Slide 14: Attention data flow

GPU
Compute units
Compute Units
Memory VRAM
LLM
KV
cache
V
S
A
Q K V
V A O
V A O
V A O
V A O
V A O
V A O
V A O
V A O
Load V in compute unit to calculate Final output O

<!-- slide:15 -->
## Slide 15: Attention data flow

GPU
Compute units
Compute Units
Memory VRAM
LLM
KV
cache
V
S
A
Q K V
V A O
V A O
V A O
V A O
V A O
V A O
V A O
V A O
O
Write back O back to VRAM

<!-- slide:16 -->
## Slide 16: Memory bottlenecks

GPU
Compute units
Compute Units
Memory VRAM
LLM
KV
cache
V
S
A
Q K V
O
N2
Wasting memory B.W in reloading S and A, both are huge in size

<!-- slide:17 -->
## Slide 17: Naive attention flow

Compute units
Q K
S
S
Q⋅KT
S
A
softmax
VRAM
A
A V
O

<!-- slide:18 -->
## Slide 18: Naive attention flow

Compute units
Q⋅KT
Q K softmax V O
VRAM
S
S
S
A
A
A

<!-- slide:19 -->
## Slide 19: Naive attention flow

Compute units
Q⋅KT
Q K V O
VRAM
S
S
S
A
A
A
softmax

<!-- slide:20 -->
## Slide 20

Self-attention: what Flash Attention optimises
compute unit holds every intermediate: Q, K, S, A, V, O
Three matmuls and one softmax
Project each token → Q, K, V (each n × d)
S = Q Kᵀ / √d — scores (n × n): how strongly every query attends to every key
A = softmax(S) — weights (n × n): each row is a probability distribution (sums to 1)
O = A · V — output (n × d): a weighted blend of the value vectors
Why this matters: S and A are n × n — they grow quadratically with sequence length. Writing them to memory is the cost Flash Attention removes.

<!-- slide:21 -->
## Slide 21: Softmax

| s11 |  |  |
| --- | --- | --- |
| s21 | s22 |  |
| s31 | s32 | s33 |

S = Q⋅KT
attention scores
attention weights

| a11 |  |  |
| --- | --- | --- |
| a21 | a22 |  |
| a31 | a32 | a33 |

softmax(S)
attention from token 3 to token 1

| a31 | a32 | a33 |
| --- | --- | --- |

Softmax needs complete score rows
sum(escores )
escore
per query
The challenge: Traditional softmax needs all attention scores for a query to be available before it can normalize them. But FlashAttention processes attention in smaller blocks rather than materializing the entire attention matrix.
The idea: Online Softmax allows FlashAttention to compute the softmax incrementally, as each Key-Value block is processed.

<!-- slide:22 -->
## Slide 22: Flash attention

VRAM
Q K V
Compute units
Q K
V O
Softmax needs complete score rows
escore
sum(escores )
per query
Running values saved across blocks

| Running Value | Purpose |
| --- | --- |
| Current max score | Used for numerical stability |
| Running sum(escores) | Accumulates the softmax denominator |
| Output so far | Partial weighted sum of V, corrected at each step |

<!-- slide:23 -->
## Slide 23: Online Softmax – Computing Attention Incrementally

Online Softmax enables FlashAttention to compute exact attention block by block, without storing the complete attention score or probability matrix in GPU memory.
How does it work?
  - Process the first Key-Value block: Calculate attention scores between the query and the current Key block.
  - Maintain three running quantities:
    - Running maximum attention score: The largest attention score observed so far for that query. Helps maintain numerical stability.
    - Running normalization sum: Keeps track of the accumulated contributions needed for softmax normalization.
    - Running weighted value sum: Accumulates the contributions of the corresponding Value vectors.
  - Process the next Key-Value block:
    - Calculate its attention scores.
    - Update the three running quantities.
    - If a new, larger maximum attention score is encountered, adjust the previous accumulated contributions accordingly.
  - Repeat until all Key-Value blocks have been processed.
  - Produce the final attention output: Normalize the accumulated weighted value sum using the running normalization sum.

<!-- slide:24 -->
## Slide 24: Flash attention

VRAM
Q K V
Compute units
S
Q
K
V O
A
KV Cache eliminated redundant computation. But even for single-tokens attention computation, there's still a significant amount of data moving back and forth inside the GPU (Giant S and A matrices)
Split Q, K, V into blocks sized to fit in fast SRAM.
Compute Online Softmax
The full n×n S and A are never written to HBM (crossed out below).
Same FLOPs, far less HBM traffic → faster, and long sequences now fit.
Exact — mathematically identical to standard attention, no approximation.

<!-- slide:25 -->
## Slide 25: Flash attention

VRAM
Q K V
Compute units
Q K
V O
S
A
O
Mathematically identical to standard attention

<!-- slide:26 -->
## Slide 26

What Flash Attention is — and isn’t
What you get
Exact output — no approximation
Large memory-traffic savings → higher throughput
Fits context that standard attention can’t hold (100K+ tokens)
What it does NOT do
Remove quadratic exact-attention compute
Shrink KV-cache growth during autoregressive decode
Run without hardware-specific kernels
Touch the model weights — it’s a backend/kernel choice
Biggest practical win: it makes long context windows (100K+ tokens) feasible at all — a VRAM-capacity limit, not just a speed one.

<!-- slide:27 -->
## Slide 27

Using Flash Attention in practice
FlashAttention is a GPU kernel, not a change to the model — you almost never write it. Your job is to switch it on and confirm it is active, which comes down to two checks.
1 · Does your GPU support it?
Needs NVIDIA Ampere or newer:
A100 — Ampere
RTX 40-series, L40 — Ada
H100 — Hopper (FA-3)
B200 — Blackwell (FA-4)
Older cards (V100, T4): no FlashAttention — the framework falls back to standard attention.
2 · Is your framework using it?
Training / fine-tuning
PyTorch scaled_dot_product_attention auto-selects it, or HF attn_implementation="flash_attention_2" (fp16/bf16).
Confirm: it raises an error if unsupported — a clean load means it is on.
Serving
vLLM or TensorRT-LLM bundle it — on by default, nothing to build.
Confirm: the startup log names the attention backend it selected.
CPU-only
No FlashAttention — it is a CUDA kernel.
Instead: run llama.cpp / llama-cpp-python with GGUF quantisation for the same memory win.

<!-- slide:28 -->
## Slide 28

Sample question — accuracy is non-negotiable
A diagnostic AI for a rare disease reads a 2,000-token patient history. It must capture the exact relationship between every symptom mentioned — however far apart in the text. Accuracy is the only metric that matters; hardware cost is irrelevant. Standard softmax attention, or an “efficient” variant?
Answer: exact attention — standard softmax or FlashAttention. Both give the identical result; neither approximates.
FlashAttention is exact — it only tiles the computation into SRAM. “efficient” here does not mean “approximate.”
Avoid approximate variants: sparse and sliding-window drop entries from the N×N matrix, and linear attention never forms it — any of them can miss long-range symptom correlations.
At N = 2,000 the full matrix is tiny (~4M scores) — there is no accuracy-for-speed trade worth making.

<!-- slide:29 -->
## Slide 29

Sample question — OOM on a long prompt
A single A100 runs a 12k-token prompt. Standard attention throws an Out-of-Memory error — and not from the KV cache. You cannot change the model’s weights. How do you run the exact model without changing its output?
Answer: FlashAttention — same output, with attention memory cut from O(N²) to O(N).
The culprit is the intermediate N×N score matrix (~12k × 12k), materialised in HBM and growing quadratically with sequence length.
FlashAttention is IO-aware: it streams Q, K, V in blocks through fast SRAM (~20 MB) with running softmax statistics, so the full matrix is never stored.
Same FLOPs, exact same output — a kernel change, not a model change. (It fixes the score matrix; KV-cache growth is a separate problem.)

<!-- slide:30 -->
## Slide 30: MQA and GQA

Multi-query attention (MQA)
Standard Attention

<!-- slide:31 -->
## Slide 31: MQA and GQA

Grouped-query attention (GQA)
GQA: Model keeps multiple query heads but reduces no. of distinct key and value heads by grouping them
Reduces KV-cache memory
It lowers memory bandwidth pressure during inference
MQA / GQA — Exact attention computation. They reduce the number of K,V projections (one shared K,V in MQA; G groups of K,V in GQA), but each query head still computes full softmax over the entire sequence.
The "loss" relative to MHA is representational capacity baked in at training time, not an inference-time approximation
A GQA model and an MHA model are simply different models; for a given GQA model, attention is exact

<!-- slide:32 -->
## Slide 32

Multi-head Latent Attention (MLA)
Same goal as GQA — shrink the KV cache — but a completely different route.
The problem both solve
During autoregressive decoding, every past token’s K and V sit in the KV cache. With MHA that’s num_heads × head_dim per token per layer — at long contexts this dominates GPU memory.
Two strategies, one goal
MHA (standard)
h → K, V
Cache: full K + full V
per token per layer
→ Large
GQA
h → K, V (shared across head groups)
Cache: fewer K + V heads
e.g. 8 heads → 2 KV groups = 4× smaller
→ Smaller
MLA (DeepSeek-V2/V3)
h → c_KV → K, V
Cache: only c_KV (tiny latent)
K, V rebuilt on the fly from learned projections
→ Much smaller (~10× vs MHA)
GQA = share K/V heads across groups → fewer vectors to cache. MLA = compress the hidden state to a small latent c_KV, cache only that, and reconstruct K/V on demand from learned (fixed) up-projection weights.

<!-- slide:33 -->
## Slide 33

MLA: how the compression works
The general trick
M = U × V
M : (n × m) big matrix
U : (n × r) thin
V : (r × m) thin
r ≪ n, m — the bottleneck of width r stores far fewer numbers than M.
What MLA plugs into each slot
M = the full K/V projection (what standard attention computes from h)
V = down-projection h → c_KV (compress to dimension r)
U = up-projection c_KV → K, V (reconstruct on demand)
Cache only c_KV. U is fixed weights (learned at training) — adds compute, but zero extra cache per token.
Trade-offs vs GQA
Ref: magazine.sebastianraschka.com/p/visual-attention-variants
MLA is a KV-cache compression strategy inside attention

<!-- slide:34 -->
## Slide 34: MLA

Instead of caching full-resolution key and value tensors as in MHA and GQA, MLA stores a latent representation
Essentially, it is a cache compression strategy embedded inside attention
https://magazine.sebastianraschka.com/p/visual-attention-variants
DeepSeek V2/V3, Kimi K2, GLM-5, Ling 2.5, Mistral Large 3, Sarvam 105B

<!-- slide:35 -->
## Slide 35

Sarvam 30B stays with GQA — at smaller scale the extra complexity isn’t worth it.

<!-- slide:36 -->
## Slide 36: Model Compression Classical compression (quantization, distillation) is model-agnostic — it came from the CNN era and applies to any neural network.

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:37 -->
## Slide 37: Symmetric Quantization

symmetric quantization: range of the original floating-point values is mapped to a symmetric range around zero in the quantized space
0 in FP32 is 0 in INT 8
E.g. absolute maximum (absmax) quantization
b = no of bytes that we want to quantize to (8)
α = highest absolute value, range to perform the linear mapping
S= Scale factor
DeQuantization
Quantization
https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization

<!-- slide:38 -->
## Slide 38: Asymmetric Quantization

Asymmetric quantization: not symmetric around zero
It maps the minimum (β) and maximum (α) values from float range to minimum and maximum values of the quantized range
E.g. zero-point quantization
DeQuantization
Quantization
https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization

<!-- slide:39 -->
## Slide 39: Quantization

https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization

<!-- slide:40 -->
## Slide 40: Quantization

Post-Training Quantization (PTQ)
  - Zero Retraining Overhead: Converts an already fully-trained model to lower bit-widths using only a small calibration dataset, making it fast, cheap, and easy to deploy.
  - Optimal for High Precision: Preserves model accuracy extremely well at 8-bit precision, but can suffer noticeable accuracy degradation when pushing down to ultra-low bit-widths (e.g., 2-bit or 3-bit).
Quantization-Aware Training (QAT)
  - Simulates Noise During Training: Inserts fake-quantization operators into the network during training or fine-tuning so the weight parameters dynamically adapt to precision loss.
  - Superior Low-Bit Accuracy: Recovers maximum model accuracy even at extreme quantization levels (e.g., 2-bit or 4-bit), but requires significant GPU compute, time, and access to full training datasets.
Quantization Approaches
  - Weight-Only (W4A16): Keeps activations in FP16/BF16 while storing weights in 4-bit integers. Reduces VRAM usage by ~4x with negligible perplexity degradation (GPTQ, AWQ).
  - Weight + Activation (W8A8): Quantizes both weights and activations to 8-bit integers to speed up compute operations on specialized matrix engines (SmoothQuant).

<!-- slide:41 -->
## Slide 41

Formats & Hardware Compatibility
  - GGUF: Unified file format built for llama.cpp. Optimized for CPU execution and Apple Silicon, supporting partial offloading to GPUs.
  - NF4: 4-bit NormalFloat data type tailored for normally distributed neural network weights, primarily used during QLoRA parameter-efficient fine-tuning.
  - FP8: Native 8-bit floating-point format hardware-supported on modern GPUs (e.g., NVIDIA H100/H200).
LLM Quantization Deployment Strategies
  - Rapid Testing & Tuning (bitsandbytes): Quantizes full-precision models on-the-fly during VRAM loading — best for fast developer prototyping and QLoRA fine-tuning with zero offline prep.
  - Production GPU Serving (AWQ / GPTQ): Pre-quantizes weights offline using calibration datasets —e.g., vLLM
  - Local & Edge Execution (GGUF): Single-file binary format built for llama.cpp — enables flexible inference across CPU RAM, Apple Silicon, and partial GPU memory offloading.
Quantization

<!-- slide:42 -->
## Slide 42: Knowledge Distillation (KD)

The generic firamework ofi teacher-student knowledge distillation training. (Image source: Gou et al. 2020)
Goal: Transfer knowledge from expensive teacher model(s) into a smaller* student model, while retaining capabilities.
*Self-distillation uses the same-sized student and teacher, and can still result in befler performance.
Credits : Rishabh Agarwal, https://www.youtube.com/watch?v=O1AR4iL30mg

<!-- slide:43 -->
## Slide 43: Distillation: teach a small model from a big one

Concept. A large teacher model produces outputs (or output distributions) that the student learns to mimic. The student ends up smaller, cheaper, and specialized to the teacher's behavior on a specific task.
Two flavors in practice:
  - Response distillation (what most teams actually do): teacher generates a dataset; student is fine-tuned on it with normal cross-entropy loss. No logit access required. Works with any teacher, including closed APIs
  - Logit distillation (classical Hinton): student model aligns its output token probabilities (logits) with the larger teacher model by minimizing KL Divergence. Requires open access to teacher logits. Used in research and for creating new small base models.
Real examples: Llama-3.2-1B and 3B were distilled from larger Llama models. DeepSeek-R1-Distill-Qwen/Llama variants. Gemma-2-2B from larger Gemma

<!-- slide:44 -->
## Slide 44: Distillation Using “Synthetic Data”

Prompts
e.g., What is knowledge distillation?
Outputs
Knowledge distillation is a technique in machine learning where a smaller model (the "student") is trained to mimic the behavior ofi a larger model …
Train using next token-prediction
Prompts
Synthetic Data
Initially popularized by Sequence-Level Knowledge Distillation (EMNLP, 2016).
Supervised Fine-Tuning (SFT)
Synthetic Data Generation
Credits : Rishabh Agarwal, https://www.youtube.com/watch?v=O1AR4iL30mg

<!-- slide:45 -->
## Slide 45: Distilling step-by-step

Distilling Step-by-Step! Outperforming Larger Language Modelswith Less Training Data and Smaller Model Sizes

<!-- slide:46 -->
## Slide 46: When to reach for distillation vs alternatives

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:47 -->
## Slide 47: References

https://magazine.sebastianraschka.com/p/visual-attention-variants
https://magazine.sebastianraschka.com/p/recent-developments-in-llm-architectures
Hands-On Large Language Models by Jay Alammar and Maarten Grootendorst, Oreilly : Ch- 3
https://magazine.sebastianraschka.com/p/beyond-standard-llms
https://docs.nvidia.com/nim/benchmarking/llm/latest/metrics.html
https://huggingface.co/docs/transformers/en/quantization/overview
https://huggingface.co/blog/merve/quantization
https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization
Research Papers
DeepSeek-V2: A Strong, Economical, and EfficientMixture-of-Experts Language Model
MIXED PRECISION TRAINING
FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness
Distilling Step-by-Step! Outperforming Larger Language Modelswith Less Training Data and Smaller Model Sizes

<!-- slide:48 -->
## Slide 48: Extra slides not for exam MLA math

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:49 -->
## Slide 49

One number MLA shrinks
KV-cache size per token per layer — the decode bottleneck.
Multi-Head Attention (MHA)
Store K and V, every head, every token, every layer.
cache = 2 · nh · dh
= 2 · 128 · 128 = 32,768
numbers per token per layer
128 heads · each head has its own K and V (each 128 wide)
MLA
MLA target
Cache one small latent vector per token.
cache = 576
≈ 55 × smaller
Same model quality — in fact, DeepSeek reports better.
All numbers are DeepSeek-V2 configuration: 128 heads, 128-wide each.

<!-- slide:50 -->
## Slide 50

MLA
Solid path = the definition (training). Dashed path = the inference shortcut that skips the grey box.
  - DEFINITION — what K, V are (used in training)
  - ctKV = WDKV ht (compress)
  - ktC = WUK ctKV (up-project the key)
  - vtC = WUV ctKV (up-project the value)
  - The two W matrices are real, learned weights. This is how the model computes K, V during training.

<!-- slide:51 -->
## Slide 51

Factorization — compress, then reconstruct
Replace the dense h → K, V map with a bottleneck at width dₒ = 512.
1
Compress
c = WDKV · h
Squeeze the wide hidden vector h into a small latent c.
c is the ONLY thing cached — one small vector per token
2
Reconstruct
k = WUK · c v = WUV · c
Expand c back into full per-head keys K and values V.
Dimensions
k, v ∈ ℝ16384 full K, V (128 heads × 128)
WUK, WUV ∈ ℝ16384 × 512
Each head gets its OWN K and V — nothing shared between heads (unlike MQA / GQA)
Dimensions
h ∈ ℝ5120 hidden state
c ∈ ℝ512 latent
WDKV ∈ ℝ512 × 5120 squeeze

<!-- slide:52 -->
## Slide 52

Trick — the up-projection vanishes
At inference, you never actually rebuild K. Here's why.
Score we want to compute:
score = q⊤ · k
Substitute k = (W-UK) · c :
score = q⊤ · (WUK · c)
Rearrange (move W-UK leftward):
score = (WUK⊤ · q)⊤ · c
The matrix product (WUK⊤ · q) does not depend on which past token j we're scoring against. Compute it ONCE per query, then attend that modified query against the cached latent c directly.
K is never rebuilt at inference.

<!-- slide:53 -->
## Slide 53

Same trick for V
The other up-projection (WUV) folds into the output projection (WO)
Step 1 — the output is a weighted blend of values. aⱼ = weight on token j, vⱼ = its value:
o = Σ aj · vj
Step 2 — every value is W·c, so pull the shared W out of the sum (it does not depend on j):
o = WUV · (Σ aj · cj)
Step 3 — the output matrix glues onto W, giving ONE precomputed matrix:
u = (WO · WUV) · (Σ aj · cj)
Precompute the product (WO · WUV) once. The attention computes a weighted sum of the cached latents cⱼ — V is never rebuilt either. Attention runs entirely in the 512-wide latent space.

<!-- slide:54 -->
## Slide 54: Models Adopting MLA

DeepSeek V3/R1, V3.1 etc. normalized the design after its introduction in V2
Kimi K2 kept the DeepSeek recipe and scaled it up
GLM-5 adopted MLA together with DeepSeek Sparse Attention (from DeepSeek V3.2)
Ling 2.5 paired MLA with a linear-attention hybrid
Sarvam released two models where the 30B model stayed with classic GQA and the 105B model switched to MLA
