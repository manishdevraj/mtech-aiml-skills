---
subject: conversational-ai
source_type: past_papers
original_file: "raw_sources/conversational-ai/electives/Past Question Papers/ConvAI - Jun 2026 - Midsem Regular Set 1.doc"
sha256: b0012b13b8c1e2d3cb1dc8b1bcfdda1d63ab91939d5718a8db2dd2f6b86c8ff4
page_count: 1
---

# ConvAI - Jun 2026 - Midsem Regular Set 1

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
First / Second Semester 20**-20**

Mid-Semester Test
(EC-2 Regular)

Course No.       :  AIMLCZG521
Course Title           :  Conversational AI
Nature of Exam   : Closed Book
Weightage        : 30%
Duration         : 2 Hours
Date of Exam           :  20/06/2026 -FN
Note to Students:
1. Please follow all the Instructions to Candidates given on the cover page
of the answer book.
2. All parts of a question should be answered consecutively. Each answer
should start from a fresh page.
3. Assumptions made if any, should be stated clearly at the beginning of
your answer.


|Q1 |Explain the 7-stage Request-to-Response pipeline in an Agentic           |6    |
|   |Conversational AI system. Using the scenario of a healthcare agent       |Marks|
|   |responding to "Book me the earliest available appointment with a         |     |
|   |cardiologist near me and send me a reminder", illustrate what happens at |     |
|   |each stage.                                                              |     |
|   |Pipeline: Request → Routing → Reasoning → Tool Invocation → Memory →     |     |
|   |Safety → Response [6 Marks]                                              |     |
|Q2 |A) A retrieval system combines the results of a Dense Retriever and a    |6    |
|   |Sparse Retriever (BM25) using Reciprocal Rank Fusion (RRF). The          |Marks|
|   |top-ranked documents returned by each retriever are shown below.         |     |
|   |Document                                                                 |     |
|   |Dense Rank                                                               |     |
|   |Sparse Rank                                                              |     |
|   |                                                                         |     |
|   |Doc A                                                                    |     |
|   |2                                                                        |     |
|   |1                                                                        |     |
|   |                                                                         |     |
|   |Doc B                                                                    |     |
|   |1                                                                        |     |
|   |3                                                                        |     |
|   |                                                                         |     |
|   |Doc C                                                                    |     |
|   |5                                                                        |     |
|   |2                                                                        |     |
|   |                                                                         |     |
|   |Doc D                                                                    |     |
|   |3                                                                        |     |
|   |5                                                                        |     |
|   |                                                                         |     |
|   |Doc E                                                                    |     |
|   |4                                                                        |     |
|   |Not Retrieved                                                            |     |
|   |                                                                         |     |
|   |Doc F                                                                    |     |
|   |Not Retrieved                                                            |     |
|   |4                                                                        |     |
|   |                                                                         |     |
|   |The RRF score is computed as:                                            |     |
|   |k=60                                                                     |     |
|   |If a document is not retrieved by a system, its contribution from that   |     |
|   |system is 0.                                                             |     |
|   |Answer the following:                                                    |     |
|   |i) Calculate the RRF score for Doc A, Doc B, and Doc C. Show all         |     |
|   |calculations. [1.5 Marks]                                                |     |
|   |ii) Based on the computed scores and the given ranks, determine the final|     |
|   |ranking of all six documents (highest score first). [1 Mark]             |     |
|   |iii) Why is Reciprocal Rank Fusion often preferred over simply averaging |     |
|   |retrieval scores from dense and sparse retrievers? State one reason. [0.5|     |
|   |Mark]                                                                    |     |
|   |                                                                         |     |
|   |B) A vector database contains 10,000 document embeddings. To speed up    |     |
|   |similarity search, an Inverted File (IVF) index is created with 100      |     |
|   |clusters (lists) using k-means clustering.                               |     |
|   |A query vector is assigned to its nearest cluster centroid. During       |     |
|   |retrieval, the system searches only the top 4 nearest clusters instead of|     |
|   |all clusters.                                                            |     |
|   |Answer the following:                                                    |     |
|   |i) Assuming the vectors are evenly distributed across clusters, calculate|     |
|   |the average number of vectors stored in each IVF cluster. [1 Mark]       |     |
|   |ii) During a search, how many vectors will be examined if only the top 4 |     |
|   |clusters are searched? What percentage reduction in search space is      |     |
|   |achieved compared to a brute-force search over all vectors? [1.5 Marks]  |     |
|   |iii) State one advantage and one disadvantage of using IVF-based ANN     |     |
|   |indexing compared to exact nearest-neighbor search. [0.5 Mark]           |     |
|Q3 |A team wants to fine-tune a 70B-parameter language model for a medical   |6    |
|   |diagnosis assistant but has access to only one 48 GB GPU. A colleague    |Marks|
|   |argues that full FP32 fine-tuning is impractical because it requires     |     |
|   |approximately 1,120 GB of memory when model weights, gradients, and      |     |
|   |optimizer states are included. You propose using QLoRA with NF4          |     |
|   |quantization instead.                                                    |     |
|   |Assume:                                                                  |     |
|   |NF4 quantization stores each parameter using 0.5 bytes.                  |     |
|   |LoRA adapters require approximately 1 GB of memory.                      |     |
|   |Answer the following:                                                    |     |
|   |a) Calculate the memory required to store the 70B model weights using NF4|     |
|   |quantization. [2 Marks]                                                  |     |
|   |b) Determine the total memory required for QLoRA, including the LoRA     |     |
|   |adapters. [1 Mark]                                                       |     |
|   |c) Verify whether the model can be fine-tuned on a single 48 GB GPU. [1  |     |
|   |Mark]                                                                    |     |
|   |d) Calculate the memory reduction factor achieved by QLoRA compared to   |     |
|   |full FP32 fine-tuning. [2 Marks]                                         |     |
|   |                                                                         |     |
|Q4 |You are designing a banking assistant using a Large Language Model (LLM) |6    |
|   |that supports Function Calling. The system has access to a backend tool  |Marks|
|   |defined as: transfer_funds(source_acc, dest_acc, amount)                 |     |
|   |A user inputs the following conversational prompt: "Hey, send Rs. 500    |     |
|   |from my savings account to my brother's account, number 12345678."       |     |
|   |Questions:                                                               |     |
|   |Parameter Mapping (Application): To make this tool work, the LLM must    |     |
|   |understand what data to look for. For the transfer_funds tool, identify  |     |
|   |the three parameters, specify their conceptual data type (e.g., Text,    |     |
|   |Number), and state whether each field should be marked as mandatory or   |     |
|   |optional for a bank transfer. [3 Marks]                                  |     |
|   |Information Extraction Analysis (Analysis): Analyze the user's prompt.   |     |
|   |Fill in the values that the LLM can successfully extract for source_acc, |     |
|   |dest_acc, and amount. Identify one specific parameter where the extracted|     |
|   |conversational value is insufficient or ambiguous for a database to      |     |
|   |process directly, and explain why. [3 Marks]                             |     |
|Q5 |InstructGPT (Ouyang et al., 2022) uses a 3-step pipeline. Describe Step 2|6    |
|   |(Train the Reward Model) and Step 3 (RL Policy Optimization) in detail.  |Marks|
|   |Specifically explain: (i) the role of humans in each step, (ii) the type |     |
|   |of data used, and (iii) why Step 3 does not require humans in the loop.  |     |
|   |[3 marks]                                                                |     |
|   |[pic]                                                                    |     |
|   |The PPO objective used in RLHF incorporates a KL-divergence penalty      |     |
|   |between the current policy and a reference policy. Explain the role of   |     |
|   |this penalty term and discuss two major issues that may arise if this    |     |
|   |regularization is removed. [3 marks]                                     |     |
|   |                                                                         |     |
|   |[pic]                                                                    |     |
|   |                                                                         |     |


-----------------------
No. of Pages        =  3

No. of Questions =  5
