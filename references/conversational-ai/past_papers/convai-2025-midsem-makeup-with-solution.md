---
subject: conversational-ai
source_type: past_papers
original_file: "raw_sources/conversational-ai/electives/Past Question Papers/ConvAI - 2025 - Midsem Makeup with solution.pdf"
sha256: 68b2dd946e5a7e8667dd6079316560ee94c8cac8470263c368fd4897db6903ae
page_count: 5
---

# ConvAI - 2025 - Midsem Makeup with solution

## [Page 1]

Format of Question paper for Mid-Semester Test
Please update QP header all details Carefully & Correctly.

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
First / Second Semester 20**-20**

Mid-Semester Test
(EC-2 Make-up)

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
:  27/06/2026 (FN)
Note to Students:
1. Please follow all the Instructions to Candidates given on the cover page of the answer book.
2. All parts of a question should be answered consecutively. Each answer should start from a fresh page.
3. Assumptions made if any, should be stated clearly at the beginning of your answer.

Please Note:
A maximum of 12 main questions with Q.Nos. 1 to N.


### Q1
Q1

Describe the step-by-step process by which a BERT encoder transforms the sentence "Deep Learning
is interesting" into a single 768-dimensional sentence embedding.
6
Marks

### Q1
Q1
Sol







### Q2
Q2
a)A search engine contains 1,000 documents with an average document length of 40 terms.
A user submits the query: "artificial intelligence".

Consider the document:
D1: "artificial intelligence enables artificial systems for smart learning""
6
Marks
No. of Pages        =  5
No. of Questions =  5

## [Page 2]

Document length = 8 terms

Term statistics:

artificial: df=200, frequency in D1=2
intelligence: df=100, frequency in D1=1

Use:
BM25(q,D)=Σ IDF(qi) * [ f(qi,D)(k1+1) / ( f(qi,D)+k1(1-b+b|D|/avgdl) ) ]

where:
k1 = 1.5, b = 0.75, N = 1000, avgdl = 40

IDF(qi)=log((N-df(qi)+0.5)/(df(qi)+0.5)+1)

Questions:
i) Calculate the IDF values for artificial and intelligence. [1 Mark]
ii) Calculate the BM25 contribution of each query term and determine the final BM25 score of D1. [1.5
Marks]
iii) Explain why BM25 generally performs better than simple TF-IDF for document retrieval. [0.5 Mark]


b) A vector database stores embeddings using the HNSW (Hierarchical Navigable Small World)
indexing technique. [3 marks]
The following parameters are given:
•
Embedding dimension (d) = 512
•
Each vector component is stored as a 4-byte float
•
Maximum number of connections per node (M) = 24
•
Number of HNSW layers = 3
•
Layer information storage = 1 byte per vector
Answer the following:
i) Calculate the memory required to store the original vector for a single node. [1 Mark]
ii) Calculate the memory required to store the HNSW connections for a single node. Assume each
connection stores a 4-byte node ID. [1 Mark]
iii) Calculate the total memory required per vector (including vector storage, layer information, and
connections). [0.5 Mark]
iv) State one advantage of increasing the parameter M in HNSW indexing. [0.5 Mark]


### Q2
Q2
Sol

Solution

a) IDF Values

Artificial:
IDF = log((1000-200+0.5)/(200+0.5)+1)
= log(4.992)
= 1.608

Intelligence:
IDF = log((1000-100+0.5)/(100+0.5)+1)
= log(9.960)
= 2.299

b) BM25 Score

Length normalization factor:
1-b+b(|D|/avgdl)
= 1-0.75+0.75*(8/40)
= 0.40

k1 * factor = 1.5 * 0.40 = 0.60

## [Page 3]

Artificial contribution:
(2*(1.5+1))/(2+0.60)
= 5/2.6
= 1.923

BM25 contribution:
1.608 * 1.923 = 3.092

Intelligence contribution:
(1*(1.5+1))/(1+0.60)
= 2.5/1.6
= 1.563

BM25 contribution:
2.299 * 1.563 = 3.592

Final BM25 score:
3.092 + 3.592 = 6.684

BM25(D1) = 6.684

c) BM25 performs better than TF-IDF because it includes document length normalization and term-
frequency saturation, preventing long documents and repeated terms from dominating the ranking.

Solution
i) Memory for Original Vector (1 Mark)
Formula: Vector Memory=d×4 =512×4= 2048 bytes

ii) Memory for HNSW Connections (1 Mark)
Formula: Connection Memory=M×4×Layers =24×4×3= 288 bytes
iii) Total Memory per Vector (0.5 Mark)
Total Memory=Vector Memory+Layer Info+Connection Memory
=2048+1+288=2337 bytes per vector
iv) Advantage of Increasing M (0.5 Mark)
Increasing M increases the number of neighbors connected to each node, improving graph connectivity and
typically resulting in higher recall and better search accuracy.


### Q3
Q3

