---
source: Session-6-Embeddings-Vector-Databases-Retrieval-V2.pdf
course: conversational-ai
kind: slides
module: unspecified
total_slides: 39
ingested_at: 2026-12-15
---

# Session-6-Embeddings-Vector-Databases-Retrieval-V2

<!-- slide:1 -->
## Slide 1: BITSPilani

Conversational AI
AIMLCZG521 · Session 6: Embeddings, Vector
Databases & Retrieval
Dr Bharathi R
Adjunct Professor, CSIS, WILP, BITS Pilani

<!-- slide:2 -->
## Slide 2: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Disclaimer & Acknowledgement
D I S C L A I M E R
These materials were prepared by the instructor for educational use in this course. For authoritative detail,
consult the original publications.
Content is adapted from openly accessible publications and resources, with due acknowledgement to their
authors and the wider academic community.
A C K N O W L E D G E M E N T

<!-- slide:3 -->
## Slide 3: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Outline
The story: AcmeBot, the company help-desk assistant
Priya, a new employee, asks: “How do I reset my VPN token after error ERR-4521?” The answer is buried in 10
million documents. How does AcmeBot find it in milliseconds?
Chapter 1 · Understanding meaning — Embeddings: encoder models, the BERT embedding pipeline,
contrastive training, 2026 embedding models
Chapter 2 · Finding neighbours fast — Semantic search & vector indexing: similarity metrics; ANN indexes
(HNSW, IVF, PQ)
Chapter 3 · Catching exact words — Sparse & hybrid retrieval: TF-IDF, BM25, Reciprocal Rank Fusion (RRF)
Chapter 4 · Putting it to work — Enterprise knowledge access: vector databases; an end-to-end retrieval
pipeline for RAG
Readings (Module 2): T1: Jurafsky & Martin, IR chapters  ·  Ref: Siddiqui & Tiwary, IR chapters  ·  R2: Karpukhin et al. (2020),
Dense Passage Retrieval

<!-- slide:4 -->
## Slide 4: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Learning Objectives
✓
Explain how encoder models produce contextual embeddings (self-attention, pooling) and how contrastive
training shapes them
✓
Compute and compare cosine, L2 and dot-product similarity, and select an ANN index (HNSW, IVF, PQ) for a
given scale, memory and recall target
✓
Build and evaluate sparse (BM25) and hybrid (RRF) retrieval, and design an enterprise retrieval pipeline

<!-- slide:5 -->
## Slide 5: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

What Are Encoder Models?
Chapter 1 · Understanding meaning: how encoders read text
Core capability: encoders attend to the entire input at once (bidirectional context). Ideal for:
•
Semantic representation (meaning)
•
Classification (sentiment, intent)
•
Embeddings for similarity search
BERT (2018)
Training: Masked Language Modeling (MLM)
"The [MASK] brown fox [MASK] over the lazy dog"
→ Predict: "quick", "jumps"
Key insight: ~15% of tokens are masked and
predicted from both sides; not built for left-to-right
generation.
GPT (2018)
Training: Autoregressive (Causal LM)
"<s> A B C D" → Predict each token auto-
regressively
Key insight: each token is predicted from left
context only, so the model can generate text.
Ref: Devlin et al., 2019;
Radford et al., 2018

<!-- slide:6 -->
## Slide 6: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Why Encoders for Embeddings?
Bidirectional self-attention: every word sees context on BOTH sides.
Contextual embedding: a word’s vector changes with the sentence it appears in.
Result: polysemy is resolved — “bank” in “river bank” ≠ “bank” in “bank account”.
Context changes meaning
Sentence
Word
Bidirectional view
Resulting “bank” embedding
“river bank”
bank
Sees “river” (left) and words to the right
Moves toward “water”, “shore”
“bank account”
bank
Sees “account” (right) and words to the left
Moves toward “money”, “deposit”
Ref: Devlin et al., 2019; T1
(J&M)

