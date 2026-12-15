---
subject: nlp-applications
source_type: past_papers
original_file: "raw_sources/nlp-applications/electives/Past Question Papers/NLP Apps - Jun 2026 - Midsem Regular with solution.pdf"
sha256: 7ac1840d7ebf9889f5290146dc98dfa501df17741d7c45b2c9b16796f70c3b48
page_count: 6
---

# NLP Apps - Jun 2026 - Midsem Regular with solution

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
First / Second Semester 2026-2027

Mid-Semester Test
(EC-2 Regular)

Course No. ​
​
:  AIMLCZG19
Course Title ​ ​
:  NLP Applications
Nature of Exam ​
: Closed Book
Weightage ​
​
: 30%
Duration ​
​
: 2 Hours
Date of Exam ​​
:  21st June 2026 (FN)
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
Use case: In an e-commerce platform, the search engine is a critical component that directly affects
user experience and conversion rates. The search query input by users only in text format can often
contain typos or grammatical errors, which can lead to irrelevant search results. Implementing an
effective spell checker and grammar correction system is essential to ensure that users find what
they are looking for, even when their input contains errors. For instance, if a user types "samsumg
tv" instead of "samsung tv", the system should be able to correct the typo and provide results for
Samsung TVs.
a)​ Discuss the trade-offs between precision and recall in the context of spell checkers for
e-commerce search engines. How might prioritizing one over the other impact user
experience? Justify your reasoning in no more than two well-articulated sentences.
b)​ Identify the types of errors , in below user search queries :
i.​
"I want to buy a samsumg tv"
ii.​
"The price of tvs are very high"
c)​ Explain the procedure of “Noisy Channel” algorithm using any example for the given use
case.
SOLUTION
a)​ Precision refers to the accuracy of the corrections suggested, while recall refers to the ability
of the system to detect all possible errors.
●​ (1 mark) Prioritizing precision over recall might lead to fewer false positives but
could also mean missing actual errors, potentially frustrating users.
●​ (1 mark) On the other hand, prioritizing recall might catch more errors but could
also suggest more incorrect corrections, confusing users.
b)​
i.​
(1 mark) Non-word errors (e.g., "samsumg”)
ii.​
(1 mark) Syntactic errors (e.g., "The price of tvs are very high").
c)​ List the steps with any simple example(even one word if fine from ecommerce example.
There is no need to show the results with student assumed examples) but the formula of the
noisy model is must:
(1 mark)
i.​
Observe misspelled word x
ii.​
Generate candidate corrections w1,w2,…,wn
iii.​
Compute language-model probability P(wi) priors

## [Page 2]

iv.​
Compute error-model probability P(x∣wi)
v.​
Calculate: Score(wi)=P(x∣wi)P(wi)
(1 mark)
vi.​
Choose:  w =argmax (P(x∣wi)P(wi)) from all wi’s



### Q2
​ [2+2+2=6Marks)
A healthcare organization wants to build an AI assistant to help doctors answer questions using
clinical guidelines, patient records, drug databases, and recent medical research papers.​
​
Explain which RAG approach (Naïve RAG, Graph RAG, or Agentic RAG) is most suitable for the
following tasks:​
i) Retrieving answers directly from clinical guidelines.​
ii) Identifying relationships among drugs, diseases, and treatments.​
iii) Handling complex queries that require searching multiple sources and performing reasoning.​
Justify each of the questions with well-articulated 2 sentences and sample examples for each​


SOLUTION
Approach and Justification
i) Naïve RAG: Suitable for retrieving answers from clinical guidelines using vector similarity
search.​
ii) Graph RAG: Suitable for discovering relationships among drugs, diseases, and treatments using a
knowledge graph.​
iii) Agentic RAG: Suitable for complex medical research questions because it can decompose
queries, use tools, retrieve information iteratively, and reason across multiple sources.​
​
Marking Scheme
Component
Expected Answer
Marks
Naïve RAG
Correct identification and
explanation
2
Graph RAG
Relationship reasoning
using knowledge graph
2
Agentic RAG
Complex reasoning and
tool use
2


### Q3
​ ​
​
​
​
​
​
​
[3 + 2 + 1 = 6 Marks]

A customer support team has built two Question Answering systems (System A and System B) for
their online retail platform. Each system, when given a user question, returns a ranked list of three
(top-3) candidate answers. Three test questions are used, each having exactly ONE correct gold
answer.

