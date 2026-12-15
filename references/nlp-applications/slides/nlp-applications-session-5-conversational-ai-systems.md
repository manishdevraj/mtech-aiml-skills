---
source: NLP Applications Session 5- Conversational AI Systems.pptx
course: nlp-applications
kind: slides
module: unspecified
total_slides: 43
ingested_at: 2026-12-15
---

# NLP Applications Session 5- Conversational AI Systems

<!-- slide:1 -->
## Slide 1: Natural Language Processing Applications

Lead Instructor Section Instructor
Dr. Chetana Gavankar Prof. Sonika Bengani

<!-- slide:2 -->
## Slide 2

Session 5: Conversational AI
These slides are prepared by the instructor, with grateful acknowledgement of Prof. Dan Jurafsky and many others who made their course materials freely available online.

<!-- slide:3 -->
## Slide 3

Session Content
01
Conversational AI Fundamentals
02
Large Language Models (LLM)
03
Retrieval-Augmented Generation (RAG)
04
Agentic AI Systems
05
Evaluation Frameworks
06
Production Tech Stack

<!-- slide:4 -->
## Slide 4

Notification Assistant
FAQ Assistant
Contextual Assistant
AI Assistants

<!-- slide:5 -->
## Slide 5

Personalized Assistant
Autonomous Organization of Assistants
AI Assistants
Assistant knows you much more in detail
Quickly checks a few final things before giving you a quote tailored to your actual situation.
Group of AI assistants that know every customer personally
Eventually run large parts of company operations—from lead generation over marketing, sales, HR, or finance

<!-- slide:6 -->
## Slide 6

Conversational AI Approaches and real world applications

| Approach | Short Summary | Real-World Applications |
| --- | --- | --- |
| Rule-Based | Fixed rules, decision trees, predictable responses | • IVR phone menus • Banking/telecom FAQ bots • HR onboarding flows • Simple customer support chat |
| IR-Based | Retrieves best match from a knowledge base using keywords or vector search | • Enterprise FAQ search • E-commerce support • Airline & telecom chatbots • Government info portals |
| Deep Learning (Pre-LLM) | Seq2Seq / early Transformer models that generate basic responses | • Smart reply suggestions • Domain-specific assistants • Simple virtual assistants |
| LLM-Based | Large pretrained models with reasoning, context understanding, and generative ability | • Advanced chatbots • Coding assistants • Legal/medical Q&A (supervised) • Enterprise RAG systems |
| Agentic AI | LLM + tools + memory → autonomous task execution and multi-step planning | • Travel booking agents • Financial analysis bots • Customer service copilots • DevOps/coding agents • Workflow automation |

<!-- slide:7 -->
## Slide 7

| Aspect | Question Answering (QA) | Conversational AI |
| --- | --- | --- |
| Definition | A system that answers specific user questions. | A system that engages in a multi-turn dialogue with users. |
| Scope | Narrow: Answering questions (often factual). | Broad: Dialogue, intent detection, emotion, context, etc. |
| Example Task | “What is the capital of France?” → “Paris” | “I’m planning a trip.” → “Great! Where are you going?” |

QA versus conversational AI

<!-- slide:8 -->
## Slide 8

Phone-based Personal Assistants
    - SIRI (Apple), Alexa (Amazon),
    - Cortana (Microsoft), Google Assistant
Talking to your car, Pay bills…
Sales, Marketing, Insurance….
Clinical uses for mental health, Nurses, Dr. Bot
Lawyer bots
Chatting for fun, Mr. FriendBot
Conversational Agents AKA Dialog Agents

<!-- slide:9 -->
## Slide 9

Context and Conversation in Virtual Assistants like Siri
Coreference helps resolve ambiguities
U: “Book a table at Il Fornaio at 7:00 with my mom” U: “Also send her an email reminder”
Clariﬁcation questions:
U: “Chicago pizza”
S: “Did you mean pizza restaurants in Chicago or Chicago-­‐style pizza?”
50

