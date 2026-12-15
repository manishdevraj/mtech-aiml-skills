---
subject: nlp-applications
source_type: companion_notes
original_file: "raw_sources/nlp-applications/sem3/NLP Apps session8 companion.pdf"
sha256: 4c7744b177e78245bc7dafdbd6b8aa52304e0d755b61a755f4823804a4a25035
page_count: 2
---

# NLP Apps session8 companion

## [Page 1]

NLP Applications Companion
Session 8 · Topic Modelling
NATURAL LANGUAGE PROCESSING APPLICATIONS
Topic Modelling
Discovering themes in a collection: unsupervised LDA, documents as topic mixtures,
reading a topic model, and its statistical pitfalls.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Themes across a collection
Given thousands of documents and no labels, what are they about? Topic modelling discovers
the hidden themes automatically. It is unsupervised: no one tells it the topics; it finds
recurring patterns of words. The classic method is LDA.
2
Documents as topic mixtures
Here is the key idea. Each topic is a cluster of words that occur together. A “sports” topic
has game, team, win. And each document is a mixture of topics in some proportion. LDA
(Latent Dirichlet Allocation) learns both at once from the raw text. It finds the word-clusters
that form topics, and how much each document draws from each topic.
Figure 1: Topic modelling finds recurring word groups across a collection, then describes each
document as a mixture of those topics. Read left to right.
3
Reading a topic model
The output is two things. For each topic, its top words (which name it for a human). For each
document, its topic proportions. A news article might be 60% sports, 30% politics, 10% tech.
This lets you organise, search and summarise a huge collection without reading it, and track
how themes shift over time.
1

## [Page 2]

NLP Applications Companion
Session 8 · Topic Modelling
✎Worked example: A document’s mixture
A topic model with three topics scores an article as 0.6 sports, 0.3 politics, 0.1 tech. The
proportions sum to 1 — it is a full breakdown of the document’s content. The dominant
topic is sports, so we would file or tag the article there, while noting the political angle.
Figure 2: A document as a mixture of topics, with proportions that sum to 1 (here mostly
sports).
⋆Everyday picture
Topic modelling is sorting a huge, unlabelled pile of articles into themes nobody defined
in advance. It notices that some articles keep using game, team, score and groups them,
without ever being told “this is sports”. You name the clusters afterward.
✗Watch out
Topics are statistical, not meaningful by design. A model may merge two themes or split
one, and some “topics” are junk (stop words, boilerplate). You must choose the number
of topics, and the result is sensitive to it. Always read the top words and sanity-check
before trusting a topic model.
✓Key takeaway
Topic modelling discovers themes in a collection, unsupervised. LDA treats each topic
as a word cluster and each document as a mixture of topics (proportions sum to 1;
worked: 0.6/0.3/0.1). Output: top words per topic, and proportions per document. Topics
are statistical, and you must pick the number. So read the top words and sanity-check.
2
