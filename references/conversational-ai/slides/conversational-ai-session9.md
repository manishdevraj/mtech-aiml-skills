---
subject: conversational-ai
source_type: slides
original_file: "raw_sources/conversational-ai/sem3/Conversational AI session9.pdf"
sha256: e536ed5e3f519fc82a76b11ff06e506d1a7dc7072401ec98bc5f00da4fa40eae
page_count: 3
---

# Conversational AI session9

## [Slide 1]

Conversational AI Companion
Session 7 · Retrieval vs Generative Replies
CONVERSATIONAL AI
Retrieval vs Generative Replies
Two ways to produce a reply: retrieval ranking canned responses by cosine similarity
(safe), generation writing fresh text (flexible), and hybrid designs.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Where replies come from
The policy decided what to say. Now, how do we produce the actual words? Two approaches:
retrieval picks the best reply from a fixed set, and generation writes new text. They trade
safety against flexibility.
2
Retrieval-based replies
A retrieval system keeps a library of canned responses. Given the user message, it embeds
the message and each candidate, then picks the candidate most similar — often by cosine
similarity. The reply is always a human-written sentence, so it is safe and on-brand. But it
can only ever say what is in the library.
✎Worked example: Ranking by cosine
A query embeds to q = (1, 0, 1). Candidate A embeds to (1, 1, 1), candidate B to (0, 1, 0).
Cosine similarity is
cos(q, A) =
2
√
2
√
3 = 0.816,
cos(q, B) = 0.
Candidate A wins, so the system returns A’s canned reply. Retrieval is ranking by similarity.
3
Generative replies
A generative system writes a reply token by token with a neural model (Sessions 8–10). It is
flexible — it can respond to anything, in context — but riskier: it can be wrong, off-tone or
unsafe, because the words are not pre-approved. Modern assistants are mostly generative, with
guardrails.
⋆Everyday picture
Retrieval is answering with flashcards: safe, fast, but only what is on the cards. Generation
is answering in your own words: flexible and natural, but you might misspeak. Many real
1

## [Slide 2]

Conversational AI Companion
Session 7 · Retrieval vs Generative Replies
Figure 1: Retrieval ranks canned replies by cosine similarity to the query; here candidate A
(0.816) beats B (0).
Figure 2: Two ways to produce a reply: retrieve the best canned one, or generate fresh text.
Read left to right.
2

## [Slide 3]

Conversational AI Companion
Session 7 · Retrieval vs Generative Replies
systems keep flashcards for the risky questions and improvise the rest.
✗Watch out
Neither wins outright. Retrieval cannot handle anything outside its library and feels
repetitive. Generation can hallucinate or go off-brand. A common safe design is hybrid:
retrieve approved answers for sensitive topics, generate for open chat — control where it
matters, flexibility where it does not.
✓Key takeaway
Two ways to produce a reply. Retrieval ranks canned responses by similarity (cosine;
worked: cos(q, A) = 0.816 > 0) — safe but limited to the library. Generation writes
new text — flexible but can hallucinate or go off-brand. Modern systems are mostly
generative; hybrid designs retrieve for sensitive topics and generate for open chat.
3
