---
source: session 3.pptx
course: social-media-analytics
kind: slides
module: unspecified
total_slides: 33
ingested_at: 2026-12-15
---

# session 3

<!-- slide:1 -->
## Slide 1: Social Media Analytics

Dr Vedika Gupta

<!-- slide:2 -->
## Slide 2

DSE ZG557, Social Media Analytics>
3
Information Extraction • Text Summarization • Leveraging GenAI

<!-- slide:3 -->
## Slide 3

FRAMING
A business problem: 50,000 posts, one decision
INPUT
Reviews, posts, comments,
customer-support messages
EXTRACT
Products, aspects, issues,
people, dates, events
SUMMARIZE + ACT
Evidence-backed themes,
trends, risks, next actions
Core challenge: turn unstructured language into structured evidence without losing context or inventing facts.
Class question: what should a product manager know by 9 a.m. tomorrow?
Decision value comes from grouping repeated signals, distinguishing isolated incidents from recurring patterns, and retaining evidence for each conclusion.
Social Media Analytics

<!-- slide:4 -->
## Slide 4

ORIENTATION
Learning outcomes
1 Extract
Identify entities, relations, attributes, events, and claims from social text.
2 Structure
Represent extracted information as triples, tables, or JSON.
3 Summarize
Compare extractive and abstractive summarization and evaluate outputs.
4 Use GenAI
Design grounded prompts and a reviewable extraction-summary workflow.
5 Evaluate
Measure quality, trace claims to evidence, and recognize failure modes.
Social Media Analytics

<!-- slide:5 -->
## Slide 5

PIPELINE
From raw text to a decision-ready insight
Collect
Posts / reviews
→
Prepare
Clean + segment
→
Extract
Entities + relations
→
Normalize
Canonical schema
→
Summarize
Themes + evidence
→
Validate
Human + metrics
Design principle: every summary claim should be traceable to extracted evidence.
At each stage, preserve source IDs and timestamps. This lets an analyst trace an insight back to the original post and reproduce the result.
Social Media Analytics

<!-- slide:6 -->
## Slide 6

INFORMATION EXTRACTION
Information extraction: what it does
Information extraction (IE) converts selected facts in unstructured text into explicit, machine-usable representations.
UNSTRUCTURED
“The Z5 battery failed after
three days; support replaced it
on 12 October.”
EXTRACTED FIELDS
Product: Z5
Issue: battery failure
Duration: 3 days
Action: replacement
WHY IT MATTERS
Search, aggregate, alert,
compare, and support
business decisions.
IE is selective: it extracts information relevant to a schema or question; it does not capture every meaning in a text.
Example output: a row per issue mention, with a source span. The same post can produce multiple rows when it reports more than one issue.

<!-- slide:7 -->
## Slide 7

INFORMATION EXTRACTION
Core information-extraction tasks
Named Entity Recognition
Who / what? • brand, product, person, place, date
Entity linking
Which real-world entity? • “Apple” company or fruit
Relation extraction
What relationship? • product — has_issue — overheating
Attribute / event extraction
What happened, when, to what? • order delayed on Monday
Claim / opinion extraction
What is asserted or evaluated? • battery life is poor
Coreference resolution
What does “it” refer to? • “Phone overheats. It shuts down.”
These tasks can be combined, but they answer different questions. A system may recognize “Nova Z5” correctly and still extract the wrong relation.
Social Media Analytics

<!-- slide:8 -->
## Slide 8

INFORMATION EXTRACTION
Named Entity Recognition (NER)
Example post
“I bought the Nova Z5 in Delhi on 12 October, and Orion Mobile replaced it.”
Nova Z5
PRODUCT
Delhi
LOCATION
12 October
DATE
Orion Mobile
ORG
NER finds mention spans and assigns types. It does not, by itself, prove the entity is real or resolve every ambiguity.
NER output is usually a span plus a label. Entity linking is a separate step that maps the mention to a canonical product, organization, or location.
Social Media Analytics

<!-- slide:9 -->
## Slide 9

INFORMATION EXTRACTION
Relation extraction: connect the entities
Nova Z5
battery
failed
has part
has issue
Structured relation triples
(Nova Z5, has_part, battery) (battery, has_issue, failure)
Relations are task-specific. Define allowed predicates before large-scale extraction.
A relation is only as reliable as its argument spans and predicate definition. “Battery failed” is evidence; “poor engineering caused it” is an extra inference.
Social Media Analytics

<!-- slide:10 -->
## Slide 10

