---
subject: conversational-ai
source_type: slides
original_file: "raw_sources/conversational-ai/sem3/Conversational AI session5.pdf"
sha256: db687266e2e796dba5fa4c1b0c534250c2c0d50ab89d5ddc99caa3b809c66278
page_count: 2
---

# Conversational AI session5

## [Slide 1]

Conversational AI Companion
Session 3 · Dialogue State Tracking
CONVERSATIONAL AI
Dialogue State Tracking
Remembering the conversation: the dialogue/belief state, updating slots across turns,
overwriting on corrections, and why tracking context is hard.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Remembering the conversation
A conversation is more than one turn. “Make it a window seat” means nothing alone. Dialogue
state tracking (DST) keeps a running record of what has been established, so each new turn
updates a shared picture instead of starting fresh.
2
The dialogue state
The dialogue state (or belief state) is the system’s memory of the conversation so far. For
a task, it is the set of slots and their current values: destination = Delhi, date = tomorrow,
seat = ?. Each turn, NLU extracts new information and DST updates the state. The dialogue
manager then looks at the state to decide what to do.
Figure 1: Dialogue state tracking accumulates slots across turns into one running state. Read
left to right.
3
Why tracking is hard
State tracking sounds easy but is not. Users change their mind (“actually, make it Mumbai”),
so the state must be overwritten, not just added to. They refer back (“the earlier one”),
needing memory of past values. And NLU is uncertain, so good systems keep a belief — a
distribution over possible values — rather than one guess. DST turns noisy single turns into a
reliable shared context.
1

## [Slide 2]

Conversational AI Companion
Session 3 · Dialogue State Tracking
Figure 2: The dialogue state shows which slots are filled and which are still missing — here,
time is not yet set.
✎Worked example: Updating across turns
Turn 1: “A flight to Delhi.” State: {dest = Delhi}. Turn 2: “Tomorrow.” State: {dest =
Delhi, date = tomorrow}. Turn 3: “Actually, make it Mumbai.” The destination slot is
overwritten: {dest = Mumbai, date = tomorrow}. The state carries the whole conversation,
correction included, in a few slots.
⋆Everyday picture
Dialogue state is the notepad a good travel agent keeps. Every time you speak, they
scribble or cross out a detail. They never ask you to repeat what you already said, and if
you change your mind, they strike the old value and write the new one.
✗Watch out
A system without proper DST feels broken: it forgets slots, re-asks questions, or ignores
corrections. The subtle bug is failing to overwrite on a change of mind — so the user
says “Mumbai” but the system still books Delhi. Corrections, not just additions, must
update the state.
✓Key takeaway
Dialogue state tracking keeps a running state (belief state) of the conversation —
the slots and their values. Each turn, NLU extracts info and DST updates (adding and
overwriting on a change of mind; worked: Delhi →Mumbai). Hard cases: mind changes,
back-references and NLU uncertainty (keep a belief). Without DST, a system forgets and
re-asks.
2
