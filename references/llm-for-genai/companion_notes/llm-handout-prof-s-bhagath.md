---
subject: llm-for-genai
source_type: companion_notes
original_file: "raw_sources/llm-for-genai/electives/Lecture slides, codes/Annotated slides by professors/LLM Handout - Prof. S Bhagath.pdf"
sha256: 1753df58540846b2ef0bf8bde3ca9ae9797db36cfcb53389bb51877f34d3055f
page_count: 7
---

# LLM Handout - Prof. S Bhagath

## [Page 1]

Birla Institute of Technology & Science, Pilani 
Work Integrated Learning Programmes Division 
Digital Learning Handout 
Part A: Content Design 
Course Title 
Large Language Models for Generative AI                                                 
Course No(s) 
AIML* ZG536 
Credit Units 
4 
Credit Model 
3-1-0  
Course Author 
Prof. Monali Mavani 
Version No: 
1.1 
Date: 
22/10/2026 
 
Course Description: 
Foundations of Large Language Models, Pre-trained LLMs, Inference using LLM, Fine tuning 
techniques, Preference alignment, Prompt Engineering and Reasoning, Scaling and 
Optimizing LLMs, Retrieval-Augmented and Retrieval-Enhanced Language Model, LLMs as 
Agents, Structured Data Handling, Evaluation, Challenges,  Security and privacy, Advanced 
Topics 
 
Course Objectives 
No 
Course Objective 
CO1 
Explain core LLM foundations with architecture details to frame design choices for 
GenAI applications 
CO2 
Analyze how LLMs are trained and adapted to build task-ready models responsibly 
CO3 
Apply inference-time optimization to deploy LLMs efficiently 
CO4 
Design and evaluate end-to-end LLM based systems with robust prompt engineering, 
evaluation, security, and privacy practices 
 
Text Book(s): 
T1 
Jurafsky and Martin, SPEECH and LANGUAGE PROCESSING: An Introduction to Natural 
Language Processing, Computational Linguistics, and Speech Recognition, McGraw Hill, Jan 2026 
T2 
 Hands-On Large Language Models by Jay Alammar and Maarten Grootendorst, Oreilly 
 
Reference Book(s) & other resources: 
R1 
Build a Large Language Model (From Scratch) by Sebastian Raschka, Manning 
R2 
A Simple Guide to Retrieval Augmented Generation by Abhinav Kimothi, MANNING publications 
R3 
Maarten Grootendorst and Jay Alammar, An Illustrated Guide to AI Agents, O’Reilly, 2026 
 
Learning Outcomes: Students will be able to  
LO1 
 Implement and compare LLM building blocks 
LO2 
Execute LLM adaptation workflows  
LO3 
Measure and optimize LLM inference performance 
LO4 
Build, evaluate, and secure LLM based GenAI pipelines

## [Page 2]

Modular Content Structure 
Modules: 
1. Foundations of Large Language Models (LLMs) (2 Hrs)   
• Probabilistic Language Models 
• Building blocks of LLM 
• Tokenization 
• Token Embeddings and positional encoding 
• Language Modelling Head 
• LLM landscape 
 
2. LLM Pre-raining and Fine tuning (3 Hrs) 
• LLM Pre-training 
• Pre-training Data  
• Scaling Laws  
• Domain Adaptation 
• Pretraining details of frontier models 
• Types of Fine-tuning  
• Supervised Fine Tuning (SFT) 
• Parameter Efficient Fine tuning (PEFT) 
 
3. LLM Architecture (3 Hrs) 
• Classical Attention Mechanism & Transformer (Review) 
• Normalization  
• Positional Encoding Advances 
• Advanced Activation Functions  
• Mixture of Experts (MoE) 
• Emerging Architectures 
 
4. LLM Inference Fundamentals (2 Hrs) 
• Autoregressive Response generation 
• Decoding strategies and Sampling  
• Two-phase inference process 
• KV-Caching  
 
5. LLM Optimizations (4 Hrs) 
• Inference Bottleneck  
• Speculative decoding  
• PagedAttention 
• FlashAttention 
• Efficient attention variants in transformer architecture 
• Model Compression Techniques 
 
6. Preference Alignment (2 Hrs) 
• Preference-Tuning 
• LLM Preference Data 
• Reward Models 
• Modeling Preferences - Bradley-Terry (BT) model

## [Page 3]

• Reinforcement Learning from Human Feedback (RLHF) 
• RL free techniques 
 
7. Prompt Engineering  and Reasoning (4 Hrs) 
• Prompt Components & Design 
• Prompting Paradigms 
• Structured Reasoning  
• Iterative Reasoning  
• Prompt Engineering as System Design  
• Structured Data Handling 
• Test-Time Compute Scaling 
• Context Engineering 
 
8. Retrieval-Augmented Language Models (2 Hrs) 
• Limits of Long-Context Models 
• RAG Pipeline Overview and Context Compression 
• Self-Reflective RAG (Self-RAG) 
• Verification and Self-Correction 
• Self-Correcting RAG in the Application Layer 
 
