---
subject: nlp-applications
source_type: companion_notes
original_file: "raw_sources/nlp-applications/sem3/NLP Apps session7 companion.pdf"
sha256: 55e1ab078b6819cf1b7dcabf834a4c886a81ae2d7e3e4ede0dc9e0b8674ccbb2
page_count: 2
---

# NLP Apps session7 companion

## [Page 1]

NLP Applications Companion
Session 6 · Named Entity Recognition
NATURAL LANGUAGE PROCESSING APPLICATIONS
Named Entity Recognition
Finding the names: entity types, the BIO tagging scheme, entity-level F1, and why
context and span boundaries make NER hard.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Finding the names
Named Entity Recognition (NER) pulls out the entities in text: people, organisations,
places, dates. “Apple opened in Paris in 2020” yields Apple (organisation), Paris (location),
2020 (date). NER is a sequence-labelling task — a label on every word.
2
The BIO tagging scheme
Entities span multiple words (“New York City”), so NER tags each word with its role using the
BIO scheme. B- marks the beginning of an entity, I- marks a word inside it, and O marks
a word outside any entity. “New York City” becomes B-LOC I-LOC I-LOC. This turns entity
extraction into a per-word classification the model can learn.
Figure 1: NER as sequence labelling: BIO tags each word — B begins an entity, I is inside, O is
outside. Read left to right.
3
Models and evaluation
Classic NER used conditional random fields; modern NER uses neural sequence models, now
usually fine-tuned transformers. Evaluation uses precision, recall and F1 at the entity level: a
predicted entity counts only if its whole span and type match. Getting “New York” when the
answer is “New York City” is wrong, not half-right.
1

## [Page 2]

NLP Applications Companion
Session 6 · Named Entity Recognition
Figure 2: Common entity types a NER system extracts: person, organisation, location, date.
✎Worked example: Tagging a sentence
“Sundar leads Google.” Tags: Sundar →B-PER, leads →O, Google →B-ORG. From these
tags, the system extracts two entities: Sundar (a person) and Google (an organisation).
The BIO labels are the machinery; the entities are the output.
⋆Everyday picture
NER is a highlighter for a document: one colour for people, another for companies, another
for places. Once the names are marked, you can build an address book, link mentions to
records, or answer “who” and “where” — all from the highlights.
✗Watch out
NER is hard because of ambiguity: “Jordan” is a person or a country; “Apple” a fruit or
a company. Only context disambiguates. New or rare names (an unknown startup) are
especially tricky. And an entity boundary error (clipping “City”) counts as a full miss, so
NER metrics are strict.
✓Key takeaway
NER extracts entities (person, org, location, date) as a sequence-labelling task. The
BIO scheme tags each word: B- begins an entity, I- is inside, O is outside (worked:
Sundar/B-PER, leads/O, Google/B-ORG). Evaluate with entity-level F1 (whole span +
type must match). Context disambiguates (Jordan: person or country); boundary errors
count as misses.
2
