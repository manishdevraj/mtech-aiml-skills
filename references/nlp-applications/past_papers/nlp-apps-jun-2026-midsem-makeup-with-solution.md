---
subject: nlp-applications
source_type: past_papers
original_file: "raw_sources/nlp-applications/electives/Past Question Papers/NLP Apps - Jun 2026 - Midsem Makeup with solution.pdf"
sha256: eddcd4bd8b7c56e685a9a2cabeb88ed803e19f14c45740e8b1e2a2a3a3f802d1
page_count: 6
---

# NLP Apps - Jun 2026 - Midsem Makeup with solution

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
First / Second Semester 2026-2027

Mid-Semester Test
(EC-2 Makeup Paper Set 1 SOLUTION)

Course No. ​
​
:  AIMLCZG19
Course Title ​ ​
:  NLP Applications
Nature of Exam ​
: Closed Book / Open Book (As per Course Handout)
Weightage ​
​
: 30%
Duration ​
​
: 2 Hours
Date of Exam ​​
:  28th June 2026 (FN)
Note to Students:
1.​ Please follow all the Instructions to Candidates given on the cover page of the answer book.
2.​ All parts of a question should be answered consecutively. Each answer should start from a fresh
page.
3.​ Assumptions made if any, should be stated clearly at the beginning of your answer.


### Q1
​ ​
​
​
​
​
​
​
​
​
[2+2+2 = 6 Marks]
Use case: In the insurance industry, documents such as claims, policies, and reports often contain
critical information that must be accurately processed and analysed. Spell checking and grammar
correction are vital to ensure that this information is correctly interpreted and acted-upon. For
instance, a claim form with a typo in the policy number or a grammatical error in the description of
the incident could lead to delays or incorrect processing of the claim.
a)​ Justify the importance of precision vs recall in spell checking within the insurance domain.
Which of the two should have more priority? Justify your reasoning in no more than two
well-articulated sentences.
b)​ Construct any small sample Trie that could be used for auto completion of insurance-related
terms, such as "policy" or "claimant", based on user input. Consider the benefits and
challenges of implementing such a system in this use case. Note: There is no need for you to
show the working of Trie for the constructed data structure in answers.
c)​ Use Noisy channel techniques to find the best corrections for erroneous word “recieve" from
below candidates. Show the step-by-step working of the algorithm.
Candidate Prior
P(recieve |Wi)
recipe
0.0008
0.01
receive
0.0020
0.10
relieve
0.0003
0.005

SOLUTION
Answer:
a)​ (1 mark) Precision refers to the accuracy of the corrections suggested in the specifics of the
submitted insurance documents, while recall refers to the ability of the system to detect all
possible errors in claims, proof documents.
(1 mark) Precision in spell checking is vital in the insurance domain, especially with legal
and financial terms. Imprecision could lead to legal or financial repercussions, such as
incorrectly processed claims. Thus, spell checkers must have high precision to ensure that
corrections are accurate and reliable

## [Page 2]

b)​ (1 mark) Any sample Trie can be constructed for autocompletion of insurance-related terms
like "policy" or "claimant" is acceptable provided they have the edit distance based metric
shown as labels in the edges.
(0.5 mark) Advantage: This approach benefits from fast lookup times and can aid in
reducing errors in user input.
(0.5 mark) Challenge: However, it requires a comprehensive dictionary of insurance terms
and might struggle with specialized or newly introduced insurance terms
c) (0.5 mark) Formula P(wi) * P(x|Wi)
(1 mark)
receive : 0.0020×0.10=0.0002
recipe : 0.0008×0.01=0.000008
relieve : 0.0003×0.005=0.0000015
(0.5 mark) w =argmax (P(x∣wi)P(wi)) from all wi’s = “receive”


### Q2
​ [2+2+1+1=6 Marks]
A RAG system retrieves documents using similarity scores.​
​
For the query 'drug interaction', the following top-3 documents are retrieved:​
​
D1 similarity score = 0.92​
D2 similarity score = 0.85​
D3 similarity score = 0.73​
​
Assume the final retrieval confidence is computed as:​
​
Confidence Score = (Sum of Top-K Similarity Scores) / K​
​
a) Calculate the retrieval confidence score.​
b) If the confidence threshold is 0.80, determine whether the system should answer directly using
Naïve RAG or invoke Agentic RAG for additional retrieval.​
c) Explain how Graph RAG could further improve answer quality.

