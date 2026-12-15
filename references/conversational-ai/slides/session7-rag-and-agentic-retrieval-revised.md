---
source: Session7-RAG-and-Agentic-Retrieval-revised.pdf
course: conversational-ai
kind: slides
module: unspecified
total_slides: 40
ingested_at: 2026-12-15
---

# Session7-RAG-and-Agentic-Retrieval-revised

<!-- slide:1 -->
## Slide 1: BITSPilani

Session 7
Retrieval-Augmented Generation and
Agentic Retrieval
Dr Bharathi R
Adjunct Professor, CSIS WILP BITS PILANI

<!-- slide:2 -->
## Slide 2: BITS Pilani

AIMLCZG521, Conversational AI
Session 7 | Module 2

<!-- slide:3 -->
## Slide 3: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Disclaimer & Acknowledgement
D I S C L A I M E R
These materials were prepared by the instructor for educational purposes only. Learners should consult the
original sources cited for authoritative reference.
These materials adapt openly accessible resources from the original authors and the wider academic
community, with due acknowledgement.
A C K N O W L E D G E M E N T

<!-- slide:4 -->
## Slide 4: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Outline
Running story: from a wrong cricket answer to an HR assistant that finds, cites and checks.
1
Why RAG?: LLM limits and the open-book idea
2
RAG framework: Lewis et al. (2020), the pipeline, RAG vs fine-tuning
3
Chunking: strategies, size, overlap and cost
4
Retrieval: sparse (BM25), dense (DPR), approximate search, hybrid (RRF)
5
Re-ranking & evaluation: cross-encoders, hit rate@k
6
Grounding & citations: lost in the middle, grounded prompts, citation-aware answers, token budget
7
Debugging RAG: retrieval bug or prompt bug?
8
Agentic RAG: routing, iterative search, mid-generation revision (Self-RAG, CRAG)
9
Beyond & revision: the RAG family, key takeaways
Module 2  |  T1: Mallahyari, RAG pipeline chapters; R2: Lewis et al. (2020), RAG; R2: Karpukhin et al. (2020), DPR

<!-- slide:5 -->
## Slide 5: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

A simple question
1. Why RAG?
Our story begins: a cricket fan asks ChatGPT who won the 2023 World Cup.
•
The event happened after the model's training data ends, so it says it does not know.
•
That is honest, but not helpful.
•
Ask again, and things get worse…
Source: adapted from Kimothi (2025)

<!-- slide:6 -->
## Slide 6: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Confident but wrong: hallucination
1. Why RAG?
This time the model names a winner. Fluent, confident, and wrong.
•
Hallucination: a fluent answer that is not supported by facts (Ji et al., 2023).
•
Chat apps that browse the web bolt search on top; the model itself still lacks new facts.
•
Why does such a powerful model fail a simple factual question?
Sources: adapted from Kimothi (2025); Ji et al. (2023)

<!-- slide:7 -->
## Slide 7: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Why LLMs get facts wrong
1. Why RAG?
The model is a brilliant writer with a frozen, closed book.
Built to predict
It learns patterns to predict the next token. It is not
a fact database.
Knowledge cut-off
Weights freeze when training ends. GPT-4.1 (April
2025) knows nothing after June 2024.
Hallucination
It picks the most probable words, not verified facts.
No private data
It never saw your company's policies, tickets or
contracts.
Context engineering: decide everything the model sees in its window (instructions, history, tool results). RAG
supplies the one thing it lacks: the right facts.
Sources: Kimothi (2025); OpenAI (2025); Ji et al. (2023)

<!-- slide:8 -->
## Slide 8: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

RAG by hand: find it, paste it, ask
2. RAG framework
Fix #1: do it ourselves. Find the facts, paste them into the prompt, ask again.
1
Find the source (Wikipedia page)
2
Add it to the prompt as context
Result: the model answers correctly (Australia), because the evidence is now in its context window.
Source: adapted from Kimothi (2025)

