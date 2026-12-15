---
subject: llm-for-genai
source_type: past_papers
original_file: "raw_sources/llm-for-genai/electives/Past Question Papers/LLM4GenAI - June 2026 - Midsem Regular Set 1 with solution.docx"
sha256: ae04bb959ec7d6d389addafbb1a583f2cce3af834413780e7beabf9979e17a2a
page_count: 1
---

# LLM4GenAI - June 2026 - Midsem Regular Set 1 with solution

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
Second Semester 2025-2026
Mid-Semester Test
(EC-2 Regular Set 1)
Course No. 		: AIMLZG536
Course Title 		:  LARGE LANGUAGE MODELS FOR GENERATIVE AI
Nature of Exam 	: Closed Book
Weightage 		: 30%
Duration 		: 2 Hours
Date of Exam 		:  20-06-2026 (FN)
Note to Students:
Please follow all the Instructions to Candidates given on the cover page of the answer book.
All parts of a question should be answered consecutively. Each answer should start from a fresh page.
Assumptions made if any, should be stated clearly at the beginning of your answer.
For each scenario below, choose the most appropriate Transformer architecture family (Encoder-only / Decoder-only / Encoder–Decoder), name one representative model.
[5M]
(a) A bank wants to classify customer support tickets into 12 fine-grained sentiment categories from short complaint texts.
(b) A startup is building a creative product that generates multi-paragraph fiction in response to user prompts.
(c) A translation service needs to translate technical user manuals from English to German.
(d) A healthcare research team needs Named Entity Recognition (NER) on biomedical abstracts to extract drug names, diseases, and dosages.
(e)Explain training objectives MLM and CLM used by encoder-only and decoder-only models respectively in 2-3 key points.
Solution
Encoder-only  (e.g., BERT / RoBERTa), Any encoder only model example will fetch marks
Decoder-only  (e.g., GPT / LLaMA), Any Decoder only model example will fetch marks
Encoder–Decoder  (e.g., T5 / BART), Any encoder-decoder model example will fetch marks
Encoder-only  (e.g., BERT / RoBERTa), Any encoder only model example will fetch marks
MLM (Masked Language Modeling): randomly mask a subset of input tokens and train the model to predict them using BOTH left and right context. Encourages deep bidirectional understanding
CLM (Causal Language Modeling): predict the next token given only the LEFT context, by minimizing cross-entropy of next-token predictions across the sequence. Encourages autoregressive generation
A financial-AI startup wants to build a domain-specialised LLM. They consider two routes: (i) train an 8B model from scratch on 52B financial tokens, or (ii) start from Meta's pretrained Llama 3 (8B) and continue pre-training (CPT) on a mixture of 52B financial tokens plus 18B general-domain tokens  They pick route (ii).
[1.5+2+1.5=5M]
Define "Continued Pre-training (CPT)" and contrast it with "retraining from scratch on the combined dataset D1 ∪ D2". State ONE practical advantage CPT
Why to add 18B general-domain tokens to its 52B financial corpus? explain a specific failure mode it mitigates?
Apart from data mixing / replay, list THREE OTHER techniques to mitigate catastrophic forgetting during CPT. Give a one-line description for each.
Solution
(a) CPT: take a model already pretrained on dataset D1 and further pretrain it on a new dataset D2 — the weights are initialized from the existing pretrained checkpoint, not random.  Retraining from scratch on D1 ∪ D2: initialize a fresh model with random weights and train on the union of both datasets together.
Advantage of CPT: far cheaper — leverages all the compute already invested in the base model; faster turnaround.
(b) The 18B general tokens are interleaved with the 52B financial tokens to give a roughly 75:25 financial : general split (52 : 18 ≈ 74 : 26). By continuing to expose the model to general-domain text during CPT, it preserves the general capabilities inherited from Llama 3.
The specific failure mode mitigated is catastrophic forgetting — the tendency of neural networks to overwrite previously learned (general-domain) capabilities when fine-tuned heavily on a new (finance) distribution.
(c) Any THREE of the following
Lower learning rate — small weight updates preserve old knowledge; large weights critical to old tasks change less per step.
LR warmup — a gradual ramp-up of the learning rate at the start of CPT prevents aggressive early overwriting of pretrained weights.
EWC (Elastic Weight Consolidation) — selectively slows learning on weights identified as critical to old tasks by adding a quadratic penalty term to the loss.
LoRA / PEFT — fine-tune only small adapter weights, keeping the base model weights frozen, so original knowledge is preserved exactly.
A team wants to adapt a pretrained LLM for medical question answering using
only a small GPU budget. They cannot afford to update all parameters.
Answer the following questions.                                          [0.5 + 2 + 0.5 + 2=5M]
Which fine-tuning approach should they choose?
Explain why this approach is more suitable than full fine-tuning.
Give one example of a method from this category.
Team decides to train a model using the original language-modeling objective
instead of labeled instruction-response data. What is this training approach called? Why is it different from instruction fine-tuning?
Solution:
(a) They should choose Parameter-Efficient Fine-Tuning (PEFT).
(b) PEFT updates only a small subset of parameters instead of the entire model. This reduces memory use, lowers training cost, and makes fine-tuning feasible on limited hardware. Full fine-tuning updates all weights, so it is much more expensive and usually harder to deploy separately for each task because the resulting model is still as large as the original pretrained model.
(c) One example is LoRA. Other valid examples include prompt tuning, prefix tuning, or adapters.
(d) Continued pretraining(CPT) :  It uses unlabeled text and the original language-modeling objective. It helps the model adapt to a new domain by learning domain vocabulary and patterns.
Instruction fine-tuning, by contrast, uses instruction-response examples and aims to make the model follow user commands. So continued pretraining improves domain adaptation, while instruction tuning improves interaction behavior.
Two-phase inference and the LLM inference bottleneck.
Answer the following questions                                                     [3 + 3= 6 M]
Name the TWO phases of LLM inference and, for each, state: (i) what computation happens, (ii) whether it is compute-bound or memory-bandwidth-bound, and (iii) whether it is parallelizable across tokens or serial.
Consider a 70B-parameter model with FP32 precision, generating a 500-token response. State the number of times the model weights are streamed through compute, and connect this to why quantization, KV caching, and speculative decoding all exist as inference-optimization techniques.
Solution
(a) Two phases:
Prefill: (i) the entire input prompt is processed at once (matmul over all prompt tokens in parallel); (ii) compute-bound; (iii) parallelizable across tokens.
Decode: (i) one new token is generated per step, using the attention keys & values of all previous tokens; (ii) memory-bandwidth-bound; (iii) serial per request — each token depends on the previous one.
(b) The weights are streamed 500 times — once per generated token. A 70B FP32 model is  ~280 GB; streaming 280 GB through compute 500 times explains why inference is expensive.
Quantization attacks this by making weights smaller (less to transfer per pass);
KV caching attacks it by reusing previously computed K, V tensors so they don't need to be recomputed;
speculative decoding attacks it by verifying multiple drafted tokens per target forward pass, reducing the number of expensive weight-streaming passes.
A language model is asked to predict the next token after the prompt "The hero opened
the chest and found..." and outputs the following next-token probability distribution:
gold = 0.40,   a = 0.25,   treasure = 0.15,   an = 0.10,
nothing = 0.05,  magic = 0.03,  his = 0.015, dragon = 0.005
Answer the following questions                                                  [0.5+1.5+1+2=5M]
(a) Greedy decoding: which token is selected? Justify in one line.
(b) Top-K with K = 3: list the retained tokens AND compute their renormalized probabilities.
(c) Top-P (nucleus) with p = 0.90: list the retained tokens. Show the cumulative-probability calculation.
(d) Briefly explain (1–2 lines), why it adapts to the distribution's shape better than
Top-K.
Solution
Greedy picks the single most-probable token: "gold" (0.40). Selection is deterministic — no randomness; the highest-probability token always wins.
(b) Top-K = 3:
Retained tokens (top 3 by probability): gold (0.40), a (0.25), treasure (0.15).
Sum to renormalize: 0.40 + 0.25 + 0.15 = 0.80.
Renormalized probabilities: gold = 0.40/0.80 = 0.500,  a = 0.25/0.80 = 0.3125,  treasure = 0.15/0.80 = 0.1875.
(c) Top-P = 0.90: keep the smallest set of tokens whose cumulative probability ≥ 0.90.
Retained: gold, a, treasure, an : ( 0.40 + 0.25 + 0.15 +0.10 = 0.90)
(d) Top-P adapts to the SHAPE of the distribution using a single threshold. When the
distribution is SHARP (one token dominates, e.g., probability 0.85), Top-P will keep
just one token (decisive). When the distribution is FLAT (many tokens with similar
probabilities), Top-P will keep many tokens (creative).
Top-K always keeps exactly K tokens regardless of shape — so it can either over-
restrict a naturally diverse distribution or include unwanted low-probability tokens
from a naturally sharp one.
FlashAttention                                                                                         [2+2=4M]
What is the main bottleneck in standard softmax attention that FlashAttention is designed to solve? Briefly explain (1–2 lines).
State whether FlashAttention is an EXACT or APPROXIMATE method, and whether it primarily reduces FLOPs or memory access.
Solution
The bottleneck is the memory traffic between HBM (slow VRAM) and SRAM (fast on-chip memory). Standard attention computes the full N×N score matrix S and attention weight matrix A and writes both to VRAM, then re-loads them — these matrices are huge (size N²) and the back-and-forth wastes memory bandwidth. FlashAttention solves this by tiling the computation and never materialising the full N×N matrix in HBM — it fuses the operations in fast SRAM using running softmax statistics.
FlashAttention is EXACT — its output is mathematically identical to standard attention, no approximation. It primarily reduces memory access (IO traffic between HBM/VRAM and SRAM), NOT FLOPs — the total floating-point operations remain the same as standard attention.
***********
