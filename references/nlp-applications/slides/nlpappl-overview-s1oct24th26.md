---
source: NLPAppl_Overview_S1Oct24th26.pdf
course: nlp-applications
kind: slides
module: unspecified
total_slides: 49
ingested_at: 2026-12-15
---

# NLPAppl_Overview_S1Oct24th26

<!-- slide:1 -->
## Slide 1: BITS Pilani

Pilani Campus
BITS Pilani
Pilani Campus
Natural Language Processing
Applications
Dr. Chetana Gavankar, Ph.D,
IIT Bombay-Monash University Australia
Chetana.gavankar@pilani.bits-pilani.ac.in

<!-- slide:2 -->
## Slide 2: BITS Pilani

Pilani Campus
Session 1
These slides are prepared by the instructor, with grateful
acknowledgement of James Allen and many others who made their
course materials freely available online.

<!-- slide:3 -->
## Slide 3: BITS Pilani, Pilani Campus

• Objective of course
• What will we learn in this course?
• Text books and Reference books
• Evaluation Plan
• Application areas of Natural Language
Processing
Session Content

<!-- slide:4 -->
## Slide 4: Objective of course

Identify and describe algorithms for real life NLP Applications
CO1
Demonstrate understanding of algorithms by using different NLP tools
CO2
Apply NLP techniques in state of art applications like Machine
Translation, Information Extraction including Named entity recognition
and Relation extraction
CO3
Evaluate different approaches of implementing NLP applications along
with ethical considerations
CO4

<!-- slide:5 -->
## Slide 5: BITS Pilani, Pilani Campus


Spellcheckers and Grammar checkers

Question Answering and Conversational AI

Knowledge Graph Applications
-Including RAG variants

Machine Translation

Information Extraction

Sentiment Analysis and Opinion Mining
All applications will be discussed using implementation of Hybrid
approaches of NLP(Statistical, Gen AI, Agentic AI etc.)
Privacy & Ethics in NLP, Scalable & Efficient NLP Systems will also be
discussed
What you will learn in this course
To provide students with the knowledge on designing and applying algorithms for real life NLP Applications
LO1
To give an overview of the major technologies used in NLP and hands-on experience of using such tools
LO2
To apply NLP techniques in state of art applications like Machine Translation, Information Extraction including Named entity recognition
and Relation extraction
LO3
To give students opportunities to sharpen their programming skills for Natural Language Processing applications
LO4

<!-- slide:6 -->
## Slide 6: BITS Pilani, Pilani Campus

Text books and Reference books
Speech and Language processing: An introduction to Natural
Language Processing, Computational Linguistics and speech
Recognition by Daniel Jurafsky and James H. Martin
T1
Manning and Schütze, Foundations of Statistical Natural Language
Processing, MIT Press. Cambridge, MA
R1
Neural Machine Translation by Philipp Koehn
R2
Knowledge Graphs Methodology, Tools and Selected Use Cases by Dieter
Fensel , Umutcan Şimşek, Kevin Angele, Elwin Huaman , Elias Kärle ,
Oleksandra Panasiuk , Ioan Toma, Jürgen Umbrich, and Alexander Wahler,
Springer 2019
R3
Natural Language Toolkit. Bird and Loper, and other developers. Available
for free at: – http://www.nltk.org/
R4

<!-- slide:7 -->
## Slide 7: BITS Pilani, Pilani Campus

Evaluation Plan
Weight
Name
10%
Quiz (best 2 out of 3)
25%
Assignment 1 and 2
30%
Mid-term Exam
35%
End Semester Exam
Please note that the Assignments (Experiential Learning) will also include situated
learning aspect (related to area of work)

<!-- slide:8 -->
## Slide 8: BITS Pilani, Pilani Campus

600.465 - Intro to NLP -
J. Eisner
8
NLP Tasks and Applications
It’s a big world out there
And everyone uses language
Language is a massive, unstructured, global dataset powering real-world applications.
Ubiquity of NL Data: The "Uncharted Territory" Metaphor (The Vintage Map)
Multilinguality & Low-Resource Languages: 1000s of languages and dialects. Real-world applications require global
coverage.
Domain Diversity: biomedical text vs. legal contracts vs. informal social media slang
Bridge Core Tasks to Practical Applications Core Tasks: Tokenization, POS Tag, NER, Parsing, Co- reference Resolution.
NLP App: End-to-end-> MT, IR, Summarization, Dialogue Systems /Agents, Sentiment /Market Analysis.

