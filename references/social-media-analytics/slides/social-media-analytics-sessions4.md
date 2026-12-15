---
subject: social-media-analytics
source_type: slides
original_file: "raw_sources/social-media-analytics/sem3/Social media analytics sessions4.pdf"
sha256: 54ad7603dd7f8f88e8a11e82c86966ef0cbb236a3e33da778171055a6623f892
page_count: 3
---

# Social media analytics sessions4

## [Slide 1]

Social Media Companion
Session 03 · Centrality
SOCIAL MEDIA ANALYTICS
Centrality
Who matters, and how: degree, betweenness, closeness and eigenvector/PageRank,
and why they disagree.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Who matters, and how?
Not all nodes are equal. Centrality measures rank nodes by importance — but “important”
has several meanings, and each centrality captures a different one. Choosing the right centrality
for your question is the key skill, because the “most central” node changes depending on which
measure you use.
2
Four classic centralities
Degree centrality: how many connections a node has — popularity. Betweenness: how
often a node lies on the shortest path between others — a broker or bridge who controls
flow. Closeness: how near a node is to all others — how fast it can reach the whole network.
Eigenvector centrality (and PageRank): importance that comes from being connected to
other important nodes — influence by association.
Figure 1: Centrality measures rank nodes by different kinds of importance. Read left to right.
3
The same node, different ranks
These measures often disagree, and that is the point. A person with many followers scores high
on degree but may be a dead end for information flow. A quiet person who is the only link
between two big communities scores high on betweenness despite few connections. “Who is
most influential?” has no single answer — it depends on which kind of influence you mean.
1

## [Slide 2]

Social Media Companion
Session 03 · Centrality
Figure 2: Four centralities, four meanings of “important”.
✎Worked example: Degree vs betweenness
Imagine two clusters of friends joined by a single person, Bo. Bo has only 2 connections,
so Bo’s degree centrality is low. But every message passing between the two clusters must
go through Bo, so Bo’s betweenness is very high. By degree, Bo looks unimportant; by
betweenness, Bo is the most critical node in the network. Same node, opposite verdicts.
☞The intuition
Think of a city. The degree-central place has the most roads meeting it (a big junction).
The betweenness-central place is the one bridge everyone must cross (block it and the
city splits). The closeness-central place is downtown, near everything. The eigenvector-
central place is the exclusive address connected to all the other important addresses.
Different kinds of “central”.
⋆Everyday picture
Picking influencers for a campaign? Degree finds the popular; betweenness finds the
bridges who spread across communities; eigenvector finds those endorsed by other influen-
tials. PageRank — the eigenvector idea — is literally how early web search ranked pages
by importance. The measure you choose shapes who you target.
✗Watch out
Do not default to degree just because it is easy to compute. The wrong centrality answers
the wrong question — for spreading across communities, a high-degree celebrity may be
less useful than a low-degree bridge. Also, some centralities (betweenness especially) are
expensive on huge graphs, and all of them inherit the bias of the observed network.
2

## [Slide 3]

Social Media Companion
Session 03 · Centrality
✓Key takeaway
Centrality ranks nodes by importance, but each measure means something different.
Degree = popularity (how many); betweenness = broker on shortest paths (controls
flow); closeness = near everyone (fast reach); eigenvector/PageRank = connected to
other important nodes. They disagree (worked: Bo bridges two clusters — low degree,
high betweenness). Choose the centrality for your question; some are expensive and
inherit network bias.
3
