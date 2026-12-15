---
subject: nlp-applications
source_type: companion_notes
original_file: "raw_sources/nlp-applications/sem3/NLP Apps session2 companion.pdf"
sha256: f0cac03fcce8a71f2ff8e8acff631616c3f1475f4619e2d7299a7d2d40566f29
page_count: 2
---

# NLP Apps session2 companion

## [Page 1]

NLP Applications Companion
Session 2 · Text Preprocessing
NATURAL LANGUAGE PROCESSING APPLICATIONS
Text Preprocessing
Cleaning raw text: tokenization (including subword), normalization (lowercasing, stop
words), stemming vs lemmatization, and the risks of over-cleaning.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Cleaning the raw text
Before any model, raw text must be preprocessed into clean, consistent pieces. This unglam-
orous step decides how good everything after it can be. The core jobs are tokenization and
normalization.
2
Tokenization
Tokenization splits text into tokens — usually words. “I don’t like it” becomes [I, do, n’t,
like, it]. It sounds trivial but is not: punctuation, contractions, hyphens and other languages
all complicate it. Modern systems often use subword tokens (pieces of words), so rare or unseen
words still split into known pieces.
Figure 1: Preprocessing splits text into tokens, then normalizes them into clean, uniform pieces.
Read left to right.
3
Normalization
Normalization makes tokens uniform. Lowercasing merges “Apple” and “apple”. Stop-word
removal drops common, low-information words (“the”, “of”). Stemming and lemmatization
reduce a word to a base form, so “running”, “runs” and “ran” count as one. These shrink the
vocabulary and help a model see that different surface forms mean the same thing.
4
Stemming vs lemmatization
1

## [Page 2]

NLP Applications Companion
Session 2 · Text Preprocessing
Both reduce words, differently. Stemming crudely chops endings with rules: “studies” →
“studi”. Fast, but the result may not be a real word. Lemmatization uses a dictionary to find
the proper base (the lemma): “studies” →“study”, “better” →“good”. Slower, but correct.
Choose stemming for speed, lemmatization for quality.
Figure 2: Two ways to reduce words to a base form: stemming (a crude cut) and lemmatization
(a real dictionary word).
✎Worked example: One sentence, cleaned
“The cats were running quickly.” Tokenize: [the, cats, were, running, quickly].
Lowercase (already). Remove stop words (“the”, “were”): [cats, running, quickly].
Lemmatize: [cat, run, quickly]. The messy sentence became three clean, meaningful
tokens — a far better input for a model.
⋆Everyday picture
Preprocessing is tidying ingredients before cooking. You wash, peel and chop so every
piece is uniform and ready. Skip it and the dish suffers. A model fed messy, inconsistent
tokens learns messy, inconsistent things.
✗Watch out
Preprocessing can destroy meaning if overdone. Removing “not” as a stop word flips
sentiment (“not good” becomes “good”). Aggressive stemming merges words that should
stay apart. Match the cleaning to the task — for sentiment, keep negations; for topic
search, drop more.
✓Key takeaway
Preprocessing turns raw text into clean tokens, and sets the ceiling for everything after.
Tokenization splits into tokens (often subword). Normalization makes them uniform:
lowercase, stop-word removal, stemming (crude cut) or lemmatization (real lemma;
worked: cats running →cat run). Beware over-cleaning — removing “not” flips sentiment.
2
