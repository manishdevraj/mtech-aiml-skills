---
subject: nlp-applications
source_type: companion_notes
original_file: "raw_sources/nlp-applications/sem3/NLP Apps session6 companion.pdf"
sha256: 3734c809dd244621e8f20ceac9b46a508e433bebba4e8c971462d6e0008ab299
page_count: 2
---

# NLP Apps session6 companion

## [Page 1]

NLP Applications Companion
Session 7 · POS Tagging Parsing
NATURAL LANGUAGE PROCESSING APPLICATIONS
POS Tagging & Parsing
The grammar of a sentence: part-of-speech tagging, constituency vs dependency
parsing, reading relations off a parse, and attachment ambiguity.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
The grammar of a sentence
To go beyond words, a system needs structure: which word is the verb, what depends on what.
POS tagging labels each word’s part of speech; parsing works out how the words relate. These
power grammar checking, information extraction and question answering.
2
Part-of-speech tagging
POS tagging labels each word with its grammatical category: noun, verb, adjective, and
so on. “Dogs run fast” is noun verb adverb. Like NER, it is sequence labelling. It matters
because the same word can be different parts of speech — “book” is a noun in “a book” but a
verb in “book a flight” — and the tag is set by context.
Figure 1: From words to grammar: tag parts of speech, then parse the sentence’s structure.
Read left to right.
3
Parsing: structure of a sentence
Parsing finds the sentence’s structure. Constituency parsing groups words into nested phrases
(a noun phrase, a verb phrase). Dependency parsing instead links each word to the word
it depends on, with a labelled arrow (subject, object). Dependency parses are popular in
applications because they directly show who did what to whom.
1

## [Page 2]

NLP Applications Companion
Session 7 · POS Tagging Parsing
Figure 2: Two ways to parse a sentence: constituency (nested phrases) and dependency (word-
to-word links).
✎Worked example: A dependency parse
“The dog chased the cat.” The root is the verb “chased”. “Dog” is its subject, “cat” its
object, and each “the” attaches to the noun it modifies. From this structure a system
reads off the fact: chased(dog, cat) — the dog did the chasing. Parsing turned a flat
sentence into a relation.
⋆Everyday picture
POS tagging is labelling each word’s job; parsing is drawing the sentence’s skeleton.
Together they let a machine see that “dog” is doing the chasing and “cat” is on the
receiving end — the difference between reading words and reading meaning.
✗Watch out
Parsing faces ambiguity: “I saw the man with the telescope” — who has the telescope?
There are two valid parses, and only meaning or context decides. Garden-path and long
sentences are hard. Modern parsers are strong but not perfect, so downstream tasks should
tolerate a wrong parse.
✓Key takeaway
POS tagging labels each word’s grammatical category (context-dependent: “book”
noun vs verb), a sequence-labelling task.
Parsing finds structure:
constituency
(nested phrases) or dependency (word-to-word links, showing who did what; worked:
chased(dog, cat)). Parsing faces attachment ambiguity (“with the telescope”), so
tolerate wrong parses downstream.
2