9. LLM as Agents  (2 Hrs) 
• Two Mental Models of an Agent 
• Anatomy of an Agent  
• How LLMs become agents 
• Types of Agent Memory 
• Context wall  
• Architectural Solutions 
• Agentic application: Text-to-SQL agent 
 
10. Evaluation (2 Hrs) 
• Model evaluation vs system evaluation 
• Model evaluation and scoring metrics 
• System evaluation 
 
11. LLM Safety and  Security(2 Hrs) 
• Attacks 
• Defenses 
• LLM Safety 
 
Part B: Learning Plan 
Contac
t 
session 
List of Topic Title 
 
Sub-Topics 
 
Reference 
1 
Foundations of Large 
Language Models  
• Probabilistic Language Models 
• Building blocks of LLM 
• Tokenization: BPE, Byte-level 
BPE 
T1: CH-2,7,8 
T2: CH-1,2,3  
R1 : CH-1,2

## [Page 4]

• Token 
Embeddings 
and 
positional encoding 
• Language Modelling Head 
• LLM landscape 
2 
LLM Pre-Training & 
Finetuning 
• LLM Pre-training 
• Pre-training Data  
• Scaling Laws  
• Domain Adaptation 
• Pretraining details of frontier models 
T1: CH 7, 8  
R1: CH 2,5 
 
Web references 
3 
LLM Finetuning and 
LLM Architecture 
• Types of Fine-tuning: FFT, SFT, IFT 
• Parameter Efficient Fine tuning (PEFT) 
: LoRA and QLoRA, Adapters 
• Classical 
Attention 
Mechanism 
& 
Transformer (Review) 
T1: CH 7, 10 
T2: CH-12 
R1: CH-7 
Research 
papers, 
Web references 
4 
LLM Architecture 
• Normalization: 
LayerNorm,  
RMSNorm, Norm placement 
• Positional Encoding Advances : RoPE 
• Advanced activations : GELU, Swish, 
Gated Linear Units (GLU) 
• Mixture of Experts (MoE) 
• Emerging Architectures 
T2: CH-3  
 Research 
papers, 
Web references 
5 
LLM Inference 
Fundamentals 
• Autoregressive Response generation 
• Decoding strategies and Sampling 
•  Greedy, Top-K, Top P, temperature 
• Two-phase inference process 
T1: CH 7, 8  
T2: CH-3 
R1: CH-5  
 Research 
papers, 
Web references 
6 
LLM Optimizations 
• KV-Caching 
• Inference Bottleneck  
• Speculative decoding  
• PagedAttention 
T1: CH 7, 8  
T2: CH-3 
R1: CH-5  
 Research 
papers, 
Web references 
7 
LLM Optimizations 
• FlashAttention 
• Efficient 
attention 
variants 
in 
transformer architecture: GQA, MQA, 
MLA 
• Model 
Compression 
Techniques: 
Quantization, Distillation 
T1: CH 7, 8  
T2: CH-3 
R1: CH-5  
 Research 
papers, 
Web references 
8 
 
Revision  
 
9 
Preference 
Alignment 
• Preference-Tuning 
• LLM Preference Data 
• Reward Models 
• Modelling Preferences - Bradley-Terry 
(BT) model  
• Reinforcement Learning from Human 
T1: CH 10 
T2: CH-12 
Research 
papers, 
Web references

## [Page 5]

Feedback (RLHF): PPO, Group Relative 
Policy Optimization (GRPO) 
• RL free techniques: Direct Preference 
Optimization (DPO) 
10 
Prompt Engineering  
and Reasoning 
• Prompt Components & Design 
• Prompting Paradigms: Zero-shot,  Few-
shot. In-Context Learning 
• Structured 
Reasoning 
: 
Chain-of-
Thought (CoT), ToT, Self consistency 
• Iterative Reasoning : ReACT, Self-
Reflection / Critique 
T2: CH-6,7 
Research 
papers, 
Web references 
11 
Prompt Engineering  
and Reasoning 
• Prompt Engineering as System Design : 
Prompt Chaining & Control Flow, 
Query Decomposition, Routing / Query 
Classification, Function-Calling 
• Structured Data Handling:    Handling 
Tables 
with 
LLMs, 
Structured 
Generation, Constrained Decoding 
• Test-Time Compute Scaling 
• Context Engineering 
T2: CH-6,7 
Research 
papers, 
Web references 
12 
Retrieval-Augmented 
Language Models  
 
• Limits of Long-Context Models: Lost in 
the Middle, Needle-in-a-Haystack 
• RAG Pipeline Overview and Context 
Compression 
• Self-Reflective RAG (Self-RAG) 
• Verification and Self-Correction: Chain-
of-Verification (CoVe) 
• Self-Correcting RAG in the Application 
Layer 
T1: CH 11 
T2: CH-8 
R2: CH-6 
Research 
papers, 
Web references 
13 
LLM as Agents 
 
