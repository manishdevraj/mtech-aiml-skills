---
subject: llm-for-genai
source_type: past_papers
original_file: "raw_sources/llm-for-genai/electives/Past Question Papers/LLM4GenAI - June 2026 - Midsem Regular Set 2.docx"
sha256: d1ce687769c132fe57dc04ded0a2d17a82b6bef203e3220acc6832f18b75d753
page_count: 1
---

# LLM4GenAI - June 2026 - Midsem Regular Set 2

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
Second Semester 2025-2026
Mid-Semester Test
(EC-2 Regular set 2)
Course No. 		: AIMLZG536
Course Title 		:  LARGE LANGUAGE MODELS FOR GENERATIVE AI
Nature of Exam 	: Closed Book
Weightage 		: 30%
Duration 		: 2 Hours
Date of Exam 		:  20-06-2026(FN)
Note to Students:
Please follow all the Instructions to Candidates given on the cover page of the answer book.
All parts of a question should be answered consecutively. Each answer should start from a fresh page.
Assumptions made if any, should be stated clearly at the beginning of your answer.
For each scenario below, choose the most appropriate Transformer architecture family (Encoder-only / Decoder-only / Encoder–Decoder), and name one representative model.
[5M]
(a) An e-commerce platform wants to classify millions of short product reviews into one of five fine-grained sentiment grades (1–5 stars).
(b) A developer-tools company is building an AI coding assistant that generates Python code completions inline as the user types in their IDE.
(c) A multilingual customer-support service needs to translate incoming German support queries into English so its US-based agents can respond.
(d) A legal-tech firm needs to extract named entities — party names, monetary amounts, dates, and clause types — from scanned commercial contracts.
(e) Explain the difference between bidirectional attention and causal (unidirectional) attention in 2-3 key points, and state which architecture family uses each and why.
A legal-tech company wants to specialise a base LLM for legal-document analysis. They start from Gemma 2 (9B) — already pretrained on general web data — and continue pre-training (CPT) on a mixture of 40B legal-domain tokens plus 10B general-domain tokens.  Answer the following questions.                                           [1.5+2+1.5=5M]
(a) Briefly define each in one line (D1 = the general-domain dataset used to pretrain Gemma 2; D2 = the new legal-domain corpus):
(i) Regular pre-training   (ii) Continued pre-training (CPT)   (iii) Retraining on the combined dataset D1 ∪ D2
(b) Explain two LR-based mitigation techniques in 1–2 lines, how it helps preserve the model's previously learned knowledge.
(c) Define self-supervised learning in the context of LLM pre-training, and give ONE reason why human labels are not required.
A SaaS provider wants to deploy a single pretrained LLM across 30 different downstream tasks for different enterprise clients. They cannot afford to store a separately fine-tuned full-model copy of the LLM for each task.
Answer the following questions.                                           [0.5 + 2 + 0.5 + 2=5M]
(a) Which fine-tuning approach should they choose?
(b) Explain why this approach is more suitable than full fine-tuning.
(c) Give one example of a method from this category.
(d) Explain the difference between supervised fine-tuning and continued pretraining.
Two-phase inference and the LLM inference bottleneck.
Answer the following questions                                              [3 + 3 = 6 M]
For EACH LLM inference phase, state:
(i) the KV cache state at the START of the phase (empty / partially built / fully built)
(ii) the number of sets of (K, V) vectors that need to be COMPUTED during the phase (given N input prompt tokens and M generated tokens)
(iii) the dominant performance characteristic — compute-bound or memory-bandwidth-bound — with a one-line reason
Consider a 13B-parameter LLM in FP16 precision, generating a 250-token response.
(i) State the total size of the model weights in GB and the number of weight-streaming passes during decode
(ii) Briefly explain how each of the following two techniques reduces the inference cost of this workload: Quantization (FP16 → INT4), GQA / MQA
A language model is asked to predict the next token after the prompt "The customer
walked into the cafe and ordered..." and outputs the following next-token probability
distribution:
coffee = 0.60,  tea = 0.20,  water = 0.08,  juice = 0.05,
soda = 0.03,    milk = 0.02,  cocoa = 0.015,  lemonade = 0.005
Answer the following questions                                    [1 + 1.5 + 1 + 1.5 = 5M]
Top-K with K = 1: which token is selected? State which standard decoding strategy this is equivalent to, and justify in one line.
Top-K with K = 2: list the retained tokens AND compute their renormalized probabilities.
Top-P (nucleus) with p = 0.95: list the retained tokens. Show the cumulative-probability calculation.
Pure random sampling from the FULL probability distribution suffers from a specific problem related to the long "tail" of the distribution. Briefly explain (1–2 lines): (i) what this problem is, and (ii) how Top-K sampling specifically addresses it.
Grouped-Query Attention (GQA) and Multi-head Latent Attention
(MLA) both target the SAME bottleneck in LLM inference.      [1+2+1=4M]
(a) Name the specific bottleneck they target.
(b) Briefly explain (one line each) HOW each method addresses this bottleneck.
(c) Name ONE example architecture that uses MLA.
***********
