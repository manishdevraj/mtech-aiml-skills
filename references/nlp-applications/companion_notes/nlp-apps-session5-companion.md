---
subject: nlp-applications
source_type: companion_notes
original_file: "raw_sources/nlp-applications/sem3/NLP Apps session5 companion.pdf"
sha256: 15a03cf9a8d2b879f5723a44bc895d72956cd4775451b3bd2f98d71325e79085
page_count: 2
---

# NLP Apps session5 companion

## [Page 1]

NLP Applications Companion
Session 5 · Sentiment Analysis
NATURAL LANGUAGE PROCESSING APPLICATIONS
Sentiment Analysis
Reading opinions: lexicon vs ML methods, the negation trap, aspect-based sentiment,
and why sarcasm and domain shifts break naive models.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Reading opinions
Sentiment analysis works out the opinion in text: is this review positive or negative? It
drives product analytics, brand monitoring and market research. It is a classification task with
its own twists — chiefly negation and context.
2
Lexicon vs machine learning
Two approaches. A lexicon method scores words from a dictionary of sentiment (“great” = +2,
“terrible” = −3) and sums them. Simple and transparent, but brittle. A machine-learning
method trains a classifier (Session 4) on labelled reviews, learning sentiment from data. ML
usually wins because it captures phrasing a word list misses.
Figure 1: Sentiment analysis turns opinion text into a polarity: handle negation, score or classify,
output the label. Read left to right.
3
Negation and context
Sentiment is full of traps. Negation flips polarity: “not good” is negative, though “good” is
positive. Sarcasm says the opposite of the words (“great, another delay”). And sentiment can
be aspect-based: “the food was great but the service was slow” is positive about food, negative
about service. Good systems track what the opinion is about, not just its overall sign.
1

## [Page 2]

NLP Applications Companion
Session 5 · Sentiment Analysis
✎Worked example: Why negation matters
Lexicon score of “the movie was not good”. Word scores: “good” = +2, the rest 0. A naive
sum gives +2 — positive, which is wrong. Handle negation: “not” flips the following
word, so “not good” →−2 — negative, correct. One word changes the whole polarity.
Figure 2: Sentiment as a score or class: this example is mostly positive (0.7).
⋆Everyday picture
Sentiment analysis is skimming a pile of reviews to feel the mood. The catch is the small
words. “Not”, “but” and “barely” can flip a sentence, and a sarcastic line means the reverse
of what it says. A careful reader watches those; so must the model.
✗Watch out
Sarcasm, mixed opinions and domain shifts break sentiment models. “Sick” is negative
in health, positive in slang. A model trained on movie reviews may fail on tweets. Always
test on text from the actual domain, and prefer aspect-based analysis when opinions are
mixed.
✓Key takeaway
Sentiment analysis classifies the polarity of opinion text. Lexicon methods sum
word scores (transparent, brittle); ML classifiers learn from data (usually better). Watch
negation (worked: “not good” →−2, negative), sarcasm and aspect (food vs service).
Test on the actual domain; use aspect-based analysis for mixed opinions.
2
