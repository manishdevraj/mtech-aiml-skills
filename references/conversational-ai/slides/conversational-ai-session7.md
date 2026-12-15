---
subject: conversational-ai
source_type: slides
original_file: "raw_sources/conversational-ai/sem3/Conversational AI session7.pdf"
sha256: 904c484f58a247d068e9d90f3ac85284859bd6fc1c84f5ea9c05bae58dcda4d3
page_count: 2
---

# Conversational AI session7

## [Slide 1]

Conversational AI Companion
Session 10 · Transformers for Dialogue
CONVERSATIONAL AI
Transformers for Dialogue
The model behind modern chatbots: self-attention over the whole sequence in parallel,
why transformers won, and transformer dialogue models like DialoGPT.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
The model behind modern chatbots
The transformer replaced RNNs and powers every modern conversational model. Its trick is
self-attention: every word attends to every other word, all at once. This session explains why
that made fluent chatbots possible.
2
Self-attention
Self-attention lets each word look at every other word in the sequence and decide which matter.
Reading “it” in a sentence, the model attends to whichever earlier noun “it” refers to. Unlike an
RNN, there is no left-to-right bottleneck — all words are related to all words in parallel. Stack
many self-attention layers and the model builds a rich understanding of the whole text.
Figure 1: Transformers use self-attention: every word attends to every word, in parallel, across
stacked layers. Read left to right.
3
Why transformers won
Two reasons. First, parallelism: a transformer processes a whole sequence at once, so it trains
far faster on modern hardware than a sequential RNN. Second, long-range links: any two
words connect directly, so distant context is not forgotten. Together these let models scale to
huge sizes and data — which is how large language models became fluent.
4
Chatbots from transformers
1

## [Slide 2]

Conversational AI Companion
Session 10 · Transformers for Dialogue
Figure 2: Transformers process a whole sequence in parallel, where an RNN must go word by
word — a large speed advantage.
Dialogue models like DialoGPT and today’s assistants are transformers trained on conversation.
Given the chat so far, the model predicts the next reply, token by token, attending across the
whole history. Everything in the earlier sessions — NLU, state, generation — can be absorbed
into one large transformer that reads the conversation and writes the next turn.
✎Worked example: Resolving a reference
“The trophy did not fit in the suitcase because it was too big.” What is “it”? Self-attention
lets “it” attend to both “trophy” and “suitcase”, and learn from data that “too big” points
to the trophy. An RNN, reading strictly left to right, finds this far harder. Attention
makes the link directly.
⋆Everyday picture
Self-attention is a roomful of people who can all instantly talk to everyone else, rather
than a game of telephone passing a message down a line. Nothing gets lost down the chain,
and everyone hears the context at once.
✗Watch out
Self-attention costs grow with the square of the sequence length, so very long conversations
are expensive — the context window is limited.
And a fluent transformer can be
confidently wrong: power and fluency are not truthfulness, a theme the LLM sessions
return to.
✓Key takeaway
The transformer powers modern chatbots via self-attention: every word attends to
every word, in parallel. It won on parallelism (fast training) and direct long-range
links (no forgetting), enabling large language models (worked: resolving “it” to the
trophy). Dialogue models (e.g. DialoGPT) predict the next turn over the whole history.
Costs grow with the square of length — a limited context window.
2
