---
subject: conversational-ai
source_type: past_papers
original_file: "raw_sources/conversational-ai/electives/Past Question Papers/ConvAI - 2025 - Midsem Regular with solution.pdf"
sha256: 1e377df5028575ef9fd321e773df68fb8635fc12c580c1d1de9984e4652e14e9
page_count: 6
---

# ConvAI - 2025 - Midsem Regular with solution

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
First / Second Semester 20**-20**

Mid-Semester Test
(EC-2 Regular)

Course No.

:  AIMLCZG521
Course Title
:  Conversational AI
Nature of Exam
: Closed Book
Weightage

: 30%
Duration

: 2 Hours
Date of Exam
:  20/06/2026 -FN
Note to Students:
1. Please follow all the Instructions to Candidates given on the cover page of the answer book.
2. All parts of a question should be answered consecutively. Each answer should start from a fresh page.
3. Assumptions made if any, should be stated clearly at the beginning of your answer.

Please Note:
A maximum of 12 main questions with Q.Nos. 1 to N.


### Q1
Q1

Explain the 7-stage Request-to-Response pipeline in an Agentic Conversational AI system. Using the scenario of a
healthcare agent responding to "Book me the earliest available appointment with a cardiologist near me and send
me a reminder", illustrate what happens at each stage.
Pipeline: Request → Routing → Reasoning → Tool Invocation → Memory → Safety → Response
6
Marks

### Q1
Q1
Sol
An Agentic Conversational AI system processes every user request through a structured 7-stage pipeline that
separates concerns: understanding (Request), dispatching (Routing), planning (Reasoning), acting (Tool Invocation),
remembering (Memory), validating (Safety), and communicating (Response). Each stage is explained below with
the healthcare booking scenario as illustration.

Stage 1: Request — Receive & Parse Input    [1 mark]
What happens:
The agent receives the raw natural language input and performs NLU — extracting intents, entities, and
validating the input for security (prompt injection defence). This is the entry point of the pipeline.
Healthcare scenario illustration:
Intent 1: book_appointment
Intent 2: set_reminder  (dual intent — both must be captured)

Entities extracted:
specialty       = cardiologist
time_preference = earliest
location        = user's current location (to be resolved)

Validation: Input sanitised; user authentication verified before proceeding.

Stage 2: Routing — Classify & Dispatch    [1 mark]
What happens:
The routing layer classifies the two intents and dispatches them to the appropriate sub-agents and tools. It
determines execution order: the appointment must be confirmed before a reminder can be scheduled.
Healthcare scenario illustration:
Dispatched to:
Primary  -> Healthcare Booking Sub-agent

No. of Pages        =  6
No. of Questions =  5

## [Page 2]

Secondary -> Notification/Reminder Sub-agent

Tools required:
find_doctors(), get_availability(), book_slot(), set_reminder()

Dependency flagged: set_reminder() can only execute after book_slot()
returns a confirmed Booking ID.

