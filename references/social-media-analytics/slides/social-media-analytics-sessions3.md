---
subject: social-media-analytics
source_type: slides
original_file: "raw_sources/social-media-analytics/sem3/Social media analytics sessions3.pdf"
sha256: 481a81c6e06f3df7a4b78ef638030e3142512e7904790b986031e7388a3ed75d
page_count: 3
---

# Social media analytics sessions3

## [Slide 1]

Social Media Companion
Session 04 · Community Detection
SOCIAL MEDIA ANALYTICS
Community Detection
Finding the groups: communities, modularity and Louvain, how echo chambers arise,
and why communities are fuzzy.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Finding the groups
Networks are not uniform. They break into communities: groups of nodes densely connected
to each other but sparsely connected to the rest. Community detection finds these groups
automatically. They often correspond to real things: friend circles, interest groups, political
camps, or echo chambers.
2
Modularity: scoring a grouping
How do you know a grouping is good? The standard score is modularity Q. It compares the
number of edges inside communities to what you would expect by chance. High modularity
means far more within-group edges than random — a strong community structure. Many
algorithms (like the Louvain method) work by maximising modularity: shuffling nodes
between groups until Q is as high as possible.
Figure 1: Community detection finds densely-connected groups. Read left to right.
3
Why communities matter
Communities explain a lot of social behaviour.
Information often spreads fast within a
community but struggles to cross between them.
That is the mechanism behind echo
chambers and filter bubbles: people mostly hear from their own group. Detecting communities
lets you see these divisions, find the rare bridges between them, and understand why some
ideas stay trapped in one cluster.
1

## [Slide 2]

Social Media Companion
Session 04 · Community Detection
Figure 2: Modularity: higher Q means stronger community structure than random.
✎Worked example: Reading modularity
Split a network randomly into groups and compute modularity. You get something near
Q ≈0.05, barely better than chance, because random groups have no real density. Now
run a community-detection algorithm and it finds groups with Q ≈0.42: far more edges
inside groups than expected. The jump from 0.05 to 0.42 is the signal that real community
structure exists.
☞The intuition
Think of a school. Students cluster into friend groups — lots of ties within each group,
few across. Community detection is the algorithm equivalent of standing back and seeing
those clusters form, without being told who is friends with whom in advance. Modularity
is how it measures “yes, these really are tight groups”.
⋆Everyday picture
Community detection reveals political polarisation on social platforms, customer segments
for marketing, and groups of coordinated accounts. When analysts show two well-separated
“blobs” in a network of who-retweets- whom, that picture came from community detection
plus a layout algorithm.
✗Watch out
Communities are fuzzy, not crisp. People belong to many groups at once (overlapping
communities), and algorithms can impose a clean split where reality is blurry. Modularity
also has a resolution limit — it can miss small communities inside big ones. Treat
detected communities as a useful lens, not ground truth, and sanity-check them against
what you know.
2

## [Slide 3]

Social Media Companion
Session 04 · Community Detection
✓Key takeaway
Community detection finds groups that are densely connected within and sparse
between. The standard score is modularity Q: within-group edges vs chance; algorithms
like Louvain maximise it (worked: random Q≈0.05 vs real Q≈0.42). Communities explain
echo chambers (fast spread within, slow across). But they are fuzzy/overlapping, and
modularity has a resolution limit — a lens, not ground truth.
3
