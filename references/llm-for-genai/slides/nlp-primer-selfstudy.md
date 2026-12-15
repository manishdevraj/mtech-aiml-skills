---
source: NLP_Primer_SelfStudy.pptx
course: llm-for-genai
kind: slides
module: unspecified
total_slides: 13
ingested_at: 2026-12-15
---

# NLP_Primer_SelfStudy

<!-- slide:1 -->
## Slide 1

Dr. Monali Mavani
Large Language Models for Generative AI
AIML* ZG536

<!-- slide:2 -->
## Slide 2

Large Language Models for Generative AI
The content for these slides has been obtained from books and various other source on the Internet
I here by acknowledge all the contributors for their material and inputs.
I have provided source information wherever necessary
I have added and modified the content to suit the requirements of the course
Disclaimer and Acknowledgement

<!-- slide:3 -->
## Slide 3

NLP primer for this course
SELF-STUDY
No NLP background? Read these slides. Each term is explained with an example and why it matters for LLMs.
Text → numbers
Corpus · Token · Tokenization · Vocabulary · OOV · One-hot vector · Embedding · Static vs contextual embedding · Cosine similarity · Semantic similarity
How LMs work
Language model · Autoregressive · Encoder-decoder (seq2seq) · Encoder-only · Decoder-only
What LLMs are used for
NLU vs NLG · Text classification · NER · POS tagging · Machine translation · Summarization · Question answering
3

<!-- slide:4 -->
## Slide 4

Text basics: corpus, token, tokenization
SELF-STUDY
Before a model can learn from text, the text must be collected and cut into units
Corpus
A large collection of text used to train or study a model. Corpora for LLMs mix web pages, books, code, papers and conversations, and are filtered and de-duplicated before use.
Example
Llama 3 pre-training
≈ 15 trillion tokens
Why it matters for LLMs: Model quality is largely set by corpus quality and coverage. A model rarely knows what its corpus lacked.
Token
The basic unit a model reads and writes. A token can be a whole word, part of a word, a punctuation mark or even a single byte. Models count everything in tokens, not words.
Example
"unhappiness!"
→ un | happi | ness | !
(4 tokens)
Why it matters for LLMs: Context length, API price and speed are all measured in tokens.
Tokenization
The process of splitting text into tokens and mapping each to an integer ID. Modern LLMs use byte-level BPE, which learns frequent pieces from the corpus.
Example
"hug" → [104, 117, 103]
→ merges → [257]
Why it matters for LLMs: The same sentence can cost very different numbers of tokens on different models, especially for Hindi or code.
4

<!-- slide:5 -->
## Slide 5

Vocabulary and OOV words
SELF-STUDY
Every model has a fixed list of tokens it can read and produce
Vocabulary (|V|)
The complete, fixed set of tokens a model knows, each with an integer ID. It is decided when the tokenizer is trained and cannot change afterwards without retraining. |V| is the vocabulary size.
Example
Llama 3: |V| = 128,256
Qwen3: |V| ≈ 151,669
Gemma 3: |V| = 262,144
Why it matters for LLMs: |V| sets the size of the embedding table and the output layer. A larger |V| means fewer tokens per sentence but more parameters.
OOV (out-of-vocabulary)
A word the model's vocabulary does not contain. Older word-level models replaced such words with a single [UNK] token and lost their meaning entirely.
Example
word-level: "Transformerify" → [UNK]
subword: Transformer | ify
byte-level: never [UNK]
Why it matters for LLMs: Byte-level BPE removes OOV: any new word, name or emoji is split into known pieces, just at a higher token cost.
5

<!-- slide:6 -->
## Slide 6

Representing tokens as vectors
SELF-STUDY
Neural networks need numbers. Two ways to turn a token ID into a vector
One-hot vector
A vector of length |V| that is all zeros except a single 1 at the token's ID. It identifies a token but says nothing about meaning: every pair of words is equally different.
Example
vocab: [brown, dog, fox, jumps]
"fox" → [0, 0, 1, 0]
Why it matters for LLMs: Too large (|V| = 128K) and meaningless on its own. It is only a conceptual step: one-hot × E selects a row of the embedding matrix.
Embedding
A short, dense vector of learned numbers (length d) that represents a token. The values start random and are trained so that tokens used in similar ways end up with similar vectors.
Example
"fox" → [1.28, −0.20, −0.16, …]
Llama 3 8B: d = 4096
E = |V| × d ≈ 525M params
Why it matters for LLMs: Embeddings are the model's input. Everything the Transformer does starts from these vectors.
6

<!-- slide:7 -->
## Slide 7

Static vs contextual embeddings
SELF-STUDY
Does a word get the same vector everywhere, or one that depends on the sentence?
Static embedding
One fixed vector per word, whatever the sentence. Learned by older models such as word2vec and GloVe from which words appear near each other.
Example
"bank" in "river bank"
"bank" in "bank loan"
→ the same vector
Why it matters for LLMs: Cannot separate meanings of the same word. Still the starting point: an LLM's input embedding table is static.
Contextual embedding
A vector that depends on the surrounding words. Each Transformer layer mixes in information from the other tokens through attention, so the same word ends up with different vectors in different sentences.
Example
"bank" (river) → v1
"bank" (money) → v2
v1 ≠ v2
Why it matters for LLMs: This is what makes LLMs understand context. The hidden states inside an LLM are contextual embeddings.
7