Stage 3: Reasoning — Plan the Task Sequence    [1 mark]
What happens:
The LLM reasons through the multi-step task, decomposes it into an ordered plan, identifies information gaps
(user's GPS location is needed), and decides the sequence of tool calls before any action is taken.
Healthcare scenario illustration:
Reasoning plan:
Step 1 -> Get user's GPS coordinates from profile/device
Step 2 -> Search cardiologists within 10 km radius
Step 3 -> Fetch earliest available slot across results
Step 4 -> Book the slot (requires pre-authorisation or
explicit user confirmation)
Step 5 -> Extract confirmed appointment datetime
-> Schedule reminder 60 minutes before appointment

Stage 4: Tool Invocation — Execute API Calls    [1 mark]
What happens:
The agent sequentially calls external APIs as per the reasoning plan. Each tool call returns structured data that
feeds into the next call — demonstrating chained, dependent tool use.
Healthcare scenario illustration:
find_doctors(specialty='cardiologist', lat=12.97, lon=77.59, radius_km=10)
-> [Dr. Sharma - Apollo, Dr. Mehta - Fortis, Dr. Rao - Manipal]

get_availability(doctor_ids=[...], preference='earliest')
-> Dr. Sharma | Tomorrow 9:00 AM (earliest slot found)

book_slot(doctor_id='sharma_001', slot='2026-06-04T09:00')
-> Booking confirmed | ID: HC-2026-88421

set_reminder(booking_id='HC-2026-88421', remind_before_minutes=60)
-> Reminder scheduled for 2026-06-04 at 08:00 AM

Stage 5: Memory — Store & Update Context    [1 mark]
What happens:
The memory system stores both short-term (session) and long-term (user profile) data. This enables the agent to
handle follow-up queries and personalise future interactions using vector + SQL hybrid storage.
Healthcare scenario illustration:
Short-term (session memory):
Booking ID, doctor name, slot, reminder status
-> Available for follow-ups: 'Can you reschedule it?'

Long-term (user profile store):
Preferred hospital  : Apollo (inferred from booking history)
Specialty history   : Cardiologist visit logged

## [Page 3]

Location            : Updated to current coordinates
Notification pref   : App reminder confirmed as opted-in

Stage 6: Safety — Validate & Guard    [1 mark]
What happens:
Before delivering the response, the safety layer verifies authorisation, redacts PII from logs, checks the booking
belongs to the correct user, ensures no medical advice was generated (scope boundary), and validates the tool
output is real — not LLM-hallucinated.
Healthcare scenario illustration:
Checks performed:
[PASS] Booking confirmed for authenticated user only — no data leakage
[PASS] PII (patient name, phone) redacted from system logs
[PASS] Response contains no unsolicited medical diagnosis or advice
[PASS] Notification channel validated as user opted-in
[PASS] Hallucination check: doctor name and slot verified against
confirmed API response — not LLM-generated content

Principle applied: Never rely on a single safety layer.

Stage 7: Response — Deliver Natural Output    [1 mark]
What happens:
The LLM generates a fluent, contextual, action-confirmed response by synthesising all tool outputs into a single
natural language reply. The response is formatted for the delivery channel (text/voice/app) and opens the door
for follow-up interaction.
Healthcare scenario illustration:
"I've booked you an appointment with Dr. Rajan Sharma
(Cardiologist) at Apollo Hospital, Koramangala, tomorrow
at 9:00 AM. Booking reference: HC-2026-88421.
I've also set a reminder for 8:00 AM so you have time
to prepare. Would you like directions to the clinic
or information on what to bring?"



### Q2
Q2
A) A retrieval system combines the results of a Dense Retriever and a Sparse Retriever (BM25) using Reciprocal
Rank Fusion (RRF). The top-ranked documents returned by each retriever are shown below.
Document
Dense Rank
Sparse Rank
Doc A
2
1
Doc B
1
3
Doc C
5
2
Doc D
3
5
Doc E
4
Not Retrieved
Doc F
Not Retrieved
4
The RRF score is computed as:
•
k=60
•
If a document is not retrieved by a system, its contribution from that system is 0.
Answer the following:
a) Calculate the RRF score for Doc A, Doc B, and Doc C. Show all calculations. [1.5 Marks]
b) Based on the computed scores and the given ranks, determine the final ranking of all six documents (highest
score first). [1 Mark]
c) Why is Reciprocal Rank Fusion often preferred over simply averaging retrieval scores from dense and sparse
retrievers? State one reason. [0.5 Mark]

B) A vector database contains 10,000 document embeddings. To speed up similarity search, an Inverted File (IVF)
index is created with 100 clusters (lists) using k-means clustering.
A query vector is assigned to its nearest cluster centroid. During retrieval, the system searches only the top 4 nearest
6
Marks

## [Page 4]