<!-- slide:7 -->
## Slide 7: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Step 1 — Tokenization
BERT lower-cases the text (uncased model) and wraps it with special tokens:
[CLS]
ID: 101
special
machine
ID: 3698
word
learning
ID: 4083
word
is
ID: 2003
word
fascinating
ID: 17160
word
[SEP]
ID: 102
special
Token IDs:  [101,  3698,  4083,  2003,  17160,  102]   — 6 tokens (bert-base-uncased vocabulary)
Why [CLS] and [SEP]?
[CLS] (classification token) — position 0; its final vector serves as a sentence summary (after fine-tuning).
[SEP] (separator) — marks the end of a segment, or separates a sentence pair.
BERT Embedding Pipeline
Ref: Devlin et al., 2019

<!-- slide:8 -->
## Slide 8: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

BERT Embedding Pipeline
Step 2 — Token Embeddings
Each token ID indexes a learned 30,522 × 768 embedding table — one fixed vector per token.
Embedding
Lookup Table
30,522 × 768
101   →
3698  →
4083  →
2003  →
17160 →
102   →
[CLS]  [0.21, 0.20, -0.18 …]  … ×768
machine  [0.23, -0.15, 0.89 …]  … ×768
learning  [0.51,  0.34, -0.12 …]  … ×768
is  [0.10,  0.05,  0.22 …]  … ×768
fascinating  [0.78, -0.22,  0.61 …]  … ×768
[SEP]  [0.08,  0.11, -0.09 …]  … ×768
Key point: these are STATIC vectors (values illustrative): the same token always maps to the same row. No context yet.
Ref: Devlin et al., 2019

<!-- slide:9 -->
## Slide 9: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Step 3 — Positional Embeddings Added
BERT Embedding Pipeline
A learned 768-d position vector is added element-wise to each token embedding.
input_embedding  =  token_emb  +  pos_emb  (+ segment_emb)
Token
token embedding
pos embedding
input embedding
[CLS]
pos 0
[0.21, 0.20…]
+
[0.01, 0.02…]
=
[0.22, 0.22…]
machine
pos 1
[0.23,-0.15…]
+
[0.02, 0.03…]
=
[0.25,-0.12…]
learning
pos 2
[0.51, 0.34…]
+
[0.03, 0.01…]
=
[0.54, 0.35…]
is
pos 3
[0.10, 0.05…]
+
[0.01, 0.04…]
=
[0.11, 0.09…]
fascinating
pos 4
[0.78,-0.22…]
+
[0.02,-0.01…]
=
[0.80,-0.23…]
[SEP]
pos 5
[0.08, 0.11…]
+
[0.04, 0.02…]
=
[0.12, 0.13…]
Result: 6 input embeddings (token + position, then LayerNorm), ready for the Transformer layers.
Ref: Devlin et al., 2019

<!-- slide:10 -->
## Slide 10: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

BERT Embedding Pipeline
Step 4 — 12 Transformer Layers
Each layer updates every token vector by attending to all others. Layer labels: what probing studies find (approx.).
L1
surface / lexical features
L2
part-of-speech
L4
phrase structure
L6
entity types
L9
semantic roles, coreference
L12 — task-ready contextual meaning
Inside each layer:
Self-Attention: softmax(QKᵀ/√dₖ)V, dₖ = 64
Add & LayerNorm: residual + normalise
Feed-Forward Network: refine each token
independently
Add & LayerNorm: residual + normalise again
Output: 6 contextual 768-d vectors — “fascinating” now encodes that it follows “machine learning”.
Ref: Vaswani et al., 2017;
Tenney et al., 2019

<!-- slide:11 -->
## Slide 11: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

BERT Embedding Pipeline
Step 5 — Pooling Strategy
We have 6 contextual vectors. To get ONE sentence vector, choose a pooling strategy:
CLS Pooling
v = h[CLS]
Use the [CLS] output vector. Default in
BERT; also used by BGE.
Best for: classification, sentiment, NLI
Mean Pooling
v = (1/n) Σ hᵢ
Average all token vectors per dimension
(ignore padding). Used by Sentence-
BERT, E5.
Best for: semantic similarity, search,
RAG
Max Pooling
vⱼ = max(h₁ⱼ … h₆ⱼ)
Take the maximum value per dimension
across all tokens.
Best for: salient features (less
common)
Final output: one 768-d vector for “Machine learning is fascinating”
Ref: Devlin et al., 2019;
Reimers & Gurevych, 2019

