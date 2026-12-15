---
subject: conversational-ai
source_type: slides
original_file: "raw_sources/conversational-ai/sem3/Conversational AI session4.pdf"
sha256: 06551f8cdad2a5a706946bebfb822821bb44d4eecfb8443e0e95a6a366a1c396
page_count: 2
---

# Conversational AI session4

## [Slide 1]

Conversational AI Companion
Session 4 · System Architecture
CONVERSATIONAL AI
System Architecture
How the pieces fit: the modular pipeline (explainable, controllable), end-to-end models
(fluent, black box), hybrids, and error propagation.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Putting the pieces together
We have understanding (NLU) and memory (DST). How do the components fit into a whole
system? There are two broad architectures: the modular pipeline and the end-to-end
model. They trade off in opposite directions, and knowing when to use each is a core design skill.
2
The modular pipeline
The classic design is a pipeline of separate components in a line.
The order is: (speech
recognition) →NLU →dialogue state tracking →dialogue policy →NLG →(speech
synthesis). Each piece is built and tested on its own. This is explainable and controllable:
you can see which stage failed, and fix or constrain it.
Figure 1: The modular pipeline: separate, swappable components in a line, each testable on its
own. Read left to right.
3
End-to-end models
The modern alternative is end-to-end. One neural network (often an LLM) maps the conver-
sation straight to a reply, with no explicit NLU or state modules. It is far more fluent and
handles open conversation well. But it is a black box: harder to control, debug, or stop from
saying the wrong thing. Many real systems are hybrid — an LLM for language, with explicit
state and rules for the parts that must be reliable.
1

## [Slide 2]

Conversational AI Companion
Session 4 · System Architecture
Figure 2: Two architectures with opposite trade-offs: modular (explainable, controllable) vs
end-to-end (fluent, harder to control).
✎Worked example: Which to choose
A banking assistant that moves money needs control and auditability. So a modular
pipeline, or a tightly constrained hybrid, fits — you must guarantee what it will and will
not do. A casual companion bot values fluency over control, so an end-to-end LLM
fits. The task’s tolerance for error picks the architecture.
⋆Everyday picture
A modular pipeline is a factory line: each station does one job, and you can inspect any
station. End-to-end is a single master craftsperson who does everything beautifully but
cannot fully explain how. For a safety-critical part, you want the inspectable line.
✗Watch out
Pipelines suffer error propagation: a mistake in NLU poisons every stage after it. End-
to-end models avoid that but are hard to constrain — they can be fluent and wrong, or
unsafe, with no obvious knob to fix one behaviour. Neither architecture is free; pick for
the task’s needs.
✓Key takeaway
Two architectures. The modular pipeline (ASR →NLU →DST →policy →NLG →
TTS) is explainable and controllable but suffers error propagation. The end-to-end
model (one network/LLM) is fluent but a hard-to-constrain black box. Many systems
are hybrid. Choose by the task: control for banking, fluency for chit-chat.
2
