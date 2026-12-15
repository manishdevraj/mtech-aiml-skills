---
source: Session 4.pptx
course: social-media-analytics
kind: slides
module: unspecified
total_slides: 77
ingested_at: 2026-12-15
---

# Session 4

<!-- slide:1 -->
## Slide 1: Session 4 · Graph Essentials Social Media Analytics Zafarani, Abbasi & Liu — Social Media Mining, Ch. 2

> **Speaker Notes:** Welcome. Today builds the vocabulary and tools of graphs that every later session (network measures, models, communities) depends on.

<!-- slide:2 -->
## Slide 2

OPENING
Session roadmap — and why it matters later
Social Media Analytics
2
I
Opening
1–6
II
Degree & degree distribution
7–13
III
Types of graphs
14–22
IV
Representing graphs
23–27
V
Connectivity
28–36
VI
Special graphs
37–45
VII
Graph algorithms
46–67
VIII
Wrap-up & practice
68–72
Today’s concepts feed forward
Session 5 · Network Measures
degree & adjacency matrix → centrality; BFS & shortest paths → closeness, betweenness; random walk → PageRank
Session 6 · Network Models
degree distribution, power law, diameter → random, small-world & preferential-attachment models
Session 7 · Communities
subgraphs, components, complete graphs (cliques), bipartite / affiliation networks
Session 8 · Girvan–Newman
bridges & shortest paths → edge betweenness and community splitting

> **Speaker Notes:** Walk through the eight parts. Point to the right column: each concept today returns in a later session.

<!-- slide:3 -->
## Slide 3

OPENING
Why graphs? Social media is relationships
Social Media Analytics
3
Raw interaction records
Asha follows Ben
Ben replies to Chen
Chen shares Dev’s post
Dev and Asha are friends
Ben mentions Dev
The same data as a graph
Asha
Ben
Chen
Dev
one-way action
mutual friendship
Who is connected to whom?
Who is structurally central?
How far does information travel?

> **Speaker Notes:** Social media data is mostly about who interacts with whom. Turning interactions into nodes and edges lets us ask structural questions.

<!-- slide:4 -->
## Slide 4

OPENING
A social network as a graph: seven friends
Social Media Analytics
4
Jacie
John
Juan
Jack
Julia
Jade
Jeff
Hypothetical social theory
“The more individuals you know, the more influential you are.”
In graph terms
most influential = node with the maximum degree → Juan knows 4 people
Keep in mind
Degree is only one notion of importance — Session 5 adds several others.
Book: Figure 2.1 (redrawn)
→ Session 5: centrality

> **Speaker Notes:** Book Figure 2.1. Each person is a node; each friendship an edge. Under the hypothetical theory, Juan, with four friends, is most influential.

<!-- slide:5 -->
## Slide 5

OPENING
The mathematical definition: G(V, E)
Social Media Analytics
5
Jacie
John
Juan
Jack
Julia
Jade
Jeff
G = (V, E) — a set of nodes V and a set of edges E
V = {Jacie, John, Juan, Jack, Julia, Jade, Jeff}
|V| = n = 7 (the size of the graph)
E = {(Jacie, John), (Jacie, Juan), (John, Juan), (Juan, Jade), (Juan, Julia), (Jack, Julia), (Julia, Jeff), (Jade, Jeff)}
|E| = m = 8
Vocabulary that means the same thing
node = vertex · actor (social setting)
edge = link · relationship · (social) tie
Book: §2.1.1–2.1.2, eqs 2.1–2.2

> **Speaker Notes:** A graph is a pair of sets. The size of the graph is the number of nodes. For Fig 2.1, n = 7 and m = 8.

<!-- slide:6 -->
## Slide 6

OPENING
Neighbourhood: who is directly connected?
Social Media Analytics
6
Undirected — N(v)
Jacie
John
Juan
Jack
Julia
Jade
Jeff
N(Jade) = {Jeff, Juan}
Directed — Nin(v), Nout(v)
v1
v2
v3
v7
v4
v5
v6
Nin(v2) = {v3} Nout(v2) = {v1, v3}
Book: Figures 2.1 and 2.2(a), §2.1.2

> **Speaker Notes:** Undirected: N(v). Directed: incoming and outgoing neighbours. In Fig 2.2(a), v3 points to v2, and v2 points to v1 and v3.

<!-- slide:7 -->
## Slide 7

DEGREE
Degree: counting a node’s connections
Social Media Analytics
7
Undirected
A
B
C
D
dA = 3 (edges touching A)
Directed
B
X
Y
Z
dBin = 2 dBout = 1

| Platform | Graph quantity | Meaning |
| --- | --- | --- |
| Facebook (undirected) | degree | number of friends |
| Twitter / X (directed) | in-degree · out-degree | followers · followees |

→ Session 5: degree centrality

> **Speaker Notes:** Degree in undirected graphs; in- and out-degree in directed graphs. Facebook degree = number of friends; Twitter in-degree = followers, out-degree = followees.

<!-- slide:8 -->
## Slide 8

DEGREE
Worked example: degrees in the seven-friend graph
Social Media Analytics
8
Jacie
John
Juan
Jack
Julia
Jade
Jeff
2
2
4
1
3
2
2

| Node | Degree |
| --- | --- |
| Jacie | 2 |
| John | 2 |
| Juan | 4 |
| Jack | 1 |
| Julia | 3 |
| Jade | 2 |
| Jeff | 2 |
| Sum | 16 |

16 = 2 × 8
Σ di = 2|E|
i
Why? (Theorem 2.1)
Every edge has two endpoints, so it adds 1 to the degree of each — every edge is counted twice.
Book: Figure 2.1; Theorem 2.1, eq 2.3

> **Speaker Notes:** Count edges per node. The total, 16, is exactly twice the 8 edges: each edge has two endpoints and adds 1 to each.

<!-- slide:9 -->
## Slide 9

DEGREE
Two consequences: Lemma 2.1 and Lemma 2.2
Social Media Analytics
9
Lemma 2.1 (undirected)
The number of odd-degree nodes is even.
Jacie
John
Juan
Jack
Julia
Jade
Jeff
Odd degrees in Fig 2.1: Jack (1) and Julia (3) → 2 nodes, an even number ✓
Lemma 2.2 (directed)
Σ diout = Σ djin ( = |E| )
v1
v2
v3
v7
v4
v5
v6

|  | v1 | v2 | v3 | v4 | v5 | v6 | v7 | Σ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| out | 0 | 2 | 1 | 1 | 0 | 2 | 1 | 7 |
| in | 1 | 1 | 2 | 1 | 2 | 0 | 0 | 7 |

Book: Lemmas 2.1–2.2; Figures 2.1, 2.2(a)

