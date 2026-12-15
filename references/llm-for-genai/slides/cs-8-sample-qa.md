---
source: CS 8 Sample QA.pptx
course: llm-for-genai
kind: slides
module: unspecified
total_slides: 23
ingested_at: 2026-12-15
---

# CS 8 Sample QA

<!-- slide:1 -->
## Slide 1: LLM for Gen AI

Dr. Monali Mavani

<!-- slide:2 -->
## Slide 2

LLM for Gen AI
The content for these slides has been obtained from books and various other source on the Internet
I here by acknowledge all the contributors for their material and inputs.
I have provided source information wherever necessary
I have added and modified the content to suit the requirements of the course
Disclaimer and Acknowledgement

<!-- slide:3 -->
## Slide 3: Language Model Head

Source: Jurafsky & Martin, Speech and Language Processing 2026

<!-- slide:4 -->
## Slide 4: Weight Tying

Weight tying is a nice way to reduce the total number of parameters, but it almost always results in worse training performance as evidenced by higher training and validation losses. Sebastian Raschka
Source: Jurafsky & Martin, Speech and Language Processing 2026

<!-- slide:5 -->
## Slide 5

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:6 -->
## Slide 6: Question 1 Language Modeling Head, Embeddings & Weight Tying…1/4

Consider an LLM with vocabulary size |V| = 50,000 and model dimension d = 4,096. The model uses weight tying between its input embedding matrix and its output (LM head) projection.
(a) State the shape of the embedding matrix E and the unembedding matrix ET
  - Ans :
  - Embedding matrix: E ∈ ℝ(|V| × d) = [50,000 × 4,096]
  - Unembedding matrix: ET ∈ ℝ(d × |V|) = [4,096 × 50,000]
(b) Given a one-hot input vector of shape [1 × |V|] for a single token, describe the operation and the resulting shape that produces its token embedding.
Ans :
Operation: one-hot vector × E.
Shapes: [1 × |V|] × [|V| × d] = [1 × d] i.e. [1 × 4,096].
Interpretation: This effectively selects the row of E corresponding to the token ID, yielding the d-dimensional token embedding.

<!-- slide:7 -->
## Slide 7

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:8 -->
## Slide 8: Question 1 Language Modeling Head, Embeddings & Weight Tying…2/4

(c) After the final transformer block (L), the hidden state at position N is h(NL) of shape [1 × d]. Describe the operation that produces the logit vector u, give the shape of u, and name the function that converts u into probabilities y over the vocabulary.
Ans :
Operation: u = h(NL) · ET
Shapes: [1 × d] × [d × |V|] = [1 × |V|] ⇒ u is a logit vector of size 50,000.
Function applied: Softmax over u converts logits into probabilities y over the vocabulary, where
yi = exp(ui) / Σexp(uj)

<!-- slide:9 -->
## Slide 9: Question 1 Language Modeling Head, Embeddings & Weight Tying…3/4

(d) Define weight tying and state ONE practical benefit it provides.
Ans :
Weight tying: the input embedding matrix E and the output (unembedding / LM head) projection share the SAME parameters — the output projection is ET (the transpose of E).
Benefit :
  - Reduces parameter count by |V| × d (≈ 205 M for the values given) — a substantial memory and storage saving.
  - Same semantic space is used for both reading and writing tokens, which typically improves generalization.
  - Faster training/convergence because both directions of the mapping are optimized jointly via shared weights.

<!-- slide:10 -->
## Slide 10: Question 1 Language Modeling Head, Embeddings & Weight Tying…4/4

(e) During inference (generation), which position's logits are used to produce the next token, and why?
ANS:
The logits at the last position (position N) are used to generate the next token.
Reason: Due to causal (left-to-right) masking in a decoder-only LLM, the hidden state at position N has already integrated all preceding tokens and therefore carries the conditional distribution P(next token | all previous tokens).

<!-- slide:11 -->
## Slide 11: Question2 Multi-Head Attention — Shape Calculations…1/2

A transformer-based LLM is configured with input sequence length N = 6, model dimension d = 768, and number of attention heads h = 12. Assume the standard equal-split scheme used in the original Transformer (Vaswani et al., 2017).
Compute the per-head dimensions dk and dv
Ans: dk = dv = d / h = 768 / 12 = 64
(b) State the shapes of the per-head projection matrices WQi, WKi, Wvi
Ans: Each of WQi, WKi, Wvi has shape [d × dk] = [768 × 64]. (Wvi also be written as [d × dv], same value here.)
(c) State the shapes of Q, K, V for a single head after projection.
Ans: Input X has shape [N × d] = [6 × 768].
After per-head projection: Q, K, V each have shape [N × dk] = [6 × 64].