<!-- slide:12 -->
## Slide 12: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Contrastive Learning for Embeddings
Core Objective
Place similar items close together in embedding space and push dissimilar items apart.
How It Works
The model learns from (anchor, positive, negatives) examples:
Positive Pair (should be close): “How do I reset my VPN token?”  ↔  “Steps to regenerate your VPN passcode”
Negative Pair (should be far): “How do I reset my VPN token?”  ↔  “Cafeteria menu for Friday”
Loss = −log [ exp(sim(a,p)/τ) / ( exp(sim(a,p)/τ) + Σₙ exp(sim(a,n)/τ) ) ]
InfoNCE:  a = anchor,  p = positive,  n = negatives,  τ = temperature
✓  Advantages
✓  Paraphrases and synonyms land close together
✓  Scales well with large paired datasets
✓  In-batch negatives make training efficient
✓  Weak labels suffice (Q–A, title–body pairs)
✗  Challenges
✗  Needs careful negative sampling
✗  Hard-negative mining is tricky
✗  Sensitive to batch size
✗  Compute-heavy (many comparisons)
Models: SBERT, DPR, SimCSE, E5, GTE, BGE, Qwen3-Embedding
Ref: van den Oord et al.,
2018; Karpukhin et al., 2020

<!-- slide:13 -->
## Slide 13: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Embedding Models: 2026 Landscape
Open-weight and API models (specifications as of Nov 2026)
Model
Dims
Context
Notes
Provider
Qwen3-Embedding (0.6B–8B)
1,024–4,096
32K
Open (Apache-2.0); strong multilingual MTEB
Alibaba
BGE-M3
1,024
8,192
Open; dense + sparse + multi-vector
BAAI
jina-embeddings-v5-text-small
1,024
32K
Open weights (CC BY-NC); compact
Jina AI
bge-large-en-v1.5
1,024
512
Open; strong English baseline
BAAI
text-embedding-3-large
3,072
8,191
API; $0.13 / 1M tokens
OpenAI
gemini-embedding-2
3,072
8,192
API; text, image, audio, video, PDF (GA Apr
2026)
Google
embed-v4.0
1,536
128K
API; text + image inputs
Cohere
voyage-4
1,024 (256–
2,048)
32K
API; $0.06 / 1M tokens
Voyage AI
Selection guide: start with an open model (BGE-M3, Qwen3-Embedding-0.6B) for private data; move to an API
when quality justifies cost; validate on your own data, not just MTEB.
Ref: Muennighoff et al., 2023
(MTEB); model cards

<!-- slide:14 -->
## Slide 14: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Vector Similarity: Cosine, L2 & Dot Product
1. Cosine Similarity
cos(θ) = (A · B) / (‖A‖ ‖B‖)
Measures angle
between vectors
Range: [−1, 1]
2. Euclidean (L2) Distance
d(A,B) = √Σ(Aᵢ − Bᵢ)²
Measures distance in
space
Range: [0, ∞)
Feature
Cosine Similarity
Euclidean Distance
Measures
Angle between vectors
Distance between points
Sensitivity
Not sensitive to magnitude
Highly sensitive to magnitude
Range
-1 to 1
0 to ∞
High Value
High similarity
Low similarity
Best For
Text and high-dimensional
embeddings (topical match)
Magnitude-aware data; on
unit vectors, same ranking as
cosine
Ref: T1 (J&M), vector
semantics

<!-- slide:15 -->
## Slide 15: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

The Computational Challenge
Chapter 2 · AcmeBot’s Problem
AcmeBot’s knowledge base: 10M chunks, each a
768-d embedding.
Task: return the top-10 chunks closest to Priya’s
question.
Computational Complexity
For linear scan:
• Operations per query = n × d
• n = 10,000,000 documents
• d = 768 dimensions
• Total = 7,680,000,000 multiply-add operations
At 10⁹ ops/sec (single core, illustrative):
Time per query ≈ 7.68 s
100 queries/sec → ~768 CPU cores
Ref: Johnson et al., 2019
(FAISS)

<!-- slide:16 -->
## Slide 16: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

What Is Vector Indexing?
Vector indexing organises vectors so a query checks only the most promising candidates — milliseconds
instead of seconds.
Analogy: a librarian who knows which shelf to check, instead of scanning every book.
Trade-off: a small recall loss (typically 95–99% recall) for 100–1000× faster search.
ANN: Approximate Nearest Neighbor Search
•
Core idea: shrink the search space for each query.
•
Slightly less exact than k-NN, but fast enough for real-time
search, RAG and recommendation.
Ref: Johnson et al., 2019;
Aumüller et al., 2020