<!-- slide:8 -->
## Slide 8

Measuring similarity between texts
SELF-STUDY
Once text is a vector, closeness in meaning becomes a geometry question
Cosine similarity
Measures the angle between two vectors, ignoring their length: cos θ = (a · b) / (|a| |b|). Ranges from −1 (opposite) through 0 (unrelated) to 1 (same direction).
Example
sim(king, queen) ≈ high
sim(king, banana) ≈ low
Why it matters for LLMs: The standard score for comparing embeddings in search and retrieval.
Semantic similarity
How close two pieces of text are in meaning, even with no shared words. Computed by embedding both texts and taking their cosine similarity.
Example
"How do I reset my password?"
"I forgot my login details"
→ high similarity, few shared words
Why it matters for LLMs: The basis of RAG: find the documents most similar in meaning to the user's question, then give them to the LLM.
8

<!-- slide:9 -->
## Slide 9

Language models and autoregression
SELF-STUDY
The core idea behind every LLM
Language model (LM)
A model that assigns probabilities to sequences of tokens, or equivalently gives a probability distribution over the next token given the previous ones.
Example
P("sidewalk" | "…standing on the") = high
P("banana" | "…standing on the") = low
Why it matters for LLMs: An LLM is exactly this, at large scale: a next-token probability model trained on trillions of tokens.
Autoregressive
Generating one token at a time, where each new token is appended to the input and used to predict the next one. Output is produced left to right.
Example
"So long and thanks for"
→ "all" → "the" → "fish"
(each step sees the previous output)
Why it matters for LLMs: Explains why output streams word by word and why long answers are slow: one model pass per generated token.
9

<!-- slide:10 -->
## Slide 10

Transformer architecture families
SELF-STUDY
Three ways to arrange the Transformer, each suited to different tasks
Encoder-decoder (seq2seq)
An encoder reads the whole input; a decoder then generates the output while looking back at the encoder. Built for input → output transformations.
Example
original Transformer (2017)
T5, BART
English → Hindi
Why it matters for LLMs: Strong for translation and summarization, but less common for today's chat LLMs.
Encoder-only
Reads the full text in both directions at once and produces contextual embeddings. It does not generate text.
Example
BERT, RoBERTa
sentiment, NER,
embedding models
Why it matters for LLMs: Still used for classification and for the embedding models behind RAG search.
Decoder-only
Reads left to right and predicts the next token; each token can only see earlier tokens. Generates text autoregressively.
Example
GPT, Llama 3,
Qwen3, DeepSeek-V3
Why it matters for LLMs: The design of almost all modern LLMs and the focus of this course.
10

<!-- slide:11 -->
## Slide 11

Understanding vs generating text
SELF-STUDY
Two broad families of NLP tasks
NLU vs NLG
Natural Language Understanding extracts meaning from text (labels, entities, intent). Natural Language Generation produces new text (answers, summaries, code).
Example
NLU: "Is this review positive?"
NLG: "Write a reply to this review."
Why it matters for LLMs: LLMs are generators, but they handle NLU too by generating the answer, e.g. the word "positive".
Text classification
Assigning a label from a fixed set to a whole piece of text. The most common NLU task in industry.
Example
sentiment: positive / negative
email: spam / not spam
ticket: billing / technical
Why it matters for LLMs: With LLMs, done by prompting: compare P("positive" | prompt) with P("negative" | prompt), with no task-specific model.
11

<!-- slide:12 -->
## Slide 12

Word-level labelling tasks
SELF-STUDY
Tasks that label individual words or spans, not the whole text
NER (named entity recognition)
Finding names of real-world things in text and labelling their type: person, organisation, location, date, amount and so on.
Example
[Charles Darwin]PERSON published in
[London]LOCATION in [1859]DATE
Why it matters for LLMs: Used to extract structured data from documents (invoices, contracts, reports). LLMs do it with prompts plus structured (JSON) output.
POS tagging (part of speech)
Labelling each word with its grammatical role: noun, verb, adjective and so on. The same word can take different tags in different sentences.
Example
The/DET fox/NOUN jumps/VERB
"book" a flight → VERB
read a "book" → NOUN
Why it matters for LLMs: A classic NLP building block. LLMs learn this grammar implicitly, but it helps to understand how text is analysed.
12

<!-- slide:13 -->
## Slide 13

Generation tasks
SELF-STUDY
Tasks where the output is new text
Machine translation
Converting text from one language to another while keeping its meaning.
Example
EN: "Where is the station?"
HI: "स्टेशन कहाँ है?"
Why it matters for LLMs: Once needed dedicated seq2seq models; now done by general LLMs, with quality depending on how much of each language was in the corpus.
Summarization
Producing a shorter text that keeps the key points of a longer one.
Example
10-page report
→ 5-bullet summary
Why it matters for LLMs: A top enterprise use of LLMs; limited by the context window and checked for faithfulness to the source.
Question answering (QA)
Answering a question in natural language, from the model's own knowledge or from supplied documents.
Example
Q: Who wrote "The Origin
of Species"?
A: Charles Darwin
Why it matters for LLMs: RAG systems are QA over your own documents, adding retrieved context to reduce hallucination.
13
