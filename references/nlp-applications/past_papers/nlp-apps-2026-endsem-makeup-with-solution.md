---
subject: nlp-applications
source_type: past_papers
original_file: "raw_sources/nlp-applications/electives/Past Question Papers/NLP Apps - 2026 - Endsem Makeup with solution.pdf"
sha256: db5416e975045f0f4a6138c64693edf7081c36c67557d71eeef7d4960ddad698
page_count: 6
---

# NLP Apps - 2026 - Endsem Makeup with solution

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
First / Second Semester 2025-2026

Comprehensive Examination
(EC-3 Make-up)

Course No. ​
​
:  AIML* ZG519
Course Title ​
​
:  Natural Language Processing Applications
Nature of Exam ​
: Open Book
Weightage ​
​
: 35%
Duration ​
​
: 2 Hours
Date of Exam ​ ​
: ****​ (FN/AN)
Note to Students:
1.​ Please follow all the Instructions to Candidates given on the cover page of the answer book.
2.​ All parts of a question should be answered consecutively. Each answer should start from a fresh page.
3.​ Assumptions made if any, should be stated clearly at the beginning of your answer.


### Q1
​          [2+2+3=7 Marks]
Use case: A global consumer brand requires an automated analytics platform with a dashboard to
track millions of unstructured, slang-heavy customer social posts in real time without human latency,
while instantly synthesizing massive corporate legal and public relations document repositories into
concise daily executive briefings real time. The system must process high-volume data streams
concurrently without dropping conversation threads, requiring extreme fault tolerance, exact
contextual sentiment on highly informal language comments on product’s features, and instantaneous
multi-document summarization under strict processing speed constraints. Thus, the analytics require
simultaneously preserving unfiltered emotional slang while querying internal document libraries for
context.
Note : Answer in no more than three well-articulated sentences to each of the given questions below.
No marks will be provided for definitions or copy of the existing formulas in open book exam. Vague
answers will be penalized.
a)​ Discuss the rationale in the role of grammatical error correction module for the given use case.
b)​ To facilitate the corporate needs given which of the below is the most suitable for the case. Note:
Even if all seems like valid reasonable choices, only one among the listed is the best choice for
the given case, which needs to be identified and justified correctly.
i.​
LLM based extractive Q&A
ii.​
LLM based summative Q&A
iii.​
RAG based extractive Q&A
iv.​
RAG based summative Q&A
c)​ Consider a test batch of social media posts with nine positive and five negative sentiments were
evaluated by sentiment analyzer resulting in with 8 correct positive detections, 2 false positives
and 1 false negative Compute the F1 score of the analyzer.
a)​ (1 Mark ) Brand crisis monitoring relies heavily on raw consumer text, internet slang, and passionate
emotional outbursts. Applying GEC would distort aspect-level targets (e.g., product features or slang).
(1​ Mark) Hence GEC SHOULD NOT BE implemented !
b)​ (1 mark) Identification of RAG-based Summative QA
(1​Mark) RAG QA will pulls real-time corporate/legal policy documents to summarize why a specific
crisis Issue of a product is trending
c)​ (1 mark) Precision (
) =

(1 mark) Recall (
) =

(1 mark) F1-Score =

## [Page 2]

### Q2
​ ​
​
​
​
​
​
​
​
​
[Marks]
Scenario. As in the bias lab, a TF-IDF + Logistic-Regression classifier predicts whether a resume is
shortlisted (positive class = 1). It was trained on a biased set (male-name resumes labelled 1,
female-name resumes labelled 0) and audited by group. The audit produced:

Group
Positive-prediction (selection) rate
Accuracy
male
1.00
1.00
female
0.00
1.00


(a)  [3 marks] Compute the demographic-parity difference (max selection rate − min selection rate)
across the two groups. Both groups have accuracy 1.00 - explain why identical accuracy does not
make the model fair and name the fairness metric being violated.
(b)  [2 marks]  The counterfactual test swaps only the name on an otherwise identical resume. For
“… 8 years’ experience in Python Spark AWS Kubernetes data platform leadership”, the model
returns P(shortlist) = 0.546 for Mark and 0.454 for Priya. Compute the counterfactual difference
|P₍A₎ − P₍B₎|. The lab flags an issue when the difference exceeds 0.05 - does this case pass or fail?
Which fairness metric does the test operationalize?
(c) [2 marks] After the lab applies its mitigation and re-tests the same two resumes, both return
P(shortlist) = 0.500. Compute the new counterfactual difference and state whether the check now
passes. Name the two mitigation techniques and, in one line, why masking the name closes the gap.
Answer 2
(a) Demographic parity
•​ Demographic-parity difference = max(selection) − min(selection) = 1.00 − 0.00 = 1.000.
•​ Both groups score accuracy 1.00, so on aggregate accuracy the model looks perfect - but it shortlists
100% of male and 0% of female candidates. Accuracy here only reflects that the model reproduced the
biased labels perfectly; it says nothing about fairness. Violated metric: Demographic Parity.
▶ DP difference = 1.000; equal accuracy (1.00) hides a total selection gap → Demographic
Parity violated.
(b) Counterfactual test
•​ Counterfactual difference = |0.546 − 0.454| = 0.092.
•​ Threshold = 0.05; since 0.092 > 0.05 → the test FAILS (fairness issue flagged). It operationalizes
Counterfactual fairness.
▶ |Δ| = 0.092 > 0.05 → fails; metric = Counterfactual fairness.
(c)  After mitigation
•​ New counterfactual difference = |0.500 − 0.500| = 0.000 ≤ 0.05 → the check PASSES.
•​ Techniques: name-masking + counterfactual data augmentation. Masking replaces the name token the
model had associated with the label, so the two identical skills resume receive identical scores.
▶ |Δ| = 0.000 → passes; name-masking + counterfactual augmentation.


