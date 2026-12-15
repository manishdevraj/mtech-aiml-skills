---
subject: conversational-ai
source_type: slides
original_file: "raw_sources/conversational-ai/sem3/Conversational AI session6.pdf"
sha256: abd0f54a74b6ac24a90a9843e1d2dae4e661963c6c731755690e31d35f9dd1d8
page_count: 2
---

# Conversational AI session6

## [Slide 1]

Conversational AI Companion
Session 6 · Reinforcement Learning for Dialogue
CONVERSATIONAL AI
Reinforcement Learning for Dia-
logue
Learning a dialogue policy: the dialogue as an MDP (state, action, reward), designing
a task-success reward, and the pitfalls of sample cost and reward gaming.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Learning to converse
Hand-written policies do not scale. A better idea: let the system learn a policy from experience,
using reinforcement learning (RL). Frame the dialogue as a decision problem, define success,
and let the system discover a policy that works.
2
Dialogue as an MDP
A conversation fits the RL frame, the Markov Decision Process. The state is the dialogue
so far (the belief state). The action is the next dialogue act. The reward scores how well the
conversation is going. The system learns a policy — state to action — that maximises total
reward over the whole dialogue, not just the next turn.
Figure 1: Dialogue as an MDP: state, action and reward, learning a policy that maximises task
success. Read left to right.
3
Designing the reward
Reward design is the task definition. A common scheme: a big bonus for task success (the
booking completed), a small penalty per turn (be efficient, do not ramble), and a penalty for
failure. The system then learns to finish the task in as few turns as possible without failing.
Change the reward and you change the whole behaviour.
1

## [Slide 2]

Conversational AI Companion
Session 6 · Reinforcement Learning for Dialogue
Figure 2: A dialogue reward: reward success (+20), penalise each turn (-1) and failure (-10) to
learn short, successful dialogues.
✎Worked example: Why the per-turn penalty
Reward: +20 for success, −1 per turn, −10 for failure. A dialogue that succeeds in 3 turns
scores 20 −3 = 17. One that succeeds in 8 turns scores 20 −8 = 12. Both succeed, but
the shorter one scores higher. So the learned policy asks only the questions it needs —
efficiency falls out of the reward.
⋆Everyday picture
Training a dialogue policy with RL is like coaching by results, not scripts. You do not tell
the agent exactly what to say. You reward conversations that end well and quickly, and
over many practice dialogues it works out a smooth strategy on its own.
✗Watch out
RL dialogue is sample-hungry — it needs many conversations, so systems often train
against a user simulator, which may not match real users. And rewards are easy to get
wrong: reward only success and the agent may stall to avoid failing, or game the metric.
Reward shaping needs care.
✓Key takeaway
Reinforcement learning lets a system learn a dialogue policy. Frame the dialogue as
an MDP: state (dialogue so far), action (dialogue act), reward (task success). A typical
reward gives +success, −1/turn, −failure (worked: 3 turns score 17 > 12 for 8 turns), so
efficiency emerges. Watch sample cost, user simulators and reward gaming.
2
