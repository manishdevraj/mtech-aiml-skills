---
subject: llm-for-genai
source_type: slides
original_file: "raw_sources/llm-for-genai/sem3/LLM session3.pdf"
sha256: 33ec298b003b1ad2296be56d0977dbf5fd8ae741331da232ba5692108309680a
page_count: 3
---

# LLM session3

## [Slide 1]

LLM Companion
Session 3 · Architecture Advances
LLMS FOR GENERATIVE AI
Advancements in LLM Architec-
ture
Normalization (pre-norm, RMSNorm), positional encoding (RoPE), activations (GELU,
GLU, SwiGLU), and Mixture of Experts.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Why architectures keep changing
The transformer block has been improved in many small ways. Each change makes training more
stable, cheaper, or more capable. This session covers the four that matter most today: better
normalization, better positional encoding, better activations, and Mixture of Experts.
2
Normalization
Normalization keeps the numbers flowing through the network in a healthy range. Early
transformers used post-norm (normalize after the block); modern ones prefer pre-norm
(normalize before), which trains more stably at depth. RMSNorm is a cheaper variant: it
scales by the root-mean-square of the values and skips subtracting the mean, saving compute
with no loss in quality.
3
Positional encoding: RoPE
Attention has no built-in sense of word order, so we add positional encoding. The modern
favourite is RoPE (Rotary Position Embedding). It rotates the query and key vectors by an
angle that depends on position. The dot product between two tokens then depends on their
relative distance, which generalises better to longer sequences.
☞The intuition
RoPE is like putting each word on a clock face at an angle set by its position. Two words
that are the same distance apart always have the same angle between them, wherever they
sit in the sentence. Attention reads that angle as “how far apart are we?”.
4
Activations: GELU, GLU, SwiGLU
The feed-forward network needs a nonlinear activation. GELU is a smooth version of ReLU.
Gated Linear Units (GLU) multiply two linear projections, letting the network control what
passes through. SwiGLU combines a smooth gate with GLU and is now common in strong
1

## [Slide 2]

LLM Companion
Session 3 · Architecture Advances
models, because it works better for the same size.
5
Mixture of Experts
Mixture of Experts (MoE) makes models bigger without making them slower. Instead of one
feed-forward network, there are many experts. A small gating network routes each token
to only a few experts — say the top-2. So the model has huge total capacity but runs only a
small active part per token. This is sparse activation.
✎Worked example: Active versus total parameters
An MoE layer has 8 experts and routes each token to the top-2. The active fraction is
2
8 = 25%.
So a model with the parameter count of a huge dense model runs with only about a quarter
of the expert-parameters active per token — big capacity, modest cost.
Figure 1: Mixture of Experts: total capacity is large, but only the routed experts (here 2 of 8,
25%) are active per token.
Figure 2: Four modern advances layered onto the transformer block. Read left to right.
2

## [Slide 3]

LLM Companion
Session 3 · Architecture Advances
⋆Everyday picture
MoE is a hospital with many specialists. A patient does not see all of them — the front
desk (the gate) sends them to the two they need. The hospital is huge, but each visit is
quick.
✗Watch out
MoE saves compute per token but not memory: all experts must be stored, even though
few run. And bad routing can leave some experts unused. Load-balancing the gate is
part of training an MoE well.
✓Key takeaway
Modern advances improve the transformer block. RMSNorm and pre-norm give cheaper,
more stable training. RoPE encodes relative position by rotating Q and K, generalising to
long context. SwiGLU (gated activation) beats plain GELU for the same size. Mixture
of Experts routes each token to the top-k of many experts (sparse activation): worked
2/8 = 25% active. MoE saves compute per token but still needs memory for all experts
and careful load-balancing.
3
