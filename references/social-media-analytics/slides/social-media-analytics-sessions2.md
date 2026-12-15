---
subject: social-media-analytics
source_type: slides
original_file: "raw_sources/social-media-analytics/sem3/Social media analytics sessions2.pdf"
sha256: e0292dc885b38b1fbfd875a78ac04d433901ce69e193e483c891fe501eb5d39c
page_count: 3
---

# Social media analytics sessions2

## [Slide 1]

Social Media Companion
Session 02 · Network Graphs
SOCIAL MEDIA ANALYTICS
Network Graphs
Social data as a graph: nodes and edges, directed vs undirected, degree, and the
scale-free, small-world shape.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Social data as a graph
The structure lens starts by modelling social data as a graph: a set of nodes (people or
accounts) joined by edges (connections). An edge might be a follow, a friendship, a mention
or a retweet. Once the data is a graph, the whole toolbox of network analysis applies.
2
Directed vs undirected
Edges come in two kinds. Undirected edges are mutual — a Facebook friendship goes both
ways. Directed edges have a direction — on Twitter, you can follow someone who does not
follow you back. The degree of a node is its number of connections; directed graphs split this
into in-degree (followers) and out-degree (following). These simple counts already say a lot.
Figure 1: A social network is a graph of nodes (people) and edges (ties). Read left to right.
3
The shape of social graphs
Social graphs are not random. Their degree distribution follows a power law (roughly):
a few nodes have huge degree (the hubs, like celebrities), while most nodes have very few
connections — a long tail. This “scale-free” shape, plus the small-world effect (short paths
between almost anyone), is what makes social networks spread information so fast.
1

## [Slide 2]

Social Media Companion
Session 02 · Network Graphs
Figure 2: Degree distribution: a few hubs with huge degree, a long tail of low-degree nodes.
✎Worked example: Six degrees of separation
The small-world effect says almost any two people are connected by a short chain.
Roughly, the average path length grows like log(N). If everyone has about 50 contacts,
then in two hops you can reach 502 = 2500 people, in four hops 504 ≈6 million, and in six
hops 506 ≈15 billion — more than the planet. Hence “six degrees of separation”.
☞The intuition
Picture the network as airports and flights. A few giant hub airports connect to almost
everywhere; most small airports have a handful of routes. To get between two small towns
you usually route through a hub. Social hubs (influential accounts) play the same role —
which is why they matter so much for spreading anything.
⋆Everyday picture
“Mutual friends”, “people you may know”, and who can see a viral post all come from the
graph structure. When a platform suggests a connection, it is reasoning over this network
— finding people a short path away, often through a shared hub.
✗Watch out
A graph is a model, and modelling choices matter. Is a retweet the same kind of edge
as a follow? Should edges be weighted by how often two people interact? Treating all
edges as identical can mislead. And the graph you can observe (from a platform’s public
data) is only a partial, possibly biased, view of the true network.
✓Key takeaway
Social data becomes a graph: nodes (people) joined by edges (follows, friendships,
mentions). Edges are undirected (mutual) or directed (in-degree = followers, out-degree
= following). Social graphs are scale-free — a power-law degree distribution with a few
2

## [Slide 3]

Social Media Companion
Session 02 · Network Graphs
hubs and a long tail — and small-world (worked: 506 ≈15B gives six degrees). The
observed graph is a partial, biased view.
3