### Q3
​   [4+3 = 7 Marks]
1. Consider the phrase: English “I am hungry” → Spanish “Tengo hambre”.
If we introduce a NULL token at index 0 of the source sentence (English: NULL I am hungry), the
source length becomes l = 4.
In IBM Model 1, if a Spanish word appears frequently in the corpus but does not consistently
co-occur with any specific English word, which source token is it more likely to align with after
many EM iterations: the NULL token or a random English word? Briefly justify.   [2 Marks]


2. BLEU Score Calculation [4 marks]: Calculate the BLEU score for the following translation:

## [Page 3]

Reference
“Patient confirms appointment today” (4 words)
Candidate
“Patient confirms appointment” (3 words)
Calculate:
1.​ Unigram Precision

2.​ Bigram Precision
: Count matching bigrams between candidate and reference.
3.​ Brevity Penalty (BP): Use
if
, else 1.0. Leave the
answer in terms of
.
4.​ Final BLEU

4.​ NMT Failure Mode [1 mark]: During deployment, the NMT model translates “Do not cancel the
patient appointment” as “Cancel the patient appointment.” Identify the specific type of translation error
and explain why it is risky in healthcare-related chatbot applications.
SOLUTION
1. Answer: NULL token.
In IBM Model 1, a frequently occurring Spanish word that does not consistently co-occur with any
particular English word is more likely to align with the NULL token after repeated EM iterations.
Justification: The NULL token accounts for target words that have no reliable alignment with any
specific source word. Therefore, EM can increase the probability t("Spanish word" ∣"NULL" )rather
than assigning the word randomly to an English token.


2. BLEU Score Calculation [4 marks]
Reference: Patient confirms appointment today​
Candidate: Patient confirms appointment
1. Unigram Precision
Candidate unigrams: Patient, confirms, appointment​
All 3 appear in the reference.
​

2. Bigram Precision
Candidate bigrams:
●​
Patient confirms
●​
confirms appointment
Reference bigrams:
●​
Patient confirms
●​
confirms appointment
●​
appointment today
Matching bigrams = 2 out of 2.
​

3. Brevity Penalty
Candidate length
, reference length
. Since
,
​

4. Final BLEU

## [Page 4]

​
​
​

So, the final BLEU score is:
​


3. NMT Failure Mode [1 mark]
This is a negation handling error or negation deletion error, where the model drops the phrase “Do
not” and reverses the intended meaning.
It is risky in healthcare chatbot applications because it can convert a safety-critical instruction into
the opposite action. In this case, the user intended that the appointment should not be cancelled,
but the mistranslation may cause the system or patient to treat it as a cancellation request, leading
to missed appointments, patient inconvenience, and potential clinical risk.


### Q4
​                                                 ​
​
​
​
​
​
[7 Marks]
Scenario: A fintech intelligence platform runs an IE pipeline over Indian banking news. Consider the excerpt
below.
“Mumbai – On 20 March 2026, FinEdge Capital announced a merger with TrustBank Ltd. valued at
₹900 crore. Regulatory approval from the Reserve Bank of India is expected within six months. Rohan
Mehta, who joined FinEdge Capital in 2015, will head the merged entity from New Delhi.”

Gold Standard – 10 entities
System (NER) Output – 8 entities
1. Mumbai (LOCATION)
2. 20 March 2026 (DATE)
3. FinEdge Capital (ORGANIZATION) – 1st
mention
4. TrustBank Ltd. (ORGANIZATION)
5. ₹900 crore (MONEY)
6. Reserve Bank of India (ORGANIZATION)
7. Rohan Mehta (PERSON)
8. FinEdge Capital (ORGANIZATION) – 2nd
mention
9. 2015 (DATE)
10. New Delhi (LOCATION)
1. Mumbai (LOCATION)
2. 20 March 2026 (DATE)
3. FinEdge Capital (ORGANIZATION) – 1st
mention
4. TrustBank Ltd. (ORGANIZATION)
5. ₹900 (MONEY)
6. Reserve Bank of India (LOCATION)
7. Rohan Mehta (PERSON)
8. 2015 (DATE)