<!-- slide:9 -->
## Slide 9: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

What is RAG?
2. RAG framework
Fix #2: let the system do the fetching, for every question.
Retrieval-augmented generation
adds relevant external text to the LLM input,
so answers are grounded and current (Lewis
et al., 2020).
1  Retrieve relevant passages
2  Augment the prompt with them
3  Generate a grounded answer
Two memories: parametric (model weights)
+ non-parametric (external index).
Sources: Lewis et al. (2020); figure adapted from Kimothi (2025)

<!-- slide:10 -->
## Slide 10: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Inside the original RAG model
2. RAG framework
RAG splits the job in two: find the evidence, then answer from it.
Query x
Retriever (DPR)
P(z | x)
Top-k passages z
Generator (BART)
P(y | x, z)
Answer y
P(y | x)  ≈  Σz ∈top-k P(z | x) · P(y | x, z)
•
Retriever: DPR scores each passage by inner product with the query (Karpukhin et al., 2020).
•
Generator: BART reads the query plus each passage; RAG marginalises over the top-k passages.
•
Trained end to end. Result: state of the art on three open-domain QA tasks.
Grounding
answers rest on real
text
Freshness
update the index, not
the weights
Private data
use documents the LLM
never saw
Attribution
point to the source
Sources: Lewis et al. (2020); Karpukhin et al. (2020)

<!-- slide:11 -->
## Slide 11: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

RAG or fine-tuning?
2. RAG framework
Before building, ask: is this a knowledge problem or a behaviour problem?
Your need
Choose RAG when…
Choose fine-tuning when…
Knowledge
it changes often (policies, prices)
it is stable
Sources
answers must be cited and audited
citations are not needed
Goal
answer from documents
change style, format or tone
Access control
users see different documents: filter at
retrieval
all users may see the same data
Cost and risk
pay per query; no retraining
pay up front; may forget old skills
They combine well: RAG decides what the model knows; fine-tuning decides how it behaves.
Sources: Lewis et al. (2020); Gao, Y. et al. (2023)

<!-- slide:12 -->
## Slide 12: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

The RAG pipeline: offline and online
OFFLINE — build the index (runs when documents change)
Data
docs, wikis, PDFs
Chunk
split text
Embed
to vectors
Vector DB: index + store
vectors + chunk text + metadata
index serves queries
ONLINE — answer each query
Query
user question
Embed
same encoder!
Search top-k
dense or hybrid
Rerank
refine to top-n
LLM prompt
rules, chunks, query
•
The online Embed must use the same model as the offline Embed, or vectors are not comparable.
•
Offline runs when documents change; online runs on every query, so it must be fast.
2. RAG framework
New mission: an HR assistant. Ravi asks, “How many leave days can I carry forward?”
Sources: T1: Mallahyari, RAG pipeline chapters; Gao, Y. et al. (2023); Kimothi (2025)

<!-- slide:13 -->
## Slide 13: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Five design choices
2. RAG framework
Five decisions stand between Ravi's question and a correct answer.
1
What to index (offline)
sources, metadata (id, section, version), update policy
2
How to chunk (offline)
size, overlap, sentence- or structure-aware splits
3
How to retrieve (online)
sparse (BM25), dense (DPR) or hybrid (RRF)
4
How to rank (online)
rerank a shortlist: recall first, then precision
5
How to build the prompt (online)
grounding rules, citations, chunk order, token budget
Sources: T1: Mallahyari, RAG pipeline chapters; Gao, Y. et al. (2023)

<!-- slide:14 -->
## Slide 14: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Why we chunk documents
•
Keep topics findable: one vector per document blurs its topics; one per chunk keeps each topic sharp.
•
Fit the embedder: a chunk longer than the model's limit is silently cut (all-MiniLM-L6-v2: 256 word pieces).
•
Fit the LLM window: top-k chunks + instructions + query must fit together.
3. Chunking
Decisions 1–2: the 200-page HR manual cannot be searched as one block.
Sources: T1: Mallahyari, RAG pipeline chapters; Kimothi (2025); Reimers & Gurevych (2019)

