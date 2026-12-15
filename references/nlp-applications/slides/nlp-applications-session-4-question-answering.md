---
source: NLP Applications Session 4- Question Answering .pptx
course: nlp-applications
kind: slides
module: unspecified
total_slides: 74
ingested_at: 2026-12-15
---

# NLP Applications Session 4- Question Answering 

<!-- slide:1 -->
## Slide 1: Natural Language Processing Applications

Lead Instructor Section Instructor
Dr. Chetana Gavankar Prof. Sonika Bengani

<!-- slide:2 -->
## Slide 2

QA versus Conversational AI
QA Systems Journey
Current Approaches
  - Retrieval Based QA
  - Knowledge bases QA and Hybrid QA
  - Extractive QA – DL apprach
  - Generative QA
  - RAG
  - Agentic AI QA
Case study
Evaluation Measures
Session Content

<!-- slide:3 -->
## Slide 3

A field of Natural Language Processing (NLP) focused on building systems that can automatically answer questions posed by humans in natural language.
The Goal: Move beyond simple keyword search to provide a direct, accurate, and concise answer to a user's query.
  - QA: You ask "what temperature to bake bread," and it answers, "350°F (175°C)."
What is Question Answering

<!-- slide:4 -->
## Slide 4

Customer Support: Instantly answer 80% of repetitive customer questions 24/7.
Enterprise Knowledge: Allow employees to "ask questions" of your company's internal documents (HR policies, technical manuals, sales data).
Data Analysis: Enable executives to ask, "What was our top-selling product in Q3?" and get a direct answer, not a complex dashboard.
User Experience: Powers the voice assistants and search engines we use every day (Siri, Alexa, Google).
Why is QA So Important?
(The Business Value)

<!-- slide:5 -->
## Slide 5

| Feature | Question Answering (QA) | Conversational AI |
| --- | --- | --- |
| Core Goal | 1. Answer a single question. | 1. Hold a multi-turn dialogue. |
| Scope | 2. Transactional (one-shot). | 2. Relational and Goal-Oriented. |
| Context | 3. Stateless (forgets immediately). | 3. Stateful (must remember conversation history). |
| Example | You: "What is the capital of France?" Bot: "Paris." | You: "I need to book a flight." Bot: "Sure, where are you flying to?" You: "Paris." Bot: "Great. When do you want to leave for Paris?" |

QA versus Conversational AI

<!-- slide:6 -->
## Slide 6

Conversational AI can absolutely perform QA, but you should only use it when the QA task is complex enough to benefit from:
reasoning
multi-turn context
unstructured text understanding
flexibility
For simple, repetitive questions, conversational AI is overkill—a simple QA system is cheaper, faster, safer.
When should we use conversational AI for QA

<!-- slide:7 -->
## Slide 7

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

<!-- slide:8 -->
## Slide 8

Multi-turn conversations
Example: User: “Book a flight.” Bot: “Where to?” User: “London.”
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
Conversational AI Real world applications

<!-- slide:9 -->
## Slide 9

Apple’s Siri

<!-- slide:10 -->
## Slide 10

Dan Jurafsky
Wolfram Alpha

<!-- slide:11 -->
## Slide 11

Types of Questions
Factoid questions
  - Who wrote “The Universal Declaration of Human Rights”?
  - How many calories are there in two slices of apple pie?
  - What is the average age of the onset of autism?
  - Where is Apple Computer based?
Complex (narrative) questions:
  - In children with an acute febrile illness, what is the eﬃcacy of acetaminophen in reducing fever?
  - What do scholars think about Jeﬀerson’s position on dealing with pirates?

<!-- slide:12 -->
## Slide 12

Commercial systems: mainly factoid questions

|  |  |
| --- | --- |
| Where is the Louvre Museum located? | In Paris, France |
| What’s the abbreviation for limited partnership? | L.P. |
| What are the names of Odin’s ravens? | Huginn and Muninn |
| What currency is used in China? | The yuan |
| What kind of nuts are used in marzipan? | almonds |
| What instrument does Max Roach play? | drums |
| What is the telephone number for Stanford University? | 650-­‐723-­‐2300 |