> **Speaker Notes:** Lemma 2.1: since the degree sum is even, the odd-degree nodes must come in an even number. Lemma 2.2: every directed edge contributes one out-degree and one in-degree.

<!-- slide:10 -->
## Slide 10

DEGREE
Degree distribution: how degrees are spread
Social Media Analytics
10
pd = nd / n
nd = number of nodes with degree d
Meaning
pd = probability that a randomly selected node has degree d
It is a probability distribution
Σd pd = 1
Example 2.1 — Figure 2.1

| d | Nodes | nd | pd |
| --- | --- | --- | --- |
| 1 | Jack | 1 | 1/7 |
| 2 | Jacie, John, Jade, Jeff | 4 | 4/7 |
| 3 | Julia | 1 | 1/7 |
| 4 | Juan | 1 | 1/7 |
| Total |  | 7 | 1 |

Most common degree: d = 2 (p2 = 4/7 ≈ 0.57)
Book: §2.1.3, eq 2.5, Example 2.1

> **Speaker Notes:** p_d is the probability that a randomly chosen node has degree d. In Fig 2.1, four of seven nodes have degree 2.

<!-- slide:11 -->
## Slide 11

DEGREE
Plotting the degree distribution
Social Media Analytics
11
y = number of nodes nd
y = fraction of nodes pd
Same shape, different scale. Fractions (pd) let you compare networks of different sizes.
Book: Example 2.1 data, plotted

> **Speaker Notes:** Same bars, two y-axis choices: counts n_d or fractions p_d. Fractions let us compare networks of different sizes.

<!-- slide:12 -->
## Slide 12

DEGREE
Power law: many small, a few huge
Social Media Analytics
12
hub
A hub-dominated network
Long right tail (illustrative counts)
Book, Fig 2.3: Facebook, May 2012 (global & US users), plotted on log–log axes.
Many users have few friends; a handful have very many.
Caution
A hub has many ties — that alone does not prove influence, sentiment or trust.
Book: Example 2.2, Figure 2.3 (not reproduced)
→ Session 6: network models

> **Speaker Notes:** Book Fig 2.3: Facebook, May 2012, log-log axes. Most users have few friends; a handful have very many. High degree does not automatically mean influence.

<!-- slide:13 -->
## Slide 13

DEGREE · ACTIVITY
Quick check: is this degree sequence possible?
Social Media Analytics
13
A simple graph has 7 nodes with degrees
{4, 4, 4, 3, 5, 7, 2}
✎ Think for 2 minutes
Exercise 2 from the chapter
Answer — two independent reasons it is impossible
1 · Parity
Sum = 29, which is odd. But Σdi = 2|E| must be even (Theorem 2.1).
2 · Maximum degree
With 7 nodes, a node has at most 6 neighbours (no loops or repeated edges). Degree 7 cannot exist.
Book: Exercise 2, §2.9

> **Speaker Notes:** Give 2 minutes. Reason 1: sum is 29, odd, but must be 2|E|. Reason 2: in a simple graph a node can have at most n-1 = 6 neighbours, so degree 7 is impossible.

<!-- slide:14 -->
## Slide 14

TYPES OF GRAPHS
Subgraphs: zooming into part of a network
Social Media Analytics
14
Jacie
John
Juan
Jack
Julia
Jade
Jeff
G — the full network
G′ — extracted subgraph
Jacie
John
Juan
Julia
Formal definition
E ⊆ V × V
V′ ⊆ V, E′ ⊆ (V′ × V′) ∩ E
Why it matters
Analyse one community, campaign or time window. Keeping all edges among V′ gives the induced subgraph (shown).
Book: eqs 2.7–2.9 · “induced subgraph” is an added term
→ Session 7: communities

> **Speaker Notes:** A subgraph keeps a subset of nodes and only edges among them that existed in the original. Useful for focusing on a community or campaign.

<!-- slide:15 -->
## Slide 15

TYPES OF GRAPHS
Null graph vs empty graph
Social Media Analytics
15
Null graph
∅
V = E = ∅
no nodes — and so no edges
Empty graph
A
B
C
E = ∅
nodes exist, but no edges
Neither
A
B
C
E ≠ ∅
at least one edge
Every null graph is empty — but an empty graph need not be null.
Book: §2.3, eqs 2.11–2.12

> **Speaker Notes:** Null graph: no nodes at all. Empty (edgeless) graph: nodes but no edges. Every null graph is empty, not vice versa.

<!-- slide:16 -->
## Slide 16

TYPES OF GRAPHS
Directed vs undirected graphs
Social Media Analytics
16
(a) Directed — e.g. Twitter / X follow
v1
v2
v3
v7
v4
v5
v6
(b) Undirected — e.g. Facebook friends
v1
v2
v3
v7
v4
v5
v6
e(v1, v2) ≠ e(v2, v1)
Arrow starts at vi, ends at vj. Adjacency matrix is generally not symmetric.
e(v1, v2) = e(v2, v1)
Connected both ways. Adjacency matrix is symmetric: A = AT.
Book: Figure 2.2, §2.1.2, §2.3

> **Speaker Notes:** Fig 2.2. Twitter follow is one-way (directed); Facebook friendship is mutual (undirected). The adjacency matrix of an undirected graph is symmetric.

<!-- slide:17 -->
## Slide 17

TYPES OF GRAPHS
Mixed graphs: both kinds of edges
Social Media Analytics
17
Ana
Bo
Cy
Di
Ed
Fe
Mixed graph
contains both directed and undirected edges
mutual friendship (undirected)
one-way follow (directed)
Design question
Each relationship type needs its own edge semantics — decide before you analyse.
Book: §2.3 · classroom example

> **Speaker Notes:** A mixed graph has both directed and undirected edges, e.g. mutual friendships plus one-way follows on the same platform.

<!-- slide:18 -->
## Slide 18

TYPES OF GRAPHS
Simple graphs, self-loops and multigraphs
Social Media Analytics
18
Simple graph
Self-loop
Multigraph
A
B
A
A
B
friend · colleague · group
At most one edge between any pair of nodes
e(vi, vi) — stored on the diagonal of the adjacency matrix
Several edges between one pair; matrix entries can exceed 1 (here AAB = 3)
Social media is naturally a multigraph: two people can be friends, colleagues and group members at once — one edge per relationship.
Book: §2.1.2 (loops), §2.3 (simple graphs & multigraphs)

> **Speaker Notes:** Simple: at most one edge per pair. Loop: an edge from a node to itself, on the matrix diagonal. Multigraph: several edges between the same pair, e.g. friend + colleague + group member.

<!-- slide:19 -->
## Slide 19

