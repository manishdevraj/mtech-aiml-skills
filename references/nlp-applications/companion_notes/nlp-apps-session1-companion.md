---
subject: nlp-applications
source_type: companion_notes
original_file: "raw_sources/nlp-applications/sem3/NLP Apps session1 companion.pdf"
sha256: 371969928d8c3175871e39396fa43735cd22f5a259b72f184280ebad075c39cd
page_count: 3
---

# NLP Apps session1 companion

## [Page 1]

NLP Applications Companion
Session 1 · NLP Applications — the Big Picture
NATURAL LANGUAGE PROCESSING APPLICATIONS
NLP Applications — the Big Pic-
ture
The landscape of applied NLP: why language is hard, the preprocess - represent -
model pipeline, and the families of classification, labelling, generation and retrieval.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
What this course is about
Natural Language Processing (NLP) teaches computers to work with human language. This
course is about the applications: classifying text, reading sentiment, finding names, translating,
summarizing and answering questions. The goal is practical. By the end you can pick the right
tool for a real language task.
2
Why language is hard
Language is ambiguous, varied and context-dependent. “Bank” means a riverside or a
place for money. The same idea has a thousand phrasings. Meaning shifts with context and
tone. A photo has fixed pixels, but a sentence must be interpreted. That is what makes NLP
both hard and interesting.
3
The NLP pipeline
Almost every NLP application follows one pipeline. First preprocess: clean and split the raw
text. Then represent: turn words into numbers a model can use. Then model: run a classifier
or generator for the task. The task changes, but the pipeline stays. Learn it once and every
application fits the same shape.
4
The landscape of tasks
NLP applications group into a few families. Classification (is this spam? what topic?). Se-
quence labelling (tag each word: names, parts of speech). Generation (translate, summarize,
answer). Retrieval (find the relevant document). Most real products combine several — a
support bot classifies, retrieves and generates all at once.
1

## [Page 2]

NLP Applications Companion
Session 1 · NLP Applications — the Big Picture
Figure 1: The NLP pipeline: clean the text, turn it into numbers, then run a model. Read left
to right.
Figure 2: The landscape of NLP applications: classification, sentiment, NER, translation,
summarization, question answering.
2

## [Page 3]

NLP Applications Companion
Session 1 · NLP Applications — the Big Picture
⋆Everyday picture
Think of NLP as giving a computer the skills of a careful reader. It must split the text
into words, grasp what each means in context, and then do something useful — sort it,
pull out the key facts, or rewrite it. Each session teaches one of those reader’s skills.
✗Watch out
The same words can mean different things, so no NLP system understands language
perfectly. Good applications are built to be robust to ambiguity and error, not to assume
clean, unambiguous input. Treat every model’s output as a confident guess, not ground
truth.
✓Key takeaway
NLP applications make computers do useful things with language: classification,
sequence labelling, generation, retrieval. Language is ambiguous and context-
dependent, so it must be interpreted. Every application follows one pipeline: preprocess
→represent →model. Real products combine several tasks; treat outputs as guesses,
not truth.
3
