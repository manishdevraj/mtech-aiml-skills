---
subject: llm-for-genai
source_type: slides
original_file: "raw_sources/llm-for-genai/sem3/LLM session1.pdf"
sha256: b874ffffbe1a7a3161cf2c5390dbab28acafd5a674876b89ac665164f2550202
page_count: 3
---

# LLM session1

## [Slide 1]

LLM Companion
Session 1 · Foundations of LLMs
LLMS FOR GENERATIVE AI
Foundations of Large Language
Models
What an LLM is, self-attention and the transformer, the building blocks, the three
architectures (decoder/encoder/enc-dec), and tokenization.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
What a large language model is
A large language model (LLM) is a neural network trained to predict the next token in a
sequence of text. A token is a chunk of text — often a word or part of a word. Given some
tokens, the model outputs a probability for every possible next token. Generative AI then
samples from those probabilities to produce new text, one token at a time.
☞The intuition
An LLM is an extreme version of phone keyboard autocomplete. It has read a huge slice
of the internet, so its guess for the next word is very good. Generation is just pressing
“accept” on its guess, again and again.
Figure 1: An LLM turns tokens into next-token probabilities. Read left to right: tokens in,
probabilities out, sample, repeat.
2
Attention and the transformer
LLMs are built from transformers. The core idea is self-attention: each token looks at the
other tokens and decides which matter for predicting the next one. Each token forms a query
1

## [Slide 2]

LLM Companion
Session 1 · Foundations of LLMs
Q, a key K, and a value V . Attention scores are
Attention(Q, K, V ) = softmax
 
QK⊤
√dk
!
V,
where the √dk scaling keeps the scores stable. Multi-head attention runs several such attentions
in parallel, so the model can attend to different things at once.
✗Watch out
Self-attention is O(n2) in the sequence length n: every token attends to every other.
Double the context and you roughly quadruple the attention cost. This is why long context
is expensive (Session 4).
Figure 2: Attention cost grows with the square of the sequence length. Read n on the x-axis to
its cost — long inputs get expensive fast.
3
The building blocks
A transformer stacks the same block many times. Each block has: token embeddings (turn
tokens into vectors), positional encoding (add word order), self-attention, a feed-forward
network (FFN), plus residual connections and normalization for stable training. A final
output head turns the last vector into next-token probabilities.
4
Architectures and tokenization
There are three transformer families. Decoder-only models (GPT, Llama) generate text and
power most LLMs. Encoder-only models (BERT) understand text for classification. Encoder-
decoder models (T5) map one sequence to another, good for translation. Tokenization (usually
byte-pair encoding) splits text into subword tokens, so any word — even an unseen one —
becomes a sequence of known pieces.
2

## [Slide 3]

LLM Companion
Session 1 · Foundations of LLMs
✎Worked example: How many next-token choices?
A model with a vocabulary of 50,000 tokens outputs a probability over all 50,000 at each
step. For the prompt “The cat sat on the”, it might give “mat” 0.30, “floor” 0.12, “roof”
0.05, and small probabilities to the rest. Generation picks one and continues.
Figure 3: Three transformer families. Decoder-only models dominate today’s generative LLMs.
⋆Everyday picture
Tokenization is like splitting words into Lego bricks. “unhappiness” might become “un”,
“happi”, “ness”. New words are just new arrangements of familiar bricks, so the model is
never fully stuck.
✓Key takeaway
An LLM predicts the next token and generates by sampling, one token at a time. It is
built from transformers using self-attention softmax(QK⊤/√dk)V , with multi-head
attention and a cost of O(n2) in sequence length. A block stacks embeddings, positional
encoding, attention, an FFN, residuals and norm.
Families: decoder-only (GPT),
encoder-only (BERT), encoder-decoder (T5). Tokenization (BPE) splits text into
subwords; a 50k vocabulary means 50k next-token choices each step.
3
