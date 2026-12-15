---
source: Session 2- Spell Check and Grammar Check  .pptx
course: nlp-applications
kind: slides
module: unspecified
total_slides: 53
ingested_at: 2026-12-15
---

# Session 2- Spell Check and Grammar Check  

<!-- slide:1 -->
## Slide 1: Natural Language Processing Applications

Lead Instructor Section Instructor
Dr. Chetana Gavankar Prof. Sonika Bengani

<!-- slide:2 -->
## Slide 2

Session 2:
These slides are prepared by the instructor, with grateful acknowledgement of Prof. Dan Jurafsky and many others who made their course materials freely available online.

<!-- slide:3 -->
## Slide 3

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
Edit tagging, LLM adaptation, hybrid correction
05
Grammar Checking Techniques
Rules, neural GEC, controlled editing
06
Evaluation & Challenges
Edit metrics, multilingual tests, human review
Agenda

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Staruch et al. (BEA 2025), Adapting LLMs for Minimal-edit Grammatical Error Correction. https://aclanthology.org/2025.bea-1.9/
Masciolini et al. (NLP4CALL 2025), MultiGEC-2025 shared task. https://aclanthology.org/2025.nlp4call-1.1/ Dataset and tracks: https://spraakbanken.github.io/multigec-2025/
[/Sources]

<!-- slide:4 -->
## Slide 4

What Are They?
Spell checkers detect and correct misspelled words in text
Grammar checkers identify grammatical errors and suggest corrections
Both rely on NLP, linguistics, and ML techniques
Applications: word processors, IDEs, email clients, search engines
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
Spell checkers and Grammar checkers

<!-- slide:5 -->
## Slide 5

Why Text Quality Matters
Typos in prompts distort intent and degrade LLM and retrieval quality
Agents act on text: a wrong name, ID or argument can trigger a wrong action
AI-generated emails, reports and code comments must be polished and trusted
Clean input and output keep multi-step agent pipelines reliable
Hallucinations: errors in input or output can compound into confident but false answers
User trust: visible typos and wrong outputs quickly erode confidence in the product
API cost: noisy or retried prompts waste tokens, calls and budget
Where It Applies in AI Systems
Query Normalization
eg. 'wether in pune' → 'weather in Pune'
Search & RAG Retrieval
eg. fix keywords before vector or keyword lookup
Tool Calls & Arguments
eg. validate 'delte file' before execution
Output Review
eg. grammar-check agent drafts before sending
Voice & OCR Input
eg. clean ASR/OCR noise before reasoning
Why it matters in AI

<!-- slide:6 -->
## Slide 6

Edit Distance (Levenshtein)
Measures minimum number of single-character edits (insertions, deletions, substitutions) to transform one word into another.
Used to find the closest dictionary match.
Example: receiv becomes receive by inserting e (1 edit).
Trie / Prefix Trees
Tree-based data structure for efficient dictionary lookup. Each node represents a character. Supports O(k) lookup where k = word length.
Example: prefix “ca” retrieves “car”, “cat” and “cake”.
Soundex / Phonetic Algorithms
Groups similar-sounding English names using phonetic codes. Useful for name matching, with limited coverage for general spelling errors.
Example: Smith and Smythe both have Soundex code S530.
BK-Trees
Prunes dictionary search using a metric distance. Speed depends on the data and edit radius. Worst-case search visits every word.
Example: “book”, radius 1 finds “books”, “boo”, “cook”.
Dictionary-Based Techniques Candidate Generation

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Stanford CS106B Soundex Search. https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1206/assignments/assign1/soundex ; algorithm: https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/SOUNDEX.html
BK-tree metric pruning and distance-dependent traversal. https://en.wikipedia.org/wiki/BK-tree
[/Sources]

Illustrative classroom examples: receiv/receive differ by one insertion. A trie containing car, cat and cake returns these completions for ca. Smith and Smythe encode as S530 in standard Soundex. A BK-tree dictionary containing books, boo and cook returns those words within Levenshtein distance 1 of book. The returned set depends on dictionary contents and also includes book if present.

<!-- slide:7 -->
## Slide 7

Words with similar spelling
  - Small edit distance to error
Words with similar pronunciation
  - Small edit distance of pronunciation to error
Spellcheck Candidate generation

<!-- slide:8 -->
## Slide 8

Minimal edit distance between two strings, where edits are:
  - Insertion
  - Deletion
  - Substitution
  - Transposition of two adjacent letters
Damerau-Levenshtein edit distance

<!-- slide:9 -->
## Slide 9

Words within 1 of acress
Takeaway: Every candidate is one edit away from the error: an insertion, deletion, substitution or transposition.

<!-- slide:10 -->
## Slide 10

Short edit distances are a useful typo baseline, not a universal error distribution.
Tune the edit radius on the target language and domain.
Also handle word boundaries and hyphens.
  - thisidea becomes this idea
  - inlaw becomes in-law