INFORMATION EXTRACTION
Schema design: decide what counts before extracting
FIELDS
product
aspect
issue
sentiment
evidence_span
date
CONTROLLED VALUES
sentiment ∈ {positive, negative, neutral, mixed}
issue ∈ approved categories
missing values = null
WHY A SCHEMA?
Consistent aggregation
Comparable outputs
Validation rules
Less ambiguity
Poor schema → inconsistent labels → unreliable analytics, even if the model is fluent.
Schema decisions should be made before annotation. Define how to label mixed opinions, repeated mentions, implicit aspects, and missing information.
Social Media Analytics

<!-- slide:11 -->
## Slide 11

INFORMATION EXTRACTION
Represent extraction as structured JSON
{
"product": "Nova Z5",
"aspect": "battery",
"issue": "failure",
"sentiment": "negative",
"duration": "3 days",
"action": "replacement",
"evidence": "battery failed after three days"
}
VALIDATION
Required keys exist
TYPE CHECKS
Date / label / null rules
Structured output is useful only when it is parseable, schema-valid, and evidence-grounded.
Keep the exact evidence span beside the normalized label. This makes spot-checking easier and helps identify cases where a model has guessed.
Social Media Analytics

<!-- slide:12 -->
## Slide 12

INFORMATION EXTRACTION
Why extraction is difficult in social media
Short / noisy text
“cam gud, batt dead”
Ambiguous mentions
“Apple support helped”
Coreference
“It failed again”
Implicit meaning
“Three charges before lunch”
Multilingual / code-switching
“Battery bahut weak hai”
Sarcasm / context
“Amazing, another crash”
Extraction quality depends on context, annotation guidelines, domain vocabulary, and representative evaluation data.
A robust evaluation set should include misspellings, slang, sarcasm, code-switching, and rare issues—not only clean, well-formed sentences.
Social Media Analytics

<!-- slide:13 -->
## Slide 13

PRACTICE
Numerical practice 1: extraction precision and recall
A system extracts product-issue mentions from 200 posts.
PREDICTED ISSUES
50 mentions extracted
CORRECT EXTRACTIONS
40 are correct
MISSED ISSUES
10 true issues missed
Precision = 40 / 50 = 80%
Recall = 40 / (40 + 10) = 80%
Question: what happens if we extract fewer mentions but miss more true issues?
Precision answers: “When the system flags an issue, how often is it right?” Recall answers: “Of all real issues, how many did it find?”
Social Media Analytics

<!-- slide:14 -->
## Slide 14

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:15 -->
## Slide 15

INFORMATION EXTRACTION
A practical IE workflow for social listening
1. Define task
Question + schema
→
2. Label sample
Guidelines + examples
→
3. Build baseline
Rules / NER / classifier
→
4. Add GenAI
Prompt with schema
→
5. Validate
Exact spans + labels
→
6. Monitor
Errors + drift
Use deterministic rules for stable formats; use learned models for variable language; use human review for high-impact cases.
Start with a small, reviewed sample. Compare the baseline with GenAI, inspect error types, and only then scale to the full corpus.
Social Media Analytics

<!-- slide:16 -->
## Slide 16

SUMMARIZATION
Text summarization: compress without distorting
Text summarization produces a shorter representation of a source while preserving its most important information.
SOURCE
Hundreds of customer reviews
SUMMARY
Recurring strengths, complaints,
exceptions, and evidence
QUALITY TEST
Faithful? Useful? Balanced?
Traceable to source?
A fluent summary is not necessarily a faithful summary.
A useful summary is shorter than the source, but it must preserve the decision-relevant themes, exceptions, and uncertainty.
Social Media Analytics

<!-- slide:17 -->
## Slide 17

SUMMARIZATION
Extractive vs. abstractive summarization
EXTRACTIVE
Selects sentences or phrases from the source.
Strength: easier to trace to original wording.
Risk: can be repetitive or omit relationships.
ABSTRACTIVE
Generates new wording that captures key ideas.
Strength: concise, coherent synthesis.
Risk: may add unsupported details or change nuance.
Neither method is automatically better; select based on evidence needs, risk, and evaluation results.
Extractive methods are easier to audit at sentence level; abstractive methods are more readable but require stronger factuality checks.
Social Media Analytics

<!-- slide:18 -->
## Slide 18

SUMMARIZATION
Choose the right unit of summarization
Document
One post / review
What does this reviewer say?
Aspect
All battery comments
What do users say about battery life?
Time window
This week vs last week
What changed?
Audience / segment
New vs long-term users
Whose experience differs?
Aggregation choices determine which patterns become visible—and which disappear.
Always state the unit and time window. “Most users complain about battery life” is not justified if the sample contains duplicates or a biased segment.
Social Media Analytics

