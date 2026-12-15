---
source: Complete lecture slides of NLP Apps - old batch.pdf
course: nlp-applications
kind: slides
module: unspecified
total_slides: 544
ingested_at: 2026-12-15
---

# Complete lecture slides of NLP Apps - old batch

<!-- slide:1 -->
## Slide 1: BITS Pilani

Pilani Campus
BITS Pilani
Pilani Campus
Natural Language Processing
Applications
Dr. Chetana Gavankar, Ph.D,
IIT Bombay-Monash University Australia
Chetana.gavankar@pilani.bits-pilani.ac.in
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:2 -->
## Slide 2: BITS Pilani, Pilani Campus

NLP Applications by Industry
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:3 -->
## Slide 3: BITS Pilani, Pilani Campus

NLP applications Growth
Application 5-yr
growth.
Key skills required
Top job roles
Primary industries
RAG
applications
40–50%+
•Vector DBs & semantic search
•LLM integration & prompt engineering
•Embedding models, LangChain
•Agentic / Graph RAG pipelines
RAG / GenAI Engineer, LLM
Platform Engineer, AI
Architect
Tech, Finance,
Healthcare, Legal,
Enterprise SaaS
Sentiment
analysis
25–35%
•Text classification, BERT fine-tuning
•Aspect & emotion-level analysis
•Real-time stream processing
•Multilingual model evaluation
NLP Engineer, Data Scientist
(NLP), AI Analyst, ML
Engineer
E-commerce, BFSI,
Marketing,
Healthcare
Information
extraction
25–35%
•NER, relation & event extraction
•Knowledge graph construction
•Schema-guided structured output
•Clinical / legal domain expertise
NLP / IE Engineer,
Computational Linguist, AI
Research Scientist
Healthcare, Legal,
Defense, Finance,
Government
Machine
translation
20–30%
•Seq2seq / multilingual transformers
•Domain-adaptive fine-tuning
•Low-resource language handling
•MT evaluation (BLEU, COMET)
MT Engineer, Localisation AI
Engineer, NLP Research
Scientist
Tech, Government,
E-commerce, Media,
Global Enterprises
Grammar
check
15–25%
•LLM fine-tuning & RLHF
•Error detection & style classification
•AI writing evaluation & red-teaming
•Prompt engineering
NLP Software Engineer, LLM
Evaluator, AI Writing Tool
Developer
EdTech, Publishing,
SaaS, Enterprise
Productivity
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:4 -->
## Slide 4: BITS Pilani, Pilani Campus

slide courtesy of D. Yarowsky
Spell check and Grammar check
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:5 -->
## Slide 5: BITS Pilani, Pilani Campus

Case Study: AI-Powered
Communication Enhancement
Challenges
•Traditional tools often miss contextual errors (e.g., your vs. you're, affect vs.
effect).
•Writers need more than just error correction; they need help communicating
effectively and appropriately for their audience and context.
SOLUTION
•Hybrid Approach: Combines rule-based checks, statistical NLP (analyzing
patterns in vast text data), and advanced DL/Transformers/Agentic AI
•Contextual Understanding: AI models analyze the entire sentence and
surrounding text to detect subtle errors and suggest contextually appropriate
words.
•Beyond Grammar: Employs NLP to analyze tone (e.g., confident, formal,
friendly), suggest improvements for clarity and conciseness, check for
plagiarism, and offer full-sentence rewrites.
•Continuous Learning: Models are constantly updated based on user
interactions and evolving language patterns
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:6 -->
## Slide 6: BITS Pilani, Pilani Campus

Case Study: AI-powered Question
Answering (QA) system
• 24/7 Demand, High volume, Long wait times
• Training: The AI was trained to accurately handle
the top 100 most frequent customer questions.
• Integration: The QA chatbot was launched, acting
as the first point of contact for all support
inquiries.
• Handoff): A seamless "handoff" protocol was
created, allowing the bot to escalate complex or
sensitive issues to a live human agent, along with
the full chat history.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:7 -->
## Slide 7: BITS Pilani, Pilani Campus

Case Study: Automating Customer
Support with NLP Chatbots
• Background
• HDFC Bank, one of India’s largest private sector banks,
was facing increasing customer service demands.
Traditional support channels (phone/email) were
overburdened, resulting in delayed responses and
reduced customer satisfaction.
• Problem
• High customer query volume (especially repetitive
questions)
• Long response times
• High operational costs for customer support
• Solution: EVA – HDFC Bank’s AI Chatbot
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:8 -->
## Slide 8: BITS Pilani, Pilani Campus

Case Study: Automating Customer
Support with NLP Chatbots
•
Key NLP Features Used
– Intent recognition: Classifies queries into categories (e.g., account balance, card
issues)
– Named Entity Recognition (NER): Identifies dates, transaction amounts, account
types
– Context management: Maintains conversational state for multi-turn dialogues
– Multilingual support: Handles queries in English and Hindi
•
Outcomes
– Handled over 2.7 million queries in the first year
– Resolved 85% of queries without human intervention
– Reduced average query response time to less than 0.4 seconds
– Improved customer satisfaction and reduced cost-per-query
•
Challenges Faced
– Training the model on diverse and noisy real-world customer data
– Maintaining user trust (transparency and security)
– Escalating complex queries to human agents without losing context
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:9 -->
## Slide 9: BITS Pilani, Pilani Campus

Retrieval-Augmented Generation
Core RAG Mechanism
RAG integrates large language models with retrieval from external sources to improve
response accuracy and reduce hallucinations.
Typical RAG Pipeline Steps
The pipeline includes document ingestion, embedding creation, similarity search, and
synthesizing responses.
Enterprise QA Case Study
RAG enables secure, efficient querying of internal knowledge bases, enhancing employee
productivity in enterprises.
Agentic AI Orchestration
Agentic AI autonomously manages when to retrieve or generate content, optimizing user
interactions based on intent.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:10 -->
## Slide 10: BITS Pilani, Pilani Campus

Case study – Knowledge Graph
Applications in Agentic AI
Problem: Large tech company, faced challenges with internal
information access. Key data about projects, teams, expertise,
and documentation was scattered across various internal wikis,
project management tools (like Jira), employee directories, and
shared drives.
Employees spent significant time searching for answers to
complex questions like:
• "Who worked on the authentication module for Project X
and what were the key technical documents?"
• "Which active projects are using Python and are related to
our client Y?"
• "Find the design specification document for the UI redesign
led by A’s team."
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:11 -->
## Slide 11: BITS Pilani, Pilani Campus

Enterprise Knowledge Graph
(EKG) Construction
Data Sources: Internal Wiki, Jira, HR Database, Code Repositories
(metadata), Document Management System.
Entities: Employee, Project, Team, Document, Skill, Client, CodeModule.
Relationships: WORKS_ON (Employee -> Project),
MEMBER_OF (Employee -> Team), AUTHORED (Employee -> Document),
RELATED_TO (Project -> Document), HAS_SKILL (Employee -> Skill),
SERVES_CLIENT (Project -> Client), IMPLEMENTS (CodeModule -> Project).
Population: NLP techniques (NER, Relation Extraction) were used to
extract entities and relationships from unstructured text (wikis, documents).
Structured data was mapped directly (HR DB, Jira)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:12 -->
## Slide 12: BITS Pilani, Pilani Campus