TYPES OF GRAPHS
Weighted graphs: G(V, E, W)
Social Media Analytics
19
Road map — weight = distance (km)
A
B
C
D
E
120
95
80
60
150
70
Web graph — weight = number of links
site 1
site 2
site 3
3
1
2
5
self-link

| Notation | Meaning |
| --- | --- |
| G(V, E, W) | W = weights, \|W\| = \|E\| |
| Aij = wij | matrix stores the weight instead of 1 |
| edge exists ⇔ Wij ≠ 0 | one matrix holds both E and W |

Book: §2.3 Weighted graphs · examples redrawn

> **Speaker Notes:** Weights attach a number to each edge: distance, interaction count, cost. The web graph: directed, weights = number of links, loops allowed.

<!-- slide:20 -->
## Slide 20

TYPES OF GRAPHS
Signed graphs: friends, foes and status
Social Media Analytics
20
v2
v1
v3
−
−
+
Figure 2.5 — a signed graph
A special weighted graph with binary weights (+/−). Directed: one-sided view. Undirected: mutual.
Reading 1 · Friend or foe
+ = friendship, − = enmity
Directed: “I see you as a foe” (not necessarily mutual).
Reading 2 · Social status
+ = higher status, − = lower status
A school principal → student carries + (principal ranks higher).
Book: Figure 2.5, §2.3 Signed edges
→ Session 5: balance & status

> **Speaker Notes:** Signed graph: weights are + or -. Two readings in the book: friend/foe, and social status (a principal has higher status than a student).

<!-- slide:21 -->
## Slide 21

TYPES OF GRAPHS
Reference card: types of graphs
Social Media Analytics
21
∅
Null
no nodes
—
Empty
nodes, no edges
new users, no ties yet
Directed
edges have direction
follow, reply, mention
Undirected
mutual edges
Facebook friendship
Mixed
both kinds
friends + follows
Simple
≤ 1 edge per pair
one tie type
Multigraph
parallel edges
friend + colleague
3
7
2
Weighted
numbers on edges
interaction counts
+
−
+
Signed
+ / − edges
trust vs distrust
Book: §2.3 summarised

> **Speaker Notes:** Quick reference. One defining property and one social media example per type.

<!-- slide:22 -->
## Slide 22

TYPES OF GRAPHS · ACTIVITY
Think: two ways to make a directed graph undirected
Social Media Analytics
22
A
B
C
Original (directed)
A → B one-way; A ↔ C mutual
Method 1 · either way
A′ij = min(1, Aij + Aji)
A
B
C
Keeps every interaction; may overstate weak one-way ties.
Method 2 · both ways
A′ij = Aij × Aji
A
B
C
Keeps only reciprocated ties; loses one-way information.
✎ Which suits “friendship”?
Book: Exercise 1, §2.9

> **Speaker Notes:** Exercise 1. Method 1 keeps an edge if either direction exists (like OR). Method 2 keeps only reciprocated edges (like AND). Discuss which suits which question.

<!-- slide:23 -->
## Slide 23

REPRESENTING GRAPHS
Why computers need structured representations
Social Media Analytics
23
v1
v2
v3
v4
v6
v5
A drawing is for humans…
…algorithms need data structures
Adjacency matrix — n × n grid of 0/1 or weights
Adjacency list — each node → list of neighbours
Edge list — one row per edge (vi, vj)
A good representation must…
1
not lose information
2
be easy for computers to manipulate
3
allow mathematical methods to be applied
Book: §2.2 (three requirements)

> **Speaker Notes:** Pictures are for humans. Algorithms need data structures that lose no information, are easy to manipulate, and support mathematics.

<!-- slide:24 -->
## Slide 24

REPRESENTING GRAPHS
Adjacency matrix (sociomatrix)
Social Media Analytics
24

|  | v1 | v2 | v3 | v4 | v5 | v6 |
| --- | --- | --- | --- | --- | --- | --- |
| v1 | 0 | 1 | 0 | 0 | 0 | 0 |
| v2 | 1 | 0 | 1 | 1 | 0 | 0 |
| v3 | 0 | 1 | 0 | 1 | 0 | 0 |
| v4 | 0 | 1 | 1 | 0 | 1 | 1 |
| v5 | 0 | 0 | 0 | 1 | 0 | 0 |
| v6 | 0 | 0 | 0 | 1 | 0 | 0 |

A24 = A42 = 1
edge v2–v4 appears twice → symmetric
Aij = 1 if vi is connected to vj, 0 otherwise
Diagonal: self-links (loops)
Sparse: 12 of 36 cells are 1
Weights: any real number = tie strength
Book: Figure 2.4, eq 2.10
→ Session 5: eigenvector centrality

> **Speaker Notes:** Book Fig 2.4. Row i, column j = 1 when v_i and v_j are connected. Undirected, so symmetric. Diagonal would hold loops. Only 12 of 36 cells are 1: sparse.

<!-- slide:25 -->
## Slide 25

REPRESENTING GRAPHS
Matrices for directed and weighted graphs
Social Media Analytics
25
Directed — row = from, column = to
A
B
C

| from \ to | A | B | C |
| --- | --- | --- | --- |
| A | 0 | 1 | 1 |
| B | 0 | 0 | 1 |
| C | 1 | 0 | 0 |

AAB = 1 but ABA = 0 → not symmetric
Weighted — cell = weight
A
B
C
5
2
8

|  | A | B | C |
| --- | --- | --- | --- |
| A | 0 | 5 | 8 |
| B | 5 | 0 | 2 |
| C | 8 | 2 | 0 |

Undirected + weighted → symmetric, with weights
Book: §2.2, §2.3 · classroom example

> **Speaker Notes:** Directed: row = from, column = to, so the matrix is not symmetric. Weighted: store the weight in the cell.

<!-- slide:26 -->
## Slide 26

REPRESENTING GRAPHS
Adjacency list and edge list
Social Media Analytics
26
v1
v2
v3
v4
v6
v5
Adjacency list (Table 2.1)

| Node | Connected to |
| --- | --- |
| v1 | v2 |
| v2 | v1, v3, v4 |
| v3 | v2, v4 |
| v4 | v2, v3, v5, v6 |
| v5 | v4 |
| v6 | v4 |

Edge list

| vi | vj |
| --- | --- |
| v1 | v2 |
| v2 | v3 |
| v2 | v4 |
| v3 | v4 |
| v4 | v5 |
| v4 | v6 |

In an undirected graph, each edge appears in the neighbour lists of BOTH connected vertices.
Example: Edge v2–v4 appears in the lists of both v2 & v4
Edge lists match raw logs (source, target, weight) — e.g. one row per reply or mention.
Each edge is recorded exactly ONCE as a pair of vertices.
Book: Table 2.1, §2.2 Edge List

