---
subject: conversational-ai
source_type: slides
original_file: "raw_sources/conversational-ai/sem3/Conversational AI session3.pdf"
sha256: bdf5cf6ae290ad5e05b5f16467ba844e8e02011daf57b03a4abaa0a2b0b1cc63
page_count: 3
---

# Conversational AI session3

## [Slide 1]

Conversational AI Companion
Session 2 · Natural-Language Understanding (NLU)
CONVERSATIONAL AI
Natural-Language Understanding
(NLU)
Turning an utterance into structured meaning: intent classification with softmax, slot
and entity extraction by sequence labelling, and the role of confidence.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Understanding the user
The first job is NLU (natural-language understanding): turn a free sentence into structured
meaning. Two pieces do most of the work. The intent says what the user wants. The slots (or
entities) carry the details. Get these right and the rest of the system has something to act on.
2
Intent classification
An intent is the user’s goal, chosen from a fixed set: book_flight, get_weather, chit_chat.
This is a classification problem. The model scores each intent and takes a softmax, giving a
probability per intent. The highest wins. Confidence matters: a low top score should trigger a
clarifying question, not a guess.
✎Worked example: Scoring intents
For
“book
a
flight
to
Delhi”,
a
model
gives
logits
(3, 1, 0)
to
{book_flight, get_weather, chit_chat}. The softmax is

e3
e3+e1+e0 , . . .

= (0.844, 0.114, 0.042).
book_flight wins with 84% confidence — high enough to act on without asking again.
3
Slots and entities
The intent alone is not enough. book_flight needs a destination and a date. Slot filling (or
entity extraction) pulls these out of the sentence and labels them: “Delhi” →destination,
“tomorrow” →date. This is a sequence-labelling task — tag each word with the slot it fills
(or none). Together, intent + slots are the structured meaning.
1

## [Slide 2]

Conversational AI Companion
Session 2 · Natural-Language Understanding (NLU)
Figure 1: Intent classification: a softmax over intents gives (0.844, 0.114, 0.042) — book_flight
wins.
Figure 2: NLU turns an utterance into an intent plus filled slots — structured meaning the
system can act on. Read left to right.
2

## [Slide 3]

Conversational AI Companion
Session 2 · Natural-Language Understanding (NLU)
⋆Everyday picture
NLU is a form-filler listening to you talk. The intent is which form to open; the slots are
the blanks to fill from what you said. “Book me a window seat to Delhi tomorrow” opens
the flight form and fills destination, date and seat — all at once.
✗Watch out
Real language is messy. People use synonyms, make typos, and say things no training
example covered (out-of-scope). A good NLU reports low confidence instead of forcing
a wrong intent, so the dialogue manager can ask rather than blunder. Overconfident NLU
is a common failure.
✓Key takeaway
NLU turns an utterance into structured meaning: an intent (the goal, a classification
with softmax) plus slots/entities (details, via sequence labelling). Worked: logits
(3, 1, 0) →(0.844, 0.114, 0.042), book_flight wins. Handle synonyms, typos and out-of-
scope input by reporting low confidence, not guessing.
3
