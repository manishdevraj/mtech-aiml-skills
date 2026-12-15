---
source: Session 2   - spellcheck grammar check.pdf
course: nlp-applications
kind: slides
module: unspecified
total_slides: 65
ingested_at: 2026-12-15
---

# Session 2   - spellcheck grammar check

<!-- slide:1 -->
## Slide 1: BITS Pilani

Pilani Campus
BITS Pilani
Pilani Campus
Natural Language
Processing Applications
Dr. Chetana Gavankar, Ph.D,
IIT Bombay-Monash University Australia
Chetana.gavankar@pilani.bits-pilani.ac.in

<!-- slide:2 -->
## Slide 2: BITS Pilani

Pilani Campus
Session 2:
These slides are prepared by the instructor, with grateful
acknowledgement of Prof. Dan Jurafskyand  many others who made
their course materials freely available online.

<!-- slide:3 -->
## Slide 3: BITS Pilani, Pilani Campus

01
Introduction & Overview
What are spell/grammar checkers?
02
Dictionary-Based Techniques
Edit distance, trie structures
03
Statistical & Probabilistic Methods
n-grams, noisy channel model
04
Machine Learning Approaches
Neural networks, transformers
05
Grammar Checking Techniques
POS tagging, parsing, rules
06
Evaluation & Challenges
Metrics, datasets, limitations
Agenda

<!-- slide:4 -->
## Slide 4: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

What Are They?
Spell checkers detect and correct misspelled words in text
Grammar checkers identify grammatical errors and
suggest corrections
Both rely on NLP, linguistics, and ML techniques
Applications: word processors, IDEs, email clients, search
engines
Error Categories
Non-Word Errors
eg. 'recieve' → 'receive'
Real-Word Errors
eg. 'their' vs 'there'
Syntactic Errors
eg. 'She go to school'
Semantic Errors
eg. 'colorless green ideas'
Punctuation Errors
eg. missing commas, apostrophes
Spell checkers

<!-- slide:5 -->
## Slide 5: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

What Are They?
Input Text ──>
[ Tier 1: DicƟonary / Regex ] ──> Fast pass for simple
typos / custom user dicƟonaries │
▼
[ Tier 2: Statistical N-Grams ] ──> Quick ﬁltering for local
context errors │
▼
[ Tier 3: Neural Transformer ] ──> Full semanƟc correcƟon
& stylistic rewrite
Approaches hybrid
Tier 1 (Dictionary/Rules):
Instantly flags obvious non-word typos and checks
domain-specific term lists with low latency.
Tier 2 (Statistical Filters): Validates local sequences
efficiently.
Tier 3 (Deep Learning/Seq2Seq):
Handles complex grammar, structural rephrasing, and
semantic context errors.

<!-- slide:6 -->
## Slide 6: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Edit Distance (Levenshtein)
Measures minimum number of single-character edits (insertions,
deletions, substitutions) to transform one word into another.
Used to find the closest dictionary match.
receiv → receive: distance = 1
Trie / Prefix Trees
Tree-based data structure for efficient dictionary lookup. Each node
represents a character. Supports O(k) lookup where k = word length.
Fast autocomplete & spell suggestion
Soundex / Phonetic Algorithms
Encodes words based on pronunciation to find phonetically similar
words. Useful for homophones and phonetic misspellings.
Smith
Smythe → same Soundex code
BK-Trees
Metric tree structure optimized for approximate string matching using
edit distance. Enables sub-linear search for similar words.
Efficiently finds all words within k edits
Dictionary-Based Techniques
Pros: Blazing fast; highly predictable; zero training data required; excellent for domain-specific jargon lists.
Cons: Extremely rigid; fails on syntax variations, slang, typos resulting in valid words (e.g., "form" instead of "from"), and context errors.
Early versions of GNU Aspell, Hunspell, LanguageTool (core engine)

<!-- slide:7 -->
## Slide 7: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