A company wants to fine-tune a 13B model on proprietary customer data using a single A6000 GPU with 48
GB VRAM. A junior engineer proposes full fine-tuning in FP32 which would require approximately 13B × 4
bytes × 4 (weights + gradients + two optimizer states) = 208 GB, clearly exceeding the GPU capacity.
You instead recommend QLoRA, which stores the base model in NF4 quantization and trains only BF16
LoRA adapters with rank r=8.Assume:
•
NF4 storage requires approximately 0.5 bytes per parameter.
•
The LoRA adapters require approximately 64 MB.
(a) Calculate the memory required for the NF4-quantized 13B base model.
(b) Calculate the total memory required after adding the LoRA adapters.
(c) Determine whether the model can be fine-tuned on a 48 GB GPU.
(d) In one sentence, explain why QLoRA uses BF16 for the adapters but NF4 for the base model.
[6 Marks]

6
Marks

### Q3
Q3
Sol
# Key Answer Point
Marks

## [Page 4]

1 Full FP32 fine-tuning = 13B × 4 × 4 = 208 GB — confirmed to exceed 48 GB GPU capacity
1
2 QLoRA NF4 weights = 13B × 0.5 bytes = 6.5 GB
1
3 LoRA adapters (r=8) ≈ 64 MB → Total QLoRA memory ≈ 6.56 GB — well within 48 GB GPU 2
4 Fits comfortably within 48 GB — confirms QLoRA proposal is valid
1
5
NF4 used for base model to minimise memory footprint (frozen, no gradients needed); BF16
used for adapters because they receive gradient updates and need higher precision for stable
training
1
Total
6








### Q4
Q4
Scenario: A user interacts with a virtual financial assistant to manage their portfolio and gives the following
complex, conditional command:
"If my tech stocks dropped by more than 5% this month, sell enough shares to cover my upcoming auto-
insurance premium of Rs. 4,000 and put the rest of the liquidation into index funds; otherwise, do nothing."
Questions:
1. Logical Planning (Application): Before an LLM can safely execute any tools, it must break this
complex request down into sequential logical steps. Outline the three distinct checks or actions the
LLM must plan out internally, in the correct chronological order, to fulfill this request. (3 Marks)
2. The "Think-Before-You-Act" Principle (Analysis): Instead of immediately triggering a backend
tool (Zero-Shot), we force the LLM to write out its "thoughts" step-by-step before acting. Explain
two reasons why generating these intermediate reasoning steps prevents the model from making
premature or incorrect actions in a complex scenario like this. (3 Marks)

6
Marks

### Q4
Q4
Sol
Part 1 (3 Marks)
Expected Answer: The student must identify the logical sequence:
Condition Check: Check the performance of tech stocks this month to see if the drop is > 5%.
Branching/Calculation: If true, calculate how many shares equal Rs. 4,000, and identify the remaining
balance to be moved. (If false, stop/do nothing).
Execution Execution: Execute two tool calls: one to cover the premium (Rs. 4000) and another to buy index
funds with the remainder.
Grading: 1 Mark for each distinct, logical chronological phase.

Part 2 (3 Marks)
Expected Answer (Any two of the following points):
Allocates Compute Time: Generating tokens takes time. By forcing the model to generate "thinking"
tokens, we give it more computational steps to resolve complex logic before arriving at the critical "Action"
token.
Handles Conditional Dependencies: A direct (Zero-Shot) model might see "sell shares" or "Rs 4000" and
immediately trigger a tool call without waiting to evaluate the "If" condition first. CoT ensures the condition
is evaluated before the action.
Reduces Recency Bias / Context Tracking: In long conversations, models can over-index on the last thing
said. CoT forces the model to explicitly state its current state and goals, keeping the critical logic fresh in its
working memory.
Grading: 1.5 Marks per valid point clearly explained.



### Q5
Q5
(a) A team starts with 175 seed tasks. Using the Self-Instruct pipeline, GPT-3 expands these to 52,445
instructions and 82,439 instances (as reported by Wang et al., 2023). Calculate: (i) the expansion ratio of
6
Marks

## [Page 5]

instructions to seed tasks, and (ii) the average number of instances generated per instruction. [2 marks]
(b) The same team estimates that human annotation of an equivalent dataset (52K instructions, 1 instance
each) would cost ₹200 per instruction-response pair. Calculate the total human annotation cost. If Self-
Instruct using an API costs approximately ₹40,000 for the full run, calculate the cost savings percentage. [2
marks]
(c) After filtering for quality, the pipeline retains 90% of generated examples. From the original 82,439
instances, how many instances remain post-filtering? A fine-tuning run requires a minimum of 50,000
instances. Is this threshold met? [2 marks]




### Q5
Q5
Sol
(a)
(i) Expansion ratio = 52,445 / 175 ≈ 299.7× (≈ 300×).
(ii) Avg instances per instruction = 82,439 / 52,445 ≈ 1.57 instances per instruction.
[2 marks]

(b)
Human annotation cost = 52,445 × ₹200 = ₹1,04,89,000 (≈ ₹1.05 crore).
Cost savings = ((1,04,89,000 − 40,000) / 1,04,89,000) × 100 ≈ 99.6%. Self-Instruct reduces cost to under
0.5% of manual annotation cost.
[2 marks]

(c)
Post-filtering instances = 82,439 × 0.90 ≈ 74,195 instances.
74,195 > 50,000 → Yes, the threshold is met with ~24,000 instances to spare.
[2 marks]



(Partial credit for correct method with arithmetic error.)
