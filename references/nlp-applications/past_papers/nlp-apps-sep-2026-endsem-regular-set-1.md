---
subject: nlp-applications
source_type: past_papers
original_file: "raw_sources/nlp-applications/electives/Past Question Papers/NLP Apps - Sep 2026 - Endsem Regular Set 1.doc"
sha256: cbf6e5a82ba3f8792f5b1f2a73984c38c82c2f0c978f679b1466229e14bb99c6
page_count: 1
---

# NLP Apps - Sep 2026 - Endsem Regular Set 1

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
First / Second Semester 2025-2026

Comprehensive Examination
(EC-3 Regular)

Course No.       :  AIML* ZG519
Course Title           :  Natural Language Processing Applications
Nature of Exam   : Open Book
Weightage        : 35%
Duration         : 2 Hours
Date of Exam           : ****     (FN)
Note to Students:
1. Please follow all the Instructions to Candidates given on the cover page
of the answer book.
2. All parts of a question should be answered consecutively. Each answer
should start from a fresh page.
3. Assumptions made if any, should be stated clearly at the beginning of
your answer.

1. [2+2+3 =7 Marks]
Use case: A multinational bank deploys  an  AI  assistant  within  its
mobile banking application to help customers perform secure operations
such as reporting lost cards, disputing  transactions,  checking  loan
status, and resolving payment failures. The system  must  authenticate
users, maintain multi-turn conversation context, comply  with  banking
regulations, respond within two seconds,  and  dynamically  adapt  its
interaction style when customers become increasingly frustrated during
unresolved issues.  It  should  also  recognize  recurring  complaints
across sessions and determine when  to  escalate  conversations  to  a
human  agent  without  interrupting  the   ongoing   workflow.   These
requirements demand an  architecture  capable  of  combining  business
workflows, contextual reasoning, conversation  history,  and  adaptive
response strategies while ensuring high task completion  and  customer
satisfaction.

Note : Answer in no more than three well-articulated sentences to each
of the given below for justification-based questions. No marks will be
provided for definitions or copy of the existing formulas in open book
exam. Vague answers will be penalized.

a) Discuss the rationale in the role of sentiment analysis module for the
given use case. What is the level of sentiment  analysis  best  suits?
Justify why other levels won’t work.
b) To facilitate the corporate needs given, which of  the  below  is  the
most suitable for the case. Note: Even if everything seems like  valid
reasonable choices, only one among the listed is the best  choice  for
the given case, which needs to be identified and justified correctly.
i. Goal-oriented chatbot
ii. Open domain-based Q&A chatbot
iii. LLM based chatbot
c) Draw the  architecture  diagram  illustrating  the  NLP  application
pipeline for the organization with focus on which part/component  of
the conversational agents are influenced by the results of sentiment
analysis.


2. [3+2+2 = 7 Marks]
Scenario. A technology firm deploys an NLP model that screens resumes and
predicts whether a candidate is “Suitable for interview” (positive class,
Ŷ = 1). The audit team evaluates the model separately on two applicant
groups - Group A and Group B - each containing 100 candidates with a
known ground-truth “Qualified” label (Y = 1). The audit produced the
following confusion-matrix counts:


|Group                |TP        |FN        |FP        |TN        |
|Group A (N = 100)    |40        |10        |20        |30        |
|Group B (N = 100)    |25        |25        |5         |45        |


Definitions provided: SR = (TP + FP) / N ;   TPR = TP / (TP + FN) ;   FPR
= FP / (FP + TN).
(a) [3 marks] Compute SR for each group; the Demographic Parity
Difference DPD = | SR(A) − SR(B) |; and the Disparate Impact ratio DI =
SR(lower) / SR(higher). Using the four-fifths (80%) rule, state whether
the model exhibits adverse impact.
(b) [2 marks] Compute TPR for each group and the Equal Opportunity
Difference EOD = | TPR(A) − TPR(B) |; compute FPR for each group; and
state, with justification, whether Equalized Odds (equal TPR and equal
FPR) holds.
(c) [2 marks] Compute the overall accuracy for each group. Explain why
identical accuracy does not justify deployment.