clusters instead of all clusters.
Answer the following:
a) Assuming the vectors are evenly distributed across clusters, calculate the average number of vectors stored in
each IVF cluster. [1 Mark]
b) During a search, how many vectors will be examined if only the top 4 clusters are searched? What percentage
reduction in search space is achieved compared to a brute-force search over all vectors? [1.5 Marks]
c) State one advantage and one disadvantage of using IVF-based ANN indexing compared to exact nearest-neighbor
search. [0.5 Mark]

### Q2
Q2
Sol

A) RRF(d) = 1/(k + rank_dense) + 1/(k + rank_sparse)  ·  If not retrieved, contribution = 0
RRF SCORES & FINAL RANKING
Final
rank
Document
Dense
rank
Sparse
rank
Dense
contrib
Sparse
contrib
RRF score
Score
1
Doc A
2
1
0.01613
0.01639
0.03252
1
2
Doc B
1
3
0.01639
0.01587
0.03227
2
3
Doc C
5
2
0.01538
0.01613
0.03151
3
4
Doc D
3
5
0.01587
0.01538
0.03126
4
5
Doc E
4
—
0.01563
0
0.01563
5
6
Doc F
—
4
0
0.01563
0.01563
5
Why RRF over simple score averaging?
RRF is preferred because it is rank-based, not score-based, so it sidesteps the score incompatibility problem
between dense and sparse retrievers. Dense retrieval scores (cosine similarity, typically 0–1) and BM25 scores
(unbounded, dependent on document length and corpus statistics) exist on completely different numerical scales —
naively averaging them would let whichever system produces larger raw numbers dominate. RRF only uses
the position of each document in its ranked list, making it robust to scale differences without needing any score
normalization.

B)
Solution
Total vectors in database = 10,000
•
Number of IVF clusters = 100
•
Clusters searched = 4
•
Assume vectors are evenly distributed across clusters.
Vectors per cluster=Total vectors/ Number of clusters =10,000/100=100
Each IVF cluster contains 100 vectors on average.
The system searches only the top 4 clusters.
Vectors examined=4×100=400
400 vectors are examined during retrieval.
Brute-force search 10,000 vectors
IVF search 400 vectors
Reduction 10,000−400=9,600 Percentage Reduction=9600/10000×100=96%
The search space is reduced by 96% compared to brute-force search.
IVF significantly reduces the number of vectors searched, resulting in much faster retrieval and lower computational
cost.
Because only a subset of clusters is searched, the true nearest neighbor may be located in an unsearched cluster,
leading to lower recall (approximate results).
Average vectors per cluster: 100
Vectors examined: 400
Search-space reduction: 96%
•
Advantage: Faster search by examining only relevant clusters.
•
Disadvantage: May miss the exact nearest neighbor, reducing retrieval accuracy.




### Q3
Q3
A team wants to fine-tune a 70B-parameter language model for a medical diagnosis assistant but has access to only
one 48 GB GPU. A colleague argues that full FP32 fine-tuning is impractical because it requires approximately
1,120 GB of memory when model weights, gradients, and optimizer states are included.
You propose using QLoRA with NF4 quantization instead.
Assume:
6
Marks

## [Page 5]

•
NF4 quantization stores each parameter using 0.5 bytes.
•
LoRA adapters require approximately 1 GB of memory.
Answer the following:
a) Calculate the memory required to store the 70B model weights using NF4 quantization. [2 Marks]
b) Determine the total memory required for QLoRA, including the LoRA adapters. [1 Mark]
c) Verify whether the model can be fine-tuned on a single 48 GB GPU. [1 Mark]
d) Calculate the memory reduction factor achieved by QLoRA compared to full FP32 fine-tuning. [2 Marks]



### Q3
Q3
Sol

