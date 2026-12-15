---
subject: nlp-applications
source_type: past_papers
original_file: "raw_sources/nlp-applications/electives/Past Question Papers/NLP Apps - Jun 2026 - Midsem Regular Set 2.doc"
sha256: f68723c3eb56dde2e2ae7698d1c7d35a7842e7b41b1efcff0f4dcb70991a2994
page_count: 1
---

# NLP Apps - Jun 2026 - Midsem Regular Set 2

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
First / Second Semester 2026-2027

Mid-Semester Test
(EC-2 Regular)


Course No.       :  AIMLCZG19

Course Title           :  NLP Applications
Nature of Exam   : Closed Book
Weightage        : 30%
Duration         : 2 Hours
Date of Exam           :  21st June 2026 (FN)
Note to Students:
1. Please follow all the Instructions to Candidates given on the cover page
of the answer book.
2. All parts of a question should be answered consecutively. Each answer
should start from a fresh page.
3. Assumptions made if any, should be stated clearly at the beginning of
your answer.

1.       [2+2+2 = 6 Marks]
Use case: Sports commentary and analysis often involve real-time input  from
fans and analysts, which can be prone to  spelling  and  grammatical  errors
due to the fast-paced nature of the content creation. Implementing  a  spell
checker and grammar correction system that can handle the nuances of  sports
terminology  and  the  informal  language  used  by  fans  is  crucial   for
maintaining the credibility and readability of the commentary. For  example,
correcting, "The  pitchr  threw  a  fast  ball"  to  "The  pitcher  threw  a
fastball" improves the clarity and professionalism of the sports analysis.
a) Discuss the importance  of  recall  in  a  spell  checker  for  sports
commentary. How might missing a correction  affect  the  understanding
and engagement of the audience? Should the system prioritize precision
or recall?

b) Classify and discuss the implications of  different  types  of  errors
(Non-word errors, Real-word errors, Syntactic errors) in below  sports
commentary:

i. "The quarterback throwed the ball thier"

ii. "The game was won by the visiting team, they  where  very  happy  with
pitchr".

c) Which of the below is best suitable for the given scenario? State  the
limitation of the identified best technique in  no  more  three  well-
articulated sentence.

i. Edit Distance
ii. Soundex


2. [2+2+2=6 Marks]
A multinational healthcare company wants to build an AI-powered
knowledge assistant for its employees. The assistant must answer
questions from policy documents, connect information across medical
entities (drugs, diseases, and treatments), and handle complex queries
requiring multiple information sources and reasoning.

Explain how Naïve RAG, Graph RAG, and Agentic RAG can be used in this
scenario. Compare the suitability of the three approaches.

3.  [1 + 1 + 1 + 1 + 2 = 6 Marks]

A RAG-based HR assistant "AskHR" is asked: "Can I carry forward unused
leave days to the next year?" The retriever fetches the top-5 chunks, and
the generator produces a final answer. You are given:

Retriever output:
• Of the 5 retrieved chunks, only 2 are judged relevant to the query
(the other 3 are off-topic).

Ground-truth answer contains 4 atomic claims (GT-C1 … GT-C4).
Of these 4 GT claims, 3 are supported by content found in the retrieved
chunks; 1 GT claim is missing from the retrieved context.

Generated answer contains 5 atomic claims (A-C1 … A-C5).
• 3 of these (A-C1, A-C2, A-C3) are supported by the retrieved context.
• 2 of these (A-C4, A-C5) are NOT supported by the retrieved context
(the generator fabricated them).

Answer Relevance evaluation:
An LLM-as-judge generates 4 hypothetical questions back from the generated
answer and compares each to the original user query using cosine
similarity. The similarities obtained are: 0.92, 0.88, 0.85 and 0.71.

RAGAS metric definitions (use these formulas):
• Context Precision = (Relevant chunks retrieved) / (Total chunks
retrieved)
• Context Recall = (GT claims supported by retrieved context) / (Total
GT claims)
• Faithfulness = (Answer claims supported by retrieved context) / (Total
answer claims)
• Answer Relevance = mean cosine similarity of generated questions with
the original user query
• Hallucination Rate = (Unsupported answer claims) / (Total answer
claims)

Tasks:
A. Compute Context Precision. (1 mark)
B. Compute Context Recall. (1 mark)
C. Compute Faithfulness of the generated answer. (1 mark)
D. Compute Answer Relevance. (1 mark)
E. Compute the Hallucination Rate (fraction of unsupported claims in the
answer). Identify the WEAKEST RAGAS metric and state in one line ONE
concrete pipeline fix (retriever-side OR generator-side) that targets it.
(2 marks)

4.       [6 Marks]
A RAG-based customer support bot for an e-commerce company is
evaluated. BLEU score = 0.22, BERTScore = 0.78, Hallucination Rate =
18%, Task Success Rate = 62%, CSAT = 3.2/5. Analyze these results:
i) What is the most critical problem to fix first? (2
marks)
ii) What does the gap between BERTScore (0.78) and BLEU
(0.22) indicate? (1 mark)
iii) Compare dense retrieval (bi-encoder) vs. sparse
retrieval (BM25/TF-IDF) vs. hybrid retrieval.
(3 Marks)


5. [6 Marks]
Part One: (2 marks)


What is VADER Lexicon-Based Sentiment Analysis?. Discuss any one or
two advantages and one or  two disadvantages of the approach.


Part Two: (4 marks)


Review the text
The camera is excellent.
The display is very good.
The battery life is not good.
The phone is expensive.


VADER_LEXICON = {
"amazing": 3,
"excellent": 3,
"good": 2,
"smooth": 2,
"poor": -2,
"terrible": -3,
"expensive": -2,
"disappointing": -3
}


The system applies the following rules:


Intensifier Rule : multiplies the sentiment score by 1.5
Negation Rule : reverses the polarity of the sentiment word
immediately following it.


Calculate:


1. The sentiment score of each sentiment-bearing phrase.
2. The overall sentiment score of the review.
3. The final sentiment classification using:
Score > 1         → Positive
-1 ≤ Score ≤ 1 → Neutral
Score < -1       → Negative

***********


-----------------------
No. of Pages        =  3

No. of Questions =  5