<!-- slide:15 -->
## Slide 15: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Chunking strategies
Fixed-size chunking
•Method: Split by
token/character count
•Pros: Simple, predictable
•Cons: May split mid-sentence
•Use when: Uniform documents
Semantic chunking
•Method: Split by meaning
boundaries
•Pros: Preserves context
•Cons: Variable sizes, complex
•Use when: Mixed content
types
Recursive chunking
Method: Hierarchical splitting
Pros: Respects structure
Cons: Format-dependent
Use when: Structured docs
tokens = tokenize(text)
chunks = split(tokens, 512)
if cos_sim(s_i, s_i+1) < 0.7:
start_new_chunk()
split by: headers → paragraphs
→ sentences → characters
3. Chunking
Three ways to cut the manual: by count, by meaning, or by structure.
Sources: T1: Mallahyari, RAG pipeline chapters; Kimothi (2025); Gao, Y. et al. (2023)
1 2 3 4 5 6 7 8 9

<!-- slide:16 -->
## Slide 16: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Chunk size: quality, overlap and cost
3. Chunking
Small chunks are precise; big chunks carry context. Every token also costs money.
Chunk size
Retrieval
Generation
Best for
128–256 tokens
✓precise
✕less context
factoid QA
512 tokens
balanced
balanced
general purpose
1,024+ tokens
✕diluted
✓rich context
summarisation
Overlap keeps boundary sentences whole
•
overlap = chunk size × ratio (10–20%)
•
stride = chunk size − overlap
•
chunks = ⌈(N − chunk size) / stride⌉+ 1, N =
document tokens
•
e.g. 512 × 0.15 ≈ 77; stride = 435; N = 10,000 →
23 chunks
Cost grows with every retrieved token
•
retrieved tokens = chunk size × top-k
•
e.g. top-5: 5 × 128 = 640; 5 × 512 = 2,560 tokens
•
more tokens → higher API bill and a longer wait
before the answer starts
•
must fit the chunk budget (slide 27)
These are rules of thumb: tune on your own data with hit rate@k.
Sources: T1: Mallahyari, RAG pipeline chapters; Kimothi (2025)

<!-- slide:17 -->
## Slide 17: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Sparse vs dense retrieval
Both turn the query and each chunk into vectors, then compare them.
Sparse retrieval
•
Counts which words the query and chunk
share
•
Rare shared words count more (TF-IDF /
BM25)
•
Exact keyword match; easy to explain why a
chunk was found
•
Misses synonyms: “vacation days” ≠ “annual
leave”
•
Index: word → list of chunks containing it
Dense retrieval
•
Learned embedding from a model (BGE,
MiniLM)
•
384–768 dimensions, all non-zero
•
Captures meaning: “vacation days” ≈ “annual
leave”
•
Can miss exact terms: codes, IDs, names
•
Index: vector index (e.g. FAISS)
Scoring: sparse sums the weights of shared words; dense uses cosine (or dot-product) similarity.
4. Retrieval
Ravi types “vacation days”; the manual says “annual leave”. Which search finds it?
Sources: Robertson & Zaragoza (2009); Karpukhin et al. (2020)

<!-- slide:18 -->
## Slide 18: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Sparse retrieval: TF-IDF and BM25
4. Retrieval
Ravi's next query is “form LTA-12 deadline”: an exact code. Keywords win here.
•
TF-IDF: weight = term frequency × inverse document frequency;
idf(t) = log(N / df(t)). Rare words count more.
•
BM25 adds two fixes:
•
saturation (k₁ ≈ 1.2–2): the tenth repeat of a word adds little
•
length normalisation (b ≈ 0.75): long chunks do not win just by
being long
•
Strengths: exact codes, IDs and names; fast; easy to explain.
•
Weakness: misses synonyms (“vacation” ≠ “leave”).
Inverted index
Term
Chunks
leave
ch7, ch12, ch31
carry
ch12
LTA-12
ch40
BM25(q, d) = Σt∈q IDF(t) · f(t,d)(k₁+1) / [ f(t,d) + k₁(1 − b + b·|d| / avgdl) ]
f(t,d): count of term t in chunk d;  |d|: chunk length;  avgdl: average chunk length
Sources: Spärck Jones (1972); Robertson & Zaragoza (2009)

