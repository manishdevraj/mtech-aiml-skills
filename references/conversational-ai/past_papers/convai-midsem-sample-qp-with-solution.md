---
subject: conversational-ai
source_type: past_papers
original_file: "raw_sources/conversational-ai/electives/Past Question Papers/ConvAI - Midsem Sample QP with Solution.pdf"
sha256: f4c8aebf25a60c399ecc755d4151284461d92d92027ef3db043e2719082ee0a8
page_count: 4
---

# ConvAI - Midsem Sample QP with Solution

## [Page 1]

Format of Question paper for Mid-Semester Test [For End-Semester refer page-2]


Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
First / Second Semester 20**-20**

Mid-Semester Test
(EC-2 Regular/ EC-2 Make-up)

Course No.

:
Course Title
:  Conversational AI
Nature of Exam
: Closed Book (As per Course Handout)
Weightage

: 30% (As per Course Handout)
Duration

: 2 Hours
Date of Exam
:
Note to Students:
1. Please follow all the Instructions to Candidates given on the cover page of the answer book.
2. All parts of a question should be answered consecutively. Each answer should start from a fresh page.
3. Assumptions made if any, should be stated clearly at the beginning of your answer.



### Q1
Q1
Given the scenario: “A user asks a conversational agent to track the delivery status of an
online order.”
Explain the scenario how a modern conversational agent processes this request using the 7-
step pipeline: Request-Routing-Reasoning-Tool Invocation-Memory-Safety-Response.

(7 Marks)

i. Request
The agent receives the user query, identifies the intent as an order tracking request,
extracts key entities such as the order ID, and validates the input.
ii. Routing
The request is classified as an e-commerce service query and routed to the order
management or logistics workflow.
iii. Reasoning
The LLM plans the required steps, including verifying the order ID and deciding
which backend systems must be queried to obtain delivery information.
iv. Tool Invocation
The agent invokes external order management and logistics APIs to fetch the
current shipment status and expected delivery time.
v. Memory
The agent stores the interaction context, such as recently tracked orders, to improve
continuity in future conversations.
vi. Safety
Privacy and security checks are applied to ensure that order details are shared only
with the authenticated user and sensitive information is protected.
vii. Response
The agent generates a natural language response and informs the user of the current
delivery status in a clear and concise manner.


### Q2
Q2
Compare Encoder-Only, Decoder-Only, and Encoder–Decoder Transformer architectures.
Explain which architecture is most suitable for text classification, machine translation, and
code synthesis, with justification based on their context-processing mechanisms.
(6 Marks)


Architecture
Context Processing
Best Task
Reason
Encoder-Only
Bidirectional self-
attention
Text
Classification
Needs full-context
understanding
Decoder-Only
Masked self-
attention (causal)
Code Synthesis
Requires sequential, step-
wise generation
Encoder–
Decoder
Bidirectional +
cross-attention
Machine
Translation
Needs strong input–output
alignment

2 marks
each
No. of Pages        =  2
No. of Questions =  5

## [Page 2]

### Q3
Q3

Explain (with flow diagrams) the three steps (SFT, Reward model and PPO) in training the
InstructGPT model

(6 Marks)


Step
Explanation
1.Supervised Fine Tuning
Base LLM trained with human demonstrations
2.Reward Model Training
Reward model trained with human preference
ranking
4. RLHF/PPO
Optimize policy using Reward feedback







Explanation:
3 marks and
diagram:3
marks

### Q4
Q4
Why is free-form text output unsuitable for automation systems? What approach can be
used to overcome this limitation?
(5 Marks)

Why it fails for automation: Software cannot read sentences. If you try to feed that
paragraph into any app or a database, the code breaks because it is looking for specific
numbers, not a story. It is unpredictable and inconsistent. (1 mark)
No type safety, Ambiguity, requires complex regex parsing, breaks downstream API
integrations and automation pipelines (2 marks)
Solution: Structured output (1 mark) , example: JSON Schema (1 mark)



### Q5
Q5
The training objective function of direct preference optimization is


a)
Explain the main objective of this equation. (2 marks)
b)
A code review assistant is trained using DPO to prefer secure and efficient code.
For a given prompt x, two responses are evaluated:
•
Secure and optimized code (preferred)
•
Insecure or inefficient code (rejected)
The model and reference probabilities are:

(2+4=6
Marks)

## [Page 3]

Model
Reference model
(πref)
Current model (πθ)
P(Secure and
optimized code | x)
0.50
0.25
P(Insecure or
inefficient code | x)
0.20
0.40
Given β=0.1, compute the DPO loss. (4 MARKS)

### Q5
Q5
Sol
a) Maximize the probability of the winning answer and minimize the probability of
losing answer. (2 marks)
b) yw: Secure and optimized code (preferred)
yl: Insecure or inefficient code (rejected)
Preferred response = 0.5/0.25 = 2 (0.5 mark)
Rejected response = 0.2/0.4 = 0.5 (0.5 mark)
Log ratios = log (2) = 0.693 and log (0.5) =  -0.693 (0.5 mark)
Difference of log ratios = 0.693- (-0.693) = 1.386 (0.5 mark)
b *(Difference of log ratios) = 0.1 * 1.386 = 0.1386 (0.5 mark)
Sigmoid (0.1386) = 0.535 (0.5 mark)
Final DPO loss = -log (0.535) =0.63 (1 mark)





***********

## [Page 4]


<!-- vision-ocr -->
*(The provided image is entirely blank. No text or questions are present to transcribe.)*
<!-- /vision-ocr -->