<!-- slide:13 -->
## Slide 13

Evolution Path:
IR-based → Knowledge-based → Hybrid (IR + Knowledge) → Deep Learning → Transformers → RAG
IR- based:
Approach: Retrieve relevant documents/passages from large text collections.
Techniques: Keyword matching, TF-IDF, BM25.
Examples: Early QA in search engines (AskJeeves, early Google).
Limitations: No true understanding; returns documents, not direct answers.
Journey of QA Systems

<!-- slide:14 -->
## Slide 14

IR-­‐based Factoid QA
Document Document
Docume
Donct ume
Donct ume
Donct ume
nt
Question Processing
Passage Retrieval
Query Formulation
Answer Type Detection
Question
Passage Retrieval
Document Retrieval
Answer Processing
Answer
passages
Indexing
Relevant
Docs
DocumenDt ocumeDntocument
Document

<!-- slide:15 -->
## Slide 15

IR-­‐based Factoid QA
QUESTION PROCESSING
  - Detect question type, answer type, focus, relations
  - Formulate queries to send to a search engine
PASSAGE RETRIEVAL
  - Retrieve ranked documents
  - Break into suitable passages and rerank
ANSWER PROCESSING
  - Extract candidate answers
  - Rank candidates
    - using evidence from the text and external sources

<!-- slide:16 -->
## Slide 16

IR systems retrieve relevant documents from a large corpus based on a query, using keyword matching, TF-IDF, BM25, or semantic search.
How It Works
1
Query is parsed and preprocessed
2
Index is searched (inverted index / embeddings)
3
Documents ranked by relevance score (BM25, cosine sim)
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

<!-- slide:17 -->
## Slide 17

Knowledge-­‐based approaches (Siri)
Build a semantic representation of the query
  - Times, dates, locations, entities, numeric quantities
Map from this semantics to query structured data or resources
  - Geospatial databases
  - Ontologies (Wikipedia infoboxes, dbPedia, WordNet, Yago)
  - Restaurant review sources and reservation services
  - Scientiﬁc databases

<!-- slide:18 -->
## Slide 18

Hybrid approaches (IBM Watson)
Build a shallow semantic representation of the query
Generate answer candidates using IR methods
  - Augmented with ontologies and semi-­‐structured data
Score each candidate using richer knowledge sources
  - Geospatial databases
  - Temporal reasoning
  - Taxonomical classiﬁcation

<!-- slide:19 -->
## Slide 19

Question Answering: IBM’s Watson
Won Jeopardy on February 16, 2011!
WILLIAM WILKINSON’S
“AN ACCOUNT OF THE PRINCIPALITIES OF WALLACHIA AND MOLDOVIA”
INSPIRED THIS AUTHOR’S MOST FAMOUS NOVEL
Bram Stoker

<!-- slide:20 -->
## Slide 20

IBM Watson QA

<!-- slide:21 -->
## Slide 21

Deep Learning approach - QA
Neural QA:
CNNs, RNNs, and attention mechanisms learn semantic matching.
Transformers (BERT, RoBERTa):
Contextual embeddings enable Extractive QA
— selecting answer spans from text.
Example: SQuAD dataset benchmarks
Generative QA: Models like GPT, T5 generate free-form answers.

<!-- slide:22 -->
## Slide 22

How it Works: The model is given a Question and a Context (a piece of text). It then "highlights" the span of text that contains the answer.
Analogy: A digital highlighter.
Example:
  - Context: "The Eiffel Tower was completed in 1889 and is located in Paris, France."
  - Question: "Where is the Eiffel Tower located?"
  - Answer: "Paris, France"
Pros: High accuracy, factually grounded, low risk of "hallucination."
Cons: Only works if the answer is explicitly in the text. Can't synthesize info.
Extractive QA

<!-- slide:23 -->
## Slide 23

QA using Deep Learning

<!-- slide:24 -->
## Slide 24

QA training datasets

<!-- slide:25 -->
## Slide 25

QA training datasets

<!-- slide:26 -->
## Slide 26

QA using Deep Learning