<!-- slide:19 -->
## Slide 19: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Dense retrieval and DPR
•
Embed the query and every chunk; return the chunks with the most similar vectors (semantic search).
•
DPR (Karpukhin et al., 2020): two BERT encoders, one for questions and one for passages; score = dot product.
•
Trained on question–passage pairs with in-batch negatives; beat BM25 by 9–19 points in top-20 accuracy.
•
DPR is the retriever inside the original RAG model.
4. Retrieval
“Vacation days” now finds “annual leave”: matching meaning, not spelling.
Sources: Karpukhin et al. (2020); figure adapted from Alammar & Grootendorst (2024)

<!-- slide:20 -->
## Slide 20: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Finding nearest vectors fast
4. Retrieval
The HR index grows to a million chunks. Comparing the query with every one is too slow.
Exact (flat) search
•
compare the query with every vector
•
perfect recall; time grows with corpus size
•
e.g. FAISS IndexFlat
Approximate search (ANN)
•
search a graph or clusters, not everything
•
trades a little recall for large speed-ups
•
e.g. HNSW graphs, IVF clusters in FAISS
Vector index vs vector database
Vector index
Vector database
What
a library for fast search in memory
index + storage + management
Adds
—
metadata filters, updates, access control
Examples
FAISS, hnswlib
Chroma, Qdrant, Milvus, Weaviate, pgvector
Sources: Johnson et al. (2019); Malkov & Yashunin (2020)

<!-- slide:21 -->
## Slide 21: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Hybrid search: fusing ranks with RRF
4. Retrieval
Use both: BM25 for “LTA-12”, dense for “vacation days”. How do we merge two ranked lists?
•
Run BM25 and dense search in parallel; fuse the ranks, not the raw scores (they use different scales).
RRF(d) = Σr 1 / (k + rankr(d)),   k = 60
Chunk
Dense rank
BM25 rank
RRF score
ch12
4
2
1/64 + 1/62 = 0.0318 ← top
ch31
2
5
1/62 + 1/65 = 0.0315
ch7
1
not found
1/61 = 0.0164
•
Agreement wins: ch12 is found by both retrievers, so it beats ch7, the dense top hit.
•
Next step: rerank the fused shortlist.
Source: Cormack, Clarke & Büttcher (2009)

<!-- slide:22 -->
## Slide 22: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Re-ranking: precision after recall
5. Re-ranking & evaluation
The fused list has 50 candidates, but only 3–5 can go into Ravi's prompt.
Whole index
Top-50
retrieve (recall)
Top-5
rerank (precision)
Prompt
Stage 1: retrieve
Stage 2: rerank
Goal
recall: do not miss the answer
precision: best chunk first
Reads
query and chunk separately (BM25, bi-encoder)
query and chunk together (cross-encoder)
Scope
whole index → top-k (e.g. 50)
top-k → top-n (e.g. 3–5)
Cost
cheap: chunk vectors precomputed
slow per pair: shortlist only
Sources: Nogueira & Cho (2019); Reimers & Gurevych (2019)