> **Speaker Notes:** Same Fig 2.4 graph. Adjacency list: each node with its neighbours (undirected edges appear in both lists). Edge list: one pair per edge, natural for interaction logs.

<!-- slide:27 -->
## Slide 27

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:28 -->
## Slide 28

CONNECTIVITY
Adjacent nodes and incident edges
Social Media Analytics
28
u
v
w
edge (u, v)
edge (v, w)
Adjacent nodes
v1 adjacent to v2 ≡ e(v1, v2) ∈ E
u–v and v–w are adjacent pairs.
Directed rule: the end of one edge must be the start of the other
u
v
w
✓ incident
u
v
w
✗ not incident
Book: Figure 2.6, eqs 2.13–2.14

> **Speaker Notes:** Nodes are adjacent if an edge joins them. Edges are incident if they share an endpoint. In directed graphs, the end of one must be the start of the other.

<!-- slide:29 -->
## Slide 29

CONNECTIVITY
Traversing edges: walks
Social Media Analytics
29
v5
v2
v4
v6
v1
v3
2
3
1
4
Walk v4 → v3 → v6 → v4 → v2
visits v4 twice — allowed in a walk
Walk
a sequence of incident edges traversed one after another
Length
number of edges traversed — here 4
Open walk
ends somewhere else: v1 ≠ vn+1 (this one: v4 → v2)
Closed walk
returns to the start: v1 = vn+1
Book: Figure 2.7, §2.4 Walk

> **Speaker Notes:** A walk is a sequence of incident edges traversed one after another. Open if it ends elsewhere; closed if it returns. Length = number of edges.

<!-- slide:30 -->
## Slide 30

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:31 -->
## Slide 31

CONNECTIVITY
Walk, trail, path, tour, cycle — what may repeat?
Social Media Analytics
31

|  | Repeat nodes? | Repeat edges? | Closed? |
| --- | --- | --- | --- |
| Walk | ✓ allowed | ✓ allowed | either |
| Trail | ✓ allowed | ✗ no | either |
| Tour / circuit | ✓ allowed | ✗ no | yes (closed trail) |
| Path | ✗ no | ✗ no | no |
| Cycle | only start = end | ✗ no | yes (closed path) |

Walks
Trails
Paths
closed → cycles
Every path is a trail, and every trail is a walk. Length = number of edges. In directed graphs, follow the arrows (directed paths).
Book: §2.4 Walk, Path, Trail, Tour, and Cycle

> **Speaker Notes:** Walk: anything may repeat. Trail: no repeated edges. Path: no repeated nodes (hence no repeated edges). Tour = closed trail. Cycle = closed path.

<!-- slide:32 -->
## Slide 32

CONNECTIVITY
Worked example: classify five sequences
Social Media Analytics
32

| Sequence | Walk | Trail | Path | Tour | Cycle |
| --- | --- | --- | --- | --- | --- |
| v4, v3, v6, v4, v2 | ✓ | ✓ | — | — | — |
| v4, v3 | ✓ | ✓ | ✓ | — | — |
| v4, v3, v6, v4 | ✓ | ✓ | — | ✓ | ✓ |
| v4, v3, v6, v4, v3 | ✓ | — | — | — | — |
| v1, v3, v6, v4, v2, v5 | ✓ | ✓ | ✓ | — | — |

Row 3: a closed path (only v4 repeats, as start = end) — so it is both a tour and a cycle. Row 4 reuses edge v4→v3: walk only.
Book: Figure 2.7 and its caption

|  | Repeat nodes? | Repeat edges? | Closed? |
| --- | --- | --- | --- |
| Walk | ✓ allowed | ✓ allowed | either |
| Trail | ✓ allowed | ✗ no | either |
| Tour / circuit | ✓ allowed | ✗ no | yes (closed trail) |
| Path | ✗ no | ✗ no | no |
| Cycle | only start = end | ✗ no | yes (closed path) |


> **Speaker Notes:** Rows 1-3 are the book examples; rows 4-5 are added. Row 4 repeats edge v4 to v3, so it is only a walk.

<!-- slide:33 -->
## Slide 33

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:34 -->
## Slide 34

CONNECTIVITY
Connected, strongly and weakly connected
Social Media Analytics
34
v1
v2
v4
v3
Connected
a path between every pair
v1
v2
v4
v3
Disconnected
some pair has no path (v4)
v1
v2
v4
v3
Strongly connected
a directed path both ways for every pair
v1
v2
v4
v3
Weakly connected
connected only if arrows are ignored (nothing leaves v3)
Book: Figure 2.9 & §2.4 Connectivity · (c)–(d) redrawn as simpler examples

> **Speaker Notes:** Connected: a path between every pair. Directed: strongly connected follows arrows; weakly connected ignores them.

<!-- slide:35 -->
## Slide 35

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:36 -->
## Slide 36

Concept Check

<!-- slide:37 -->
## Slide 37

Concept Check

<!-- slide:38 -->
## Slide 38

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:39 -->
## Slide 39

CONNECTIVITY
Shortest paths and n-hop neighbourhoods
Social Media Analytics
39
Jacie
John
Juan
Jack
Julia
Jade
Jeff
Shortest path length li,j
lJack, Jacie = 3 (Jack → Julia → Juan → Jacie)

| n-hop neighbourhood of Jack | Nodes (distance ≤ n) |
| --- | --- |
| 1-hop | Julia |
| 2-hop | + Juan, Jeff |
| 3-hop | + Jacie, John, Jade |

source
1 hop
2 hops
3 hops
Application: GPS routing, degrees of separation
Book: §2.4 Shortest Path · example on Figure 2.1
→ Session 5: closeness

> **Speaker Notes:** l_ij is the length of the shortest path. The n-hop neighbourhood contains nodes within distance n. From Jack: Julia is 1 hop; Juan and Jeff 2; the rest 3.

<!-- slide:40 -->
## Slide 40

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:41 -->
## Slide 41

SPECIAL GRAPHS
Trees and forests
Social Media Analytics
41
v1
v2
v3
v4
v5
v6
v7
v8
v9
v10
v11
v12
v13
|E| = |V| − 1
7 nodes → 6 edges
2 nodes → 1 edge
4 nodes → 3 edges
Tree
connected, no cycle
Unique path
exactly one path between any pair
Forest
a set of disconnected trees (here 3)
Book: Figure 2.11, §2.5.1 (proof is Exercise 4)

> **Speaker Notes:** A tree has no cycle, and there is exactly one path between any pair. |E| = |V| - 1. A forest is a set of disconnected trees.

<!-- slide:42 -->
## Slide 42