<!-- slide:27 -->
## Slide 27

Transfer learning is the application of knowledge learned while solve one problem on other similar problems.
Latest deep learning based word embedding's such as Bidirectional Encoder Representation from Transformers (BERT) enable pre-trained Question Answer models trained on corpus from one domain to easily answer questions from another domain.
This makes is easy to introduce support for Question Answering in newer applications using pre-trained models.
QA in Deep Learning

<!-- slide:28 -->
## Slide 28: QA Bot – NLP DeepLearning

We will be implementing a chat bot that can answer questions based on a given story.
The bAbI project by Facebook research
https://research.fb.com/downloads/babi/
This page gather resources related to the bAbI project of Facebook AI Research which is organized towards the goal of automatic text understanding and reasoning.

<!-- slide:29 -->
## Slide 29: QA Bot

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:30 -->
## Slide 30: QA Bot

1503.08895.pdf (arxiv.org)

<!-- slide:31 -->
## Slide 31: QA Bot

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:32 -->
## Slide 32: QA Bot- NN Demo

Training data is a list of tuples.
Each tuple has a Story, Question and an Answer.
Training and Testing Data should be a part of Vocabulary.

<!-- slide:33 -->
## Slide 33

Padding: Pad_sequences

<!-- slide:34 -->
## Slide 34

Word embedding of Question
(Use RNN in both directions - BiLSTM )

<!-- slide:35 -->
## Slide 35

Word embedding of passage

<!-- slide:36 -->
## Slide 36

Deep Learning architecture for QA

<!-- slide:37 -->
## Slide 37

Deep Learning architecture for QA

<!-- slide:38 -->
## Slide 38

Deep Learning architecture for QA

<!-- slide:39 -->
## Slide 39

Open Domain QA

<!-- slide:40 -->
## Slide 40

T5 LLM for QA

<!-- slide:41 -->
## Slide 41

T5 model Architecture

<!-- slide:42 -->
## Slide 42

The architecture of T5 model is almost the same as the BERT.
Both the encoder and decoder consist of 12 blocks.
This model has 220 million parameters.
Only a few changes have been made to the architecture like they have removed the Layer norm bias and placed the layer normalization outside the residual path.
There is a different position embedding scheme used in T5.
Text-to-Text Transfer Transformer (T5)

<!-- slide:43 -->
## Slide 43

Challenges of Deep learning approaches

<!-- slide:44 -->
## Slide 44

Incapable of answering questions that require reasoning.
Deep learning based models for Question Answering take the input passage and questions and output the start and end position in the passage that contains the answer.
Consequently they can not answer questions whose answer is spread across the document.
Can not answer questions that have multiple sub questions whose answers are spread across the document.
Challenges of Deep learning approaches

<!-- slide:45 -->
## Slide 45

Generative QA: Generates a new answer from scratch.
Retrieval-Augmented Generation (RAG): The modern hybrid that gets the best of both worlds.
QA Modern Approaches

<!-- slide:46 -->
## Slide 46

How it Works: The model (a Large Language Model like GPT-4) uses its vast, pre-trained knowledge to generate a new, human-like answer.
Analogy: A subject-matter expert answering from memory.
Example:
  - Question: "Why is the Eiffel Tower significant?"
  - Answer: "The Eiffel Tower is significant because it was an architectural marvel for its time and has become an iconic symbol of Paris and French culture."
Pros: Very flexible, can answer "why" and "how" questions, highly conversational.
Cons: "Hallucinations" (making up facts) and stale data (its knowledge is frozen in time).
Generative QA

<!-- slide:47 -->
## Slide 47

LLMs generate free-form natural language answers using parametric knowledge learned during training — no external retrieval required at inference time.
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
Medical diagnosis assistance
Generative AI for Question Answering

<!-- slide:48 -->
## Slide 48

You can't trust a standard Generative LLM with your private company data.
  - It's a "Black Box": You don't know why it gave an answer (no citations).
  - It's Stale: It has no idea your new product (Project X) launched last week.
  - It's Insecure: It wasn't trained on your private documents.
This leads to the most important approach used in business today...
The Big Problem: Hallucinations & Stale Data