<!-- slide:17 -->
## Slide 17: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

ANN Indexing Strategies
1. Graph-Based
Example: HNSW
Build a navigable graph where
nodes are vectors, edges connect
similar vectors
Pros:
• Excellent recall (>95%)
• Fast queries (~O(log n))
• No training needed
Cons:
• High memory usage
• Slow build; deletes are hard
2. Partition-Based
Example: IVF
Cluster vectors into partitions,
search only relevant partitions
Pros:
• Balanced performance
• Works with compression
• Scalable
Cons:
• Needs training (k-means)
• Sensitive to nprobe
3. Compression-Based
Example: PQ
Compress vectors to reduce
memory, search in compressed
space
Pros:
• 32–128× less memory
• Billions of vectors
Cons:
• Lower recall (~70–90%)
• Needs training
Ref: Malkov & Yashunin,
2018; Jégou et al., 2011

<!-- slide:18 -->
## Slide 18: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

•HNSW: Search Walkthrough (1/3)
HNSW = Hierarchical Navigable Small World: a layered graph, searched greedily from the top layer down.
Note: the image says “random”, but the entry point is fixed (the top-layer node); only node levels are random.
Ref: Malkov & Yashunin, 2018

<!-- slide:19 -->
## Slide 19: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

•HNSW Search Walkthrough (2/3)
Ref: Malkov & Yashunin, 2018

<!-- slide:20 -->
## Slide 20: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

•HNSW Search Walkthrough (3/3)
Step 3 and why it is fast: ~O(log n) hops instead of an O(N) scan
Ref: Malkov & Yashunin, 2018

<!-- slide:21 -->
## Slide 21: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

HNSW: Parameter Tuning & Memory
M (Connections per Layer)
16 – 64
Lower (16):
• Less memory
• Faster build
• Lower recall
Higher (64):
• More memory
• Better recall
• Slower inserts
Default: M=16 for most cases
ef_construction
100 – 200
Lower (100):
• Faster build
• Lower quality index
Higher (200+):
• Slower build
• Better index quality
• Higher recall
Default: ef_construction=200
ef_search (Query Time)
50 – 500
ef=50:
• Fast
• ~90% recall
ef=100:
• Balanced
ef=500:
• Slow
• 99% recall
Typical: ef_search=100-200
Pro tip: start with M=16, ef_construction=200, ef_search=100, then tune ef_search for latency vs recall.  Memory ≈ n·(4d + 8M) bytes →
1M × 768-d, M=16 ≈ 3.2 GB.
Ref: Malkov & Yashunin, 2018

<!-- slide:22 -->
## Slide 22: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

IVF: Step 1 — Partition the Dataset
Raw dataset: unorganized high-dimensional vectors
After k-means: each colour = one cluster; large dots =
centroids
How it works
01  Run k-means on the dataset
Train k-means on a representative sample to get nlist
centroids; they define Voronoi cells.
02  Assign every vector to a centroid
Each data point is assigned to its nearest centroid — the
one with minimum Euclidean distance.
03  Build the inverted lists
For each centroid, store the IDs of all vectors belonging to
its cluster. Indexing is complete.
Ref: Jégou et al., 2011;
Johnson et al., 2019

<!-- slide:23 -->
## Slide 23: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

IVF: Step 2 — Search
Query Vector
Incoming query embedding
Compare to Centroids
Distance to all nlist centroids
Select nprobe Clusters
e.g., nprobe = 3 → search the 3 nearest clusters
Search Inverted Lists
Scan only selected cluster vectors
Return Top-K Results
Ranked by similarity score
Key Parameters
nprobe
Clusters scanned per query. Higher = better
recall, slower search.
nlist
Number of k-means clusters (inverted lists).
Rule of thumb: 4√n–16√n.
Ref: Jégou et al., 2011;
Johnson et al., 2019

<!-- slide:24 -->
## Slide 24: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