SPECIAL GRAPHS
Spanning trees and the minimum spanning tree
Social Media Analytics
42
v1
v6
v7
v2
v4
v5
v8
v3
v9
4
14
6
2
12
30
32
22
10
34
16
8
20
24
36
Total = 78
9 cities · 8 roads
Spanning tree
a subgraph that is a tree and includes all nodes
Minimum spanning tree
the spanning tree with the smallest total weight
Build roads so every city is reachable, using the least total mileage.

> **Speaker Notes:** Cities and road lengths. A spanning tree connects all 9 cities with 8 roads. The MST does so with minimum total length: 78. Note: the book text calls this Figure 2.2; it is Figure 2.12.

<!-- slide:43 -->
## Slide 43

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:44 -->
## Slide 44

SPECIAL GRAPHS
Complete graphs Kn: everyone connected
Social Media Analytics
44
K2 · 1 edge
K3 · 3 edges
K4 · 6 edges
K5 · 10 edges
Looking ahead
A complete subgraph is a clique — a very tight group of friends.
Book: Figure 2.14, eq 2.17 · cliques: §2.8
→ Session 7: cliques

> **Speaker Notes:** All pairs connected: |E| = C(n,2) = n(n-1)/2. Cliques — complete subgraphs — are the basis of member-based community detection in Session 7.

<!-- slide:45 -->
## Slide 45

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:46 -->
## Slide 46

SPECIAL GRAPHS
Planar and non-planar graphs
Social Media Analytics
46
v1
v2
v4
v3
K4 drawn with a crossing…
v1
v2
v4
v3
…redrawn: planar ✓
v1
v2
v3
v4
v5
K5: non-planar ✗
Planar
can be drawn so that no two edges cross (except at endpoints)
Careful
A crossing in one drawing does not prove non-planarity — try redrawing.
Book: Figure 2.15, §2.5.4 · redrawing added

> **Speaker Notes:** Planar: can be drawn with no edge crossings except at endpoints. A drawing with crossings may still be planar if it can be redrawn. K5 cannot.

<!-- slide:47 -->
## Slide 47

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:48 -->
## Slide 48

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:49 -->
## Slide 49

SPECIAL GRAPHS
Regular graphs: every node has the same degree
Social Media Analytics
49
v1
v2
v3
v4
v5
v6
3
3
3
3
3
3
3-regular (Figure 2.17)
cycle C5: k = 2
K4: k = 3
k-regular: all nodes have degree k. Regular graphs may be connected or disconnected.
Complete graphs are (n − 1)-regular; cycles are 2-regular.
Book: Figure 2.17, §2.5.6

> **Speaker Notes:** k-regular: every node has degree k. Fig 2.17 is 3-regular. Cycles are 2-regular; complete graphs are (n-1)-regular.

<!-- slide:50 -->
## Slide 50

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:51 -->
## Slide 51

SPECIAL GRAPHS
Reference card: special graphs
Social Media Analytics
51
Tree
connected, no cycle; |E| = |V| − 1
reply threads
Forest
several disjoint trees
separate cascades
MST
all nodes, least total weight
cheapest broadcast
Steiner tree
connect chosen terminals only
reach target users
Complete Kn
every pair joined
clique of friends
Planar
drawable with no crossings
readable layouts
Bipartite
two sides, edges across only
users × groups
Regular
every degree equals k
balanced structures
Bridge
edge whose removal splits
lone inter-group tie
Book: §2.5 summarised · social readings added

> **Speaker Notes:** Quick recap of the special graphs and one social media reading of each.

<!-- slide:52 -->
## Slide 52

GRAPH ALGORITHMS
Graph algorithms: which question does each answer?
Social Media Analytics
52
Visit every reachable user, once each
DFS / BFS
traversal
Fewest hops between two users
BFS
unweighted shortest path
Simulate a user clicking at random
Random walk
probabilistic traversal
Cheapest weighted route from one source
Dijkstra
weighted shortest paths
Connect everyone at minimum total cost
Prim
minimum spanning tree
Which single ties hold groups together?
Bridge detection
connectivity
Book: §2.6 · Algorithms 2.1–2.6

> **Speaker Notes:** Overview. Each algorithm answers a different question; we will meet each in turn.

<!-- slide:53 -->
## Slide 53

GRAPH ALGORITHMS
Why traversal? Visit everyone, exactly once
Social Media Analytics
53
Jacie
John
Juan
Jack
Julia
Jade
Jeff
1
2
3
4
5
6
7
Task (book example)
Survey a site’s users to compute their average age by browsing friend → friend-of-friend…
1
every user is visited
2
no user is visited twice
Two strategies: depth-first (DFS) and breadth-first (BFS)
numbers = one possible visiting order from Juan
Book: §2.6.1

> **Speaker Notes:** Book example: surveying users to compute average age. Start from one user, browse friends, then friends of friends. Two guarantees: all visited, none twice.

<!-- slide:54 -->
## Slide 54

GRAPH ALGORITHMS · DFS
Depth-first search: go deep, then backtrack
Social Media Analytics
54
v1
v2
v3
v4
v5
v6
v7
1
2
3
4
5
6
7
Order: v1, v2, v4, v5, v3, v6, v7
A deeper node (v4) is preferred over a closer one (v3).
The stack — Last In, First Out
v4 ← top
v5
v3
push
pop
push puts a node on top
pop removes the top node
Newest discovery is explored first → depth
Book: §2.6.1 DFS, Figure 2.19(a)

> **Speaker Notes:** DFS follows one neighbour as deep as possible before backtracking. A stack (last in, first out) makes the most recently discovered node the next one explored.

<!-- slide:55 -->
## Slide 55

GRAPH ALGORITHMS · DFS
Algorithm 2.2 — Depth-First Search
Social Media Analytics
55
Require: start node v, graph G(V,E),
stack S
1 return visit ordering of nodes
2 Push v into S;
3 visitOrder = 0;
4 while S not empty do
5 node = pop from S;
6 if node not visited then
7 visitOrder = visitOrder + 1;
8 mark node visited (visitOrder)
9 push all neighbours of node
into S;
10 end if
11 end while
12 Return nodes with visit order
L2
Start: the source is the only node on the stack.
L5
Pop the top — the most recently pushed node.
L6
Skip it if already visited. A node can be pushed more than once.
L7–8
Otherwise give it the next visit number.
L9
Push all neighbours (children, for a tree).
L4
Repeat until the stack is empty.
Book: Algorithm 2.2 (wording lightly condensed)

> **Speaker Notes:** Line numbers follow the book. Note that visited is checked when a node is popped, not when pushed, so a node can sit on the stack more than once.

<!-- slide:56 -->
## Slide 56

GRAPH ALGORITHMS · DFS
DFS trace on the Figure 2.19 tree ( a little more detail for SELF-STUDY)
Social Media Analytics
56
v1
v2
v3
v4
v5
v6
v7
1
2
3
4
5
6
7
Convention
push children right-to-left so the leftmost child is on top. Stack shown bottom → top.

