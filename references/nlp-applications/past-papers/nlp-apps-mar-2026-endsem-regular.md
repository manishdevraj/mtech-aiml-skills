---
source: NLP Apps - Mar 2026 - Endsem Regular.docx
course: nlp-applications
kind: past-papers
module: unspecified
total_pages: 5
ingested_at: 2026-12-15
---

# NLP Apps - Mar 2026 - Endsem Regular

<!-- page:1 -->
## Page 1

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
First Semester 2025-2026
M.Tech. in AIML
End-Semester Test
(EC-2 Regular Paper)
Course No. 		:  AIML* ZG519
Course Title 		:  Natural Language Processing Applications
Nature of Exam	 	:  Open Book
Weightage 		: 30%
Duration 		: 2.5 hours
Date of Exam 		: 1st March 2026
Note to Students:
Please follow all the Instructions to Candidates given on the cover page of the answer book.
All parts of a question should be answered consecutively. Each answer should start from a fresh page.
Assumptions made if any, should be stated clearly at the beginning of your answer.

<!-- page:2 -->
## Page 2: Question 1: [3+1+1+1=6 Marks]

Problem Statement: A Statistical Machine Translation system is being developed for English-French translation using IBM Model 1. You are given the following parallel corpus.
Parallel Corpus:
English: "The boy plays" → French: "Le garçon joue"
English: "The ball rolls" → French: "La balle roule"
English: "Boy kicks ball" → French: "Garçon frappe balle"
Parameters:
Vocabulary: English (6 unique words), French (7 unique words).
Assumption: Assume no NULL word alignment.
Initial probabilities: Initialize p (f∣e), p (f|e), p (f∣e) uniformly for all pairs.
Since there are 7 French words, p (f∣e) =1/7, p (f|e) = 1/7, p (f∣e) =1/7 for all word pairs.
Tasks:
a) For Sentence 1 ("The boy plays" → "Le garçon joue"):
Calculate the alignment probabilities P(aj ∣e,f), P(a_j|e,f) , P(aj ​∣e,f) for this sentence after the first E-step, where aja_j aj​ denotes the source position aligned to target position jj j.
Calculate the updated translation probability
p(garcon boy)p(garç, on|boy) p(garc¸​on∣boy) after the first M-step.
(Note: You must collect counts from all relevant sentences in the corpus to perform this update). [3 marks]
b) Consider a simplified parallel corpus: English "big ball" → Spanish "pelota grande".
Starting with uniform translation probabilities p(f∣e)=0.5, p (f|e) = 0.5, p (f∣e)=0.5 for all pairs in the vocabulary {big, ball} × {pelota, grande}:
E-Step [1 mark]: Calculate alignment posterior probabilities P(aj∣e,f)P(a_j|e,f) P(aj​∣e,f) for all target positions j∈{1,2},j in {1,2}, j∈{1,2}.
M-Step [1 mark]: Update the translation probability p(pelota∣ball)p(pelota|ball}) p(pelota∣ball).
Analysis [1 mark]: Does IBM Model 1 penalize the "swapped" word order in Spanish (Adjective-Noun vs Noun-Adjective)? Briefly explain why or why not based on the model's assumption about alignment probabilities.

<!-- page:3 -->
## Page 3: Question 2: [2+2+3+1=8 Marks]