IVF: Numerical Example
nlist = 3 clusters  |  nprobe = 1  |  2D vectors
S T E P 1 — D A T A S E T & C E N T R O I D S
ID
x₁
x₂
Cluster
v1
1.0
1.2
C1
v2
1.5
0.8
C1
v3
5.0
5.1
C2
v4
4.8
5.4
C2
v5
9.0
1.0
C3
v6
8.7
1.3
C3
Learned Centroids
C1
(1.25, 1.00)
C2
(4.90, 5.25)
C3
(8.85, 1.15)
S T E P 2 — Q U E R Y V E C T O R
q  =  (5.0,  5.0)
S T E P 3 — E U C L I D E A N D I S T A N C E S T O
C E N T R O I D S
Centroid
Formula
dist²
dist
C1 (1.25,1.00)
(5-1.25)²+(5-1)²
30.06
5.48
C2 (4.90,5.25)
(5-4.9)²+(5-5.25)²
0.07
0.27
✓
C3 (8.85,1.15)
(5-8.85)²+(5-1.15)²
29.65
5.44
S T E P 4 — S E A R C H O N L Y C 2  ( n p r o b e =
1 )
Vector
Dist to q
v3  (5.0, 5.1)
0.10
v4  (4.8, 5.4)
0.45
✓  Result: v3  |  Only 2 of 6 vectors scanned
Ref: Jégou et al., 2011

<!-- slide:25 -->
## Slide 25: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

IVF: The Accuracy Trade-off (nprobe)
Query (blue) sits near a boundary; its true nearest neighbour (pink) is in the next
cluster, so nprobe = 1 misses it.
nprobe  =  clusters scanned at query time
1
Speed: ██████████
Recall: █████░░░░░
Fastest
~10
Speed: ████░░░░░░
Recall: ████████░░
Balanced
nlist
Speed: ██░░░░░░░░
Recall: ██████████
Exact k-NN
The Problem
The nearest vector may lie in an adjacent
cluster. With nprobe = 1 it is never scanned.
The Fix: raise nprobe
More clusters, fewer misses: nprobe ≈ 10 often
gives >90% recall.
Why we accept it
Recall vs speed is the core ANN trade-off. Cost:
O(nlist·d + nprobe·(n/nlist)·d).
Ref: Jégou et al., 2011

<!-- slide:26 -->
## Slide 26: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Product Quantization (PQ)
Core Concept: Divide & Conquer
Split each vector into M sub-vectors and quantise each with its own k-means codebook.
Original Vector
[128 dimensions]
→
Sub 1
[32-dim]
Sub 2
[32-dim]
Sub 3
[32-dim]
Sub 4
[32-dim]
Each sub-vector is replaced by the 1-byte ID of its nearest centroid (k = 256 per codebook).
Why PQ? 128-d float32 = 512 B → 4 codes × 1 B = 4 B (128× smaller). Distances come from pre-computed
lookup tables (ADC), enabling billion-scale search in RAM.
When: RAM is the bottleneck and 90–95% recall is acceptable; usually combined with IVF (IVF-PQ).
Ref: Jégou et al., 2011

<!-- slide:27 -->
## Slide 27: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Sparse Retrieval: TF-IDF Foundations
Chapter 3 · Priya types “ERR-4521”. Dense search returns generic VPN pages and misses the exact code; sparse
retrieval matches terms directly.
Term Frequency (TF)
Raw count:
TF(t, d) = count of term t in document d
Normalized (common):
TF(t, d) = f_t,d / |d|
f_t,d = raw count, |d| = total terms
Intuition: More occurrences = more important
But normalize by document length.
Inverse Document Frequency (IDF)
Formula:
IDF(t) = log(N / df_t)
N = total documents
df_t = documents containing t
Intuition: Rare terms are more informative.
"Qdrant" → high IDF
"the" → low IDF
Combined TF-IDF Score:
TF-IDF(t, d) = TF(t, d) × IDF(t) = (ft,d / |d|) × log(N / dft)
Ref: T1 (J&M); Siddiqui &
Tiwary (Ref)

<!-- slide:28 -->
## Slide 28: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

