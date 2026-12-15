---
subject: conversational-ai
source_type: past_papers
original_file: "raw_sources/conversational-ai/electives/Past Question Papers/ConvAI - Jun 2026 - Midsem Regular Set 2.doc"
sha256: a2239ea770da38f67ea15e11314f8d941610ad9acd80a553bc9f983032483460
page_count: 1
---

# ConvAI - Jun 2026 - Midsem Regular Set 2

## [Page 1]

Format of Question paper for Mid-Semester Test
Please update QP header all details Carefully & Correctly.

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
Date of Exam           :  20/06/2026(FN)
Note to Students:
1. Please follow all the Instructions to Candidates given on the cover page
of the answer book.
2. All parts of a question should be answered consecutively. Each answer
should start from a fresh page.
3. Assumptions made if any, should be stated clearly at the beginning of
your answer.


|Q1 |Apply the 7-stage pipeline to a travel booking agent handling: "I want to|6     |
|   |fly from Delhi to Mumbai this Saturday, book the cheapest morning flight,|Marks |
|   |and also reserve a hotel near the airport for one night."  Explain how   |      |
|   |the agent handles dependency between tasks (flight must be confirmed     |      |
|   |before hotel booking begins).                                            |      |
|   |Pipeline: Request → Routing → Reasoning → Tool Invocation → Memory →     |      |
|   |Safety → Response[6 Marks]                                               |      |
|Q2 |A search engine combines the outputs of a Dense Retriever and a Sparse   |6     |
|   |Retriever using Reciprocal Rank Fusion (RRF). The retrieved document     |Marks |
|   |ranks are shown below.                                                   |      |
|   |Document                                                                 |      |
|   |Dense Rank                                                               |      |
|   |Sparse Rank                                                              |      |
|   |                                                                         |      |
|   |Doc P                                                                    |      |
|   |1                                                                        |      |
|   |4                                                                        |      |
|   |                                                                         |      |
|   |Doc Q                                                                    |      |
|   |3                                                                        |      |
|   |1                                                                        |      |
|   |                                                                         |      |
|   |Doc R                                                                    |      |
|   |2                                                                        |      |
|   |2                                                                        |      |
|   |                                                                         |      |
|   |Doc S                                                                    |      |
|   |5                                                                        |      |
|   |3                                                                        |      |
|   |                                                                         |      |
|   |Doc T                                                                    |      |
|   |4                                                                        |      |
|   |Not Retrieved                                                            |      |
|   |                                                                         |      |
|   |Doc U                                                                    |      |
|   |Not Retrieved                                                            |      |
|   |5                                                                        |      |
|   |                                                                         |      |
|   |k=50                                                                     |      |
|   |If a document is not retrieved by a retriever, its contribution from that|      |
|   |retriever is 0.                                                          |      |
|   |Answer the following:                                                    |      |
|   |i) Calculate the RRF scores for Doc P, Doc Q, and Doc R. Show all        |      |
|   |calculations. [1.5 Marks]                                                |      |
|   |ii) Determine the final ranking of all six documents based on their RRF  |      |
|   |scores (highest score first). [1 Mark]                                   |      |
|   |iii) Explain one advantage of RRF when combining results from multiple   |      |
|   |retrieval systems. [0.5 Mark]                                            |      |
|   |                                                                         |      |
|   |B) A semantic search system stores 24,000 document embeddings in a vector|      |
|   |database. To accelerate similarity search, an Inverted File (IVF) index  |      |
|   |is built using 200 clusters (lists) generated through k-means clustering.|      |
|   |For a given query vector, the system identifies its nearest cluster      |      |
|   |centroids and searches only the top 5 nearest clusters instead of        |      |
|   |scanning the entire database.                                            |      |
|   |Answer the following:                                                    |      |
|   |i) Assuming the embeddings are evenly distributed across all clusters,   |      |
|   |calculate the average number of vectors stored in each IVF cluster. [1   |      |
|   |Mark]                                                                    |      |
|   |ii) During query processing, how many vectors will be examined when only |      |
|   |the top 5 clusters are searched? Also calculate the percentage reduction |      |
|   |in the search space compared to a brute-force search over all 24,000     |      |
|   |vectors. [1.5 Marks]                                                     |      |
|   |iii) State one reason why IVF-based ANN search is faster than exact      |      |
|   |nearest-neighbor search, and one reason why it may return less accurate  |      |
|   |results. [0.5 Mark]                                                      |      |
|Q3 |A startup building a legal document assistant receives three types of    |6     |
|   |user requests daily — 80% are simple intent detection queries like "Is   |Marks |
|   |this a contract?", 15% are moderate clause summarisation tasks, and 5%   |      |
|   |involve complex multi-step legal reasoning. Their current system routes  |      |
|   |all queries to GPT-4o at $5/1M tokens, resulting in an unaffordable      |      |
|   |monthly bill.                                                            |      |
|   |You are asked to redesign the routing strategy by assigning one model    |      |
|   |category — SLM, MoE, or Dense — to each query tier, naming one example   |      |
|   |model for each tier from the 2025 landscape, and calculating the         |      |
|   |effective cost per 1K requests compared to the GPT-4o-only approach using|      |
|   |the approximate costs of $0.01, $0.08, and $0.80 per 1K requests for SLM,|      |
|   |MoE, and Dense respectively.[6 Marks]                                    |      |
|   |                                                                         |      |
|   |                                                                         |      |
|Q4 |You are designing a conversational AI travel assistant using the ReAct   |6     |
|   |(Reason + Act) paradigm. A user inputs the prompt: "Book a flight to     |Marks |
|   |Delhi for tomorrow morning and reserve a table at a highly-rated vegan   |      |
|   |restaurant near the arrival airport."                                    |      |
|   |The agent has access to three tools: FlightSearch(date, destination),    |      |
|   |AirportLookup(city), and RestaurantSearch(location, cuisine).            |      |
|   |                                                                         |      |
|   |Formally trace the execution of this agent by writing out the exact      |      |
|   |structural sequence of Thought, Action, Observation loops required to    |      |
|   |fulfill this request. [2 Marks]                                          |      |
|   |Explicitly demonstrate how the agent handles data dependencies between   |      |
|   |independent tool outputs. [2 Marks]                                      |      |
|   |Explain why a standard "Act-only" (Direct Tool Calling) pipeline would   |      |
|   |fail or degrade the user experience in this specific scenario. [2 Marks] |      |
|Q5 | The diagram illustrates a multi-step pipeline used for Self Instruct    |6     |
|   |:Aligning Language Models with Self-Generated Instructions.              |Marks |
|   |[pic]                                                                    |      |
|   |(a) What is the purpose of Step 2: Classification Task Identification? [1|      |
|   |Mark]                                                                    |      |
|   |(b) What does it mean to classify whether the generated instruction is a |      |
|   |classification task? [1 Mark]                                            |      |
|   |(c) Explain the terms output-first and input-first as shown in the       |      |
|   |diagram. [2 Marks]                                                       |      |
|   |(d) Why is the output-first approach preferred for classification tasks? |      |
|   |[2 Marks]                                                                |      |

-----------------------
No. of Pages        = 2

No. of Questions =  5
