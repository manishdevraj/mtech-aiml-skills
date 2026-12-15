---
subject: llm-for-genai
source_type: slides
original_file: "raw_sources/llm-for-genai/sem3/LLM session8.pdf"
sha256: 17181ebe45c5df346f096a582f4d8ae8ecaa3f094e82bcfad20acb0ff97d329c
page_count: 2
---

# LLM session8

## [Slide 1]

LLM Companion
Session 8 · Mid-Semester Revision
LLMS FOR GENERATIVE AI
Mid-Semester Revision
A recap of Sessions 1–7: the transformer, training and scaling, architecture advances,
efficiency, serving, and fine-tuning, with key formulas and mixed practice.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
What the first half built
This is a recap of Sessions 1–7 for the mid-semester test. Nothing new is added; the aim is
to see how the pieces connect and to drill the key facts. The arc is simple: understand the
transformer (S1), see how it is trained (S2), learn the modern architecture tweaks (S3), make
training efficient (S4), serve it well (S5–S6), and fine-tune it for a task (S7).
Figure 1: The first-half arc. Read left to right: transformer, training, architecture, efficiency,
serving, fine-tuning.
2
Foundations and training (S1–S2)
An LLM predicts the next token using self-attention softmax(QK⊤/√dk)V , which is O(n2).
Tokenization (BPE) feeds it subwords. Pre-training is self-supervised next-token prediction;
scaling laws and Chinchilla say ∼20 tokens per parameter with compute C ≈6ND.
3
Architecture, efficiency, serving, fine-tuning (S3–S7)
Modern models use RMSNorm, RoPE, SwiGLU and Mixture of Experts (sparse, top-k of
many experts). Training is memory-bound (Adam ∼16 B/param), eased by mixed precision
and FlashAttention. Serving is two-phase (prefill + decode), limited by the KV cache
(∼0.5 MB/token), with top-p/temperature decoding, quantization, speculative decoding
and continuous batching. Fine-tuning uses PEFT/LoRA (a low-rank update, ∼1.6% of
params).
1

## [Slide 2]

LLM Companion
Session 8 · Mid-Semester Revision
✎Worked example: Four quick recalls
(1) Attention at n=2000 costs 4× the cost at n=1000 (n2). (2) A 70B model wants ∼1.4T
tokens. (3) KV cache at 32 layers, dim 4096, fp16 ≈0.5 MB/token. (4) LoRA rank 8 on a
1000 × 1000 matrix trains 1.6% of the weights.
Figure 2: Four formulas for the mid-sem exam: attention O(n2), compute 6ND, KV cache per
token, and LoRA’s parameter fraction.
✓Key takeaway
Mid-sem essentials. Self-attention softmax(QK⊤/√dk)V , O(n2); decoder/encoder/enc-
dec families; BPE. Pre-training + scaling laws (C ≈6ND, 20 tokens/param). Archi-
tecture: RMSNorm, RoPE, SwiGLU, MoE. Efficiency: Adam ∼16 B/param, mixed
precision, FlashAttention. Serving: prefill/decode, KV cache (∼0.5 MB/token),
top-p, speculative decoding. Fine-tuning: LoRA (∼1.6%).
2