<!-- slide:49 -->
## Slide 49

Modern large language models (LLMs) — like ChatGPT, Gemini, or Claude — use retrieval-based methods behind the scenes.
Instead of generating answers purely from memory, they:
Retrieve relevant text chunks from a large document database (IR stage).
Generate the final answer using a language model conditioned on those documents.
This is called Retrieval-Augmented Generation (RAG) or retrieval-augmented QA.
Retrieval Based Methods

<!-- slide:50 -->
## Slide 50

Example:
User: “Who discovered penicillin?”
System: retrieves passages mentioning “Alexander Fleming” → summarizes → Answer: “Penicillin was discovered by Alexander Fleming in 1928.”
So — modern IR-based QA = search + LLM reasoning.
Retrieval Based Methods

<!-- slide:51 -->
## Slide 51

The "Best of Both Worlds" Solution.
RAG combines a Retriever (like a search engine) with a Generator (an LLM).
Analogy: An "open-book" exam. The LLM doesn't answer from memory. It is given the relevant documents (the "book") and told, "Use only these documents to answer the question."
This solves the hallucination and stale data problem.
Retrieval-Augmented Generation

<!-- slide:52 -->
## Slide 52

Query: User asks, "What is our company's WFH policy?"
Retrieve: The system first searches a private database (a Vector Database) of all company HR documents. It finds the 3 most relevant docs.
Augment: The system builds a new prompt:
  - "User Question: What is our WFH policy?"
  - "Context: [Here is the text of the 'Work-From-Home Policy' doc...]"
Generate: This prompt is fed to the LLM. The LLM then generates an answer based only on the provided context.
  - Answer: "Our WFH policy allows employees to work from home 2 days per week..."
RAG Pipeline

<!-- slide:53 -->
## Slide 53

The Brains (Models): LLMs
The Memory (Data): Vector Databases
The Glue (Orchestration): Frameworks
The Interface (App): Frontend/Backend
RAG Tech stack

<!-- slide:54 -->
## Slide 54

Large Language Models (LLMs): These generate the final answer.
  - Closed Source: OpenAI (GPT-4, GPT-4o), Anthropic (Claude 3), Google (Gemini).
  - Open Source: Meta (Llama 3), Mistral (Mixtral).
Embedding Models: These are crucial for the "Retrieval" step. They turn text documents into numbers (vectors) so we can find semantically similar documents.
Examples: all-MiniLM-L6-v2, text-embedding-3-small
RAG Tech stack

<!-- slide:55 -->
## Slide 55

You can't find "semantically similar" documents in a traditional SQL database.
Vector Datastore are purpose-built to store and query these "embedding" vectors at massive scale.
How it works: It finds documents that are conceptually related to the query, not just ones that share keywords.
  - Query: "rules for leave"
  - Finds: "policy for taking time off"
Examples: Pinecone, ChromaDB, FAISS, Weaviate, Milvus
Vector Datastore
.

<!-- slide:56 -->
## Slide 56

These frameworks manage the entire RAG pipeline (Query -> Retrieve -> Augment -> Generate). They are the "plumbing" that connects everything.
LangChain: The most popular and comprehensive library. A "Swiss Army Knife" for building complex LLM applications (agents, chains).
LlamaIndex: A simpler, data-focused framework that excels at one thing: building powerful RAG pipelines. It's built for "ingesting, indexing, and querying" your data.
RAG Orchestration

<!-- slide:57 -->
## Slide 57

RAG combines retrieval of relevant documents with generative LLMs — grounding answers in external, up-to-date knowledge to reduce hallucinations.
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
Clinical trial search / drug discovery
RAG

<!-- slide:58 -->
## Slide 58

| Feature | Extractive QA | Generative QA (LLM) | RAG |
| --- | --- | --- | --- |
| Answer Source | Exact text span | Model's internal memory | External, current documents |
| Hallucination Risk | Very Low | High | Low (mitigated) |
| Data Freshness | Depends on context | Stale (frozen in time) | Real-time (just update docs) |
| Citations? | Yes (the source doc) | No | Yes (can cite sources) |
| Best For | Fact-checking | Creative chat | Enterprise QA, Chatbots |