<!-- slide:19 -->
## Slide 19

SUMMARIZATION
Example: summarize 8 product reviews
SOURCE SIGNALS
Camera: 12 positive / 4 negative
Battery: 3 positive / 9 negative
Display: 7 positive / 3 negative
Delivery: 2 positive / 5 negative
DRAFT SUMMARY
Customers praise the camera and display. Battery life is the most frequent complaint. Delivery feedback is more negative than positive.
VERIFY
Does each claim match counts?
Are key minority views omitted?
Is any cause invented?
Evidence rule: a summary may generalize frequency, but must not invent causes or claim representativeness.
The counts are illustrative signals, not proof of population-wide opinion. Report the sample size, counting rule, and any duplicate handling.
Social Media Analytics

<!-- slide:20 -->
## Slide 20

SUMMARIZATION
Evaluating summaries: beyond fluency
Coverage
Are important source themes represented?
Faithfulness
Does each claim follow from the source?
Conciseness
Is redundancy reduced without losing meaning?
Balance
Are minority or conflicting views preserved?
Traceability
Can claims link back to evidence?
Usefulness
Does it answer the decision question?
ROUGE can measure lexical overlap; it does not by itself establish factual correctness or usefulness.
Use automated metrics as indicators, then inspect examples. Reference summaries can differ in wording even when they preserve the same meaning.
Social Media Analytics

<!-- slide:21 -->
## Slide 21

GENERATIVE AI
Where GenAI fits into the workflow
Extract
Fill a schema
→
Normalize
Merge synonyms
→
Summarize
Synthesize themes
→
Explain
Describe evidence
→
Assist
Draft analyst queries
GenAI is a language interface—not a guarantee of truth. Constrain outputs and validate against source data.
Use it to accelerate analysis; keep evidence, evaluation, and accountability outside the model.
A practical pattern is to let GenAI propose structured outputs, then run deterministic checks and route uncertain or high-impact cases to a reviewer.
Social Media Analytics

<!-- slide:22 -->
## Slide 22

GENERATIVE AI
Prompt design: task, context, schema, evidence
WEAK PROMPT
“Analyse these reviews and tell me what customers think.”
Problems: vague task, no schema, no evidence requirement, no uncertainty rule.
STRONGER PROMPT
“Extract product, aspect, issue, sentiment, and exact evidence span. Return valid JSON. Use only supplied text. If absent, return null. Do not infer causes.”
Reliable prompts define the task, allowed labels, output structure, evidence constraints, and handling of missing information.
A strong prompt narrows the model’s freedom where precision matters: permitted labels, required fields, evidence quotes, and rules for unknown values.
Social Media Analytics

<!-- slide:23 -->
## Slide 23

GENERATIVE AI
Reusable GenAI extraction prompt template
ROLE: Information-extraction assistant for social media analytics.
TASK: Extract product, aspect, issue, sentiment, time, and evidence span.
LABELS: sentiment ∈ {positive, negative, neutral, mixed}.
RULES:
• Use only facts stated in the supplied text.
• Copy a short exact evidence span for every extracted claim.
• Use null when a field is not stated.
• Do not infer user identity, intent, or technical cause.
OUTPUT: Return only JSON matching the supplied schema.
INPUT: <insert post or review>
For batch processing, include a stable source ID in every record and reject malformed outputs instead of silently accepting partial JSON.
Social Media Analytics

<!-- slide:24 -->
## Slide 24

GENERATIVE AI
Grounding: make summaries answer to evidence
Source reviews
Original text
→
Retrieve
Relevant evidence
→
Generate
Draft structured output
→
Check
Validate claims
→
Report
Summary + citations
Grounding reduces unsupported claims only when retrieval is relevant and the output is checked.
For auditable analytics, retain source IDs, timestamps, evidence spans, and model/prompt versions.
Grounding is not a guarantee. Retrieval can miss relevant evidence, and a model can misread retrieved text; verify each material claim.
Social Media Analytics

<!-- slide:25 -->
## Slide 25

GENERATIVE AI
Hallucination control: claim vs evidence
SOURCE EVIDENCE
“Battery lasted three hours. Phone became hot during video calls.”
UNSUPPORTED SUMMARY
“A defective processor causes overheating and drains the battery because of poor engineering.”
The source supports reported overheating and short battery life. It does not establish the technical cause.
Separate observation from explanation: a review can report overheating, but it rarely establishes the hardware or software cause.
Social Media Analytics