| Step | Pop | Action | Stack after |
| --- | --- | --- | --- |
| 0 | — | push v1 | v1 |
| 1 | v1 | visit #1 | v3, v2 |
| 2 | v2 | visit #2 | v3, v5, v4 |
| 3 | v4 | visit #3 | v3, v5 |
| 4 | v5 | visit #4 | v3 |
| 5 | v3 | visit #5 | v7, v6 |
| 6 | v6 | visit #6 | v7 |
| 7 | v7 | visit #7 | ∅ |

Book: Figure 2.19(a) · trace computed from Algorithm 2.2

> **Speaker Notes:** Convention: children are pushed in reverse order, so the leftmost child ends up on top. That reproduces the book order v1, v2, v4, v5, v3, v6, v7.

<!-- slide:57 -->
## Slide 57

GRAPH ALGORITHMS · DFS
DFS on a graph with a cycle: why “visited” matters
Social Media Analytics
57
A
B
C
D
E
1
2
3
4
5
Visit order: A, B, D, C, E
Without the visited check
A → B → A → B … the cycle would trap DFS forever.

| Step | Pop | Action | Stack after |
| --- | --- | --- | --- |
| 1 | A | visit #1 | C, B |
| 2 | B | visit #2 | C, D, A |
| 3 | A | already visited — skip | C, D |
| 4 | D | visit #3 | C, E, C, B |
| 5 | B | already visited — skip | C, E, C |
| 6 | C | visit #4 | C, E, D, A |
| 7 | A | already visited — skip | C, E, D |
| 8 | D | already visited — skip | C, E |
| 9 | E | visit #5 | C, D |
| 10 | D | already visited — skip | C |
| 11 | C | already visited — skip | ∅ |

Classroom example · trace computed from Algorithm 2.2

> **Speaker Notes:** Neighbours in alphabetical order, pushed in reverse. A, B and others are pushed repeatedly; the visited check at pop prevents re-visiting. Final order A, B, D, C, E.

<!-- slide:58 -->
## Slide 58

GRAPH ALGORITHMS · BFS
Breadth-first search: level by level
Social Media Analytics
58
level 0
level 1
level 2
v1
v2
v3
v4
v5
v6
v7
1
2
3
4
5
6
7
Order: v1, v2, v3, v4, v5, v6, v7
The queue — First In, First Out
v3
v4
v5
front
back
dequeue
enqueue
enqueue adds at the back
dequeue removes from the front
Oldest discovery is explored first → breadth
Level = hop distance from the start
Book: §2.6.1 BFS, Figure 2.19(b)

> **Speaker Notes:** BFS visits all immediate neighbours first, then the next level. A queue (first in, first out) keeps nodes in the order they were discovered.

<!-- slide:59 -->
## Slide 59

GRAPH ALGORITHMS · BFS
Algorithm 2.3 — Breadth-First Search
Social Media Analytics
59
Require: start node v, graph G(V,E),
queue Q
1 return visit ordering of nodes
2 Enqueue v into Q;
3 visitOrder = 0;
4 while Q not empty do
5 node = dequeue from Q;
6 if node not visited then
7 visitOrder = visitOrder + 1;
8 mark node visited (visitOrder)
9 enqueue all neighbours of
node into Q;
10 end if
11 end while
Same skeleton as DFS
Swap the stack for a queue and the order changes from deep to wide.
L2
Start: the source is the only node in the queue.
L5
Dequeue the front — the oldest discovered node.
L6–8
Skip if visited; otherwise number it.
L9
Enqueue all neighbours at the back.
Book: Algorithm 2.3 (wording lightly condensed)

> **Speaker Notes:** Identical in shape to DFS. The only change is the data structure: a queue instead of a stack.

<!-- slide:60 -->
## Slide 60

GRAPH ALGORITHMS · BFS
BFS trace on the Figure 2.19 tree ( a little more detail for SELF-STUDY)
Social Media Analytics
60
v1
v2
v3
v4
v5
v6
v7
1
2
3
4
5
6
7
Convention
enqueue children left-to-right. Queue shown front → back.

| Step | Dequeue | Action | Queue after |
| --- | --- | --- | --- |
| 0 | — | enqueue v1 | v1 |
| 1 | v1 | visit #1 | v2, v3 |
| 2 | v2 | visit #2 | v3, v4, v5 |
| 3 | v3 | visit #3 | v4, v5, v6, v7 |
| 4 | v4 | visit #4 | v5, v6, v7 |
| 5 | v5 | visit #5 | v6, v7 |
| 6 | v6 | visit #6 | v7 |
| 7 | v7 | visit #7 | ∅ |

Book: Figure 2.19(b) · trace computed from Algorithm 2.3

> **Speaker Notes:** Children enqueued left to right. Queue shown front to back. Order v1 to v7, level by level.

<!-- slide:61 -->
## Slide 61

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:62 -->
## Slide 62

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:63 -->
## Slide 63

GRAPH ALGORITHMS
DFS vs BFS
Social Media Analytics
63

|  | DFS | BFS |
| --- | --- | --- |
| Data structure | stack (LIFO) | queue (FIFO) |
| Explores | as deep as possible, then backtracks | all neighbours first, level by level |
| Order on Fig 2.19 | v1, v2, v4, v5, v3, v6, v7 | v1, v2, v3, v4, v5, v6, v7 |
| Fewest-hop paths (unweighted)? | not guaranteed | yes — levels = hops |
| Typical uses | reachability, components, cycle detection | friends first, hop distances, closeness |

Book: in social media, friends usually matter first — so BFS is the more common choice.
Book: §2.6.1 · uses row added

> **Speaker Notes:** Book: in social media, immediate neighbours (friends) are often more important to visit first, so BFS is more common.

<!-- slide:64 -->
## Slide 64

GRAPH ALGORITHMS · RANDOM WALK
Random walk: choose the next node by chance
Social Media Analytics
64
A
B
C
D
0.5
0.3
0.2
From A: 50% → B, 30% → C, 20% → D
Conditions (eq 2.15)
Σx wi,x = 1 for every node i
wi,j ≥ 0
Unweighted graph?
Use wi,j = 1 / di: every neighbour equally likely.
vs. DFS/BFS
Not deterministic: two runs can give different walks, and nodes may repeat.
Book: §2.4 Random Walk, eq 2.15 · 1/di rule added

> **Speaker Notes:** Each step moves to a neighbour with probability given by the edge weight. The outgoing weights of each node must be non-negative and sum to 1 (eq 2.15).

<!-- slide:65 -->
## Slide 65