SOLUTION

Given:​
D1 = 0.92, D2 = 0.85, D3 = 0.73​
​
Confidence Score = (0.92 + 0.85 + 0.73) / 3​
= 2.50 / 3​
= 0.8333​
​
a) Retrieval Confidence Score = 0.8333​
​
b) Since 0.8333 > 0.80, the system can answer directly using Naïve RAG.​
If the score were below 0.80, Agentic RAG could perform additional retrieval and verification.​
​
c) Graph RAG could use relationships among drugs, diseases, and treatments to retrieve connected
information and improve reasoning.
Marking Scheme
Component
Expected Answer
Marks
Formula application
Correct confidence formula 2
Numerical calculation
0.8333
2

## [Page 3]

Decision
Naïve RAG vs Agentic
RAG
1
Graph RAG explanation
Relationship-based
retrieval
1

​
​
​
​
​
​
​
​
​


### Q3
​ [1 + 1 + 1 + 3 = 6 Marks]

An open-domain QA system for an academic paper search engine is evaluated on the query
"Transformer architectures for question answering". Human annotators have judged the entire
corpus and identified exactly 8 documents as relevant to this query. Their relevance scores on a
0–3 graded scale are:
[3, 3, 2, 1, 1, 1, 1, 1]   (i.e. 2 docs with relevance 3, 1 doc with relevance 2, and 5 docs with
relevance 1)

The system retrieves the following ranked top-5 list. The graded relevance score of each retrieved
document is shown:

Rank (i)
Retrieved Document
Graded
Relevance
(relᵢ)
1
Doc A — "Attention Is All You Need"
3
2
Doc B — "BERT for Reading
Comprehension"
2
3
Doc C — "Image Captioning with
CNNs"
0
4
Doc D — "SpanBERT for QA"
3
5
Doc E — "Survey of Recurrent Models"
1

For Precision and Recall, treat any document with relevance > 0 as binary-relevant.

Tasks:
A. Compute Precision@5. (1 mark)
B. Compute Recall@5. (1 mark)
C. Compute the F1-score at k = 5. (1 mark)
D. Compute DCG@5, IDCG@5 and nDCG@5 using DCG@k = Σᵢ relᵢ / log₂(i + 1). For IDCG@5,
use the top-5 relevance scores from the entire corpus (given above), ranked in descending order. (3
marks)

Pre-computed reference table for relᵢ / log₂(i + 1). Use these values directly — no further division
needed.
Rank
i
log₂(i+1)
1 / log₂(i+1)
2 / log₂(i+1)
3 / log₂(i+1)
1
1.0000
1.0000
2.0000
3.0000

## [Page 4]

2
1.5850
0.6309
1.2619
1.8928
3
2.0000
0.5000
1.0000
1.5000
4
2.3219
0.4307
0.8614
1.2920
5
2.5850
0.3869
0.7737
1.1606

SOLUTION
Solution — Question 1

Part A — Precision@5 (1 mark)
Relevant docs in top-5 (binary, relᵢ > 0): ranks 1 (rel=3), 2 (rel=2), 4 (rel=3), 5 (rel=1) → 4 relevant
out of 5.
Precision@5 = 4 / 5 = 0.80

Part B — Recall@5 (1 mark)
Total relevant docs in corpus = 8.
Recall@5 = 4 / 8 = 0.50

Part C — F1@5 (1 mark)
F1 = 2 × P × R / (P + R) = 2 × 0.80 × 0.50 / (0.80 + 0.50) = 0.80 / 1.30
F1@5 ≈ 0.6154