<!-- slide:23 -->
## Slide 23: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Did we find it? Hit rate@k
5. Re-ranking & evaluation
Before blaming the LLM, check: did the right chunk even come back?
•
A query is a hit if any of the top-k chunks contains its answer span.
•
Hit rate@k = queries with a hit ÷ total queries. No LLM calls needed.
•
Cheap enough to compare chunk sizes, embedding models, or BM25 vs hybrid.
Query
Answer span
Top-3 retrieved
Hit@1
Hit@3
Carry-forward limit?
“carry forward up to 10 unused leave days”
ch12 ✓· ch31 · ch7
Yes
Yes
Encashment rule?
“encashed at basic pay”
ch7 · ch31 ✓· ch2
No
Yes
Maternity leave?
“26 weeks of paid maternity leave”
ch4 · ch9 · ch2
No
No
Hit rate
1/3 = 33%
2/3 = 67%
Third query fails at retrieval: no prompt fix can recover it.
Source: Kimothi (2025)

<!-- slide:24 -->
## Slide 24: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Lost in the middle
6. Grounding & citations
We found the right chunk. Does its position in the prompt matter? Yes.
The finding
•
Accuracy is highest when the answer is at the start or
end of the context, lowest in the middle (a U-shape).
•
In the middle of 20 documents, GPT-3.5-Turbo can
score below its closed-book (no documents) result.
What to do
•
put the best chunk first, the question last
•
retrieve fewer, better chunks
•
compress or summarise long context
Figure: accuracy vs position of the answer (20 documents).
Source: Liu et al. (2024), Lost in the middle, TACL 12

<!-- slide:25 -->
## Slide 25: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Building the grounded prompt
•
You are an HR policy assistant. Answer only from
the context below; if it conflicts with what you
know, follow the context. Cite the chunk id for
every claim. If the answer is not in the context,
reply exactly: "Not in the provided policy."
•
Context: [chunk 12 | Leave Policy > Carry-forward |
2025] Employees may carry forward up to 10
unused leave days into the next calendar year.
[chunk 31 | Leave Policy > Encashment | 2025]
Unused days beyond the limit are encashed.
•
Question: How many leave days can I carry
forward?
1  Grounding rules
Answer only from the context; context wins
conflicts; cite every claim; fixed refusal text.
2  Chunks with metadata
Id, heading trail, version or date: the model can
cite and prefer the newer chunk.
3  Best chunk first, question last
Attention is weakest in the middle. Send fewer,
better chunks.
6. Grounding & citations
Now we assemble Ravi's prompt: rules, then evidence, then the question.
Sources: Liu et al. (2024); Kimothi (2025)

<!-- slide:26 -->
## Slide 26: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Citation-aware responses
6. Grounding & citations
Ravi gets an answer he can check: every claim points to its source.
What Ravi sees
Q: How many leave days can I carry forward?
A: Up to 10 unused days [ch12]. Days beyond the
limit are encashed at basic pay [ch31].
Q: Can I donate leave to a colleague?
A: Not in the provided policy.
1
Label: give every chunk an id and source in the
prompt
2
Require: a citation after each claim; refuse if no
chunk supports it
3
Verify: check each cited chunk really contains the
claim (string match or an LLM/NLI judge)
4
Show: link sources (title, section, version) for the
user
Sources: Gao, T. et al. (2023), citations in LLM answers; Gao, Y. et al. (2023)

<!-- slide:27 -->
## Slide 27: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Token budget arithmetic
6. Grounding & citations
Ravi's chat is long. Every earlier turn eats space meant for evidence.
Example: Llama-3-8B-Instruct, 8K context
Item
Tokens
Context window
8,192
Instructions, rules and query
− 650
Chat history kept
− 1,400
Answer headroom (max_new_tokens)
− 1,000
Left for retrieved chunks
5,142
Average chunk size
512
Chunks that fit (top-k ceiling)
10
•
Reserve the answer first: if the prompt fills the
window, the reply is cut off.
•
History grows every turn and silently eats the
chunk budget: set a truncation or summary
policy.
•
Try it: same settings, 4K context. How many
512-token chunks fit?
Answer: 4,096 − 650 − 1,400 − 1,000 = 1,046 → 2
chunks. History now outweighs the evidence.
Source: Kimothi (2025)