a) A financial Knowledge Graph contains 25,000 entities (stocks, companies, currencies) with an entity linking accuracy of 82%. If a user query identifies 4 distinct financial entities, calculate the expected number of entities that will be correctly linked. Name one specific application of Knowledge Graphs in fraud detection systems. [2 marks]
b) You are developing an English-Hindi NMT system for a banking chatbot using a Transformer architecture. The system must handle "Hinglish" (code-mixed Hindi-English) commonly used by customers.
Hinglish Input: "Mera loan-ka status kya hai?" (What is the status of my loan?)
English Translation: "What is my loan status?"
System Specifications:
Model: Transformer (6-layer encoder-decoder)
Tokenizer: BPE (Byte Pair Encoding) with 30k merge operations
Training Data: Samantar Corpus (Parallel English-Hindi)
Evaluation: BLEU Score
Tasks:
Tokenization & Code-Mixing [2 marks]:
The input contains the code-mixed token "loan-ka" (English root "loan" + Hindi suffix "-ka").
Analyze why a standard English dictionary-based tokenizer would fail here. Explain how the BPE (Byte Pair Encoding) algorithm would likely segment this token to allow the model to translate it correctly, even if "loan-ka" was never seen during training.
Calculate the BLEU score for the following translation output. [3 marks]:
Reference sentence: “Check account balance”
Candidate sentence: “Check the balance”
Answer the following:
a) Unigram Precision (1 mark)
 Count the number of matching unigrams between the reference and the candidate sentence, and compute the unigram precision (p1)
b) Bigram Precision (1 mark)
 Count the number of matching bigrams between the reference and the candidate sentence, and compute the bigram precision (p2).
c) Final BLEU Score (1 mark)
 Apply brevity penalty and calculate final score using geometric mean. Assume the Brevity Penalty (BP) = 1.0.
When translating "The nurse is here" from English to French, the model defaults to the feminine form (L'infirmière) and for "The doctor is here" it defaults to the masculine form (Le médecin). What is this phenomenon called in Machine Translation systems? [1 mark]

<!-- page:4 -->
## Page 4: Question 3 (4+4=8 Marks)

Scenario: You are evaluating an NLP pipeline designed to extract competitive intelligence from pharmaceutical news. Compare the system's output against the gold standard provided below.
News Article Excerpt:
"Basel, Switzerland – On March 10, 2025, PharmaFlow Ltd. announced that the FDA approved its new oncology drug, 'Zylora'. Lead researcher Dr. Aris Thorne confirmed that production will scale up at their Lyon facility. Zylora is projected to treat 200,000 patients annually by 2027."
1. Prototype System Output:
NER:
March 10, 2025 (DATE)
PharmaFlow Ltd. (ORGANIZATION)
FDA (ORGANIZATION)
Zylora (PRODUCT)
Aris Thorne (ORGANIZATION)
200,000 (NUMBER)
EE/RE:
(Drug_Approval, PharmaFlow Ltd., Zylora, March 10, 2025)
(Facility_Location, PharmaFlow Ltd., Basel)
2. Gold Standard (Human Annotations):
NER:
Basel (LOCATION)
March 10, 2025 (DATE)
PharmaFlow Ltd. (ORGANIZATION)
FDA (ORGANIZATION)
Zylora (PRODUCT)
Aris Thorne (PERSON)
Lyon (LOCATION)
200,000 (NUMBER)
2027 (DATE)
EE/RE:
(Drug_Approval, PharmaFlow Ltd., Zylora, March 10, 2025)
(Facility_Location, PharmaFlow Ltd., Lyon)
(Market_Projection, Zylora, 200,000, by 2027)
Task:
Part A: Calculate Precision, Recall, and F1-score for NER. (Exact match for span and type required). [4 marks]
Part B: Calculate Precision, Recall, and F1-score for EE/RE. (Exact match for type and all arguments required). [4 marks]

<!-- page:5 -->
## Page 5: Question 4: (2+4+2=8 Marks)

Scenario: You are building a Naive Bayes classifier for customer support tickets to detect "Urgent" vs. "Routine" requests.
Review Text (D): "not fast service"
1. Given Probabilities:
P(Class): * P(Urgent) = 0.3
P(Routine) = 0.7
P(Word|Class):
P(fast|Urgent) = 0.10
P(fast|Routine) = 0.02
P(service|Urgent) = 0.05
P(service|Routine) = 0.06
P(NOT_fast|Urgent) = 0.12
P(NOT_fast|Routine) = 0.01
2. Negation Rule:
Prepend "NOT_" to words following "not" until the next punctuation.
Task:
Identify the effective tokens after applying the Negation Rule. [2 marks]
Calculate the unnormalized posterior probability (score) for Urgent and Routine. [4 marks]
Determine the final classification. [2 marks]
