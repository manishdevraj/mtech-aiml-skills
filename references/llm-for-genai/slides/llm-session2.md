---
subject: llm-for-genai
source_type: slides
original_file: "raw_sources/llm-for-genai/sem3/LLM session2.pdf"
sha256: 2c63ff59f2dd7c7fa7407b5c370afb90f0fc2b16d2b91110f8ca9387bfa42a49
page_count: 3
---

# LLM session2

## [Slide 1]

LLM Companion
Session 2 · LLM Training
LLMS FOR GENERATIVE AI
LLM Training
Pre-training, causal vs masked objectives, the data pipeline, continuous pre-training
and domain adaptation, and scaling laws.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Pre-training
Pre-training is how a base LLM is built. The model reads a huge corpus and learns to predict
the next token, over and over. No human labels are needed — the text is its own answer key.
This is called self-supervised learning, and it is where almost all of an LLM’s knowledge comes
from.
☞The intuition
Pre-training is reading the whole library with a bookmark that hides the next word. Each
time, the model guesses the word, checks, and adjusts. After billions of guesses it has
absorbed grammar, facts and style — no teacher, just the text.
2
Training objectives
Two main objectives exist. A causal language model predicts the next token from the tokens
before it, left to right. This is what generative models (GPT, Llama) use. A masked language
model hides some tokens in the middle and predicts them from both sides. This is what BERT
uses for understanding. Generation needs the causal objective.
3
Data and pipeline
The data pipeline matters as much as the model. Raw text is collected, then cleaned (remove
junk and duplicates), then tokenized, then fed to training. Deduplication is vital: repeated
text makes the model memorise instead of generalise. Quality and diversity of data strongly
shape the final model.
4
Continuous pre-training and domain adaptation
A general base model can be specialised. Continuous pre-training (CPT) keeps training
the base model on domain text — medical papers, legal documents, code. This is domain
adaptation: the model keeps its general ability but gains depth in the new area. It is cheaper
than training from scratch.
1

## [Slide 2]

LLM Companion
Session 2 · LLM Training
Figure 1: The pre-training pipeline. Read left to right: collect, clean, tokenize, train — then
optionally continue on domain text.
5
Scaling laws
Scaling laws describe how performance improves with size. Loss falls as a smooth power
law when you add parameters N, data D, or compute C. The famous Chinchilla result
says: for a fixed compute budget, balance model size and data — roughly 20 training tokens per
parameter. A useful compute estimate is
C ≈6 N D,
in floating-point operations (FLOPs).
✎Worked example: Chinchilla-optimal data and compute
A model with N = 70 billion parameters should see about 20 × 70B = 1.4 trillion tokens.
The training compute is roughly
C ≈6 × (70 × 109) × (1.4 × 1012) ≈5.9 × 1023 FLOPs.
Doubling the model without adding data wastes compute — scaling laws say grow both
together.
Figure 2: A scaling law: loss falls as a power law with compute. Big early gains, then diminishing
returns — but predictable.
2

## [Slide 3]

LLM Companion
Session 2 · LLM Training
⋆Everyday picture
Scaling laws are like studying for an exam. More hours help, but with diminishing returns,
and in a predictable way. Chinchilla adds: match the number of practice questions (data)
to how much you study (model size).
✗Watch out
More parameters is not automatically better. A big model trained on too little data
is under-trained and wastes compute. Scaling laws tell you to grow model and data
together.
✓Key takeaway
Pre-training is self-supervised next-token prediction on a huge corpus. Objectives:
causal LM (left-to-right, for generation) vs masked LM (BERT, for understanding).
The data pipeline (collect, clean, dedup, tokenize) is critical.
Continuous pre-
training gives domain adaptation. Scaling laws: loss is a power law in N, D, C;
Chinchilla says ∼20 tokens/parameter and C ≈6ND. Worked: 70B params →1.4T
tokens →∼5.9 × 1023 FLOPs. Grow model and data together.
3