<!-- slide:12 -->
## Slide 12: Question 2: Multi-Head Attention — Shape Calculations…2/2

(d) State the shape of the concatenated output of all heads and the shape of the output projection WO
Ans: Each head outputs [N × dv] = [6 × 64].
Concatenated output of 12 heads = [N × (h·dv)] = [6 × 768].
WO has shape [(h·dv) × d] = [768 × 768].
(e) State the final shape of the multi-head attention output A and explain in 1–2 lines why per-head dimension reduction keeps total compute similar to single-head full-dimensional attention.
Ans: Final output A has shape [N × d] = [6 × 768].
Explanation: Each head operates on a d/h-dimensional subspace. Per-head attention cost is O(N²·dk) and there are h heads, giving h·N²·(d/h) = N²·d — equivalent to single-head full-dimensional attention. Reduced per-head dimension keeps total FLOPs comparable while allowing multiple representation subspaces.

<!-- slide:13 -->
## Slide 13

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:14 -->
## Slide 14: Question 3: Kaplan vs Chinchilla scaling law…1/2

A research team is planning to train a Transformer language model and wants to choose between the Kaplan (2020) and Chinchilla (2022) scaling-law recipes.
State the key empirical conclusion of Kaplan et al. (2020) regarding how compute should be allocated between MODEL SIZE and DATA SIZE when the compute budget is increased 10×.
Ans:
Kaplan: with a 10× compute increase, prioritize model size over data — increase model size by ~5× and data size by ~2×. This led to very large models trained on relatively small datasets (e.g., GPT-3, 175B parameters on ~300B tokens).
(b) State Chinchilla's (Hoffmann et al., 2022) revised recommendation for the same 10× compute increase, and what it claimed about then-existing large models.
Ans:
Chinchilla: with a 10× compute increase, scale model and data at the SAME rate — both by ~3.1× (since 3.1 × 3.1 ≈ 10). Existing large models were shown to be undertrained; smaller models trained on more data could outperform them.
(c) Apply Chinchilla's rule-of-thumb (20 tokens per parameter) to compute the compute-optimal number of training tokens for an 8B-parameter model.
Ans:
Compute-optimal tokens = 8B × 20 = 160 billion tokens (160B).

<!-- slide:15 -->
## Slide 15: Question 3: Kaplan vs Chinchilla scaling law…2/2

(d) Llama 3 (8B) was trained on 15 trillion (15T) tokens. Compute the ratio of Llama-3 training tokens to Chinchilla's compute-optimal number, and briefly justify (1 line) why modern practice deliberately over-trains relative to Chinchilla.
Ans:
Ratio = 15T / 160B = 15,000B / 160B = ≈ 93.75× the Chinchilla-optimal number. Modern practice deliberately over-trains because a smaller model trained for longer is cheaper to serve at inference (lower memory, faster latency), so trading extra training compute for inference savings is worthwhile when the model will be deployed at scale.
(e) Briefly state (1–2 lines) what the modern view of scaling laws says about test-time (inference-time) compute.
Ans:
The modern view extends scaling laws to include test-time compute: accuracy can also improve by spending more compute at INFERENCE (chain-of-thought reasoning, multi-sample sampling, sear). Today's scaling laws involve both pretraining scale and test-time compute.

<!-- slide:16 -->
## Slide 16: Question 4: Prefill vs Decode phase

The PREFILL phase is compute-bound while the DECODE phase is memory-bandwidth-bound — even on the same model and same GPU. In 2–3 lines, explain WHY this difference exists. Refer specifically to:
how many tokens are processed per forward pass in each phase, and
the resulting ratio of arithmetic to weight-streaming.
Ans:
Prefill processes the entire input prompt (many tokens) in a single forward pass via parallel matmul. The model weights are streamed from VRAM once, but the arithmetic done with those weights scales with the number of tokens — so compute is high relative to weight-movement, and the bottleneck is arithmetic (compute-bound).
Decode processes only ONE new token per forward pass, yet the SAME full model weights must still be streamed from VRAM at each step. The arithmetic for a single token finishes quickly and the GPU compute units sit idle waiting for the next weight stream → data movement (memory bandwidth) dominates, hence memory-bandwidth-bound

<!-- slide:17 -->
## Slide 17: Question 5: Internal & External Memory Fragmentation

