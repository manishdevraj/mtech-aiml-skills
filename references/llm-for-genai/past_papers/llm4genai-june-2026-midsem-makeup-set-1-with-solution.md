---
subject: llm-for-genai
source_type: past_papers
original_file: "raw_sources/llm-for-genai/electives/Past Question Papers/LLM4GenAI - June 2026 - Midsem Makeup Set 1 with solution.docx"
sha256: 72600edc5bbc8dabf07d5f5718a25b0c9815760786e4b28cc383e949c31ee2f5
page_count: 1
---

# LLM4GenAI - June 2026 - Midsem Makeup Set 1 with solution

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
Second Semester 2025-2026
Mid-Semester Test
(EC-2 Makeup set 1)
Course No. 		: AIMLZG536
Course Title 		:  LARGE LANGUAGE MODELS FOR GENERATIVE AI
Nature of Exam 	: Closed Book
Weightage 		: 30%
Duration 		: 2 Hours
Date of Exam 		:  27-06-2026(FN)
Note to Students:
Please follow all the Instructions to Candidates given on the cover page of the answer book.
All parts of a question should be answered consecutively. Each answer should start from a fresh page.
Assumptions made if any, should be stated clearly at the beginning of your answer.
A pre-tokenized training corpus contains the following word-frequency pairs:
("low", 5),  ("lower", 2),  ("newest", 6),  ("widest", 3)
Starting from a uni-character vocabulary, perform Byte-Pair Encoding (BPE)  merges.
Answer the following questions.                                                 [1+2+2=5M]
Write the initial character-level vocabulary and the initial character-level tokenization of all four words (with frequencies).
List the adjacent character pairs along with their corpus-weighted frequencies and identify the most frequent pair. (Break any tie alphabetically by the merged token.)
(c) Perform the FIRST merge: show the updated vocabulary and updated tokenization.
Solution
Initial vocabulary (10 characters): { d, e, i, l, n, o, r, s, t, w }
Initial tokenization:
l  o  w                  → freq 5
l  o  w  e  r            → freq 2
n  e  w  e  s  t         → freq 6
w  i  d  e  s  t         → freq 3
Corpus-weighted pair counts:
(l,o)=7   (o,w)=7   (w,e)=8   (e,r)=2
(n,e)=6   (e,w)=6   (e,s)=9   (s,t)=9
(w,i)=3   (i,d)=3   (d,e)=3
Two pairs tie at 9: (e,s) and (s,t). Tie-break alphabetically on merged token: "es" < "st", so pick (e, s).
First merge: (e, s) → "es"
Updated vocabulary: { d, e, i, l, n, o, r, s, t, w, es }
Updated tokenization:
l  o  w                  → 5
l  o  w  e  r            → 2
n  e  w  es  t           → 6
w  i  d  es  t           → 3
Marking notes:
Accept either (e,s) or (s,t) for the first merge
Deduct 0.5 per missing/incorrect pair-frequency calculation in (b).
Deduct 0.5 if updated vocabulary does not include the new merged token.
You are preparing a 5 TB raw web crawl as the starting point for pre-training a 7B-parameter LLM.  Answer the following questions.                                          [3+1+1=5M]
Describe the following stages in the data preprocessing pipeline: De-duplication, Data Filtering / Selection, Data Packing.
Llama 3 used "Model-as-a-Judge" data curation to filter web-scale text before pretraining. Briefly explain what this means.
Explain data annealing
Solution
(a) De-duplication: detects and removes duplicated documents and intra-document repetitions by measuring word- and n-gram-level overlap. Removes low-quality text with repeated phrases and helps mitigate dataset contamination.
Data Filtering / Selection: uses heuristic rules and/or learned text-quality classifiers to keep only higher-quality content and discard spam, gibberish, boilerplate, and low-value text.
Data Packing: concatenates multiple shorter documents into single fixed-length training sequences (e.g., 4096 tokens) so GPU compute is not wasted on padding tokens — maximises throughput.
(b) "Model-as-a-Judge" curation uses trained classifier models (rather than only heuristic rules) to score each document's quality and filter low-quality text at web scale.
(c ) Data Annealing : Practice of training a model on a small, ultra-high-quality subset of data during the final stages of its pre-training, usually while simultaneously decaying the learning rate to near zero.
A developer has a pretrained model that must be adapted to a new domain with minimal memory usage. They consider LoRA and QLoRA.                                   Answer the following questions.                                          [2+1+1+1=5M]
(a) Explain how LoRA modifies the weight update process.
(b) What additional idea does QLoRA introduce?
(c) Name two memory-saving techniques used in QLoRA.
(d) What are adapters in fine-tuning?
Solution:
LoRA keeps the original pretrained weight matrix frozen and learns a low-rank decomposition of the weight update. Instead of training a full large matrix , LoRA represents it as two smaller matrices, typically  and , such that . This greatly reduces the number of trainable parameters.
QLoRA applies LoRA to a quantized base model. The base model is loaded in low precision, usually 4-bit, while the LoRA adapters remain trainable in higher precision such as BF16 or FP16.
Two valid memory-saving techniques are NF4 quantization and double quantization. Another valid one is paged optimizers.
Adapters are lightweight trainable modules inserted into a pretrained transformer. The original backbone remains frozen, and only the adapter parameters are optimized.
A naive serving system reserves a CONTIGUOUS KV cache region for each incoming request, sized for the maximum possible sequence length of 2,048 tokens.
Answer the following questions                                                       [1+1.5+1.5+2=6M]
An incoming chatbot greeting actually uses only 200 of its 2,048-token allocation. Name the type of memory waste this produces and define it in one line.
Three completed requests free memory gaps of 600, 400, and 300 tokens at scattered locations (1,300 tokens free in aggregate). A new request arrives needing 1000 contiguous tokens. Can it be admitted? Identify the type of fragmentation occurring and justify the answer.
Describe how PagedAttention solves these problems. Your answer must mention (i) the block-based storage scheme and (ii) the data structure that maps logical token positions to physical KV blocks.
(d) Explain in 2–3 lines WHY the decode phase is memory-bandwidth-bound rather than compute-bound. Refer to what is being moved from VRAM and what the GPU compute units do during this time.
Solution
Internal fragmentation — memory reserved for a request but not actually used. Here, 1,848 of the 2,048 reserved tokens are wasted on a request that only needed 200 tokens.
No — the new request CANNOT be admitted, even though 1,300 tokens are free in aggregate. No single CONTIGUOUS gap is large enough (the largest is 600 tokens, which is far less than the 1000 required). This is external fragmentation — free memory exists but is scattered into non-contiguous gaps that are individually too small to satisfy a large allocation.
PagedAttention solution:
(i) Stores the KV cache as fixed-size non-contiguous blocks drawn from a shared GPU memory pool, instead of one large contiguous region per request. Allocation at fine block granularity drastically reduces internal fragmentation; because blocks need not be contiguous, external fragmentation is essentially eliminated.
(ii) A per-request block table maps logical token positions to physical KV blocks. The model gathers all needed KV blocks during decoding so attention still works over the full context
During decode, to produce each new token the GPU must move billions of model parameters from VRAM into its compute units. The arithmetic itself (matmul) is fast and finishes quickly; the GPU compute units then sit underutilised while waiting for the next batch of weights to arrive. Inference is dominated by data movement (memory bandwidth), not by arithmetic — which is why the bottleneck is memory-bandwidth, not compute.
The temperature hyperparameter T modifies the logit distribution before softmax.
Answer the following questions                                        [1.5+0.5+2+1=5M]
State the qualitative effect on the output distribution of: (i) T = 1, (ii) T > 1,
(iii) T < 1.
Which standard decoding strategy is approached as T → 0 (very low temperature)? Justify in one line.
An LLM produces two candidate tokens with the following logits at T = 1:
"gold"  = 2.5, "magic" = −1.1. These correspond to probabilities 0.40 and 0.03 respectively. Apply temperature T = 1.5:
compute the temperature-scaled logits
state which token's probability INCREASES and which DECREASES under this rescaling, and why.
What general principle about the role of temperature in production LLM APIs does this illustrate?
Solution
Qualitative effects:
(i) T = 1: the original distribution is unchanged.
(ii) T > 1: the distribution becomes flatter — probability mass shifts away from the top token towards less-probable tokens; output becomes more random and creative (possibly less coherent).
(iii) T < 1: the distribution becomes sharper — probability concentrates on the top token(s); output is more deterministic and focused.
As T → 0, the distribution becomes maximally sharp and the top-probability token dominates → equivalent to greedy decoding (the token with the highest logit always wins, with probability approaching 1).
(i) Scaled logits at T = 1.5:
gold: 2.5 / 1.5 = 1.67
magic: −1.1 / 1.5 = −0.73
(ii) P(gold) DECREASES and P(magic) INCREASES.
T > 1 shrinks the gaps between logits → flatter probabilities → more random / creative outputs. Dividing all logits by T > 1 reduces the absolute gaps between them; softmax over closer logits is flatter, so the dominant token loses mass and the rare token gains mass.
Temperature is the universal dial used in production LLM APIs to control creativity — small temperature changes can substantially boost the chance of unusual / rare tokens being sampled, which is precisely what makes outputs feel more creative or diverse.
Briefly explain the key idea behind Rotary Positional Embeddings (RoPE)  and state
Any two reason why modern open-weight LLMs prefer it over learned absolute
positional embeddings. Note: Math is not required.                   [ 2+2=4M]
Solution:
Key idea: Instead of adding a separate "I am at position k" vector to each input embedding, RoPE rotates the query and key vectors by position-dependent angles (using sine/cosine terms). The relative distance between two tokens gets encoded directly into the Q·K dot product used by attention — pairs of tokens implicitly say "we are k tokens apart" rather than declaring their absolute position.
Reasons (any two fetches marks):
Better long-context behavior — easier to extend or adapt to context windows longer than those seen at training time.
Cleaner integration with attention — position information is placed exactly where it matters (the query-key interaction), not added at the input.
Naturally relative — most linguistic dependencies (adjective-noun, pronoun-antecedent, verb-subject) are inherently relative, not tied to absolute positions.
***********