<!-- slide:10 -->
## Slide 10

Turns
  - dialogue is a sequence of turns
  - C1: I need to travel in May.
  - A1: And, what day in May did you want to travel?
  - C2: OK uh I need to be there for a meeting that’s from the 12th to the 15th.
  - A2: And you’re flying into what city? C3: Seattle.
Speech Acts of Dialog Acts:
  - Constatives: answering, claiming, confirming, denying, disagreeing, stating)
  - Directives: to do something (advising, asking, forbidding, inviting, ordering, requesting)
  - Commissives: committing the speaker to some future course of action (promising, planning, vowing, betting, opposing)
  - Acknowledgments: apologizing, greeting, thanking, accepting an acknowledgment
Conversation Characteristics

<!-- slide:11 -->
## Slide 11

Grounding:
  - acknowledging that the listener has understood the speaker
Dialog Structure:
  - QUESTIONS set up an expectation for an ANSWER. PROPOSALS are followed by ACCEPTANCE (or REJECTION). COMPLIMENTS (“Nice jacket!”) often give rise to adjacency pair DOWNPLAYERS (“Oh, this old thing?”). These pairs, called adjacency pairs are composed of a first pair part and a second pair part
Clarification/correction question
  - Which can form a sub dialogue between a REQUEST and a RESPONSE
  - Ex: User: What do you have going to UNKNOWN WORD on the 5th?
  - System: Let’s see, going where on the 5th?
Inference:
  - A1: And, what day in May did you want to travel? C2: OK uh I need to be there for a meeting that’s from the 12th to the 15th. Notice that the client does not in fact answer the agent’s question. The client merely mentions a meeting at a certain time
Challenges of Dialog Systems

<!-- slide:12 -->
## Slide 12

ELIZA (1960s): pattern matching.
1990s–2000s: statistical dialogue models.
2010s: deep learning & seq2seq.
2020+: transformers & LLMs.
Conversational AI journey

<!-- slide:13 -->
## Slide 13

Rule-based
  - Pattern-action rules (Eliza)
Corpus-based (from large chat corpus)
  - Information Retrieval
  - Neural network encoder-decoder
Chatbot Architectures

<!-- slide:14 -->
## Slide 14

Dialog in Green are by Eliza system.
Men are all alike. IN WHAT WAY They're always bugging us about something or other.
CAN YOU THINK OF A SPECIFIC EXAMPLE
Well, my boyfriend made me come here. YOUR BOYFRIEND MADE YOU COME HERE
He says I'm depressed much of the time. I AM SORRY TO HEAR YOU ARE DEPRESSED
...
WHO ELSE IN YOUR FAMILY TAKES CARE 0F YOU? My father YOUR FATHER
Eliza: Weizenbaum (1966)

<!-- slide:15 -->
## Slide 15

Chatbot for delivering Cognitive Behavior Therapy via brief daily conversations
  - Little decision tree of language and menu responses
  - "What's going on in your world right now?"
  - "How are you feeling?"
  - In response to endorsed loneliness:
    - "I'm so sorry you're feeling lonely. I guess we all feel a little lonely sometimes"
In a 2-week experiment seemed to reduce depression, but not anxiety
Woebot
Fitzpatrick, Darcy, Vierhile, 2017. Delivering Cognitive Behavior Therapy to Young Adults with Symptoms of Depression and Anxiety Using a Fully Automated Conversational Agent (Woebot): A Randomized Controlled Trial. JMIR Ment Health 4:2.

<!-- slide:16 -->
## Slide 16: Simple Chatbot – Rule based Demo

NLTK has a module, nltk.chat, which simplifies building Chatbots
Chat: This is a class that has all the logic that is used by the chatbot.
Reflections: This is a dictionary that contains a set of input values and its corresponding output values. It is an optional dictionary that you can use. You can also create your own dictionary in the same format and use it in your code.