A multi-tenant LLM inference gateway uses a traditional static allocation policy where every incoming request is pre-allocated a contiguous chunk of GPU memory scaled to fit the system's maximum allowed context length (e.g., 4,096 tokens). The gateway experiences frequent Out-of-Memory (OOM) rejections, despite logs indicating that total aggregate free GPU memory should be sufficient.
Explain the two types of memory fragmentation that occur under this static scheme and explain how they degrade throughput.
Ans:
Internal Fragmentation: This occurs within a single pre-allocated memory chunk. The gateway pre-allocates a contiguous block sized for the maximum context length (4,096 tokens) regardless of actual usage. If a request only requires 500 tokens, the memory for the remaining 3,596 tokens sits idle, reserved, and completely unusable by any other tenant.
External Fragmentation: This occurs across the global GPU memory pool over time. As requests of varying lengths complete at different times, they leave behind small, scattered pockets of free memory. Even if the total aggregate of these free slots is technically large enough to support a new incoming request, the request will be rejected with an Out-of-Memory (OOM) error because the system cannot find a single contiguous block of memory to fit the maximum context length constraint.

<!-- slide:18 -->
## Slide 18: Question 6: Top-K vs Top-p…1/2

Construct (or describe) a distribution where Top-K and Top-p would DIVERGE, and explain which one is more restrictive in that case.
Ans: suppose the top token has probability 0.85 and the next two have 0.08 and 0.04. Then:
  - Top-K = 3 retains 3 tokens (0.85, 0.08, 0.04) — i.e. including some low-probability ones.
  - Top-P = 0.80 retains just 1 token (0.85 alone already exceeds 0.80).
  - In a sharply peaked distribution, Top-P is more restrictive than Top-K = 3. Conversely, in a very flat distribution where no small set reaches 0.80, Top-P would keep MANY tokens while Top-K = 3 still retains only 3 — there, Top-K is more restrictive.

<!-- slide:19 -->
## Slide 19

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:20 -->
## Slide 20: Question 7: Autoregressive inference loop, stop criteria, and chat templates…1/2

Briefly describe the FOUR steps the for the autoregressive inference loop that an LLM follows to generate a response.
Ans: Four steps of the autoregressive inference loop:
  - Step 1 — Input Tokens: the prompt is tokenized (with chat-template formatting applied) and loaded into the context window — these tokens are the model's only input.
  - Step 2 — Compute Probabilities: the model performs a forward pass and produces a next-token probability distribution over the entire vocabulary.
  - Step 3 — Select Token: a decoding strategy (greedy, Top-K, Top-P, etc.) picks ONE token from that distribution and appends it to the context window.
  - Step 4 — Stop or Continue?: check stop conditions; if none met, loop back to Step 2 and predict the next token, otherwise emit the generated text and stop.

<!-- slide:21 -->
## Slide 21: Question 7: Autoregressive inference loop, stop criteria, and chat templates…2/2

(b) The "Stop or Continue?" Name THREE possible stopping criteria.
Ans: Three stop criteria:
  - Stop token emitted — the selected token equals the model's end-of-turn token (e.g., <|im_end|>).
  - Max new tokens reached — the number of tokens GENERATED in this response has reached the user-specified max_new_tokens limit.
  - Max context reached — the TOTAL context size (prompt + generated tokens) has reached the model's context-window limit.
(c) An LLM has a model context window of 4,096 tokens. The current state is: input prompt = 2,400 tokens; user-supplied max_new_tokens = 1,800. Compute the maximum number of tokens this generation can produce, given BOTH limits, and state which limit is binding.
Ans: Both limits apply; the binding one is the smaller:
  - max_new_tokens limit: 1,800 tokens.
  - context-window limit on new tokens: 4,096 − 2,400 = 1,696 tokens.
  - Maximum generated tokens = min(1,800, 1,696) = 1,696 tokens.
  - The context-window limit is binding.

<!-- slide:22 -->
## Slide 22: Question 8: Advanced Activation Functions

Why do modern LLMs use advanced activation functions such as GELU or SwiGLU instead of simple ReLU?
Ans:
Feed-forward layer in a Transformer usually applies a nonlinear transformation:
FFN(x) = w2 g(w1 x), Here, g is the activation function.
ReLU is simple: ReLU(x) = max(0, x)
But modern LLMs often use smoother and gated activations such as
GELU or SwiGLU.
A gated activation can be understood as: SwiGLU(x) = Swish(Wa x) ⊙ Wb x
This means the model does not merely pass information forward. It also learns how much information should pass.
Intuition: ReLU is like an on/off switch. SwiGLU is like a smart valve that controls the strength of the signal.
In conclusion, Advanced activations improve nonlinear representation capacity, gradient smoothness, and information gating

<!-- slide:23 -->
## Slide 23

Also, refer to the questions given in various session slides
and python notebooks (If any)