<!-- slide:28 -->
## Slide 28: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Failure 1: confident but wrong
Judge: WRONG but SUPPORTED,
so the model followed its chunk
Retrieval was the fault: the stale
2023 version won the similarity
contest
Fix at indexing: remove or down-
rank old versions; filter on a
version or date field
A grounded, cited, wrong answer is a retrieval bug, not an LLM bug.
User:  How many leave days can I carry forward?
Retrieved:  [chunk 07 | Leave Policy | 2023]
“Employees may carry forward up to 5 unused leave days…”
Assistant:  You may carry forward up to 5 unused
leave days [chunk 07].
Reality:  the 2025 policy (also in the index) says 10.
The 2023 chunk simply outranked it.
7. Debugging RAG
Ravi reports a wrong answer, and it even has a citation. Where did it break?
Sources: Kimothi (2025); Gao, Y. et al. (2023)

<!-- slide:29 -->
## Slide 29: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Failure 2: context ignored
User:  How many leave days can I carry forward?
Retrieved:  [chunk 12 | Leave Policy | 2025]
“Employees may carry forward up to 10 unused leave days…”
Assistant:  Carry-forward rules vary, but most
companies allow around 5 days per year
Reality:  the correct chunk WAS in the prompt
The model answered from memory anyway
Retrieval succeeded; judge:
WRONG and NOT SUPPORTED
The prompt was the fault: no
grounding rules, chunk buried mid-
prompt after long history
Fix at the prompt: add grounding
and conflict rules, put the best
chunk first, trim history
Right chunk, wrong answer: a prompt bug, not a retrieval bug.
7. Debugging RAG
Another day, another wrong answer, but a different bug.
Sources: Kimothi (2025); Gao, Y. et al. (2023)

<!-- slide:30 -->
## Slide 30: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Advanced RAG patterns
8. Agentic RAG
Ravi asks follow-ups and two-step questions. One fixed search is no longer enough.
Pattern
What it does
HR example
Query rewriting
fixes a vague follow-up before searching
“What about the rest?” → “leave beyond the carry-forward limit”
Multi-query
searches several rewordings, merges
results
“carry forward leave” + “unused leave next year”
HyDE
drafts a hypothetical answer, embeds that
draft “Employees may carry forward…” → search
Multi-hop
the next search uses the last answer
Who is my manager? → their approval rule
Routing
picks where (and whether) to search
policy → documents; leave balance → HR database
Self-check
grades the evidence; retries if weak
off-topic chunks → rewrite and retry
Each pattern adds LLM calls: better answers, more cost and latency.
Sources: Gao, Y. et al. (2023); Gao, L. et al. (2023), HyDE; Jeong et al. (2024)

<!-- slide:31 -->
## Slide 31: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Classical RAG vs agentic RAG
Classical RAG
Flow: retrieve once → generate
Source: one vector store
Who decides: you, when building the pipeline
Cost: fixed and predictable
Agentic RAG
Flow: retrieve, check, retrieve again if needed
Source: chooses where to look: vectors for text, SQL
for numbers
Who decides: the LLM, at run time (retrieval is a tool)
Cost: varies: more steps, more LLM calls
Example: “Did leave policy change between 2024 and 2025?” Classical RAG searches once and may find only one
year. Agentic RAG searches 2024, then 2025, then compares.
Go agentic only when questions need it, and cap the number of steps.
8. Agentic RAG
Classical RAG follows fixed steps. Agentic RAG lets the LLM choose the steps.
Sources: Singh et al. (2025); Yao et al. (2023)

<!-- slide:32 -->
## Slide 32: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Agentic RAG: four roles
8. Agentic RAG
Router
where, and whether, to
search
Planner
split into sub-queries
Executor
call tools, handle retries
Self-checker
grounded and
complete? else loop
Our HR assistant becomes an agent: it decides where to look and when to stop.
Source: role decomposition adapted from Singh et al. (2025)