<!-- slide:9 -->
## Slide 9: BITS Pilani, Pilani Campus

NLP Applications and Difficulty Level

<!-- slide:10 -->
## Slide 10: BITS Pilani, Pilani Campus

Application areas
•
Text-to-Speech & Speech recognition
•
Natural Language Dialogue Interfaces to Databases
•
Information Extraction
•
Document Image Analysis
•
Automatic Summarization (https://pypi.org/project/sumy/)
•
Text Proof-reading – Spelling & Grammar
•
Machine Translation
•
Fake News and Cyberbullying Detection
•
Monitoring Social Media
•
Plagiarism detection
•
Question Answering System (https://haystack.deepset.ai/)
•
Sentiment Analysis (https://aimultiple.com/open-source-sentiment-analysis)
•
Amazon textract
NLP Applications span across domains like Healthcare, Finance, Manufacturing and many more

<!-- slide:11 -->
## Slide 11: BITS Pilani, Pilani Campus

NLP Applications by Industry

<!-- slide:12 -->
## Slide 12: BITS Pilani, Pilani Campus

NLP applications Growth
Primary industries
Top job roles
Key skills required
5-yr
growth.
Application
Tech, Finance,
Healthcare, Legal,
Enterprise SaaS
RAG / GenAI Engineer, LLM
Platform Engineer, AI
Architect
•Vector DBs & semantic search
•LLM integration & prompt engineering
•Embedding models, LangChain
•Agentic / Graph RAG pipelines
40–50%+
RAG
applications
E-commerce, BFSI,
Marketing,
Healthcare
NLP Engineer, Data Scientist
(NLP), AI Analyst, ML
Engineer
•Text classification, BERT fine-tuning
•Aspect & emotion-level analysis
•Real-time stream processing
•Multilingual model evaluation
25–35%
Sentiment
analysis
Healthcare, Legal,
Defense, Finance,
Government
NLP / IE Engineer,
Computational Linguist, AI
Research Scientist
•NER, relation & event extraction
•Knowledge graph construction
•Schema-guided structured output
•Clinical / legal domain expertise
25–35%
Information
extraction
Tech, Government,
E-commerce, Media,
Global Enterprises
MT Engineer, Localisation AI
Engineer, NLP Research
Scientist
•Seq2seq / multilingual transformers
•Domain-adaptive fine-tuning
•Low-resource language handling
•MT evaluation (BLEU, COMET)
20–30%
Machine
translation
EdTech, Publishing,
SaaS, Enterprise
Productivity
NLP Software Engineer, LLM
Evaluator, AI Writing Tool
Developer
•LLM fine-tuning & RLHF
•Error detection & style classification
•AI writing evaluation & red-teaming
•Prompt engineering
15–25%
Grammar
check

<!-- slide:13 -->
## Slide 13: BITS Pilani, Pilani Campus

Spell check
https://languagetool.org/

<!-- slide:14 -->
## Slide 14: BITS Pilani, Pilani Campus

slide courtesy of D. Yarowsky
Spell check and Grammar check

<!-- slide:15 -->
## Slide 15: BITS Pilani, Pilani Campus

Case Study: AI-Powered
Communication Enhancement
Challenges
•Traditional tools often miss contextual errors (e.g., your vs. you're, affect vs.
effect).
•Writers need more than just error correction; they need help communicating
effectively and appropriately for their audience and context.
SOLUTION
•Hybrid Approach: Combines rule-based checks, statistical NLP (analyzing
patterns in vast text data), and advanced DL/Transformers/Agentic AI
•Contextual Understanding: AI models analyze the entire sentence and
surrounding text to detect subtle errors and suggest contextually appropriate
words.
•Beyond Grammar: Employs NLP to analyze tone (e.g., confident, formal,
friendly), suggest improvements for clarity and conciseness, check for
plagiarism, and offer full-sentence rewrites.
•Continuous Learning: Models are constantly updated based on user
interactions and evolving language patterns

<!-- slide:16 -->
## Slide 16: BITS Pilani, Pilani Campus

Case Study: AI-powered Question
Answering (QA) system
• 24/7 Demand, High volume, Long wait times
• Training: The AI was trained to accurately handle
the top 100 most frequent customer questions.
• Integration: The QA chatbot was launched, acting
as the first point of contact for all support
inquiries.
• Handoff): A seamless "handoff" protocol was
created, allowing the bot to escalate complex or
sensitive issues to a live human agent, along with
the full chat history.

<!-- slide:17 -->
## Slide 17: BITS Pilani, Pilani Campus

BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956
Notification Assistant
FAQ Assistant
Contextual  Assistant
AI Assistants

<!-- slide:18 -->
## Slide 18: BITS Pilani, Pilani Campus

BITS Pilani, Deemed to be University under Section 3 of UGC Act, 1956
Personalized Assistant
Autonomous Organization of Assistants
AI Assistants
•
Assistant knows you much more in
detail
•
Quickly checks a few final things before
giving you a quote tailored to your
actual situation.
•
Group of AI assistants that know every
customer personally
•
Eventually run large parts of company
operations—from lead generation over
marketing, sales, HR, or finance

<!-- slide:19 -->
## Slide 19: BITS Pilani, Pilani Campus

Case Study: Automating Customer
Support with NLP Chatbots
• Background
• HDFC Bank, one of India’s largest private sector banks,
was facing increasing customer service demands.
Traditional support channels (phone/email) were
overburdened, resulting in delayed responses and
reduced customer satisfaction.
• Problem
• High customer query volume (especially repetitive
questions)
• Long response times
• High operational costs for customer support
• Solution: EVA – HDFC Bank’s AI Chatbot

<!-- slide:20 -->
## Slide 20: BITS Pilani, Pilani Campus

Case Study: Automating Customer
Support with NLP Chatbots
•
Key NLP Features Used
– Intent recognition: Classifies queries into categories (e.g., account balance, card
issues)
– Named Entity Recognition (NER): Identifies dates, transaction amounts, account
types
– Context management: Maintains conversational state for multi-turn dialogues
– Multilingual support: Handles queries in English and Hindi
•
Outcomes
– Handled over 2.7 million queries in the first year
– Resolved 85% of queries without human intervention
– Reduced average query response time to less than 0.4 seconds
– Improved customer satisfaction and reduced cost-per-query
•
Challenges Faced
– Training the model on diverse and noisy real-world customer data
– Maintaining user trust (transparency and security)
– Escalating complex queries to human agents without losing context

<!-- slide:21 -->
## Slide 21: BITS Pilani, Pilani Campus

Retrieval-Augmented Generation
Core RAG Mechanism
RAG integrates large language models with retrieval from external sources to improve
response accuracy and reduce hallucinations.
Typical RAG Pipeline Steps
The pipeline includes document ingestion, embedding creation, similarity search, and
synthesizing responses.
Enterprise QA Case Study
RAG enables secure, efficient querying of internal knowledge bases, enhancing employee
productivity in enterprises.
Agentic AI Orchestration
Agentic AI autonomously manages when to retrieve or generate content, optimizing user
interactions based on intent.

<!-- slide:22 -->
## Slide 22: BITS Pilani, Pilani Campus

Case study – Knowledge Graph
Applications in Agentic AI
Problem: Large tech company, faced challenges with internal
information access. Key data about projects, teams, expertise,
and documentation was scattered across various internal wikis,
project management tools (like Jira), employee directories, and
shared drives.
Employees spent significant time searching for answers to
complex questions like:
• "Who worked on the authentication module for Project X
and what were the key technical documents?"
• "Which active projects are using Python and are related to
our client Y?"
• "Find the design specification document for the UI redesign
led by A’s team."

<!-- slide:23 -->
## Slide 23: BITS Pilani, Pilani Campus

Enterprise Knowledge Graph
(EKG) Construction
Data Sources: Internal Wiki, Jira, HR Database, Code Repositories
(metadata), Document Management System.
Entities: Employee, Project, Team, Document, Skill, Client, CodeModule.
Relationships: WORKS_ON (Employee -> Project),
MEMBER_OF (Employee -> Team), AUTHORED (Employee -> Document),
RELATED_TO (Project -> Document), HAS_SKILL (Employee -> Skill),
SERVES_CLIENT (Project -> Client), IMPLEMENTS (CodeModule -> Project).
Population: NLP techniques (NER, Relation Extraction) were used to
extract entities and relationships from unstructured text (wikis, documents).
Structured data was mapped directly (HR DB, Jira)

<!-- slide:24 -->
## Slide 24: BITS Pilani, Pilani Campus

Agentic AI System ("Ask Me”)
Core: An LLM (like GPT-4 or a fine-tuned open-source model)
•Tools:
•query_EKG: Takes a natural language query part and translates it into a
structured query (e.g., Cypher for Neo4j) to fetch data from the EKG.
•document_search: Performs keyword/semantic search over the document
system for full-text retrieval when needed.
•Capabilities: Planning, Tool Use, Reasoning, Synthesis.

<!-- slide:25 -->
## Slide 25: BITS Pilani, Pilani Campus

Example of Enterprise KG application
User Query: "Who led the backend development for Project X and what recent
documents did they author?"
Agent's Plan:
1.Identify entities: "Project X" (Project), "backend development" (implicit Skill/Role),
"documents" (Document).
2.Find the team/person associated with "Project X" and "backend development lead"
role via EKG. -> Use query_EKG.
3.Once the person is identified (e.g., “A"), find recent documents AUTHORED by “A"
via EKG. -> Use query_EKG.
4.Synthesize the results into a natural language answer.
Execution:
•Agent calls query_EKG ("Find lead backend developer for Project X").
EKG returns "John Smith".
•Agent calls query_EKG ("Find recent documents authored by John Smith"). EKG returns
a list: ["API_Design_v2.pdf", "Deployment_Strategy.docx"].
Agent's Response: “A led the backend development for Project X. Recent
documents he authored include 'API_Design_v2.pdf' and
Deployment_Strategy.docx'."

<!-- slide:26 -->
## Slide 26: BITS Pilani, Pilani Campus

English to Hindi   http://anglahindi.iitk.ac.in
Simple Sentences.
sarala vaakya .
Welcome to London.
landana men aapakaa svaagata hai.
There are some cases which are still pending.
NLP applications is an interesting course in MTech AIML
of BITS WILP
Machine Translation
एनएलपी एिÜलकेशन ǒबɪस WILP के एमटेक एआईएमएल मɅ
एक Ǒदलचèप कोस[ है

<!-- slide:27 -->
## Slide 27: BITS Pilani, Pilani Campus

slide courtesy of D. Yarowsky
Machine Translation - Challenges

<!-- slide:28 -->
## Slide 28: BITS Pilani, Pilani Campus

slide courtesy of D. Yarowsky
Machine Translation - Challenges
Capitalization

<!-- slide:29 -->
## Slide 29: BITS Pilani, Pilani Campus

Machine Translation - Challenges
Word sense disambiguation

<!-- slide:30 -->
## Slide 30: BITS Pilani, Pilani Campus

slide courtesy of D. Yarowsky
Text to speech
Machine Translation - Challenges

<!-- slide:31 -->
## Slide 31: BITS Pilani, Pilani Campus

Case Study: Scaling Global Communications
•Custom Engines: The system was trained on specific
content to create custom models that understood its unique
terminology and branding.
•Centralized Platform: All translation requests were
funneled through the MT platform, which was integrated into
existing content systems.
•MT + Post-Editing: The platform was used to instantly
translate content. For high-visibility materials,  human
translators would then "post-edit" the AI's output, rather than
translating from scratch.

<!-- slide:32 -->
## Slide 32: BITS Pilani, Pilani Campus

Slide from Chris Brew, adapted from slide by William Cohen
Information Extraction
Filling slots in a database from sub-segments of text.
As a task:
October 14, 2002, 4:00 a.m. PT
For years, Microsoft Corporation CEO Bill
Gates railed against the economic philosophy
of open-source software with Orwellian fervor,
denouncing its communal licensing as a
"cancer" that stifled technological innovation.
Today, Microsoft claims to "love" the open-
source concept, by which software code is
made public to encourage improvement and
development by outside programmers. Gates
himself says Microsoft will gladly disclose its
crown jewels--the coveted code behind the
Windows operating system--to select
customers.
"We can be open source. We love the concept
of shared source," said Bill Veghte, a
Microsoft VP. "That's a super-important shift
for us in terms of code access.“
Richard Stallman, founder of the Free
Software Foundation, countered saying…
NAME              TITLE   ORGANIZATION
Bill Gates
CEO
Microsoft
Bill Veghte
VP
Microsoft
Richard Stallman
founder
Free Soft..
IE

<!-- slide:33 -->
## Slide 33: BITS Pilani, Pilani Campus

Phrase Types to Identify for IE
Closed set
He was born in Alabama…
The big Wyoming sky…
U.S. states
Regular set
Phone: (413) 545-1323
The CALD main office can be
reached at 412-268-1299
U.S. phone numbers
Complex pattern
University of Arkansas
P.O. Box 140
Hope, AR  71802
U.S. postal addresses
Headquarters:
1128 Main Street, 4th Floor
Cincinnati, Ohio 45210
…was among the six houses
sold by Hope Feldman that year.
Ambiguous patterns,
needing context and
many sources of evidence
Person names
Pawel Opalinski, Software
Engineer at WhizBang Labs.
Slide from Chris Brew, adapted from slide by William Cohen

<!-- slide:34 -->
## Slide 34: BITS Pilani, Pilani Campus

10/24/2026
Slide from Jim Martin
34
Named Entity Recognition
CHICAGO (AP) — Citing high fuel prices, United Airlines said Friday
it has increased fares by $6 per round trip on flights to some cities
also served by lower-cost carriers. American Airlines, a unit AMR,
immediately matched the move, spokesman Tim Wagner said.
United, a unit of UAL, said the increase took effect Thursday night
and applies to most routes where it competes against discount
carriers, such as Chicago to Dallas and Atlanta and Denver to San
Francisco, Los Angeles and New York.

<!-- slide:35 -->
## Slide 35: BITS Pilani, Pilani Campus

Slide from Jim Martin
35
NE Types

<!-- slide:36 -->
## Slide 36: BITS Pilani, Pilani Campus

• Classified ads
• Restaurant reviews
• Bibliographic citations
• Appointment emails
• Legal opinions
• Papers describing clinical medical studies
• …
• Adding facts to the semantic web
Example applications for IE

<!-- slide:37 -->
## Slide 37: BITS Pilani, Pilani Campus

600.465 - Intro to NLP - J. Eisner
37
Sentiment classification
example from amazon.com, thanks to Delip Rao
What features of the text could help predict # of stars?
(e.g., using a log-linear model)   How to identify more?
Are the features hard to compute?  (syntax? sarcasm?)
?

<!-- slide:38 -->
## Slide 38: BITS Pilani, Pilani Campus

Case Study: AI-powered sentiment
analysis platform
Data Aggregation:
•The tool pulled all reviews into a single dashboard.
Aspect-Based Sentiment:
•The AI didn't just label a review "Positive" or "Negative.“
• It identified specific topics (aspects) and the sentiment for
each.
Real-time Dashboard:
• Operations managers could instantly filter feedback by
property, region, date, and topic.

<!-- slide:39 -->
## Slide 39: BITS Pilani, Pilani Campus

Evaluation of NLP Applications

<!-- slide:40 -->
## Slide 40: BITS Pilani, Pilani Campus

Machine Translation Evaluation
•BLEU (Bilingual Evaluation Understudy):
•Compares n-gram overlaps between machine output and human reference
translations.
•Most widely used but penalizes creative phrasing.
•METEOR:
•Considers synonyms, stemming, and paraphrases — more flexible than BLEU.
•ROUGE:
•Recall-oriented; useful when coverage matters more than precision.
•TER (Translation Edit Rate):
•Measures edits needed to convert MT output to a reference translation.
•chrF:
•Character-level F-score; works well for morphologically rich languages.
•COMET / BERTScore:
•Neural metrics using contextual embeddings; better correlation with human judgment.

<!-- slide:41 -->
## Slide 41: BITS Pilani, Pilani Campus

Spellcheck and Grammar check
evaluation measure
• Precision: Of all flagged errors, how many are
real?
• Recall: Of all real errors, how many were caught?
• F₀.₅ Score: Weighs precision higher than recall
(used in CoNLL shared tasks).
• ERRANT: Framework for classifying and scoring
grammatical error corrections by error type
(spelling, tense, agreement, etc.).
• MaxMatch (M²) Scorer: Standard for GEC
(Grammatical Error Correction) benchmarks.

<!-- slide:42 -->
## Slide 42: BITS Pilani, Pilani Campus

IE evaluation measures
• Precision, Recall, F1-Score: Standard for
entity/relation extraction tasks.
• Exact Match vs. Partial Match: Strict (full span
must match) vs. lenient (overlap accepted).
• MUC Scores (MUC-5/6/7): Specifically for co-
reference resolution and slot filling.
• Entity-level F1: Evaluates complete entity
spans, not individual tokens.

<!-- slide:43 -->
## Slide 43: BITS Pilani, Pilani Campus

Sentiment Analysis evaluation measures
• Accuracy: Overall correct classifications.
• Macro F1: Averages F1 across all classes —
important for imbalanced datasets.
• Weighted F1: Accounts for class frequency.
• Confusion Matrix: Reveals which sentiments
are misclassified.

<!-- slide:44 -->
## Slide 44: BITS Pilani, Pilani Campus

Security, Privacy, Ethics, and
Scalable NLP Systems
Security and Privacy Concerns
NLP systems must address risks like prompt injection, data leakage, and
model misuse to protect user data and maintain trust.
Ethics and Fairness
Bias mitigation, fairness evaluation, and regulatory compliance are crucial for
ethical and responsible AI adoption in NLP.
Scalable NLP Architectures
Efficient model architectures, distillation, quantization, and robust serving
ensure low latency and cost-effectiveness at scale.
Performance Monitoring and Evaluation
Continuous monitoring, logging, and system evaluation maintain performance
and trustworthiness in deployed NLP systems.

<!-- slide:45 -->
## Slide 45: BITS Pilani, Pilani Campus

600.465 - Intro to NLP - J. Eisner
45
Multimodal interfaces or modeling
1. Sign languages
2. Speech + gestures
3. Images + captions
4. Brain recordings, human reaction
times

<!-- slide:46 -->
## Slide 46: BITS Pilani, Pilani Campus

The NLP Research Community
• Software
– Lots of people distribute code for these tasks
• Search github – fun to download packages and play around!
• Or you can email a paper’s authors to ask for their code
• PapersWithCode.com
• Search for “awesome NLP” for some lists
– Toolkits and end-to-end pipelines for text analysis
• Hugging Face – > 1,143,998 models, > 248,002 datasets
– Large pretrained models: pip install transformers (quick tour)
– Task-specific models: pip install allennlp, etc.
• Allen NLP (Python), Spacy (Cython), UDPipe (C++),
Stanza (Python), CoreNLP (Java), NLTK (Python)

<!-- slide:47 -->
## Slide 47: BITS Pilani, Pilani Campus

Thank you!!
Dr. Chetana is an Professor and Program lead in the CSIS
department at Work Integrated Learning Programmes Division,
BITS Pilani.
She has more than 28 years of teaching and industry
experience. She did her PhD in Computer Science and
Engineering from a joint programme of IIT Bombay and Monash
University, Australia. She has been working extensively on
different state of art research projects and has been awarded
the “Best Industry Aligned Research” at the CSI TechNext India
2019 - Awards to Academia. She has published various papers
and is also a reviewer at national and international level peer
reviewed conferences and journals. Her areas of expertise
include Machine Learning, Natural Language Processing,
Semantic Web, Deep Learning, Text Mining, Big Data Analytics,
Information Retrieval and Software Engineering.

<!-- slide:48 -->
## Slide 48: BITS Pilani, Pilani Campus

Good References
https://web.stanford.edu/~jurafsky/NLPCourseraSlides.html
https://web.stanford.edu/~jurafsky/slp3/
https://www.geeksforgeeks.org/top-7-applications-of-natural-language-
processing/
https://emerj.com/partner-content/nlp-current-applications-and-future-
possibilities/
https://www.nltk.org/book/
https://www.coursera.org/learn/python-text-mining/home/week/1
https://openai.com/api/
https://analyticssteps.com/blogs/top-nlp-tools
https://web.stanford.edu/~jurafsky/NLPCourseraSlides.html
https://www.cstr.ed.ac.uk/emasters/course/natural_lang.html
https://web.stanford.edu/class/cs224u/2016/materials/cs224u-2016-intro.pdf
https://www.mygreatlearning.com/blog/trending-natural-language-processing-
applications/
https://grammarchecker.io/page/plagiarism-checker
https://artificialanalysis.ai/leaderboards/models

<!-- slide:49 -->
## Slide 49: BITS Pilani, Pilani Campus

References
•
https://www.geeksforgeeks.org/top-7-applications-of-natural-language-
processing/
•
https://levity.ai/blog/11-nlp-real-life-examples
•
https://www.youtube.com/watch?v=otH29Uoo-HE
•
https://www.youtube.com/watch?v=_UVfwBqcnbM
•
https://www.youtube.com/watch?v=BELFUhssjXE
•
Overview of NLP Tasks and Featurization Frank Ferraro – ferraro@umbc.edu
•
Generative AI for everyone- coursera
•
Generative AI with LLM- coursera
•
https://www.assemblyai.com/blog/the-top-free-speech-to-text-apis-and-open-
source-engines/
•
https://www.naturalreaders.com/online/
•
https://www.techtarget.com/whatis/feature/12-of-the-best-large-language-
models
•
https://falconllm.tii.ae/
