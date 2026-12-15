---
subject: nlp-applications
source_type: companion_notes
original_file: "raw_sources/nlp-applications/sem3/NLP Apps session4 companion.pdf"
sha256: 63475454380891e1dbfe27fd091b5ecead5ceaf21eab418459358f23a9e1636a
page_count: 3
---

# NLP Apps session4 companion

## [Page 1]

NLP Applications Companion
Session 4 · Text Classification
NATURAL LANGUAGE PROCESSING APPLICATIONS
Text Classification
The workhorse application: Naive Bayes and logistic regression, and evaluating with
precision, recall and F1 rather than misleading accuracy.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
The first real application
Text classification assigns a label to a piece of text: spam or not, which topic, which language.
It is the workhorse of applied NLP. This session covers two classic models and, crucially, how to
evaluate them.
2
Naive Bayes and logistic regression
Naive Bayes uses probability. It asks: given these words, which class is most likely? It
assumes words are independent (“naive”), which is false but works surprisingly well, and is
fast. Logistic regression instead learns a weight per feature and combines them, which often
classifies more accurately. Both take the TF-IDF or embedding vector and output a class.
✎Worked example: A Naive Bayes decision
Prior: P(spam) = 0.4, P(ham) = 0.6.
For the message’s words, the likelihoods are
P(words | spam) = 0.72 and P(words | ham) = 0.06. Then
P(spam | words) =
0.4 × 0.72
0.4 × 0.72 + 0.6 × 0.06 = 0.288
0.324 = 0.889.
So 89% spam — classify it as spam. Naive Bayes just multiplies priors by word likelihoods
and normalises.
3
Evaluating a classifier
Accuracy alone misleads, especially with imbalanced classes. Use precision (of those predicted
positive, how many were right?), recall (of the real positives, how many did we catch?), and F1
(their harmonic mean, balancing both). A spam filter needs high precision (do not junk real
mail); a disease screen needs high recall (do not miss cases). The task sets which matters.
1

## [Page 2]

NLP Applications Companion
Session 4 · Text Classification
Figure 1: Text classification: turn text into features, score each class, pick the label. Read left
to right.
Figure 2: Evaluate a classifier with precision, recall and their balance, F1.
2

## [Page 3]

NLP Applications Companion
Session 4 · Text Classification
✎Worked example: Precision, recall, F1
A classifier has precision = 0.8 and recall = 0.6. The F1 score is
F1 = 2 × 0.8 × 0.6
0.8 + 0.6
= 0.96
1.4 = 0.686.
F1 sits between precision and recall and drops if either is low — a single number that
rewards balance.
⋆Everyday picture
A classifier is a sorter putting letters into bins. Precision asks how clean each bin is;
recall asks how many of the right letters reached it. You rarely get both perfect, so you
choose which error is worse for your job and tune toward it.
✗Watch out
Accuracy is a trap on imbalanced data: if 99% of mail is ham, a model that calls
everything “ham” scores 99% accuracy and catches zero spam. Always report precision,
recall and F1, and pick the metric that matches the cost of each mistake.
✓Key takeaway
Text classification assigns a label. Naive Bayes multiplies priors by word likelihoods
(assuming independence; worked: P(spam | words) = 0.889); logistic regression learns
per-feature weights. Evaluate with precision, recall and F1 (worked: F1 = 0.686), not
accuracy alone — it misleads on imbalanced data.
3
