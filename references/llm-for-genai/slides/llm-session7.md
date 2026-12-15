---
subject: llm-for-genai
source_type: slides
original_file: "raw_sources/llm-for-genai/sem3/LLM session7.pdf"
sha256: d127843699a2037b2f8082b30e162cd822af607b472c97a3ace610fe0704e1ca
page_count: 3
---

# LLM session7

## [Slide 1]

LLM Companion
Session 7 · Fine-tuning
LLMS FOR GENERATIVE AI
LLM Fine-tuning
Full fine-tuning, SFT, instruction tuning, prompt/prefix tuning, PEFT (LoRA, QLoRA,
adapters), model merging and distillation.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Why fine-tune
A base model knows language but is not shaped for a task. Fine-tuning adapts it using a
smaller, targeted dataset. The question is how much to change. Full fine-tuning updates every
weight — powerful but costly. Cheaper methods update only a little and reach almost the same
quality.
2
SFT, instruction tuning and prompt tuning
Supervised fine-tuning (SFT) trains on input–output pairs for a task. Instruction fine-
tuning (IFT) trains on many tasks phrased as instructions, so the model learns to follow
instructions in general — this is what turns a base model into a helpful assistant. Prompt
and prefix tuning go lighter still: they freeze the model and learn only a small set of “virtual
tokens” prepended to the input.
3
PEFT: LoRA and QLoRA
Parameter-Efficient Fine-Tuning (PEFT) changes few weights. The star method is LoRA
(Low-Rank Adaptation). Instead of updating a big weight matrix W (size d × k), LoRA freezes
it and learns a small low-rank update ∆W = BA, where A is r × k and B is d × r with a small
rank r. Only A and B are trained.
✎Worked example: How few parameters LoRA trains
A weight matrix is d = k = 1000, so full fine-tuning updates 1000 × 1000 = 1,000,000
weights. LoRA with rank r = 8 trains
r(d + k) = 8 × (1000 + 1000) = 16,000 parameters,
only 16,000/1,000,000 = 1.6% of the full count. Same adaptation, a fraction of the cost.
QLoRA goes further: it quantizes the frozen base model to 4-bit and trains LoRA on top, so
a large model can be fine-tuned on a single GPU. Adapters are a related idea: small trainable
modules inserted between layers.
1

## [Slide 2]

LLM Companion
Session 7 · Fine-tuning
Figure 1: LoRA trains a tiny fraction (here 1.6%) of the parameters a full fine-tune would — a
huge saving.
4
Model merging and distillation
Two more adaptation tools. Model merging combines the weights of several fine-tuned models
into one that has all their skills, with no extra training. Distillation trains a small student
model to copy a large teacher, transferring ability into a cheaper model.
Figure 2: The adaptation path: start from a base model, instruction-tune, then apply PEFT for
a task-ready model. Read left to right.
⋆Everyday picture
Full fine-tuning is rewriting a whole textbook for one class. LoRA is adding a thin set of
sticky-note corrections — the book is unchanged, and a few notes adapt it. Far less work,
almost the same result.
✗Watch out
Fine-tuning can cause catastrophic forgetting: the model loses general skills while
learning the new task. PEFT methods like LoRA reduce this, because the base weights
are frozen.
2

## [Slide 3]

LLM Companion
Session 7 · Fine-tuning
✓Key takeaway
Fine-tuning adapts a base model. Full fine-tuning updates all weights; SFT trains on
task pairs; instruction tuning (IFT) teaches instruction-following. PEFT changes few
weights: LoRA learns a low-rank ∆W = BA (worked: rank 8 on a 1000 × 1000 matrix =
16k params, 1.6%); QLoRA quantizes the base to 4-bit; adapters insert small modules.
Model merging combines fine-tunes; distillation shrinks a teacher into a student. PEFT
also reduces catastrophic forgetting.
3