3.    [4+3 = 7 Marks]
A) Consider a simplified parallel corpus: English "big dog" → German "hund
groß". [4 Marks]
Starting with uniform translation probabilities [pic] for all pairs in the
vocabulary {big, dog} × {hund, groß}:
i) E-Step [1 mark]: Calculate the alignment posterior probabilities
[pic]for all target positions [pic].
ii) M-Step [2 marks]: Update the translation probability [pic],
showing the count collection and normalization steps.
iii) Analysis [1 mark]: Does IBM Model 1 penalize the "swapped" word
order in German (Noun-Adjective vs Adjective-Noun)? Briefly explain
why or why not based on the model's assumption about alignment
probabilities.

B) Calculate the BLEU score for the following translation.
Reference: "Machine learning improves productivity" (4 words)
Candidate: "Machine learning improves" (3 words)
Calculate:
i. Unigram Precision (p₁)
ii. Bigram Precision (p₂)
iii. Brevity Penalty (BP) using: BP = e^(1-r/c) if c < r, else 1
Leave your answer in terms of e.
iv. Final BLEU Score: BLEU = BP × √(p₁ × p₂)


4. [3+2+2=7 Marks]
Scenario: An IE pipeline (NER → Relation Extraction → Event Extraction)
processes technology-industry news. Consider the article excerpt below.

|“Bengaluru, India – On 5 January 2026, CloudNova Technologies announced |
|that it had acquired DataSprint Pvt. Ltd. for $40 million. Its CEO Meera|
|Nair said the integration will be completed by March 2026, adding that  |
|data migration would take six weeks, with a customer briefing scheduled |
|for next Monday. DataSprint was founded in Pune in 2018.”               |

|Gold Standard (Human Annotation) –  |System (NER) Output – 9 entities    |
|11 entities                         |                                    |
|1. Bengaluru (LOCATION)             |1. Bengaluru (LOCATION)             |
|2. India (LOCATION)                 |2. 5 January 2026 (DATE)            |
|3. 5 January 2026 (DATE)            |3. CloudNova Technologies           |
|4. CloudNova Technologies           |(ORGANIZATION)                      |
|(ORGANIZATION)                      |4. DataSprint Pvt. Ltd. (PERSON)    |
|5. DataSprint Pvt. Ltd.             |5. $40 million (MONEY)              |
|(ORGANIZATION)                      |6. Meera Nair (PERSON)              |
|6. $40 million (MONEY)              |7. March 2026 (DATE)                |
|7. Meera Nair (PERSON)              |8. Pune (LOCATION)                  |
|8. March 2026 (DATE)                |9. CEO (PERSON)                     |
|9. DataSprint (ORGANIZATION)        |                                    |
|10. Pune (LOCATION)                 |                                    |
|11. 2018 (DATE)                     |                                    |


Tasks:
• Part (a) [3 marks]: Using exact match (span AND type must both be
correct), identify TP, FP and FN counts for the NER output, and
compute Precision, Recall and F1-score (up to 3 decimal places).
• Part (b) [2 marks]: From the gold entities, write FOUR binary relation
triples of the form Relation(Arg1, Arg2) that are stated in the text,
covering: (i) the acquisition, (ii) the CEO employment relation, (iii)
the founding location, and (iv) the founding year. (½ mark each)
• Part (c) [2 marks]: (i) For the acquisition event, identify the event
trigger word and fill the template {Acquirer, Acquired, Price, Time}.
(1 mark)  (ii) Classify each of the following temporal expressions as
ABSOLUTE, RELATIVE or DURATION: “5 January 2026”, “six weeks”, “next
Monday”. (1 mark)
5. [2+2+1+1+1=7 Marks]
A startup wants to pre-train a 110-billion-parameter language model
from scratch on 220 billion tokens. They have access to GPUs rated at
440 TFLOP/s, expect to achieve 30% Model FLOP Utilization (MFU), and
pay $3.00 per GPU-hour. (Use the training-FLOPs approximation C ≈ 6 ×
params × tokens.)
a) Calculate the total training compute (C) required, in FLOPs. [2
marks]
b) Calculate the effective GPU-hours (H) needed. [2 marks]
c) Calculate the total training cost in USD. [1 mark]
d) If the team applies deduplication (Lee et al., 2022) and cuts the
token count in half while maintaining model quality, what is the new
cost, and what percentage is saved? [1 mark]
e) After training, the team must deploy the 110B model for inference
on GPUs with 80GB of memory each. Calculate the memory footprint of
the model in FP16 (2 bytes/param) and INT4 (0.5 bytes/param), and
state how many 80GB GPUs are required at each precision. [1 mark]


***********

-----------------------
No. of Pages        = 3

No. of Questions = 5