GRAPH ALGORITHMS · DIJKSTRA
Weighted shortest paths: fewest hops ≠ cheapest
Social Media Analytics
65
s
a
b
c
t
12
4
6
2
2
8
12

| Route | Hops | Cost |
| --- | --- | --- |
| s → a → t | 2 | 12 + 8 = 20 |
| s → b → c → t | 3 | 4 + 2 + 12 = 18 |
| s → b → c → a → t | 4 | 4 + 2 + 2 + 8 = 16 |

Dijkstra’s algorithm (Edsger Dijkstra, 1959)
shortest paths from one source s to all other nodes
Input: weighted graph G(V, E, W), start node s
Requires: non-negative edge weights
Output: distance[ ] and predecessor[ ] arrays
BFS counts hops; Dijkstra sums weights.
Book: §2.6.2, Figure 2.20 graph

> **Speaker Notes:** In Fig 2.20, the 2-hop route costs 20 but the 4-hop route costs 16. Dijkstra finds cheapest paths from one source to all nodes, for non-negative weights.

<!-- slide:66 -->
## Slide 66

GRAPH ALGORITHMS · DIJKSTRA
Dijkstra: initialise, select, relax
Social Media Analytics
66
2 for v in V: distance[v] = ∞;
4 predecessor[v] = −1
6 distance[s] = 0
7 unvisited = V
8 while unvisited ≠ ∅ do
9 smallest = argmin distance(v)
10 if distance(smallest) == ∞: break
13 remove smallest from unvisited
15 for unvisited neighbour of smallest:
16 newPath = distance(smallest)
+ w(smallest, neighbour)
17 if newPath < distance(neighbour):
18 distance(neighbour) = newPath
19 predecessor(neighbour) = smallest
23 Return distance[], predecessor[]
Relaxation (line 17)
4
12 → 10
w = 6
smallest
neighbour
newPath = 4 + 6 = 10
10 < 12 → update distance and predecessor
Why it works
The unvisited node with the smallest distance can no longer improve (weights ≥ 0) — so it is final.
Book: Algorithm 2.4 (key lines, book numbering)

> **Speaker Notes:** Line 17 is the relaxation test: is going through smallest cheaper than the current best? If so, update distance and predecessor.

<!-- slide:67 -->
## Slide 67

GRAPH ALGORITHMS · DIJKSTRA
Dijkstra on Fig 2.20: iterations 1–2
Social Media Analytics
67
0
∞
∞
∞
∞
12
4
6
2
2
8
12
s
a
b
c
t
Start
0
12
4
∞
∞
12
4
6
2
2
8
12
s
a
b
c
t
Iter 1 · select s
0
10
4
6
∞
12
4
6
2
2
8
12
s
a
b
c
t
Iter 2 · select b

| Node | Start | After s | After b |
| --- | --- | --- | --- |
| a | ∞ | 12 (s) | 10 (b) |
| b | ∞ | 4 (s) | 4 (s) ✓ final |
| c | ∞ | ∞ | 6 (b) |
| t | ∞ | ∞ | ∞ |

Legend
orange = node being selected
navy = finalised
number in node = best distance so far; (x) = predecessor
Book: Figure 2.20, Example 2.3

> **Speaker Notes:** Initially only s has distance 0. Iteration 1 selects s and relaxes a (12) and b (4). Iteration 2 selects b (4): a improves to 10, c becomes 6.

<!-- slide:68 -->
## Slide 68

GRAPH ALGORITHMS · DIJKSTRA
Dijkstra on Fig 2.20: iterations 3–5
Social Media Analytics
68
0
8
4
6
18
12
4
6
2
2
8
12
s
a
b
c
t
Iter 3 · select c
0
8
4
6
16
12
4
6
2
2
8
12
s
a
b
c
t
Iter 4 · select a
0
8
4
6
16
12
4
6
2
2
8
12
s
a
b
c
t
Iter 5 · select t — done

| Node | After c | After a | Final |
| --- | --- | --- | --- |
| a | 8 (c) | 8 (c) ✓ | 8 (c) |
| c | 6 (b) ✓ | 6 (b) | 6 (b) |
| t | 18 (c) | 16 (a) | 16 (a) |

Read the path backwards
t ← a ← c ← b ← s
s → b → c → a → t = 4 + 2 + 2 + 8 = 16
Book: Figure 2.20 · predecessor reconstruction

> **Speaker Notes:** Iteration 3 selects c (6): a improves to 8, t becomes 18. Iteration 4 selects a (8): t improves to 16. Iteration 5 selects t. Follow predecessors back from t.

<!-- slide:69 -->
## Slide 69

GRAPH ALGORITHMS · PRIM
Prim’s algorithm: grow the cheapest tree
Social Media Analytics
69
Require: connected weighted G(V,E,W)
1 return spanning tree T(Vs, Es)
2 Vs = {a random node from V}
3 Es = {}
4 while V ≠ Vs do
5 e(u,v) = argmin w(u,v),
u ∈ Vs, v ∈ V − Vs
6 Vs = Vs ∪ {v}
7 Es = Es ∪ {e(u,v)}
8 end while
9 Return T(Vs, Es) as the MST
inside tree Vs
outside V − Vs
7
3
9
5
Among edges crossing from the tree to the outside, add the cheapest (here 3) — then repeat.
Book: Algorithm 2.5, §2.6.3

> **Speaker Notes:** Start from any node. Repeatedly add the cheapest edge with one end inside the tree and one end outside. Stop when all nodes are in.

<!-- slide:70 -->
## Slide 70

GRAPH ALGORITHMS · PRIM
Prim on Figure 2.12, starting from v1
Social Media Analytics
70
v1
v6
v7
v2
v4
v5
v8
v3
v9
4
14
6
2
12
30
32
22
10
34
16
8
20
24
36
1
2
3
4
5
6
7
8

| # | Add | Edge | w | Σ |
| --- | --- | --- | --- | --- |
| 1 | v6 | v1–v6 | 4 | 4 |
| 2 | v5 | v6–v5 | 2 | 6 |
| 3 | v2 | v1–v2 | 6 | 12 |
| 4 | v8 | v5–v8 | 10 | 22 |
| 5 | v7 | v5–v7 | 12 | 34 |
| 6 | v9 | v5–v9 | 20 | 54 |
| 7 | v4 | v9–v4 | 8 | 62 |
| 8 | v3 | v4–v3 | 16 | 78 |

Check
9 nodes → 8 edges = n − 1 ✓ Total weight 78 ✓
Book: Figure 2.12, Algorithm 2.5 · trace computed

> **Speaker Notes:** Numbers on orange edges show the order in which Prim adds them. Total 78, the MST from slide 38.

<!-- slide:71 -->
## Slide 71