Candidate generation

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Bryant et al. (2023), Grammatical Error Correction: A Survey of the State of the Art. https://aclanthology.org/2023.cl-3.4/
[/Sources]

<!-- slide:11 -->
## Slide 11

Scan the dictionary with edit distance as a simple baseline.
Use a trie with a Levenshtein automaton to prune candidates.
Use a character k-gram index for approximate retrieval.
SymSpell precomputes deletion variants for fast lookup.
Rerank candidates in context and retain the unchanged word.
How do you generate the candidates?
‹#›
Spelling Correction: Candidate Generation and Ranking Methods

> **Speaker Notes:** A full dictionary scan is slow for large dictionaries.
Practical only for short words or small dictionaries.

Update reviewed 27 October 2026.

[Sources]
symspellpy official documentation. https://symspellpy.readthedocs.io/en/latest/
Bryant et al. (2023), Grammatical Error Correction: A Survey of the State of the Art. https://aclanthology.org/2023.cl-3.4/
[/Sources]

<!-- slide:12 -->
## Slide 12

Overview - Identify and correct spelling errors based on the pattern found in large textual - corpora using probability and statistical information
Statistical spell checking and the Noisy Channel Model.
Unigram probability and channel model probability.
Confusion matrices - used to identify spelling errors.
Add-1 smoothing to handle unseen errors.
Context understanding - Bigram language models.
Statistical models - for correction of real-word spelling errors.
Statistical Spell Check & correct Methods
Statistical Methods of Spell Checking and Correction

<!-- slide:13 -->
## Slide 13

Noisy Channel Model
argmax P(w|e) = argmax P(e|w) × P(w)
P(w) — Language model: prior probability of word w
P(e|w) — Error model: probability of error e given intended word w
Find the most probable intended word
N-gram Language Models
Estimate word probability based on previous n-1 words. Bigrams, trigrams capture local context for real-word error detection.
Bayesian Correction
Uses prior probability + likelihood. Combines corpus frequency with error patterns learned from training data to rank suggestions.
Key Insight:
Statistical methods work WITHOUT exhaustive rules — they learn patterns from large text corpora, making them adaptable across domains and languages.
Common corpora: Google Books, Wikipedia, CommonCrawl, Brown Corpus
Statistical & Probabilistic Methods

<!-- slide:14 -->
## Slide 14

We see an observation x of a misspelled word
Find the correct word ŵ
What is P(W)?
‹#›
What’s P(w)?

> **Speaker Notes:** Bayes Rule

<!-- slide:15 -->
## Slide 15

Counts from 404,253,213 words in Corpus of Contemporary English (COCA)
Unigram Prior probability

<!-- slide:16 -->
## Slide 16

