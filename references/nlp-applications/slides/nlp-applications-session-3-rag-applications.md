---
source: NLP Applications Session 3- RAG Applications .pptx
course: nlp-applications
kind: slides
module: unspecified
total_slides: 61
ingested_at: 2026-12-15
---

# NLP Applications Session 3- RAG Applications 

<!-- slide:1 -->
## Slide 1: Natural Language Processing Applications

Lead Instructor Section Instructor
Dr. Chetana Gavankar Prof. Sonika Bengani

<!-- slide:2 -->
## Slide 2

Session 3:
These slides are prepared by the instructor, with grateful acknowledgement of all those who made their course materials freely available online.

<!-- slide:3 -->
## Slide 3

Agenda — What We'll Cover
01
RAG Foundations
Why RAG, core architecture, NLP context, key components
02
Naïve RAG Deep Dive
Classic pipeline, chunking, retrieval, embeddings & limitations
03
Graph RAG
Knowledge graphs, entity extraction, community summaries
04
Agentic RAG
Autonomous agents, tool use, planning & multi-step reasoning
05
Real-World Case Studies
Healthcare, Legal, Finance, Customer Service deployments
06
Latest Research (2024–25)
Frontier papers, benchmarks, open problems & future directions

<!-- slide:4 -->
## Slide 4

RAG Foundations — What & Why
What is RAG?
RAG augments large language models by dynamically retrieving relevant external knowledge at inference time — grounding answers in verifiable, up-to-date information without costly retraining.
Problems RAG Solves in NLP
✕ Hallucination —
LLMs confabulate facts not in training
✕ Knowledge cutoff —
Static weights miss recent events
✕ No citations —
Cannot trace generation to sources
✕ Domain blind spots —
General models lack specialist depth
Core RAG Pipeline
📝
User Query
🔍
Retriever
📚
Knowledge Base
✂
Top-K Chunks
🧠
LLM + Context
💬
Grounded Answer
✔ ↓ 40–60% hallucinations
✔ ↑ Source traceability
✔ No fine-tuning needed
✔ Real-time knowledge
✔ Domain adaptable

<!-- slide:5 -->
## Slide 5

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:6 -->
## Slide 6

User Query: A user asks a question,
e.g., "What is our policy on international travel?"
Semantic Search: The system searches the external knowledge base (e.g., HR policy documents) for text chunks semantically related to the query.
Context Retrieval: It retrieves the most relevant paragraphs, such as the section on "Overseas Business Trips and Expense Approval."
Prompt Enhancement: It creates a new, detailed prompt for the LLM:
  - "Using the following context: [insert retrieved text here], answer this question: What is our policy on international travel?"
LLM Generation: The LLM generates a clear, concise answer based only on the provided context, preventing hallucination and ensuring accuracy.
RAG Flow

<!-- slide:7 -->
## Slide 7

Naïve RAG — The Classic Pipeline
1
📄
Load & Parse
PDFs, HTML, DB
2
✂
Chunk Text
Fixed / Semantic
3
🔢
Embed
Dense vectors
4
🗄
Index
Vector DB store
5
🔍
Retrieve K
Cosine / BM25
6
🤖
Generate
LLM + context
Chunking Strategies
Fixed-size
N tokens with overlap
Simple
Recursive
Para → sentence → word
Semantic
Semantic
Cluster similar embeddings
Coherent
Proposition
Atomic factual decomposition
Precise
Retrieval Techniques
Dense (Bi-encoder)
FAISS cosine / dot-product search
Sparse (BM25/TF-IDF)
Exact keyword term matching
Hybrid + RRF
Fuse dense & sparse with reranking
MMR
Maximal Marginal Relevance diversity
Cross-encoder Rerank
Precision pass over top-K candidates
⚠ Single-hop only
⚠ Flat chunk retrieval
⚠ No query planning
⚠ Context window limits
⚠ No entity linking

<!-- slide:8 -->
## Slide 8

https://hatchworks.com/blog/gen-ai/rag-for-financial-services/
How RAG Works

<!-- slide:9 -->
## Slide 9