BM25: Best Matching 25
BM25 is a probabilistic ranking function that fixes TF-IDF’s weaknesses:
1. TF saturation    2. Document-length normalisation    3. Probabilistic basis (probability ranking principle)
BM25 Formula (Full Version):
score(Q,D) = Σᵢ IDF(qᵢ) · f(qᵢ,D)·(k₁+1) / [f(qᵢ,D) + k₁·(1 − b + b·|D|/avgdl)]
IDF(qᵢ) = ln[(N − dfᵢ + 0.5) / (dfᵢ + 0.5) + 1]     (+0.5 smooths; +1 keeps it positive)
Parameter
Default
Range
Effect
k₁
1.2 (Lucene)
[1.2, 2.0]
Controls TF saturation. Higher = more emphasis on term frequency.
b
0.75
[0, 1]
Length normalization. 0 = no norm, 1 = full norm.
f(qᵢ,D): term frequency in D  ·  |D|: document length  ·  avgdl: average document length  ·  N: no. of documents  ·  dfᵢ: documents
containing qᵢ
Ref: Robertson & Zaragoza,
2009; T1 (J&M)

<!-- slide:29 -->
## Slide 29: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

BM25: Term Saturation — Intuition
Saturation: each extra occurrence of a word should add less weight than the previous one.
Example: Consider the document:
"Cats and dogs are pet animals though I prefer dogs. Dogs
obey our commands, can be trained easily, and play with us
all the time."
If “dogs” keeps repeating, each new occurrence adds less
weight; the curve flattens (saturates).
Bound: as f → ∞, the TF part → k₁ + 1. With b = 0.75, long
documents are partly penalised.
Saturation Curve:
Key advantage over TF-IDF: in TF-IDF repetition keeps adding score; BM25 applies diminishing returns.
Ref: Robertson & Zaragoza,
2009

<!-- slide:30 -->
## Slide 30: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

BM25 Worked Example: Step 1 — IDF
Scenario:
Corpus: 1,000 documents, average length 50 terms;  Query: “machine learning”
D: “Machine learning is a subset of AI: machine learning and deep learning” (12 terms)
Step 1: IDF for each query term (log = ln)
Term "machine": appears in 300 documents
IDF = log[(1000 - 300 + 0.5) / (300 + 0.5) + 1]
IDF = log[700.5 / 300.5 + 1]
IDF = log[2.331 + 1] = log[3.331] = 1.203
IDF(machine) = 1.203
Term "learning": appears in 400 documents
IDF = log[(1000 - 400 + 0.5) / (400 + 0.5) + 1]
IDF = log[600.5 / 400.5 + 1]
IDF = log[1.499 + 1] = log[2.499] = 0.916
IDF(learning) = 0.916
Ref: Robertson & Zaragoza,
2009

<!-- slide:31 -->
## Slide 31: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

BM25 Worked Example: Steps 2 & 3
Step 2: TF Component for "machine" (f=2, k₁=1.5,
b=0.75)
norm = 1 - 0.75 + 0.75 × (12/50)
norm = 0.25 + 0.18 = 0.43
TF = [2 × (1.5 + 1)] / [2 + 1.5 × 0.43]
TF = 5.0 / 2.645 = 1.890
TF(machine) = 1.890
For "learning" (f=3, same norm=0.43)
TF = [3 × 2.5] / [3 + 0.645]
TF = 7.5 / 3.645 = 2.058
TF(learning) = 2.058
Step 3: Combine Scores
BM25(Q, D) = IDF(machine) × TF(machine) + IDF(learning) × TF(learning)
= 1.203 × 1.890 + 0.916 × 2.058 = 2.274 + 1.885
BM25 Score = 4.159
Ref: Robertson & Zaragoza,
2009

<!-- slide:32 -->
## Slide 32: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Dense + Sparse: Complementary Strengths
Aspect
Dense (Embeddings)
Sparse (BM25)
Semantic understanding
✓ Excellent
✗ None
Synonyms/paraphrases
✓ Handles well
✗ Misses (needs exact terms)
Exact keyword match
✗ Can miss
✓ Strong
Rare/unique terms
✗ Weak (rare in training data)
✓ High IDF boosts them
Numbers, codes, IDs
✗ Poorly represented
✓ Strong
Out-of-domain
⚠ Depends on training
✓ Robust (no training needed)
Hybrid solution: run both and fuse. Dense finds “reset my VPN token”; BM25 catches “ERR-4521”.
Ref: Karpukhin et al., 2020;
Thakur et al., 2021

