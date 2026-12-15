---
subject: conversational-ai
source_type: slides
original_file: "raw_sources/conversational-ai/sem3/Conversational AI session2.pdf"
sha256: 45d0ee78a771956ea6d7d2345fdbd159f13258a3f5fb3b06237e5ed4810d1d7b
page_count: 2
---

# Conversational AI session2

## [Slide 1]

Conversational AI Companion
Session 9 · Seq2Seq Attention
CONVERSATIONAL AI
Seq2Seq & Attention
Neural generation foundations: the encoder-decoder, token-by-token decoding, the
context-vector bottleneck, and attention that looks back at every input word.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Generating a reply, word by word
Neural generation starts with seq2seq (sequence-to-sequence): read the input sentence, then
write the reply one word at a time. It is the foundation for neural chatbots and machine
translation, and it introduces attention, the idea behind transformers.
2
Encoder-decoder
A seq2seq model has two halves. The encoder reads the input and compresses it into a context
vector. The decoder then generates the reply token by token, each new word conditioned on
the context and the words so far. Training uses pairs of (input, reply), teaching the model to
map one to the other.
Figure 1: Seq2seq: the encoder reads the input into a context vector, and the decoder writes the
reply one token at a time. Read left to right.
3
Why attention
Squeezing a whole sentence into one context vector is a bottleneck — long inputs lose detail.
Attention fixes it: at each output word, the decoder looks back at all the input words and
focuses on the relevant ones. Translating “the bank”, it attends to nearby words to pick the
right sense. Attention removed the bottleneck and set the stage for transformers.
1

## [Slide 2]

Conversational AI Companion
Session 9 · Seq2Seq Attention
Figure 2: Attention lets the decoder look back at every input word, not just one squeezed context
vector.
✎Worked example: The bottleneck, concretely
Without attention, a 40-word question becomes a single fixed vector before the model
answers. Early words are easily forgotten by the end. With attention, when the decoder
writes the answer’s third word, it can look directly at the question’s most relevant words —
say word 2 and word 37 — and use them. No single vector has to remember everything.
⋆Everyday picture
Seq2seq without attention is reading a paragraph, closing the book, and reciting from
memory. With attention, you keep the book open and glance back at the exact line you
need while you speak. The second way forgets far less.
✗Watch out
Plain seq2seq (RNN-based) is slow and struggles with long conversations — it processes
words in order and still blurs distant context. These limits are exactly what transformers
(next session) solve by attending to everything at once, in parallel.
✓Key takeaway
Seq2seq generates a reply token by token: an encoder reads the input into a context
vector, a decoder writes the reply. One context vector is a bottleneck; attention fixes
it by letting the decoder look back at all input words (worked: a 40-word question is not
squeezed into one vector). RNN seq2seq is slow on long inputs — transformers come
next.
2