GRAPH ALGORITHMS
Dijkstra vs Prim on the same graph
Social Media Analytics
71
0
4
18
6
28
6
16
40
26
4
14
6
2
12
30
32
22
10
34
16
8
20
24
36
Dijkstra from v1 · shortest-path tree
tree weight = 112
v1
v6
v7
v2
v4
v5
v8
v3
v9
4
14
6
2
12
30
32
22
10
34
16
8
20
24
36
Prim · minimum spanning tree
tree weight = 78
numbers in nodes = distance from v1

|  | Dijkstra | Prim |
| --- | --- | --- |
| Minimises | each node’s distance from s | total weight of the whole tree |
| Output | distances + predecessors | set of tree edges |

Book: Figure 2.12 · comparison computed (v7: tie at 18, strict < keeps v6)

> **Speaker Notes:** Same graph, same start. Dijkstra minimises each distance from v1 (tree weight 112). Prim minimises the total weight of the tree (78). Different objectives, different trees.

<!-- slide:72 -->
## Slide 72

GRAPH ALGORITHMS · BRIDGES
Algorithm 2.7 — Bridge detection
Social Media Analytics
72
Require: connected graph G(V, E)
2 bridgeSet = {}
3 for e(u,v) ∈ E do
4 G′ = remove e from G
6 if BFS in G′ from u
does not visit v then
10 bridgeSet = bridgeSet ∪ {e}
12 end for
13 Return bridgeSet
Test 1: remove B–C
A
B
C
D
E
F
C reached via A → not a bridge
Test 2: remove C–D
A
B
C
D
E
F
D unreachable → bridge
Cost (added)
one BFS per edge: O(m · (n + m)). Faster methods exist (book).
Result here: {C–D} is the only bridge.
Book: Algorithm 2.7, §2.6.6 · classroom example
→ Session 8: Girvan–Newman

> **Speaker Notes:** Simple but slow: for each edge, remove it and BFS from one endpoint. If the other endpoint is unreachable, it was a bridge. Costs one BFS per edge.

<!-- slide:73 -->
## Slide 73

WRAP-UP
Which algorithm should I use?
Social Media Analytics
73
What is your question?
Reach / explore everyone
fewest hops?
BFS
any order
DFS
Cheapest route from a source
weights ≥ 0
Dijkstra
negative w
Bellman–Ford¹
Connect all at least cost
Prim
alternative
Kruskal¹
Simulate random browsing
Random walk
Find fragile single ties
Bridge detection
Max throughput / matching
Ford–Fulkerson²
¹ named in the book’s bibliographic notes (§2.8), not taught here ² Appendix A
Book: §2.6, §2.8 · decision guide added

> **Speaker Notes:** Decision guide. Start from the question you are asking, not from the algorithm you know.

<!-- slide:74 -->
## Slide 74

WRAP-UP · CASE STUDY
Mini case study: a brand campaign’s mention network
Social Media Analytics
74
Brand
Ana
Bo
Cy
Eli
Fay
Gus
Hal
Ivy
Jo
3
2
arrows = mentions · badge = in-degree · red = bridge
1
In-degree
@Brand is mentioned by 3 accounts — the most.
2
BFS from @Brand
(undirected view) reaches 6 accounts within 3 hops.
3
Components
2 — Hal, Ivy and Jo never connect to the brand.
4
Bridge
Cy–Eli is the only link to Eli’s group.
Structure only: says nothing about sentiment.
Illustrative data constructed for class

> **Speaker Notes:** Illustrative data, not from the book. Directed edges are mentions. In-degree: who is mentioned. BFS on the undirected view: who is connected to the brand. One component never touches the brand. Cy to Eli is the only bridge between the two circles.

<!-- slide:75 -->
## Slide 75

WRAP-UP · ACTIVITY
Practice: from adjacency matrix to BFS
Social Media Analytics
75

| A | v1 | v2 | v3 | v4 | v5 | v6 | v7 | v8 | v9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| v2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| v3 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| v4 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 |
| v5 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 0 |
| v6 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| v7 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 |
| v8 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
| v9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |

✎ Exercise 3 + BFS
a
Write the adjacency list.
b
Write the edge list, then verify the degree sum.
c
Run BFS from v1. List the nodes at each level.
d
What is lv1, v9? Is the graph connected?
Answers in the speaker notes
Book: Exercise 3, eq 2.29

> **Speaker Notes:** Answers. Adjacency list: v1: v2,v3. v2: v1,v3. v3: v1,v2,v4,v5. v4: v3,v5,v6,v7. v5: v3,v4,v6,v7. v6: v4,v5,v7,v8. v7: v4,v5,v6,v8. v8: v6,v7,v9. v9: v8. Edge list has 14 edges; degree sum 28 = 2x14. BFS from v1: level 1 v2,v3; level 2 v4,v5; level 3 v6,v7; level 4 v8; level 5 v9. Distance v1 to v9 is 5.

<!-- slide:76 -->
## Slide 76

WRAP-UP
Summary: the graph toolkit
Social Media Analytics
76
Building blocks
nodes, edges, neighbourhood, degree, degree distribution, power law
Types
directed · undirected · mixed · simple · multi · weighted · signed
Representations
adjacency matrix · adjacency list · edge list (sparsity!)
Connectivity
walks → paths · components · shortest paths · diameter
Special graphs
trees · MST · Steiner · complete · bipartite · regular · bridges
Algorithms
DFS · BFS · random walk · Dijkstra · Prim · bridge detection
G(V, E)
nodes + edges
Next: Session 5
Network measures
Book: §2.7 Summary

> **Speaker Notes:** Recap the six families of ideas and how they lead into network measures next session.

<!-- slide:77 -->
## Slide 77

WRAP-UP
References and further reading
Social Media Analytics
77
Zafarani, R., Abbasi, M. A., & Liu, H. (2014). Social Media Mining: An Introduction. Cambridge University Press.
Chapter 2 — Graph Essentials · draft and slides: dmml.asu.edu/smm
Algorithms covered (Ch. 2)
Random walk — Algorithm 2.1
DFS / BFS — Algorithms 2.2, 2.3
Dijkstra — Algorithm 2.4
Prim — Algorithm 2.5
Ford–Fulkerson — Algorithm 2.6 (Appendix A)
Bridge detection — Algorithm 2.7
Named in §2.8 for further study
Shortest paths: A*, Bellman–Ford, Floyd–Warshall
Spanning trees: Kruskal, Borůvka
Flows: Push–Relabel
Graph colouring, clique detection, graph isomorphism
Topological sort, travelling salesman problem
Slides marked “classroom example” or “added” go beyond the book

> **Speaker Notes:** Main text and the further algorithms named in the chapter’s bibliographic notes.
