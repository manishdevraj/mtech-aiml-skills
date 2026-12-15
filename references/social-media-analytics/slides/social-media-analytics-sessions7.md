---
subject: social-media-analytics
source_type: slides
original_file: "raw_sources/social-media-analytics/sem3/Social media analytics sessions7.pdf"
sha256: 3a2fc94abf3daf492093ce87b786742c846b244422921a89fa03868c8e2486a0
page_count: 3
---

# Social media analytics sessions7

## [Slide 1]

Social Media Companion
Session 07 · Topic Detection
SOCIAL MEDIA ANALYTICS
Topic Detection
What people are talking about: topics as word clusters, LDA, posts as mixtures, and
why topics need human interpretation.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
What are people talking about?
Sentiment tells you how people feel; topic detection tells you what about. It discovers the
main themes in a large pile of posts automatically, without being told the topics in advance. It
turns a million unreadable posts into a handful of labelled themes: sport, politics, tech, and so
on.
2
Topics as word clusters
The core idea: a topic is a group of words that tend to appear together. Posts about football
share words like “goal”, “team”, “match”; posts about elections share “vote”, “party”, “poll”.
Topic modelling (classically LDA, latent Dirichlet allocation) finds these co-occurring word
groups statistically. Each discovered topic is a distribution over words, and each post is a
mix of topics.
Figure 1: Topic detection groups posts by the themes they share. Read left to right.
3
Posts are mixtures
A key insight: a post is usually not about one topic but a mixture. A post saying “the new
stadium’s tech is amazing but the ticket prices are a political scandal” blends sport, tech and
politics. Topic models capture this by assigning each post proportions across topics, rather
than forcing one label. That flexibility matches how people actually write.
1

## [Slide 2]

Social Media Companion
Session 07 · Topic Detection
Figure 2: Topics are clusters of words that co-occur across many posts.
✎Worked example: Reading a discovered topic
A topic model runs on a week of posts and surfaces a topic whose top words are “vote,
poll, party, election, candidate”. You, the analyst, read those words and label it
“politics”. Another topic reads “goal, team, match, score, player” — “sport”. The model
found the word clusters; the human supplied the names. That split of labour is how topic
modelling is used.
☞The intuition
Imagine dumping thousands of posts on a table and sorting them into piles where the piles
“feel” similar — without knowing the categories first. Topic detection is the automatic
version: it notices which words keep company and forms piles. You then glance at each
pile’s typical words and name it.
⋆Everyday picture
News aggregators group articles into stories; brands discover what aspects of a product
people discuss (battery, camera, price); researchers map the themes of a public debate.
When a dashboard shows “top topics this week”, topic detection built those clusters from
the raw text.
✗Watch out
Topic models need interpretation — the algorithm outputs word clusters, but a human
must judge whether they are meaningful and name them. Results depend on choices like
the number of topics (too few blurs themes, too many fragments them). And a topic
is a statistical pattern, not a guaranteed real theme — some “topics” are just noise or
boilerplate. Always eyeball the top words.
2

## [Slide 3]

Social Media Companion
Session 07 · Topic Detection
✓Key takeaway
Topic detection discovers the themes in many posts automatically. A topic is a group
of co-occurring words; topic modelling (e.g. LDA) finds them statistically, with
each topic a word distribution and each post a mixture of topics (worked: “vote, poll,
party” →“politics”). The algorithm finds clusters; a human names them. Choices like
the number of topics matter — always eyeball the top words.
3