<!-- slide:17 -->
## Slide 17

Idea: Mine conversations of human chats or human-machine chats
  - Microblogs: Twitter or Weibo
  - Movie dialogs
Cleverbot (Carpenter 2017 http://www.cleverbot.com)
Microsoft Tay
IR-based chatbots

<!-- slide:18 -->
## Slide 18

| User: | Do you like Doctor Who? |
| --- | --- |
| Cleverbot: | Yes, so funny |
| User: | What's your favorite show? |
| Cleverbot: | I don't have one |
| User: | What's your name? |
| Cleverbot: | Jason I already told you. |
| User: | No your real name. |
| Cleverbot: | Stephanie IS my real name. |
| User: | I thought it was Jason? |
| Cleverbot: | How did you come to that conclusion. |
| User: | Because you said so. |
| Cleverbot: | I have to do my homework. |

A Cleverbot conversation

<!-- slide:19 -->
## Slide 19

Non-dialogue text
  - COBOT chatbot (Isbell et al., 2000)
    - sentences from the Unabomber Manifesto by Theodore Kaczynski, articles on alien abduction, the scripts of “The Big Lebowski” and “Planet of the Apes”.
  - Wikipedia text
IR-based models of chatbots

<!-- slide:20 -->
## Slide 20: IR based Chatbot Demo

Web scraping using Python
Retrieve Web page on Chatbots
Bot answers questions related to the Web page content.

<!-- slide:21 -->
## Slide 21

Components of Conversational AI systems

<!-- slide:22 -->
## Slide 22

Building blocks of systems that understand and generate natural language
Natural Language Understanding (NLU)
Intent classification & slot filling
Named Entity Recognition (NER)
Semantic parsing
Coreference resolution
Sentiment & tone detection
Dialogue Management
Conversation state tracking
Rule-based & neural policy
Context window management
Multi-turn coherence
Clarification strategies
Natural Language Generation (NLG)
Template-based generation
Neural text generation
Persona & tone consistency
Fluency & coherence scoring
Multi-modal output support
Hybrid Approach: Combines rule-based precision with neural flexibility for robust, enterprise-ready conversational systems
Components of Conversational AI systems

<!-- slide:23 -->
## Slide 23

| Approach | NLU (Understand Intent + Extract Slots) | NLG (Generate Responses) | Dialog Management (Planning Flow) | Example Applications |
| --- | --- | --- | --- | --- |
| Rule-Based (Finite State / Pattern Matching) | Manual rules, pattern matching (if–else, regex). No learning. | Template-based responses; no variation; deterministic. | Hard-coded flowcharts; state machines; rigid paths. | IVR systems, early chatbots (ELIZA), FAQ bots, customer service scripts. |
| Statistical NLP (Pre-DL, ML Models) | Machine learning classifiers (SVM, CRF, HMM) for intent & slot tagging; requires labelled data. | Template-based with statistical ranking. Limited generation. | Probabilistic dialog policies (POMDPs). | Early Dialogflow, IBM Watson, telecom/banking bot NLU engines. |
| Deep Learning (RNNs, LSTMs, Seq2Seq) | Neural intent classifiers; BiLSTM-CRF slot tagging; moderate generalization; still domain-specific. | Seq2Seq or encoder–decoder models; limited creativity; domain-tuned. | Policy networks, trained with supervised or reinforcement learning; still domain-specific. | Alexa Skills (early versions), Rasa DL, Siri NLU pipelines. |

Approaches for different components of conversational AI system

<!-- slide:24 -->
## Slide 24

| Approach | NLU (Understand Intent + Extract Slots) | NLG (Generate Responses) | Dialog Management (Planning Flow) | Example Applications |
| --- | --- | --- | --- | --- |
| LLM-Based Conversational AI (GPT, Claude, Gemini) | Intent + slots extracted implicitly using prompts/in-context learning; no task-specific training needed; works zero-shot. | Free-form, high-quality generation; style control; multi-modal; creative. | LLM predicts next system actions; can manage context dynamically; no fixed flow. | ChatGPT-style assistants, enterprise Q&A, customer support bots. |
| Agentic AI (ReAct, Tool Use, Function Calling, Frameworks) | LLM extracts intents/slots in structured format (JSON, schema) for tools; works zero/low-shot; highly robust. | Multi-step reasoning, tool-calling, API execution, planning. NLG adapts after actions. | Autonomous dialog planning using reasoning loops (Thought → Action → Observation → Response); dynamic workflows; memory. | AI agents, workflow automation bots, enterprise assistants, travel/finance/HR multi-step task assistants. |

contd…

<!-- slide:25 -->
## Slide 25

CRF: (Conditional Random Field) a probabilistic sequence labelling model, used for slot filling.
POMDP: (Partially Observable Markov Decision Process) a probabilistic decision-making model under uncertainty, used for dialog management.
BiLSTM-CRF: In the deep learning approach, a BiLSTM learns the features automatically and the CRF layer picks the best tag sequence.
CRF is used to understand the user's words (NLU), while POMDP is used to decide what the bot should do next (dialog management).
A rule-based bot would typically commit to one interpretation or follow a fixed path. A POMDP keeps several possibilities open and chooses the action with the best expected long-term reward. Its drawback is that it is computationally expensive for large problems.

<!-- slide:26 -->
## Slide 26

Large Language Models (LLMs) based Conversational AI
Foundation models powering modern conversational AI
Transformer Architecture
Self-attention mechanism
Multi-head attention
Positional encoding
Feed-forward networks
Layer normalization
Pre-training Strategies
Causal language modeling
Masked LM (BERT-style)
RLHF & DPO alignment
Instruction tuning (SFT)
Constitutional AI (CAI)
Prompt Engineering
Zero-shot & few-shot
Chain-of-Thought (CoT)
Tree-of-Thought (ToT)
ReAct prompting
System / user / assistant roles
Fine-tuning Methods
Full parameter fine-tuning
LoRA & QLoRA (PEFT)
Adapter layers
Supervised Fine-Tuning (SFT)
Direct Preference Optimization
Popular LLMs for Conversational AI

| Model | Size | Key Strengths |
| --- | --- | --- |
| GPT-4o / GPT-4 | ~1T | Reasoning, multimodal, instruction following |
| Claude 3.5 / 4 | ~100B+ | Long context, safety, nuanced dialogue |
| Gemini Ultra/Pro | ~1T | Multimodal, Google ecosystem |
| LLaMA 3.x | 8B–405B | Open-source, fine-tuning friendly, on-prem |
| Mistral / Mixtral | 7B–56B | Efficient MoE, multilingual support |

<!-- slide:27 -->
## Slide 27

Retrieval-Augmented Generation (RAG) for Conversational AI
Grounding LLM responses in verified, up-to-date knowledge sources
Documents
& Sources
›
Chunking
& Parsing
›
Embedding
Model
›
Vector
Store
›
Retriever
›
LLM +
Context
Retrieval Strategies
Dense retrieval (bi-encoder)
Sparse retrieval (BM25, TF-IDF)
Hybrid = dense + sparse fusion
Re-ranking with cross-encoders
Contextual compression
Parent-child chunking
Vector Databases
Pinecone — managed, scalable
Weaviate — hybrid search native
Chroma — lightweight, local dev
pgvector — PostgreSQL extension
Qdrant — Rust-based, fast
FAISS — Meta, in-memory
Advanced RAG Patterns
HyDE (hypothetical doc embeddings)
RAPTOR (tree-based recursive)
Self-RAG with reflection tokens
Graph RAG for structured data
Agentic RAG with tool calling
Multi-hop reasoning chains

<!-- slide:28 -->
## Slide 28

Agentic AI for Conversational AI Systems
Autonomous AI agents that reason, plan, and act to complete complex goals
Observe
→
Reason
→
Plan
→
Act
→
Evaluate
Tool Use & Function Calling
API calls, web search, code execution
Calculator, database lookup, file I/O
Structured output parsing & validation
MCP (Model Context Protocol) integration
Memory Systems
Short-term: in-context window
Long-term: vector DB memory stores
Episodic & semantic memory patterns
Session persistence across turns
Multi-Agent Orchestration
Supervisor → worker agent hierarchy
Parallel task execution & aggregation
LangGraph, AutoGen, CrewAI, Swarm
Error recovery & retry logic
Planning & Reasoning
ReAct: Reasoning + Acting loop
Tree-of-Thought deliberate search
MCTS-based decision planning
Reflection & self-correction

<!-- slide:29 -->
## Slide 29

Hybrid Conversational AI Architecture
Combining LLM, RAG, and Agentic AI into a unified, production-grade system
User Interface Layer
Chat UI · Voice Assistant · REST API · SDK · Omnichannel
Orchestration Layer
LangChain · LangGraph · LlamaIndex · Semantic Kernel · Custom Router
Hybrid Reasoning Core
LLM (GPT-4o / Claude / Gemini) + RAG Pipeline + Agentic Planner
Memory & Context
Short-term (context window) · Long-term (vector DB) · Session state store
Tools & Integrations
Web Search · Databases · External APIs · Code Execution · File I/O
Knowledge & Data Layer
Vector Store · Document DB · Graph DB · Structured Data Sources
Hybrid advantage: Structured precision + neural flexibility + retrieval accuracy + autonomous planning = robust enterprise deployments

<!-- slide:30 -->
## Slide 30

| Approach | Architecture | Pros | Cons | Best Used For / Applications |
| --- | --- | --- | --- | --- |
| 1. Rule-Based | Decision trees, flowcharts | - Easy to implement- Predictable behavior | - Hard-coded- Not scalable- Poor with ambiguity | - Simple FAQs- IVR systems- Basic customer service |
| 2. Slot-Filling (Modular) | NLU → DM → NLG | - Structured- Good for well-defined tasks | - Struggles with context- Needs labeled data | - Food ordering bots- Travel booking assistants |
| 3. End-to-End Neural | Seq2Seq / Transformer | - Learns dialogue patterns- More fluid conversations | - Requires lots of data- Poor control/explainability | - Open-domain chat- Virtual companions- Dynamic support |
| 4. Retrieval-Based | Query + Similarity Match → Predefined Reply | - Fast- Accurate with proper data- Grounded | - Limited to existing replies- Low flexibility | - Customer support- Helpdesk bots- FAQ assistants |
| 5. LLM-Based | Prompt → Foundation Model (e.g., GPT) | - Flexible- Handles multiple tasks- Few-shot capable | - Costly- May hallucinate- Lacks structure | - Virtual agents- General assistant bots- Support chatbots |
| 6. Hybrid (LLM + Rules/APIs) | LLM + Dialogue Manager + Tools/APIs | - Best of both worlds- Robust and natural | - Complex to design- Needs integration effort | - Enterprise assistants- Multistep workflows- Copilots |

Comparison of approaches

<!-- slide:31 -->
## Slide 31

Evaluation of Conversational AI Systems
Systematic assessment of accuracy, safety, and user experience
RAG Evaluation (RAGAS)
Faithfulness
Answer Relevancy
Context Precision
Context Recall
LLM Quality Metrics
BLEU / ROUGE scores
BERTScore (semantic sim.)
Perplexity & coherence
Hallucination rate
Conversational Metrics
Turn-level coherence
Task success rate
User satisfaction (CSAT)
Dialogue act accuracy
Evaluation Tools & Frameworks
RAGAS
End-to-end RAG pipeline evaluation with LLM-as-judge scoring
LangSmith
Tracing, debugging and evaluation for LangChain apps
TruLens
Feedback functions and RAG quality scoring (TruEra)
Promptfoo
Automated red-teaming and prompt regression testing
OpenAI Evals
Model-graded evals, classification, string match
Human Eval
Likert-scale ratings, A/B testing, expert annotation

<!-- slide:32 -->
## Slide 32

Production Environment Tech Stack
Enterprise-grade infrastructure for deploying, monitoring, and scaling conversational AI
Orchestration
LangChain / LangGraph
LlamaIndex
Haystack (deepset)
Semantic Kernel (MS)
CrewAI / AutoGen
Deployment
Azure OpenAI Service
AWS Bedrock
Google Vertex AI
Hugging Face Endpoints
vLLM (self-hosted)
Observability
LangSmith tracing
Weights & Biases
Prometheus + Grafana
Datadog APM
Arize AI / Phoenix
Security & Guardrails
NVIDIA NeMo Guardrails
Guardrails AI
Lakera / Prompt Shield
Azure Content Safety
Presidio (PII detection)
MLOps & CI/CD:
Model versioning (DVC / MLflow) · Automated eval gates · Blue-green deployments · Feature flags · A/B testing · Rollback policies
Scaling:
Auto-scaling (K8s HPA) · Semantic caching (Redis) · Rate limiting · Load balancing · Streaming (SSE / WebSocket)

<!-- slide:33 -->
## Slide 33

Natural Language Understanding component Evaluation:
  - Slot Error Rate for a Sentence =
  - # of inserted/deleted/substituted slots
  - # of total reference slots for sentence
  - Slot tagging is most important since it contributes maximum to quality of Dialog System
  - 2. Intent Accuracy: Correct intent identified
Dialog Manager Component Evaluation
  - State tracking Accuracy
  - End-to-end evaluation (Task Success)
Evaluation

<!-- slide:34 -->
## Slide 34

Evaluation Metrics
Slot error rate: 1/3
Task success: At end, was the correct meeting added to the calendar?
“Make an appointment with Chris at 10:30 in Gates 104”

| Slot | Filler |
| --- | --- |
| PERSON | Chris |
| TIME | 11:30 a.m. |
| ROOM | Gates 104 |

<!-- slide:35 -->
## Slide 35

Study the user and task
Iteratively test the design on users
Dialog System Design: User-centered Design

<!-- slide:36 -->
## Slide 36

Machine learning systems replicate biases that occurred in the training data.
Microsoft's Tay chatbot
  - Went live on Twitter in 2016
  - Taken offline 16 hours later
In that time it had started posting racial slurs, conspiracy theories, and personal attacks
  - Learned from user interactions (Neff and Nagy 2016)
Ethical Issues in Dialog System Design

<!-- slide:37 -->
## Slide 37

Machine learning systems replicate biases that occurred in the training data.
Dialog datasets
  - Henderson et al. (2017) examined standard datasets (Twitter, Reddit, movie dialogs)
  - Found examples of hate speech, offensive language, and bias
    - Both in the original training data, and in the output of chatbots trained on the data.
Fairness in Machine Learning
Dialog agents overwhelmingly given female names, perpetuating female servant stereotype(Paolino, 2017).
Ethical Issues in Dialog System Design

<!-- slide:38 -->
## Slide 38

Remember this was noticed in the days of Weizenbaum
Agents may record sensitive data
  - (e.g. “Computer, turn on the lights [answers the phone –Hi, yes, my password is...”],
Which may then be used to train a seq2seq conversational model.
Ethical Issues in Dialog System Design: Privacy

<!-- slide:39 -->
## Slide 39

Summary
01
Hybrid systems (LLM + RAG + Agentic AI) deliver superior accuracy, groundedness, and task completion vs. any single approach alone.
02
RAG is essential for knowledge-intensive domains — it eliminates hallucinations and keeps answers current without costly model retraining.
03
Agentic patterns (ReAct, tool use, multi-agent orchestration) unlock complex multi-step workflows and seamless enterprise system integration.
04
Rigorous evaluation (RAGAS, LangSmith, human eval) must be embedded in CI/CD pipelines as automated gates before any production deployment.
05
Production readiness demands observability, guardrails, MLOps automation, and scalable cloud-native infrastructure from day one.
Conversational AI Systems · Hybrid Architecture · Gen AI Implementation

<!-- slide:40 -->
## Slide 40

https://www.topbots.com/building-conversational-ai/
https://www.mindmeld.com/docs/intro/approaches_for_building_conversational_applications.html
https://cobusgreyling.medium.com/large-language-models-llms-will-not-replace-traditional-chatbot-nlu-for-now-8a0c80623b8e
https://typeset.io/questions/how-are-llms-used-for-task-oriented-dialog-11zynlb2ys
https://zapier.com/blog/best-llm/
References

<!-- slide:41 -->
## Slide 41

Speech and Language processing: An introduction to Natural Language Processing, Computational Linguistics and speech Recognition by Daniel Jurafsky and James H. Martin[3rd edition] - Chapter 26 Page 495
https://www.sciencedirect.com/science/article/abs/pii/0004370277900182
https://blog.kore.ai/conversational-ai-top-20-trends-for-2020
https://chatbotsmagazine.com/tutorials/home
https://rasa.com/docs/rasa/user-guide/building-assistants/
Training Data
https://rasa.com/docs/rasa/nlu/training-data-format/
https://rasa.com/docs/rasa/user-guide/command-line-interface/#train-a-model
NLU Components: https://rasa.com/docs/rasa/core/slots/
https://rasa.com/docs/rasa/nlu/components/
Supporting Multiple languages: https://rasa.com/docs/rasa/nlu/language-support/
Voice Bots : https://rasa.com/docs/rasa/user-guide/messaging-and-voice-channels/
https://blog.rasa.com/connect-your-rasa-ai-assistant-to-amazon-alexa/
https://blog.rasa.com/integrating-rasa-with-knowledge-bases/
References

<!-- slide:42 -->
## Slide 42

| Feature | Transfer Learning | Fine-Tuning |
| --- | --- | --- |
| Weight Update | Primarily trains new layers or last few layers | Updates weights of pre-trained layers |
| Computational Cost | Lower | Higher |
| Training Time | Shorter | Longer |
| Data Requirements | Can work with less data | Benefits from larger, labeled datasets |
| Application | Related tasks, limited data | Closely related tasks, more data |

Transfer learning versus Fine-Tuning

<!-- slide:43 -->
## Slide 43

| Component | Traditional Stack | LLM Stack | RAG Stack | Agent Stack |
| --- | --- | --- | --- | --- |
| Intent/Slot NLU | spaCy, sklearn, CRF | GPT-4, Claude (prompt-based) | GPT + retrieval | LLM (with memory) |
| DST | Rasa tracker, rules, neural DST | GPT prompt or function schema | Persisted in vector DB or JSON state | Planning memory, scratchpad |
| Policy/Planner | Rule-based, ML (e.g., TED) | Prompt-controlled LLM | Retrieval+prompt routing | Agent planner (LangGraph, ReAct) |
| NLG | Templates or seq2seq | GPT/Claude/Bard | Context-aware GPT response | Tool-aware LLM generation |
| Backend APIs | REST APIs | LLM function-calling | Tool calls + knowledge base | Chained tool/API calls |
| Memory | Tracker store (SQLite, Redis) | Prompt state or LangChain memory | Vector store (FAISS, Pinecone) | Stateful planning memory |
| Deployment | Docker, Kubernetes, Azure Bot Services | OpenAI/AWS Lambda + API Gateway | Streamlit + vector DB | Agent server or serverless functions |