<!-- slide:33 -->
## Slide 33: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Fusing Scores: Why RRF?
Problem: Can’t just add the scores; we need score-agnostic fusion.
Dense: cosine ∈ [−1, 1] (often ≈ 0–1)    |    BM25: unbounded [0, ∞)
Min-Max Normalization:
score' = (score - min) / (max - min)
✗ Sensitive to
outliers
Z-score Normalization:
score' = (score - μ) / σ
✗ Assumes normal
distribution
Reciprocal Rank Fusion (RRF):
RRF(d) = Σ 1 / (k + rank_r(d))
✓ Uses ranks only;
no score
assumptions
Why k = 60? Rank 1 vs 2 gives 1/61 vs 1/62 (not 1/1 vs 1/2), so no single list dominates. Smaller k favours top ranks.
Ref: Cormack et al., 2009

<!-- slide:34 -->
## Slide 34: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

RRF Worked Example (k = 60)
Doc A: Dense rank: 1, Sparse rank: 2
RRF = 1/61 + 1/62 = 0.016393 + 0.016129 = 0.032522
Doc B: Dense rank: 3, Sparse rank: 1
RRF = 1/63 + 1/61 = 0.015873 + 0.016393 = 0.032266
Doc C: Dense rank: 2, Sparse rank: 5
RRF = 1/62 + 1/65 = 0.016129 + 0.015385 = 0.031514
Doc D: Dense rank: 5, Sparse rank: 3
RRF = 1/65 + 1/63 = 0.015385 + 0.015873 = 0.031258
Doc E: Dense rank: 4, Sparse rank: –
RRF = 1/64 + 0 = 0.015625
Doc F: Dense rank: –, Sparse rank: 4
RRF = 0 + 1/64 = 0.015625
Final Ranking
Rank
Doc
RRF Score
1
Doc A
0.03252
2
Doc B
0.03227
3
Doc C
0.03151
4
Doc D
0.03126
5
Doc E, F
0.01563
Key insight: Doc A ranks high in BOTH lists (consensus), so it wins; single-list docs (E, F) drop to the bottom.
Ref: Cormack et al., 2009

<!-- slide:35 -->
## Slide 35: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Hands-on Demos
# Hybrid search with Reciprocal Rank Fusion (pseudocode)
def hybrid_search(query, k=60, top_n=10):
dense  = vector_db.search(embed(query), top_n)   # [(doc_id, score), ...]
sparse = bm25_index.search(query, top_n)          # [(doc_id, score), ...]
rrf = {}
for results in (dense, sparse):
for rank, (doc_id, _) in enumerate(results, start=1):
rrf[doc_id] = rrf.get(doc_id, 0) + 1 / (k + rank)
ranked = sorted(rrf, key=rrf.get, reverse=True)
return ranked[:top_n]
Ref: Reimers & Gurevych,
2019; Cormack et al., 2009
Demo 1 · Similarity metrics (Chapter 2): embed three sentences (e.g., BGE-M3); compute cosine, L2 and dot product;
L2-normalise; confirm dot = cosine and L2 ranking = cosine ranking.
Demo 2 · Hybrid search with RRF (Chapter 3): dense + BM25 results fused by rank (pseudocode below).

<!-- slide:36 -->
## Slide 36: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Vector Databases: 2026 Landscape
System
Type
ANN indexes
Hybrid (BM25 + vector)
FAISS
Library (Meta)
Flat, IVF, PQ, HNSW; GPU
No — vectors only
Milvus
Open-source DB
HNSW, IVF-PQ, DiskANN; GPU
Yes — BM25 + dense, RRF
Qdrant
Open-source DB
HNSW + quantisation
Yes — sparse + dense, RRF
Weaviate
Open-source DB
HNSW, flat
Yes — BM25 + vector
pgvector
PostgreSQL extension
HNSW, IVFFlat
Via SQL full-text + fusion
Elasticsearch / OpenSearch
Search engine
HNSW + quantisation
Yes — BM25 + kNN, RRF
Pinecone
Managed service
Proprietary
Yes — sparse-dense
Chapter 4 · Where should AcmeBot store its vectors?
• Already on PostgreSQL or Elasticsearch? Add vectors there first.
• Billion-scale or GPU search: Milvus or FAISS; zero-ops: a managed service.
• For enterprise RAG, require hybrid search, metadata filters and access control.
Ref: product documentation
(Nov 2026)