①Edit Distance (Levenshtein)
How it works
Counts minimum operations to transform one word to
another:
•
Insert a character
•
Delete a character
•
Substitute a character
Recurrence:
d(i,j) = min {
d(i-1, j) + 1    [delete]
d(i, j-1) + 1    [insert]
d(i-1, j-1) + cost  [sub]
Example: Input "speling"
Distance
Dictionary Word
1
spelling
2
spilling
3
spring
Suggestion: spelling  (distance = 1)
Best for: precise typo correction

<!-- slide:8 -->
## Slide 8: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

②Trie / Prefix Tree
Idea: Store dictionary in a tree for fast prefix lookup — each node = one character
Trie — cat, car, care, dog
·
c
d
a
t
r
e
o
g
→ cat
→ car
→ care
→ dog
Spellcheck Example
Input: "ca"
Preﬁx match ﬁnds →
cat, car, care
Efficient for autocomplete + prefix-based correction
Best for: fast lookup & autocomplete

<!-- slide:9 -->
## Slide 9: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

③Soundex (Phonetic Matching)
Idea: Words that sound similar are mapped to the same alphanumeric code
Soundex Encoding Rules
•
1. Keep first letter
•
2. Replace consonants:
B,F,P,V → 1
C,G,J,K,Q,S,X,Z → 2
D,T → 3
L → 4
M,N → 5
R → 6
•
3. Remove vowels
•
4. Pad/truncate to 4 chars
Example: Input "nite" → ﬁnd phoneƟc matches
Match?
Soundex Code
Word
Input
N300
nite
Close
N230
night
Different
K530
knit
Closest phoneƟc match: night  (e.g. "fone" → "phone")
Best for: errors caused by pronunciation (phonetic typos)

<!-- slide:10 -->
## Slide 10: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

④BK-Tree (Burkhard-Keller Tree)
Idea: Tree structure using edit distance as a metric — enables fast fuzzy search in large dictionaries
BK-Tree — {book, books, cake, boo, cape}
book
root
books
d=1
cake
d=4
boo
d=1
cape
d=1
1
4
1
1
Search Example: Input "bok"
Query: "bok" with tolerance ≤ 1
Result
Distance
Word
Match
1
book
Match
1
boo
✗Skip
2
books
✗Skip
4
cake
Suggestions: book, boo
using Levenshtein edit distance for string spellchecking.

<!-- slide:11 -->
## Slide 11: BK Tree: Construction Algorithm

Select Root: Set the first element of the dataset as the root node of the tree.
Compute Distance: For each subsequent candidate element 𝑊, start at root 𝑅and compute the distance 𝑘= 𝑑𝑊, 𝑅.
Traverse or Attach:
No collision: If node 𝑅does not have a child branch labeled with distance 𝑘, insert 𝑊as a new child of 𝑅with edge label 𝑘.
Collision: If node 𝑅already has a child branch labeled 𝑘 pointing to node 𝐶, move down to 𝐶(setting 𝑅= 𝐶) and repeat Step 2 recursively.
Step-by-Step Worked Example: Insert the sequence of words ["help", "hell", "hello", "pulp"] using Levenshtein distance.
Insert "help":
The tree is currently empty. "help" is set as the Root.
Insert "hell":
Calculate 𝑑"hell", "help" = 1.
Root "help" has no edge labeled 1.
Attach "hell" directly under "help" with edge 1.
Insert "hello":
Calculate 𝑑"hello","help" = 2.
Root "help" has no edge labeled 2.
Attach "hello" directly under "help" with edge 2.
Insert "pulp":
Calculate 𝑑"pulp","help" = 2.
Edge 2 stemming from "help" is already occupied by "hello".
Navigate down to child node "hello".
Calculate 𝑑"pulp","hello" = 3.
Node "hello" has no edge labeled 3.
Attach "pulp" under "hello" with edge 3.

<!-- slide:12 -->
## Slide 12: BK tree

• Structuring the tree by exact integer distances enables efficient sub-
linear lookup when searching for spelling suggestions within a
maximum distance tolerance 𝑁of a query word 𝑄:
• When visiting any node 𝐴at distance 𝐷= 𝑑𝑄, 𝐴, only child
branches with edge values in the range 𝐷−𝑁, 𝐷+ 𝑁need to be
evaluated.
• Any subtree attached to an edge outside this interval is guaranteed by
the triangle inequality to contain no words within distance 𝑁of 𝑄,
allowing large sections of the dictionary to be pruned.

<!-- slide:13 -->
## Slide 13: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

When to Use What
Quick intuition guide
①Edit Distance
Precise typo correction
Finds the true minimum edits
between two words. Best
accuracy for short-distance
fixes.
Complexity: O(m·n)
②Trie
Fast lookup & autocomplete
Instant prefix queries. Perfect
for search boxes,
autocomplete dropdowns.
Complexity: O(k)
③Soundex
Pronunciation-based errors
Catches phonetic typos like
'fone→phone'. Great for voice
input & OCR.
Complexity: O(n)
④BK-Tree
Scalable fuzzy search
Efficient search over large
dictionaries with edit distance
tolerance.
Complexity: O(log n)

<!-- slide:14 -->
## Slide 14: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Noisy Channel Model
argmax P(w|e) = argmax P(e|w) × P(w)
P(w) — Language model: prior probability of word w
P(e|w) — Error model: probability of error e given intended word
w
Find the most probable intended word
N-gram Language Models
Estimate word probability based on previous n-1 words. Bigrams,
trigrams capture local context for real-word error detection.
Bayesian Correction
Uses prior probability + likelihood. Combines corpus frequency with
error patterns learned from training data to rank suggestions.
Key Insight:
Statistical methods work WITHOUT exhaustive rules — they learn patterns from large text corpora, making them
adaptable across domains and languages.
Common corpora: Google Books, Wikipedia, CommonCrawl, Brown Corpus
Statistical & Probabilistic Methods
Peter Norvig

<!-- slide:15 -->
## Slide 15: Noisy channel model

• The Two Core Components
• The model cleanly decouples fidelity (how closely the correction matches the input) from fluency
(how natural the candidate is in language).
• 1. Language Model: 𝑃𝑠(Prior Probability)
• Role: Measures how likely the candidate string 𝑠is to occur in natural language, regardless of what
was typed.
• Mechanism: Calculated using corpus statistics (𝑁-gram frequencies or neural probabilities).
• Example: 𝑃"across" > 𝑃"acress" because "across" is a valid, high-frequency word.
• 2. Channel Model / Error Model: 𝑃𝑥|𝑠(Likelihood)
• Role: Measures the probability that an author intending to type 𝑠would accidentally produce 𝑥.
• Mechanism: Built using error confusion matrices (frequency of insertion, deletion, substitution,
and transposition operations) and keyboard layout distances (e.g., e and r are adjacent).
• Example: 𝑃"acress"|"across" is relatively high because replacing o with e requires a single edit
distance operation between vowels.

<!-- slide:16 -->
## Slide 16: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Spellcheck Candidate generation
• Words with similar spelling
• Small edit distance to error
• Words with similar pronunciation
• Small edit distance of pronunciation to error

<!-- slide:17 -->
## Slide 17: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Damerau-Levenshtein edit
distance
• Minimal edit distance between two strings, where edits are:
• Insertion
• Deletion
• Substitution
• Transposition of two adjacent letters

<!-- slide:18 -->
## Slide 18: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Words within 1 of acress

<!-- slide:19 -->
## Slide 19: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Candidate generation
• 80% of errors are within edit distance 1
• Almost all errors within edit distance 2
• Also allow insertion of space or hyphen
• thisidea -> this idea
• inlaw -> in-law
Classic studies in computational linguistics (Fred Damerau, 1964) revealed that human typing errors follow a strong pattern
~80% of typos are just 1 edit away from the intended word (a single character insertion, deletion, substitution, or
transposition of adjacent letters). Over 98–99% of typos are within 2 edits.
Computational Impact: Instead of computing distances across the entire lexicon, candidate generators only construct
strings generated by 1 or 2 edit operations (or query a BK-Tree / Trie within a radius of 𝑘≤2). Reduces candidate search space
from hundreds of thousands of words down to a handful.
Also allow insertion of space or hyphen"
Standard character-level edit distance algorithms struggle with run-together words because missing a space or hyphen alters word boundaries:
Missing Space (thisidea →this idea): Without special logic, an edit-distance filter might try to map thisidea to single words like "thistle" or "thesis".
The candidate generator specifically tests split points (𝑤ଵ+ 𝑤ଶ) to check if both resulting words exist in the dictionary.
Missing Hyphen (inlaw →in-law): Missing hyphens in compound words or modifiers are handled by checking if inserting - between valid sub-tokens forms a
recognized dictionary entry.

<!-- slide:20 -->
## Slide 20: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

How do you generate the candidates?
1. Run through dictionary, check edit distance with each
word
2. Generate all words within edit distance ≤ k (e.g., k = 1
or 2) and then intersect them with dictionary
3. Use a character k-gram index and find dictionary
words that share “most” k-grams with word (e.g., by
Jaccard coefficient)
4. Compute them fast with a Levenshtein finite state
transducer
5. Have a precomputed map of words to possible
corrections
20
the candidate generation step sits right between error detection and probability scoring.

<!-- slide:21 -->
## Slide 21: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

What is  P(W)?
• We see an observation x of a misspelled word
• Find the correct word ŵ
21
ˆw = argmax
wÎV
P(w | x)
= argmax
wÎV
P(x | w)P(w)
P(x)
= argmax
wÎV
P(x | w)P(w)
What’s P(w)?

<!-- slide:22 -->
## Slide 22: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Unigram Prior probability
• Counts from 404,253,213 words in Corpus of Contemporary English
(COCA)

<!-- slide:23 -->
## Slide 23: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Channel model probability
• Misspelled word x = x1, x2, x3… xm
• Correct word w = w1, w2, w3,…, wn
• P(x|w) = probability of the edit
• (deletion/insertion/substitution/transposition

<!-- slide:24 -->
## Slide 24: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Computing error probability:
confusion matrix

<!-- slide:25 -->
## Slide 25: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Generating the confusion matrix
• Peter Norvig’s list of errors
• Peter Norvig’s list of counts of single-edit errors
• All Peter Norvig’s ngrams data links: http://norvig.com/ngrams/
25

<!-- slide:26 -->
## Slide 26: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Channel Model
Channel Model 𝑃𝑥|𝑤calculates the conditional probability that a user who intended to type word 𝑤would accidentally
produce the misspelled string 𝑥. It computes this likelihood using confusion matrices compiled from large corpora of historical typing errors.
probability of accidentally omitting character 𝑤௜ when it
should follow character 𝑤௜ିଵ
Numerator: How many times in the training corpus 𝑤௜was deleted immediately after 𝑤௜ିଵ
Denominator: Total occurrences of the character pair 𝑤௜ିଵ𝑤௜in valid text.
mistakenly inserting an extra character Xi

<!-- slide:27 -->
## Slide 27: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Smoothing probabilities: Add-1 smoothing
• But if we use the confusion matrix example, unseen errors are
impossible!
• They’ll make the overall probability 0. That seems too harsh
• e.g., in Kernighan’s chart qa and aq are both 0, even though they’re
adjacent on the keyboard!
• A simple solution is to add 1 to all counts and then if there is a |A|
character alphabet, to normalize appropriately:
27
If substitution, P(x | w)= sub[x,w]+1
count[w]+ A

<!-- slide:28 -->
## Slide 28: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Noisy channel probability for acress
system scores each generated candidate word 𝑤by multiplying its Channel Model Probability 𝑃𝑥|𝑤by its Language Model Probability 𝑃𝑤:
In figure: across" wins because the Noisy Channel Model balances both factors:
If we relied only on 𝑃𝑥|𝑤, "actress" would win because dropping t after c is a frequent typo.
If we relied only on 𝑃𝑤, "access" or "across" would win due to word frequency
winner

<!-- slide:29 -->
## Slide 29: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Context-sensitive spelling correction
• Determining whether actress or across is appropriate will require
looking at the context of use
• We can do this with a better language model
• A bigram language model conditions the probability of a word on
(just) the previous word
P(w1…wn) = P(w1)P(w2|w1)…P(wn|wn−1)
29

<!-- slide:30 -->
## Slide 30: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Incorporating context words
• For unigram counts, P(w) is always non-zero
• if our dictionary is derived from the document collection
• This won’t be true of P(wk|wk−1). We need to smooth
• We could use add-1 smoothing on this conditional distribution
• But here’s a better way – interpolate a unigram and a bigram:
Pli(wk|wk−1) = λPuni(wk) + (1−λ)Pbi(wk|wk−1)
Pbi(wk|wk−1) = C(wk−1, wk) / C(wk−1)
This (last) gives the maximum likelihood estimate of a Bigram Language Model
probability
𝐶𝑤௞ିଵ, 𝑤௞: The total count (frequency) of the bigram sequence
𝑤௞ିଵ, 𝑤௞ occurring together in the training corpus.
𝐶𝑤௞ିଵ: The total count of the single word 𝑤௞ିଵoccurring across the entire corpus.
30

<!-- slide:31 -->
## Slide 31: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Using a bigram language model
• “a stellar and versatile acress whose
combination of sass and glamour…”
• Counts from the Corpus of Contemporary American
English with add-1 smoothing
• P(actress|versatile)=.000021 P(whose|actress) = .0010
• P(across|versatile) =.000021 P(whose|across) = .000006
• P(“versatile actress whose”) = .000021*.0010 = 210 x10-10
• P(“versatile across whose”)  = .000021*.000006 = 1 x10-10
31

<!-- slide:32 -->
## Slide 32: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Solving real-word spelling errors
• For each word in sentence
• Generate candidate set
• the word itself
• all single-letter edits that are English words
• words that are homophones
• Choose best candidates
• Noisy channel model
• Task-specific classifier

<!-- slide:33 -->
## Slide 33: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Noisy channel for real-word spell correction
• Given a sentence w1,w2,w3,…,wn
• Generate a set of candidates for each word wi
• Candidate(w1) = {w1, w’1 , w’’1 , w’’’1 ,…}
• Candidate(w2) = {w2, w’2 , w’’2 , w’’’2 ,…}
• Candidate(wn) = {wn, w’n , w’’n , w’’’n ,…}
• Choose the sequence W that maximizes P(W)

<!-- slide:34 -->
## Slide 34: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Noisy channel for real-word
spell correction
Sentence-level decoding over a Word Lattice (Trellis) to perform context-
sensitive spelling correction using the Noisy Channel Model.
Candidate Generation per Position (Columns):For each input word 𝑥௜,
candidate words 𝑤௜are generated based on edit distance
Path Lattice (Connecting Edges)
The lines connecting nodes represent possible valid sentence paths (e.g., "to
off threw", "too on the", "two of the"). Scoring every possible path converts
candidate selection into a graph search problem
Winning Path (Bold Arrows)
The bold line ->optimal path selected by the decoder
decoder maximizes: 𝑊෡= arg max
ௐ𝑃𝑋|𝑊⋅𝑃𝑊
decomposed using bigram transitions and node-level channel probabilities:
𝑊෡= arg max
ௐ∏
𝑃𝑥௜∣𝑤௜
Node Weight (Channel Model)
௡
௜ୀଵ
⋅
𝑃𝑤௜∣𝑤௜ିଵ
Edge Weight (Language Model)
Node Weight 𝑃𝑥௜|𝑤௜: The probability that 𝑥௜(e.g., "thew") was typed when
𝑤௜(e.g., "the") was intended.
Edge Weight 𝑃𝑤௜|𝑤௜ିଵ: The bigram language model probability of word
𝑤௜following 𝑤௜ିଵ(e.g., 𝑃"the" ∣"of" is very high compared to 𝑃("threw" ∣
"of")).

<!-- slide:35 -->
## Slide 35: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Simplification: One error per sentence

<!-- slide:36 -->
## Slide 36: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Peter Norvig’s “thew” example

<!-- slide:37 -->
## Slide 37: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Machine Learning Approaches
RNNs & LSTMs
Sequence models that capture long-range
dependencies. Trained on character/word
sequences to predict corrections.
●char-level seq2seq for spelling
Transformer Models
BERT, GPT, T5 — pre-trained on massive corpora.
Fine-tuned for spell/grammar correction with
attention mechanisms.
●BERT: masked language modeling
Seq2Seq with Attention
Encoder-decoder architecture maps erroneous
sentence to corrected output, learning alignment
between error and correction.
●End-to-end grammatical error correction
CRF & SVM Classifiers
Conditional Random Fields for token-level tagging.
SVMs for binary classification of correct vs.
incorrect word usage.
●Feature-based token classification
Pre-trained LLMs
GPT-4, Claude, LLaMA — few-shot or zero-shot
correction. Can understand context, style, and
domain-specific language.
●In-context learning for correction
Ensemble Methods
Combine multiple models (rule-based + statistical +
neural). Voting or stacking improves precision and
recall.
●Best accuracy in practice

<!-- slide:38 -->
## Slide 38: 1. CRF & SVM Classifiers (Feature-Based Token Classification) Mechanism: Traditional supervised ML algorithms operate on

hand-engineered linguistic features (such as Part-of-Speech tags, local 𝑁-gram windows, and syntactic dependency paths).
Application:  Support Vector Machines (SVMs): Used for binary classification to detect contextually confused word pairs
(e.g., classifying whether "their" or "there" belongs in a given slot). Conditional Random Fields (CRFs): Perform sequence
tagging to label each token in a sentence as Correct, Spelling Error, or Grammar Error.
2. RNNs & LSTMs (Character/Word Sequence Modeling) Mechanism: Recurrent Neural Networks (RNNs) and Long Short-
Term Memory networks (LSTMs) maintain an internal memory state to process text sequentially, capturing longer-range
dependencies than simple 𝑁-grams. Application: Character-level Sequence-to-Sequence (Seq2Seq) models ingest misspelled
character strings (e.g., a-c-r-e-s-s) and output corrected character strings (a-c-r-o-s-s), bypassing fixed vocabulary limits.
3. Seq2Seq with Attention (End-to-End Error Correction) Mechanism: Frames Grammatical Error Correction (GEC) as a
Neural Machine Translation (NMT) task—translating an "erroneous sentence" into a "clean sentence". Application: An
Encoder compresses the noisy sentence into a latent representation, while a Decoder generates the corrected text. The
Attention Mechanism allows the decoder to align specific output corrections directly with corresponding source errors
across long sentences.
4. Transformer Models (Masked & Auto-Regressive Pre-training) Mechanism: Models like BERT, T5, and GPT utilize self-
attention mechanisms to process full sentence contexts in parallel. Application: BERT (Masked Language Modeling): Masks
candidate tokens and evaluates bidirectionally whether a word fits naturally with both its left and right context. T5 / BART:
Fine-tuned specifically on parallel error corpora (e.g., Lang-8, BEA-2019) for end-to-end sentence rewriting.
5. Pre-trained LLMs (In-Context Learning & Generative Correction) Mechanism: State-of-the-art Large Language Models
(e.g., GPT-4, Claude, LLaMA) perform correction using zero-shot or few-shot prompting without needing task-specific model
fine-tuning. Application: Beyond basic typos, LLMs understand high-level semantics, tone adjustments, stylistic nuances, and
complex domain-specific vocabulary.
6. Ensemble Methods (Hybrid Production Systems) Mechanism: Combines outputs from multiple model tiers (e.g.,
combining fast rule-based engines, statistical 𝑁-grams, and deep neural models) using voting or stacking techniques.
Application: Achieves the highest precision and recall in commercial products (like Grammarly) by using light models for
immediate typo flagging and heavy neural models for deep grammatical rewrites

<!-- slide:39 -->
## Slide 39: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Open source Spellcheck tools
•pyspellchecker: This is a pure Python library and a direct implementation of Peter Norvig's
famous statistical spell-checking algorithm. It's simple, easy to use, and self-contained.
•textblob: This popular NLP library includes a statistical spellchecker (also based on Norvig's
algorithm) as one of its many features.
•Symspellpy: y is a high-speed Python library for spelling correction and fuzzy searching
based on the Symmetric Delete algorithm (reduces candidate generation complexity by
performing only deletion operations on both the dictionary words (at index time) and the
query word (at search time).
•LanguageTool: Powerful rule-based spellchecker. combines these rules with statistical (n-
gram) models to catch errors that simple dictionary lookups would miss.
•Hunspell: Famous and powerful open-source rule-based spellcheck engine.
It is the spellchecking engine used by Google Chrome, Mozilla Firefox, LibreOffice & OpenOffice,
macOS (for many applications)

<!-- slide:40 -->
## Slide 40: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Open source spellcheck tools
Context-Aware?
Primary Use
Type
Tool
Yes (statistical)
Full Grammar & Style API
Hybrid (Rules + ML)
LanguageTool
No
Fast, accurate
spellchecking
Engine / Library
Hunspell
No
Extreme speed (e.g.,
search)
Library
SymSpell
No
Simple Python spellcheck
Library (Statistical)
pyspellchecker

<!-- slide:41 -->
## Slide 41: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Open source Spellcheck online tools
• https://languagetool.org/
• https://spellcheck24.net/
• https://www.reverso.net/text-translation
• https://www.scribens.com/

<!-- slide:42 -->
## Slide 42: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

• Pre-trained Models
• Hugging Face Transformers like T5 that has been fine-tuned on the task of "translating" incorrect text into
correct text.
• LanguageTool
• uses a hybrid approach, which is what makes it so robust.
• Rule-Based: A massive set of hand-crafted rules for catching common grammar and spelling errors.
• Machine Learning: Statistical (n-gram) models to find contextual errors (like "I went two the store") that
the rules miss.
• DL/ Transformer based (used in premium version)
• NeuSpell
• Implementations of different DL models (BERT-based, LSTM-based, and Seq2Seq models) all pre-trained for
spellchecking.
An open-source toolkit designed specifically for neural spelling correction research and deployment.
Mechanism: Provides pre-trained implementations across various neural architectures—including SC-LSTM (Sub-
Word/Character LSTM), BERT-based masked language models, and Seq2Seq networks—allowing developers to
benchmark and deploy context-aware spellcheckers out of the box
DL/ Transformer based Open Source
Spell checker Tools

<!-- slide:43 -->
## Slide 43: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Grammar Checking Techniques
NLP Processing Pipeline:
Tokenization
POS Tagging
Parsing
Error Detection
Suggestion
Rule-Based Grammar
Handcrafted linguistic rules for subject-verb agreement, article use,
tense consistency. Systems like LanguageTool use thousands of rules.
Dependency Parsing
Analyzes grammatical relationships between words. Detects errors in
sentence structure, clause dependencies, and word order.
Constituency Parsing
Breaks sentences into nested constituents (NP, VP, PP). Context-free
grammars identify malformed structures.
Neural GEC
Grammatical Error Correction using transformers (T5, BART, GECToR).
Trained on parallel corpora of erroneous and correct sentences.

<!-- slide:44 -->
## Slide 44: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Transformer-Based Models — Deep Dive
Key Models & Their Roles
BERT
Task: Masked LM fine-tuning
Bidirectional context
Use case: Real-word error detection
T5
Task: Text-to-text generation
Encoder-decoder
Use case: GEC, paraphrasing
GPT-4
Task: Causal LM, prompting
Few-shot correction
Use case: Context-aware suggestion
GECToR
Task: Token-level tagging
Fast inference
Use case: Production GEC systems

<!-- slide:45 -->
## Slide 45: How It Works

Primary Approach
Tool
Deploys a team of "AI agents" (e.g., Proofreader, Paraphraser, Tone Adjuster) that
proactively analyze context, intent, and style to offer holistic writing suggestions.
Agentic AI &
Generative AI
Grammarly
Its core function is paraphrasing, which is powered by a generative LLM. Its
grammar check and other tools are also built with this AI-first approach to
rewrite and correct text.
Generative AI (LLM)
QuillBot
Uses AI to run 25+ distinct analytical reports (e.g., "Sticky Sentences," "Pacing").
It separately uses generative AI for specific tasks like "Sparks" (rephrasing) and
"Critiques."
Hybrid (Analytical AI +
Generative AI)
ProWritingAid
Commercial Grammar Check tools

<!-- slide:46 -->
## Slide 46: The free, open-source core is a powerful rule-based engine (using XML/Java rules). The premium

version adds a proprietary AI layer for advanced style and rephrasing.
Hybrid (Rule-
Based + AI)
Language Tool
A classic NLP model that uses statistical analysis (n-grams) and neural networks to find "real word
errors" by checking the probability of word sequences against a large corpus.
Statistical NLP (N-
grams)
After the Deadline
A Python framework (not a full app) built on Transformer models (like those in LLMs). It's an ML
model fine-tuned specifically to detect and correct grammatical errors.
Machine Learning
(Transformers)
Gramformer
Open Source Grammar Check tools

<!-- slide:47 -->
## Slide 47: BITS Pilani, Pilani Campus

• GECToR: Transformer-based token-level corrector (very fast and accurate)
• Errant: Tool for evaluating GEC systems
• OpenNMT / FairSeq: Frameworks for building GEC models
Notable Tools and Models

<!-- slide:48 -->
## Slide 48: Used By

Weaknesses
Strengths
Approach
System/Model
Open-source, academic
Needs annotated data,
limited fluency handling
Fast, interpretable,
state-of-the-art for GEC
Token-level Transformer
(edit tagging)
GECToR
General-purpose (used
in some GEC research)
Slow, may hallucinate
corrections
Powerful fluency
correction, few-shot
learning
Seq2Seq transformer
(text-to-text)
T5 / BART
Grammarly (likely part
of stack), research
Not standalone for full
correction
High accuracy detection
Error detection, often
paired with correctors
BERT / RoBERTa
Classifiers
Google, multilingual
GEC tasks
Computationally heavy
Supports many
languages
Multilingual
Transformers
mT5 / XLM-R
LanguageTool, old
Microsoft Word
Rigid, low coverage
Transparent, fast
Hand-crafted grammar
and style rules
Rule-Based Systems
Grammarly
Proprietary, limited
transparency
Fluent, context-aware,
real-world tool
Hybrid: deep learning +
rules + ensembles
Grammarly
Google Workspace
Mostly grammar, not
style
Good latency, seamless
user experience
Transformer-based,
real-time
Google Docs Grammar
Tool

<!-- slide:49 -->
## Slide 49: Agentic AI and Spellcheck/Grammarcheck

•Preprocessing Step – Agentic AI often includes a spellcheck and grammar-
correction module to clean user input before analysis.
•Improved Understanding – Corrected text ensures better intent recognition
and semantic parsing for downstream reasoning.
•Embedded or External Tools – Systems may use internal NLP models,
APIs (like Grammarly or LanguageTool), or LLM-based self-correction.
•Pipeline Integration – Grammar/spell check sits in the preprocessing stage,
feeding into semantic analysis → reasoning → action/output loop.

<!-- slide:50 -->
## Slide 50: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Evaluation & Challenges
Evaluation Metrics
Precision:
Correct suggestions / Total suggestions made
Recall:
Errors caught / Total actual errors
F0.5 Score:
Weighted F-measure favoring precision (GEC
standard)
ERRANT:
Error type analysis — classifies correction
categories
BLEU / ROUGE:
Text overlap metrics for generated corrections
Key Challenges
Context sensitivity: 'their/there/they're'
Domain adaptation: medical, legal jargon
Multilingual support & code-switching
Preserving author intent and style
Low-resource languages lack training data
Real-time performance requirements
Handling informal/social media text
Benchmarks: CoNLL-2014, BEA-2019, JFLEG

<!-- slide:51 -->
## Slide 51: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

1
How accurate are our suggestions?
DEFINITION
Of all the corrections the system made, Precision measures what
fraction were actually correct. It penalizes false positives — wrong
suggestions.
Why it matters:  In GEC, high precision means fewer wrong
"corrections" that break the original text. F0.5 score weights precision
more heavily than recall.
EXAMPLE
System flags 10 words as errors and suggests corrections.
→ 8 correcƟons are genuinely correct
→ 2 are wrong (false posiƟves)
Precision = 8 / (8 + 2) = 0.80
F o r mu l a
Precision  =  TP / (TP + FP)
TP = True Positives
FP = False Positives
Interpretation
1.0  Every suggestion was correct
0.5  Half of suggestions were correct
0.0  No suggestion was correct
GEC standard: F0.5 rewards precision over recall
1 / 4
Precision

<!-- slide:52 -->
## Slide 52: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

2
How many real errors did we catch?
DEFINITION
Of all the actual errors in the text, Recall measures what fraction the
system successfully detected and corrected. It penalizes misses.
Why it matters:  High recall ensures errors aren't missed. However,
maximising recall alone can flood text with unnecessary corrections.
Balance with Precision.
EXAMPLE
A document has 20 actual spelling/grammar errors.
→ System catches 14 of them
→ 6 errors are missed (false negaƟves)
Recall = 14 / (14 + 6) = 0.70
Recall  =  TP / (TP + FN)
TP = True Positives
FN = False Negatives
Interpretation
1.0  All errors were caught
0.5  Half the errors were missed
0.0  No errors were detected
Low recall = many errors slip through undetected
2 / 4
Recall

<!-- slide:53 -->
## Slide 53: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Weighted harmonic mean — GEC standard metric
DEFINITION
F0.5 combines Precision and Recall into a single score, but gives
Precision twice the weight. This is the standard metric for
Grammatical Error Correction.
Why it matters:  Wrong suggestions are more harmful than missed
errors — they introduce new mistakes. F0.5 captures this asymmetry,
making it the go-to metric in CoNLL-2014, BEA-2019.
EXAMPLE
Given: Precision = 0.80,  Recall = 0.70
F0.5 = (1.25 × 0.80 × 0.70) / (0.25 × 0.80 + 0.70)
= 0.70 / 0.90  ≈  0.778
Note: F0.5 > F1 when P > R ✓
F0.5 = (1 + β²) × P × R
─────────────────
β² × P  +  R
where β = 0.5
Interpretation
β = 0.5  Precision weighted 2× over Recall
β = 1.0  Standard F1 — equal P & R weight
β = 2.0  F2 — Recall weighted more
Standard at CoNLL-2014, BEA-2019, JFLEG benchmarks
3 / 4
F0.5 Score

<!-- slide:54 -->
## Slide 54: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

ERRor ANnotation Tool — fine-grained error analysis
DEFINITION
ERRANT automatically classifies correction edits into linguistic error
types (spelling, morphology, syntax…). Enables per-category F0.5
analysis beyond aggregate scores.
Why it matters:  Aggregate F0.5 hides which error types a model
handles well vs poorly. ERRANT reveals if a system excels at spelling but
fails at grammar — crucial for targeted improvement.
EXAMPLE
Input:  "She go to school yesterday."
ERRANT tags:
→ "go" → "went"  :  VERB:TENSE
→ (no other edits)
Enables per-type precision/recall breakdown
Edit → Error Type
SPELL: 'recieve'→'receive'
MORPH: 'runned'→'ran'
ORTH:  'iphone'→'iPhone'
PREP:  'on' → 'in'
Interpretation
SPELL  Spelling & token-level errors
MORPH  Morphology / verb form errors
SYNTAX  Word order & structural issues
Used in BEA-2019 shared task for fine-grained scoring
4 / 4
ERRANT

<!-- slide:55 -->
## Slide 55: NLP Evaluation Metrics

• True Positive (TP) “hit”
• Flags I am going for walk this afternoon.
• False Positive (FP)
• Flags I am going for a walk this afternoon.
• True Negative (TN)
• Not flag I am going for a walk this afternoon.
• False Negative (FN) “miss”
• Not flag I am going for walk this afternoon.

<!-- slide:56 -->
## Slide 56: NLP Evaluation Metrics

FNs
TPs
TPs
Recall
+
=
FPs
TPs
TPs
Precision
+
=
Recall
Precision
Recall
*
Precision
score
-
F
+
=
FNs
FPs
TNs
TPs
TNs
TPs
Accuracy
+
+
+
+
=

<!-- slide:57 -->
## Slide 57: Gector

GECToR (Grammatical Error Correction: Tag, Not Rewrite) is a state-of-the-art Sequence Tagging architecture developed by Grammarly.
Instead of framing Grammatical Error Correction (GEC) as a traditional Sequence-to-Sequence (Seq2Seq) machine translation task that generates a sentence word-by-
word, GECToR casts GEC as a token-level sequence labeling task.
1. Core Philosophy: "Tag, Not Rewrite"
Traditional Encoder-Decoder models (like T5 or BART) rewrite the entire output sentence from left to right. This autoregressive generation is computationally
expensive, slow for long sentences, and prone to hallucinations. GECToR uses a Transformer Encoder only (such as BERT, RoBERTa, or DeBERTa) to inspect all tokens
simultaneously and predict a specific edit tag (transformation) for each word in the input sequence.
Plaintext
Input:       [ "He" ,  "go"   , "to" , "school" , "yesterday" ]
GECToR Tags: [$KEEP , $V_VB_VBD, $KEEP, $KEEP    , $KEEP     ]
Output:      [ "He" , "went"  , "to" , "school" , "yesterday" ]
2. Custom Edit Tag Vocabulary
GECToR defines a custom vocabulary of several thousand token-level transformations:
Basic Operations:
$KEEP: Leave the current token untouched.
$DELETE: Remove the current token.
Append / Insertion Operations:
$APPEND_x: Insert token x immediately after the current token (e.g., $APPEND_the or $APPEND_a).
Morphological & Syntactic Transformations (Custom Edits):
Casing: $TRANSFORM_CASE_LOWER, $TRANSFORM_CASE_UPPER, $TRANSFORM_CASE_CAPITAL.
Verb Inflection: Rules to change verb tenses directly without full text generation (e.g., $TRANSFORM_VERB_VB_to_VBD converts stem "go" →"went";
$TRANSFORM_VERB_VB_to_VBG converts "go" →"going").
Noun Number: $TRANSFORM_NOUN_SINGULAR_to_PLURAL (e.g., "child" →"children").
Split / Hyphenation: Operations to merge or split adjacent words.

<!-- slide:58 -->
## Slide 58: 3. Iterative Multi-Pass Correction

A single error correction can change the grammatical context for neighboring words. To resolve interdependent errors across a
sentence
Pass 1: Input text is fed into the encoder, tags are predicted and applied to form an intermediate sequence.
Pass 2+: The updated sequence is fed back into GECToR for another pass.
Termination: The cycle repeats until the model predicts $KEEP for all tokens, or reaches a predefined iteration cap (typically 5 passes
max).
4. Three-Stage Training Pipeline
To maximize tagging accuracy and prevent over-correction, GECToR is trained in three sequential stages:
Plaintext
[ Stage 1: SyntheƟc Data ] ──> [ Stage 2: Errorful Corpora ] ──> [ Stage 3: Gold Datasets ]
Pre-trains model on millions    Fine-tunes on real-world        Final fine-tuning on high-quality,
of artificially corrupted       imperfect text (e.g., Lang-8).  human-annotated data (e.g., BEA-2019).
sentences to learn general edits.
5. Why GECToR Is Widely Used in Production
Extreme Speed & Low Latency: Runs up to 10×–100× faster than generative Seq2Seq models because inference requires only single-
pass matrix multiplications across sequence tokens, rather than 𝑂𝑁autoregressive token generation steps.
Zero Hallucinations: Because the model can only choose from constrained, predefined edit tags, it can never hallucinate unrelated
content or drop large chunks of valid text.
Tunable Precision Thresholds: Systems can adjust the minimum confidence probability needed to apply an edit tag, giving engineers
fine-grained control over precision vs. recall.

<!-- slide:59 -->
## Slide 59: What is the future of GEC?

GEC
Provide useful feedback
to learner
Track learner over time
and model language
development
Take into account L1, user
context, etc.
Integrate with persistent
spoken dialogue tutor

<!-- slide:60 -->
## Slide 60: What is the future of GEC?

• A system which can automatically transform one noisy sentence to a
fluent sentence…without a change in meaning
Having discuss all this I must say that I must rather prefer
to be a leader than just a member.
After discussing all this I must say that I’d prefer
to be a leader than a follower.
GEC

<!-- slide:61 -->
## Slide 61: What is the future of GEC?

• System need not simply be a text to text transformation, could also
take into account:
• Other sentences in document
• Context of document (writer’s intention)
• Register
• Who the document is for
• Prior sentences writer has produced (personalization)

<!-- slide:62 -->
## Slide 62: Scope of research in Spellcheck and

Grammarcheck
Example / Challenge
Focus
Research Area
No.
“Their” vs “there”
Semantic understanding
Context-aware models
1
Hindi-English text
Cross-language
adaptation
Multilingual & code-
mixed text
2
Federated learning
Local model deployment
Privacy & on-device NLP
3
Legal or academic writing
Personalized writing
feedback
User/domain adaptation
4
Transparent suggestions
Human-centered metrics
Evaluation &
explainability
5

<!-- slide:63 -->
## Slide 63: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

• Multilingual grammar correction
• Low-resource grammar correction using synthetic error generation
• Unsupervised and semi-supervised GEC
• Reinforcement Learning for fluency-aware correction
• Explainable GEC models (interpretable edits)
Recent Research Trends

<!-- slide:64 -->
## Slide 64: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

• Speech and Language processing: An introduction to Natural Language Processing,
Computational Linguistics and speech Recognition by Daniel Jurafsky and James H. Martin[3rd
edition] – Appendix B
•Dan Jurafsky Course :
• https://www.youtube.com/watch?v=dAf_vcs7DuE
•Pawan Goyal Course:
• https://www.youtube.com/watch?v=HmcolVdXVpE
• https://sanketp.medium.com/language-models-spellchecking-and-autocorrection-
dd10f739443c
• https://www.youtube.com/watch?v=4htP-hmIBvc
• https://nlp.stanford.edu/IR-book/html/htmledition/spelling-correction-1.html
• https://www.geeksforgeeks.org/spelling-checker-in-python/
• https://www.slideshare.net/AmirShokri2/personalized-spell-checking-using-neural-networks
• https://www.youtube.com/watch?v=2RU5egfeb_g
References

<!-- slide:65 -->
## Slide 65: BITS Pilani, Pilani Campus

•
https://nlp.johnsnowlabs.com/analyze_spelling_grammar\
•
https://direct.mit.edu/coli/article/49/3/643/115846/Grammatical-Error-Correction-A-Survey-of-the-
State
•
https://blogs.nvidia.com/blog/microsoft-triton-ai-grammar-word/
•
https://paperswithcode.com/datasets?q=&v=lst&o=newest&task=grammatical-error-
correction&mod=texts&page=1
•
https://onlinelibrary.wiley.com/doi/10.1002/spe.2110
•
https://www.youtube.com/watch?v=3rVn14m8zaM
•
https://www.youtube.com/watch?v=pYV8OydsnQA
•
https://www.youtube.com/watch?v=9ZkM-jn-EWA
•
https://www.hindawi.com/journals/sp/2021/4213791/
•
https://www.youtube.com/watch?v=3rVn14m8zaM
•
https://sapling.ai/grammar-check
•
https://www.youtube.com/watch?v=2RU5egfeb_g
•
https://www.youtube.com/watch?v=0MiFUES-0F4
•
Analyze Spelling & Grammar - Spark NLP Demos & Notebooks
•
https://colab.research.google.com/github/piyush0511/SpellChecker-
AutoCorrect/blob/main/SpellCheck%20-%20seq2seq.ipynb#scrollTo=eqcJXSpf0fPW
•
https://colab.research.google.com/drive/1ysEKrw_LE2jMndo1snrZUh5w87LQsCxk
References
