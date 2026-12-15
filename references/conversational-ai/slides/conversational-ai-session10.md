---
subject: conversational-ai
source_type: slides
original_file: "raw_sources/conversational-ai/sem3/Conversational AI session10.pdf"
sha256: e91b11a24005fcf2ee18f08ea33ec1e189ef57b4aecc4e821ae5a58933af1916
page_count: 2
---

# Conversational AI session10

## [Slide 1]

Conversational AI Companion
Session 5 · Dialogue Management
CONVERSATIONAL AI
Dialogue Management
Deciding what to do next: dialogue acts (request, confirm, inform, execute), the
frame-based slot-filling policy, and why hand-written rules get brittle.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Deciding what to do next
NLU understood the turn and DST updated the state. Now the dialogue manager must act:
ask for a missing detail, confirm, or complete the task. The rule that maps state to action is the
dialogue policy — the brain of a task-oriented system.
2
Dialogue acts
Systems act through a small set of dialogue acts: request (ask for a slot), confirm (check
a value), inform (give information) and execute (do the task, e.g. book). The policy picks
the next act from the current state. Choosing the right act, in the right order, is what makes a
dialogue feel smooth rather than robotic.
Figure 1: Dialogue acts are the small vocabulary of moves a system can make: request, confirm,
inform, execute.
3
Frame-based slot filling
1

## [Slide 2]

Conversational AI Companion
Session 5 · Dialogue Management
The classic task policy is frame-based. The frame is the set of slots a task needs. The policy
is a simple rule: if a required slot is empty, request it; once all are filled, confirm and execute.
This handles users who give slots in any order, or many at once. It is transparent and reliable,
which is why it still runs real systems.
Figure 2: The dialogue policy reads the state: if slots are missing it asks, otherwise it confirms
and executes. Read left to right.
✎Worked example: A frame-based turn
Flight frame needs {destination, date}. State so far: {destination = Delhi}. The date slot
is empty, so the policy chooses request(date): “What day would you like to fly?” Once
date arrives, both slots are full, so the policy moves to confirm then execute. The rule is
just: fill the frame, then act.
⋆Everyday picture
A frame-based policy is a checklist at a counter. The clerk glances at the form, sees which
boxes are blank, and asks only about those. When the form is complete, they read it back
to confirm and then process it. No blank box, no needless question.
✗Watch out
Hand-written policies get brittle as tasks grow: every new slot, exception and ordering
rule is another branch to maintain. They also handle the unexpected poorly — an
off-script user breaks the flow. This is exactly where learned policies (next session) start
to pay off.
✓Key takeaway
The dialogue manager maps state to action via the dialogue policy, using dialogue
acts: request, confirm, inform, execute. The classic frame-based policy fills a frame
of slots: request empty slots, then confirm and execute (worked: request(date) when date
is missing). It is transparent and reliable but gets brittle and handles the unexpected
poorly.
2
