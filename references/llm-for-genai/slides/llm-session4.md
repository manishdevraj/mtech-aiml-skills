---
subject: llm-for-genai
source_type: slides
original_file: "raw_sources/llm-for-genai/sem3/LLM session4.pdf"
sha256: c10ae34a1268c6ccf19cbb04131cda7bf13a3babd04d1ba3c04910f18904ed39
page_count: 3
---

# LLM session4

## [Slide 1]

LLM Companion
Session 4 · Training Attention Efficiency
LLMS FOR GENERATIVE AI
Training & Attention Efficiency
Memory bottlenecks, mixed-precision training, IO-aware FlashAttention, long-context
training (Ring Attention), and attention efficiency variants.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Why training is memory-hungry
Training a big model is limited less by raw speed and more by memory. Three things fill the
GPU. Weights (the parameters), gradients (one per weight), and optimizer states (extra
numbers the optimizer keeps). Activations (intermediate values saved for the backward pass)
add more, growing with batch and sequence length.
✎Worked example: The memory bill of Adam
The Adam optimizer keeps two extra values per weight (a momentum and a variance),
usually in 32-bit. So per parameter you store: weights 4 bytes, gradients 4 bytes, Adam
states 8 bytes — about
4 + 4 + 8 = 16 bytes per parameter.
A 1-billion-parameter model then needs about 16 GB just for weights, gradients and
optimizer states, before activations. This is why training needs so much memory.
2
Mixed-precision training
Mixed-precision training stores and computes in 16-bit (fp16 or bf16) instead of 32-bit,
roughly halving memory and speeding up maths. A 32-bit master copy of the weights is kept
for accuracy, and loss scaling stops tiny gradients from vanishing in 16-bit. It is now standard.
3
IO-aware attention: FlashAttention
Standard attention builds the full n × n score matrix in memory — slow because of all the
memory reads and writes. FlashAttention is IO-aware: it computes attention in tiles that
fit in fast on-chip memory and never stores the whole matrix. Same answer, far fewer memory
trips, so it is much faster and uses less memory.
1

## [Slide 2]

LLM Companion
Session 4 · Training Attention Efficiency
Figure 1: Training memory per parameter. Optimizer states (Adam) are the biggest single cost
— read the bars as bytes per parameter.
☞The intuition
Standard attention is copying a huge spreadsheet to your desk, working on it, and copying
it back — many slow trips. FlashAttention works on one small block at a time on the
desk, so it barely touches the filing cabinet. Same result, far less walking.
4
Long context and attention variants
Because attention is O(n2), long inputs are costly. Ring Attention splits a long sequence
across devices that pass pieces around, enabling very long context. Other attention variants —
sparse (attend to a subset), linear, and sub-quadratic — lower the cost toward linear in n,
trading some accuracy for scale.
Figure 2: Standard attention cost grows as n2; efficient variants aim for roughly linear growth,
which is what makes long context affordable.
2

## [Slide 3]

LLM Companion
Session 4 · Training Attention Efficiency
⋆Everyday picture
Mixed precision is weighing ingredients to the gram instead of the milligram — accurate
enough, and much faster. FlashAttention is prepping in small batches on the counter
rather than hauling everything from the pantry each time.
✗Watch out
Lower precision can cause numerical problems if done carelessly — hence the fp32
master copy and loss scaling. And cheaper attention variants can lose some quality; use
them when context length truly demands it.
✓Key takeaway
Training is memory-bound: weights, gradients, optimizer states and activations.
Adam costs ∼16 bytes/parameter (4 + 4 + 8), so 1B params ≈16 GB before activations.
Mixed precision (fp16/bf16 + fp32 master + loss scaling) roughly halves memory.
FlashAttention is IO-aware — tiled, never materialising the n × n matrix. Attention is
O(n2); Ring Attention and sparse/linear variants enable long context.
3