• Two Mental Models of an Agent 
• Anatomy of an Agent : ReAct / Tool Call 
Loops 
• How LLMs become agents 
• Types of Agent Memory 
• Context wall : Problem and solutions 
• Efficient 
attention: 
Sub-Quadratic, 
Sparse and Hybrid architectures 
• Agentic application: Text-to-SQL agent 
T2: CH-7 
R3: CH-2,4 
Research 
papers, 
Web references 
14 
Evaluation 
• Model evaluation vs system evaluation 
• Model evaluation and scoring metrics 
• Benchmarks  
• Perplexity 
• Reference-based metrics 
• System evaluation 
• LLM-as-Judge 
• Evaluation in production 
T1: CH 7  
Research 
papers, 
Web references

## [Page 6]

15 
LLM Safety and 
Security  
• Attacks : Content Poisoning, Prompt 
Injection Attacks, Jailbreaking, RAG 
poisoning 
• Defences: Guardrails, Red teaming 
• LLM Safety: Hallucinations, Bias and 
Toxicity, Fairness 
Research 
papers, 
Web references 
16 
Advanced topics 
Advanced topics and revision 
Research 
papers, 
Web references 
 
Experiential Learning Components: 
Describe objective, outcome of Experiential Learning Component and the lab infrastructure needed 
(virtual, remote, open source etc...) number of lab exercises needed, etc. 
1. Lab work:8 
2. Project work: 0 
3. Case Study: 4 Webinars + Case studies on advanced topics  
4.      Simulation: 0 
5. Work Integrated Learning Assignment- 2 Assignments  
6. Design work/ Field work: 0 
Objective of Experiential Learning Component: 
Hands on sessions on implementation of  Large language models and its uses in Gen AI 
Scope of Experiential Learning Component: 
Programming language - Python 
Tools and libraries: Jupyter, ScikitLearn, OpenAI, Huggingface, Pytorch, Langchain etc 
Lab Infrastructure: 
Online/ Open source/Google Colab/Virtual Lab 
List of Experiments: 
 
 
Lab 
No 
Lab Objective 
Session 
Reference 
1 
Tokenization, data prep, pretraining loop and 
generation, Domain-adaptive continued pretraining 
M1, M2 
2 
PEFT using LoRA and QLoRA 
M2 
3 
Preference alignment 
M6 
4 
Decoding strategies and sampling - Top P, Top K, 
Temperature, Speculative 
M4, M5 
5 
Implement Prompt engineering techniques and prompt as a 
system design 
M7 
6 
Constrained decoding and test-time compute 
M7 
7 
Handling of structured data using LLM 
M7. M9 
8 
RAG pipeline 
M8 
9 
Build a ReACT-style agent 
M9 
10 
Evaluating LLM generated answers 
M10 
11 
Implement LLM safety Guard rails 
M11

## [Page 7]

Evaluation Scheme:  
Legend: EC = Evaluation Component; AN = After Noon Session; FN = Fore Noon Session 
Evaluation 
Component 
Name (Quiz, Lab, Project, 
Mid-term exam, End 
semester exam, etc.) 
Type (Open 
book, Closed 
book, 
Online, etc.) 
Weight 
Duration 
Day, Date, 
Session, Time 
EC – 1* 
Quiz (Optional) 
Online 
5 % 
1 week 
To be announced 
 
Lab Assignments 
Online 
30 % to 
35% 
10 days 
To be announced 
EC - 2 
Mid-Semester Test 
Closed Book 
30% 
2 hours  
To be announced 
EC - 3 
Comprehensive Exam 
Open Book 
35% 
2 ½ 
Hours 
To be announced 
EC1* (20% - 30%): Quiz (optional): 5-10 %, Lab Assignment/Assignment: 20% - 30% 
Syllabus for Mid-Semester Test (Closed Book): Topics in Contact session:  1 to 8 
Syllabus for Comprehensive Exam (Open Book): All topics  
Important Links and Information: 
eLearn Portal: https://elearn.bits-pilani.ac.in 
Students must visit the eLearn portal regularly and stay updated with the latest announcements and 
deadlines. 
Contact Sessions: Students should attend the online lectures as per the schedule provided on the eLearn 
portal. 
Evaluation Guidelines: 
1. EC-1 consists of either two Assignments or three Quizzes. Students will attempt them through 
the course pages on the eLearn portal. Announcements will be made on the portal in a timely 
manner. 
2. For Closed Book tests: No books or reference material of any kind will be permitted. 
3. For Open Book exams: “open book” means text/ reference books (publisher copy only) and 
does not include any other learning material. No other learning material will be permitted during 
the open book examinations. For Detailed Guidelines refer to the attached document.  
  EC3 Guidelines  
4. If a student is unable to appear for the Regular Test/Exam due to genuine exigencies, the student 
should follow the procedure to apply for the Make-Up Test/Exam, which will be made available 
on the eLearn portal. The Make-Up Test/Exam will be conducted only at selected exam centres 
on the dates to be announced later. 
It shall be the responsibility of the individual student to be regular in maintaining the self-study schedule 
as given in the course handout, attend the online lectures, and take all the prescribed evaluation 
components such as Assignments/Quizzes, Mid-Semester Tests and Comprehensive Exams according 
to the evaluation scheme provided in the handout. 
 
********************
