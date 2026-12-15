---
subject: conversational-ai
source_type: slides
original_file: "raw_sources/conversational-ai/sem3/Conversational AI session8.pdf"
sha256: 7d61c6b091c4acd3d79d1b884dd24090dc756f94f4ae7a181804eadfdc03bd28
page_count: 3
---

# Conversational AI session8

## [Slide 1]

Conversational AI Companion
Session 8 · Natural-Language Generation (NLG)
CONVERSATIONAL AI
Natural-Language
Generation
(NLG)
Saying it well: template NLG, the content-plan-realise stages, neural NLG (fluent,
varied), and conditioning to keep the facts straight.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Saying it well
NLG (natural-language generation) turns the system’s decision into words. The dialogue act
was confirm(dest=Delhi); NLG must say “So that’s a flight to Delhi, correct?”. This session
covers template and neural generation, and the stages in between.
2
Template-based NLG
The simplest NLG uses templates: fixed sentences with blanks, like “Booking a flight to
[dest] on [date].”. Fill the blanks from the slots and you have a reply. Templates are fully
controllable and never say anything unexpected. But they are rigid and repetitive — every
reply sounds the same.
3
The stages of NLG
Classic NLG has three stages. Content determination picks what to say. Sentence planning
structures it. Surface realisation chooses the exact words, grammar and fluency. Templates
collapse all three into one fixed string. Neural NLG learns them together from data.
Figure 1: NLG stages: decide the content, plan the sentence, choose the words, produce the
surface text. Read left to right.
1

## [Slide 2]

Conversational AI Companion
Session 8 · Natural-Language Generation (NLG)
4
Neural NLG
Neural NLG generates the sentence with a learned model (Sessions 9–10). It is far more fluent
and varied, and can phrase the same content many ways. The cost is control: it may drift
from the intended meaning or tone. The modern compromise is to condition a neural generator
on the exact dialogue act and slots. That gives fluency while pinning down the content.
Figure 2: Template NLG is controllable; neural NLG is fluent and varied — opposite trade-offs.
✎Worked example: Same act, two styles
Act: inform(flight found, price = 5000). Template: “A flight was found for 5000.” Always
exactly that. Neural: “Good news — I found a flight for 5000!”, or “There’s a 5000 option
available.” Same content, natural variety. The template guarantees the facts; the neural
model varies the delivery.
⋆Everyday picture
Template NLG is a mail-merge letter: correct every time, but it reads as canned. Neural
NLG is a colleague rephrasing the same news in their own words. It feels warmer and less
repetitive, as long as they keep the facts straight.
✗Watch out
Neural NLG can commit the cardinal sin: changing the facts. If it says “4000” when the
slot held “5000”, fluency becomes a liability. Guard against this by conditioning tightly
on the slots and checking the output. Watch numbers, names and anything the user acts
on.
✓Key takeaway
NLG turns a dialogue act into words through content determination, sentence
planning and surface realisation. Templates fill blanks — controllable but rigid.
Neural NLG is fluent and varied but can drift from the facts (worked: same inform
act, template fixed vs neural varied). The fix: condition on the act/slots and verify the
2

## [Slide 3]

Conversational AI Companion
Session 8 · Natural-Language Generation (NLG)
output.
3
