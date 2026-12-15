---
subject: nlp-applications
source_type: companion_notes
original_file: "raw_sources/nlp-applications/sem3/NLP Apps session3 companion.pdf"
sha256: 5c0f68811ade24a3a744514717b988afe0cb5eee56415b41abb8d60d7a37a2d0
page_count: 3
---

# NLP Apps session3 companion

## [Page 1]

NLP Applications Companion
Session 3 · Text Representations
NATURAL LANGUAGE PROCESSING APPLICATIONS
Text Representations
Turning words into numbers: bag-of-words, TF-IDF (term frequency times inverse
document frequency), word embeddings, and the limits of each.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Turning words into numbers
A model cannot read words — only numbers. A representation maps text to vectors. The
better the representation captures meaning, the better every downstream task works. This
session goes from crude counts to embeddings.
2
Bag-of-words and TF-IDF
The simplest representation is bag-of-words (BoW): count how often each vocabulary word
appears, ignoring order. “The cat sat” becomes a vector of counts. BoW is simple but treats
every word as equally important. TF-IDF fixes that. It multiplies term frequency (how
often a word appears here) by inverse document frequency (how rare the word is across all
documents). Rare, informative words get high weight; common words get low weight.
✎Worked example: Computing TF-IDF
A word appears 3 times in a document (tf = 3). It occurs in 10 of 1000 documents. The
inverse document frequency is
idf = log10
1000
10
= log10(100) = 2.
So tf-idf = 3 × 2 = 6. A word in every document would have idf = 0 and be ignored.
TF-IDF automatically down-weights filler and up-weights distinctive terms.
3
Word embeddings
BoW and TF-IDF know nothing of meaning — “good” and “great” are as unrelated as “good”
and “table”. Word embeddings (word2vec, GloVe) fix this: each word becomes a dense vector,
learned so that similar words sit close together. “King” and “queen” are near; “king” minus
“man” plus “woman” lands near “queen”. Embeddings give models a sense of meaning, not just
counts.
1

## [Page 2]

NLP Applications Companion
Session 3 · Text Representations
Figure 1: TF-IDF weights rare, informative words (high idf) above common ones (low idf).
Figure 2: Text representations, from one-hot and bag-of-words counts to weighted TF-IDF and
meaningful embeddings. Read left to right.
2

## [Page 3]

NLP Applications Companion
Session 3 · Text Representations
⋆Everyday picture
Bag-of-words is describing a book by how often each word appears — useful, but blind to
meaning. Embeddings are describing each word by the company it keeps, so synonyms
end up as neighbours. That sense of “nearby in meaning” is what powers modern NLP.
✗Watch out
BoW and TF-IDF produce huge, sparse vectors (one dimension per vocabulary word) and
ignore word order — “dog bites man” and “man bites dog” look identical. Embeddings
are dense and capture some meaning, but a static embedding gives “bank” one vector for
both senses. Context-aware models (later) fix that.
✓Key takeaway
A representation maps text to vectors. Bag-of-words counts words (order-blind);
TF-IDF weights them by tf × idf, up-weighting rare informative words (worked: 3 ×
log10(100) = 6). Word embeddings are dense vectors where similar words sit close.
BoW/TF-IDF are sparse and order-blind; static embeddings give one vector per word
regardless of context.
3