<!-- slide:33 -->
## Slide 33: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Routing: Adaptive-RAG
8. Agentic RAG
“Hi!” needs no search; “carry-forward limit?” needs one; a two-part question needs several.
•
A small classifier (T5-Large) predicts query complexity, then routes the query:
•
A, no retrieval: “Paris is the capital of what?”
•
B, single-step: “When is Michael Phelps' birthday?”
•
C, multi-step: “What currency is used in Billy Giles' birthplace?”
•
Single-step is cheap but fails multi-hop questions; multi-step is accurate but wasteful on easy ones. Routing gets
both.
Source: Jeong et al. (2024), Adaptive-RAG, NAACL

<!-- slide:34 -->
## Slide 34: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Iterative search: retrieve, check, repeat
8. Agentic RAG
1
Analyse the query
rewrite it; decide if data is needed
2
Retrieve with tools
vector store, database, web or API
3
Generate
draft an answer from the evidence
4
Check the answer
not grounded or relevant? rewrite and loop
Stop rule: cap the loop (e.g. 3 rounds), then reply
“insufficient evidence”.
For multi-step questions the agent searches, reads, and searches again.
Sources: Singh et al. (2025); Yao et al. (2023)

<!-- slide:35 -->
## Slide 35: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Mid-generation revision: Self-RAG
8. Agentic RAG
What if the model could pause mid-answer: “Do I need to look this up? Is my claim supported?”
•
Retrieve only when needed; draft one segment per passage; critique each; keep the best; continue to the next
segment.
Source: Asai et al. (2024), Self-RAG, ICLR

<!-- slide:36 -->
## Slide 36: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Self-RAG: reflection tokens
8. Agentic RAG
The model writes its own review notes, as special tokens, while it answers.
Token
Question it answers
Values
[Retrieve]
Should I retrieve now?
yes / no / continue
[IsREL]
Is this passage relevant?
relevant / irrelevant
[IsSUP]
Does the passage support my output?
fully / partially / no support
[IsUSE]
How useful is the output?
5 (best) … 1
Segment score (beam search)
G ∈{IsREL, IsSUP, IsUSE}; weights w are set at inference
time.
•
A critic model labels training data offline; the
generator then learns to emit the tokens itself, so
inference uses one model.
•
7B/13B Self-RAG beat ChatGPT and retrieval-
augmented Llama2-chat on open-domain QA,
reasoning and fact verification.
Source: Asai et al. (2024), Self-RAG, ICLR

<!-- slide:37 -->
## Slide 37: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Corrective RAG (CRAG)
8. Agentic RAG
Before generating, grade the evidence. If it is bad, go and get better evidence.
A lightweight retrieval evaluator (T5-large,
0.77B) scores each retrieved document, then
picks one of three actions.
Verdict
Action
Correct
(high score)
refine: decompose → filter →
recompose
Incorrect
(low score)
discard; rewrite query; web search
Ambiguous
do both and combine
Source: Yan et al. (2024), Corrective RAG, arXiv:2401.15884

<!-- slide:38 -->
## Slide 38: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Beyond the basics: the RAG family
Baseline
•
Naive dense RAG
•
Hybrid RAG (dense + sparse)
Query-enhanced
•
HyDE
•
Adaptive-RAG (routing)
Self-correcting
•
Self-RAG
•
CRAG
Hierarchical & graph
•
RAPTOR
•
GraphRAG
Agentic
•
Agentic RAG
•
Speculative RAG
Frontier
•
Multimodal (ColPali)
•
RL-trained search (Search-R1)
9. Beyond & revision
Vectorless RAG (e.g. PageIndex): an LLM navigates a document's table-of-contents tree instead of vector search.
Where to go next: each variant changes one stage of the same pipeline.
Sources: Sarthi et al. (2024); Edge et al. (2024); Wang et al. (2025); Faysse et al. (2025); Jin et al. (2025); VectifyAI (2025)