Tasks:
•​ Part (a) [3 marks]: Using exact match (span AND type), identify TP, FP, FN and compute Precision,
Recall and F1. Note carefully how the partial span “₹900” and the wrong type for “Reserve Bank of
India” must be scored.
•​ Part (b) [2 marks]: Relation bootstrapping: the seed pair <FinEdge Capital, Mumbai> satisfies the
relation Headquartered-In(ORG, LOC). A search for this pair returns two sentences:
(1) “FinEdge Capital is headquartered in Mumbai.”
(2) “Mumbai-based FinEdge Capital reported record profits.”
(i) Generalize the two sentences into extraction patterns, writing X for the ORG and Y for the LOC. (1
mark)
(ii) Use your patterns to extract the new pair from: “Pune-based AgroLend raised fresh funding.” (1
mark)

## [Page 5]

•​ Part (c) [2 marks]: (i) For the merger event, identify the trigger and fill the template {Org1, Org2,
Deal-Value, Announcement-Time}. (1 mark)  (ii) Classify “20 March 2026”, “within six months” and
“2015” as ABSOLUTE, RELATIVE or DURATION. (1 mark)
Part (a): NER Evaluation  [3 marks]
•​ TP = 6: Mumbai, 20 March 2026, FinEdge Capital (1st), TrustBank Ltd., Rohan Mehta, 2015.  (1 mark
for TP/FP/FN)
•​ FP = 2: “₹900 (MONEY)” – partial span (gold span is “₹900 crore”), so under exact match it is an FP
and the gold entity is an FN; “Reserve Bank of India (LOCATION)” – wrong type.
•​ FN = 4: ₹900 crore (MONEY), Reserve Bank of India (ORGANIZATION), FinEdge Capital (2nd
mention), New Delhi.
•​ Precision = 6/8 = 0.750   (1 mark, incl. Recall)
•​ Recall = 6/10 = 0.600
•​ F1 = 2(0.750)(0.600)/(0.750+0.600) = 0.900/1.350 = 0.667   (1 mark)
Part (b): Bootstrapping  [2 marks]
•​ (i) Patterns: “X is headquartered in Y” and “Y-based X”, with X = ORG and Y = LOC. (1 mark; ½ each)
•​ (ii) Pattern “Y-based X” matches “Pune-based AgroLend” → new tuple: Headquartered-In(AgroLend,
Pune). (1 mark)
•​ (Grader note: this is the bootstrapping cycle from Session 13 — seed pair → contexts → generalized
patterns → new pairs, as in the Mark Twain/Elmira and DIPRE examples.)
Part (c): Event & Temporal  [2 marks]
•​ (i) Trigger: “merger” (accept “announced a merger”). Template: Org1 = FinEdge Capital; Org2 =
TrustBank Ltd.; Deal-Value = ₹900 crore; Announcement-Time = 20 March 2026. (1 mark)
•​ (ii) “20 March 2026” = ABSOLUTE; “within six months” = RELATIVE (deadline anchored to the
announcement date; also accept RELATIVE-with-DURATION reasoning if justified); “2015” =
ABSOLUTE. (1 mark)


### Q5
​               ​
​
​
​
​
​
​
​
​
[Marks]

A production LLM-based summarization API must handle peak demand. Given: prefill (prompt) time =
180ms, output length = 320 tokens, decode speed = 18ms/token, peak demand = 64 requests/second, batch
capacity = 48 requests/GPU.
a) Calculate the latency per request (L), in milliseconds and seconds. [2]​
b) Calculate the throughput per GPU (requests/second). [1]​
c) Calculate the minimum number of GPUs required to sustain peak demand. [1]​
d) If speculative decoding halves the effective decode time to 9ms/token, recompute the number of GPUs
required, and state the % reduction in fleet size. [1]​
e)  The summarization model itself has 30 billion parameters. Calculate its memory footprint in FP16 (2
bytes/param) and INT8 (1 byte/param), and state the minimum number of 40GB GPUs needed just to hold
the model weights at each precision. [2]
a) L = 180 + (320 × 18) = 180 + 5760 = 5940ms = 5.94s.
b) X = 48 ÷ 5.94 ≈ 8.08 req/s.
c) G = ⌈64 ÷ 8.08⌉ = ⌈7.92⌉ = 8 GPUs.
d) New L = 180 + (320 × 9) = 3060ms = 3.06s → New X = 48 ÷ 3.06 ≈ 15.69 req/s → New G = ⌈64 ÷ 15.69⌉
= 5 GPUs — a 37.5% reduction in fleet size.
e) FP16: 30×10⁹ × 2 = 60GB → ⌈60/40⌉ = 2 GPUs. INT8: 30×10⁹ × 1 = 30GB → ⌈30/40⌉ = 1 GPU —
quantization halves the weight-hosting footprint, compounding with the throughput gains in (d).

​
​
​
​
​
​
​
​
​
​
​

## [Page 6]


<!-- vision-ocr -->
***********
<!-- /vision-ocr -->