Comparison of QA approaches

<!-- slide:59 -->
## Slide 59

Case Study: "AskHR"
- An Internal Enterprise Chatbot
Company: A 10,000-person global tech firm.
The Problem: The HR department is overwhelmed with thousands of repetitive employee questions every month:
  - "How much PTO do I have?"
  - "What's the policy for travel expenses?"
  - "Where do I find my tax forms?"
These answers exist but are buried in a 500-page PDF on an internal site
Goal: Build a 24/7 chatbot that can answer 90% of HR questions instantly and accurately, citing its sources.
The Choice: RAG
Why not Generative? A base LLM (like ChatGPT) knows nothing about the company's specific policies and would make up answers (hallucinate).
Why not Extractive? The policies are complex and require synthesis, not just "highlighting" a single sentence

<!-- slide:60 -->
## Slide 60

Data Ingestion (Offline):
  - All 200+ HR documents (PDFs, Word docs, site pages) are chunked.
  - An Embedding Model converts these chunks into vectors.
  - All vectors are loaded into a Vector Database (Pinecone).
QA Application (Real-time):
  - An employee asks, "Can I use my corporate card for conference tickets?"
  - LangChain (the "glue") takes the query.
  - It queries Pinecone to find the top 3 relevant doc chunks (e.g., the "Travel Policy" and "Corporate Card" docs).
  - It passes the query + chunks to the LLM (Claude 3).
The LLM generates the answer: "Yes, you can use your corporate card for conference tickets, but you must get manager approval first (as per the Travel Policy, pg. 4)."
Techstack for AskHR

<!-- slide:61 -->
## Slide 61

Agentic AI uses LLMs as reasoning engines that autonomously plan, use tools (search, code execution, APIs), and iteratively refine answers for complex multi-step queries.
Agentic Loop (ReAct Pattern)
Observe
Think
Act (Tool)
Observe
Answer
Key Capabilities
Multi-step reasoning: Breaks complex questions into sub-tasks
Tool use: Web search, code execution, DB queries, APIs
Memory: Short-term (context) + long-term (vector store)
Planning: Task decomposition (ToT, LATS, Plan-and-Execute)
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

<!-- slide:62 -->
## Slide 62

| Dimension | IR | Generative AI | RAG | Agentic AI |
| --- | --- | --- | --- | --- |
| Answer Type | Document snippet | Free-form text | Grounded text | Multi-step answer |
| Knowledge Source | External corpus | Parametric (trained) | External + LLM | Tools + LLM + Memory |
| Hallucination Risk | Low | High | Medium-Low | Medium |
| Latency | Very low | Low | Medium | High |
| Accuracy (complex Qs) | Low | Medium | High | Very High |
| Requires Internet? | No | No | Optional | Often Yes |
| Cost | Low | Medium | Medium-High | High |

Comparison of approaches

<!-- slide:63 -->
## Slide 63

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

<!-- slide:64 -->
## Slide 64

44
Common Evaluation Metrics
Accuracy (does answer match gold-­‐labeled answer?)
Mean Reciprocal Rank
  - For each query return a ranked list of M candidate answers.
  - Query score is 1/Rank of the ﬁrst correct answer
If ﬁrst answer is correct: 1
else if second answer is correct: ½
else if third answer is correct: ⅓, etc.
Score is 0 if none of the M answers are correct
Take the mean over all N queries
1
i
MRR = i=1
N
∑ rank
N

<!-- slide:65 -->
## Slide 65