<!-- slide:37 -->
## Slide 37: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Enterprise Retrieval Pipeline
1. Ingest & chunk:
Connect wikis, PDFs, tickets; parse, clean and split
into ~200–500-token chunks with metadata.
2. Embed & index:
Encode chunks; build an ANN index (HNSW / IVF)
plus a BM25 index, with ACL and date fields.
3. Hybrid retrieve:
Dense + BM25 candidates (top 50–100), fused
with RRF; apply permission and metadata filters.
4. Re-rank:
A cross-encoder scores each query–chunk pair;
keep the top 5–10 for the LLM.
5. Generate & cite:
6. Govern & evaluate:
The LLM answers from retrieved chunks and cites
its sources (RAG).
Enforce access control, refresh indexes, track
Recall@k, nDCG, MRR and answer faithfulness.
Back to Priya: she gets a cited answer in seconds. Retrieval quality caps answer quality: a chunk that is not
retrieved cannot be used.
Ref: Lewis et al., 2020;
Nogueira & Cho, 2019

<!-- slide:38 -->
## Slide 38: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Key Takeaways
1. Encoder Models:
Bidirectional encoders + pooling turn text into contextual embeddings; contrastive
training makes them search-ready.
2. Vector Similarity: Cosine similarity (= dot product on normalised vectors) measures semantic closeness.
3. ANN Algorithms:
HNSW (graph), IVF (partitions) and PQ (compression) make search fast at scale.
4. Sparse Retrieval:
BM25 adds TF saturation and length normalisation to TF-IDF for exact keyword
matching.
5. Hybrid Pipelines:
Dense + BM25 fused with RRF, then re-ranked: a strong default for enterprise
retrieval.
Formulae: cos(A,B) = A·B/(‖A‖‖B‖)  |  BM25 TF = f(k₁+1)/(f + k₁·norm)  |  RRF = Σ 1/(k + rank)

<!-- slide:39 -->
## Slide 39: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

References
Textbooks
T1. Jurafsky, D. & Martin, J. H. Speech and Language Processing, 3rd ed. draft (IR chapters). web.stanford.edu/~jurafsky/slp3
Ref. Siddiqui, T. & Tiwary, U. S. Natural Language Processing and Information Retrieval. Oxford University Press, 2008 (IR chapters).
Key papers
R2. Karpukhin et al. (2020). Dense Passage Retrieval for Open-Domain Question Answering. EMNLP.
Vaswani et al. (2017). Attention Is All You Need. NeurIPS.
Radford et al. (2018). Improving Language Understanding by Generative Pre-Training. OpenAI.
Devlin et al. (2019). BERT: Pre-training of Deep Bidirectional Transformers. NAACL.
Tenney, Das & Pavlick (2019). BERT Rediscovers the Classical NLP Pipeline. ACL.
Reimers & Gurevych (2019). Sentence-BERT. EMNLP.
van den Oord, Li & Vinyals (2018). Representation Learning with Contrastive Predictive Coding (InfoNCE). arXiv.
Muennighoff et al. (2023). MTEB: Massive Text Embedding Benchmark. EACL.
Malkov & Yashunin (2018). Efficient and Robust ANN Search Using HNSW Graphs. IEEE TPAMI.
Jégou, Douze & Schmid (2011). Product Quantization for Nearest Neighbor Search. IEEE TPAMI.
Johnson, Douze & Jégou (2019). Billion-Scale Similarity Search with GPUs (FAISS). IEEE TBD.
Aumüller, Bernhardsson & Faithfull (2020). ANN-Benchmarks. Information Systems.
Robertson & Zaragoza (2009). The Probabilistic Relevance Framework: BM25 and Beyond. FnTIR.
Cormack, Clarke & Büttcher (2009). Reciprocal Rank Fusion. SIGIR.
Thakur et al. (2021). BEIR: A Heterogeneous Benchmark for Zero-shot IR. NeurIPS Datasets & Benchmarks.
Nogueira & Cho (2019). Passage Re-ranking with BERT. arXiv.
Lewis et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP. NeurIPS.