Misspelled word x = x1, x2, x3… xm
Correct word w = w1, w2, w3,…, wn
P(x|w) = probability of the edit
    - (deletion/insertion/substitution/transposition
Channel model probability

<!-- slide:17 -->
## Slide 17

Computing error probability: confusion matrix
Takeaway: Confusion matrices count how often each character edit appears in real typos; those counts become error probabilities.

<!-- slide:18 -->
## Slide 18

Peter Norvig’s list of errors
Peter Norvig’s list of counts of single-edit errors
    - All Peter Norvig’s ngrams data links: http://norvig.com/ngrams/
Generating the confusion matrix
‹#›

<!-- slide:19 -->
## Slide 19

Channel Model
Takeaway: P(x|w) is how often an edit occurred divided by how often its context occurred in the training data.

<!-- slide:20 -->
## Slide 20

But if we use the confusion matrix example, unseen errors are impossible!
They’ll make the overall probability 0. That seems too harsh
  - e.g., in Kernighan’s chart q🡺a and a🡺q are both 0, even though they’re adjacent on the keyboard!
A simple solution is to add 1 to all counts and then if there is a |A| character alphabet, to normalize appropriately:
Smoothing probabilities: Add-1 smoothing
‹#›

<!-- slide:21 -->
## Slide 21

Noisy channel probability for ‘acress’
Takeaway: actress (2.7) and across (2.8) score almost the same, so the channel model alone cannot decide.
Context is needed.

<!-- slide:22 -->
## Slide 22

Which candidates are within one edit of “acress”? Name the edit type for each.
Why is P(word) alone not enough to choose between actress and across?
Across scores 2.8 and actress 2.7. What context would change the ranking?
Why do we need smoothing for unseen errors such as q→a?
Where could an LLM-based corrector go wrong compared with this approach?
Quick check of you understanding: ‘acress’
‹#›

<!-- slide:23 -->
## Slide 23

Determining whether actress or across is appropriate will require looking at the context of use
We can do this with a better language model
A bigram language model conditions the probability of a word on (just) the previous word
    - P(w1…wn) = P(w1)P(w2|w1)…P(wn|wn−1)
  - Context-sensitive spelling correction
‹#›

<!-- slide:24 -->
## Slide 24

For unigram counts, P(w) is always non-zero
  - if our dictionary is derived from the document collection
This won’t be true of P(wk|wk−1). We need to smooth
We could use add+1 smoothing on this conditional distribution
But here’s a better way – interpolate a unigram and a bigram:
    - Pli(wk|wk−1) = λPuni(wk) + (1−λ)Pbi(wk|wk−1)
      - Pbi(wk|wk−1) = C(wk−1, wk) / C(wk−1)
Incorporating context words
‹#›

<!-- slide:25 -->
## Slide 25

“a stellar and versatile acress whose combination of sass and glamour…”
Counts from the Corpus of Contemporary American English with add 1 smoothing
P(actress|versatile)=.000021 P(whose|actress) = .0010
P(across|versatile) =.000021 P(whose|across) = .000006
P(“versatile actress whose”) = .000021*.0010 = 210 x10-10
P(“versatile across whose”) = .000021*.000006 = 1 x10-10
Using a bigram language model
‹#›

<!-- slide:26 -->
## Slide 26

For each word in sentence
  - Generate candidate set
    - the word itself
    - all single-letter edits that are English words
    - words that are homophones
Choose best candidates
  - Noisy channel model
  - Task-specific classifier
Solving real-word spelling errors

<!-- slide:27 -->
## Slide 27

Given a sentence w1,w2,w3,…,wn
Generate a set of candidates for each word wi
  - Candidate(w1) = {w1, w’1 , w’’1 , w’’’1 ,…}
  - Candidate(w2) = {w2, w’2 , w’’2 , w’’’2 ,…}
  - Candidate(wn) = {wn, w’n , w’’n , w’’’n ,…}
Choose the sequence W that maximizes P(W)
Noisy channel for real-word spell correction
Worked example: “two of thew”
two → {to, tao, too, two}
of → {off, on, of}
thew → {threw, the, thaw, thew}
Each word keeps itself as a candidate, so a correct word can stay unchanged.
Why every word gets candidates
Real-word errors (“their” for “there”) pass a dictionary check, so every word needs candidates.
The language model P(W) then picks the most likely sequence.

<!-- slide:28 -->
## Slide 28

Noisy channel for real-word spell correction
How to read the lattice
Top row: the words actually typed (two, of, thew).
Each column: candidates for that word, including the word itself.
Each path through the lattice is one candidate sentence: 4 × 3 × 4 = 48 paths here.
The bold path two → of → the has the highest P(W), so “thew” is corrected to “the”.

<!-- slide:29 -->
## Slide 29

Simplification: One error per sentence
Example: “two of thew”
All combinations: 4 × 3 × 4 = 48 sentences. With one error per sentence: 3 + 2 + 3 = 8 changed sentences, plus the original.
Far fewer sentences to score, which keeps correction fast.

<!-- slide:30 -->
## Slide 30

Peter Norvig’s “thew” example
Reading the table
“the” scores 144 vs 90 for “thew”. Keeping “thew” has a high P(x|w) (0.95), but its prior P(w) is tiny, while “the” is very common (0.02). In context, “two of the” confirms it.

<!-- slide:31 -->
## Slide 31

The noisy channel ranks candidates by P(x|w) × P(w); modern models apply the same idea implicitly.
LLMs learn both parts from data: context replaces hand-built confusion matrices and n-gram counts.
Hallucination risk: an LLM may “correct” a right word or change the meaning.
API cost: every LLM call spends tokens, so cheap classical correction can clean input first.
Clean, faithful text builds user trust in the whole pipeline.
How does this connect to modern AI?
‹#›

<!-- slide:32 -->
## Slide 32

Machine Learning Approaches
Classical neural baselines
RNNs, LSTMs and feature-based classifiers remain useful teaching baselines. Compare them with modern pretrained models.
Historical baselines, not current leaders
Transformer edit taggers
GECToR-style models predict edits such as KEEP, DELETE and REPLACE. Local edits can support efficient correction.
Established edit-tagging approach
Encoder-decoder GEC
T5 and BART map noisy text to corrected text. Task-specific training and synthetic errors support adaptation.
Established text-to-text approach
Efficient LLM adaptation
LoRA and QLoRA adapt a subset of parameters. MultiGEC-2025 used Gemma 2 with separate correction adapters.
Minimal-edit or fluency-edit training
Minimal-edit LLMs
Fine-tuning and carefully specified prompts can limit unnecessary rewrites. Keep meaning and already-correct text unchanged.
BEA 2025 and emerging 2026 work
Hybrid post-correction
PoCO combines broad LLM revisions with a smaller trained post-corrector to balance recall and precision.
EMNLP 2025 research approach

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Staruch et al. (BEA 2025), Adapting LLMs for Minimal-edit Grammatical Error Correction. https://aclanthology.org/2025.bea-1.9/
Park et al. (EMNLP 2025), Leveraging What’s Overfixed: Post-Correction via LLM Grammatical Error Overcorrection. https://aclanthology.org/2025.emnlp-main.1431/
Staruch (NLP4CALL 2025), UAM-CSI at MultiGEC-2025: Parameter-efficient LLM Fine-tuning for Multilingual Grammatical Error Correction. https://aclanthology.org/2025.nlp4call-1.3.pdf
Omelianchuk et al. (BEA 2020), GECToR. https://github.com/grammarly/gector
[/Sources]

<!-- slide:33 -->
## Slide 33

| Tool | Type | Primary Use | Context-Aware? |
| --- | --- | --- | --- |
| LanguageTool | Rules + resources | Grammar and spelling | Rule-dependent; optional contextual resources |
| Hunspell | Dictionary + affixes | Word-level spelling | No sentence model |
| SymSpell | Symmetric Delete | Fast lookup, compound correction, word segmentation | Limited compound context |
| pyspellchecker | Frequency + edits | Python spelling baseline | No sentence model |
| TextBlob | Frequency + edits | Simple statistical spelling baseline | No sentence model |

Open source spellcheck tools
Takeaway: these are baselines. For contextual correction, evaluate a neural reranker or a GEC model alongside them.

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
symspellpy official documentation. https://symspellpy.readthedocs.io/en/latest/
LanguageTool open-source core. https://github.com/languagetool-org/languagetool
[/Sources]



Update reviewed 27 October 2026.

[Sources]
symspellpy official documentation. https://symspellpy.readthedocs.io/en/latest/
LanguageTool open-source core. https://github.com/languagetool-org/languagetool
Bryant et al. (2023), Grammatical Error Correction: A Survey of the State of the Art. https://aclanthology.org/2023.cl-3.4/
[/Sources]

<!-- slide:34 -->
## Slide 34

LanguageTool: languagetool.org
QuillBot: quillbot.com/grammar-check
Grammarly: grammarly.com/grammar-check
ProWritingAid: prowritingaid.com
Free web access does not imply open-source code.
Review privacy terms before sending learner or confidential text.
AI rewriting can change meaning: compare the output with your original.
Online writing tools

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Vendor feature descriptions, not independently verified accuracy comparisons: https://www.grammarly.com/grammar-check ; https://quillbot.com/grammar-check
LanguageTool open-source core. https://github.com/languagetool-org/languagetool
[/Sources]

<!-- slide:35 -->
## Slide 35

Grammar Checking Techniques Grammer Check NLP
Classical pipeline (one design option):
Tokenization
POS Tagging
Parsing
Error Detection
Suggestion
Rule-Based Grammar
Handcrafted linguistic rules for subject-verb agreement, article use, tense consistency. Systems like LanguageTool use thousands of rules.
Dependency Parsing
Dependency features can support agreement checks and error detection. Parsing alone does not establish grammatical correctness.
Constituency Parsing
Constituent structure can support rule-based checks. Modern neural GEC can work without an explicit parsing stage.
Neural GEC(Grammatical Error Correction)
Taggers, encoder-decoders and adapted LLMs learn corrections. Choose minimal edits or fluency edits explicitly.

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Bryant et al. (2023), Grammatical Error Correction: A Survey of the State of the Art. https://aclanthology.org/2023.cl-3.4/
Staruch et al. (BEA 2025), Adapting LLMs for Minimal-edit Grammatical Error Correction. https://aclanthology.org/2025.bea-1.9/
[/Sources]

<!-- slide:36 -->
## Slide 36

Transformer models for correction
Architecture, adaptation and editing control
BERT
Task: Contextual classification
Bidirectional representations
Use case: Error detection and candidate ranking
T5
Task: Text-to-text generation
Supervised correction pairs
Use case: Sentence-level correction
LLMs
Task: Prompting or fine-tuning
LoRA / QLoRA adaptation
Use case: Controlled contextual correction
GECToR
Task: Token-level tagging
Explicit, local edits
Use case: Efficient correction baseline

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Omelianchuk et al. (BEA 2020), GECToR. https://github.com/grammarly/gector
Staruch (NLP4CALL 2025), UAM-CSI at MultiGEC-2025: Parameter-efficient LLM Fine-tuning for Multilingual Grammatical Error Correction. https://aclanthology.org/2025.nlp4call-1.3.pdf
[/Sources]

<!-- slide:37 -->
## Slide 37

| Tool | Available functions | Evaluation caution |
| --- | --- | --- |
| Grammarly | Grammar and writing support | Offers grammar, spelling and style suggestions. Test on your own text. |
| QuillBot | Grammar and rewriting | Separates grammar checking from broader rewriting. Check whether edits preserve meaning. |
| ProWritingAid | Writing analysis | Compare correction quality and review privacy terms. Product features do not establish a model’s architecture. |

Commercial Grammar Check tools

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Vendor feature descriptions, not independently verified accuracy comparisons: https://www.grammarly.com/grammar-check ; https://quillbot.com/grammar-check
[/Sources]

<!-- slide:38 -->
## Slide 38

| Tool | Type | Notes |
| --- | --- | --- |
| LanguageTool | Rules and resources | Open-source grammar and spelling engine. Hosted services may add proprietary features. |
| GECToR | Transformer edit tagging | Research code for explicit token edits. Check dependencies and model licensing. |
| Transformers + PEFT | LLM adaptation | Frameworks for task-specific fine-tuning. QLoRA supports memory-efficient adaptation. |

Open Source Grammar Check tools

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Omelianchuk et al. (BEA 2020), GECToR. https://github.com/grammarly/gector
LanguageTool open-source core. https://github.com/languagetool-org/languagetool
Staruch (NLP4CALL 2025), UAM-CSI at MultiGEC-2025: Parameter-efficient LLM Fine-tuning for Multilingual Grammatical Error Correction. https://aclanthology.org/2025.nlp4call-1.3.pdf
[/Sources]

<!-- slide:39 -->
## Slide 39

GECToR: established edit-tagging baseline. Check dependency compatibility.
ERRANT: extracts and classifies edits, then scores against references.
Transformers + PEFT: model adaptation with LoRA or QLoRA.
MultiGEC: text-level multilingual evaluation data.
Compare unchanged-text preservation, latency and edit precision.
Notable Tools and Models

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Omelianchuk et al. (BEA 2020), GECToR. https://github.com/grammarly/gector
ERRANT official repository and error annotation framework. https://github.com/chrisjbryant/errant
Staruch (NLP4CALL 2025), UAM-CSI at MultiGEC-2025: Parameter-efficient LLM Fine-tuning for Multilingual Grammatical Error Correction. https://aclanthology.org/2025.nlp4call-1.3.pdf
Masciolini et al. (NLP4CALL 2025), MultiGEC-2025 shared task. https://aclanthology.org/2025.nlp4call-1.1/ Dataset and tracks: https://spraakbanken.github.io/multigec-2025/
[/Sources]

<!-- slide:40 -->
## Slide 40

| System / Model | Approach | Strength | Limitation | Evidence / Role |
| --- | --- | --- | --- | --- |
| GECToR | Token edit tagging | Explicit local edits | Fixed edit vocabulary | Established baseline |
| T5 / BART | Encoder-decoder | Flexible correction | May over-edit | Supervised GEC |
| BERT / RoBERTa | Contextual encoder | Error detection | Needs correction head | Detection / ranking |
| Adapted LLM | QLoRA fine-tuning | Multilingual correction | Data and compute costs | MultiGEC-2025 |
| Rule-based | Grammar rules | Auditable checks | Limited coverage | LanguageTool core |
| PoCO | LLM + small model | Balances edit trade-offs | Multi-stage training | EMNLP 2025 |
| Prompted LLM | Editing instructions | Few-shot correction | Meaning drift; API cost | Evaluate locally |

Correction model comparison

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Omelianchuk et al. (BEA 2020), GECToR. https://github.com/grammarly/gector
Staruch (NLP4CALL 2025), UAM-CSI at MultiGEC-2025: Parameter-efficient LLM Fine-tuning for Multilingual Grammatical Error Correction. https://aclanthology.org/2025.nlp4call-1.3.pdf
Park et al. (EMNLP 2025), Leveraging What’s Overfixed: Post-Correction via LLM Grammatical Error Overcorrection. https://aclanthology.org/2025.emnlp-main.1431/
Bryant et al. (2023), Grammatical Error Correction: A Survey of the State of the Art. https://aclanthology.org/2023.cl-3.4/
[/Sources]

<!-- slide:41 -->
## Slide 41

Evaluation & Challenges
Evaluation Metrics
Precision:
Correct edits / All proposed edits
Recall:
Correct edits / All reference edits
F0.5 Score:
Precision-focused score for minimal edits
ERRANT:
Edit extraction, typing and scoring
GLEU + review:
Fluency score plus human meaning checks
Key Challenges
Unnecessary edits to correct text
Domain adaptation: medical, legal jargon
Multilingual support & code-switching
Meaning preservation and author voice
Sparse references miss valid corrections
Latency, cost and data privacy
LLM judges need human calibration
CoNLL-2014, BEA-2019, JFLEG, MultiGEC

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
ERRANT official repository and error annotation framework. https://github.com/chrisjbryant/errant
Napoles et al. (EACL 2017), JFLEG. https://aclanthology.org/E17-2037/ Official GLEU scorer: https://github.com/keisks/jfleg
Masciolini et al. (NLP4CALL 2025), MultiGEC-2025 shared task. https://aclanthology.org/2025.nlp4call-1.1/ Dataset and tracks: https://spraakbanken.github.io/multigec-2025/
Rozovskaya and Roth (ACL 2026), Toward Robust Evaluation for Multilingual Grammatical Error Correction. https://aclanthology.org/2026.acl-long.2193/
[/Sources]

<!-- slide:42 -->
## Slide 42

True Positive (TP) “hit”
  - Flags I am going for walk this afternoon.
False Positive (FP)
  - Flags I am going for a walk this afternoon.
True Negative (TN)
  - Not flag I am going for a walk this afternoon.
False Negative (FN) “miss”
  - Not flag I am going for walk this afternoon.
NLP Evaluation Metrics

> **Speaker Notes:** True Positive (TP)
The tool correctly identifies a real grammatical error.
False Positive (FP)
The tool incorrectly flags something as an error when it’s actually correct.
False Negative (FN)
The tool fails to detect a real error.
True Negative (TN)
The tool correctly leaves a correct sentence unflagged.

<!-- slide:43 -->
## Slide 43

1
How accurate are our suggestions?
DEFINITION
Of all the corrections the system made, Precision measures what fraction were actually correct. It penalizes false positives — wrong suggestions.
Why it matters: In GEC, high precision means fewer wrong "corrections" that break the original text. F0.5 score weights precision more heavily than recall.
EXAMPLE
System flags 10 words as errors and suggests corrections.
→ 8 corrections are genuinely correct
→ 2 are wrong (false positives)
Precision = 8 / (8 + 2) = 0.80
Formula
Precision = TP / (TP + FP)
TP = True Positives
FP = False Positives
Interpretation
1.0 Every suggestion was correct
0.5 Half of suggestions were correct
0.0 No suggestion was correct
GEC standard: F0.5 rewards precision over recall
1 / 4
Precision

<!-- slide:44 -->
## Slide 44

2
How many real errors did we catch?
DEFINITION
Of all the actual errors in the text, Recall measures what fraction the system successfully detected and corrected. It penalizes misses.
Why it matters: High recall ensures errors aren't missed. However, maximising recall alone can flood text with unnecessary corrections. Balance with Precision.
EXAMPLE
A document has 20 actual spelling/grammar errors.
→ System catches 14 of them
→ 6 errors are missed (false negatives)
Recall = 14 / (14 + 6) = 0.70
Recall = TP / (TP + FN)
TP = True Positives
FN = False Negatives
Interpretation
1.0 All errors were caught
0.5 Half the errors were missed
0.0 No errors were detected
Low recall = many errors slip through undetected
2 / 4
Recall

<!-- slide:45 -->
## Slide 45

Precision-focused weighted harmonic mean
DEFINITION
F0.5 combines precision and recall. Since β² = 0.25, its weighted harmonic form gives precision four times the weight of recall.
Why it matters: Wrong edits introduce new errors. F0.5 prioritizes precision, but meaning preservation still needs separate evaluation.
EXAMPLE
Given: Precision = 0.80, Recall = 0.70
F0.5 = (1.25 × 0.80 × 0.70) / (0.25 × 0.80 + 0.70)
= 0.70 / 0.90 ≈ 0.778
Note: F0.5 > F1 when P > R ✓
F0.5 = (1 + β²) × P × R
─────────────────
β² × P + R
where β = 0.5
Interpretation
β = 0.5: 4:1 harmonic weight for P:R
β = 1.0: equal precision and recall
β = 2.0: recall receives more weight
CoNLL / BEA: F0.5. JFLEG: GLEU.
3 / 4
F0.5 Score

> **Speaker Notes:** Update reviewed 27 October 2026.
Algebra: F0.5 = 1.25PR/(0.25P+R) = 1/(0.8/P+0.2/R). Thus precision has four times the harmonic-mean weight. Avoid interpreting this as a linear utility ratio.
[Sources]
Napoles et al. (EACL 2017), JFLEG. https://aclanthology.org/E17-2037/ Official GLEU scorer: https://github.com/keisks/jfleg
ERRANT official repository and error annotation framework. https://github.com/chrisjbryant/errant
[/Sources]

<!-- slide:46 -->
## Slide 46

Error annotation and per-type scoring
DEFINITION
ERRANT automatically classifies correction edits into linguistic error types (spelling, morphology, syntax…). Enables per-category F0.5 analysis beyond aggregate scores.
Why it matters: Aggregate F0.5 hides which error types a model handles well vs poorly. ERRANT reveals if a system excels at spelling but fails at grammar — crucial for targeted improvement.
EXAMPLE
Illustrative edit:
“She go to school yesterday.”
Correction: “She went to school yesterday.”
Typical label: R:VERB:TENSE
R marks a replacement edit.
Edit → Error Type
SPELL: 'recieve'→'receive'
VERB:INFL: verb inflection
ORTH: 'iphone'→'iPhone'
PREP: 'on' → 'in'
Interpretation
SPELL: spelling edits
VERB:FORM: verb form errors
WO: word-order errors
Used in BEA-2019 shared task for fine-grained scoring
4 / 4
ERRANT

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
ERRANT official repository and error annotation framework. https://github.com/chrisjbryant/errant
[/Sources]

<!-- slide:47 -->
## Slide 47

Learner-centred GEC research(HITL)
GEC
Explain each edit with a targeted learning hint
Track progress with consent and learner review
Respect the writer’s intent
Evaluate learning gains in dialogue tutoring

> **Speaker Notes:** Update reviewed 27 October 2026.
Research directions and recommended learner safeguards, not claims of proven educational outcomes.
[Sources]
Bryant et al. (2023), Grammatical Error Correction: A Survey of the State of the Art. https://aclanthology.org/2023.cl-3.4/
[/Sources]

<!-- slide:48 -->
## Slide 48

Fluency edits must preserve the original meaning. Changing “member” to “follower” changes the claim.
Meaning-preserving correction
Having discuss all this I must say that I must rather prefer
to be a leader than just a member.
After discussing all this, I must say that I would prefer
to be a leader rather than just a member.
GEC

> **Speaker Notes:** Update reviewed 27 October 2026.
Instructor example. The original output changed member to follower. The revised illustrative correction preserves member.
[Sources]
Staruch et al. (BEA 2025), Adapting LLMs for Minimal-edit Grammatical Error Correction. https://aclanthology.org/2025.bea-1.9/
[/Sources]

<!-- slide:49 -->
## Slide 49

Document-level GEC can use more than one sentence.
  - Nearby sentences can resolve ambiguous references.
  - Specify minimal correction or fluency revision.
  - Preserve terminology, register and intended meaning.
  - Treat personalization as optional and consent-based.
  - 2026 prompting research explores context and overcorrection.
Document context and editing control

> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Masciolini et al. (NLP4CALL 2025), MultiGEC-2025 shared task. https://aclanthology.org/2025.nlp4call-1.1/ Dataset and tracks: https://spraakbanken.github.io/multigec-2025/
Larger Context Window, Fewer Overcorrections (September 2026 preprint, reports acceptance to Findings of EMNLP 2026). https://arxiv.org/html/2609.10810
[/Sources]

<!-- slide:50 -->
## Slide 50

Research directions in GEC

| No. | Research Area | Focus | Example / Challenge |
| --- | --- | --- | --- |
| 1 | Minimal-edit LLMs | Control edit scope | Leave correct text intact |
| 2 | Multilingual GEC | Text-level evaluation | MultiGEC, 12 languages |
| 3 | Efficient adaptation | QLoRA adapters | Gemma 2 at MultiGEC |
| 4 | Hybrid correction | Post-correction | PoCO, EMNLP 2025 |
| 5 | Robust evaluation | Valid alternative edits | Closest-gold references |


> **Speaker Notes:** Update reviewed 27 October 2026.

[Sources]
Staruch et al. (BEA 2025), Adapting LLMs for Minimal-edit Grammatical Error Correction. https://aclanthology.org/2025.bea-1.9/
Masciolini et al. (NLP4CALL 2025), MultiGEC-2025 shared task. https://aclanthology.org/2025.nlp4call-1.1/ Dataset and tracks: https://spraakbanken.github.io/multigec-2025/
Staruch (NLP4CALL 2025), UAM-CSI at MultiGEC-2025: Parameter-efficient LLM Fine-tuning for Multilingual Grammatical Error Correction. https://aclanthology.org/2025.nlp4call-1.3.pdf
Park et al. (EMNLP 2025), Leveraging What’s Overfixed: Post-Correction via LLM Grammatical Error Overcorrection. https://aclanthology.org/2025.emnlp-main.1431/
Rozovskaya and Roth (ACL 2026), Toward Robust Evaluation for Multilingual Grammatical Error Correction. https://aclanthology.org/2026.acl-long.2193/
[/Sources]

<!-- slide:51 -->
## Slide 51

Minimal-edit LLM adaptation: error-rate-aware training (BEA 2025).
QLoRA for multilingual GEC: MultiGEC-2025 system (NLP4CALL 2025).
Hybrid correction: LLM revisions plus small-model refinement (EMNLP 2025).
Evaluation: closest-gold references and edit similarity (ACL / TACL 2026).
Emerging: prompt and context design to reduce overcorrection (2026 preprint).
Recent research: 2025–2026

> **Speaker Notes:** Update reviewed 27 October 2026.
Research snapshot as of 27 October 2026. Results depend on dataset, correction regime and scorer. No universal current best system is asserted. The September 2026 prompting study is labelled a preprint.
[Sources]
Staruch et al. (BEA 2025), Adapting LLMs for Minimal-edit Grammatical Error Correction. https://aclanthology.org/2025.bea-1.9/
Staruch (NLP4CALL 2025), UAM-CSI at MultiGEC-2025: Parameter-efficient LLM Fine-tuning for Multilingual Grammatical Error Correction. https://aclanthology.org/2025.nlp4call-1.3.pdf
Park et al. (EMNLP 2025), Leveraging What’s Overfixed: Post-Correction via LLM Grammatical Error Overcorrection. https://aclanthology.org/2025.emnlp-main.1431/
Rozovskaya and Roth (ACL 2026), Toward Robust Evaluation for Multilingual Grammatical Error Correction. https://aclanthology.org/2026.acl-long.2193/
Goto et al. (TACL 2026), Grammatical Error Correction Evaluation by Optimally Transporting Edit Representation. https://doi.org/10.1162/TACL.a.747
Larger Context Window, Fewer Overcorrections (September 2026 preprint, reports acceptance to Findings of EMNLP 2026). https://arxiv.org/html/2609.10810
[/Sources]

<!-- slide:52 -->
## Slide 52

Speech and Language processing: An introduction to Natural Language Processing, Computational Linguistics and speech Recognition by Daniel Jurafsky and James H. Martin[3rd edition] – Appendix B
Dan Jurafsky Course :
https://www.youtube.com/watch?v=dAf_vcs7DuE
Pawan Goyal Course:
https://www.youtube.com/watch?v=HmcolVdXVpE
https://sanketp.medium.com/language-models-spellchecking-and-autocorrection-dd10f739443c
https://www.youtube.com/watch?v=4htP-hmIBvc
https://nlp.stanford.edu/IR-book/html/htmledition/spelling-correction-1.html
https://www.geeksforgeeks.org/spelling-checker-in-python/
https://www.slideshare.net/AmirShokri2/personalized-spell-checking-using-neural-networks
https://www.youtube.com/watch?v=2RU5egfeb_g
References

<!-- slide:53 -->
## Slide 53

Staruch et al. (BEA 2025): Adapting LLMs for Minimal-edit GEC.
Staruch (NLP4CALL 2025): QLoRA adaptation for MultiGEC.
Masciolini et al. (NLP4CALL 2025): MultiGEC-2025 shared task.
Park et al. (EMNLP 2025): Post-Correction via Overcorrection.
Rozovskaya & Roth (ACL 2026): Robust multilingual GEC evaluation.
Goto et al. (TACL 2026): Evaluation via edit representations.
Larger Context Window, Fewer Overcorrections (2026 preprint).
Full source links and earlier references are in the speaker notes.
Selected recent references

> **Speaker Notes:** Update reviewed 27 October 2026.
Earlier reference list retained for teaching context:

https://nlp.johnsnowlabs.com/analyze_spelling_grammar\
https://direct.mit.edu/coli/article/49/3/643/115846/Grammatical-Error-Correction-A-Survey-of-the-State
https://blogs.nvidia.com/blog/microsoft-triton-ai-grammar-word/
https://paperswithcode.com/datasets?q=&v=lst&o=newest&task=grammatical-error-correction&mod=texts&page=1
https://onlinelibrary.wiley.com/doi/10.1002/spe.2110
https://www.youtube.com/watch?v=3rVn14m8zaM
https://www.youtube.com/watch?v=pYV8OydsnQA
https://www.youtube.com/watch?v=9ZkM-jn-EWA
https://www.hindawi.com/journals/sp/2021/4213791/
https://www.youtube.com/watch?v=3rVn14m8zaM
https://sapling.ai/grammar-check
https://www.youtube.com/watch?v=2RU5egfeb_g
https://www.youtube.com/watch?v=0MiFUES-0F4
Analyze Spelling & Grammar - Spark NLP Demos & Notebooks
https://colab.research.google.com/github/piyush0511/SpellChecker-AutoCorrect/blob/main/SpellCheck%20-%20seq2seq.ipynb#scrollTo=eqcJXSpf0fPW
https://colab.research.google.com/drive/1ysEKrw_LE2jMndo1snrZUh5w87LQsCxk




[Sources]
Staruch et al. (BEA 2025), Adapting LLMs for Minimal-edit Grammatical Error Correction. https://aclanthology.org/2025.bea-1.9/
Staruch (NLP4CALL 2025), UAM-CSI at MultiGEC-2025: Parameter-efficient LLM Fine-tuning for Multilingual Grammatical Error Correction. https://aclanthology.org/2025.nlp4call-1.3.pdf
Masciolini et al. (NLP4CALL 2025), MultiGEC-2025 shared task. https://aclanthology.org/2025.nlp4call-1.1/ Dataset and tracks: https://spraakbanken.github.io/multigec-2025/
Park et al. (EMNLP 2025), Leveraging What’s Overfixed: Post-Correction via LLM Grammatical Error Overcorrection. https://aclanthology.org/2025.emnlp-main.1431/
Rozovskaya and Roth (ACL 2026), Toward Robust Evaluation for Multilingual Grammatical Error Correction. https://aclanthology.org/2026.acl-long.2193/
Goto et al. (TACL 2026), Grammatical Error Correction Evaluation by Optimally Transporting Edit Representation. https://doi.org/10.1162/TACL.a.747
Larger Context Window, Fewer Overcorrections (September 2026 preprint, reports acceptance to Findings of EMNLP 2026). https://arxiv.org/html/2609.10810
[/Sources]