Part D — DCG@5, IDCG@5, nDCG@5 (3 marks)
Step 1 — DCG@5 of the actual retrieval (relevances 3, 2, 0, 3, 1):
Look up each (rank, relevance) pair in the reference table:
•​
Rank 1, rel = 3 → 3.0000
•​
Rank 2, rel = 2 → 1.2619
•​
Rank 3, rel = 0 → 0.0000
•​
Rank 4, rel = 3 → 1.2920
•​
Rank 5, rel = 1 → 0.3869
DCG@5 = 3.0000 + 1.2619 + 0.0000 + 1.2920 + 0.3869 = 5.9408

Step 2 — IDCG@5 (use top-5 corpus relevances ranked descending: 3, 3, 2, 1, 1):
•​
Rank 1, rel = 3 → 3.0000
•​
Rank 2, rel = 3 → 1.8928
•​
Rank 3, rel = 2 → 1.0000
•​
Rank 4, rel = 1 → 0.4307
•​
Rank 5, rel = 1 → 0.3869
IDCG@5 = 3.0000 + 1.8928 + 1.0000 + 0.4307 + 0.3869 = 6.7104

Step 3 — nDCG@5:
nDCG@5 = DCG@5 / IDCG@5 = 5.9408 / 6.7104 ≈ 0.8853

Interpretation: The retrieval is good but not ideal (~0.89 / 1.00). Two issues: (i) the non-relevant
Doc C sits at rank 3, displacing a relevant document; (ii) the system missed 4 relevant documents
that exist in the corpus (Recall@5 = 0.5). Adding re-ranking and increasing k would push nDCG@5
closer to 1.

## [Page 5]

### Q4 [6M]
​ ​[6 Marks]
Scenario: A user says: "Book a table for four at La Piazza for 7 p.m. on Friday."
The reference slots are:
Slot
Reference Value
RESTAURANT La Piazza
PARTY_SIZE
4
TIME
7:00 p.m.
DAY
Friday
The system fills:
Slot
System Value
RESTAURANT La Piazza
PARTY_SIZE
2
TIME
7:00 p.m.

a)Calculate the Slot Error Rate (SER). [4 marks]

b) What is the Task Success Rate metric? How does it complement SER as an end-to-end evaluation
measure?   [2 marks]


SOLUTION

a)​ Formula: ( 1 Mark)
SER= # of Inserted+Deleted+Substituted/ # of Total Reference Slots
Compare reference vs. system output slot by slot:
Slot
Referenc
e
System
Verdict
RESTAURAN
T
La Piazza
La
Piazza
✅ Correct
PARTY_SIZE
4
2
🔄
Substituted
TIME
7:00 p.m.
7:00
p.m.
✅ Correct
DAY
Friday
(absent)
❌ Deleted
Count errors: ( 1 Mark)
Inserted = 0 (no extra slots added that weren't in the reference)
Deleted = 1 (DAY slot is missing from system output)
Substituted = 1 (PARTY_SIZE: 4 → 2)
Apply the formula:

## [Page 6]

SER=(0+1+1)/4=2/4=0.5  ( 2 Marks)
Conclusion: 2 out of 4 slots were incorrectly handled — one substitution and one deletion —
yielding a SER of 50%.
b)TSR is dialogue-level — together they give a complete NLU + DM quality picture( End to
end evaluation). SER is utterance-level; ( 2 Marks)

### Q5 [6M]
​ [6 Marks]
An OTT platform analyzed 10,000 tweets related to a newly released web series.
Sentiment Number of Tweets
Positive
6,500
Neutral
2,000
Negative 1,500
a) Calculate the percentage of positive, neutral, and negative tweets. (2 Marks)
b) Which sentiment dominates public opinion? (1 Mark)
c) Suggest a suitable sentiment analysis approach for analyzing millions of social media posts in
real time. (2 Marks)
d) Mention two challenges likely to occur in social media sentiment analysis. (1 Mark)
SOLUTION
Positive: 6500/10000×100=65
Neutral: 2000/10000×100=20%
Negative: 1500/10000×100=15%
Dominant sentiment: Positive
Suitable approach: Fine-tuned RoBERTa/BERT or LLM-based sentiment analysis.
Challenges:
●​ Sarcasm
●​ Multilingual/Code-switched text
These examples align well with the real-world case studies discussed in sentiment analysis courses
and are suitable for 6–8 mark university examination questions.
​
​
​
​
​

***********