Agentic AI System ("Ask Me”)
Core: An LLM (like GPT-4 or a fine-tuned open-source model)
•Tools:
•query_EKG: Takes a natural language query part and translates it into a
structured query (e.g., Cypher for Neo4j) to fetch data from the EKG.
•document_search: Performs keyword/semantic search over the document
system for full-text retrieval when needed.
•Capabilities: Planning, Tool Use, Reasoning, Synthesis.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:13 -->
## Slide 13: BITS Pilani, Pilani Campus

Example of Enterprise KG application
User Query: "Who led the backend development for Project X and what recent
documents did they author?"
Agent's Plan:
1.Identify entities: "Project X" (Project), "backend development" (implicit Skill/Role),
"documents" (Document).
2.Find the team/person associated with "Project X" and "backend development lead"
role via EKG. -> Use query_EKG.
3.Once the person is identified (e.g., “A"), find recent documents AUTHORED by “A"
via EKG. -> Use query_EKG.
4.Synthesize the results into a natural language answer.
Execution:
•Agent calls query_EKG ("Find lead backend developer for Project X").
EKG returns "John Smith".
•Agent calls query_EKG ("Find recent documents authored by John Smith"). EKG returns a
list: ["API_Design_v2.pdf", "Deployment_Strategy.docx"].
Agent's Response: “A led the backend development for Project X. Recent
documents he authored include 'API_Design_v2.pdf' and
Deployment_Strategy.docx'."
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:14 -->
## Slide 14: BITS Pilani, Pilani Campus

slide courtesy of D. Yarowsky
Machine Translation - Challenges
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:15 -->
## Slide 15: BITS Pilani, Pilani Campus

slide courtesy of D. Yarowsky
Machine Translation - Challenges
Capitalization
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:16 -->
## Slide 16: BITS Pilani, Pilani Campus

Machine Translation - Challenges
Word sense disambiguation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:17 -->
## Slide 17: BITS Pilani, Pilani Campus

slide courtesy of D. Yarowsky
Text to speech
Machine Translation - Challenges
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:18 -->
## Slide 18: BITS Pilani, Pilani Campus

Case Study: Scaling Global Communications
•Custom Engines: The system was trained on specific
content to create custom models that understood its unique
terminology and branding.
•Centralized Platform: All translation requests were
funneled through the MT platform, which was integrated into
existing content systems.
•MT + Post-Editing: The platform was used to instantly
translate content. For high-visibility materials,  human
translators would then "post-edit" the AI's output, rather than
translating from scratch.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:19 -->
## Slide 19: BITS Pilani, Pilani Campus

8/14/2026
Slide from Jim Martin
19
Named Entity Recognition
CHICAGO (AP) — Citing high fuel prices, United Airlines said Friday
it has increased fares by $6 per round trip on flights to some cities
also served by lower-cost carriers. American Airlines, a unit AMR,
immediately matched the move, spokesman Tim Wagner said.
United, a unit of UAL, said the increase took effect Thursday night
and applies to most routes where it competes against discount
carriers, such as Chicago to Dallas and Atlanta and Denver to San
Francisco, Los Angeles and New York.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:20 -->
## Slide 20: BITS Pilani, Pilani Campus

Slide from Jim Martin
20
NE Types
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:21 -->
## Slide 21: BITS Pilani, Pilani Campus

• Classified ads
• Restaurant reviews
• Bibliographic citations
• Appointment emails
• Legal opinions
• Papers describing clinical medical studies
• …
• Adding facts to the semantic web
Example applications for IE
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:22 -->
## Slide 22: BITS Pilani, Pilani Campus

600.465 - Intro to NLP - J. Eisner
22
Sentiment classification
example from amazon.com, thanks to Delip Rao
What features of the text could help predict # of stars?
(e.g., using a log-linear model)   How to identify more?
Are the features hard to compute?  (syntax? sarcasm?)
?
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:23 -->
## Slide 23: BITS Pilani, Pilani Campus

600.465 - Intro to NLP - J. Eisner
23
Other text categorization tasks
• Is it spam?  (see features)
• What grade, as an answer to this essay question?
• Is it interesting to this user?
– News filtering; helpdesk routing
• Is it interesting to this NLP program?
– Skill classification for a digital assistant!
– If it’s Spanish, translate it from Spanish
– If it’s subjective, run the sentiment classifier
– If it’s an appointment, run information extraction
• Where should it be filed?
– Which mail folder?  (work, friends, junk, urgent ...)
– Yahoo! / Open Directory / digital libraries
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:24 -->
## Slide 24: BITS Pilani, Pilani Campus

Case Study: AI-powered sentiment
analysis platform
Data Aggregation:
•The tool pulled all reviews into a single dashboard.
Aspect-Based Sentiment:
•The AI didn't just label a review "Positive" or "Negative.“
• It identified specific topics (aspects) and the sentiment for
each.
Real-time Dashboard:
• Operations managers could instantly filter feedback by
property, region, date, and topic.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:25 -->
## Slide 25: BITS Pilani, Pilani Campus

Machine Translation Evaluation
•BLEU (Bilingual Evaluation Understudy):
•Compares n-gram overlaps between machine output and human reference
translations.
•Most widely used but penalizes creative phrasing.
•METEOR:
•Considers synonyms, stemming, and paraphrases — more flexible than BLEU.
•ROUGE:
•Recall-oriented; useful when coverage matters more than precision.
•TER (Translation Edit Rate):
•Measures edits needed to convert MT output to a reference translation.
•chrF:
•Character-level F-score; works well for morphologically rich languages.
•COMET / BERTScore:
•Neural metrics using contextual embeddings; better correlation with human judgment.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:26 -->
## Slide 26: BITS Pilani, Pilani Campus

Spellcheck and Grammar check
evaluation measure
• Precision: Of all flagged errors, how many are
real?
• Recall: Of all real errors, how many were caught?
• F₀.₅ Score: Weighs precision higher than recall
(used in CoNLL shared tasks).
• ERRANT: Framework for classifying and scoring
grammatical error corrections by error type
(spelling, tense, agreement, etc.).
• MaxMatch (M²) Scorer: Standard for GEC
(Grammatical Error Correction) benchmarks.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:27 -->
## Slide 27: BITS Pilani, Pilani Campus

IE evaluation measures
• Precision, Recall, F1-Score: Standard for
entity/relation extraction tasks.
• Exact Match vs. Partial Match: Strict (full span
must match) vs. lenient (overlap accepted).
• MUC Scores (MUC-5/6/7): Specifically for co-
reference resolution and slot filling.
• Entity-level F1: Evaluates complete entity
spans, not individual tokens.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:28 -->
## Slide 28: BITS Pilani, Pilani Campus

Sentiment Analysis evaluation measures
• Accuracy: Overall correct classifications.
• Macro F1: Averages F1 across all classes —
important for imbalanced datasets.
• Weighted F1: Accounts for class frequency.
• Confusion Matrix: Reveals which sentiments
are misclassified.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:29 -->
## Slide 29: BITS Pilani, Pilani Campus

NLP Applications evaluation measures
Application
Key Metric
Human Eval
Needed?
Main Challenge
Machine
Translation
BLEU, COMET
Yes
Fluency vs.
adequacy trade-off
Grammar Checking
F₀.₅, ERRANT
Partly
Avoiding over-
correction
Information
Extraction
F1 (Exact/Partial)
Sometimes
Nested entities,
relations
Sentiment Analysis
Macro F1, Accuracy
Rarely
Sarcasm, domain
shift
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:30 -->
## Slide 30: BITS Pilani, Pilani Campus

Security, Privacy, Ethics, and
Scalable NLP Systems
Security and Privacy Concerns
NLP systems must address risks like prompt injection, data leakage, and
model misuse to protect user data and maintain trust.
Ethics and Fairness
Bias mitigation, fairness evaluation, and regulatory compliance are crucial for
ethical and responsible AI adoption in NLP.
Scalable NLP Architectures
Efficient model architectures, distillation, quantization, and robust serving
ensure low latency and cost-effectiveness at scale.
Performance Monitoring and Evaluation
Continuous monitoring, logging, and system evaluation maintain performance
and trustworthiness in deployed NLP systems.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:31 -->
## Slide 31: BITS Pilani, Pilani Campus

BITS Pilani, Pilani Campus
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
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:32 -->
## Slide 32: BITS Pilani, Pilani Campus

BITS Pilani, Pilani Campus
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
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:33 -->
## Slide 33: BITS Pilani, Pilani Campus

BITS Pilani, Pilani Campus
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
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:34 -->
## Slide 34: BITS Pilani, Pilani Campus

Words within 1 of acress
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:35 -->
## Slide 35: BITS Pilani, Pilani Campus

1. Run through dictionary, check edit distance with each word
2. Generate all words within edit distance ≤ k (e.g., k = 1 or 2) and then
intersect them with dictionary
3. Use a character k-gram index and find dictionary words that share “most” k-
grams with word (e.g., by Jaccard coefficient)
4. Compute them fast with a Levenshtein finite state transducer
5. Have a precomputed map of words to possible corrections
How do you generate the candidates?
35
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:36 -->
## Slide 36: BITS Pilani, Pilani Campus

We see an observation x of a misspelled word
Find the correct word ŵ
What is  P(W)?
36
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
What’s
P(w)?
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:37 -->
## Slide 37: BITS Pilani, Pilani Campus

Counts from 404,253,213 words in Corpus of Contemporary English (COCA)
Unigram Prior probability
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:38 -->
## Slide 38: BITS Pilani, Pilani Campus

Computing error probability:
confusion matrix
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:39 -->
## Slide 39: BITS Pilani, Pilani Campus

Channel Model
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:40 -->
## Slide 40: BITS Pilani, Pilani Campus

But if we use the confusion matrix example, unseen errors are impossible!
They’ll make the overall probability 0. That seems too harsh
–
e.g., in Kernighan’s chart q➔a and a➔q are both 0, even though they’re adjacent on the keyboard!
A simple solution is to add 1 to all counts and then if there is a |A| character
alphabet, to normalize appropriately:
Smoothing probabilities: Add-1 smoothing
40
If substitution, P(x |w)= sub[x,w]+1
count[w]+ A
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:41 -->
## Slide 41: BITS Pilani, Pilani Campus

Noisy channel probability for acress
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:42 -->
## Slide 42: BITS Pilani, Pilani Campus

Determining whether actress or across is appropriate will require looking at
the context of use
We can do this with a better language model
A bigram language model conditions the probability of a word on (just) the
previous word
P(w1…wn) = P(w1)P(w2|w1)…P(wn|wn−1)
Context-sensitive spelling correction
42
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:43 -->
## Slide 43: BITS Pilani, Pilani Campus

For unigram counts, P(w) is always non-zero
–
if our dictionary is derived from the document collection
This won’t be true of P(wk|wk−1). We need to smooth
We could use add-1 smoothing on this conditional distribution
But here’s a better way – interpolate a unigram and a bigram:
Pli(wk|wk−1) = λPuni(wk) + (1−λ)Pbi(wk|wk−1)
• Pbi(wk|wk−1) = C(wk−1, wk) / C(wk−1)
Incorporating context words
43
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:44 -->
## Slide 44: BITS Pilani, Pilani Campus

“a stellar and versatile acress whose combination of sass
and glamour…”
Counts from the Corpus of Contemporary American English with add-1
smoothing
P(actress|versatile)=.000021 P(whose|actress) = .0010
P(across|versatile) =.000021 P(whose|across) = .000006
P(“versatile actress whose”) = .000021*.0010 = 210 x10-10
P(“versatile across whose”)  = .000021*.000006 = 1 x10-10
Using a bigram language model
44
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:45 -->
## Slide 45: BITS Pilani, Pilani Campus

For each word in sentence
–
Generate candidate set
• the word itself
• all single-letter edits that are English words
• words that are homophones
Choose best candidates
–
Noisy channel model
–
Task-specific classifier
Solving real-word spelling errors
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:46 -->
## Slide 46: BITS Pilani, Pilani Campus

Given a sentence w1,w2,w3,…,wn
Generate a set of candidates for each word wi
–
Candidate(w1) = {w1, w’1 , w’’1 , w’’’1 ,…}
–
Candidate(w2) = {w2, w’2 , w’’2 , w’’’2 ,…}
–
Candidate(wn) = {wn, w’n , w’’n , w’’’n ,…}
Choose the sequence W that maximizes P(W)
Noisy channel for real-word spell correction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:47 -->
## Slide 47: BITS Pilani, Pilani Campus

Noisy channel for real-word
spell correction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:48 -->
## Slide 48: BITS Pilani, Pilani Campus

Simplification: One error per sentence
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:49 -->
## Slide 49: BITS Pilani, Pilani Campus

Peter Norvig’s “thew” example
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:50 -->
## Slide 50: BITS Pilani, Pilani Campus

Machine Learning Approaches
RNNs & LSTMs
Sequence models that capture long-range
dependencies. Trained on character/word
sequences to predict corrections.
● char-level seq2seq for spelling
Transformer Models
BERT, GPT, T5 — pre-trained on massive corpora.
Fine-tuned for spell/grammar correction with
attention mechanisms.
● BERT: masked language modeling
Seq2Seq with Attention
Encoder-decoder architecture maps erroneous
sentence to corrected output, learning alignment
between error and correction.
● End-to-end grammatical error correction
CRF & SVM Classifiers
Conditional Random Fields for token-level tagging.
SVMs for binary classification of correct vs.
incorrect word usage.
● Feature-based token classification
Pre-trained LLMs
GPT-4, Claude, LLaMA — few-shot or zero-shot
correction. Can understand context, style, and
domain-specific language.
● In-context learning for correction
Ensemble Methods
Combine multiple models (rule-based + statistical +
neural). Voting or stacking improves precision and
recall.
● Best accuracy in practice
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:51 -->
## Slide 51: BITS Pilani, Pilani Campus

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
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:52 -->
## Slide 52: BITS Pilani, Pilani Campus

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
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:53 -->
## Slide 53: BITS Pilani, Pilani Campus

System/Model
Approach
Strengths
Weaknesses
Used By
GECToR
Token-level
Transformer (edit
tagging)
Fast, interpretable,
state-of-the-art for
GEC
Needs annotated
data, limited fluency
handling
Open-source,
academic
T5 / BART
Seq2Seq transformer
(text-to-text)
Powerful fluency
correction, few-shot
learning
Slow, may hallucinate
corrections
General-purpose
(used in some GEC
research)
BERT / RoBERTa
Classifiers
Error detection, often
paired with correctors
High accuracy
detection
Not standalone for
full correction
Grammarly (likely
part of stack),
research
mT5 / XLM-R
Multilingual
Transformers
Supports many
languages
Computationally
heavy
Google, multilingual
GEC tasks
Rule-Based Systems
Hand-crafted
grammar and style
rules
Transparent, fast
Rigid, low coverage
LanguageTool, old
Microsoft Word
Grammarly
Hybrid: deep learning
+ rules + ensembles
Fluent, context-
aware, real-world tool
Proprietary, limited
transparency
Grammarly
Google Docs
Grammar Tool
Transformer-based,
real-time
Good latency,
seamless user
experience
Mostly grammar, not
style
Google Workspace
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:54 -->
## Slide 54: BITS Pilani, Pilani Campus

•Preprocessing Step – Agentic AI often includes a
spellcheck and grammar-correction module to clean user
input before analysis.
•Improved Understanding – Corrected text ensures better
intent recognition and semantic parsing for downstream
reasoning.
•Embedded or External Tools – Systems may use internal
NLP models,
APIs (like Grammarly or LanguageTool), or LLM-based self-
correction.
•Pipeline Integration – Grammar/spell check sits in the
preprocessing stage,
feeding into semantic analysis → reasoning →
action/output loop.
Agentic AI and Spellcheck/Grammarcheck
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:55 -->
## Slide 55: BITS Pilani, Pilani Campus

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
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:56 -->
## Slide 56: BITS Pilani, Pilani Campus

1
DEFINITION
Of all the corrections the system made, Precision measures what
fraction were actually correct. It penalizes false positives — wrong
suggestions.
Why it matters:  In GEC, high precision means fewer wrong
"corrections" that break the original text. F0.5 score weights precision
more heavily than recall.
EXAMPLE
System flags 10 words as errors and suggests corrections.
→ 8 corrections are genuinely correct
→ 2 are wrong (false positives)
Precision = 8 / (8 + 2) = 0.80
F o r m u l a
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
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:57 -->
## Slide 57: BITS Pilani, Pilani Campus

2
DEFINITION
Of all the actual errors in the text, Recall measures what fraction the
system successfully detected and corrected. It penalizes misses.
Why it matters:  High recall ensures errors aren't missed. However,
maximising recall alone can flood text with unnecessary corrections.
Balance with Precision.
EXAMPLE
A document has 20 actual spelling/grammar errors.
→ System catches 14 of them
→ 6 errors are missed (false negatives)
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
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:58 -->
## Slide 58: BITS Pilani, Pilani Campus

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
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:59 -->
## Slide 59: BITS Pilani, Pilani Campus

DEFINITION
ERRANT automatically classifies correction edits into linguistic error
types (spelling, morphology, syntax…). Enables per-category F0.5
analysis beyond aggregate scores.
Why it matters:  Aggregate F0.5 hides which error types a model
handles well vs poorly. ERRANT reveals if a system excels at spelling
but fails at grammar — crucial for targeted improvement.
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
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:60 -->
## Slide 60: BITS Pilani, Pilani Campus

True Positive (TP) “hit”
–
Flags I am going for walk this afternoon.
False Positive (FP)
–
Flags I am going for a walk this afternoon.
True Negative (TN)
–
Not flag I am going for a walk this afternoon.
False Negative (FN) “miss”
–
Not flag I am going for walk this afternoon.
NLP Evaluation Metrics
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:61 -->
## Slide 61: BITS Pilani, Pilani Campus

FPs
TPs
TPs
Precision
+
=
NLP Evaluation Metrics
FNs
TPs
TPs
Recall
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
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:62 -->
## Slide 62: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

RAG Foundations — What & Why
What is RAG?
RAG augments large language models by dynamically
retrieving relevant external knowledge at inference time
— grounding answers in verifiable, up-to-date information
without costly retraining.
Problems RAG Solves in NLP
✕  Hallucination  —
LLMs confabulate facts not in training
✕  Knowledge cutoff  —  Static weights miss recent events
✕  No citations  —
Cannot trace generation to sources
✕  Domain blind spots  —  General models lack specialist depth
Core RAG Pipeline
User Query
Retriever
Knowledge Base
Top-K Chunks
LLM + Context
Grounded Answer
↓ 40–60% hallucinations
↑ Source traceability
No fine-tuning needed
Real-time knowledge
Domain adaptable
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:63 -->
## Slide 63: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Naïve RAG — The Classic Pipeline
1
Load & Parse
PDFs, HTML, DB
2
Chunk Text
Fixed / Semantic
3
Embed
Dense vectors
4
Index
Vector DB store
5
Retrieve K
Cosine / BM25
6
Generate
LLM + context
Chunking Strategies
Fixed-size
N tokens with overlap
Simple
Recursive
Para → sentence → word
Semantic
Semantic
Cluster similar embeddings
Coherent
Proposition
Atomic factual
decomposition
Precise
Retrieval Techniques
Dense (Bi-encoder)
FAISS cosine / dot-product
search
Sparse (BM25/TF-IDF)
Exact keyword term matching
Hybrid + RRF
Fuse dense & sparse with
reranking
MMR
Maximal Marginal Relevance
diversity
Cross-encoder Rerank
Precision pass over top-K
candidates
Single-hop only
Flat chunk retrieval
No query planning
Context window limits
No entity linking
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:64 -->
## Slide 64: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Vector RAG
Ingestion: External data (documents, web pages, etc.) is processed, broken into
chunks, and converted into numerical representations called embeddings.
Indexing: These embeddings are stored in a specialized database called a Vector
Database.
Retrieval: When a user asks a query, it is also converted into an embedding. The
vector database then searches for the most similar data chunks (based on the
query embedding).
Augmentation: The original user query and the retrieved data chunks are
combined into a comprehensive prompt for the LLM.
Generation: The LLM uses this augmented prompt to generate a response that is
informed by the retrieved context.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:65 -->
## Slide 65: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Vector embedding Search
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:66 -->
## Slide 66: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Vector RAG
https://arxiv.org/abs/2501.09136
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:67 -->
## Slide 67: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Knowledge Graph Embedding
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:68 -->
## Slide 68: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Knowledge Graph use to ground LLM
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:69 -->
## Slide 69: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

https://www.ontotext.com/blog/matching-skills-and-candidates-with-graph-rag/
Graph RAG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:70 -->
## Slide 70: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Feature
Naïve RAG
Graph RAG
Data Format
Unstructured Text
Structured Graph
Retrieval Method
Dense Vector Search
Graph
Traversal/Querying
Reasoning Capability Limited
Enhanced (Multi-hop)
Explainability
Low
High
Integration
Complexity
Moderate
High
Use Cases
General QA
Domain-Specific
Applications
Naïve/Vector RAG vs. Graph RAG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:71 -->
## Slide 71: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

A framework where the LLM acts as an agent, not just a
passive generator.
The agent:
• Sets subgoals.
• Plans retrieval steps.
• Executes tool use (e.g., search, APIs).
• Iteratively refines answers.
Core Idea: Make RAG interactive, iterative, and
autonomous.
Agentic RAG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:72 -->
## Slide 72: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Key Components:
1.LLM Agent – orchestrates reasoning and control.
2.Memory / Scratchpad – stores context, subgoals, past
actions.
3.Retrievers / Tools – for search, API calls, calculations.
4.Planner / Executor – decomposes queries, sequences
actions.
Workflow Example:
User query → Plan → Retrieve → Reason → Iterate →
Final answer
Agentic RAG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:73 -->
## Slide 73: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Query: “Compare the annual energy output of
nuclear vs solar in 2024 globally.”
Agentic RAG Flow:
Decomposes into sub-queries.
Searches for energy reports.
Extracts numbers, units, timeframes.
Performs calculations.
Returns synthesized answer with citations.
Agentic RAG Example
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:74 -->
## Slide 74: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

https://blog.dailydoseofds.com/p/rag-vs-agentic-rag
Agentic RAG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:75 -->
## Slide 75: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

AI Agentic RAG - Example
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:76 -->
## Slide 76: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Our knowledge isn't just in .txt files. It's in:
•Images: Product photos, diagrams in manuals, satellite imagery.
•Documents: PDFs containing charts, tables, and complex layouts.
•Videos: How-to tutorials, product demos, security footage.
•Audio: Customer support calls, meeting recordings.
The Limitation of Standard RAG:
A text-only RAG system is blind to this rich, multimodal information. It can't
answer questions like:
•"Which of our products looks most like this picture?"
•"What were the Q3 revenue trends based on this chart in the annual
report?"
•"Find the part in the video where the presenter explains the system
architecture."
• Multimodal RAG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:77 -->
## Slide 77: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Multimodal RAG is an advanced AI framework that
retrieves information from a knowledge base containing
multiple data types (modalities) to generate a
comprehensive answer.
It understands: Text, images, tables, and potentially
audio/video.
It connects: The description of a product with its picture.
The text of a report with the data in its charts.
It enables: Users to ask questions using any modality (text
or image) and get answers synthesized from all relevant
data.
Multimodal RAG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:78 -->
## Slide 78: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Data Ingestion & Chunking: Documents (like PDFs) are
broken down. Text is extracted, images are isolated, and
tables are identified.
Multimodal Embeddings: A specialized model creates
numerical representations (vectors) for all data types.
Critically, it places the vector for an image of a dog near
the vector for the word "dog" in a shared "meaning
space."
Vector Database: These multimodal embeddings are
stored and indexed for fast similarity search.
Multimodal RAG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:79 -->
## Slide 79: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Hybrid Retrieval: When a user asks a query (text or
image), the system converts the query into an
embedding and retrieves the most similar text chunks,
images, or tables from the vector database.
Generation: The retrieved multimodal context (e.g., a
paragraph of text and a relevant chart image) is
passed to a powerful Multimodal LLM (like GPT-4o or
Gemini) which generates the final, synthesized answer.
Multimodal RAG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:80 -->
## Slide 80: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Processes More Than Text: It integrates diverse data types like images, audio,
and video, not just text, for a richer understanding.
Unified Data Representation: It uses embedding's to create a common language
for different data formats, enabling cross-modal comparisons.
Improves Accuracy: By drawing from multiple data types, it gains better context,
leading to more accurate and comprehensive answers.
Enables "Any-to-Any" Search: You can use one data type to find another, such as
using a text query to retrieve relevant images or vice-versa.
Drives Advanced Applications: This technology powers innovative tools like visual
search, interactive education, and complex document analysis.
Multimodal RAG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:81 -->
## Slide 81: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Core Technology: Multimodal embedding models (like CLIP) create a unified
search space for text, images, and audio.
Infrastructure: Vector databases (e.g., Milvus, Pinecone) are required to store
and efficiently query these diverse embeddings.
Orchestration: Frameworks like LangChain and LlamaIndex are used to build
and manage the entire RAG pipeline.
Specialized Tools: New open-source projects like Morphik (visual-first) and
RAG-Anything (all-in-one) are emerging to solve specific multimodal challenges.
Generation Power: Advanced LLMs like GPT-4o and Gemini simplify the
process by directly accepting multimodal inputs for the final response
generation.
Enterprise Solutions: Cloud platforms from Google (Vertex AI), AWS, and Azure
offer managed services for building scalable, production-grade applications.
Multimodal RAG Tools and Technology
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:82 -->
## Slide 82: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Case Study - Cybersecurity
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:83 -->
## Slide 83: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Domain
Application
KG Role
RAG
Graph-RAG, entity-guided
retrieval
Structuring retrieval & reasoning
Search/QA
Semantic search, factual QA
Structuring answer space
Conversational
AI
Context tracking,
disambiguation
Tracking entities and relations
Recommendatio
n
Product/movie suggestions
Semantic user-item modeling
Biomedical
Drug discovery, literature
synthesis
Relationship modeling
Fraud/Finance
Anomaly detection
Graph-based behavior patterns
Manufacturing
Digital twins, predictive
maintenance
Asset and sensor modeling
XAI
Explainable AI
Traceable reasoning via graph paths
Agentic AI
Planning and decision-making
Knowledge state and goal
representation
KG role in real world applications
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:84 -->
## Slide 84: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

•Basic RAG
→ if your data is small and questions are simple
•Hybrid + reranker RAG
→ if accuracy matters
•Multi-step agentic RAG
→ if questions need reasoning over several documents
•Structured RAG
→ if data → tables or APIs
•Graph RAG
→ if relationships are important
RAG Strategies Applications
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:85 -->
## Slide 85: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Measuring RAG Quality — RAGAS Evaluation Framework
RAGAS Core Metrics
Faithfulness
91%
Claims in answer supported by context
Answer Relevancy
87%
Answer pertinence to query
Context Recall
83%
Ground truth coverage by chunks
Context Precision
78%
Signal-to-noise in retrieved context
Answer Correctness
74%
End-to-end factual correctness
Evaluation Pipeline
01
Build Golden Dataset
50–500 curated Q&A pairs with ground truth
02
Automated LLM-as-Judge
GPT-4 scores faithfulness & relevance at scale
03
A/B Retrieval Tests
Compare chunk size, K, reranker, embedding model
04
Continuous Monitoring
Drift detection, latency SLAs, hallucination alerts
05
Human Review Loop
Sample 5% weekly for quality audit & edge-cases
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:86 -->
## Slide 86: BITS Pilani, Pilani Campus

A field of Natural Language Processing (NLP) focused on building systems
that can automatically answer questions posed by humans in natural
language.
The Goal: Move beyond simple keyword search to provide a direct, accurate,
and concise answer to a user's query.
–QA: You ask "what temperature to bake
bread," and it answers, "350°F (175°C)."
What is Question Answering
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:87 -->
## Slide 87: BITS Pilani, Pilani Campus

Customer Support: Instantly answer 80% of repetitive customer questions
24/7.
Enterprise Knowledge: Allow employees to "ask questions" of your company's
internal documents (HR policies, technical manuals, sales data).
Data Analysis: Enable executives to ask, "What was our top-selling product in
Q3?" and get a direct answer, not a complex dashboard.
User Experience: Powers the voice assistants and search engines we use
every day (Siri, Alexa, Google).
Why is QA So Important?
(The Business Value)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:88 -->
## Slide 88: BITS Pilani, Pilani Campus

Feature
Question Answering (QA)
Conversational AI
Core Goal
1. Answer a single question.
1. Hold a multi-turn dialogue.
Scope
2. Transactional (one-shot).
2. Relational and Goal-Oriented.
Context
3. Stateless (forgets immediately).
3. Stateful (must remember
conversation history).
Example
You: "What is the capital of
France?"
Bot: "Paris."
You: "I need to book a flight."
Bot: "Sure, where are you flying to?"
You: "Paris."
Bot: "Great. When do you want to leave
for Paris?"
QA versus Conversational AI
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:89 -->
## Slide 89: BITS Pilani, Pilani Campus

Conversational AI can absolutely perform QA, but you should only use it
when the QA task is complex enough to benefit from:
•reasoning
•multi-turn context
•unstructured text understanding
•flexibility
For simple, repetitive questions, conversational AI is overkill—a simple QA
system is cheaper, faster, safer.
When should we use conversational AI
for QA
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:90 -->
## Slide 90: BITS Pilani, Pilani Campus

1. Questions are predictable or repetitive
Example: “What are your store hours?”, “What is the refund policy?”
2. Answers must be fixed and controlled
Example: Banking compliance messages, Medical safety instructions
3. You need very fast responses with low cost
Example: An FAQ chatbot handling thousands of queries per minute
4. High accuracy is required and hallucinations are risky
Example: Legal policies, insurance rules, company procedures
5. Single-turn interactions (no context needed)
Example: “What is the capital of Japan?”
6. Information is pulled directly from a database or documents
Example: “Show me my order status.”, “What is CPU usage right now?”
QA Real world applications
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:91 -->
## Slide 91: BITS Pilani, Pilani Campus

1. Multi-turn conversations
Example: User: “Book a flight.”
Bot: “Where to?”
User: “London.”
2. Questions require reasoning or explanation
Example: “Explain how transformers differ from SSMs.”, “Summarize this report.”
3. The question depends on previous context
Example: User: “Who is ?”, “How old is he?”
4. Handling unclear or ambiguous questions
Example: “Tell me about delivery charges.” (Bot: “Domestic or international?”)
5. Working with unstructured documents (PDFs, long texts)
Example: “What are the main points of this 30-page contract?”
6. Conversational tasks beyond QA
Example: recommending products, tutoring, guiding, troubleshooting.
Conversational AI Real world
applications
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:92 -->
## Slide 92: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Types of Questions
• Factoid questions
• Who wrote “The Universal Declaration of Human Rights”?
• How many calories are there in two slices of apple pie?
• What is the average age of the onset of autism?
• Where is Apple Computer based?
• Complex (narrative) questions:
• In children with an acute febrile illness, what is the
eﬃcacy of acetaminophen in reducing fever?
• What do scholars think about Jeﬀerson’s position on
dealing with pirates?
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:93 -->
## Slide 93: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Commercial systems:  mainly factoid
questions
Where is the Louvre Museum located?
In Paris, France
What’s the abbreviation for limited
partnership?
L.P.
What are the names of Odin’s ravens?
Huginn and Muninn
What currency is used in China?
The yuan
What kind of nuts are used in marzipan?
almonds
What instrument does Max Roach play?
drums
What is the telephone number for Stanford
University?
650-‐723-‐2300
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:94 -->
## Slide 94: BITS Pilani, Pilani Campus

Evolution Path:
IR-based → Knowledge-based → Hybrid (IR + Knowledge) → Deep Learning →
Transformers → RAG
IR- based:
•Approach: Retrieve relevant documents/passages from large text collections.
•Techniques: Keyword matching, TF-IDF, BM25.
•Examples: Early QA in search engines (AskJeeves, early Google).
•Limitations: No true understanding; returns documents, not direct answers.
Journey of QA Systems
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:95 -->
## Slide 95: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

IR-‐based FactoidQA
Document Document
Docume
Donctume
Donctume
Donctume
nt
Question
Processing
Passage
Retrieval
Query
Formulation
Answer Type
Detection
Question
Passage
Retrieval
Document
Retrieval
Answer
Processing
Answer
passages
Indexing
Relevant
Docs
DocumenDt ocumeDntocument
Document
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:96 -->
## Slide 96: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

IR-‐based FactoidQA
• QUESTION PROCESSING
• Detect question type, answer type, focus, relations
• Formulate queries to send to a search engine
• PASSAGE RETRIEVAL
• Retrieve ranked documents
• Break into suitable passages and rerank
• ANSWER PROCESSING
• Extract candidate answers
• Rank candidates
• using evidence from the text and external sources
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:97 -->
## Slide 97: BITS Pilani, Pilani Campus

IR systems retrieve relevant documents from a large corpus based on a query, using keyword matching, TF-IDF, BM25, or
semantic search.
How It Works
1
Query is parsed and preprocessed
2
Index is searched (inverted index / embeddings)
3
Documents ranked by relevance score (BM25, cosine
sim)
4
Top-k documents returned as answers
Tech Stack
▸ Elasticsearch / OpenSearch
▸ Apache Solr
▸ BM25 (rank_bm25 Python)
▸ FAISS / Annoy (vector search)
▸ Lucene, Whoosh
Real-World Use Cases
Google/Bing web search
Legal document retrieval
Healthcare literature search (PubMed)
Information Retrieval
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:98 -->
## Slide 98: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Knowledge-‐based approaches (Siri)
• Build a semantic representation of the query
• Times, dates, locations, entities, numeric quantities
• Map from this semantics to query structured data or resources
• Geospatial databases
• Ontologies (Wikipedia infoboxes, dbPedia, WordNet, Yago)
• Restaurant review sources and reservation services
• Scientiﬁc databases
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:99 -->
## Slide 99: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Hybrid approaches (IBM Watson)
• Build a shallow semantic representation of the query
• Generate answer candidates using IR methods
• Augmented with ontologies and semi-‐structured data
• Score each candidate using richer knowledge sources
• Geospatial databases
• Temporal reasoning
• Taxonomical classiﬁcation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:100 -->
## Slide 100: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

IBM Watson QA
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:101 -->
## Slide 101: BITS Pilani, Pilani Campus

Deep Learning approach - QA
•Neural QA:
CNNs, RNNs, and attention mechanisms learn
semantic matching.
•Transformers (BERT, RoBERTa):
Contextual embeddings enable Extractive QA
— selecting answer spans from text.
•Example: SQuAD dataset benchmarks
Generative QA: Models like GPT, T5 generate
free-form answers.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:102 -->
## Slide 102: BITS Pilani, Pilani Campus

How it Works: The model is given a Question and a Context (a piece of text). It then
"highlights" the span of text that contains the answer.
Analogy: A digital highlighter.
Example:
Context: "The Eiffel Tower was completed in 1889 and is
located in Paris, France."
Question: "Where is the Eiffel Tower located?"
Answer: "Paris, France"
Pros: High accuracy, factually grounded, low risk of "hallucination."
Cons: Only works if the answer is explicitly in the text. Can't synthesize info.
Extractive QA
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:103 -->
## Slide 103: BITS Pilani, Pilani Campus

QA using Deep Learning
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:104 -->
## Slide 104: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

QA training datasets
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:105 -->
## Slide 105: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

QA training datasets
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:106 -->
## Slide 106: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

QA using Deep Learning
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:107 -->
## Slide 107: BITS Pilani, Pilani Campus

• Transfer learning is the application of knowledge learned while solve one
problem on other similar problems.
• Latest deep learning based word embedding's such as Bidirectional Encoder
Representation from Transformers (BERT) enable pre-trained Question
Answer models trained on corpus from one domain to easily answer
questions from another domain.
• This makes is easy to introduce support for Question Answering in newer
applications using pre-trained models.
QA in Deep Learning
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:108 -->
## Slide 108: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Word embedding of Question
(Use RNN in both
directions - BiLSTM )
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:109 -->
## Slide 109: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Word embedding of passage
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:110 -->
## Slide 110: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Deep Learning architecture for QA
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:111 -->
## Slide 111: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Deep Learning architecture for QA
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:112 -->
## Slide 112: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Deep Learning architecture for QA
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:113 -->
## Slide 113: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Open Domain QA
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:114 -->
## Slide 114: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

T5 LLM for QA
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:115 -->
## Slide 115: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

T5 model Architecture
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:116 -->
## Slide 116: BITS Pilani, Pilani Campus

Challenges of Deep learning approaches
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:117 -->
## Slide 117: BITS Pilani, Pilani Campus

• Incapable of answering questions that require reasoning.
• Deep learning based models for Question Answering take the input passage
and questions and output the start and end position in the passage that
contains the answer.
• Consequently they can not answer questions whose answer is spread
across the document.
• Can not answer questions that have multiple sub questions whose answers
are spread across the document.
Challenges of Deep learning approaches
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:118 -->
## Slide 118: BITS Pilani, Pilani Campus

• Generative QA: Generates a new answer from
scratch.
• Retrieval-Augmented Generation (RAG): The
modern hybrid that gets the best of both worlds.
QA Modern Approaches
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:119 -->
## Slide 119: BITS Pilani, Pilani Campus

How it Works: The model (a Large Language Model like GPT-4) uses its vast,
pre-trained knowledge to generate a new, human-like answer.
Analogy: A subject-matter expert answering from memory.
Example:
–
Question: "Why is the Eiffel Tower significant?"
–
Answer: "The Eiffel Tower is significant because it was an architectural marvel for its time and has become an
iconic symbol of Paris and French culture."
Pros: Very flexible, can answer "why" and "how" questions, highly
conversational.
Cons: "Hallucinations" (making up facts) and stale data (its knowledge is
frozen in time).
Generative QA
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:120 -->
## Slide 120: BITS Pilani, Pilani Campus

LLMs generate free-form natural language answers using parametric knowledge learned during training — no
external retrieval required at inference time.
Key Techniques
Prompt Engineering
Zero-shot, few-shot, CoT prompting
Fine-tuning
Task-specific SFT on QA datasets (SQuAD, TriviaQA)
Instruction Tuning
RLHF / DPO alignment for factual responses
In-Context Learning
Provide examples in the prompt context window
Tech Stack
▸ OpenAI GPT-4 / GPT-4o
▸ Google Gemini 1.5 Pro
▸ Anthropic Claude 3.5 / 3.7
▸ Meta LLaMA 3.x (open-source)
▸ Mistral / Mixtral
▸ Hugging Face Transformers
Real-World Use Cases
ChatGPT Q&A / customer support
Code assistant (GitHub Copilot)
Generative AI for Question Answering
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:121 -->
## Slide 121: BITS Pilani, Pilani Campus

You can't trust a standard Generative LLM with your private company data.
–
It's a "Black Box": You don't know why it gave an answer (no citations).
–
It's Stale: It has no idea your new product (Project X) launched last week.
–
It's Insecure: It wasn't trained on your private documents.
This leads to the most important approach used in business today...
The Big Problem: Hallucinations & Stale
Data
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:122 -->
## Slide 122: BITS Pilani, Pilani Campus

• Modern large language models (LLMs) — like ChatGPT, Gemini, or Claude
— use retrieval-based methods behind the scenes.
• Instead of generating answers purely from memory, they:
• Retrieve relevant text chunks from a large document database (IR stage).
• Generate the final answer using a language model conditioned on those
documents.
• This is called Retrieval-Augmented Generation (RAG) or retrieval-
augmented QA.
Retrieval Based Methods
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:123 -->
## Slide 123: BITS Pilani, Pilani Campus

• Example:
• User: “Who discovered penicillin?”
• System: retrieves passages mentioning “Alexander Fleming” → summarizes
→
Answer: “Penicillin was discovered by Alexander Fleming in 1928.”
• So — modern IR-based QA = search + LLM reasoning.
Retrieval Based Methods
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:124 -->
## Slide 124: BITS Pilani, Pilani Campus

The "Best of Both Worlds" Solution.
• RAG combines a Retriever (like a search engine) with a Generator (an
LLM).
• Analogy: An "open-book" exam. The LLM doesn't answer from memory. It is
given the relevant documents (the "book") and told, "Use only these
documents to answer the question."
• This solves the hallucination and stale data problem.
Retrieval-Augmented Generation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:125 -->
## Slide 125: BITS Pilani, Pilani Campus

• Query: User asks, "What is our company's WFH policy?"
• Retrieve: The system first searches a private database (a Vector Database)
of all company HR documents. It finds the 3 most relevant docs.
• Augment: The system builds a new prompt:
–
"User Question: What is our WFH policy?"
–
"Context: [Here is the text of the 'Work-From-Home Policy' doc...]"
• Generate: This prompt is fed to the LLM. The LLM then generates an
answer based only on the provided context.
–
Answer: "Our WFH policy allows employees to work from home 2 days per week..."
RAG Pipeline
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:126 -->
## Slide 126: BITS Pilani, Pilani Campus

You can't find "semantically similar" documents in a
traditional SQL database.
Vector Datastore are purpose-built to store and query
these "embedding" vectors at massive scale.
How it works: It finds documents that are conceptually
related to the query, not just ones that share keywords.
Query: "rules for leave"
Finds: "policy for taking time off"
Examples: Pinecone, ChromaDB, FAISS, Weaviate, Milvus
Vector Datastore
•.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:127 -->
## Slide 127: BITS Pilani, Pilani Campus

These frameworks manage the entire RAG pipeline (Query -> Retrieve -> Augment ->
Generate). They are the "plumbing" that connects everything.
LangChain: The most popular and comprehensive library. A "Swiss Army Knife" for
building complex LLM applications (agents, chains).
LlamaIndex: A simpler, data-focused framework that excels at one thing: building
powerful RAG pipelines. It's built for "ingesting, indexing, and querying" your data.
RAG Orchestration
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:128 -->
## Slide 128: BITS Pilani, Pilani Campus

RAG combines retrieval of relevant documents with generative LLMs — grounding answers in external, up-to-
date knowledge to reduce hallucinations.
RAG Pipeline
User
Query
Embed
Query
Vector
Search
Retrieve
Docs
Augment
Prompt
LLM
Answer
Tech Stack
Orchestration: LangChain, LlamaIndex, Haystack
Vector DBs: Pinecone, Weaviate, Qdrant, Chroma, pgvector
Embeddings: OpenAI text-embedding-3, Sentence-Transformers
LLMs: GPT-4o, Claude 3.5, Gemini 1.5
Reranking: Cohere Rerank, Cross-Encoder (SBERT)
RAG Variants
▸ Naive RAG — basic retrieve + generate
▸ Advanced RAG — re-ranking, HyDE, query expansion
▸ Modular RAG — routing, fusion, iterative
Real-World Use Cases
Enterprise knowledge bases (Confluence, SharePoint)
Legal & financial document QA
Customer support with product docs
RAG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:129 -->
## Slide 129: BITS Pilani, Pilani Campus

Feature
Extractive QA
Generative QA (LLM)
RAG
Answer Source
Exact text span
Model's internal memory
External, current documents
Hallucination Risk
Very Low
High
Low (mitigated)
Data Freshness
Depends on context
Stale (frozen in time)
Real-time (just update docs)
Citations?
Yes (the source doc)
No
Yes (can cite sources)
Best For
Fact-checking
Creative chat
Enterprise QA, Chatbots
Comparison of QA approaches
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:130 -->
## Slide 130: BITS Pilani, Pilani Campus

Case Study: "AskHR"
- An Internal Enterprise Chatbot
•
Company: A 10,000-person global tech firm.
•
The Problem: The HR department is overwhelmed with thousands of repetitive
employee questions every month:
o
"How much PTO do I have?"
o
"What's the policy for travel expenses?"
o
"Where do I find my tax forms?"
•
These answers exist but are buried in a 500-page PDF on an internal site
•
Goal: Build a 24/7 chatbot that can answer 90% of HR questions instantly and
accurately, citing its sources.
•
The Choice: RAG
•
Why not Generative? A base LLM (like ChatGPT) knows nothing about the
company's specific policies and would make up answers (hallucinate).
•
Why not Extractive? The policies are complex and require synthesis, not just
"highlighting" a single sentence
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:131 -->
## Slide 131: BITS Pilani, Pilani Campus

Data Ingestion (Offline):
–
All 200+ HR documents (PDFs, Word docs, site pages) are chunked.
–
An Embedding Model converts these chunks into vectors.
–
All vectors are loaded into a Vector Database (Pinecone).
QA Application (Real-time):
–
An employee asks, "Can I use my corporate card for conference tickets?"
–
LangChain (the "glue") takes the query.
–
It queries Pinecone to find the top 3 relevant doc chunks (e.g., the "Travel Policy" and "Corporate Card" docs).
–
It passes the query + chunks to the LLM (Claude 3).
The LLM generates the answer: "Yes, you can use your corporate card for
conference tickets, but you must get manager approval first (as per the
Travel Policy, pg. 4)."
Techstack for AskHR
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:132 -->
## Slide 132: BITS Pilani, Pilani Campus

Agentic AI uses LLMs as reasoning engines that autonomously plan, use tools (search, code execution, APIs),
and iteratively refine answers for complex multi-step queries.
Agentic Loop (ReAct Pattern)
Observe
Think
Act (Tool)
Observe
Answer
Key Capabilities
Multi-step reasoning: Breaks complex questions into
sub-tasks
Tool use: Web search, code execution, DB queries, APIs
Memory: Short-term (context) + long-term (vector store)
Planning: Task decomposition (ToT, LATS, Plan-and-
Execute)
Tech Stack
▸ LangChain Agents / LangGraph
▸ AutoGen (Microsoft)
▸ CrewAI
▸ OpenAI Function Calling / Assistants API
▸ Semantic Kernel (Microsoft)
▸ smolagents (Hugging Face)
Real-World Use Cases
• Research assistant (Deep Research)
• Software dev agent (Devin, Claude Code)
• Financial analysis agents
Agentic AI for Question Answering
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:133 -->
## Slide 133: BITS Pilani, Pilani Campus

Dimension
IR
Generative AI
RAG
Agentic AI
Answer Type
Document
snippet
Free-form text
Grounded text
Multi-step answer
Knowledge
Source
External corpus
Parametric
(trained)
External + LLM
Tools + LLM +
Memory
Hallucination
Risk
Low
High
Medium-Low
Medium
Latency
Very low
Low
Medium
High
Accuracy
(complex Qs)
Low
Medium
High
Very High
Requires
Internet?
No
No
Optional
Often Yes
Cost
Low
Medium
Medium-High
High
Comparison of approaches
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:134 -->
## Slide 134: BITS Pilani, Pilani Campus

Evaluation Measures
Metrics are categorized by what they measure in QA systems:
Retrieval Metrics
• Precision@k
• Recall@k
• MRR (Mean Reciprocal Rank)
• MAP (Mean Avg. Precision)
• nDCG
Answer Quality Metrics
• Exact Match (EM)
• F1 Score
• ROUGE-L
• BLEU
• BERTScore
LLM-based Metrics
• Faithfulness
• Answer Relevance
• Context Precision
• Context Recall
• Hallucination Rate
End-to-End Metrics
• Human Eval (Likert)
• Correctness
• Groundedness
• Completeness
• Conciseness
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:135 -->
## Slide 135: BITS Pilani, Pilani Campus

Precision, Recall & F1 Score
Precision@k
How many of the top-k retrieved results are relevant?
Formula:  Precision@k = (# Relevant docs in top-k) / k
Ex: Top-5 results: 3 relevant → Precision@5 = 3/5 = 0.60
Recall@k
What fraction of all relevant docs were found in top-k?
Formula:  Recall@k = (# Relevant docs in top-k) / (Total relevant docs)
Ex: Top-5 results: 3 relevant, total relevant = 8 → Recall@5 = 3/8 = 0.375
F1 Score
Harmonic mean of Precision and Recall; balances both.
Formula:  F1 = 2 × (Precision × Recall) / (Precision + Recall)
Ex: Precision=0.60, Recall=0.375 → F1 = 2×(0.60×0.375)/(0.60+0.375) = 0.46
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:136 -->
## Slide 136: BITS Pilani, Pilani Campus

MRR, MAP & nDCG
MRR — Mean Reciprocal Rank
Average of reciprocal ranks of the first relevant document per query.
Formula:  MRR = (1/|Q|) × Σ (1 / rank_i)
Ex: Query 1: first relevant at rank 2 → 1/2; Query 2: rank 1 → 1/1
MRR = (0.5 + 1.0) / 2 = 0.75
MAP — Mean Average Precision
Mean of Average Precision across all queries; penalizes irrelevant results.
Formula:  MAP = (1/|Q|) × Σ AveP(q)  where AveP = Σ (P@k)/ R
Ex: Relevant at ranks 1,3,5 (R=3): AveP = (1/1 + 2/3 + 3/5) / 3 = 0.756
nDCG — Normalized Discounted Cumulative Gain
Considers graded relevance; discounts gains for lower-ranked results. Normalized to [0,1].
Formula:  nDCG@k = DCG@k / IDCG@k   where DCG@k = Σ relᵢ / log₂(i+1)
Ex: Gains [3,2,0,1]: DCG = 3/1 + 2/1.58 + 0 + 1/2.32 = 4.695; nDCG = 4.695 / IDCG
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:137 -->
## Slide 137: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

44
Common Evaluation Metrics
1. Accuracy (does answer match gold-‐labeled answer?)
2. Mean Reciprocal Rank
• For each query return a ranked list of M candidate answers.
• Query score is 1/Rank of the ﬁrst correct answer
• If ﬁrst answer is correct: 1
• else if second answer is correct: ½
• else if third answer is correct: ⅓, etc.
• Score is 0 if none of the M answers are correct
• Take the mean over all N queries
1
i
MRR = i=1
N
rank
N
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:138 -->
## Slide 138: BITS Pilani, Pilani Campus

Exact Match, ROUGE-L & BERTScore
Exact Match (EM)
Binary — 1 only if predicted answer exactly matches the ground truth (after normalization).
Formula:  EM = 1 if normalize(pred) == normalize(gold)  else 0
Ex: Gold: 'Albert Einstein'  Pred: 'albert einstein' → EM = 1 (after lowercasing)
ROUGE-L (Recall-Oriented Understudy for Gisting Evaluation)
Based on Longest Common Subsequence (LCS); captures sentence-level structure similarity.
Formula:  ROUGE-L = F₁(LCS)  =  2 × P_lcs × R_lcs / (P_lcs + R_lcs)
Ex: Ref: 'cat sat on mat' | Pred: 'cat on mat' → LCS=3, R=3/4=0.75, P=3/3=1.0 → ROUGE-L=0.857
BERTScore
Uses contextual BERT embeddings. Computes cosine similarity between tokens for semantic match.
Formula:  BERTScore F₁ = 2 × Precision_BERT × Recall_BERT / (P + R)
Ex: Ref: 'He was the German physicist'  Pred: 'German scientist' → BERTScore ≈ 0.92 (semantic match)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:139 -->
## Slide 139: BITS Pilani, Pilani Campus

RAGAS & LLM-as-Judge Metrics
RAGAS (Retrieval Augmented Generation Assessment) provides automated, reference-free evaluation for RAG pipelines
using an LLM-as-Judge.
Faithfulness
Measures whether answer is grounded in retrieved context (no
hallucination).
= Claims supported by context / Total claims in answer
Ex: Answer has 5 claims, 4 supported by context → Faithfulness =
0.80
Answer Relevance
Generates questions from the answer, checks if they match the
original query.
= avg cosine_sim(generated_questions, original_question)
Ex: High score means the answer actually addresses the question
asked.
Context Precision
Checks if the retriever fetched only relevant documents (precision of
retrieval).
= Relevant chunks in context / Total chunks retrieved
Ex: 3 of 5 retrieved chunks are relevant → Context Precision = 0.60
Context Recall
Measures if the context contains enough info to answer the
question fully.
= Claims in ground truth supported by context / Total GT
claims
Ex: Ground truth has 4 claims, 3 found in context → Context Recall =
0.75
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:140 -->
## Slide 140: BITS Pilani, Pilani Campus

Conversational AI Approaches and real
world applications
Approach
Short Summary
Real-World Applications
Rule-Based
Fixed rules, decision trees,
predictable responses
• IVR phone menus • Banking/telecom
FAQ bots • HR onboarding flows • Simple
customer support chat
IR-Based
Retrieves best match from a
knowledge base using keywords or
vector search
• Enterprise FAQ search • E-commerce
support • Airline & telecom chatbots •
Government info portals
Deep Learning (Pre-LLM)
Seq2Seq / early Transformer
models that generate basic
responses
• Smart reply suggestions • Domain-
specific assistants • Simple virtual
assistants
LLM-Based
Large pretrained models with
reasoning, context understanding,
and generative ability
• Advanced chatbots • Coding assistants •
Legal/medical Q&A (supervised) •
Enterprise RAG systems
Agentic AI
LLM + tools + memory →
autonomous task execution and
multi-step planning
• Travel booking agents • Financial
analysis bots • Customer service copilots
• DevOps/coding agents • Workflow
automation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:141 -->
## Slide 141: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Aspect
Question Answering (QA) Conversational AI
Definition
A system that answers
specific user questions.
A system that engages in a
multi-turn dialogue with
users.
Scope
Narrow: Answering
questions (often factual).
Broad: Dialogue, intent
detection, emotion,
context, etc.
Example Task
“What is the capital of
France?” → “Paris”
“I’m planning a trip.” →
“Great! Where are you
going?”
QA versus conversational AI
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:142 -->
## Slide 142: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Context and Conversation in Virtual
Assistants like Siri
• Coreference helps resolve ambiguities
U: “Book a table at Il Fornaio at 7:00 with my mom”
U: “Also send her an email reminder”
• Clariﬁcation questions:
U: “Chicago pizza”
S: “Did you mean pizza restaurants in Chicago
or Chicago-‐style pizza?”
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:143 -->
## Slide 143: BITS Pilani, Pilani Campus

Turns
–
dialogue is a sequence of turns
–
C1: I need to travel in May.
A1: And, what day in May did you want to travel?
C2: OK uh I need to be there for a meeting that’s from the 12th to the 15th.
A2: And you’re flying into what city? C3: Seattle.
Speech Acts of Dialog Acts:
–
Constatives: answering, claiming, confirming, denying, disagreeing, stating)
–
Directives: to do something (advising, asking, forbidding, inviting, ordering, requesting)
–
Commissives: committing the speaker to some future course of action (promising, planning, vowing, betting,
opposing)
–
Acknowledgments: apologizing, greeting, thanking, accepting an acknowledgment
Conversation Characteristics
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:144 -->
## Slide 144: BITS Pilani, Pilani Campus

Grounding:
–
acknowledging that the hearer has understood the speaker
Dialog Structure:
–
QUESTIONS set up an expectation for an ANSWER. PROPOSALS are followed by ACCEPTANCE (or
REJECTION). COMPLIMENTS (“Nice jacket!”) often give rise to adjacency pair DOWNPLAYERS (“Oh, this old
thing?”). These pairs, called adjacency pairs are composed of a first pair part and a second pair part
Clarification/correction question
–
Which can form a sub dialogue between a REQUEST and a RESPONSE
–
Ex: User: What do you have going to UNKNOWN WORD on the 5th?
System: Let’s see, going where on the 5th?
Inference:
–A1: And, what day in May did you want to travel? C2: OK uh I need to be there for a meeting that’s from the
12th to the 15th. Notice that the client does not in fact answer the agent’s question. The client merely mentions a
meeting at a certain time
Challenges of Dialog Systems
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:145 -->
## Slide 145: BITS Pilani, Pilani Campus

ELIZA (1960s): pattern matching.
1990s–2000s: statistical dialogue models.
2010s: deep learning & seq2seq.
2020+: transformers & LLMs, Agentic AI
Conversational AI journey
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:146 -->
## Slide 146: BITS Pilani, Pilani Campus

❑Rule-based
–
Pattern-action rules (Eliza)
❑Corpus-based
–
Information Retrieval
–
Neural network encoder-decoder
–
Transformers and LLM
–
Agentic AI
Architectures
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:147 -->
## Slide 147: BITS Pilani, Pilani Campus

Dialog in Green are by Eliza system.
Men are all alike.
IN WHAT WAY
They're always bugging us about something or other.
CAN YOU THINK OF A SPECIFIC EXAMPLE
Well, my boyfriend made me come here.
YOUR BOYFRIEND MADE YOU COME HERE
He says I'm depressed much of the time.
I AM SORRY TO HEAR YOU ARE DEPRESSED
...
WHO ELSE IN YOUR FAMILY TAKES CARE 0F YOU?
My father
YOUR FATHER
Eliza: Weizenbaum (1966)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:148 -->
## Slide 148: BITS Pilani, Pilani Campus

• Chatbot for delivering Cognitive Behavior Therapy via brief daily
conversations
–
Little decision tree of language and menu responses
"What's going on in your world right now?"
"How are you feeling?"
In response to endorsed loneliness:
"I'm so sorry you're feeling lonely. I guess we all feel a little lonely sometimes"
• In a 2-week experiment seemed to reduce depression, but not anxiety
Woebot
Fitzpatrick, Darcy, Vierhile, 2017. Delivering Cognitive Behavior Therapy to Young Adults
with Symptoms of Depression and Anxiety Using a Fully Automated Conversational Agent
(Woebot): A Randomized Controlled Trial.  JMIR Ment Health 4:2.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:149 -->
## Slide 149: BITS Pilani, Pilani Campus

• Idea: Mine conversations of human chats
or human-machine chats
– Microblogs:   Twitter or Weibo
– Movie dialogs
•
Cleverbot (Carpenter 2017
http://www.cleverbot.com)
IR-based chatbots
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:150 -->
## Slide 150: BITS Pilani, Pilani Campus

User:
Do you like Doctor Who?
Cleverbot:
Yes, so funny
User:
What's your favorite show?
Cleverbot:
I don't have one
User:
What's your name?
Cleverbot:
Jason I already told you.
User:
No your real name.
Cleverbot:
Stephanie IS my real name.
User:
I thought it was Jason?
Cleverbot:
How did you come to that conclusion.
User:
Because you said so.
Cleverbot:
I have to do my homework.
A Cleverbot conversation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:151 -->
## Slide 151: BITS Pilani, Pilani Campus

1.
Return the response to the most similar turn
–
Take user's turn (q) and find a (tf-idf) similar turn t in the corpus C
q = "do you like Doctor Who"
t' = "do you like Doctor Strangelove"
–
Grab whatever the response was to t.
2.
Return the most similar turn
Two IR-based chatbot architectures
Do you like Doctor Strangelove
Yes, so funny
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:152 -->
## Slide 152: BITS Pilani, Pilani Campus

•
Also fine to use other features like user
features, or prior turns
• Or non-dialogue text
–COBOT chatbot (Isbell et al., 2000)
•sentences from the Unabomber Manifesto by
Theodore Kaczynski, articles on alien abduction,
the scripts of “The Big Lebowski” and “Planet of
the Apes”.
–Wikipedia text
IR-based models of chatbots
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:153 -->
## Slide 153: IR based Chatbot Demo

• Web scraping using Python
• Retrieve Web page on Chatbots
• Bot answers questions related to the Web page content.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:154 -->
## Slide 154: BITS Pilani, Pilani Campus

Components of
Conversational AI systems
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:155 -->
## Slide 155: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Building blocks of systems that understand and generate natural language
Natural Language Understanding (NLU)
Intent classification & slot filling
Named Entity Recognition (NER)
Semantic parsing
Coreference resolution
Sentiment & tone detection
Dialogue Management
Conversation state tracking
Rule-based & neural policy
Context window management
Multi-turn coherence
Clarification strategies
Natural Language Generation (NLG)
Template-based generation
Neural text generation
Persona & tone consistency
Fluency & coherence scoring
Multi-modal output support
Hybrid Approach: Combines rule-based precision with neural flexibility for robust, enterprise-ready conversational systems
Components of
Conversational AI systems
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:156 -->
## Slide 156: BITS Pilani, Pilani Campus

Approach
NLU (Understand
Intent + Extract
Slots)
NLG (Generate
Responses)
Dialog
Management
(Planning Flow)
Example
Applications
Rule-Based (Finite
State / Pattern
Matching)
Manual rules,
pattern matching
(if–else, regex). No
learning.
Template-based
responses; no
variation;
deterministic.
Hard-coded
flowcharts; state
machines; rigid
paths.
IVR systems, early
chatbots (ELIZA),
FAQ bots, customer
service scripts.
Statistical NLP (Pre-
DL, ML Models)
Machine learning
classifiers (SVM,
CRF, HMM) for
intent & slot
tagging; requires
labelled data.
Template-based
with statistical
ranking. Limited
generation.
Probabilistic dialog
policies (POMDPs).
Early Dialogflow,
IBM Watson,
telecom/banking
bot NLU engines.
Deep Learning
(RNNs, LSTMs,
Seq2Seq)
Neural intent
classifiers; BiLSTM-
CRF slot tagging;
moderate
generalization; still
domain-specific.
Seq2Seq or
encoder–decoder
models; limited
creativity; domain-
tuned.
Policy networks,
trained with
supervised or
reinforcement
learning; still
domain-specific.
Alexa Skills (early
versions), Rasa DL,
Siri NLU pipelines.
Approaches for different components of
conversational AI system
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:157 -->
## Slide 157: BITS Pilani, Pilani Campus

Approach
NLU (Understand
Intent + Extract
Slots)
NLG (Generate
Responses)
Dialog
Management
(Planning Flow)
Example
Applications
LLM-Based
Conversational AI
(GPT, Claude,
Gemini)
Intent + slots
extracted implicitly
using prompts/in-
context learning; no
task-specific
training needed;
works zero-shot.
Free-form, high-
quality generation;
style control; multi-
modal; creative.
LLM predicts next
system actions; can
manage context
dynamically; no
fixed flow.
ChatGPT-style
assistants,
enterprise Q&A,
customer support
bots.
Agentic AI (ReAct,
Tool Use, Function
Calling,
Frameworks)
LLM extracts
intents/slots in
structured format
(JSON, schema) for
tools; works
zero/low-shot;
highly robust.
Multi-step
reasoning, tool-
calling, API
execution, planning.
NLG adapts after
actions.
Autonomous dialog
planning using
reasoning loops
(Thought → Action
→ Observation →
Response);
dynamic workflows;
memory.
AI agents, workflow
automation bots,
enterprise
assistants,
travel/finance/HR
multi-step task
assistants.
Approaches for different components of
conversational AI system
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:158 -->
## Slide 158: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Large Language Models (LLMs) based
Conversational AI
Foundation models powering modern conversational AI
Transformer Architecture
Self-attention mechanism
Multi-head attention
Positional encoding
Feed-forward networks
Layer normalization
Pre-training Strategies
Causal language modeling
Masked LM (BERT-style)
RLHF & DPO alignment
Instruction tuning (SFT)
Constitutional AI (CAI)
Prompt Engineering
Zero-shot & few-shot
Chain-of-Thought (CoT)
Tree-of-Thought (ToT)
ReAct prompting
System / user / assistant roles
Fine-tuning Methods
Full parameter fine-tuning
LoRA & QLoRA (PEFT)
Adapter layers
Supervised Fine-Tuning (SFT)
Direct Preference Optimization
Popular LLMs for Conversational AI
Model
Size
Key Strengths
GPT-4o / GPT-4
~1T (est)
Reasoning, multimodal, instruction following
Claude 3.5 / 4
~100B+
Long context, safety, nuanced dialogue
Gemini Ultra/Pro
~1T (est)
Multimodal, Google ecosystem
LLaMA 3.x
8B–405B
Open-source, fine-tuning friendly, on-prem
Mistral / Mixtral
7B–56B
Efficient MoE, multilingual support
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:159 -->
## Slide 159: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Retrieval-Augmented Generation (RAG)
for Conversational AI
Grounding LLM responses in verified, up-to-date knowledge sources
Documents
& Sources
›
Chunking
& Parsing
›
Embedding
Model
›
Vector
Store
›
Retriever
›
LLM +
Context
Retrieval Strategies
Dense retrieval (bi-encoder)
Sparse retrieval (BM25, TF-IDF)
Hybrid = dense + sparse fusion
Re-ranking with cross-encoders
Contextual compression
Parent-child chunking
Vector Databases
Pinecone — managed, scalable
Weaviate — hybrid search native
Chroma — lightweight, local dev
pgvector — PostgreSQL extension
Qdrant — Rust-based, fast
FAISS — Meta, in-memory
Advanced RAG Patterns
HyDE (hypothetical doc embeddings)
RAPTOR (tree-based recursive)
Self-RAG with reflection tokens
Graph RAG for structured data
Agentic RAG with tool calling
Multi-hop reasoning chains
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:160 -->
## Slide 160: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Agentic AI for Conversational AI Systems
Autonomous AI agents that reason, plan, and act to complete complex goals
Observe
→
Reason
→
Plan
→
Act
→
Evaluate
Tool Use & Function Calling
•
API calls, web search, code execution
•
Calculator, database lookup, file I/O
•
Structured output parsing & validation
•
MCP (Model Context Protocol) integration
Memory Systems
•
Short-term: in-context window
•
Long-term: vector DB memory stores
•
Episodic & semantic memory patterns
•
Session persistence across turns
Multi-Agent Orchestration
•
Supervisor → worker agent hierarchy
•
Parallel task execution & aggregation
•
LangGraph, AutoGen, CrewAI, Swarm
•
Error recovery & retry logic
Planning & Reasoning
•
ReAct: Reasoning + Acting loop
•
Tree-of-Thought deliberate search
•
MCTS-based decision planning
•
Reflection & self-correction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:161 -->
## Slide 161: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Approach
Architecture
Pros
Cons
Best Used For / Applications
1. Rule-Based Decision trees,
flowcharts
- Easy to implement-
Predictable behavior
- Hard-coded- Not
scalable- Poor with
ambiguity
- Simple FAQs- IVR systems-
Basic customer service
2. Slot-Filling
(Modular)
NLU → DM → NLG
- Structured- Good for
well-defined tasks
- Struggles with context-
Needs labeled data
- Food ordering bots- Travel
booking assistants
3. End-to-End
Neural
Seq2Seq / Transformer
- Learns dialogue
patterns- More fluid
conversations
- Requires lots of data-
Poor
control/explainability
- Open-domain chat- Virtual
companions- Dynamic support
4. Retrieval-
Based
Query + Similarity
Match → Predefined
Reply
- Fast- Accurate with
proper data- Grounded
- Limited to existing
replies- Low flexibility
- Customer support- Helpdesk
bots- FAQ assistants
5. LLM-Based
Prompt → Foundation
Model (e.g., GPT)
- Flexible- Handles
multiple tasks- Few-shot
capable
- Costly- May
hallucinate- Lacks
structure
- Virtual agents- General
assistant bots- Support chatbots
6. Hybrid (LLM
+ Rules/APIs)
LLM + Dialogue
Manager + Tools/APIs
- Best of both worlds-
Robust and natural
- Complex to design-
Needs integration effort
- Enterprise assistants-
Multistep workflows- Copilots
Comparison of approaches
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:162 -->
## Slide 162: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Evaluation of Conversational AI Systems
Systematic assessment of accuracy, safety, and user experience
RAG Evaluation (RAGAS)
Faithfulness
Answer Relevancy
Context Precision
Context Recall
LLM Quality Metrics
BLEU / ROUGE scores
BERTScore (semantic sim.)
Perplexity & coherence
Hallucination rate
Conversational Metrics
Turn-level coherence
Task success rate
User satisfaction (CSAT)
Dialogue act accuracy
Evaluation Tools & Frameworks
RAGAS
End-to-end RAG pipeline evaluation with LLM-as-judge scoring
LangSmith
Tracing, debugging and evaluation for LangChain apps
TruLens
Feedback functions and RAG quality scoring (TruEra)
Promptfoo
Automated red-teaming and prompt regression testing
OpenAI Evals
Model-graded evals, classification, string match
Human Eval
Likert-scale ratings, A/B testing, expert annotation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:163 -->
## Slide 163: BITS Pilani, Pilani Campus

• Natural Language Understanding component Evaluation:
1.
Slot Error Rate for a Sentence =
# of inserted/deleted/substituted slots
# of total reference slots for sentence
Slot tagging is most important since it contributes maximum to
quality of Dialog System
2. Intent Accuracy: Correct intent identified
• Dialog Manager Component Evaluation
1.
State tracking Accuracy
2.
End-to-end evaluation (Task Success)
Evaluation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:164 -->
## Slide 164: BITS Pilani, Pilani Campus

Evaluation Metrics
Slot error rate: 1/3
Task success: At end, was the correct meeting
added to the calendar?
“Make an appointment with Chris at 10:30 in Gates 104”
Slot
Filler
PERSON
Chris
TIME
11:30 a.m.
ROOM
Gates 104
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:165 -->
## Slide 165: BITS Pilani, Pilani Campus

1. Study the user and task
2. Iteratively test the design on users
Dialog System Design:
User-centered Design
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:166 -->
## Slide 166: BITS Pilani, Pilani Campus

• Machine learning systems replicate biases that occurred in the training data.
• Microsoft's Tay chatbot
–
Went live on Twitter in 2016
–
Taken offline 16 hours later
• In that time it had started posting racial slurs, conspiracy
theories, and personal attacks
– Learned from user interactions (Neff and Nagy 2016)
Ethical Issues in Dialog System Design
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:167 -->
## Slide 167: BITS Pilani, Pilani Campus

• Machine learning systems replicate biases that occurred in the training data.
• Dialog datasets
–
Henderson et al. (2017) examined standard datasets (Twitter, Reddit, movie dialogs)
–
Found examples of hate speech, offensive language, and bias
• Both in the original training data, and in the output of chatbots trained on the data.
• Fairness in Machine Learning
• Dialog agents overwhelmingly given female names, perpetuating female
servant stereotype(Paolino, 2017).
Ethical Issues in Dialog System Design
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:168 -->
## Slide 168: BITS Pilani, Pilani Campus

• Remember this was noticed in the days of Weizenbaum
• Agents may record sensitive data
–
(e.g. “Computer, turn on the lights [answers the phone –Hi, yes, my password is...”],
• Which may then be used to train a seq2seq conversational model.
Ethical Issues in Dialog System
Design: Privacy
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:169 -->
## Slide 169: Motivation For Sentiment Analysis

What others think has always been an important piece of information
“Which car should I buy?”
“Which schools should I
apply to?”
“Which Professor to work for?”
“Whom should I vote for?”
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:170 -->
## Slide 170: Facts and Opinions

Two main types of information on the Web.
• Facts(Objective) and Opinions(Subjective)
Fact : Thursday is a day.
Opinion : Thursday was a fun day.
Fact : iPhone is an Apple product.
Opinion : iPhone is good.
• Google searches for facts (currently)
• Facts can be expressed with topic keywords
• Google does not search for opinions
• Opinions are hard to express with keywords
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:171 -->
## Slide 171: Types of Sentiment Analysis

Positive ,Neutral ,
Negative
“This battery of camera is too
short”
intention to
sell,
intention to
complain or
intention to
purchase
etc
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:172 -->
## Slide 172: What is Sentiment Analysis?

Sentiment Analysis (Opinion Mining) is the computational process of identifying and extracting subjective
information from text — determining whether the expressed opinion is Positive, Negative, or Neutral.
Document Level
Classifies overall sentiment of an
entire document or review
Sentence Level
Classifies sentiment of individual
sentences within text
Aspect Level
Identifies sentiment towards
specific entities or attributes
Example:
"The camera quality is amazing but the battery life is terrible."  → Aspect-level: [camera: Positive] [battery:
Negative]
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:173 -->
## Slide 173: Different terms for sentiment analysis

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:174 -->
## Slide 174: Sentiment Analysis Approaches

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:175 -->
## Slide 175: Sentiment use cases and approaches

Industry
Sentiment Use Case
Preferred Approach
E-commerce
Review analysis, product
ranking
Rule-based / ML/ Transformer /
ABSA
Finance
Market mood detection
from news & tweets
Transformer models
Healthcare
Patient feedback mining
Rule-based + ML / Transformer
Politics
Public opinion analysis
Deep Learning / Transformer
Customer Support
Ticket prioritization by
sentiment
Rule-based + ML / LLM-based
Media &
Entertainment
Social media buzz tracking Rule-based + Transformer
hybrid
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:176 -->
## Slide 176: Rule (Lexicon) Based Methods

How It Works
1
Tokenize text into words/phrases
2
Look up each token in sentiment lexicon
3
Apply valence shifters (negation, intensifiers)
4
Aggregate scores → classify polarity
Popular Lexicons
VADER: Social media optimized, handles slang & emojis
SentiWordNet: WordNet-based, covers 117,000 synsets
AFINN: List of 2,477 words scored -5 to +5
Opinion Lexicon: Hu & Liu (2004), ~6,800 words
VADER Example
Input: "The movie was ABSOLUTELY FANTASTIC! Not bad at all
"
Output: {neg: 0.0, neu: 0.22, pos: 0.78, compound: 0.87}  →  Classification: POSITIVE ✓
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:177 -->
## Slide 177: 1.Tokenize

2.Remove stop words and punctuations
3. Running the lexicon on the preprocessed data, returns
a positive sentiment score/measurement because of the
presence of a positive word “great” in the input data.
Rule (Lexicon) Based- Example
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:178 -->
## Slide 178: Machine learning Approach

The song was good .
Tokenization
➢
The , song, was, good
Classification(Positive, negative ,Neutral)
Apply supervised algorithm
➢  Naïve Byes
➢  Support vector machines
➢  Maximum Entropy
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:179 -->
## Slide 179: Lexicons

•
Many sentiment applications rely on lexicons to supply features to a
model.
•
A lexicon is a resource with information about words.
•
A sentiment lexicon has information such as list of words which are
positive and negative.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:180 -->
## Slide 180: Corpus based lexicon generator

•
A more sophisticated technique is a corpus-based approach which
relies on syntactic or co-occurrence patterns together with a seed list
of opinion words.
•
The technique starts with a list of seed opinion adjective words, and
uses them and a set of linguistic constraints or conventions on
connectives to identify additional adjective opinion words and their
orientations.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:181 -->
## Slide 181: Bootstrapping architecture

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:182 -->
## Slide 182: Example

• Adjectives conjoined by “and” have same
polarity
Fair and legitimate ,corrupt and brutal
• Adjectives conjoined by “but” do not
Fair but brutal
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:183 -->
## Slide 183: Algorithm

1.Generate a Labeled seed set of adjectives
2.Expand seed set to conjoined adjectives by looking up in a corpus/web
search
3.builds a graph of adjectives linked by the same or different semantic
orientation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:184 -->
## Slide 184: Turney algorithm

•
Extract a phrasal lexicon from reviews
•
Learn polarity of each phrase
•
Rate a review by the average polarity of its phrases
First Word
Second Word
Third Word (not
extracted)
JJ
NN or NNS
anything
RB, RBR, RBS
JJ
Not NN nor NNS
JJ
JJ
Not NN or NNS
NN or NNS
JJ
Nor NN nor NNS
RB, RBR, or RBS
VB, VBD, VBN, VBG
anything
Two-word phrases with adjectives
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:185 -->
## Slide 185: How to measure polarity of a phrase

•
Positive phrases co-occur more with “excellent”
•
Negative phrases co-occur more with “poor”
•
But how to measure co-occurrence?
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:186 -->
## Slide 186: Pointwise Mutual Information

•
Pointwise mutual information: How much more do events x and y co-occur than
if they were independent?
•
If two words  are statistically independent, PMI=0
•
If two words  tend to not at all co-occur , PMI is negative
•
If two words  tend to co-occur , PMI is positive
•
Does phrase appear more with “poor” or “excellent”?
–Polarity(phrase) = PMI(phrase, "excellent")− PMI(phrase, "poor")
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:187 -->
## Slide 187: Two reviews for Positive

and Negative phrases
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:188 -->
## Slide 188: Wordnet based polarity estimation

•
WordNet: online thesaurus indexing words by synonyms
•
Create positive (“good”) and negative seed-words (“terrible”)
•
Find Synonyms and Antonyms
–
Positive Set: Add synonyms of positive words (“well”) and antonyms of
negative words
–
Negative Set: Add synonyms of negative words (“awful”) and antonyms of
positive words (”evil”)
•
Repeat, following chains of synonyms
•
Filter
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:189 -->
## Slide 189: Aspect Based Sentiment

Analysis (ABSA)
“(1) I bought an iPhone a few days ago. (2) It was such a nice phone. (3)
The touch screen was really cool. (4) The voice quality was clear too. (5)
Although the battery life was not long, that is ok for me. (6) However, my
mother was mad with me as I did not tell her before I bought it. (7) She
also thought the phone was too expensive, and wanted me to return it to
the shop. … ”
.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:190 -->
## Slide 190: •

Each opinion is a defined as quintuple (e, a, s, h, t), where e is an entity
and a is one of its aspects, s is the sentiment on the aspect a, h is the
opinion holder and t is the time when the opinion is expressed.
•
Find the target(Aspect/Entity) of the sentiment.
•
Two approaches
–
Find most common noun phrases
–
Build a classifier
Screen Resolution
Battery Life
Camera
Price
Aspect Based Sentiment
Analysis (ABSA)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:191 -->
## Slide 191: Frequency-Based Aspect Extraction

•
A key characteristic is that an opinion always has a target.
•
Exploit syntactic structures to depict opinion and target
relationships
Review corpus
Association Rule
Mining
Screen Size – 100/500
Camera Resolution – 300/500
Battery Life – 350/500
Price -450/500
Voice clarity – 325/500
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:192 -->
## Slide 192: Examples of aspects extracted

•
Those candidate aspects with the highest frequency counts are
almost always the most important aspects of the product.
•
Assumption: Corpus has reasonable number of reviews and
belong to same product.
Entity
Aspects extracted
Casino
Casino, buffet, pool, resort, beds
Department store
Selection, department, sales, shop, clothing
Greek Restaurant
Food, Wine, Service, Appetizer, lamb
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:193 -->
## Slide 193: Architecture for ABSA

Extract Phrases
P1
P2
P3
P4
.
.
Pn
Classify
P1,+
P2,+
P3,-
P4,+
.
.
Pn,+
Extract Aspects
P1,+,Screen Size
P2,+, Camera
P3,-, Price
P4,+, Screen Size
.
.
Pn,+,Camera
Aggregate
Screen Size  (3/5 stars) 34 Reviews
Camera (3.5/5 stars) 74 Reviews
Price (2/5 stars) 83 Reviews
Design (3.5/5 stars) 74 Reviews
Voice Quality -(1.5/5 stars) 54 Reviews
Blair-Glodensohn from Google
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:194 -->
## Slide 194: Machine Learning Methods

Raw Text
→
Preprocessing
→
Feature Extraction
→
Model Training
→
Prediction
Key Algorithms
Naive Bayes  Fast, interpretable baseline; strong for
text
Logistic Regression  Probabilistic, works well with
TF-IDF
SVM  High-dimensional, excellent margin classifier
Random Forest  Ensemble, handles feature
interactions
Gradient Boosting  XGBoost/LightGBM — state-of-
art classic ML
Feature Engineering
Bag of Words (BoW): Word frequency vectors, sparse
TF-IDF: Term frequency × inverse document freq.
N-grams: Captures bi/trigram context ('not good')
Word Embeddings: Word2Vec, GloVe — dense
semantic vectors
POS Tags: Part-of-speech as additional features
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:195 -->
## Slide 195: Deep Learning & Transformers

Architecture Evolution
RNN / LSTM
2015
BiLSTM + Attention
2016
BERT
2018
RoBERTa / XLNet
2019
GPT-4 / LLMs
2023+
BERT for Sentiment (Fine-tuning)
◆  Pre-trained on 3.3B words (BooksCorpus + Wikipedia)
◆  Add [CLS] token → fine-tune on labelled sentiment data
◆  Bidirectional context captures long-range dependencies
◆  State-of-art: ~96% accuracy on SST-2 benchmark
Accuracy Comparison
VADER (lexicon)
79%
Naive Bayes
83%
SVM + TF-IDF
88%
BERT fine-tuned
96%
LLM Zero-shot: GPT-4 prompt: "Classify sentiment as Positive/Negative/Neutral and return JSON with confidence score" —
achieves 91% without any fine-tuning, ideal when labelled data is scarce.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:196 -->
## Slide 196: 196

• The real power of deep learning
comes from the  ability to learn
features from the data
• Instead of using hand-built human-
engineered features for classification
• Use learned representations like
embeddings!
U
W
x
n
x1
e1
e2
en
σ
Feedforward nets for Sentiment Analysis
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:197 -->
## Slide 197: Neural Net Classification with

embeddings as input features!
197
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:198 -->
## Slide 198: Twitter Product Sentiment at Scale

Scenario: Consumer Electronics Brand — iPhone 15 Launch
2.4M
Tweets Analysed
72hrs
Data Collection Window
89%
Model Accuracy
94ms
Avg Inference Latency
Key Findings
60% Positive sentiment around camera improvements
28% Negative around USB-C port transition issues
Sentiment spike: -0.42 after competitor price drop
announcement
Influencer posts with >10k followers: 3.2× sentiment
amplification
Architecture Used
Ingestion: Twitter API v2 → Kafka streams
Preprocessing: SpaCy — tokenize, clean, normalize
Model: RoBERTa-base fine-tuned on TweetEval
Serving: TorchServe on AWS ECS (autoscale)
Dashboard: Kibana + ElasticSearch real-time viz
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:199 -->
## Slide 199: Fine-Grained Opinion Mining

Aspect-Based Sentiment Analysis
ABSA identifies sentiments tied to specific aspects within text, offering detailed
insight beyond overall sentiment.
Applications of ABSA
ABSA aids product development and customer experience by revealing strengths
and weaknesses in feedback.
Implementation Techniques
Modern ABSA uses transformer models and NLP pipelines to extract and classify
aspects and sentiments efficiently.
Benefits and Challenges
While complex to design, ABSA provides significantly richer insights for
decision-making than standard sentiment analysis.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:200 -->
## Slide 200: Industry Applications

Finance Sector Impact
Sentiment analysis helps financial companies understand customer emotions and improve call
center service efficiency.
Airline Industry Usage
Airlines analyze customer feedback and sentiment trends to enhance service quality and
operational performance.
Business Value of Sentiment Analysis
Sentiment analysis drives data-driven decisions improving customer experience and competitive
advantage across industries.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:201 -->
## Slide 201: Application Areas Summary

• Businesses and organizations: interested in opinions
• product and service benchmarking
• market intelligence
• survey on a topic
• Individuals: interested in other’s opinions when
• Purchasing a product
• Using a service
• Tracking political topics
• Other decision making tasks
• Ads placements: Placing ads in user-generated content
• Place an ad when one praises an product
• Place an ad from a competitor if one criticizes a product
• Opinion search: providing general search for opinions
• Text-driven forecasting: insights about other areas from text
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:202 -->
## Slide 202: Production Environment

Issues & Challenges
Data Drift & Concept Drift
Language evolves — slang, new entities,
cultural shifts. Model trained on 2020
tweets degrades on 2024 data.
Solution: Continuous retraining pipelines,
Evidently AI monitoring, sliding-window
retraining.
Domain Mismatch
Model trained on movie reviews fails on
medical forums ('positive biopsy' ≠ positive
sentiment).
Solution: Domain-specific fine-tuning;
domain-adaptive pretraining (DAPT).
Sarcasm & Irony
"Great, another system outage" — lexicon
scores this as +0.8 (positive). Hard even for
humans.
Solution: Contextual models (BERT),
multi-modal signals, discourse-level
features.
Multilingual & Code-Switching
"This product is shabby but yaar dil se acha
hai" — mixed Hindi/English (Hinglish).
Solution: mBERT, XLM-RoBERTa,
language detection + routing pipelines.
Scalability & Latency
BERT inference: ~50ms/sample; 1M
tweets/day = 13.8 hrs on single GPU.
Solution: Model quantization (INT8),
distillation (DistilBERT 60% faster), batch
inference, async queues.
Class Imbalance
Typical distribution: 65% neutral, 25%
positive, 10% negative. Model biased
toward majority.
Solution: SMOTE oversampling, class-
weighted loss, threshold tuning per class.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:203 -->
## Slide 203: Evaluation Measures

—Metrics
Confusion Matrix (Binary)
Pred +
Pred −
Actual +
TP = 850
FN = 50
Actual −
FP = 30
TN = 520
Accuracy
(TP + TN) / (TP + TN + FP + FN)
= (850 + 520) / 1450  = 0.945 = 94.5%
Precision
TP / (TP + FP)
= 850 / (850 + 30)  = 0.966 = 96.6%
Recall (Sensitivity)
TP / (TP + FN)
= 850 / (850 + 50)  = 0.944 = 94.4%
F1-Score
2 × (Precision × Recall) / (Precision + Recall)
= 2 × (0.966 × 0.944) / (0.966 + 0.944)  = 0.955 = 95.5%
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:204 -->
## Slide 204: AUC-ROC Curve

AUC = 0.97
Area Under the ROC Curve measures model
discrimination at all classification thresholds. AUC = 1.0
→ perfect; AUC = 0.5 → random.
Formula: AUC = ∫₀¹ TPR(FPR⁻¹(t)) dt
Our model AUC = 0.97 means 97% probability of
correctly ranking a positive instance above a negative one.
Matthews Correlation Coefficient (MCC)
MCC = (TP×TN − FP×FN) /
√((TP+FP)(TP+FN)(TN+FP)(TN+FN))
With TP=850, TN=520, FP=30, FN=50:
= (850×520 − 30×50) / √((880)(900)(550)(570))
= (442000−1500) / √(248,832,000,000)
= 440500 / 498,831 ≈ 0.883
MCC = 0.883  → Strong correlation (range: −1 to +1)
Cohen's Kappa (Inter-Annotator Agreement)
κ = (P_o − P_e) / (1 − P_e)
Where P_o = observed agreement, P_e = expected agreement
by chance
Example: Two annotators agree on 87% of samples, expected
chance agreement = 52%
κ = (0.87 − 0.52) / (1 − 0.52) = 0.35 / 0.48 ≈ 0.73  →
Substantial agreement
Cross-Entropy Loss (Training Objective)
L = −(1/N) Σᵢ Σⱼ yᵢⱼ · log(p̂ᵢⱼ)
For 3-class (Pos/Neg/Neu) with sample [1,0,0] predicted as
[0.85, 0.10, 0.05]:
L = −(1·log(0.85) + 0·log(0.10) + 0·log(0.05))
= −log(0.85) = 0.163
Lower loss = better calibrated probabilities
Evaluation Measures
—Metrics
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:205 -->
## Slide 205: BITS Pilani

Pilani Campus
Natural Language Processing
Applications
Dr. Chetana Gavankar, Ph.D,
IIT Bombay-Monash University Australia
Chetana.gavankar@pilani.bits-pilani.ac.in
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:206 -->
## Slide 206: BITS Pilani

Pilani Campus
Session 7: Privacy and Ethics in NLP
Applications
These slides are prepared by the instructor, with grateful acknowledgement of
Prof. Dan Jurafsky and  many others who made  their course materials freely
available online.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:207 -->
## Slide 207: Agenda

01
Introduction to Privacy & Ethics in NLP
02
Data Issues — Collection, Consent & Bias
03
Model Issues — Fairness & Explainability
04
Deployment Issues — Safety &
Accountability
05
Real-World Use Case Examples
06
Tools, Techniques & Production-Ready Setup
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:208 -->
## Slide 208: Why Privacy & Ethics Matter in NLP

Massive Data Usage
NLP systems ingest emails, chats, medical records — highly personal
data
Re-identification Risk
Models can memorize and leak PII from training data
Bias & Discrimination
Biased training data leads to discriminatory outputs at scale
Regulations
GDPR,DPDP (India) CCPA(USA), EU AI Act impose strict obligations on AI
deployments
82%
of users worry about AI privacy
$20M
max GDPR fine per violation
4%
of global turnover penalty
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:209 -->
## Slide 209: Data Issues

Consent & Collection
•
Scraping public data
without explicit
consent
•
No opt-out
mechanisms for data
subjects
•
Unclear data
retention policies
•
Lack of purpose
limitation
Dataset Bias
Underrepresented minorities in
corpora
Historical bias baked into text
Label bias from annotators
Geographic & language imbalance
PII & Leakage
Names, emails, SSNs in training data
Model memorization of rare examples
Inference attacks on embeddings
No data provenance tracking
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:210 -->
## Slide 210: Model Issues

Demographic Parity Violations
Sentiment models score identical text differently based on inferred gender,
race, or religion
Lack of Explainability
Black-box transformers provide no rationale — impossible to audit for
compliance (GDPR Art. 22)
Training Data Memorization
Large LLMs can regurgitate verbatim PII seen during training via extraction
attacks
Calibration & Hallucination
Overconfident predictions mislead decision-makers; hallucinated facts cause
downstream harm
Key Fairness Metrics
Demographic Parity
Equal positive rates across groups
Equal Opportunity
Equal true positive rates
Equalized Odds
Equal TPR & FPR across groups
Counterfactual
Prediction unchanged if group changes
Individual Fairness
Similar people treated similarly
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:211 -->
## Slide 211: Deployment Issues

No Output Filtering
Deployed models may generate harmful,
hateful, or toxic outputs without
guardrails
Lack of Monitoring
Absence of drift detection, fairness
dashboards, or anomaly alerting post-
deployment
Audit Trail Gaps
No logging of model decisions — unable to
explain outcomes during regulatory audits
Access Control Failures
Broad API access without authentication;
sensitive inference exposed to
unauthorized users
Adversarial Attacks
Prompt injection, jailbreaks, and
adversarial inputs bypass safety
mechanisms
Vendor Lock-in Risk
Closed-source models offer no visibility
into data handling, updates, or bias
corrections
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:212 -->
## Slide 212: Tools & Techniques

Privacy & PII
Microsoft Presidio
PII detection & anonymization in text
spaCy + custom NER
Named entity masking pipeline
Google DLP API
Automated PII scanning at scale
Differential Privacy (DP-
SGD)
Training with privacy guarantees
Fairness & Bias
IBM AI Fairness 360
Bias detection & mitigation toolkit
Fairlearn (Microsoft)
Fairness constraints in model training
What-If Tool (Google)
Visual model fairness exploration
Aequitas
Audit tool for ML pipelines
Explainability
SHAP
Shapley value-based feature
importance
LIME
Local model-agnostic explanations
Captum (PyTorch)
Gradient-based interpretability
BertViz
Attention visualization for
transformers
Safety & Red-Teaming
Garak
LLM vulnerability scanning
Guardrails AI
Output validation & constraint
enforcement
LangKit / NeMo Guardrails Toxicity & jailbreak detection
Rebuff
Prompt injection detection
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:213 -->
## Slide 213: Production-Ready Privacy & Ethics Setup

1
Data Pipeline
PII scrubbing (Presidio)
Consent validation
DP-SGD training
Data lineage logging
2
Model Training
Fairness constraints
Bias audit (AIF360)
Calibration checks
Model cards
3
Evaluation
Demographic parity
SHAP / LIME reports
Red-team testing
Adversarial robustness
4
Deployment
Guardrails output filter
Rate limiting & auth
Audit logging (SIEM)
Rollback strategy
5
Monitoring
Drift detection
Fairness dashboards
Incident response SOP
GDPR deletion pipeline
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:214 -->
## Slide 214: Production-Ready Privacy & Ethics Setup

1
Data Pipeline
PII scrubbing (Presidio)
Consent validation
DP-SGD training
Data lineage logging
2
Model Training
Fairness constraints
Bias audit (AIF360)
Calibration checks
Model cards
3
Evaluation
Demographic parity
SHAP / LIME reports
Red-team testing
Adversarial robustness
4
Deployment
Guardrails output filter
Rate limiting & auth
Audit logging (SIEM)
Rollback strategy
5
Monitoring
Drift detection
Fairness dashboards
Incident response SOP
GDPR deletion pipeline
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:215 -->
## Slide 215: Ethics & Privacy Governance Checklist

Data
Legal basis established for all training data
PII identified and anonymized or removed
Data retention & deletion policy documented
Provenance and lineage tracked throughout
pipeline
Model
Fairness metrics evaluated across demographic
groups
Explainability report generated (SHAP/LIME)
Model card published with limitations & risks
Differential privacy applied where feasible
Deploy
ment
Output safety filters and guardrails in place
Access controls and authentication enforced
All decisions logged with timestamp & model
version
Incident response playbook documented
Ongoing
Automated drift & fairness monitoring running
Regular red-team / adversarial testing scheduled
GDPR right-to-erasure pipeline implemented
Ethics review board approval obtained
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:216 -->
## Slide 216: Privacy and Ethics in NLP Applications

•
Personal and sensitive text data can be embedded in corpora, logs, and
prompts.
•
Fairness concerns arise when demographic, dialect, or domain
representation is uneven.
•
Ethical NLP requires consent awareness, traceability, transparency, and
human accountability.
•
Evaluation should extend beyond accuracy to include harm, bias, and
misuse scenarios.
Connect ethics to the full NLP Application lifecycle, not only model training.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:217 -->
## Slide 217: Data Issues

•
Noisy, duplicated, or stale training data can reduce generalization and
trustworthiness.
•
Annotation guidelines may encode human subjectivity or social
stereotypes.
•
Data imbalance can suppress minority dialects, languages, or rare but
critical intents.
•
Data governance must address provenance, retention, consent, and data
minimization.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:218 -->
## Slide 218: Model Issues

•
Models can amplify patterns present in data, including harmful
stereotypes.
•
Large models may hallucinate fluent but unsupported answers.
•
Explainability remains limited for many deep neural architectures.
•
Model behavior can shift across domains, languages, and adversarial
inputs.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:219 -->
## Slide 219: Deployment Issues

•
Latency, scalability, and cost constraints affect user experience and
operational viability.
•
Monitoring is essential for drift, abuse, privacy leakage, and safety
regressions.
•
Fallback design and human escalation are necessary in high-stakes
workflows.
•
Policies for logging, access, and red-team testing must be part of
deployment governance.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:220 -->
## Slide 220: Diagram: Ethical Risk Lifecycle in NLP Applications

Data Collection
PII, consent,
representativeness
Annotation
label bias, sensitive
categories
Model Training
bias amplification,
leakage
Evaluation
fairness,
explainability,
robustness
Deployment
monitoring, abuse,
governance
Governance spans the entire lifecycle
Bad Data → Biased Labels → Biased Model → Unfair Decisions → Harm
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:221 -->
## Slide 221: Diagram: Deployment Risk Stack for NLP Systems

Infrastructure Layer: latency, scaling, logging, security
Data Layer: privacy, retention, stale knowledge
Model Layer: hallucination, drift, explainability
Application Layer: UX, misuse, prompt injection
Controls
Access control
Safety filters
Red-team testing
Continuous monitoring
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:222 -->
## Slide 222: Risk Stack in NLP Systems

•
Infrastructure Layer (scaling, security, logging)
Example: OpenAI / ChatGPT outages & rate limits
High demand leads to latency issues and degraded user experience
Scalability failures directly impact usability and trust
•
Data Layer (privacy, retention, stale knowledge)
Example: Samsung data leak via ChatGPT (2023)
Employees pasted sensitive code into chatbot
unintended data exposure
Poor data handling policies → privacy violations
•
Model Layer (hallucination, drift, explainability)
Example: Google Bard factual errors during demo
→ Incorrect astronomical fact caused credibility issues
–Hallucinations can damage trust, especially in high-stakes domains
•
Application Layer (misuse, prompt injection)
–Example: Prompt injection attacks on LLM apps
→ Malicious inputs bypass safeguards and extract hidden instructions
–User-facing systems are vulnerable to adversarial misuse
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:223 -->
## Slide 223: Discussion

1
If a model is accurate overall but fails disproportionately on one user group, is deployment acceptable?
2
What should be logged for debugging without violating privacy or retaining excessive personal data?
3
Who is accountable when an NLP assistant gives harmful advice in a high-stakes domain?
4
Should organizations prefer smaller, auditable models when explainability is more important than
raw accuracy?
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:224 -->
## Slide 224: Discussions:

Is deployment acceptable
–“Deploy the model (accuracy is acceptable)”
–“Do NOT deploy (fairness issues)”
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:225 -->
## Slide 225: •

Safe to log:
–Model outputs
–Timestamp
–Model version
–Error types / system metrics
•
Avoid logging:
–Raw user inputs containing PII
–Full conversations (unless anonymized)
–Sensitive personal identifier
•
Key idea:
Log for debugging, but minimize personal data exposure
Discussions: What to Log?
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:226 -->
## Slide 226: Discussions: Accountability

Responsibility for harmful outputs
Ask:
• Who is responsible?
• Developer
• Company
• User
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:227 -->
## Slide 227: Primary accountability: Organization deploying the system

Shared responsibility:
• Developers → design & safeguards
• Company → deployment & monitoring
• Regulators → compliance enforcement
• Key idea:
Accountability is distributed but led by the deploying entity
Discussions: Accountability
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:228 -->
## Slide 228: Discussion:

Smaller vs large models?
Prefer explainable models when:
• Healthcare
• Finance
• Legal decision-making
Prefer large models when:
• Low-risk applications (chatbots, recommendations)
Key idea:
• Tradeoff between accuracy vs interpretability depends on
risk level
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:229 -->
## Slide 229: Activity: Model Choice Scenario

• Scenario:
• Option A: Black-box LLM (high accuracy)
• Option B: Smaller interpretable model
• Task: Choose for-
• Healthcare NLP system
• Chatbot for customer support
• Expected Insight:
• High-stakes → explainability preferred
• Low-stakes → accuracy acceptable
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:230 -->
## Slide 230: Activity: Accountability mapping

Scenario:
An NLP healthcare chatbot gives incorrect medical advice, causing harm to a
user.
Task:
1. Who should be responsible?
- Developer
- Company
- User
- Regulator
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:231 -->
## Slide 231: Case study: Chatbot data leaks

Case: A chatbot trained on customer data leaks sensitive user
information.
Task:
1. Which stage caused the issue? (Data / Model /
Deployment)
2. What risks are involved? (privacy, bias, deployment, etc.)
3. Suggest fixes
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:232 -->
## Slide 232: Case study: Chatbot data leaks

Stage →
Data Collection + Training
Risk → PII leakage / memorization
Fix →
• PII scrubbing (Presidio)
• Differential privacy
Monitoring →
Output filters + red-teaming
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:233 -->
## Slide 233: Real-World Use Case Examples

Data & Model
Bias
Amazon Rekognition / NLP Hiring Tool
Amazon's ML hiring tool trained on 10 years of male-dominated
resumes — systematically downgraded applications from women
Training data must reflect desired future parity, not historical bias
PII Leakage
GPT-3 / ChatGPT Memorization
Researchers extracted verbatim personal data (emails, phone
numbers) from GPT-3 via targeted extraction prompts
Differential privacy & PII scrubbing must be applied before training
at scale
Consent Violation
Clearview AI
Scraped 3B+ facial images without consent for a facial recognition
NLP pipeline; fined €20M in Italy, banned in EU
Data sourcing must include legal basis — consent or legitimate
interest — under GDPR
Deployment
Fairness
Twitter Sentiment API
Twitter's photo-cropping algorithm (CLIP) consistently cropped out
Black faces in favor of white faces
Continuous fairness audits across demographic groups are
required post-deployment
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:234 -->
## Slide 234: Industry Case Deep Dive: Amazon Recruiting Tool

Core issue: Bias in model outcomes
What happened
The system reportedly learned patterns
from historical hiring data rather than an
unbiased notion of merit.
Past data can reflect organizational
imbalance, which then appears as a
predictive signal to the model.
The case is widely used to teach why
accuracy alone is not a sufficient
deployment criterion.
Teaching takeaways
Dataset history matters as much as model
architecture.
Fairness review should be part of feature
design, threshold setting, and pre-deployment
sign-off.
Human review must challenge model outputs
rather than merely approve them.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:235 -->
## Slide 235: Industry Case Deep Dive: Google Translate and Gender Stereotypes

Core issue: Stereotypical outputs driven by data patterns
What happened
Translation systems can mirror social stereotypes
present in multilingual text corpora.
Occupation-related translations are often
discussed in class because they reveal how bias
appears in a familiar application.
The example helps separate linguistic ambiguity
from social bias in training data.
Teaching takeaways
Evaluation must include representative
prompt sets, not just random samples.
Bias testing should cover occupations,
pronouns, dialect variation, and low-
resource settings.
Mitigation can involve balanced examples,
constrained decoding, or post-processing
policies.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:236 -->
## Slide 236: Summary

•
Data stage:
–Ensure PII removal and user consent
•
Training stage:
Apply differential privacy to prevent memorization
•
Model stage:
–Check for bias and data leakage
•
Deployment stage:
–Use guardrails and access control
•
Monitoring stage:
–Perform continuous auditing and data deletion support
Privacy and ethics must be integrated across the entire NLP lifecycle, not
just at one stage
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:237 -->
## Slide 237: BITS Pilani

Pilani Campus
BITSPilani
Pilani Campus
BITSPilani
Pilani Campus
Natural Language Processing
Applications
Dr. Chetana Gavankar, Ph.D,
IIT Bombay-Monash University Australia
Chetana.gavankar@pilani.bits-pilani.ac.in
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:238 -->
## Slide 238: BITS Pilani, Pilani Campus

What Is Machine Translation?
Machine Translation (MT) is the use of software
to translate text or speech from one natural
language to another — without human
intervention at inference time.
•
Goal: preserve meaning, tone, and fluency across languages
•
Operates on text, speech, or both (cascaded or direct speech translation)
•
Core trade-off: adequacy (faithful meaning) vs. fluency (natural output)
"Bonjour le monde"
French (source)
"Hello world"
English (target)
MT Engine
7,000+
living languages worldwide
100+
languages supported by major MT systems
1990s
decade neural era research began to take shape
2
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:239 -->
## Slide 239: BITS Pilani, Pilani Campus

Applications of Machine Translation
Global Communication
Real-time chat, social media, and travel translation
apps
E-Commerce
Localizing product listings & customer reviews at
scale
Government & Diplomacy
Multilingual document processing, intelligence,
public services
Localization Industry
Software, games, and media translated for global
markets
Scientific & Legal
Cross-lingual literature search, patents, contracts
Accessibility
Live captioning & speech translation for inclusive
communication
12
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:240 -->
## Slide 240: BITS Pilani, Pilani Campus

Google Translate
Launched in 2006 on phrase-based SMT; switched to Google Neural Machine Translation
(GNMT) in 2016, then later incorporated Transformer-based and large multilingual
models.
•
Supports 100+ languages and dialects
•
Zero-shot translation: can translate between language pairs never seen together in
training, via a shared multilingual model
•
Combines text, image (camera), and real-time speech translation
500M+
daily active users worldwide
2016
year GNMT replaced phrase-based SMT
Lesson: Zero-shot translation showed neural models learn an interlingua-like shared representation -- not just memorized pairs.
13
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:241 -->
## Slide 241: BITS Pilani, Pilani Campus

DeepL
Founded by the team behind Linguee, DeepL launched in 2017 and quickly earned a reputation for unusually fluent, natural-
sounding translations -- often preferred by professional translators over larger competitors.
Smaller, Curated Data
Leveraged Linguee's high-quality
bilingual web text rather than
maximizing raw volume
Custom Network Design
Reportedly uses a CNN-influenced
architecture tuned specifically for
translation fluency
Glossary & Tone Controls
Lets users fix terminology and set
formal/informal register per translation
Document Translation
Preserves formatting in Word,
PowerPoint, and PDF files end-to-end
Lesson:
Data quality and domain curation can matter more than raw scale -- a smaller, well-tuned model can outperform on fluency even against giants with far
more training data.
14
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:242 -->
## Slide 242: BITS Pilani, Pilani Campus

Meta's No Language Left Behind (NLLB)
A 2022 research effort by Meta AI aimed squarely at low-resource languages -- building open, high-quality MT for hundreds of
languages that commercial systems historically underserved.
200
languages supported
40,000+
translation directions
Open
model weights & training data released
•
Used data mining + back-translation to create training data for languages with little digitized text
•
Introduced new evaluation benchmarks (FLORES-200) covering low-resource languages fairly
Lesson: Coverage equity is a deliberate research target, not a side effect of scale.
15
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:243 -->
## Slide 243: BITS Pilani, Pilani Campus

Linguistic & Data Challenges
Ambiguity
Words and sentences with multiple valid meanings
depending on context ("bank", "I saw her duck")
Idioms & Culture
Figurative expressions rarely translate literally; cultural
references may not exist in the target language
Morphological Richness
Highly inflected languages (Finnish, Turkish) or
agglutinative ones create huge vocabulary sparsity
Domain Mismatch
A model trained on news text struggles with legal,
medical, or casual chat language
Low-Resource Pairs
Most of the world's languages have little to no parallel
text available for training
Named Entities & Numbers
Proper nouns, dates, and units must be preserved
exactly, not 'creatively' translated
16
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:244 -->
## Slide 244: BITS Pilani, Pilani Campus

Ambiguity Resolution
is Required for Translation
•Syntactic and semantic ambiguities must be properly
resolved for correct translation:
• “John plays the guitar.” → “John toca la guitarra.”
• “John plays soccer.” → “John juega el fútbol.”
•An apocryphal story is that an early MT system gave
the following results when translating from English to
Russian and then back to English:
• “The spirit is willing but the flesh is weak.”                “The
liquor is good but the meat is spoiled.”
• “Out of sight, out of mind.”  “Invisible idiot.”
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:245 -->
## Slide 245: BITS Pilani, Pilani Campus

Ambiguity Resolution
is Required for Translation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:246 -->
## Slide 246: BITS Pilani, Pilani Campus

Linguistic Issues Making MT Difficult
• Languages have different sentence structure
• Syntactic variation between SVO (e.g. English), SOV (e.g. Hindi),
and VSO (e.g. Arabic)  languages.
• SVO languages use prepositions
• SOV languages use postpositions
• Morphological issues for languages with complex word
structure.
• Pro-drop ("pronoun-dropping“) languages regularly omit
subjects that must be inferred.
तुमनेनाद्याकोखानादिया?
Did you give the food to Nadya
हााँिेदिया।
yes, (I) gave (her food).
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:247 -->
## Slide 247: BITS Pilani, Pilani Campus

Semantic Ambiguity
Pronominal anaphora
I saw the movie and it is good.
• How to translate it into German (or French)?
– it refers to movie
– movie translates to Film
– Film has masculine gender
– ergo: it must be translated into masculine
pronoun er
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:248 -->
## Slide 248: BITS Pilani, Pilani Campus

Semantic Ambiguity
Discourse
Since you brought it up, I do not agree with you.
Since you brought it up, we have been working on
it.
• How to translated since? Temporal or
conditional?
• Analysis of discourse structure — a hard problem
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:249 -->
## Slide 249: BITS Pilani, Pilani Campus

Lexical Gaps
•Some words in one language do not have a
corresponding term in the other.
•Rivière (river that flows into ocean) and fleuve
(river that does not flow into ocean) in French
•Schedenfraude (feeling good about another’s
pain) in German.
•Oyakoko (filial piety- virtue of respect for one's
parents, elders) in Japanese
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:250 -->
## Slide 250: BITS Pilani, Pilani Campus

Vauquois Triangle
Interlingua
Semantic
structure
Semantic
structure
Syntactic
structure
Syntactic
structure
Words
Words
Source Language
Target Language
SRL &
WSD
parsing
Semantic
Parsing
Natural
language
Generation
Direct translation
Syntactic Transfer
Semantic Transfer
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:251 -->
## Slide 251: BITS Pilani, Pilani Campus

Direct Transfer
•Morphological Analysis
• Mary didn’t slap the green witch. →
Mary DO:PAST not slap the green witch.
•Lexical Transfer
• Mary DO:PAST not slap the green witch.
• Maria no dar:PAST una bofetada a la verde bruja.
•Lexical Reordering
• Maria no dar:PAST una bofetada a la bruja verde.
•Morphological generation
• Maria no dió una bofetada a la bruja verde.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:252 -->
## Slide 252: BITS Pilani, Pilani Campus

Semantic Transfer
•Some transfer requires semantic information.
•Semantic roles can determine how to properly
express information in another language.
•In Chinese, PPs that express a goal, destination, or
benefactor occur before the verb but those
expressing  a recipient occur after the verb.
•Transfer Rule
• English to Chinese
• VP → V PP[+benefactor]    VP → PP[+benefactor] V
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:253 -->
## Slide 253: BITS Pilani, Pilani Campus

Semantic Transfer
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:254 -->
## Slide 254: BITS Pilani, Pilani Campus

Interlingua using neural network
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:255 -->
## Slide 255: BITS Pilani, Pilani Campus

A Brief History of MT Approaches
1950s-80s
Rule-Based
(RBMT)
1990s-2010s
Statistical
(SMT)
2014-2017
Neural Seq2Seq
+ Attention
2017-2020
Transformer
Architecture
2020-Present
LLM-Based
MT
Each shift was driven by new ways of modeling how words and meaning map between languages -- from hand-written rules, to statistics
learned from data, to deep neural networks, to today's large generative language models.
3
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:256 -->
## Slide 256: BITS Pilani, Pilani Campus

Rule-Based Machine Translation (RBMT)
Translates using hand-crafted linguistic rules: bilingual dictionaries,
morphological analyzers, and syntactic transfer rules.
•
Parse source sentence syntactically
•
Transfer structure via grammar rules
•
Look up word/phrase equivalents
•
Generate grammatical target sentence
Strengths
Predictable, interpretable, no training data needed
Limitations
Expensive to build, brittle on exceptions, poor fluency, doesn't
scale to new language pairs
Example System:
SYSTRAN (1968) -- used for early Cold War-era Russian-English military and scientific document translation; later powered AltaVista's Babel Fish.
4
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:257 -->
## Slide 257: BITS Pilani, Pilani Campus

Statistical Machine Translation (SMT)
Learns translation probabilities from large bilingual text corpora (parallel
data) instead of hand-written rules. Dominant approach from the late 1990s
through the early 2010s.
•
Translation model: P(source | target) word/phrase alignment probabilities
•
Language model: P(target) -- how fluent is this output sentence?
•
Decoder: searches for the highest-scoring translation
Strengths
Data-driven, scales across language pairs
Limitations
Needs large parallel corpora, weak long-range fluency, phrase-
based rigidity
Example System:
Google Translate (2006-2016 launch era) ran on phrase-based SMT before its 2016 switch to neural MT.
5
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:258 -->
## Slide 258: BITS Pilani, Pilani Campus

Statistical MT
•Manually encoding comprehensive bilingual lexicons
and transfer rules is difficult.
•SMT acquires knowledge needed for translation from a
parallel corpus or bitext that contains the same set of
documents in two languages.
•The Canadian Hansards (parliamentary proceedings in
French and English) is a well-known parallel corpus.
•First align the sentences in the corpus based on simple
methods that use coarse cues like sentence length to
give bilingual sentence pairs.
https://github.com/joshua-decoder/indian-parallel-corpora
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:259 -->
## Slide 259: BITS Pilani, Pilani Campus

1990s-2010s: Statistical Machine
Translation
• Core idea: Learn a probabilistic model from data
• Suppose we’re translating French → English.
• We want to find best English sentence y, given French sentence
x
• Use Bayes Rule to break this down into two components to be  learnt
separately:
Translation Model
Models how words and phrases
should be translated (fidelity).
Learnt from parallel data.
Language Model
Models how to write  good
English (fluency).  Learnt
from monolingual  data.
7
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:260 -->
## Slide 260: BITS Pilani, Pilani Campus

Word Alignment and the IBM
Models
• Word alignment maps each target word to the source word (or NULL) that
generated it within a sentence pair.
• It is the latent variable in the IBM models, trained with the Expectation-
Maximization (EM) algorithm.
• Brown et al. (1993) proposed five increasingly rich generative models; their
alignments seed phrase-based SMT.
Model
Key addition
Phenomenon modeled
IBM Model 1
Lexical translation t(f|e)
Word-to-word translation; uniform
alignment
IBM Model 2
Absolute alignment a(i|j,l,m)
Sensitivity to word position
IBM Model 3
Fertility n(phi|e)
One source word generating several
target words
IBM Model 4
Relative distortion
Phrase-level reordering
IBM Model 5
Non-deficient distortion
Valid, non-overlapping target positions
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:261 -->
## Slide 261: BITS Pilani, Pilani Campus

Learning alignment for SMT
from
• Question: How to learn translation model  the
parallel corpus?
• Break it down further: Introduce latent a variable into the
model:
where a is the alignment, i.e. word-level correspondence
between source sentence x and target sentence y
2
5
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:262 -->
## Slide 262: BITS Pilani, Pilani Campus

Learning alignment for SMT
• We learn
as a combination of many factors,
including:
•
• Probability of particular words aligning (also depends on
position in sent)
• Probability of particular words having particular fertility
(number of corresponding words)
• etc.
Alignments a are latent variables: They aren’t explicitly
specified in the data!
• Require the use of special learning aglos (like Expectation-
Maximization) for learning the parameters of distributions  with
latent variables
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:263 -->
## Slide 263: BITS Pilani, Pilani Campus

Word Alignment
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:264 -->
## Slide 264: BITS Pilani, Pilani Campus

What is alignment?
Alignment is the correspondence between particular words in the translated sentence pair.
• Typological differences between languages lead to complicated alignments!
• Note: Some words have no counterpart
Examples from: “The Mathematics of Statistical Machine Translation: Parameter Estimation", Brown et al, 1993.
http://www.aclweb.org/anthology/J93-2003
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:265 -->
## Slide 265: BITS Pilani, Pilani Campus

Alignment is complex
Alignment can be many-to-one
Examples from: “The Mathematics of Statistical Machine Translation: Parameter Estimation", Brown et al, 1993.
http://www.aclweb.org/anthology/J93-2003
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:266 -->
## Slide 266: BITS Pilani, Pilani Campus

Alignment is complex
Alignment can be one-to-many
12
Examples from: “The Mathematics of Statistical Machine Translation: Parameter Estimation", Brown et al, 1993. http://www.aclweb.org/
anthology/J93-2003
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:267 -->
## Slide 267: BITS Pilani, Pilani Campus

Alignment is complex
Alignment can be many-to-many (phrase-level)
14
Examples from: “The Mathematics of Statistical Machine Translation: Parameter Estimation", Brown et al, 1993.
http://www.aclweb.org/anthology/J93-2003
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:268 -->
## Slide 268: BITS Pilani, Pilani Campus

Noisy Channel Model
•Based on analogy to information-theoretic model
used to decode messages transmitted via a
communication channel that adds errors.
•Assume that source sentence was generated by a
“noisy” transformation of some target language
sentence and then use Bayesian analysis to recover
the most likely target sentence that generated it.
Translate foreign language sentence f=f1, f2, …fm  to an
English sentence ̂e = e1, e2, …eI that maximizes P(e | f)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:269 -->
## Slide 269: BITS Pilani, Pilani Campus

Bayesian Analysis of Noisy Channel
Translation Model    Language Model
A decoder determines the most probable
translation ê  given f̂
e  = argmax P(e | f)
= argmax P(f  | e)P(e) / P(f)
= argmax P(f  | e)P(e)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:270 -->
## Slide 270: BITS Pilani, Pilani Campus

Language Model
• Use a standard n-gram language model for P(e).
• Can be trained on a large, unsupervised mono-lingual corpus for the target
language e.
• Could use a more sophisticated PCFG language model to capture long-
distance dependencies.
• Terabytes of web data have been used to build a large 5-gram model of
English.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:271 -->
## Slide 271: BITS Pilani, Pilani Campus

Language Model
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:272 -->
## Slide 272: BITS Pilani, Pilani Campus

Language model
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:273 -->
## Slide 273: BITS Pilani, Pilani Campus

Translation Model
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:274 -->
## Slide 274: BITS Pilani, Pilani Campus

Translation Model
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:275 -->
## Slide 275: BITS Pilani, Pilani Campus

IBM Model 1
•First model proposed in seminal paper by Brown et al.
in 1993 as part of CANDIDE, the first complete SMT
system.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:276 -->
## Slide 276: BITS Pilani, Pilani Campus

IBM Model 1
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:277 -->
## Slide 277: BITS Pilani, Pilani Campus

IBM Model 1
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:278 -->
## Slide 278: BITS Pilani, Pilani Campus

IBM Model 1 : EM Algorithm
Incomplete data – if we had complete data, would
could estimate model – if we had model, we could fill
in the gaps in the data
Expectation Maximization (EM) in a nutshell
1. initialize model parameters (e.g. uniform)
2. assign probabilities to the missing data
3. estimate model parameters from completed data
4. iterate steps 2–3 until convergence
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:279 -->
## Slide 279: BITS Pilani, Pilani Campus

43
Sketch of EM Algorithm for
Word Alignment
Randomly set model parameters.
(making sure they represent legal distributions)
Until converge (i.e. parameters no longer change) do:
E Step: Compute the probability of all possible
alignments of the training data using the current
model.
M Step: Use these alignment probability estimates to
re-estimate values for all of the parameters.
Note: Use dynamic programming (as in Baum-Welch)
to avoid explicitly enumerating all possible alignments
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:280 -->
## Slide 280: BITS Pilani, Pilani Campus

Sample EM Trace for Alignment
(IBM Model 1 with no NULL
Generation)
green house
casa verde
the house
la casa
Training
Corpus
1/3
1/3
1/3
1/3
1/3
1/3
1/3
1/3
1/3
green
house
the
verde       casa           la
Translation
Probabilities
Assume uniform
initial probabilities
green house
casa verde
green house
casa verde
the house
la casa
the house
la casa
Compute
Alignment
Probabilities
P(a, f | e)
1/3 X 1/3 = 1/9
1/3 X 1/3 = 1/9
1/3 X 1/3 = 1/9
1/3 X 1/3 = 1/9
Normalize
to get
P(a | f, e)
2
1
9
/
2
9
/
1
=
2
1
9
/
2
9
/
1
=
2
1
9
/
2
9
/
1
=
2
1
9
/
2
9
/
1
=
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:281 -->
## Slide 281: BITS Pilani, Pilani Campus

Example cont.
green house
casa verde
green house
casa verde
the house
la casa
the house
la casa
1/2
1/2
1/2
1/2
Compute
weighted
translation
counts
1/2
1/2
0
1/2
1/2 + 1/2
1/2
0
1/2
1/2
green
house
the
verde       casa           la
Normalize
rows to sum
to one to
estimate P(f | e)
1/2
1/2
0
1/4
1/2
1/4
0
1/2
1/2
green
house
the
verde       casa           la
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:282 -->
## Slide 282: BITS Pilani, Pilani Campus

Example cont.
green house
casa verde
green house
casa verde
the house
la casa
the house
la casa
1/2 X 1/4=1/8
1/2
1/2
0
1/4
1/2
1/4
0
1/2
1/2
green
house
the
verde       casa           la
Recompute
Alignment
Probabilities
P(a, f | e)
1/2 X 1/2=1/4
1/2 X 1/2=1/4 1/2 X 1/4=1/8
Normalize
to get
P(a | f, e)
3
1
8
/
3
8
/
1
=
3
2
8
/
3
4
/
1
=
3
2
8
/
3
4
/
1
=
3
1
8
/
3
8
/
1
=
Continue EM iterations until translation
parameters converge
Translation
Probabilities
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:283 -->
## Slide 283: BITS Pilani, Pilani Campus

Evaluating MT
• Human subjective evaluation is the best but is time-consuming and
expensive.
• Automated evaluation comparing the output to multiple human reference
translations is cheaper and correlates with human judgements.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:284 -->
## Slide 284: BITS Pilani, Pilani Campus

Human Evaluation of MT
•Ask humans to estimate MT output on several
dimensions.
• Fluency: Is the result grammatical, understandable, and
readable in the target language.
• Fidelity/faithfulness: Does the result correctly convey  the
information in the original source language.
• Adequacy/Acceptability:
• Human judgment on a fixed scale.
• Bilingual judges given source and target language.
• Monolingual judges given reference translation and MT result.
• Informativeness: Monolingual judges must answer
questions about the source sentence given only the MT
translation (task-based evaluation).
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:285 -->
## Slide 285: BITS Pilani, Pilani Campus

Picking a Good Translation
• A good translation should be faithful and correctly convey the
information and tone of the source sentence.
• It should also be fluent, grammatically well structured and readable in
the target language.
• Final objective:
)
(
fluency
)
,
(
ss
faithfulne
argmax
Target
T
T
S
T
Tbest

=
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:286 -->
## Slide 286: BITS Pilani, Pilani Campus

Faithfulness: P(F|E)
• Spanish:
• Maria no dió una bofetada a la bruja verde
• English candidate translations:
• Mary didn’t slap the green witch
• Mary not give a slap to the witch green
• The green witch didn’t slap Mary
• Mary slapped the green witch
• More faithful translations will be composed of phrases
that are high probability translations
• How ofen was “slapped” translated as “dió una bofetada” in
a large bitext (parallel English--Spanish corpus)
• We’ll need to align phrases and words to each other in bitext
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:287 -->
## Slide 287: BITS Pilani, Pilani Campus

Automatic Evaluation of MT
• Collect one or more human reference translations of the source.
• Compare MT output to these references.
• Score result based on similarity to them.
• Precision
• BLEU
• NIST
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:288 -->
## Slide 288: BITS Pilani, Pilani Campus

Precision
•The precision for candidate 1 is 2/7 (28.5%)
•The Precision for candidate 2 is 1(100%).
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:289 -->
## Slide 289: BITS Pilani, Pilani Campus

BLEU-Bilingual Evaluation Understudy
•Closer a machine translation is to a professional human
translation, the better it is
•Determine number of n-grams of various sizes that the
MT output shares with the reference translations.
• Reference translation is Human translation
• Candidate Translation is Machine translation
•Compute a modified precision measure of the n-grams
in MT result.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:290 -->
## Slide 290: BITS Pilani, Pilani Campus

BLEU-Bilingual Evaluation
Understudy
Step 1: For each n-gram in the candidate, we
count C(w) how many times it appears in the
candidate. Calculate total count
Step 2: For each n-gram define R(w) to be the
largest number of times the n-gram appears in
any of the references.
Step 3: Clip count: MIN(R(w), C(w)) where MIN is
the minimum of the two values.
Step 4: Bleu Score= Clip count / Total
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:291 -->
## Slide 291: BITS Pilani, Pilani Campus

Bleu- Example 1
R1: but thou shalt love thy neighbor as thyself
R2: but have love for your neighbor as for yourself
R3: but love your neighbors as you love yourself
C: but love other love friend for love yourself
Step 1: Count each n-gram occurrence in candidate
C(but) =1
C(love) =3
C(Other) =1
C(friend) =1
C(For) =1
C(Yourself) = 1
Total=8
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:292 -->
## Slide 292: BITS Pilani, Pilani Campus

Step 2: Reference Counts
R(but)=1
R(love)=2 [appears twice in R3]
R(other)=0
R(friend)=0
R(for)=2 [appears twice in R2]
R(yourself)=1
Step 3: Clip count
MIN(C(but), R(but))=MIN(1, 1)=1
MIN(C(love), R(love))=MIN(3, 2)=2
MIN(C(other), R(other))=MIN(1, 0)=0
MIN(C(friend), R(friend))=MIN(1,0)=0
MIN(C(for), R(for))=MIN(1, 2)=1
MIN(C(yourself), R(yourself))=MIN(1,1)=1
Total clip count=5
Step 4:
Bleu Score:= Total clip count / Total = 5/8
Bleu- Example 1
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:293 -->
## Slide 293: BITS Pilani, Pilani Campus

BLEU Example 2
Candidate 1 Unigram Precision:  5/6
Candidate 1: Mary no slap the witch green.
Ref 1: Mary did not slap the green witch.
Ref 2: Mary did not smack the green witch.
Ref 3: Mary did not hit a green sorceress.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:294 -->
## Slide 294: BITS Pilani, Pilani Campus

BLEU Example 2
Candidate 1 Bigram Precision:  1/5
Candidate 1: Mary no slap the witch green.
Ref 1: Mary did not slap the green witch.
Ref 2: Mary did not smack the green witch.
Ref 3: Mary did not hit a green sorceress.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:295 -->
## Slide 295: BITS Pilani, Pilani Campus

BLEU Example 3
Clip match count of  each n-gram to maximum
count of the n-gram in any single reference
translation
Ref 1: Mary did not slap the green witch.
Ref 2: Mary did not smack the green witch.
Ref 3: Mary did not hit a green sorceress.
Candidate 2: Mary did not give a smack to a green witch.
Candidate 2 Unigram Precision:  7/10
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:296 -->
## Slide 296: BITS Pilani, Pilani Campus

BLEU Example 3
Clip match count of  each n-gram to maximum
count of the n-gram in any single reference
translation
Ref 1: Mary did not slap the green witch.
Ref 2: Mary did not smack the green witch.
Ref 3: Mary did not hit a green sorceress.
Candidate 2: Mary did not give a smack to a green witch.
Candidate 2 Bigram Precision:  4/9
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:297 -->
## Slide 297: BITS Pilani, Pilani Campus

Modified N-Gram Precision
Average n-gram precision over all n-grams up to size N
(typically 3 or 4) using geometric mean.






−


−
−
−
=
corpus
C
C
corpus
C
C
n
p
gram
n
gram
n
clip
gram)
n
(
count
gram)
n
(
count
N
N
n
n
p
p

=
=
1
408
.0
5
1
6
5
2
=
=
p
Cand 1:
Cand 2:
558
.0
9
4
10
7
2
=
=
p
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:298 -->
## Slide 298: BITS Pilani, Pilani Campus

Brevity Penalty
•Use a penalty for translations that are shorter than the
reference translations.
•Define effective reference length, r, for each sentence
as the length of the reference sentence with the
largest number of n-gram matches.  Let  c be the
candidate sentence length.





=
−
r
c
e
r
c
BP
c
r
if
if
1
)
/
1
(
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:299 -->
## Slide 299: BITS Pilani, Pilani Campus

BLEU Score
Final BLEU Score:  BLEU = BP  p
Cand 1: Mary no slap the witch green.
Best Ref: Mary did not slap the green witch.
Cand 2: Mary did not give a smack to a green witch.
Best Ref: Mary did not smack the green witch.
846
.0
,7
,6
)
6
/
7
1
(
=
=
=
=
−
e
BP
r
c
345
.0
408
.0
846
.0
=

=
BLEU
1
,7
,
10
=
=
=
BP
r
c
558
.0
558
.0
1
=

=
BLEU
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:300 -->
## Slide 300: BITS Pilani, Pilani Campus

BLEU Score Issues
•BLEU has been shown to correlate with human
evaluation when comparing outputs from different
SMT systems.
•However, it is does not correlate with human
judgments when comparing SMT systems with
manually developed MT (Systran) or MT with human
translations.
•Other MT evaluation metrics have been proposed that
claim to overcome some of the limitations of BLEU.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:301 -->
## Slide 301: BITS Pilani, Pilani Campus

Neural MT: Seq2Seq & Attention
An encoder reads the source sentence into vector representations; a decoder
generates the target sentence word-by-word. Attention lets the decoder 'look
back' at relevant source words at each step.
Le
chat
dort
Encoder (source)
Attention
The
cat
sleeps
Decoder (target)
At each decoding step, attention weights tell the model which source words matter
most right now -- solving the 'long sentence' weakness of earlier RNN-only models.
Bahdanau et al. (2014) introduced attention; Google's GNMT
(2016) brought neural MT into large-scale production, cutting
translation errors substantially vs. SMT on major pairs.
6
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:302 -->
## Slide 302: BITS Pilani, Pilani Campus

Neural MT: The Encoder-
Decoder Model
• End-to-end translation with one network trained on parallel data.
• Encoder: compresses the source sentence into continuous vectors.
• Decoder: generates target tokens one at a time from the encoder and prior
outputs.
• Early models used RNNs and LSTMs; words become dense embeddings, not
discrete symbols.
• Bottleneck problem: one fixed-length vector struggles with long sentences,
motivating attention.
Source sentence
Encoder
Decoder
Target sentence
context vector
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:303 -->
## Slide 303: BITS Pilani, Pilani Campus

Neural Network
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:304 -->
## Slide 304: BITS Pilani, Pilani Campus

The Attention Mechanism
• Introduced by Bahdanau et al. (2015) to overcome the fixed-vector
bottleneck.
• Each decoding step computes a weighted sum over all encoder hidden
states.
• Attention weights score how relevant each source word is to the current
target word (soft alignment).
• The decoder can focus on different parts of the source, improving long
sentences.
• Self-attention relates positions within one sequence — the basis of the
Transformer.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:305 -->
## Slide 305: BITS Pilani, Pilani Campus

Neural Machine
Translation (NMT)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:306 -->
## Slide 306: BITS Pilani, Pilani Campus

Training NMT
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:307 -->
## Slide 307: BITS Pilani, Pilani Campus

Input Encoder-
Bidirectional RNN
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:308 -->
## Slide 308: BITS Pilani, Pilani Campus

Decoder (Step 1 of 2)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:309 -->
## Slide 309: BITS Pilani, Pilani Campus

Decoder (Step 2 of 2)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:310 -->
## Slide 310: BITS Pilani, Pilani Campus

Issues with Encoder-
Decoder
•A potential issue with this encoder-decoder
approach is that a neural network needs to
be able to compress all the necessary
information of a source sentence into a
fixed-length vector.
•This makes it difficult to cope with long
sentences, with performance deteriorating
rapidly as input length increases.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:311 -->
## Slide 311: BITS Pilani, Pilani Campus

Bottleneck
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:312 -->
## Slide 312: BITS Pilani, Pilani Campus

Attention
•Attention provides a solution to the
bottleneck problem.
•Core idea: on each step of the decoder,
use direct connection to the encoder to
focus on a particular part of the source
sequence
•First we will show via diagram (no
equations), then we will show with
equations
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:313 -->
## Slide 313: BITS Pilani, Pilani Campus

Attention (Step 1 of 5)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:314 -->
## Slide 314: BITS Pilani, Pilani Campus

Attention (Step 2 of 5)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:315 -->
## Slide 315: BITS Pilani, Pilani Campus

Attention (Step 3 of 5)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:316 -->
## Slide 316: BITS Pilani, Pilani Campus

Attention (Step 4 of 5)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:317 -->
## Slide 317: BITS Pilani, Pilani Campus

Attention (Step 5 of 5)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:318 -->
## Slide 318: BITS Pilani, Pilani Campus

Training Phase
Comparing predicted word with actual
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:319 -->
## Slide 319: BITS Pilani, Pilani Campus

The Transformer Architecture
Introduced in "Attention Is All You Need" (Vaswani et al., 2017), Transformers
replaced recurrence entirely with self-attention -- enabling massive parallelization
and better long-range context modeling.
•
Self-attention: every word attends to every other word directly
•
Multi-head attention captures different relationship types in parallel
•
Positional encodings preserve word order without recurrence
•
Fully parallelizable training -- dramatically faster than RNNs
Encoder Stack
N× layers
Self-Attn + FFN
N× layers
Decoder Stack
N× layers
Masked Attn + FFN
N× layers
Why It Matters:
The Transformer became the foundation for nearly every modern MT and LLM system -- including Google Translate's current models, DeepL, and
GPT/Claude-style translation.
7
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:320 -->
## Slide 320: BITS Pilani, Pilani Campus

Batching
•Already large degree of parallelism
– most computations on vectors, matrices
– efficient implementations for CPU and GPU
• Further parallelism by batching
•– processing several sentence pairs at once
• Typical batch sizes 50–100 sentence pairs
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:321 -->
## Slide 321: BITS Pilani, Pilani Campus

Batching
•Sort sentences by length, break up into mini-batches
•Example: Maxi-batch 1600 sentence pairs, mini-batch 80
sentence pairs
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:322 -->
## Slide 322: BITS Pilani, Pilani Campus

Organization of training
• Shuffle corpus
• Break into maxi-batches
• Break up each maxi-batch into mini-batches
• Process mini-batch, update parameters
• Once done, repeat
• Typically 5-15 epochs needed (passes through
entire training corpus
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:323 -->
## Slide 323: BITS Pilani, Pilani Campus

Deep network models
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:324 -->
## Slide 324: BITS Pilani, Pilani Campus

Inference
•Given a trained model
... we now want to translate test sentences
• We only need execute the ”forward” step in
the computation graph
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:325 -->
## Slide 325: BITS Pilani, Pilani Campus

Word Prediction
(Step 1 of 7)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:326 -->
## Slide 326: BITS Pilani, Pilani Campus

Selected word
(Step 2 of 7)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:327 -->
## Slide 327: BITS Pilani, Pilani Campus

Select the best word (Step
3 of 7)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:328 -->
## Slide 328: BITS Pilani, Pilani Campus

Select second and third
best (Step 4 of 7)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:329 -->
## Slide 329: BITS Pilani, Pilani Campus

Select best continuation
(Step 5 of 7)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:330 -->
## Slide 330: BITS Pilani, Pilani Campus

Beam Search
(Step 6 of 7)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:331 -->
## Slide 331: BITS Pilani, Pilani Campus

Best path (Step 7 of 7)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:332 -->
## Slide 332: BITS Pilani, Pilani Campus

Combine predictions
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:333 -->
## Slide 333: BITS Pilani, Pilani Campus

Ensemble Methods
•Surprisingly reliable method in machine
learning
•Long history, many variants: bagging,
ensemble, model averaging, system
combination, ...
•Works because errors are random, but correct
decisions unique
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:334 -->
## Slide 334: BITS Pilani, Pilani Campus

Right to left and left to
right generation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:335 -->
## Slide 335: BITS Pilani, Pilani Campus

Reranking
•Train both L2R and R2L model
•Score sentences with both ⇒ use both left and
right context during translation
•Only possible once full sentence produced → re-
ranking
1. generate n-best list with L2R model
2. score candidates in n-best list with R2L
model
3. chose translation with best average score
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:336 -->
## Slide 336: BITS Pilani, Pilani Campus

MT - Large Language Models
• LLMs translate through prompting, often without dedicated parallel
training data.
• Strong on fluency, context, and idioms, rivaling or surpassing specialized
NMT on high-resource pairs.
• Enable document-level translation, style control, and few-shot in-context
examples.
• Still trail dedicated systems on many low-resource languages.
• New risk: hallucination, fluent output that is unfaithful to the source.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:337 -->
## Slide 337: BITS Pilani, Pilani Campus

LLM-Based Machine Translation
Large Language Models trained on massive multilingual text can translate via
prompting -- often rivaling or exceeding dedicated MT systems, especially with few-
shot examples or instructions.
Zero-shot
"Translate to
Spanish: ..."
Few-shot
Show 2-3 example
pairs, then ask for
translation
Document-level
Whole-document
context improves
coherence &
terminology
Style-controlled
"...in a formal
tone" / "...for a
10-year-old"
GPT-4, Claude, and Gemini are used directly for translation tasks;
specialized models like Meta's NLLB-200 and Google's MADLAD-
400 focus on broad multilingual coverage rather than chat.
8
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:338 -->
## Slide 338: BITS Pilani, Pilani Campus

From Source to Target
English -> French translation, as a modern NMT system would process it:
Tokenize
"The early bird
catches the
worm" ->
subword tokens
Encode
Transformer
encoder builds
contextual vectors
for each token
Attend & Decode
Decoder generates
French tokens,
attending to relevant
source positions
Detokenize
Subwords merged
into: "L'avenir
appartient à ceux
qui se lèvent tôt"*
*Idiomatic translation -- a literal rendering would be far less natural. This is why fluency-
aware models outperform pure dictionary lookups.
The system never "looks up" the idiom -- it learned the mapping
statistically from millions of sentence pairs during training.
10
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:339 -->
## Slide 339: BITS Pilani, Pilani Campus

Comparing the Five Approaches
Approach
Data Needs
Fluency
Scalability
Typical Use Today
Rule-Based
None (rules)
Low
Poor
Niche / legacy domains
Statistical (SMT)
Large parallel corpora
Medium
Medium
Largely superseded
Neural Seq2Seq
Large parallel corpora
High
Medium
Superseded by
Transformers
Transformer NMT
Very large corpora
Very High
High
Production MT engines
LLM-Based
Massive multilingual
pretraining
Very High
Very High
General-purpose + niche
tasks
The field moved from linguistics-driven rules, to statistics, to learned representations, to general-purpose language understanding.
9
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:340 -->
## Slide 340: BITS Pilani, Pilani Campus

Is Machine Translation
solved?
Nope!
•Many difficulties remain:
•Out-of-vocabulary words
•Domain mismatch between train and test data
•Maintaining context over longer text
•Low-resource language pairs
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:341 -->
## Slide 341: BITS Pilani, Pilani Campus

•
Using common sense is still hard
•
Idioms are difficult to translate
•
Ex: Break a leg means “good luck”
Is Machine Translation
solved?
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:342 -->
## Slide 342: BITS Pilani, Pilani Campus

NMT picks up biases in training data
Is Machine Translation
solved?
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:343 -->
## Slide 343: BITS Pilani, Pilani Campus

Uninterpretable systems do strange things
Is Machine Translation
solved?
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:344 -->
## Slide 344: BITS Pilani, Pilani Campus

NMT Advantages
Compared to SMT, NMT has many advantages:
• Better performance
• More fluent
• Better use of context
• Better use of phrase similarities
• A single neural network to be optimized end-to-end
• No subcomponents to be individually optimized
• Requires much less human engineering effort
• No feature engineering
• Same method for all language pairs
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:345 -->
## Slide 345: BITS Pilani, Pilani Campus

NMT Disadvantages
•NMT is less interpretable
•Hard to debug
•NMT is difficult to control
•For example, can’t easily specify rules or
guidelines for translation
•Safety concerns
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:346 -->
## Slide 346: BITS Pilani, Pilani Campus

NMT Evaluation Metrics -
BERTScore
•Encode candidate and reference sentences
using BERT.
•Compute token-level cosine similarity between
embeddings.
•For each token, find the best-matching token in
the other sentence.
Aggregate similarities to compute:
•Precision (P)
•Recall (R)
•F1 score
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:347 -->
## Slide 347: BITS Pilani, Pilani Campus

BERTScore Computation
•C= candidate tokens
•R = reference tokens
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:348 -->
## Slide 348: BITS Pilani, Pilani Campus

BERTScore Example
Simple Example
Reference:
The cat is sitting on the mat.
Candidate:
A cat is resting on a rug.
•BLEU score → Low (few exact matches)
•BERTScore → High (cat≈cat, sitting≈resting, mat≈rug)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:349 -->
## Slide 349: BITS Pilani, Pilani Campus

Open Challenges in
Machine Translation
• Faithfulness: detecting and preventing hallucinated, fluent-but-wrong
translations.
• Low-resource coverage: quality remains uneven across languages and
domains.
• Domain adaptation: legal, medical, and technical text need targeted data
and terminology control.
• Discourse and context: resolving pronouns, gender, and coherence beyond
the sentence.
• Evaluation: automatic metrics correlate only imperfectly with human
judgment.
• Bias and ethics: training data can encode and amplify social biases.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:350 -->
## Slide 350: BITS Pilani, Pilani Campus

Indic Machine Translation?
Automatic conversion of text/speech from Indian
language to another languae
Be the change you want to see in the world
वह परिवततन बनो जो संसाि में िेखना चाहते हो
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:351 -->
## Slide 351: BITS Pilani, Pilani Campus

NLP for 22 constitutional languages
Ref: AI4Bharat Tutorial
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:352 -->
## Slide 352: BITS Pilani, Pilani Campus

Challenges in Indian Language translation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:353 -->
## Slide 353: BITS Pilani, Pilani Campus

Challenges in Indian Language translation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:354 -->
## Slide 354: BITS Pilani, Pilani Campus

Ambiguity in translation
English pronouns
he, she, it
Hindi pronoun
vaha
He is going to Delhi     ==>
vaha dilli jaa rahaa hai
She is going to Delhi   ==>
vaha dillii jaa rahii hai
It broke            ==>
vaha TuuTa ??
Information does not always map fully from one language into another
Conceptual worlds may be different
Gender Information
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:355 -->
## Slide 355: BITS Pilani, Pilani Campus

Modern NMT
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:356 -->
## Slide 356: BITS Pilani, Pilani Campus

Scalability Challenges
Ref: AI4Bharat Tutorial at ICON 2021, Dec 2021
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:357 -->
## Slide 357: BITS Pilani, Pilani Campus

How to solve data problem
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:358 -->
## Slide 358: BITS Pilani, Pilani Campus

Parallel Corpora Collection for
11 Indic Languages
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:359 -->
## Slide 359: BITS Pilani, Pilani Campus

Mining from Machine Readable Sources
•
Identified 12 websites which publish content in
multiple Indian languages
DriveSpark, OneIndia, NativePlanet, MyKhel,
Newsonair, DW, TimesofIndia, IndianExpress,
GoodReturns, CatchNews, DD National
•
Identified 2 Educational sources
NPTEL, Khan Academy
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:360 -->
## Slide 360: BITS Pilani, Pilani Campus

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:361 -->
## Slide 361: BITS Pilani, Pilani Campus

ML Approach
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:362 -->
## Slide 362: BITS Pilani, Pilani Campus

Distributed Representations
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:363 -->
## Slide 363: BITS Pilani, Pilani Campus

Deep Learning Pipeline
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:364 -->
## Slide 364: BITS Pilani, Pilani Campus

Represent semantically similar language
artifacts in the same vector space
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:365 -->
## Slide 365: BITS Pilani, Pilani Campus

Represent semantically similar language
artifacts in the same vector space
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:366 -->
## Slide 366: BITS Pilani, Pilani Campus

Multilinguality
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:367 -->
## Slide 367: BITS Pilani, Pilani Campus

Encoder Decoder Model
Image source- http://www.iitp.ac.in/~shad.pcs15/data/nmt-rudra.pdf
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:368 -->
## Slide 368: BITS Pilani, Pilani Campus

Embed - Encode - Attend - Decode Paradigm
e1
e2
e3
e4
s1
s2
s3
s0
o1
I
read
the
book
o2
o3
o4
Attention
Network
Decoder
मैंने
ककताब
पढ़
Embedding
Encoder
ली
Annotation
Vector
(Bahdanau et al, 2015)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:369 -->
## Slide 369: BITS Pilani, Pilani Campus

Encoder Decoder Architecture for Indic MT
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:370 -->
## Slide 370: BITS Pilani, Pilani Campus

Sample from
Parallel
Corpora
Combine
Parallel
Corpora
C1
C2
C1’
C2’
C1’
C2’
Train
Train
Finetune
C2
C1
Model for C2
Model tuned for
C1
Method 1
Method 2
Training Multilingual NMT systems
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:371 -->
## Slide 371: BITS Pilani, Pilani Campus

Training multilingual NMT
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:372 -->
## Slide 372: BITS Pilani, Pilani Campus

Zero shot translation to English
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:373 -->
## Slide 373: BITS Pilani, Pilani Campus

Zero shot translation between
Indian Languages
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:374 -->
## Slide 374: BITS Pilani, Pilani Campus

Malayalam to English Translation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:375 -->
## Slide 375: BITS Pilani, Pilani Campus

Related Languages
Related by Genealogy
Related by Contact
Language Families
Dravidian, Indo-European, Turkic
(Jones, Rasmus, Verner, 18th & 19th centuries, Raymond ed. (2005))
Linguistic Areas
Indian Subcontinent,
Standard Average
European
(Trubetzkoy, 1923)
Related languages may not belong to the same language family! 13
9
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:376 -->
## Slide 376: BITS Pilani, Pilani Campus

Naturally, lot of communication between such languages
(government, social, business needs)
Most translation requirements also involves related languages
Between related languages
Hindi-Malayalam
Marathi-Bengali
Czech-Slovak
Related languages  ⇐⇒ Link languages
Kannada,Gujarati ⇒ English
English ⇒  Tamil,Telugu
We want to be able to handle a large number of such languages
e.g.30+ languages with a speaker population of 1 million + in the Indian subcontinent
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:377 -->
## Slide 377: BITS Pilani, Pilani Campus

Transfer learning works best
for related languages
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:378 -->
## Slide 378: BITS Pilani, Pilani Campus

Key Similarities between
related languages
भािताच्या स्वातंत्र्यदिनाननममत्त अमेरिकेतील लॉस एन्जल्स शहिात कायतक्रम
आयोजजत किण्यात आला
bhAratAcyA svAta.ntryadinAnimitta ameriketIla lOsa enjalsa shaharAta kAryakrama Ayojita karaNyAta AlA
भािता च्या स्वातंत्र्य दिना ननममत्त अमेरिके तील लॉस एन्जल्स शहिा त कायतक्रम
आयोजजत किण्यात आला
bhAratA cyA svAta.ntrya dinA nimitta amerike tIla lOsa enjalsa shaharA ta kAryakrama Ayojita karaNyAta AlA
भाित के स्वतंत्रता दिवस के अवसि पि अमिीका के लॉस एन्जल्स शहि में कायतक्रम
आयोजजत ककया गया
bhArata ke svata.ntratA divasa ke avasara para amarIkA ke losa enjalsa shahara me.n kAryakrama Ayojita kiyA gayA
Marathi
Marathi
segmented
Hindi
Lexical: share significant vocabulary (cognates & loanwords)
Morphological: correspondence between suffixes/post-positions
Syntactic: share the same basic word order
14
2
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:379 -->
## Slide 379: BITS Pilani, Pilani Campus

Key Similarities between
related languages
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:380 -->
## Slide 380: BITS Pilani, Pilani Campus

Multilinguality
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:381 -->
## Slide 381: BITS Pilani, Pilani Campus

NN Models
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:382 -->
## Slide 382: BITS Pilani, Pilani Campus

IndicLLM
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:383 -->
## Slide 383: BITS Pilani, Pilani Campus

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:384 -->
## Slide 384: BITS Pilani, Pilani Campus

Monolingual Corpora collection
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:385 -->
## Slide 385: BITS Pilani, Pilani Campus

Multilingual Word Embedding
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:386 -->
## Slide 386: BITS Pilani, Pilani Campus

Creation of IndicGlue
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:387 -->
## Slide 387: BITS Pilani, Pilani Campus

Named Entity Recognition
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:388 -->
## Slide 388: BITS Pilani, Pilani Campus

Train Indic BART
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:389 -->
## Slide 389: BITS Pilani, Pilani Campus

Script Unification
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:390 -->
## Slide 390: BITS Pilani, Pilani Campus

IndicBART Training
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:391 -->
## Slide 391: BITS Pilani, Pilani Campus

Methods for creating training data
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:392 -->
## Slide 392: BITS Pilani, Pilani Campus

Methods for creating training data
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:393 -->
## Slide 393: BITS Pilani, Pilani Campus

Indic MT Today (2023–
2026)
From neural MT to large language models and national-
scale infrastructure
Open multilingual models (IndicTrans2), Indic LLMs (Airavata, Sarvam,
Krutrim), and Bhashini now translate across all 22 scheduled Indian languages
in real-world deployments.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:394 -->
## Slide 394: BITS Pilani, Pilani Campus

Updated Approaches:
Open Neural MT
•
IndicTrans2 (AI4Bharat, 2023): first
open-source Transformer NMT covering
all 22 scheduled languages; ~1.1B
parameters, MIT-licensed.
•
Script unification: shared modeling across
scripts boosts transfer learning for low-
resource languages (Kashmiri, Manipuri,
Sindhi, Santali).
•
Bigger, cleaner data: trained on BPCC,
the largest publicly available Indic parallel
corpus (built on Samanantar).
•
State-of-the-art quality: leads the IN22
and FLORES benchmarks (BLEU) across
high- and low-resource pairs.
•
Speech and deployment: Whisper +
IndicTrans2 cascades enable speech
translation; the model powers Bhashini's
translation APIs.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:395 -->
## Slide 395: BITS Pilani, Pilani Campus

The Indic LLM Wave
•
Airavata (AI4Bharat, 2024): Hindi
instruction-tuned LLM for open-ended
generation, translation, and Q&A.
•
Sarvam-1 (2024): 2B-parameter model
built ground-up for 10 Indian languages
with efficient Indic tokenization.
•
Krutrim-2 (2025): 12B sovereign Indic
LLM that outperforms much larger
models on Indic-language tasks.
•
BharatGPT (CoRover): multilingual
conversational AI deployed in enterprise
and citizen services at over a billion-user
scale.
•
Shared techniques: continued pre-
training, instruction tuning, script
unification, and low-rank adaptation
(LoRA).
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:396 -->
## Slide 396: BITS Pilani, Pilani Campus

Bhashini: National MT
Infrastructure
•
National mission: India's National
Language Translation Mission under
MeitY, launched in July 2022.
•
Real-time services: text translation,
ASR, TTS, and speech-to-speech across
all 22 scheduled languages.
•
Scale: 300+ AI models serving roughly
100 million monthly inferences through
unified open APIs.
•
Open ecosystem: crowdsourced data via
Bhasha Daan, plus open models and
datasets for developers and startups.
•
Mission impact: language-inclusive
digital access for India's "next billion"
users.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:397 -->
## Slide 397: BITS Pilani, Pilani Campus

Real-World Use Cases:
Public Services
•
Judiciary – SUVAS: AI-assisted
translation of Supreme Court judgments
into vernacular languages; ~36,000
judgments targeted.
•
Healthcare: Bhashini integrated into
eSanjeevani and the Ayushman Bharat
Digital Mission across 22 languages.
•
Agriculture: vernacular AI advisories
let farmers access guidance and schemes
in their own language.
•
Education: translating NPTEL lectures
and open courseware into Indian
languages for wider reach.
•
Governance: citizen-service and
grievance portals delivered in local
languages.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:398 -->
## Slide 398: BITS Pilani, Pilani Campus

Real-World Use Cases:
Industry & Outlook
•
E-commerce: Flipkart product Q&A
translation and vernacular shopping for
Tier-2/3 users (also Amazon, Meesho,
Myntra).
•
Speech & media: captioning, dubbing,
and voice assistants delivering content in
Indian languages.
•
Customer support: multilingual
chatbots and WhatsApp assistants for
banking, travel, and public services.
•
Takeaway: open NMT (IndicTrans2) +
Indic LLMs + Bhashini APIs now make
production-grade Indic MT widely
accessible.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:399 -->
## Slide 399: BITS Pilani

Pilani Campus
BITS Pilani
Pilani Campus
BITS Pilani
Pilani Campus
Natural Language
Processing Applications
Dr. Chetana Gavankar, Ph.D,
IIT Bombay-Monash University Australia
Chetana.gavankar@pilani.bits-pilani.ac.in
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:400 -->
## Slide 400: BITS Pilani, Pilani Campus

Information Extraction (IE)
2
• Identify specific pieces of information (data) in a
unstructured or semi-structured textual document.
• Transform unstructured information in a corpus of
documents or web pages into a structured database.
• Applied to different types of text:
• Newspaper articles
• Web pages
• Scientific articles
• Newsgroup messages
• Classified ads
• Medical notes
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:401 -->
## Slide 401: BITS Pilani, Pilani Campus

Information Extraction (IE)
•
Identify specific pieces of information (data) in
an unstructured or semi-structured text
•
Transform unstructured information in a corpus
of texts or web pages into a structured
database (or templates)
•
Applied to various types of text, e.g.
•
Newspaper
articles
•
Scientific
articles
•
Web pages
Source: J. Choi, CSE842, MSU
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:402 -->
## Slide 402: BITS Pilani, Pilani Campus

Adapted from slide by William Cohen
What is Information Extraction
Filling slots in a database from sub-segments of text.
As a task:
October 14, 2002, 4:00 a.m. PT
For years, Microsoft Corporation CEO Bill
Gates railed against the economic philosophy
of open-source software with Orwellian fervor,
denouncing its communal licensing as a
"cancer" that stifled technological innovation.
Today, Microsoft claims to "love" the open-
source concept, by which software code is
made public to encourage improvement and
development by outside programmers. Gates
himself says Microsoft will gladly disclose its
crown jewels--the coveted code behind the
Windows operating system--to select
customers.
"We can be open source. We love the concept
of shared source," said Bill Veghte, a
Microsoft VP. "That's a super-important shift
for us in terms of code access.“
Richard Stallman, founder of the Free
Software Foundation, countered saying…
NAME              TITLE   ORGANIZATION
Bill Gates        CEO      Microsoft
Bill Veghte       VP       Microsoft
Richard Stallman  founder  Free Soft..
IE
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:403 -->
## Slide 403: BITS Pilani, Pilani Campus

Adapted from slide by William Cohen
What is Information Extraction
Information Extraction =
segmentation + classification + association
A family
of techniques:
October 14, 2002, 4:00 a.m. PT
For years, Microsoft Corporation CEO Bill
Gates railed against the economic philosophy
of open-source software with Orwellian fervor,
denouncing its communal licensing as a
"cancer" that stifled technological innovation.
Today, Microsoft claims to "love" the open-
source concept, by which software code is
made public to encourage improvement and
development by outside programmers. Gates
himself says Microsoft will gladly disclose its
crown jewels--the coveted code behind the
Windows operating system--to select
customers.
"We can be open source. We love the concept
of shared source," said Bill Veghte, a
Microsoft VP. "That's a super-important shift
for us in terms of code access.“
Richard Stallman, founder of the Free
Software Foundation, countered saying…
Microsoft Corporation
CEO
Bill Gates
Microsoft
Gates
Microsoft
Bill Veghte
Microsoft
VP
Richard Stallman
founder
Free Software Foundation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:404 -->
## Slide 404: BITS Pilani, Pilani Campus

Adapted from slide by William Cohen
What is Information Extraction
Information Extraction =
segmentation + classification + association
A family
of techniques:
October 14, 2002, 4:00 a.m. PT
For years, Microsoft Corporation CEO Bill
Gates railed against the economic philosophy
of open-source software with Orwellian fervor,
denouncing its communal licensing as a
"cancer" that stifled technological innovation.
Today, Microsoft claims to "love" the open-
source concept, by which software code is
made public to encourage improvement and
development by outside programmers. Gates
himself says Microsoft will gladly disclose its
crown jewels--the coveted code behind the
Windows operating system--to select
customers.
"We can be open source. We love the concept
of shared source," said Bill Veghte, a
Microsoft VP. "That's a super-important shift
for us in terms of code access.“
Richard Stallman, founder of the Free
Software Foundation, countered saying…
Microsoft Corporation
CEO
Bill Gates
Microsoft
Gates
Microsoft
Bill Veghte
Microsoft
VP
Richard Stallman
founder
Free Software Foundation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:405 -->
## Slide 405: BITS Pilani, Pilani Campus

7
A Typical IE Processing Pipeline
Named Entity Recognition (NER) &
Shallow Parsing
Reference Resolution
Relation Detection & Classification
Event Detection & Classification
Template Filling
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:406 -->
## Slide 406: BITS Pilani, Pilani Campus

Adapted from slide by William Cohen
Landscape of IE Tasks:
Degree of Formatting
Grammatical sentences
and some formatting & links
Text paragraphs
without formatting
Astro Teller is the CEO and co-founder of
BodyMedia. Astro holds a Ph.D. in Artificial
Intelligence from Carnegie Mellon University,
where he was inducted as a national Hertz fellow.
His M.S. in symbolic and heuristic computation
and B.S. in computer science are from Stanford
University. His work in science, literature and
business has appeared in international media from
the New York Times to CNN to NPR.
Non-grammatical snippets,
rich formatting & links
Tables
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:407 -->
## Slide 407: BITS Pilani, Pilani Campus

Information Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:408 -->
## Slide 408: BITS Pilani, Pilani Campus

Information Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:409 -->
## Slide 409: BITS Pilani, Pilani Campus

Low level Information Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:410 -->
## Slide 410: BITS Pilani, Pilani Campus

Named Entity Recognition (NER)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:411 -->
## Slide 411: BITS Pilani, Pilani Campus

13
Variations and Ambiguity in NE
• Variation of NEs.
• Manmohan Singh,  Manmohan, Dr. Manmohan Singh
• Ambiguity of NE types:
• 1945 (date vs. time)
• Washington (location vs. person)
• May (person vs. month)
• Tata (person vs. organization)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:412 -->
## Slide 412: BITS Pilani, Pilani Campus

More complex problems
in NER
Issues of style, structure, domain, genre etc.
• Punctuation, spelling, spacing, formatting, ….all have
an impact
Dept. of Computing and Information Science
Manchester Metropolitan University
Manchester
United Kingdom
> Tell me more about Leonardo
> Da Vinci
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:413 -->
## Slide 413: BITS Pilani, Pilani Campus

Problems in NE Task
Definition
• Category definitions are intuitively quite clear, but
there are many grey areas.
• Many of these grey area are caused by
metonymy.
Person vs. Artefact
Organisation vs. Location
Company vs. Artefact
Location vs. Organisation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:414 -->
## Slide 414: BITS Pilani, Pilani Campus

NER Approaches
•
Rule Based
•
Machine learning based
•
Neural Network
•
BiLSTM
•
BiLSTM-CRF
•
Transformer (BERT based)
•
Large Language Model
•
Agentic AI
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:415 -->
## Slide 415: BITS Pilani, Pilani Campus

Rule Based NER
Uses manually written linguistic rules and regular expressions.
Example Rules
Words beginning with "Mr.", "Dr.", "Prof." → Person
DD/MM/YYYY → Date
₹ followed by numbers → Money
Example:
Dr. Abdul Kalam
Rule:
Dr. + Capitalized Word → PERSON
Advantages
No training data required
Easy for small domains
Highly interpretable
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:416 -->
## Slide 416: BITS Pilani, Pilani Campus

ML Sequence model Approach
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:417 -->
## Slide 417: BITS Pilani, Pilani Campus

Encoding classes for
sequence labeling
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:418 -->
## Slide 418: BITS Pilani, Pilani Campus

Features of sequence labeling
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:419 -->
## Slide 419: BITS Pilani, Pilani Campus

21
Named Entity Recognition
Word              POS  Chunk  EntityType
IE by statistical sequence labeling approach
IOB notation
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:420 -->
## Slide 420: BITS Pilani, Pilani Campus

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:421 -->
## Slide 421: BITS Pilani, Pilani Campus

23
Biological NER (cont.)
• NER in this domain is particularly difficult
because of the various forms which the names
can take:
e.g. “insulin”, “ether a go-go”, “breast cancer
associated 1”
• Long names (thus multi-token boundary detection is needed)
• Spelling/typographical variations
• Abbreviations, symbols
• (Of course) Ambiguity (common meaning or domain concepts)
• Extracted NEs are often mapped to biomedical
ontologies (e.g. Gene Ontology, UMLS)
Source: Jurafsky & Martin “Speech and Language Processing”
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:422 -->
## Slide 422: BITS Pilani, Pilani Campus

Sequence Problems
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:423 -->
## Slide 423: BITS Pilani, Pilani Campus

MEMM: POS Tagging
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:424 -->
## Slide 424: BITS Pilani, Pilani Campus

MEMM: Inference
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:425 -->
## Slide 425: BITS Pilani, Pilani Campus

MEMM: Greedy Inference
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:426 -->
## Slide 426: BITS Pilani, Pilani Campus

Conditional Random Field (CRF)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:427 -->
## Slide 427: BITS Pilani, Pilani Campus

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:428 -->
## Slide 428: BITS Pilani, Pilani Campus

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:429 -->
## Slide 429: BITS Pilani, Pilani Campus

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:430 -->
## Slide 430: BITS Pilani, Pilani Campus

Bi-LSTM CRF
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:431 -->
## Slide 431: BITS Pilani, Pilani Campus

LLM based
LLM models like GPT, Llama ,Gemini,
Claude, Mistral
Advantages
Few-shot learning
Zero-shot learning
No retraining required
Limitations
Hallucination
Higher inference cost
Less consistent than fine-tuned models
on benchmark datasets
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:432 -->
## Slide 432: BITS Pilani, Pilani Campus

Retrieval-Augmented (RAG) NER
Suitable for specialized domains where external
knowledge is important.
Workflow
Input -> Retriever  -> Knowledge Base -> LLM ->
Entity Extraction
Example
•
Hospital notes -> Medical knowledge base ->
•
Identify
•
Rare diseases
•
Drugs
•
Procedures
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:433 -->
## Slide 433: BITS Pilani, Pilani Campus

Agentic Workflow
An AI agent coordinates multiple tools to improve
extraction quality.
Example workflow
Document -> NER Agent -> Knowledge Graph ->
Validation Agent -> Database Update
Applications
Contract analysis
Hospital documentation
Financial compliance
Scientific literature mining
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:434 -->
## Slide 434: BITS Pilani, Pilani Campus

Slide by Chris Manning, based on slides by others
Evaluating NER
• Score on held-out annotated test data (e.g. CoNLL-2003) at the entity
(span) level, not per token.
• Count over all predicted and gold entities:
• TP = predicted entities matching a gold entity in span and type
• FP = predicted entities with no matching gold entity
• FN = gold entities the system missed
• Precision = TP / (TP + FP)     Recall = TP / (TP + FN)
• F1 = 2 · Precision · Recall / (Precision + Recall)  — harmonic mean
(headline metric)
• Aggregating and matching:
• Micro-F1 pools all entities; macro-F1 averages per-type F1 equally
• Exact match (CoNLL) needs span and type correct; relaxed schemes
(MUC, SemEval) give partial credit
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:435 -->
## Slide 435: BITS Pilani, Pilani Campus

Slide by Chris Manning, based on slides by others
Evaluating IE Accuracy
• Always evaluate performance on independent, manually-
annotated test data not used during system development.
• Measure for each test document:
• Total number of correct extractions in the solution template: N
• Total number of slot/value pairs extracted by the system: E
• Number of extracted slot/value pairs that are correct (i.e. in the
solution template): C
• Compute average value of metrics adapted from IR:
• Recall = C/N
• Precision = C/E
• F-Measure = Harmonic mean of recall and precision
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:436 -->
## Slide 436: BITS Pilani, Pilani Campus

Precision, Recall, F1 for NER
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:437 -->
## Slide 437: BITS Pilani, Pilani Campus

// NER EVALUATION
// 3 / 7
NER: Span-Level vs. Token-Level
Example
“Google acquired YouTube in 2006.”
Gold
[Google:ORG]  [YouTube:ORG]  [2006:DATE]
Pred
[Google:ORG]  [YouTube:PRODUCT]  [2006:DATE]
TP=2   FP=1   FN=1   →   F1 = 0.667
“YouTube” tagged PRODUCT instead of ORG — one type mismatch is one full error under strict span match.
Boundary Mismatch
Gold span
“New York City”
Predicted span
“New York”
Result: Fail
Exact span-match scoring requires identical boundaries — a
partial overlap still counts as zero credit.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:438 -->
## Slide 438: BITS Pilani, Pilani Campus

Extracting relations
from text
• Company report: “International Business Machines Corporation
(IBM or the company) was incorporated in the State of New York on June
16, 1911, as the Computing-Tabulating-Recording Co. (C-T-R)…”
• Extracted Complex Relation:
Company-Founding
Company
IBM
Location
New York
Date
June 16, 1911
Original-Name
Computing-Tabulating-Recording Co.
• But we will focus on the simpler task of extracting
relation triples
Founding-year(IBM, 1911)
Founding-location(IBM, New York)
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:439 -->
## Slide 439: BITS Pilani, Pilani Campus

Automated Content
Extraction (ACE)
• Physical-Located            PER-GPE
He was in Tennessee
• Part-Whole-Subsidiary  ORG-ORG
XYZ, the parent company of ABC
• Person-Social-Family     PER-PER
John’s wife Yoko
• Org-AFF-Founder           PER-ORG
Steve Jobs, co-founder of Apple…
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:440 -->
## Slide 440: BITS Pilani, Pilani Campus

UMLS: Unified Medical
Language System
• 134 entity types, 54 relations
Injury
disrupts
Physiological Function
Bodily Location
location-of
Biologic Function
Anatomical Structure           part-of
Organism
Pharmacologic Substance    causes
Pathological Function
Pharmacologic Substance    treats
Pathologic Function
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:441 -->
## Slide 441: BITS Pilani, Pilani Campus

Ontological relations
• IS-A (hypernym): subsumption between classes
• Giraffe IS-A ruminant IS-A ungulate IS-A
mammal IS-A vertebrate IS-A animal…
• Instance-of: relation between individual and class
• San Francisco instance-of    city
Examples from the WordNet Thesaurus
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:442 -->
## Slide 442: BITS Pilani, Pilani Campus

Patterns for Relation
Extraction
• Hand-written rules for relation extraction were
used in MUC (such as the Fastus system)
• Recently there has been a renewed wide
interest in learning rules for relation extraction
focused on precision
• The presumption is that interesting information
occurs many times on the web, with different
contexts
• e.g., how many times does "Barack Obama is the 44th
President of the United States" occur on the web?
• Focusing on high precision is reasonable because
the high redundancy will allow us to deal with recall
44
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:443 -->
## Slide 443: BITS Pilani, Pilani Campus

How to build relation extractors
1.
Hand-written patterns
2.
Supervised machine learning
3.
Semi-supervised and unsupervised
•
Bootstrapping (using seeds)
•
Distant supervision
•
Unsupervised learning from the web
4. Deep Learning
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:444 -->
## Slide 444: BITS Pilani, Pilani Campus

Rules for extracting IS-A
relation
Early intuition from Hearst (1992)
• “Agar is a substance prepared from a mixture of
red algae, such as Gelidium, for laboratory or
industrial use”
• What does Gelidium mean?
• How do you know?`
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:445 -->
## Slide 445: BITS Pilani, Pilani Campus

Hearst’s Patterns for extracting IS-A
relations
(Hearst, 1992):   Automatic Acquisition of Hyponyms
“Y such as X ((, X)* (, and|or) X)”
“such Y as X”
“X or other Y”
“X and other Y”
“Y including X”
“Y, especially X”
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:446 -->
## Slide 446: BITS Pilani, Pilani Campus

Hearst’s Patterns for extracting IS-A
relations
Hearst pattern
Example occurrences
X and other Y
...temples, treasuries, and other important civic
buildings.
X or other  Y
Bruises, wounds, broken bones or other
injuries...
Y such as X
The bow lute, such as the Bambara ndang...
Such Y as X
...such authors as Herrick, Goldsmith, and
Shakespeare.
Y including X
...common-law countries, including Canada and
England...
Y , especially X
European countries, especially France, England,
and Spain...
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:447 -->
## Slide 447: BITS Pilani, Pilani Campus

Extracting Richer Relations
Using Rules
• Intuition: relations often hold between specific
entities
• located-in (ORGANIZATION, LOCATION)
• founded (PERSON, ORGANIZATION)
• cures (DRUG, DISEASE)
• Start with Named Entity tags to help extract
relation!
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:448 -->
## Slide 448: BITS Pilani, Pilani Campus

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:449 -->
## Slide 449: BITS Pilani, Pilani Campus

Hand-built patterns for
relations
• Plus:
• Human patterns tend to be high-precision
• Can be tailored to specific domains
• Minus
• Human patterns are often low-recall
• A lot of work to think of all possible patterns!
• Don’t want to have to do this for every relation!
• We’d like better accuracy
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:450 -->
## Slide 450: BITS Pilani, Pilani Campus

Supervised machine
learning for relations
• Choose a set of relations we’d like to extract
• Choose a set of relevant named entities
• Find and label data
• Choose a representative corpus
• Label the named entities in the corpus
• Hand-label the relations between these entities
• Break into training, development, and test
• Train a classifier on the training set
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:451 -->
## Slide 451: BITS Pilani, Pilani Campus

How to do classification in
supervised relation extraction
1. Find all pairs of named entities (usually in same sentence)
2. Decide if 2 entities are related
3. If yes, classify the relation
• Why the extra step?
• Faster classification training by eliminating most pairs
• Can use distinct feature-sets appropriate for each task.
53
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:452 -->
## Slide 452: BITS Pilani, Pilani Campus

Word Features for
Relation Extraction
• Headwords of M1 and M2, and combination
Airlines             Wagner               Airlines-Wagner
• Bag of words and bigrams in M1 and M2
{American, Airlines, Tim, Wagner, American Airlines, Tim Wagner}
• Words or bigrams in particular positions left and right of M1/M2
M2: -1 spokesman
M2: +1 said
• Bag of words or bigrams between the two entities
{a, AMR, of, immediately, matched, move, spokesman, the, unit}
American Airlines, a unit of AMR, immediately matched the move,
spokesman Tim Wagner said
Mention 1
Mention 2
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:453 -->
## Slide 453: BITS Pilani, Pilani Campus

Named Entity Type and Mention
Level Features for Relation Extraction
• Named-entity types
• M1:  ORG
• M2:  PERSON
• Concatenation of the two named-entity types
• ORG-PERSON
• Entity Level of M1 and M2  (NAME, NOMINAL, PRONOUN)
• M1: NAME
[it  or he would be PRONOUN]
• M2: NAME
[the company  would be NOMINAL]
Mention 1
Mention 2
Slide from D. Jurafsky
American Airlines, a unit of AMR, immediately matched the move,
spokesman Tim Wagner said
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:454 -->
## Slide 454: BITS Pilani, Pilani Campus

Parse Features for
Relation Extraction
• Base syntactic chunk sequence from one to the other
NP     NP    PP   VP    NP    NP
• Constituent path through the tree from one to the other
NP    NP       S     S     NP
• Dependency path
Airlines    matched      Wagner   said
Slide from D. Jurafsky
Mention 1
Mention 2
American Airlines, a unit of AMR, immediately matched the move,
spokesman Tim Wagner said
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:455 -->
## Slide 455: BITS Pilani, Pilani Campus

Gazetteer and trigger word
features for relation extraction
• Trigger list for family: kinship terms
• parent, wife, husband, grandparent, etc. [from WordNet]
• Gazetteer:
• Lists of useful geo or geopolitical words
• Country name list
• Other sub-entities
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:456 -->
## Slide 456: BITS Pilani, Pilani Campus

American Airlines, a unit of AMR, immediately
matched the move, spokesman Tim Wagner said.
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:457 -->
## Slide 457: BITS Pilani, Pilani Campus

Classifiers for
supervised methods
• Now you can use any classifier you like
• Decision Tree
• MaxEnt
• Naïve Bayes
• SVM
• ...
• Train it on the training set, tune on the dev set, test
on the test set
Slide modified from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:458 -->
## Slide 458: BITS Pilani, Pilani Campus

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:459 -->
## Slide 459: BITS Pilani, Pilani Campus

Bootstrapping
• <Mark Twain, Elmira>  Seed tuple
• Grep (google) for the environments of the seed tuple
“Mark Twain is buried in Elmira, NY.”
X is buried in Y
“The grave of Mark Twain is in Elmira”
The grave of X is in Y
“Elmira is Mark Twain’s final resting place”
Y is X’s final resting place.
• Use those patterns to grep for new tuples
• Iterate
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:460 -->
## Slide 460: BITS Pilani, Pilani Campus

Dipre:
Extract <author, book> pairs
• Start with 5 seeds:
• Find Instances:
The Comedy of Errors, by William Shakespeare, was
The Comedy of Errors, by  William Shakespeare, is
The Comedy of Errors, one of William Shakespeare's earliest attempts
The Comedy of Errors, one of William Shakespeare's most
• Extract patterns (group by middle, take longest common prefix/suffix)
?x , by ?y ,           ?x , one of ?y ‘s
• Now iterate, finding new seeds that match the pattern
Brin, Sergei. 1998. Extracting Patterns and Relations from the World Wide Web.
Author
Book
Isaac Asimov
The Robots of Dawn
David Brin
Startide Rising
James Gleick
Chaos: Making a New Science
Charles Dickens
Great Expectations
William Shakespeare
The Comedy of Errors
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:461 -->
## Slide 461: BITS Pilani, Pilani Campus

Snowball
• Similar iterative algorithm
• Group instances w/similar prefix, middle, suffix, extract
patterns
• But require that X and Y be named entities
• And compute a confidence for each pattern
{’s, in, headquarters}
{in, based}
ORGANIZATION
LOCATION
Organization
Location of
Headquarters
Microsoft
Redmond
Exxon
Irving
IBM
Armonk
E. Agichtein and L. Gravano 2000. Snowball: Extracting Relations from Large Plain-Text Collections. ICDL
ORGANIZATION
LOCATION
.69
.75
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:462 -->
## Slide 462: BITS Pilani, Pilani Campus

Distant Supervision
• Combine bootstrapping with supervised learning
• Instead of 5 seeds,
• Use a large database to get huge # of seed
examples
• Create lots of features from all these examples
• Combine in a supervised classifier
Snow, Jurafsky, Ng. 2005. Learning syntactic patterns for automatic hypernym discovery. NIPS 17
Fei Wu and Daniel S. Weld. 2007.  Autonomously Semantifying Wikipeida. CIKM 2007
Mintz, Bills, Snow, Jurafsky. 2009. Distant supervision for relation extraction without labeled data. ACL09
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:463 -->
## Slide 463: BITS Pilani, Pilani Campus

Distantly supervised learning
of relation extraction patterns
For each relation
For each tuple in big
database
Find sentences in large
corpus with both entities
Extract frequent
features (parse, words, etc)
Train supervised
classifier using thousands
of patterns
4
1
2
3
5
PER was born in LOC
PER, born (XXXX), LOC
PER’s birthplace in LOC
<Edwin Hubble, Marshfield>
<Albert Einstein, Ulm>
Born-In
Hubble was born in Marshfield
Einstein, born (1879),  Ulm
Hubble’s birthplace in Marshfield
P(born-in | f1,f2,f3,…,f70000)
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:464 -->
## Slide 464: BITS Pilani, Pilani Campus

Distant supervision-
Supervised Approach
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:465 -->
## Slide 465: BITS Pilani, Pilani Campus

Unsupervised relation
extraction
• Open Information Extraction:
• extract relations from the web with no training data, no list
of relations
1. Use parsed data to train a “trustworthy tuple”
classifier
2. Single-pass extract all relations between NPs,
keep if trustworthy
3. Assessor ranks relations based on text
redundancy
(FCI, specializes in, software development)
(Tesla, invented, coil transformer)
M. Banko, M. Cararella, S. Soderland, M. Broadhead, and O. Etzioni. 2007. Open information extraction from the web. IJCAI
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:466 -->
## Slide 466: BITS Pilani, Pilani Campus

• Weak Supervision (aka. Distant Supervision)
•
Directly related to the task
•
Do not cost additional annotation
•
Often noisy (i.e., are not completely accurate, or do not cover all aspects)
• Common Sources
• Existing “free-to-use” knowledge bases, databases,
dictionaries
• Unannotated free-form texts (LM pre-training)
• Linguistic patterns and templates (open IE)
• General rules and minimum human inputs (label
definitions)
Distant Supervision
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:467 -->
## Slide 467: BITS Pilani, Pilani Campus

• One of the earliest attempts: entity and entity relations
• Hoffmann et al. (2010): Learn from Wikipedia infoboxes
• Matching info box entities with context, to learn context-dependent
relation extraction.
• 5000+ relations
• Many follow-up work on de-noising, but with similar weak signals
Amy Gutmann was born on November 19,
1949,[2] in Brooklyn, New York,[2] the only child
of Kurt and Beatrice Gutmann. … She then
entered Radcliffe College of Harvard
University in 1967 on a scholarship as a math
major with sophomore standing. … She and her
husband Michael Doyle have also funded an
endowed undergraduate scholarship and an
undergraduate research fund at Penn.
Hoffmann et al. Learning 5000 Relational Extractors. ACL 2010
Distant Supervision
– Knowledge Bases
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:468 -->
## Slide 468: BITS Pilani, Pilani Campus

• Mark joined Amazon a month ago.
• What is the entity type?
• Weak Supervision:
• From knowledge bases
• Amazon.com, Inc is an
American multinational technology company.
• From weak but richer label representations
• Word-embedding(company) is close to Word-
embedding(Amazon)
• From pre-trained LMs
• Amazon is a [MASK] <- [MASK] = company
Distant Supervision Approaches
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:469 -->
## Slide 469: BITS Pilani, Pilani Campus

• Pre-trained language models can also be used
as distant supervision
• It did not use additional annotations
• It is not task-specific
• It contains inductive biases (weak signals)
• PLMs are applied for IE in many creative ways
• Contextual embeddings to replace word embeddings
• Direct probing
• Direct probing + task-specific finetuning
7
1
Paris is a
[MASK].
Distant Supervision
– Pretrained Language Models
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:470 -->
## Slide 470: BITS Pilani, Pilani Campus

Weak Supervision
• Mark joined Amazon a month ago.
• What is the entity type?
• Weak Supervision:
• From knowledge bases
•
Amazon.com, Inc is an American multinational technology company.
• From weak but richer label representations
•
Word-embedding(company) is close to Word-embedding(Amazon)
• From pre-trained LMs
• Amazon is a [MASK] <- [MASK] = company.
• From linguistic patterns
•
PER join company
7
2
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:471 -->
## Slide 471: BITS Pilani, Pilani Campus

OneIE: An End-to-end
Neural Model for IE
•
Identification: We use CRF taggers to identify entity mentions and event triggers
•
We define the identification loss as
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:472 -->
## Slide 472: BITS Pilani, Pilani Campus

OneIE: An End-to-end
Neural Model for IE
•
Classification: We use task-specific feed-forward networks to calculate label scores for each node or edge
•
We define the classification loss as
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:473 -->
## Slide 473: BITS Pilani, Pilani Campus

OneIE: An End-to-end
Neural Model for IE
•
Decoding: In the test phase, we use a beam search decoder to find the information graph with the highest
global score
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:474 -->
## Slide 474: BITS Pilani, Pilani Campus

Approach
Description & How It Works
Common Applications
Rule-Based
Relies on hand-crafted linguistic
patterns and rules. It uses regular
expressions and dependency
parsing to find syntactic structures
that imply a specific relation. For
instance, a rule might be [PERSON],
followed by works for, followed by
[ORGANIZATION].
-
High-Precision Information
Extraction: Used in
controlled domains where
relationships are explicit and
predictable, like extracting
facts from legal or medical
documents
-
Initial Data Annotation:
Quickly creating an initial
labeled dataset which can
then be used to train machine
learning models.
RE Approach and its Applications
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:475 -->
## Slide 475: BITS Pilani, Pilani Campus

Approach
Description & How It Works
Common Applications
Supervised
Machine
Learning
Trains a classifier on a large,
manually labeled dataset. Each pair
of entities in a sentence is a training
instance, with features like the words
between them, their Part-of-Speech
tags, and dependency paths. The
model learns to classify the relation
type.
-
Biomedical Literature
Analysis: Extracting protein-
protein interactions or drug-
disease relationships from
scientific papers (e.g., (Gene
X, inhibits, Protein Y)).
-
- Financial News Analysis:
Identifying executive position
changes or merger &
acquisition events.
RE Approach and its Applications
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:476 -->
## Slide 476: BITS Pilani, Pilani Campus

Approach
Description & How It Works
Common Applications
Distant
Supervision
A semi-supervised method that
automatically creates a labeled
dataset. It assumes that if a known
knowledge base (like DBpedia or
Wikidata) contains a relation
between two entities (e.g., (Steve
Jobs, founded, Apple)), then any
sentence containing both "Steve
Jobs" and "Apple" likely expresses
that relation.
-
Knowledge Graph
Construction: Populating
large-scale knowledge graphs
by extracting millions of facts
from web-scale text corpora
like Wikipedia.
- Competitive Intelligence:
Finding business partnerships or
competitive relationships from
news articles.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:477 -->
## Slide 477: BITS Pilani, Pilani Campus

Approach
Description & How It Works
Common Applications
Unsupervised
/ Open
Information
Extraction
Aims to discover all possible
relations from text without pre-
defined categories or labeled data.
It typically identifies verb-based
phrases connecting entities and
clusters them to find recurring
relation types.
-
Large-Scale Hypothesis
Generation: Scanning
massive text collections to
discover potential, previously
unknown relationships for
further investigation by human
experts.
-
- Social Media Analysis:
Understanding relationships
and interactions between
users or brands on platforms
like Twitter.
RE Approach and its Applications
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:478 -->
## Slide 478: BITS Pilani, Pilani Campus

Approach
Description & How It Works
Common Applications
Deep
Learning
(Neural
Networks)
Uses models like Convolutional
Neural Networks (CNNs),
Recurrent Neural Networks
(RNNs), and Transformers (e.g.,
BERT) to automatically learn
features from text. These models
can capture complex semantic
nuances without manual feature
engineering.
- Advanced Question
Answering: Powering systems
that can answer complex queries
by understanding the
relationships between entities
mentioned in a question and a
text corpus.<br>- Customer
Feedback Analysis: Extracting
relations between product
features and customer sentiment
(e.g., (Battery life, is, terrible)).
RE Approach and its Applications
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:479 -->
## Slide 479: BITS Pilani, Pilani Campus

• From task-specific models to LLMs
•
Zero-/few-shot in-context learning: prompt GPT-4-class models with a few examples
•
Instruction tuning adapts open models (LLaMA, Flan-T5, Mistral) to extraction prompts
•
Generative RE: emit relation triples directly as text, e.g. REBEL, DeepStruct
• Why the shift now
• Strong results with little or no labeled data
• One model jointly handles entity, relation, and event
extraction
• Pretrained world knowledge improves cross-genre
generalization
• Document- and cross-sentence-level relations
become tractable
Relation Extraction & LLMs
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:480 -->
## Slide 480: BITS Pilani, Pilani Campus

Approach
Description & How It Works
Common Applications
Large
Language
Models
(LLMs) & In-
Context
Learning
Prompts a pretrained large
language model (GPT-4, LLaMA)
with an instruction and a few
examples to extract relation triples
directly. Combines in-context
learning, instruction tuning, and
generative extraction.
- Knowledge Graph
Construction: Extracting triples
from web-scale text to build and
update knowledge bases.
- Low-Resource & Domain IE:
Bootstrapping extractors for new
domains (biomedical, legal) with
few labels.
RE Approach and its Applications
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:481 -->
## Slide 481: BITS Pilani, Pilani Campus

• Leading approaches
•
In-context learning with GPT-4 / GPT-4o and Claude for zero-/few-shot RE
•
Instruction-tuned extractors: InstructUIE, UIE, GoLLIE unify IE tasks
•
Retrieval-augmented prompting adds context and examples to boost accuracy
• Benchmarks and open challenges
• Document-level RE (DocRED, Re-DocRED) and few-
shot RE (FewRel)
• LLMs can still trail fully fine-tuned supervised models
• Hallucinated triples need validation and constrained
decoding
• Cost, latency, and reproducibility remain practical
concerns
State of the Art (2021-2025)
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:482 -->
## Slide 482: BITS Pilani, Pilani Campus

Evaluation of Supervised
Relation Extraction
• Compute P/R/F1 for each relation
84
P = # of correctly extracted relations
Total # of extracted relations
R = # of correctly extracted relations
Total # of gold relations
F1 = 2PR
P+ R
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:483 -->
## Slide 483: BITS Pilani, Pilani Campus

Evaluation of Semi-supervised
and Unsupervised Relation Extraction
• Since it extracts totally new relations from the web
• There is no gold set of correct instances of relations!
• Can’t compute precision (don’t know which ones are correct)
• Can’t compute recall (don’t know which ones were missed)
• Instead, we can approximate precision (only)
• Draw a random sample of relations from output, check precision manually
• Can also compute precision at different levels of recall.
• Precision for top 1000 new relations, top 10,000 new relations, top 100,000
• In each case taking a random sample of that set
• But no way to evaluate recall
ˆP = # of correctly extracted relations in the sample
Total # of extracted relations in the sample
Slide from D. Jurafsky
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:484 -->
## Slide 484: BITS Pilani, Pilani Campus

// 4 / 7
Evaluating Relation Extraction (RE)
METRICS
Precision, Recall, F1, Macro/Micro F1
EXAMPLES
"Steve Jobs founded Apple" → Correct: FounderOf
"Obama PresidentOf USA" vs "CitizenOf USA"
TP=1, FP=1, FN=1
CONFUSION MATRIX
Essential for identifying systematic labeling errors
MACRO vs MICRO F1
Macro F1: equal weight per relation • Micro F1: frequency-weighted
Confusion Matrix (schematic)
TP
Correctly Predicted
FP
Falsely Predicted
FN
Missed Relations
TN
Correctly Rejected
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:485 -->
## Slide 485: BITS Pilani, Pilani Campus

Event Extraction Applications
News Monitoring & Journalism
Use case: Automatically extract events (e.g., political
protests, natural disasters) from news articles for
summary or alert systems.
Finance & Market Intelligence
Use case: Detect financial events like mergers,
acquisitions, stock changes from financial news or
reports.
Security & Threat Detection
Use case: Identify cyber-attacks, security breaches,
or conflict-related events from online sources.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:486 -->
## Slide 486: BITS Pilani, Pilani Campus

Healthcare and Epidemiology
Use case: Extract disease outbreaks or clinical trial
events from medical literature or social media.
Legal Document Analysis
Use case: Extract case events (e.g., court rulings,
filings, hearings) from legal documents.
Customer Feedback & Review Analysis
Use case: Identify product-related events (e.g., "the
phone stopped charging") from user reviews.
Event Extraction Applications
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:487 -->
## Slide 487: BITS Pilani, Pilani Campus

Temporal Expression Extraction
• Temporal expressions are those that refer to absolute
points in time, relative times, absolute durations, and
sets of these.
• Absolute temporal expressions are those that can be
relative mapped directly to calendar dates, times of
day, or both.
• Relative temporal expressions map to particular
times through some other reference point (as in a
week from duration last Tuesday).
• Durations denote spans of time at varying levels of
granularity (seconds, minutes, days, weeks,
centuries, etc.).
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:488 -->
## Slide 488: BITS Pilani, Pilani Campus

Temporal Expression Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:489 -->
## Slide 489: BITS Pilani, Pilani Campus

Temporal Expression Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:490 -->
## Slide 490: BITS Pilani, Pilani Campus

• The temporal expression recognition task consists of
finding the start and end of all of the text spans that
correspond to such temporal expressions.
• Rule-based approaches to temporal expression
recognition use cascades of automata to recognize
patterns at increasing levels of complexity.
• Tokens are first part-of-speech tagged, and then
larger and larger chunks are recognized from the
results from previous stages, based on patterns
containing trigger words (e.g., February) or classes
(e.g., MONTH).
Temporal Expression Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:491 -->
## Slide 491: BITS Pilani, Pilani Campus

Temporal Expression Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:492 -->
## Slide 492: BITS Pilani, Pilani Campus

• Sequence-labeling approaches follow the same
IOB scheme used for named entity tags, marking
words that are either inside, outside or at the
beginning of a TIMEX3-delimited temporal
expression with the I, O, and B tags as follows:
Temporal Expression Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:493 -->
## Slide 493: BITS Pilani, Pilani Campus

Features are extracted from the token and its context, and
a statistical sequence labeler is trained (any sequence
model can be used).
Temporal Expression Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:494 -->
## Slide 494: BITS Pilani, Pilani Campus

What is Event?
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:495 -->
## Slide 495: BITS Pilani, Pilani Campus

What is Event?
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:496 -->
## Slide 496: BITS Pilani, Pilani Campus

What is Event Extraction?
• Event extraction is to identify mentions of events
in texts.
• An event mention is any expression denoting an
event or state that can be assigned to a particular
point, or interval, in time
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:497 -->
## Slide 497: BITS Pilani, Pilani Campus

NER versus Event
Extraction
• Named Entity Recognition = identifying types of entities
• Event Extraction = identifying role relationships
associated with events.
Paul Nelson killed John Smith.
Paul Nelson was killed by John Smith.
IBM purchased Microsoft.
IBM was purchased by Microsoft.
IBM was purchased on Tuesday by Microsoft
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:498 -->
## Slide 498: BITS Pilani, Pilani Campus

Relation vs Event Extraction
• Relationship Extraction identifies semantic relationships
between two entities (for example, an affiliation relationship
between a person and organization or a spousal relationship
between two people)
• Event Extraction analyzes text for “Who did What to Whom
and Where and When,” and finds events with one or more
participants in each event.
• It also extracts the location and time of the event if the
document contains them.
• Event Extraction finds additional information in text that
provides a richer picture of people, organizations, places, and
other entities beyond what Relationship extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:499 -->
## Slide 499: BITS Pilani, Pilani Campus

NLU Applications of Event Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:500 -->
## Slide 500: BITS Pilani, Pilani Campus

Input Text
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:501 -->
## Slide 501: BITS Pilani, Pilani Campus

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:502 -->
## Slide 502: BITS Pilani, Pilani Campus

Scientific Literature
Hierarchical Spherical Embedding
Ontology Enriched Text Embedding
Cross-media Structured Semantic
Representation
Generative Adversarial Networks
for Data Augmentation and
Distant Supervision
Multimedia Search and
Summarization
Graph neural networks
Joint entity/relation/event extraction
and ontology construction
Chemical Ontology &
Existing Databases
Multimedia
Knowledge Base
D A T A
S E M A N T I C S
K N O W L E D G E B A S E
GOAL: converting unstructured DATA to
structured KNOWLEDGE
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:503 -->
## Slide 503: BITS Pilani, Pilani Campus

Event mention Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:504 -->
## Slide 504: BITS Pilani, Pilani Campus

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:505 -->
## Slide 505: BITS Pilani, Pilani Campus

Supervised Learning Approach
• Build a classifier as a sequence tagging model.
• Each document is processed sequentially and
each token is labeled as Extraction or Non-
Extraction.
• Ex: B (beginning), I (inside), or O (outside) tags.
• Features are usually simple: e.g., words, POS
tags, orthography, and a small context window of
preceding/following words
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:506 -->
## Slide 506: BITS Pilani, Pilani Campus

BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:507 -->
## Slide 507: BITS Pilani, Pilani Campus

Cross Sentences/Doc
Event Inferencing
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:508 -->
## Slide 508: BITS Pilani, Pilani Campus

Within Sentence Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:509 -->
## Slide 509: BITS Pilani, Pilani Campus

Event Mention Extraction
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:510 -->
## Slide 510: BITS Pilani, Pilani Campus

Motivation
• Pipeline models suffer from the error propagation
problem and disallow interactions among
components.
• Existing neural models do not explicitly model
cross-subtask and cross-instance interactions
among knowledge elements.
112
GPE
PER
PER
GPE
ORG-AFF
ORG-AFF
ORG-AFF
ORG-AFF
Russia
minister
Washington
official
Russia's foreign minister expressed outrage at
suggestions from a top Washington official last week...
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:511 -->
## Slide 511: BITS Pilani, Pilani Campus

OneIE: An End-to-end
Neural Model for IE
•
Decoding: In the test phase, we use a beam search decoder to find the information graph with the highest
global score
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:512 -->
## Slide 512: BITS Pilani, Pilani Campus

Salient Global Features
• Salient positive and negative global features
learned by the model
• Global features are explainable
Features
Weight
1
A Transport event has only one Destination argument
2.61
2
An Attack event has only one Place argument
2.31
3
A PER-SOC relation exists between two PER entities
1.51
4
A Beneficiary argument is a PER entity
0.93
5
An entity has an ORG-AFF relation with multiple entities
-3.21
6
An event has two Place arguments
-2.47
7
A Transport event has multiple Destination argument
-2.25
8
An entity has a GEN-AFF relation with multiple entities
-2.02
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:513 -->
## Slide 513: BITS Pilani, Pilani Campus

Events Process
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:514 -->
## Slide 514: BITS Pilani, Pilani Campus

Event Process
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:515 -->
## Slide 515: BITS Pilani, Pilani Campus

Predicting Events
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:516 -->
## Slide 516: BITS Pilani, Pilani Campus

Predicting Events
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:517 -->
## Slide 517: BITS Pilani, Pilani Campus

Predicting Events
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:518 -->
## Slide 518: BITS Pilani, Pilani Campus

Predicting Events
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:519 -->
## Slide 519: BITS Pilani, Pilani Campus

Predicting Events
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:520 -->
## Slide 520: BITS Pilani, Pilani Campus

Event2Mind – A learning system that understands stereotypical intents and reactions to events (Rashkin et al. ACL-18)
Predicting Event Intention
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:521 -->
## Slide 521: BITS Pilani, Pilani Campus

More follow-ups of Event2Mind
• ATOMIC: An Atlas of Machine Commonsense for If-Then Reasoning (Sap+ AAAI 2019)
• COMET: Commonsense Transformers for Automatic Knowledge Graph Construction
(Bosselut+, ACL-19)
Predicting Event Intention
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:522 -->
## Slide 522: BITS Pilani, Pilani Campus

Generative Event Extraction
• Classical pipelines tag triggers and arguments with
BIO labels.
• Modern systems generate the structure directly as a
filled template or structured string (Text2Event,
DEGREE, GTEE).
• Schema knowledge moves into prompts, so new
event types need no architectural change.
Input text
Prompt + event
schema
Seq2seq or LLM
Constrained
decoding
Structured event
record
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:523 -->
## Slide 523: BITS Pilani, Pilani Campus

Worked Example
• Input text: “On Tuesday, IBM acquired Red Hat for $34
billion, the company said in a statement.”
• Prompt + event schema: the prompt supplies the ontology
— event type Business:Merge-Org with roles Acquirer,
Acquired, Price, Time.
• Seq2seq or LLM: the model reads the sentence and writes
the record in one pass, rather than tagging each token; the
trigger “acquired” never needs its own classifier.
• Constrained decoding: output is restricted to the schema,
so the model cannot invent a role such as “BuyerCompany”
or an event type outside the ontology.
• Structured event record: Merge-Org { Acquirer: IBM,
Acquired: Red Hat, Price: $34 billion, Time: Tuesday }.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:524 -->
## Slide 524: BITS Pilani, Pilani Campus

LLM-Based Event Extraction
• Zero-shot and few-shot prompting: the ontology
is supplied in the prompt; no training data
needed.
• Structured output: JSON schemas, tool calling
and constrained decoding force well-formed
records.
• Retrieval-augmented prompting improves
argument roles on unseen domains.
• Supervised models still lead in-domain; LLMs
win on new schemas.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:525 -->
## Slide 525: BITS Pilani

Pilani Campus
BITS Pilani
Pilani Campus
BITS Pilani
Pilani Campus
Natural Language Processing
Applications
Dr. Chetana Gavankar, Ph.D,
IIT Bombay-Monash University Australia
Chetana.gavankar@pilani.bits-pilani.ac.in
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:526 -->
## Slide 526: BITS Pilani

Pilani Campus
BITS Pilani
Pilani Campus
Session 15: Scalable & Efficient NLP Systems
These slides are prepared by the instructor, with grateful acknowledgement of  Prof. Philipp Koehn , Prof.
Raymond J. Mooney, Prof. Jurafsky, Abigail See, Matthew Lamm and  many others who made  their
course materials freely available online.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:527 -->
## Slide 527: BITS Pilani, Pilani Campus

Agenda
Need for Efficiency & Scalable Data
Model Compression & Efficient
Architectures
Inference Optimization & Deployment
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:528 -->
## Slide 528: BITS Pilani, Pilani Campus

The Cost of Scale Is No Longer Hidden
$4.6M
Estimated compute cost to train GPT-3 (175B
params) once, per OpenAI-era cost analyses
1,287 MWh
Energy consumed training GPT-3 — enough to
power ~120 US homes for a year
500x
Growth in top model parameter counts between
2018 (BERT) and 2022 (PaLM)
Parameter Count Growth of Landmark NLP Models
0
2
11
175
530
540
BERT-L
2018
GPT-2
2019
T5
2019
GPT-3
2020
Megatron-T
2021
PaLM
2022
1. Need for Efficiency & Scalable Data
4
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:529 -->
## Slide 529: BITS Pilani, Pilani Campus

Efficiency Is a Product Requirement,
Not an Afterthought
Latency & UX
Google found that search results delayed by just 400ms
measurably reduced searches per user — inference
speed directly affects product usage.
•
Serving cost
OpenAI and other providers report inference (serving)
compute, run continuously across millions of users, can
exceed one-time training cost over a model's lifetime.
Environmental
footprint
Strubell et al. (2019) estimated training one large NLP
model can emit as much CO2 as five cars over their
lifetimes, including manufacturing.
•
Access & equity
Compressed, efficient models let organizations without
hyperscale budgets deploy NLP — a stated goal behind
projects like DistilBERT and TinyBERT.
5
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:530 -->
## Slide 530: BITS Pilani, Pilani Campus

Scalable Data Is About Quality, Not Just Quantity
Deduplication
Removing near-duplicate documents.
Lee et al. (2022) showed deduplicating
training data cuts training compute
needed while maintaining — or
improving — model quality.
Quality filtering
Classifier- and heuristic-based filtering
(e.g., CCNet, Gopher rules) removes
low-value web text before it ever
reaches a GPU.
Curriculum & mixing
Weighting domains (code, books, web)
deliberately, as in LLaMA's and
RedPajama's data recipes, rather than
training on raw scraped ratios.
Streaming pipelines
Processing data in sharded, streamed
batches (e.g., WebDataset, Mosaic
StreamingDataset) instead of loading
full corpora into memory.
1. Need for Efficiency & Scalable Data
6
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:531 -->
## Slide 531: BITS Pilani, Pilani Campus

Reproducing LLaMA's Data Recipe at Scale —
RedPajama
Meta's LLaMA (2023) was trained on 1.4 trillion
tokens drawn from CommonCrawl, C4, GitHub,
Wikipedia, books, and arXiv, mixed at fixed
proportions rather than raw scrape ratios.
Together AI's RedPajama project (2023) open-
sourced a matching 1.2-trillion-token dataset
and pipeline, applying the same deduplication
and quality-filtering steps so smaller teams
could reproduce LLaMA-scale training without
Meta's infrastructure.
Outcome
Open, reproducible data pipelines meant multiple labs (MosaicML's MPT,
Together's RedPajama-INCITE) could train competitive models without
repeating costly, ad hoc data collection.
Approx. Data Source Mix
CommonCrawl
67%
C4
15%
GitHub
4.5%
Wikipedia
4.5%
Books
4.5%
arXiv +
StackExchange
4.5%
7
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:532 -->
## Slide 532: BITS Pilani, Pilani Campus

Three Core Ways to Shrink a Model
Technique
How it works
Typical result
Quantization
Store weights/activations in lower precision
(FP16 → INT8 → INT4)
2-4x smaller, faster;
minimal accuracy loss
Pruning
Remove redundant weights or attention
heads found to contribute little
30-60% fewer
parameters at similar
accuracy
Knowledge
distillation
Train a small "student" model to match a
large "teacher" model's outputs
40-60% smaller,
retains 95%+ of
teacher quality
These techniques are complementary — production pipelines often quantize a distilled or
pruned model, stacking savings.
9
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:533 -->
## Slide 533: BITS Pilani, Pilani Campus

Knowledge Distillation in Production —
DistilBERT
Hugging Face's DistilBERT (Sanh et al., 2019) trained a
6-layer student to mimic BERT-base's 12-layer output
distribution during pre-training, rather than only fine-
tuning separately. It shipped as a drop-in replacement
usable by any team already running BERT.
Why it mattered
DistilBERT became one of the most downloaded
models on the Hugging Face Hub, because teams
could cut inference cost roughly in half without re-
architecting their serving stack or retraining task
heads from scratch.
40%
smaller than BERT-
base
60%
faster inference
97%
of BERT's language
understanding
retained (GLUE score)
10
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:534 -->
## Slide 534: BITS Pilani, Pilani Campus

Quantizing a 176B-Parameter Model —
LLM.int8()
Dettmers et al. (2022, University of Washington &
Hugging Face) introduced LLM.int8(), a mixed-
precision INT8 scheme that isolates rare high-
magnitude "outlier" features in FP16 while quantizing
the rest. Applied to BLOOM-176B, it cut the memory
footprint enough to run inference on a single machine
with consumer-class multi-GPU setups instead of a
dedicated multi-node cluster, with no measurable
degradation in output quality.
This technique now ships by default in Hugging Face's
`bitsandbytes` integration, used broadly across open-
source LLM deployments.
Memory Footprint, BLOOM-176B
352
180
FP16
INT8
≈ 49% memory reduction with negligible accuracy loss
11
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:535 -->
## Slide 535: BITS Pilani, Pilani Campus

Designing Models to Be Efficient by Default
Mixture-of-Experts (MoE)
Route each token to a small subset of
specialist sub-networks instead of
activating the full model. Google's
Switch Transformer (2021) scaled to
1.6T parameters while activating only
a fraction per token.
Sparse / linear attention
Replace full O(n²) self-attention with
sparse patterns (Longformer) or linear-
time approximations (Performer,
RWKV), enabling much longer context
windows at lower compute cost.
Parameter sharing
Reuse weights across layers, as in
ALBERT (2019), which shares
transformer-block parameters across
depth to cut memory without cutting
depth.
Efficient tokenization
Byte-level and subword schemes
(SentencePiece, BPE tuning) reduce
sequence length for the same text,
directly lowering attention compute.
12
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:536 -->
## Slide 536: BITS Pilani, Pilani Campus

Sparse Experts in Production
— Mistral's Mixtral 8x7B
Mistral AI's Mixtral 8x7B (Dec 2023) uses a sparse
mixture-of-experts transformer with 8 experts per
layer, routing each token to just 2. The model holds
46.7B total parameters but activates only about
12.9B per token — giving GPT-3.5-level quality at
inference cost close to a much smaller dense model.
Why it mattered
Mistral reported Mixtral matched or beat Llama 2
70B and GPT-3.5 on most benchmarks while running
inference roughly 6x faster, and released it under
Apache 2.0 — making frontier-level quality
deployable on far smaller GPU budgets.
Total vs. Active Parameters
47
13
Total
(46.7B)
Active per
token (12.9B)
Only ~28% of parameters activated per token
13
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:537 -->
## Slide 537: BITS Pilani, Pilani Campus

Where the Real Latency and Cost Wins Happen
KV-cache management
Cache prior tokens' key/value
states so each new token only
computes against new input,
avoiding recomputation across
a whole generation.
Continuous batching
Group concurrent requests
dynamically as they arrive and
finish, rather than fixed static
batches, keeping GPUs busy
under real traffic patterns.
Speculative decoding
A small "draft" model proposes
several tokens ahead; the large
model verifies them in one
pass, cutting the number of
expensive full forward passes.
Post-training quantization
Apply INT8/INT4 quantization
(GPTQ, AWQ) specifically at
serving time, tuned for the
deployment hardware rather
than the training setup.
15
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:538 -->
## Slide 538: BITS Pilani, Pilani Campus

Memory-Efficient Serving at Scale — vLLM
UC Berkeley's vLLM project (Kwon et al., 2023)
introduced PagedAttention, which manages the KV-
cache in fixed-size, non-contiguous "pages" —
borrowing the idea of virtual memory paging from
operating systems — instead of pre-allocating one
large contiguous block per request.
Adoption
vLLM is now used to serve open models at companies
including Anyscale and various LLM API providers, and
is a default backend option in Hugging Face's
inference stack — because it cuts wasted GPU
memory dramatically under real, mixed-length traffic.
Serving Throughput vs. HF Transformers
1
24
HF
Transformers
vLLM
Up to ~24x higher throughput reported vs. naive HF
serving
16
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:539 -->
## Slide 539: BITS Pilani, Pilani Campus

From Data Center to Laptop — llama.cpp
Georgi Gerganov's llama.cpp (2023) reimplemented
LLaMA inference in plain C/C++ with aggressive 4-bit
and 8-bit quantization (the GGUF format), removing
the need for Python, CUDA, or a GPU at all. The same
techniques were later adopted for Mistral, Gemma,
and other open model families.
Why it mattered
It moved capable NLP models onto laptops and
phones with no internet connection required — the
foundation for today's on-device assistants and
privacy-sensitive deployments, and now embedded in
tools like Ollama and LM Studio.
7B Model Footprint by Precision
FP16
~13.5 GB
INT8
~7.2 GB
4-bit (Q4)
~3.9 GB
4-bit quantization fits a 7B model comfortably on an 8GB
laptop
17
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:540 -->
## Slide 540: BITS Pilani, Pilani Campus

04
Inference Optimization & Deployment
Getting trained models to run fast, cheap, and reliably in production.
1
Batching &
Caching
Dynamic
batching and
key-value
caching
improve
throughput
for
concurrent
requests.
2
Hardware
Acceleration
GPUs, TPUs,
and
specialized
inference
chips speed
up matrix-
heavy
computation.
3
Model
Serving
Frameworks
Tools like
TensorRT,
ONNX
Runtime, and
Triton
optimize the
serving path
end-to-end.
4
Edge & On-
Device
Deployment
Compressed
models run
directly on
devices for
low latency
and offline
use.
5
Autoscaling
Infrastructure
Elastic
compute
scales serving
capacity up
and down
with real-
time
demand.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:541 -->
## Slide 541: BITS Pilani, Pilani Campus

W O R K E D E X A M P L E
Estimating Training Compute Cost
The Scenario
Training a 175B-parameter LLM from scratch — what
will the compute bill be?
•
Parameters — 175 B
•
Training tokens — 300 B
•
GPU throughput — 312 TFLOP/s
•
Utilization (MFU) — 40%
•
GPU cost — $2 / GPU-hr
1
STEP 1 · TRAINING FLOPS
C = 6 × 175B × 300B ≈ 3.15×10²³
2
STEP 2 · EFFECTIVE GPU-HOURS
H = C ÷ (312T × 0.40) ≈ 700k hr
3
STEP 3 · TOTAL DOLLAR COST
$ = 700k hr × $2 ≈ $1.4M
Takeaway Compute scales linearly with tokens — doubling training data doubles the bill. Curating higher-quality data cuts cost more
than raw scale.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:542 -->
## Slide 542: BITS Pilani, Pilani Campus

W O R K E D E X A M P L E
Quantization Memory Savings
The Scenario
Deploying a 70B model — how much GPU memory
does precision cost you?
•
Parameters — 70 B
•
FP16 precision — 2 bytes / param
•
INT8 precision — 1 byte / param
•
INT4 precision — 0.5 byte / param
•
GPU memory — 80 GB / GPU
1
STEP 1 · FP16 FOOTPRINT
M = 70B × 2 B = 140 GB
2
STEP 2 · INT4 FOOTPRINT
M = 70B × 0.5 B = 35 GB (−75%)
3
STEP 3 · GPUS REQUIRED
140 GB → 2 GPUs   ·   35 GB → 1 GPU
Takeaway 4-bit quantization cuts memory 75% with minimal quality loss — fitting a 70B model on a single 80 GB GPU and halving
serving cost.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:543 -->
## Slide 543: BITS Pilani, Pilani Campus

W O R K E D E X A M P L E
Evaluating Production Inference Time
The Scenario
A production LLM summarization API must hold peak
demand. How many GPUs are needed?
•
Prefill (prompt) time — 200 ms
•
Output length — 256 tokens
•
Decode speed — 20 ms / token
•
Peak demand — 40 requests / s
•
Batch capacity — 32 requests / GPU
1
STEP 1 · LATENCY PER REQUEST
L = 200 + 256 × 20 = 5,320 ms ≈ 5.32 s
2
STEP 2 · THROUGHPUT PER GPU
X = 32 ÷ 5.32 s ≈ 6.0 req / s
3
STEP 3 · GPUS REQUIRED
G = ⌈40 ÷ 6.0⌉ = 7 GPUs
Takeaway Halving decode latency (20 → 10 ms) nearly doubles per-GPU throughput — cutting the fleet from 7 to ~4 GPUs. Inference
speed directly drives serving cost.
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35

<!-- slide:544 -->
## Slide 544: BITS Pilani, Pilani Campus

Key Takeaways
Efficiency is a system-wide concern — it starts with data curation, not just
model architecture.
2
Compression techniques (quantization, pruning, distillation) are
complementary and typically stacked in production.
Sparse architectures like MoE let teams scale capacity without scaling per-
token compute proportionally.
The biggest real-world wins now come from inference serving — KV-cache
management, batching, and quantized deployment.
5Open, reproducible pipelines (RedPajama, vLLM, llama.cpp) have made
frontier-level efficiency techniques broadly accessible.
18
BITS WILP  |    |  Generated: 14-Aug-2026 16:29:35