Vector RAG
Ingestion: External data (documents, web pages, etc.) is processed, broken into chunks, and converted into numerical representations called embeddings.
Indexing: These embeddings are stored in a specialized database called a Vector Database.
Retrieval: When a user asks a query, it is also converted into an embedding. The vector database then searches for the most similar data chunks (based on the query embedding).
Augmentation: The original user query and the retrieved data chunks are combined into a comprehensive prompt for the LLM.
Generation: The LLM uses this augmented prompt to generate a response that is informed by the retrieved context.

<!-- slide:10 -->
## Slide 10

Vector embedding Search

<!-- slide:11 -->
## Slide 11

Vector RAG
https://arxiv.org/abs/2501.09136

<!-- slide:12 -->
## Slide 12

While Vector RAG is powerful, it can fall short with multi-faceted or complex questions. This has led to the development of more sophisticated RAG architectures:
Graph RAG: Leverages the relationships within structured data (knowledge graphs) for more precise and context-aware retrieval.
Agentic RAG: Introduces autonomous "agents" that can reason, plan, and use tools to improve the retrieval process.
Advanced RAG

<!-- slide:13 -->
## Slide 13

Graph RAG utilizes knowledge graphs—databases that store information as nodes (entities) and edges (relationships)—to enhance retrieval. This is ideal for domains with highly interconnected data, such as finance.
How it Works:
Entity and Relationship Extraction: Key entities and their relationships are identified in the user query.
Graph Traversal: The system navigates the knowledge graph to find relevant nodes and their connections.
Contextualized Retrieval: Retrieves not just individual facts, but also the surrounding context and relationships.
GraphRAG
(https://microsoft.github.io/graphrag/#graphrag-vs-baseline-rag)

<!-- slide:14 -->
## Slide 14

Knowledge Graph Embedding

<!-- slide:15 -->
## Slide 15

Knowledge Graph use to ground LLM

<!-- slide:16 -->
## Slide 16

Knowledge Graph use to ground LLM

<!-- slide:17 -->
## Slide 17

Knowledge Graph

<!-- slide:18 -->
## Slide 18

Improve results with knowledge graph using Neo4j(DB)

<!-- slide:19 -->
## Slide 19

https://www.ontotext.com/blog/matching-skills-and-candidates-with-graph-rag/
Graph RAG

<!-- slide:20 -->
## Slide 20

Graph RAG — Knowledge Graphs Meet LLMs
Why Knowledge Graphs?
Explicit entity & relationship modelling
Multi-hop reasoning across graph paths
Community summaries for global queries
Structured traversal, not flat similarity
Handles contradictions via provenance
Drug
A
Disease
X
Protein
B
Trial
C
Gene
D
Knowledge Graph
Graph RAG Architecture (3 Phases)
Phase 1 — Graph Construction
LLM extracts entities & relations
Build S-P-O triple store
Leiden community detection
Generate community summaries
Phase 2 — Indexing
Neo4j / Memgraph / NetworkX
Vector embeddings per node
Entity resolution mappings
Hierarchical summary index
Phase 3 — Query Time
Classify: local vs global query
Local → graph traversal
Global → summary aggregation
Merge → LLM generation
🔬 Microsoft GraphRAG (2024) — 3× better global sensemaking vs standard RAG on multi-document corpora benchmarks

<!-- slide:21 -->
## Slide 21

| Feature | Naïve RAG | Graph RAG |
| --- | --- | --- |
| Data Format | Unstructured Text | Structured Graph |
| Retrieval Method | Dense Vector Search | Graph Traversal/Querying |
| Reasoning Capability | Limited | Enhanced (Multi-hop) |
| Explainability | Low | High |
| Integration Complexity | Moderate | High |
| Use Cases | General Q&A | Domain-Specific Applications |

Vector RAG vs. Graph RAG

<!-- slide:22 -->
## Slide 22

Agentic RAG utilizes AI agents to make intelligent decisions about how to best retrieve information. Instead of a linear pipeline, agents can:
Decompose Complex Queries: Break down a broad question into smaller, manageable sub-queries.
Iterative Retrieval: Refine search queries based on initial results to find more relevant information.
Tool Use: Interact with various tools, such as APIs, vector database, graph, or code interpreters, to gather information from diverse sources.
Self-Correction: Analyze the retrieved information for relevance and quality, and re-attempt retrieval if necessary.
This approach is particularly effective for complex research, planning, and problem-solving tasks.
Agentic RAG

<!-- slide:23 -->
## Slide 23

A framework where the LLM acts as an agent, not just a passive generator.
The agent:
  - Sets subgoals.
  - Plans retrieval steps.
  - Executes tool use (e.g., search, APIs).
  - Iteratively refines answers.
Core Idea: Make RAG interactive, iterative, and autonomous.
Agentic RAG

<!-- slide:24 -->
## Slide 24

Agentic RAG
Key Components:
LLM Agent – orchestrates reasoning and control.
Memory / Scratchpad – stores context, subgoals, past actions.
Retrievers / Tools – for search, API calls, calculations.
Planner / Executor – decomposes queries, sequences actions.
Workflow Example:
User query → Plan → Retrieve → Reason → Iterate → Final answer

<!-- slide:25 -->
## Slide 25

Agentic RAG — Autonomous Retrieval & Reasoning
The Shift: Static one-shot retrieval → Dynamic, multi-step agents that decide WHAT to retrieve, WHEN, and HOW to synthesize across tools
Query
Analysis
Sub-task
Planning
Tool
Execution
Evaluate
Result
Synthesize
Answer
Sufficient?
✓ Done
Re-query / Re-plan loop
Key Agentic Patterns
Corrective RAG
Self-eval → web search fallback
Self-RAG
Reflection tokens: RETRIEVE / ISREL
Adaptive RAG
Query routing by complexity class
Multi-Agent RAG
Orchestrated specialist agents
Tool Use
APIs, code runners,
search engines
Planning
Breaks query into
decomposed sub-tasks
Self-Correct
Re-retrieves when
result is insufficient
Memory
Short-term context
+ episodic store
Collaboration
Specialist agents
with defined roles

<!-- slide:26 -->
## Slide 26

Query: “Compare the annual energy output of nuclear vs solar in 2024 globally.”
Agentic RAG Flow:
Decomposes into sub-queries.
Searches for energy reports.
Extracts numbers, units, timeframes.
Performs calculations.
Returns synthesized answer with citations.
Agentic RAG Example

<!-- slide:27 -->
## Slide 27

Agentic RAG
https://blog.dailydoseofds.com/p/rag-vs-agentic-rag

<!-- slide:28 -->
## Slide 28

AI Agentic RAG - Example

<!-- slide:29 -->
## Slide 29

RAG Variants — Side-by-Side Comparison
Dimension
Naïve RAG
Graph RAG
Agentic RAG
Retrieval Method
Flat vector similarity
Graph traversal + community
Dynamic multi-step tool use
Reasoning Depth
Single-hop only
Multi-hop via entity links
Unlimited iterative loops
Setup Complexity
⭐⭐ Low
⭐⭐⭐⭐ High
⭐⭐⭐ Medium-High
Latency
Very low (< 1s)
Medium (graph queries)
Variable (multi-step)
Best NLP Tasks
QA, summarisation, FAQs
Biomedical, legal research
Complex reasoning, research
Traceability
Chunk-level citations
Entity + relation paths
Full agent + tool trace logs
Scalability
Linear with vector DB size
Graph size is bottleneck
Scales with orchestration

<!-- slide:30 -->
## Slide 30

Multimodal RAG
Our knowledge isn't just in .txt files. It's in:
  - Images: Product photos, diagrams in manuals, satellite imagery.
  - Documents: PDFs containing charts, tables, and complex layouts.
  - Videos: How-to tutorials, product demos, security footage.
  - Audio: Customer support calls, meeting recordings.
The Limitation of Standard RAG:
A text-only RAG system is blind to this rich, multimodal information. It can't answer questions like:
  - "Which of our products looks most like this picture?"
  - "What were the Q3 revenue trends based on this chart in the annual report?"
  - "Find the part in the video where the presenter explains the system architecture."

<!-- slide:31 -->
## Slide 31

Multimodal RAG is an advanced AI framework that retrieves information from a knowledge base containing multiple data types (modalities) to generate a comprehensive answer.
It understands: Text, images, tables, and potentially audio/video.
It connects: The description of a product with its picture. The text of a report with the data in its charts.
It enables: Users to ask questions using any modality (text or image) and get answers synthesized from all relevant data.
Multimodal RAG

<!-- slide:32 -->
## Slide 32

Data Ingestion & Chunking: Documents (like PDFs) are broken down. Text is extracted, images are isolated, and tables are identified.
Multimodal Embeddings: A specialized model creates numerical representations (vectors) for all data types. Critically, it places the vector for an image of a dog near the vector for the word "dog" in a shared "meaning space."
Vector Database: These multimodal embeddings are stored and indexed for fast similarity search.
Multimodal RAG

<!-- slide:33 -->
## Slide 33

Hybrid Retrieval: When a user asks a query (text or image), the system converts the query into an embedding and retrieves the most similar text chunks, images, or tables from the vector database.
Generation: The retrieved multimodal context (e.g., a paragraph of text and a relevant chart image) is passed to a powerful Multimodal LLM (like GPT-4o or Gemini) which generates the final, synthesized answer.
Multimodal RAG

<!-- slide:34 -->
## Slide 34

Multimodal RAG
Processes More Than Text: It integrates diverse data types like images, audio, and video, not just text, for a richer understanding.
Unified Data Representation: It uses embedding's to create a common language for different data formats, enabling cross-modal comparisons.
Improves Accuracy: By drawing from multiple data types, it gains better context, leading to more accurate and comprehensive answers.
Enables "Any-to-Any" Search: You can use one data type to find another, such as using a text query to retrieve relevant images or vice-versa.
Drives Advanced Applications: This technology powers innovative tools like visual search, interactive education, and complex document analysis.

<!-- slide:35 -->
## Slide 35

Multimodal RAG Tools and Technology
Core Technology: Multimodal embedding models (like CLIP) create a unified search space for text, images, and audio.
Infrastructure: Vector databases (e.g., Milvus, Pinecone) are required to store and efficiently query these diverse embeddings.
Orchestration: Frameworks like LangChain and LlamaIndex are used to build and manage the entire RAG pipeline.
Specialized Tools: New open-source projects like Morphik (visual-first) and RAG-Anything (all-in-one) are emerging to solve specific multimodal challenges.
Generation Power: Advanced LLMs like GPT-4o and Gemini simplify the process by directly accepting multimodal inputs for the final response generation.
Enterprise Solutions: Cloud platforms from Google (Vertex AI), AWS, and Azure offer managed services for building scalable, production-grade applications.

> **Speaker Notes:** Morphik: A visual-first RAG platform that interprets documents primarily as images. This approach preserves the crucial context of visual elements like layouts, diagrams, and tables, which is often lost in simple text extraction.
RAG-Anything: A unified, all-in-one framework designed to handle a wide array of data types. It provides a single, integrated system to process and retrieve information from text, images, tables, and even complex equations

<!-- slide:36 -->
## Slide 36

Classical vs Multimodal RAG
Multimodal RAG extends classical RAG by indexing and retrieving documents containing text, images, tables, and video frames — then fusing those retrieved contexts before generation.
Classical RAG
✓
Text chunks only
✓
Single-modality index
✓
BM25 or dense vectors
✓
Text-to-text generation
Multimodal RAG
✓
Text + Images + Video
✓
Joint embedding space
✓
Cross-modal retrieval
✓
Grounded multimodal output
Key Enablers
✓
CLIP / SigLIP encoders
✓
Vision-language models
✓
Multi-vector stores
✓
Instruction-tuned LLMs

<!-- slide:37 -->
## Slide 37

Architecture Pipeline
1
Document
Ingestion
PDF, DOCX,
Images, Video
2
Modal-Specific
Encoding
CLIP, OCR,
ASR, VLM
3
Unified
Vector Store
Weaviate,
Pinecone, Qdrant
4
Hybrid
Retrieval
Dense + Sparse
Cross-Modal
5
Context
Fusion + LLM
GPT-4o, Claude
Gemini 1.5
💡 Key Insight: Each modality is encoded independently into a shared semantic space, enabling cross-modal similarity search at retrieval time.
◀ INDEXING PHASE
QUERY PHASE ▶

<!-- slide:38 -->
## Slide 38

Case Study — Healthcare: Clinical Decision Support
Challenge
300+ new clinical guidelines per year
EMR data siloed from latest research
Drug interaction DB outdated by months
High cognitive load → diagnostic errors
RAG Solution
Graph RAG over PubMed + clinical guidelines
Real-time retrieval from patient EMR context
Drug-interaction knowledge graph traversal
HIPAA-compliant on-premise vector store
Measurable Outcomes
34%
reduction in adverse drug events
60%
faster clinical guideline lookup
2.1×
improvement in evidence citation rate
92%
clinician satisfaction (NPS survey)
Tech Stack: LangChain · Neo4j Graph RAG · GPT-4 · FHIR API Connector

<!-- slide:39 -->
## Slide 39

Case Studies — Legal & Financial Services
⚖️ LEGAL — Contract Intelligence Platform
Setup
Agentic RAG over 50k+ KB articles
Hybrid BM25 + dense retrieval on clauses
Jurisdiction-aware metadata filtering
Citation trail for every finding
Results
80%
manual review time reduction
99.2%
clause extraction accuracy
$2.4M
annual cost savings per firm
6hr→20min
per 500-page contract
Stack: LlamaIndex · Cohere Reranker · pgvector · Claude 3
💹 FINANCE — Investment Research Automation
Setup
Multi-agent RAG over SEC, Bloomberg, news
Parallel async retrieval across 4 sources
Cross-document reconciliation for conflicts
Confidence scoring on every data point
Results
75%
faster research report generation
4×
more sources analysed per query
SEC-auto
compliance citation automation
15%
alpha improvement in backtests
Stack: LangGraph · Pinecone · GPT-4o · Bloomberg API

<!-- slide:40 -->
## Slide 40

Problem: Financial analysts need to process vast amounts of unstructured data (e.g., earnings call transcripts, SEC filings, news articles) to make informed investment decisions. This process is time-consuming and prone to human error.
Solution: An investment firm implemented an Agentic RAG system to create an "AI Research Assistant."
Key Goals:
Accelerate the analysis of financial documents.
Uncover hidden insights and relationships within the data.
Provide analysts with concise, data-driven summaries and answers to complex financial questions.
Case Study: RAG in the Financial Sector

<!-- slide:41 -->
## Slide 41

Case Studies — Customer Service & E-Commerce
🎧 CUSTOMER SERVICE — Intelligent Support Agent
Architecture
Agentic RAG over 50k+ support KB articles
Live order + inventory data retrieval
Confidence-based escalation routing
32-language multilingual retrieval
Business Impact
68%
automated resolution rate
41%
CSAT improvement
12 sec
mean handle time (was 1.8min)
$18M
annual support cost saved
🛒 E-COMMERCE — Personalised Product Discovery
Architecture
Multimodal RAG: text + image embeddings
Real-time catalog sync — no retraining
User history injection for personalisation
Inventory-aware retrieval filters
Business Impact
3×
click-through rate improvement
22%
average order value increase
45%
fewer zero-result searches
<200ms
p95 retrieval latency

<!-- slide:42 -->
## Slide 42

RAG Across NLP Tasks — Where RAG Excels
Relative RAG Benefit Score (Expert Assessment)
NLP Task × RAG Variant Map
Question Answering
Naïve RAG
Multi-document open-domain QA, NQ, TriviaQA
Fact Verification
Graph RAG
FEVER benchmark — entity link verification
Dialogue & Chatbots
Agentic RAG
Session memory + real-time knowledge retrieval
Summarisation
Naïve RAG
Multi-document summarisation with citations
Information Extraction
Graph RAG
Triple extraction from unstructured text
Code Generation
Agentic RAG
Tool-augmented repo retrieval + execution

<!-- slide:43 -->
## Slide 43

Case Study - Cybersecurity

<!-- slide:44 -->
## Slide 44

Companies like CrowdStrike & Palantir build threat intelligence graphs:
  - IPs
  - Malware signatures
  - Actors
  - Campaign timelines
Agents:
  - Detect new threat patterns
  - Trigger automated alerts
  - Suggest mitigation steps
Cybersecurity Agent Systems

<!-- slide:45 -->
## Slide 45

Challenges:
  - Scalability of integrating large KGs with LLMs
  - Ensuring data quality and consistency
  - Balancing between structured and unstructured data
  - Handling incomplete or noisy data.
  - Integration complexity with existing systems.
Future Directions:
  - Integration with agents and workflows.
  - RAG + fine-tuning + agents = powerful hybrid systems.
  - Retrieval from multimodal sources (text, code, images, video).
  - Enhanced tools for automated KG creation.
  - Developing unified frameworks for KG-LLM integration
  - Advancing techniques for real-time KG updates using LLMs
  - Development of hybrid models combining vector and graph retrieval.
Challenges and Future Directions

<!-- slide:46 -->
## Slide 46

Latest RAG Research
2024
GraphRAG (Microsoft)
arXiv 2404.16130
Hierarchical community detection + LLM summarisation. 3× gain on global sensemaking queries.
2024
CRAG — Corrective RAG
ICLR 2024
Self-evaluator scores retrieved docs → triggers web search fallback when confidence < threshold.
2024
LightRAG
arXiv 2410.05779
Dual-level graph retrieval (local + global) with incremental indexing for production workloads.
2024
MiniRAG
arXiv 2501.06713
Efficient RAG for small LLMs. Heterogeneous graph index + semantic-aware text chunking.
2025
HippoRAG 2
arXiv 2502.12962
Neuro-inspired memory with OpenIE triple extraction + PPR-graph scoring for multi-hop QA.
2025
Survey: Agentic RAG
arXiv 2501.09136
Comprehensive taxonomy of single-agent, multi-agent, and graph-integrated RAG architectures.
🔭 Open: RAG evaluation metrics
🔭 Open: Chunk boundary optimisation
🔭 Open: Privacy in retrieval
🔭 Open: Multimodal RAG
🔭 Open: Real-time graph updates

<!-- slide:47 -->
## Slide 47

Orchestration Frameworks:
  - LangChain & LlamaIndex: Provide the core components and abstractions for building RAG pipelines.
Embedding Models:
  - OpenAI, Cohere, Hugging Face: Provide pre-trained models for converting text into high-quality embeddings.
Large Language Models (LLMs):
  - GPT series (OpenAI), Claude series (Anthropic), Gemini (Google): The generative powerhouses that produce the final response.
Monitoring and Evaluation:
  - Arize AI, TruEra: Platforms for monitoring the performance and accuracy of RAG systems in production.
Technology and Tooling Ecosystem

<!-- slide:48 -->
## Slide 48

Vector RAG:
Open-Source: LangChain, LlamaIndex, with vector stores like Milvus, Qdrant, Chroma, FAISS and Weaviate.
Commercial: Pinecone, Cohere's RAG, and managed services on clouds like Vertex AI Search.
Graph RAG:
Open-Source: Neo4j with LangChain/LlamaIndex integrations, Diffbot, and custom knowledge graphs.
Commercial: NebulaGraph, Microsoft's GraphRAG, and knowledge graph platforms like Kensho.
Agentic RAG:
Open-Source: LangGraph, CrewAI, and AutoGen, which orchestrate complex RAG workflows.
Commercial: Cognosys, Glean, and various "AI agent" platforms
Technology and Tooling Ecosystem

<!-- slide:49 -->
## Slide 49

Embedding Model Speed: The time it takes to convert the user query into an embedding.
Vector Search Latency: The speed of the retrieval from the vector database. This is influenced by the number of vectors, the dimensionality of the embeddings, and the indexing strategy.
LLM Generation Time: The time taken by the LLM to process the prompt and generate a response. This is heavily dependent on the size of the model and the length of the generated output.
Network Latency: The time for data to travel between the different components of the system.
Complexity of Advanced RAG: Agentic and Graph RAG can introduce additional computational steps (e.g., query decomposition, graph traversal), increasing overall latency.
Understanding the Bottlenecks for Performance Optimization

<!-- slide:50 -->
## Slide 50

| Domain | Application | KG Role |
| --- | --- | --- |
| RAG | Graph-RAG, entity-guided retrieval | Structuring retrieval & reasoning |
| Search/QA | Semantic search, factual QA | Structuring answer space |
| Conversational AI | Context tracking, disambiguation | Tracking entities and relations |
| Recommendation | Product/movie suggestions | Semantic user-item modeling |
| Biomedical | Drug discovery, literature synthesis | Relationship modeling |
| Fraud/Finance | Anomaly detection | Graph-based behavior patterns |
| Manufacturing | Digital twins, predictive maintenance | Asset and sensor modeling |
| XAI | Explainable AI | Traceable reasoning via graph paths |
| Agentic AI | Planning and decision-making | Knowledge state and goal representation |

KG role in real world applications

<!-- slide:51 -->
## Slide 51

Biomedical Research: Integrating UMLS KGs with LLMs for accurate medical Q&A.
Legal Analysis: Combining legal KGs with LLMs to assist in case law research through structured data retrieval.
E-commerce: Enhancing product recommendations and customer support by merging product KGs with LLMs.
Education: Personalizing learning experiences using educational KGs and LLMs.​
Financial Reporting: Analyzing annual financial statements using KG-RAG frameworks.
Real World Applications

<!-- slide:52 -->
## Slide 52

RAG Strategies Applications
Basic RAG
→ if your data is small and questions are simple
Hybrid + reranker RAG
→ if accuracy matters
Multi-step agentic RAG
→ if questions need reasoning over several documents
Structured RAG
→ if data → tables or APIs
Graph RAG
→ if relationships are important

<!-- slide:53 -->
## Slide 53

Increased Efficiency: Reduced the time spent on preliminary research
Deeper Insights: The ability to query across both unstructured text and a structured knowledge graph enable analysts to identify trends and risks that were previously missed.
Improved Accuracy: Grounding the LLM's responses in specific financial documents significantly reduces the risk of factual errors in reports.
Competitive Advantage: Able to react more quickly to market-moving information, leading to more timely and profitable investment decisions.
RAG Impact

<!-- slide:54 -->
## Slide 54

Data Quality and Cleaning: The performance of any RAG system is highly dependent on the quality of the source data.
Chunking and Embedding Strategy: Finding the optimal way to break down and represent data is crucial for effective retrieval.
Evaluation and Monitoring: Continuously evaluating the relevance of retrieved documents and the accuracy of generated responses is a complex but essential task.
Key Challenges

<!-- slide:55 -->
## Slide 55

Measuring RAG Quality — RAGAS Evaluation Framework
RAGAS Core Metrics
~ RAG Assessments
Faithfulness
91%
Claims in answer supported by context
Answer Relevancy
87%
Answer pertinence to query
Context Recall
83%
Ground truth coverage by chunks
Context Precision
78%
Signal-to-noise in retrieved context
Answer Correctness
74%
End-to-end factual correctness
Evaluation Pipeline
01
Build Golden Dataset
50–500 curated Q&A pairs with ground truth
02
Automated LLM-as-Judge
GPT-4 scores faithfulness & relevance at scale
03
A/B Retrieval Tests
Compare chunk size, K, reranker, embedding model
04
Continuous Monitoring
Drift detection, latency SLAs, hallucination alerts
05
Human Review Loop
Sample 5% weekly for quality audit & edge-cases

<!-- slide:56 -->
## Slide 56

Building Production-Grade RAG Systems
📊
Evaluate First
Define RAGAS metrics before writing code
Build 100+ Q&A golden dataset
Baseline against naive retrieval
🗂
Data Quality
Deduplicate & clean source documents
Enrich with metadata (date, author, domain)
Monitor freshness & auto re-index
⚡
Performance
Semantic caching for repeated queries
Async parallel multi-index retrieval
Quantised embeddings for 4–10× speed
🔒
Security
Row-level security in vector DB
PII scrubbing with NER before indexing
Audit log every retrieval + generation
🔍
Observability
Trace every retrieval with span IDs
Alert on hallucination score drift
Dashboard: latency, recall, faithfulness
🔄
Continuous Learning
User feedback → fine-tune retriever
Re-rank model trained on click-through
Scheduled golden dataset refresh

<!-- slide:57 -->
## Slide 57

Key Takeaways
01
Start with Naïve RAG
It covers 80% of use cases. Optimise chunking, embedding and retrieval before adding complexity.
02
Graph RAG for Relationships
When data has rich entity links or requires multi-hop reasoning, Graph RAG clearly outperforms flat vector search.
03
Agentic for Complex Queries
Planning + tool use + iterative retrieval unlocks reasoning that flat RAG simply cannot match.
04
Evaluate Before You Build
RAGAS metrics + golden dataset first. What you measure is what you improve — always.
05
Production ≠ Demo
Caching, security, freshness, latency, and observability separate PoC demos from enterprise grade.
🚀 Build → Measure → Iterate. RAG is an engineering discipline, not just a prompting trick.

<!-- slide:58 -->
## Slide 58: References

Berners-Lee, Hendler, Lassila (May 17, 2001). The Semantic Web. Scientific American Magazine. @ http://bit.ly/2z2LZIE
Berners-Lee. A roadmap to the Semantic Web. Tim Berners-Lee’s Design Issues @ http://bit.ly/2z29fGP
Berners-Lee. Linked Data. Tim Berners-Lee’s Design Issues @ http://bit.ly/21MR3Zt
Heath, Bizer. Linked Data: Evolving the Web into a Global Data Space. Synthesis Lectures on the Semantic Web: Theory and Technology @ http://bit.ly/2xlZKou
https://wiki.dbpedia.org/services-resources/ontology
https://www.emse.fr/~zimmermann/Teaching/SemWeb/semwebintro.pdf
https://www.youtube.com/watch?v=C9M7N979pIU
https://enterprise-knowledge.com/whats-the-difference-between-an-ontology-and-a-knowledge-graph/
https://www.w3.org/Consortium/facts
https://pages.semanticscholar.org/coronavirus-research

<!-- slide:59 -->
## Slide 59: References

https://www.ontotext.com/knowledgehub/fundamentals/what-is-a-knowledge-graph/
Google Knowledge Graph
Building Knowledge graph
https://www.youtube.com/watch?v=lUc0woFX16M
https://www2.slideshare.net/jeffpan_sw/linked-data-and-knowledge-graphs-constructing-and-understanding-knowledge-graphs?qid=ab5124c7-a15a-4f77-9fc9-914feac00a6a&v=&b=&from_search=1
https://www2.slideshare.net/phaase/getting-started-with-knowledge-graphs?from_action=save
https://lod-cloud.net/
https://www.w3.org/TR/2012/REC-owl2-syntax-20121211/
https://www.slideshare.net/slideshow/embed_code/key/dJaP9LmSd1uPXq
https://www.youtube.com/watch?v=hILYM9oBI0M
https://www.youtube.com/watch?v=sYejXeuZaeY

<!-- slide:60 -->
## Slide 60

References
Singh, Aditi, et al. "Agentic retrieval-augmented generation: A survey on agentic rag." arXiv preprint arXiv:2501.09136 (2025).
"Retrieval-Augmented Generation (RAG)." Google Cloud Technical Documentation.
McKinsey & Company "The economic potential of generative AI: The next productivity frontier.”
RAG for Finance: Automating Document Analysis with LLMs
"Retrieval Augmented Generation (RAG)." Pinecone Learning Center.
Analysts Explore How Retrieval-Augmented Generation is Emerging as a Key Strategy for Deploying GenAI Applications at the Gartner Data & Analytics Summit
Need for Contextualized, Reliable and Cost-Effective Solutions Is Driving the Shift Toward Small Task-Specific AI Models
Financial Analysis: Intelligent Financial Data Analysis System Based on LLM-RAG
Future trends in retrieval augmented generation what to expect in 2025 and beyond/
RAG Use Cases and Applications
The Future of RAG is Agentic - Learn this Strategy NOW
Multimodal RAG

<!-- slide:61 -->
## Slide 61: Code References

https://colab.research.google.com/github/mistralai/cookbook/blob/main/mistral/rag/basic_RAG.ipynb
https://colab.research.google.com/github/mrdbourke/simple-local-rag/blob/main/00-simple-local-rag.ipynb#scrollTo=ELlOZ6KTWQga
https://colab.research.google.com/github/tomasonjo/blogs/blob/master/llm/enhancing_rag_with_graph.ipynb?ref=blog.premai.io#scrollTo=jPIRSGz4tHNV
https://colab.research.google.com/github/microsoft/LLMLingua/blob/main/examples/RAG.ipynb
https://colab.research.google.com/github/huggingface/cookbook/blob/main/notebooks/en/agent_rag.ipynb#scrollTo=5Dy-k3Eqxcrj
https://colab.research.google.com/github/tomasonjo/blogs/blob/master/bionlp/bioNLP2graph.ipynb