<!-- slide:39 -->
## Slide 39: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

Revision: key takeaways
9. Beyond & revision
Back to Ravi: his assistant now finds, cites, checks, and knows when to search again.
1
Open the book
LLMs predict; RAG adds retrieved evidence
at query time.
2
Chunk with care
size, overlap and structure decide what can
be found.
3
Retrieve wide, rank narrow
hybrid BM25 + dense, fused by RRF, then
rerank.
4
Ground and cite
rules, metadata, best chunk first; verify
citations.
5
Debug by stage
wrong evidence = retrieval bug; ignored
evidence = prompt bug.
6
Agentic only when needed
route, iterate, self-check, and cap the steps.
Sources: T1: Mallahyari, RAG pipeline chapters; Lewis et al. (2020); Karpukhin et al. (2020)

<!-- slide:40 -->
## Slide 40: BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956

References
Textbooks
T1: Mallahyari. RAG pipeline chapters (course textbook).
Kimothi, A. (2025). A Simple Guide to Retrieval Augmented Generation. Manning.
Alammar, J., & Grootendorst, M. (2024). Hands-On Large Language Models, Ch.
8. O'Reilly.
Core papers (R2)
Lewis, P., et al. (2020). Retrieval-augmented generation for knowledge-intensive
NLP tasks. NeurIPS.
Karpukhin, V., et al. (2020). Dense passage retrieval for open-domain question
answering. EMNLP.
Retrieval and ranking
Spärck Jones, K. (1972). A statistical interpretation of term specificity. J.
Documentation 28(1).
Robertson, S., & Zaragoza, H. (2009). The probabilistic relevance framework:
BM25 and beyond. FnTIR 3(4).
Cormack, G., Clarke, C., & Büttcher, S. (2009). Reciprocal rank fusion. SIGIR.
Johnson, J., Douze, M., & Jégou, H. (2019). Billion-scale similarity search with
GPUs. IEEE Trans. Big Data.
Malkov, Y., & Yashunin, D. (2020). HNSW graphs for approximate nearest
neighbour search. IEEE TPAMI.
Reimers, N., & Gurevych, I. (2019). Sentence-BERT. EMNLP-IJCNLP.
Nogueira, R., & Cho, K. (2019). Passage re-ranking with BERT. arXiv:1901.04085.
Grounding and LLM behaviour
Ji, Z., et al. (2023). Survey of hallucination in natural language generation. ACM
Comput. Surv. 55(12).
Liu, N. F., et al. (2024). Lost in the middle: How language models use long
contexts. TACL 12.
Gao, T., et al. (2023). Enabling large language models to generate text with
citations. EMNLP.
Gao, Y., et al. (2023). Retrieval-augmented generation for LLMs: A survey.
arXiv:2312.10997.
OpenAI (2025). GPT-4.1 model documentation. platform.openai.com.
Advanced and agentic RAG
Gao, L., et al. (2023). Precise zero-shot dense retrieval without relevance labels
(HyDE). ACL.
Jeong, S., et al. (2024). Adaptive-RAG. NAACL.
Asai, A., et al. (2024). Self-RAG: Learning to retrieve, generate, and critique. ICLR.
Yan, S.-Q., et al. (2024). Corrective retrieval augmented generation.
arXiv:2401.15884.
Singh, A., et al. (2025). Agentic retrieval-augmented generation: A survey.
arXiv:2501.09136.
Yao, S., et al. (2023). ReAct: Synergizing reasoning and acting in language models.
ICLR.
Further: Sarthi et al. (2024) RAPTOR, ICLR; Edge et al. (2024) GraphRAG,
arXiv:2404.16130; Wang et al. (2025) Speculative RAG, ICLR; Faysse et al. (2025)
ColPali, ICLR; Jin et al. (2025) Search-R1, arXiv:2503.09516; VectifyAI (2025)
PageIndex.