# Key Answer Point
Marks
1 Full FP32 fine-tuning requires ~1,120 GB — confirms colleague's claim is correct for full fine-tuning 1
2 QLoRA uses NF4 quantization: 70B × 0.5 bytes = 35 GB for model weights
2
3 LoRA adapters in BF16 ≈ 1 GB → Total QLoRA memory ≈ 36 GB
1
4 36 GB fits within 48 GB GPU — confirms proposal is valid
1
5 Memory reduction factor = 1,120 GB ÷ 36 GB ≈ 31× reduction
1
Total
6









### Q4
Q4
You are designing a banking assistant using a Large Language Model (LLM) that supports Function Calling. The
system has access to a backend tool defined as: transfer_funds(source_acc, dest_acc, amount)
A user inputs the following conversational prompt: "Hey, send Rs. 500 from my savings account to my brother's
account, number 12345678."
Questions:
1. Parameter Mapping (Application): To make this tool work, the LLM must understand what data to look
for. For the transfer_funds tool, identify the three parameters, specify their conceptual data type (e.g., Text,
Number), and state whether each field should be marked as mandatory or optional for a bank transfer. (3
Marks)
2. Information Extraction Analysis (Analysis): Analyze the user's prompt. Fill in the values that the LLM
can successfully extract for source_acc, dest_acc, and amount. Identify one specific parameter where the
extracted conversational value is insufficient or ambiguous for a database to process directly, and explain
why. (3 Marks)

6
Marks

### Q4
Q4
Sol
Part 1 (3 Marks)
Expected Answer:
source_acc: Text/String — Mandatory.
dest_acc: Text/String or Number — Mandatory.
amount: Number — Mandatory.
Grading: (1.5 Marks )for correctly identifying data types; (1.5 Marks) for recognizing that all financial transaction
fields must be mandatory.
Part 2 (3 Marks)
Expected Answer:
Extracted Values: source_acc = "savings", dest_acc = "12345678", amount = "500". (1 Mark)
Ambiguity Analysis: The source_acc value is extracted as the text "savings". A banking database cannot execute a

## [Page 6]

transaction using a descriptive word like "savings"; it requires a unique, numerical account number. The application
logic will need to perform a profile lookup to find the actual account number associated with the user's "savings"
account. (2 Marks)
Grading: 1 Mark for correct extraction; (2 Marks) for clearly explaining the real-world data limitation of the
source_acc parameter.


### Q5
Q5
a) InstructGPT (Ouyang et al., 2022) uses a 3-step pipeline. Describe Step 2 (Train the Reward Model) and Step
3 (RL Policy Optimization) in detail. Specifically explain: (i) the role of humans in each step, (ii) the type of
data used, and (iii) why Step 3 does not require humans in the loop. (3 marks)

b) The PPO objective used in RLHF incorporates a KL-divergence penalty between the current policy and a
reference policy. Explain the role of this penalty term and discuss two major issues that may arise if this
regularization is removed. (3 marks)




6
Marks

### Q5
Q5
Sol
a) i). Step 2 — Train the Reward Model (RM): A prompt and several model outputs are sampled. Human
labelers rank these outputs from best to worst. This comparison/ranking data is used to train a Reward
Model (RM) — typically initialized from the SFT model — with a linear head that outputs a scalar reward
score. Loss function  which trains the RM to assign higher scores to preferred responses.( 1 Mark)
ii). Step 3 — RL Policy Optimization (PPO): A new prompt is sampled. The current policy (LLM) generates a
response. The frozen RM automatically scores it (no human needed). The PPO algorithm updates the policy to
maximize expected reward. .( 1 Mark)
iii). Why no humans in Step 3: The trained Reward Model replaces human judgment entirely — it can score
millions of completions automatically at scale. The KL divergence penalty prevents the policy from 'reward
hacking' (exploiting the RM with degenerate responses far from natural language). .( 1 Mark)
b)  Prefer responses with high rewards and   control the deviation from the reference policy, the π model.( 1 Mark)
prevent mode-collapse to single high reward answers (1 Mark)
prevent the model deviating too far from the distribution where the reward model is accurate (1 Mark)
