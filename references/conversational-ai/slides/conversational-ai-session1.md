---
subject: conversational-ai
source_type: slides
original_file: "raw_sources/conversational-ai/sem3/Conversational AI session1.pdf"
sha256: 1383fb2554b8a580feecfe194d06a4c99ddeeb0395e636b0ae9897d2da4f85cf
page_count: 2
---

# Conversational AI session1

## [Slide 1]

Conversational AI Companion
Session 1 · Conversational AI — the Big Picture
CONVERSATIONAL AI
Conversational AI — the Big Pic-
ture
Task-oriented vs open-domain systems, the history from ELIZA to LLMs, and the NLU
- dialogue management - NLG pipeline.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
What conversational AI is
Conversational AI is software you talk to in natural language. It may be a chatbot you type
to or a voice assistant you speak to. Behind every one is the same loop: understand what
the user said, decide what to do, and reply. This course builds that loop, from classic pipelines
to modern LLM assistants.
2
Two families
Conversational systems split into two kinds. Task-oriented systems help you get something
done: book a flight, check an order, set a timer. They track specific slots (date, destination).
Open-domain systems (chit-chat) just converse on anything, with no fixed goal. Modern
assistants blend both: chat freely, but also complete tasks.
Figure 1: Two families of conversational AI: task-oriented (get a job done) and open-domain
(just converse).
1

## [Slide 2]

Conversational AI Companion
Session 1 · Conversational AI — the Big Picture
3
A short history
The field is old. ELIZA (1966) faked therapy with pattern rules and fooled people. Decades of
rule-based and slot-filling systems followed. Then statistical and neural methods arrived,
and finally large language models made fluent, general conversation ordinary. Each era added
capability — and this course walks that path, because the old ideas still power parts of modern
systems.
4
The standard pipeline
A classic assistant has three stages. NLU (natural-language understanding) works out what they
meant. Dialogue management decides what to do next. NLG (natural-language generation)
writes the reply. For voice, add speech recognition in front and speech synthesis at the end.
Modern LLM systems blur these stages, but the three jobs still have to happen.
Figure 2: A conversational system understands, decides, and replies — turn after turn. Read
left to right.
⋆Everyday picture
Talking to an assistant is like dealing with a good receptionist. They hear you (understand).
They work out what you need and what is still missing (decide). Then they respond
helpfully (reply). If they forget what you said two sentences ago, the whole thing falls
apart. That is why memory of the conversation matters so much.
✗Watch out
“Conversational” does not mean “intelligent”. ELIZA held conversations with no under-
standing at all, just clever rules. Fluency can hide emptiness. Through the course, keep
asking what a system actually understands versus what it merely echoes.
✓Key takeaway
Conversational AI is natural-language software (chatbots, voice assistants) built on
one loop: understand →decide →reply. It splits into task-oriented (slots, goals)
and open-domain (chit-chat). History runs ELIZA →rule-based →statistical/neural
→LLMs. The classic pipeline is NLU →dialogue management →NLG; fluency is
not understanding.
2