Gold Answers:
•​

### Q1
"How do I reset my password?"  →  Gold: "Click 'Forgot Password' on the login page"
•​

### Q2
"What is the refund window for purchases?"  →  Gold: "30 days from purchase"
•​

### Q3
"Where can I track my order?"  →  Gold: "Use the tracking link in your confirmation
email"

System A (ranked top-3 answers):
•​

### Q1
(1) Reset email link, (2) Click 'Forgot Password' on the login page, (3) Contact support
•​

### Q2
(1) 30 days from purchase, (2) 60 days from purchase, (3) 15 days from purchase
•​

### Q3
(1) Use the tracking link in your confirmation email, (2) Check our website, (3) Contact
courier

## [Page 3]

System B (ranked top-3 answers):
•​

### Q1
(1) Contact support, (2) Reset email link, (3) Click 'Forgot Password' on the login page
•​

### Q2
(1) 60 days from purchase, (2) 30 days from purchase, (3) 15 days from purchase
•​

### Q3
(1) Check our website, (2) Use the tracking link in your confirmation email, (3) Contact
courier

Tasks:
A. Compute the Mean Reciprocal Rank (MRR) for System A and System B. State the rank of the
first correct answer for each query, then apply MRR = (1/N) × Σᵢ (1 / rankᵢ). (3 marks)
B. Compute Hits@1 and Hits@3 for both systems, where Hits@k = (number of queries whose gold
answer appears within rank k) / (total queries). (2 marks)
C. Based on all three metrics together, recommend which system the team should deploy in 1–2
lines. (1 mark)                                               ​​
​
​
​
​


SOLUTION

Part A — Mean Reciprocal Rank (3 marks)
Formula: MRR = (1/N) × Σ (1 / rank of first correct answer per query); here N = 3.

System A — Rank of first correct answer per query:
•​

### Q1
Correct answer at rank 2 → RR = 1/2 = 0.5000
•​

### Q2
Correct answer at rank 1 → RR = 1/1 = 1.0000
•​

### Q3
Correct answer at rank 1 → RR = 1/1 = 1.0000
MRR(A) = (0.5 + 1 + 1) / 3 = 2.5 / 3 = 0.8333

System B — Rank of first correct answer per query:
•​

### Q1
Correct answer at rank 3 → RR = 1/3 ≈ 0.3333
•​

### Q2
Correct answer at rank 2 → RR = 1/2 = 0.5000
•​

### Q3
Correct answer at rank 2 → RR = 1/2 = 0.5000
MRR(B) = (1/3 + 1/2 + 1/2) / 3 = 1.3333 / 3 ≈ 0.4444

Part B — Hits@1 and Hits@3 (2 marks)
System A: ranks of first correct = (2, 1, 1)
•​
Hits@1 = queries with rank ≤ 1 = {Q2, Q3} = 2 → 2 / 3 ≈ 0.6667
•​
Hits@3 = queries with rank ≤ 3 = {Q1, Q2, Q3} = 3 → 3 / 3 = 1.0000

System B: ranks of first correct = (3, 2, 2)
•​
Hits@1 = queries with rank ≤ 1 = {} = 0 → 0 / 3 = 0.0000
•​
Hits@3 = queries with rank ≤ 3 = {Q1, Q2, Q3} = 3 → 3 / 3 = 1.0000

Part C — Recommendation (1 mark)
Both systems achieve Hits@3 = 1.0 (every gold answer is somewhere in the top-3). But System A
places the gold at rank 1 for 2 of 3 queries (Hits@1 = 0.6667) versus 0 for System B, and its MRR
(0.8333) is almost double System B's (0.4444).
→ Deploy System A: its correct answers consistently appear at the top of the ranking, which is
what users actually see first.

## [Page 4]

### Q4
​
A user interacts with a restaurant reservation system:               ​
​
​
​
​
U1: "I'd like to make a reservation for tonight."​
A1: "What time would you prefer?"​
U2: "How about 7 PM? And I need a table for 4 people."​
A2: "Perfect! What name should I put the reservation under?"​
U3: "It's under Johnson."​
A3: "Great! I've booked you for 4 at 7 PM. Confirmation sent to your email."
a)​ Classify each utterance (U1-U3, A1-A3) by dialogue act type: Constative, Directive, Commissive,
or Acknowledgment. Provide brief justification for each.           ​
b)​ Illustrate the significance of "Coreference resolution" in conversation AI in two sentences briefly.
Identify its use in the given user interaction dialogue.
​​
​
​
​
​
​
​
​