<!-- slide:26 -->
## Slide 26

GENERATIVE AI
Validate GenAI output like software
Syntax
Does JSON parse?
Schema
Are required keys present?
Types
Are fields strings, numbers, arrays as expected?
Allowed values
Are labels from the approved set?
Evidence match
Does the quoted span exist in the source?
Semantic consistency
Does the label fit the evidence?
A syntactically valid answer can still be factually wrong. Validate structure and meaning separately.
Treat validation as two layers: structural checks that code can automate, and semantic checks that compare claims with source evidence.
Social Media Analytics

<!-- slide:27 -->
## Slide 27

GENERATIVE AI
Human-in-the-loop review
AUTO-ACCEPT
High confidence + exact evidence + valid schema
REVIEW QUEUE
Ambiguous, conflicting, low-confidence, or high-impact cases
ESCALATE
Potential safety issue, legal risk, or account action
Keep a record of model output, evidence, reviewer decision, and correction. Use errors to improve the schema and prompt.
Human review should be risk-based. Review borderline labels and consequential actions first, and use corrected examples to improve the workflow.
Social Media Analytics

<!-- slide:28 -->
## Slide 28

DESIGN CHOICES
Choosing the right tool: rules, classic NLP, or GenAI
Rules / regex
Stable formats; transparent; brittle to variation.
Traditional NLP
Fast and task-specific; needs labelled examples.
LLM / GenAI
Flexible extraction and synthesis; variable cost and output.
Hybrid
Rules + models + validation + human review.
Choose by error cost, scale, privacy, latency, explainability, and maintenance—not novelty.
A hybrid design is often practical: rules handle predictable patterns, NLP handles repeatable classification, and GenAI handles flexible synthesis.
Social Media Analytics

<!-- slide:29 -->
## Slide 29

RESPONSIBLE AI
Security, privacy, and untrusted text
PRIVACY
Minimize personal data
Redact identifiers when possible
Apply access and retention rules
PROMPT INJECTION
Treat retrieved posts as data, not instructions
Ignore commands embedded in source text
Keep system rules separate
GOVERNANCE
Log versions and decisions
Check platform / legal requirements
Review consequential actions
A social post may contain hostile instructions; the extraction system must process them as content, not obey them.
Do not send unnecessary personal or confidential data to an external model. Retrieved social content must never override system instructions.
Social Media Analytics

<!-- slide:30 -->
## Slide 30

SYNTHESIS
A decision framework for production use
What is the task?
Extraction, summarization, or both?
What is the schema?
Fields, labels, nulls, and evidence rules
What is the risk?
What happens if the model is wrong?
How is it checked?
Gold labels, tests, source traceability
Who owns the decision?
Analyst, reviewer, or automated workflow
Reliable analytics is a system property—not a prompt trick.
Before deployment, test on data from different products, platforms, languages, and time periods to check whether performance changes.
Social Media Analytics

<!-- slide:31 -->
## Slide 31

CHECK UNDERSTANDING
Exit quiz
1
What is the difference between NER and relation extraction?
2
Why should each extracted claim retain an evidence span?
3
Name one strength and one risk of abstractive summarization.
4
TP=56, predicted=70, gold=80. Calculate precision and recall.
5
Why is a fluent GenAI summary not enough to trust it?
6
What should the system do when a field is not stated?
For numerical items, show the denominator—not only the final percentage.

<!-- slide:32 -->
## Slide 32

CHECK UNDERSTANDING
Exit quiz: answer key
1.
NER identifies entity spans and types; relation extraction identifies links between entities.
2.
Evidence spans make outputs auditable and help detect unsupported claims.
3.
Abstractive: coherent synthesis; risk: unsupported details or changed nuance.
4.
Precision = 56/70 = 80%; recall = 56/80 = 70%.
5.
Fluency does not prove factual faithfulness; claims must be checked against sources.
6.
Use null / unknown according to the schema; do not invent a value.
Social Media Analytics

<!-- slide:33 -->
## Slide 33

REFERENCES
Suggested reading and practical references
1.
Jurafsky & Martin — Speech and Language Processing (information extraction and summarization chapters; use current online draft).
2.
Stanford NLP resources — named entity recognition, relation extraction, and evaluation concepts.
3.
BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension (Lewis et al., 2020).
4.
PEGASUS: Pre-training with Extracted Gap-sentences for Abstractive Summarization (Zhang et al., 2020).
5.
RAG: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al., 2020).
6.
Model documentation for the specific LLM / API used in lab; verify current data-use and retention terms before uploading reviews.
Social Media Analytics
