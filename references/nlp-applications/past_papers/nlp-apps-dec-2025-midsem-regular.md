---
subject: nlp-applications
source_type: past_papers
original_file: "raw_sources/nlp-applications/electives/Past Question Papers/NLP Apps - Dec 2025 - Midsem Regular.docx"
sha256: 2fcbb04c0e86b94ab8e5cea132df2f26d5bd706a83f9864bc6b1c59d5ccbbb49
page_count: 1
---

# NLP Apps - Dec 2025 - Midsem Regular

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
First Semester 2025-2026
M.Tech. in AIML
Mid-Semester Test
(EC-2 Regular Paper)
Course No. 		:  AIML* ZG519
Course Title 		:  Natural Language Processing Applications
Nature of Exam 	:  Closed Book
Weightage 		: 30%
Duration 		: 2 Hours
Date of Exam 		:  21st Dec 2025
Note to Students:
Please follow all the Instructions to Candidates given on the cover page of the answer book.
All parts of a question should be answered consecutively. Each answer should start from a fresh page.
Assumptions made if any, should be stated clearly at the beginning of your answer.
Question 1 [2+3+2=7 Marks]
Consider the following text:
"The commitee recieved an excellant response from participents in the survay"
Identify the types of spelling errors present in the text and classify them according to spell checker categories. (2 marks)
Using the noisy channel model approach, show how you would correct the word "recieved". Show the steps including candidate generation and probability calculation. (3 marks)
Given Data for Part B:
Language Model Probabilities										Channel Model Probabilities:
For the word "commitee", explain how statistical and rule-based methods could be combined to detect and correct this error. (2 marks)
Question 2 [3+5 = 8 Marks]
A customer support system processes 8,000 daily tickets across three languages: English (55%), German (30%), and Italian (15%).
Accuracy rates:
Named Entity Recognition (NER): English 82%, German 76%, Italian 70%
Text Classification: English 90%, German 83%, Italian 78%
Calculate:
Total correct Named Entity Recognition results per day (1.5 marks)
Current overall Text Classification accuracy and the improvement needed to reach an 87% target (1.5 marks)
A grammar checking system analyzes 6,000 technical reports and identifies the following:
Calculate:
Number of errors detected and corrected for each error type (2 marks)
If Subject-Verb Agreement detection improves to 88% and correction to 82%, find the additional corrections achieved (1.5 marks)
Which error type needs the most ML training based on potential improvement in correction rate? Justify your answer. (1.5 marks)
Question 3 (4+4=8 Marks)
A hospital is deploying a Question Answering system to help junior clinicians quickly find authoritative medical facts from a corpus of textbooks, clinical guidelines and imaging reports. The goal is fast, accurate answers during ward rounds — so both answer correctness and ranking matter. They test System A and System B on these clinical questions:
Questions:
● Q1: What is the medical term for high blood glucose?
● Q2: Which imaging test is the gold-standard for diagnosing pulmonary embolism?
Correct Answers (one correct answer each):
● A1: Hyperglycaemia (Hyperglycemia)
● A2: CT pulmonary angiography (CTPA)
System A retrieved (ranked top → bottom):
A1: Elevated blood sugar, Hyperglycaemia, Diabetes mellitus
A2: Ventilation-perfusion (V/Q) scan, CT pulmonary angiography, Chest X-ray
System B retrieved (ranked top → bottom):
A1: Diabetes mellitus, Hyperglycaemia, Fasting glucose
A2: CT pulmonary angiography, Pulmonary angiogram (conventional), Chest X-ray
Compute MRR (Mean Reciprocal Rank) for System A and System B for the two questions (2 marks). Show step-by-step calculation. (Assume the correct answer appears somewhere in the retrieved list for each question; if multiple synonyms appear, treat any item matching the correct canonical answer as correct.)
Compute F1-score for classification performance where a system is considered to have returned the right answer if the correct answer appears in the top-k results.; show the precision, recall and F1 for each system at both k =1 (1 mark).
Give a final recommendation: which QA system is better for the clinical setting? Justify based on score trade-offs (accuracy vs ranking).
Provide step-by-step computation and clearly state any assumptions (e.g., synonym matching, case insensitivity, how you treat partial matches).
A hospital’s conversational agent is a task-oriented chatbot used for outpatient appointment booking and triage. A user asks:
“Average inpatient stay and maximum for elective laparoscopic cholecystectomy?”
The bot replies: “~6 days average, max 14 days.”
True hospital statistics are average 2.5 days, max 7 days.
Identify the hallucinations or incorrect items in the bot’s reply and suggest at least 3 concrete methods to reduce such errors in a clinical chatbot (1 mark).
The system must extract four distinct slots from patient booking utterances: PATIENT_NAME, SYMPTOM, APPOINTMENT_DATE, APPOINTMENT_TIME.
“Please book an urgent appointment for Priya Kapoor with Dr. Rao for severe abdominal pain on 15th June 2025 at 2:00 pm.”
System’s Extracted Slot Values:
● PATIENT_NAME: Priya Kapoor
● SYMPTOM: abdominal pain (severity word "severe" omitted)
● APPOINTMENT_DATE: 15th June 2025
● APPOINTMENT_TIME: 14:00 (time captured but no AM/PM tag)
Calculate the Slot Error Rate (SER) for this utterance and show the required IOB/BIO tag count assuming tokenization into these tokens: (3 Marks)
["Please","book","an","urgent","appointment","for","Priya","Kapoor","with","Dr.", "Rao","for","severe","abdominal","pain","on","15th","June","2025","at","2:00","pm","."]
Question 4 [4+3=7 marks]
Design a knowledge graph for a conversational AI system in the energy domain to answer questions related to renewable energy sources (4 Marks)
"What are the available solar power plants in a given region?"
"What is the total energy output of wind turbines in a specific area?"
Considering the dynamic nature of energy production and consumption, what types of data in the knowledge graph would be static, dynamic, and active, and how would they be updated and maintained to ensure the accuracy and relevance of the information provided by the conversational AI system? (3 Marks)

| Error → Correct | Edit Type | P(x\|w) |
| --- | --- | --- |
| recieved → received | transposition of 'ei' | 0.0004 |
| recieved → receive | deletion of 'd' | 0.0002 |
| recieved → receiver | substitution + deletion | 0.00006 |
| recieved → deceived | Substitution | 0.00003 |


| Word | Frequency | P(word) |
| --- | --- | --- |
| received | 12,340 | 0.0000247 |
| receive | 9,870 | 0.0000197 |
| receiver | 4,560 | 0.0000091 |
| deceived | 2,130 | 0.0000043 |


| Error Type | Frequency % | Detection % | Correction % |
| --- | --- | --- | --- |
| Subject-Verb Agreement | 18 | 72 | 68 |
| Article Usage | 10 | 78 | 70 |
| Tense Consistency | 14 | 65 | 60 |
| Word Order | 22 | 68 | 62 |