Precision, Recall & F1 Score
Precision@k
How many of the top-k retrieved results are relevant?
Formula: Precision@k = (# Relevant docs in top-k) / k
Ex: Top-5 results: 3 relevant → Precision@5 = 3/5 = 0.60
Recall@k
What fraction of all relevant docs were found in top-k?
Formula: Recall@k = (# Relevant docs in top-k) / (Total relevant docs)
Ex: Top-5 results: 3 relevant, total relevant = 8 → Recall@5 = 3/8 = 0.375
F1 Score
Harmonic mean of Precision and Recall; balances both.
Formula: F1 = 2 × (Precision × Recall) / (Precision + Recall)
Ex: Precision=0.60, Recall=0.375 → F1 = 2×(0.60×0.375)/(0.60+0.375) = 0.46

<!-- slide:66 -->
## Slide 66

MRR, MAP & nDCG
MRR — Mean Reciprocal Rank
Average of reciprocal ranks of the first relevant document per query.
Formula: MRR = (1/|Q|) × Σ (1 / rank_i)
Ex: Query 1: first relevant at rank 2 → 1/2; Query 2: rank 1 → 1/1
MRR = (0.5 + 1.0) / 2 = 0.75
MAP — Mean Average Precision
Mean of Average Precision across all queries; penalizes irrelevant results.
Formula: MAP = (1/|Q|) × Σ AveP(q) where AveP = Σ (P@k × rel(k)) / R
Ex: Relevant at ranks 1,3,5 (R=3): AveP = (1/1 + 2/3 + 3/5) / 3 = 0.756
nDCG — Normalized Discounted Cumulative Gain
Considers graded relevance; discounts gains for lower-ranked results. Normalized to [0,1].
Formula: nDCG@k = DCG@k / IDCG@k where DCG@k = Σ relᵢ / log₂(i+1)
Ex: Gains [3,2,0,1]: DCG = 3/1 + 2/1.58 + 0 + 1/2.32 = 4.695; nDCG = 4.695 / IDCG

<!-- slide:67 -->
## Slide 67

Exact Match, ROUGE-L & BERTScore
Exact Match (EM)
Binary — 1 only if predicted answer exactly matches the ground truth (after normalization).
Formula: EM = 1 if normalize(pred) == normalize(gold) else 0
Ex: Gold: 'Albert Einstein' Pred: 'albert einstein' → EM = 1 (after lowercasing)
ROUGE-L (Recall-Oriented Understudy for Gisting Evaluation)
Based on Longest Common Subsequence (LCS); captures sentence-level structure similarity.
Formula: ROUGE-L = F₁(LCS) = 2 × P_lcs × R_lcs / (P_lcs + R_lcs)
Ex: Ref: 'cat sat on mat' | Pred: 'cat on mat' → LCS=3, R=3/4=0.75, P=3/3=1.0 → ROUGE-L=0.857
BERTScore
Uses contextual BERT embeddings. Computes cosine similarity between tokens for semantic match.
Formula: BERTScore F₁ = 2 × Precision_BERT × Recall_BERT / (P + R)
Ex: Ref: 'He was the German physicist' Pred: 'German scientist' → BERTScore ≈ 0.92 (semantic match)

<!-- slide:68 -->
## Slide 68

RAGAS & LLM-as-Judge Metrics
RAGAS (Retrieval Augmented Generation Assessment) provides automated, reference-free evaluation for RAG pipelines using an LLM-as-Judge.
Faithfulness
Measures whether answer is grounded in retrieved context (no hallucination).
= Claims supported by context / Total claims in answer
Ex: Answer has 5 claims, 4 supported by context → Faithfulness = 0.80
Answer Relevance
Generates questions from the answer, checks if they match the original query.
= avg cosine_sim(generated_questions, original_question)
Ex: High score means the answer actually addresses the question asked.
Context Precision
Checks if the retriever fetched only relevant documents (precision of retrieval).
= Relevant chunks in context / Total chunks retrieved
Ex: 3 of 5 retrieved chunks are relevant → Context Precision = 0.60
Context Recall
Measures if the context contains enough info to answer the question fully.
= Claims in ground truth supported by context / Total GT claims
Ex: Ground truth has 4 claims, 3 found in context → Context Recall = 0.75

<!-- slide:69 -->
## Slide 69

Summary
IR
Information Retrieval excels at speed & scalability — ideal when exact document lookup suffices (search engines, e-discovery).
Gen
Generative AI produces fluent answers from parametric knowledge — but risks hallucination without grounding or verification.
RAG
RAG is today's production sweet spot — combining retrieval grounding with LLM fluency. Dominant in enterprise knowledge QA.
Agent
Agentic AI handles complex, multi-step queries requiring tool use and reasoning chains — highest capability but also highest cost & latency.
Eval
Evaluation must cover retrieval (nDCG, MAP), answer quality (ROUGE-L, BERTScore), and LLM-based metrics (RAGAS Faithfulness, Relevance).

<!-- slide:70 -->
## Slide 70

| Paper / Approach | 1‑Line Summary | Link |
| --- | --- | --- |
| KERAG: Knowledge‑Enhanced RAG | Integrates a broad subgraph from a knowledge graph + LLM chain-of-thought to improve answer coverage and reduce hallucination. | ACL Anthology |
| BYOKG‑RAG: Multi‑Strategy Graph Retrieval for KGQA | Combines LLM-generated artifacts with graph tools to iteratively retrieve from custom KGs, improving robustness across varied graphs. | ACL Anthology |

Research Papers

<!-- slide:71 -->
## Slide 71

Speech and Language processing: An introduction to Natural Language Processing, Computational Linguistics and speech Recognition by Daniel Jurafsky and James H. Martin[3rd edition] - Chapter 25
https://medium.com/@aakashgoel12/question-answering-system-on-corona-approach-01-6ef9799695cb
https://www.machinelearningplus.com/nlp/chatbot-with-rasa-and-spacy/
https://analyticsindiamag.com/10-question-answering-datasets-to-build-robust-chatbot-systems/
https://github.com/ElizaLo/Question-Answering-based-on-SQuAD
https://intersog.com/blog/the-basics-of-qa-systems-from-a-single-function-to-a-pre-trained-nlp-model-using-python/
https://paperswithcode.com/task/question-answering/latest
https://www.youtube.com/watch?v=NcqfHa0_YmU
https://www.youtube.com/watch?v=3XiJrn_8F9Q
References

<!-- slide:72 -->
## Slide 72

| Paper / Approach | 1‑Line Summary | Link |
| --- | --- | --- |
| D‑RAG: Differentiable RAG for KGQA | Jointly optimizes retriever and generator via differentiable subgraph sampling to boost performance on KGQA. | ACL Anthology |
| Enhancing Complex Reasoning in KGQA (Aqua‑QA) | Approximates query graphs from natural language to handle incomplete KGs and logical reasoning. | ACL Anthology |
| RGR‑KBQA: Generating Logical Forms with KG‑Enhanced LLMs | Uses a retrieve-generate-retrieve pipeline to improve logical form generation and reduce hallucination in KBQA. | ACL Anthology |

Research Papers- Self read

<!-- slide:73 -->
## Slide 73

| Paper / Approach | 1‑Line Summary | Link |
| --- | --- | --- |
| Knowledge Graph‑Extended RAG (KG‑RAG) | Integrates LLMs with KGs using in-context learning + chain-of-thought for explainable multi-hop QA. | EmergentMind |
| LLMs + Knowledge Graphs for QA: Survey | Categorizes and analyzes methods of combining LLMs + KGs for QA, highlighting future directions. | ACL Anthology |
| MDKAG: Multimodal KG for Educational QA | Builds a QA system using a multimodal discipline-specific knowledge graph for educational questions. | MDPI |
| RAGulating Compliance: Multi-Agent KG QA | Uses a multi-agent system and a dynamically maintained KG to answer regulatory compliance questions with traceability. | arXiv |

Research Papers- Self read

<!-- slide:74 -->
## Slide 74

| Paper / Approach | 1‑Line Summary | Link |
| --- | --- | --- |
| StepChain GraphRAG: Multi-Hop QA | Decomposes questions and builds evidence chains via BFS traversal on dynamically constructed subgraphs for interpretable multi-hop QA. | arXiv |
| Interpretable QA with Knowledge Graphs | Answers via KG retrieval without LLMs, using paraphrasing of KG edge relations for human-readable output. | arXiv |
| AutoGraph‑R1: RL for KG Construction for QA | Uses reinforcement learning to build KGs optimized for downstream QA performance. | arXiv |

Research Papers- Self read