SOLUTION
a) Dialogue Act Classification
Utterance
Dialogue Act Type
Justification
U1: “I'd like to make
a reservation for
tonight.”
Directive
The
user
is
indirectly
requesting
the
restaurant reservation system to initiate the
booking process. The main purpose of the
utterance is to make the system take action,
so it is classified as a Directive.
A1: “What time
would you prefer?”
Directive
The system asks the user to provide missing
information, namely the preferred reservation
time. Since it requires a response from the
user, it is a Directive.
U2: “How about 7
PM? And I need a
table for 4 people.”
Constative
The user provides factual reservation details:
time = 7 PM and party size = 4 people.
Hence, it is a Constative.
A2: “Perfect! What
name should I put
the reservation
under?”
Acknowledgment
+ Directive
“Perfect!” acknowledges the user’s previous
response. The question asks the user to
provide the reservation name, so it is also a
Directive.
U3: “It's under
Johnson.”
Constative
The user provides factual information by
giving the name Johnson for the reservation.
Therefore, it is a Constative.
A3: “Great! I've
booked you for 4 at 7
PM. Confirmation
sent to your email.”
Acknowledgment
+ Constative
“Great!”
acknowledges
successful
completion. “I've booked you for 4 at 7 PM”
and “Confirmation sent to your email” state
completed actions and confirmed booking
details, so they are Constative. It is not
Commissive because the system is not
promising a future action.
b) Significance of Coreference Resolution
Aspect
Answer
Significance
Coreference resolution helps conversation AI identify when different
words or phrases refer to the same entity across turns. It improves
dialogue understanding by linking pronouns or shortened references to
the correct previous information.

## [Page 5]

Use in the
given dialogue
In U3, the word “It” in “It’s under Johnson” refers to the reservation. In
A3, “for 4 at 7 PM” refers back to the user’s earlier details in U2, namely
a table for 4 people at 7 PM.



​


### Q5 [6M]
​ A company collected the following customer reviews for a smartphone: [6 Marks]

Review 1: The camera quality is amazing.
Review 2: The battery life is poor.
Review 3: The camera takes excellent photos.
Review 4: The battery drains quickly and performance is smooth.
Review 5: The camera quality is fantastic but the price is expensive.
Review 6: The display is bright and clear.
Review 7: The battery life is disappointing.
Review 8: The performance is excellent but the phone is expensive.

sentiment_lexicon = {
"amazing": 3,
"excellent": 3,
"good": 2,
"smooth": 2,
"poor": -2,
"terrible": -3,
"expensive": -2,
"disappointing": -3,
"fantastic": 3,
"bright": 2,
"clear": 2
}

SOLUTION

(i)​
Extract the aspect
(ii)​
Rank the aspects
(iii)​
Score the aspects
(iv)​
Identify the top positive and top negative aspects.​
​
​
​
​
​
​​
​
​
​
​


Step 1 Extract Aspects (2 marks)
Review  : Aspect(s)
1 : Camera
2 : Battery
3 : Camera
4 : Battery, Performance
5 : Camera, Price
6 : Display
7 : Battery

## [Page 6]

8 : Performance, Price
Step 2 : Rank The Aspect (1 mark)
Rank : Aspect : Count
1 : Camera : 3
2 : Battery : 3
3 : Performance : 2
4 : Price : 2
5 : Display : 1
Step 3 : Calculate Sentiment Score of aspect (2 marks)
Aspect : Sentiment Words : Calculation : Total Score
Camera : amazing, excellent, fantastic : 3 + 3 + 3 : +9
Battery : poor, drains quickly, disappointing : -2 + -2 + -3 : -7
Performance : smooth, excellent : 2 + 3 : +5
Price : expensive, expensive : -2 + -2 : -4
Display : bright, clear : 2 + 2 : +4
Step 4 : Final Ranking by Sentiment Score (1 mark)
Top Positive Aspects ( Students can rank aspect either by score or count)
Rank : Aspect : Score
1 : Camera : +9
2 : Performance : +5
3 : Display : +4
Top Negative Aspects
Rank : Aspect : Score
1 : Battery : -7
2 : Price : -4
***********
