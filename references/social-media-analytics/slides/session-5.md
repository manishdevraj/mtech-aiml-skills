---
source: session 5.pptx
course: social-media-analytics
kind: slides
module: unspecified
total_slides: 66
ingested_at: 2026-12-15
---

# session 5

<!-- slide:1 -->
## Slide 1: Social Media Analytics

Dr Vedika Gupta

<!-- slide:2 -->
## Slide 2

DSE ZG557, Social Media Analytics
Session 5: Network Measures

<!-- slide:3 -->
## Slide 3

Today's Plan
Social Media Analytics
1
Centrality
Who is important? Degree, eigenvector, PageRank, betweenness…
2
Transitivity & Reciprocity
How do links form? Clustering coefficient, mutual follows
3
Balance & Status
Are signed (+/−) relationships consistent?
4
Similarity
Who is alike? Jaccard, cosine, regular equivalence
Every block ends with a solved numerical; practice problems at the end

> **Speaker Notes:** Walk through the four building blocks. Emphasise that every measure takes a graph (adjacency matrix) in and gives a number out. Each block ends with a solved numerical; we finish with practice problems.

<!-- slide:4 -->
## Slide 4

Why Do We Need Network Measures?
Social Media Analytics
A real story
100,000+
followers joined Kobe Bryant's Sina Weibo page within hours of joining (Feb 2012). Media called it a sign of his popularity in China.
Three questions we answer
Who is central / influential?
→ Centrality
What linking patterns are common?
→ Transitivity, reciprocity, balance
Who is similar to whom?
→ Similarity
Graph (matrix A) → Measure → a number per node, pair or network

> **Speaker Notes:** Kobe Bryant story from the chapter opener: 100,000+ Weibo followers within hours, and the media read follower count as popularity. That is degree centrality in disguise. Use the three questions to motivate the chapter.

<!-- slide:5 -->
## Slide 5

Social Media Analytics
00
Foundations
The vocabulary and maths tools we use in every measure

> **Speaker Notes:** Before any measure, make sure every student can read a graph, build its adjacency matrix, find shortest paths, count pairs and do the few matrix operations we need. Every later numerical leans on these slides.

<!-- slide:6 -->
## Slide 6

What Is a Network (Graph)?
Social Media Analytics
Node (vertex)
One entity: a user, a page, a product.
Edge (link, tie)
A relationship or interaction between two nodes.
Undirected edge
Works both ways: if A–B then B–A.
e.g. Facebook friendship
Directed edge (arc)
Has a direction: A → B does not imply B → A.
e.g. X / Twitter follow
A
B
C
Undirected
n = 3 nodes
m = 3 edges
A
B
C
Directed
A follows B,
B follows C,
C follows A
n = # nodes, m = # edges

> **Speaker Notes:** Define the four words: node, edge, undirected, directed. Use Facebook (friendship is mutual) vs X/Twitter (I can follow you without you following me). n and m are used everywhere later.

<!-- slide:7 -->
## Slide 7

Adjacency Matrix: A Graph as a Table
Social Media Analytics
v1
v2
v3
v4
v5
How to build it
1
Make an n × n grid, one row/column per node
2
For every edge vi – vj write 1 in cell (i, j)
3
Undirected: also write 1 in cell (j, i)
4
Fill every other cell with 0

|  | v1 | v2 | v3 | v4 | v5 |
| --- | --- | --- | --- | --- | --- |
| v1 | 0 | 1 | 0 | 0 | 0 |
| v2 | 1 | 0 | 1 | 1 | 0 |
| v3 | 0 | 1 | 0 | 0 | 1 |
| v4 | 0 | 1 | 0 | 0 | 1 |
| v5 | 0 | 0 | 1 | 1 | 0 |

A for the graph on the left
Aij = 1 if vi and vj are linked, else 0
Undirected ⇒ symmetric: Aij = Aji

> **Speaker Notes:** Show how to build the matrix: one row and one column per node. For edge v2–v3 we write 1 in row 2 / column 3 AND row 3 / column 2 because the graph is undirected. That is why an undirected matrix is symmetric.

<!-- slide:8 -->
## Slide 8

Degree, In-Degree and Out-Degree
Social Media Analytics
v1
v2
v3

|  | v1 | v2 | v3 |
| --- | --- | --- | --- |
| v1 | 0 | 1 | 1 |
| v2 | 1 | 0 | 0 |
| v3 | 0 | 1 | 0 |

A (row → column)

| Node | Out-degree = row sum | In-degree = column sum |
| --- | --- | --- |
| v1 | 0 + 1 + 1 = 2 | 0 + 1 + 0 = 1 |
| v2 | 1 + 0 + 0 = 1 | 1 + 0 + 1 = 2 |
| v3 | 0 + 1 + 0 = 1 | 1 + 0 + 0 = 1 |

Definitions
Degree di: # edges at vi
Out-degree: # arrows leaving
In-degree: # arrows arriving
Undirected rule
Degree = row sum
Σi di = 2m because each edge touches 2 nodes
e.g. 5-node graph: 1+3+2+2+2 = 10 = 2×5

> **Speaker Notes:** Degree = number of edges touching a node. Directed: rows are 'from', columns are 'to'. Out-degree = row sum (how many I follow), in-degree = column sum (how many follow me). In an undirected graph every edge adds 1 to two degrees, so the degrees add to 2m.

<!-- slide:9 -->
## Slide 9

Neighbours and Set Notation
Social Media Analytics
v1
v2
v3
v4
v5
N(v)
neighbourhood: the set of nodes linked to v
|S|
size (cardinality): how many elements S has
S ∩ T
intersection: elements in BOTH sets
S ∪ T
union: elements in EITHER set, each counted once
Worked example (graph on the left)
N(v2) = {v1, v3, v4} → |N(v2)| = 3
N(v5) = {v3, v4} → |N(v5)| = 2
Intersection: which nodes are in both lists?
v1? only in N(v2). v3? both ✓. v4? both ✓
N(v2) ∩ N(v5) = {v3, v4} → size 2
Union: put all together, no repeats
{v1, v3, v4} ∪ {v3, v4} = {v1, v3, v4} → size 3

> **Speaker Notes:** N(v) is just the list of friends of v. We need four set ideas for similarity: the set itself, its size |S|, the intersection (in both) and the union (in either, counted once).

<!-- slide:10 -->
## Slide 10

Paths, Shortest Paths and Distance
Social Media Analytics
v1
v2
v3
v4
v5
Path
sequence of nodes, each consecutive pair linked by an edge
Length
number of edges on the path (hops)
Shortest path
a path between s and t with the minimum length
Distance lst
length of a shortest path from s to t
σst
number of different shortest paths from s to t
Example: from v1 to v5

| Path | Edges | Length |
| --- | --- | --- |
| v1 → v2 → v3 → v5 | 3 | 3 |
| v1 → v2 → v4 → v5 | 3 | 3 |

No path with fewer than 3 edges exists, so:
Distance l15 = 3
Two different paths have length 3, so:
σ15 = 2 shortest paths
Both of them pass through v2

> **Speaker Notes:** A path is a walk along edges without repeating nodes. Its length is the number of edges (hops), not the number of nodes. Distance = length of the shortest path. σ_st counts how many different shortest paths exist; we need it for betweenness.

<!-- slide:11 -->
## Slide 11

Distances by Breadth-First Search (BFS)
Social Media Analytics
v1
v2
v3
v4
v5
Colour = BFS level from v1
Algorithm
1
Put the start node at level 0
2
Its neighbours go to level 1
3
Unvisited neighbours of level-1 nodes go to level 2
4
Repeat until every node has a level
5
Level of a node = its distance from the start

| Level | New nodes found | How | Distance |
| --- | --- | --- | --- |
| 0 | v1 | start | 0 |
| 1 | v2 | neighbour of v1 | l12 = 1 |
| 2 | v3, v4 | neighbours of v2 | l13 = l14 = 2 |
| 3 | v5 | neighbour of v3 / v4 | l15 = 3 |


> **Speaker Notes:** BFS explores in rings: first the direct neighbours (distance 1), then their new neighbours (distance 2), and so on. The ring number is the distance. Do it on the board from v1.

<!-- slide:12 -->
## Slide 12

Counting Pairs: "n Choose 2"
Social Media Analytics
NUMBER OF UNORDERED PAIRS FROM n ITEMS
C(n, 2) = n(n − 1) / 2
Why?
1st item: n choices, 2nd item: n − 1 choices → n(n − 1) ordered pairs
(A, B) and (B, A) are the same unordered pair, so every pair was counted twice → divide by 2

| n | n(n−1)/2 | C(n,2) |
| --- | --- | --- |
| 3 | 3×2/2 | 3 |
| 4 | 4×3/2 | 6 |
| 5 | 5×4/2 | 10 |
| 8 | 8×7/2 | 28 |

A
B
C
D
4 nodes → C(4,2) = 6 pairs:
AB, AC, AD, BC, BD, CD
Ordered pairs
Counting both (A,B) and (B,A) gives 2 × C(n,2)

> **Speaker Notes:** C(n,2) appears in betweenness normalization and in clustering. Derive it: pick a first item (n ways), a second (n−1 ways), giving n(n−1) ordered pairs; each unordered pair appears twice, so divide by 2. Show K4: 4 nodes, 6 possible edges.

<!-- slide:13 -->
## Slide 13

Matrix Toolkit 1: Special Matrices
Social Media Analytics
Transpose AT
Swap rows and columns: (AT)ij = Aji

| 0 | 1 | 1 |
| --- | --- | --- |
| 1 | 0 | 0 |
| 0 | 1 | 0 |

→ AT =

| 0 | 1 | 0 |
| --- | --- | --- |
| 1 | 0 | 1 |
| 1 | 0 | 0 |

Identity I
1 on the diagonal, 0 elsewhere. I·x = x

| 1 | 0 | 0 |
| --- | --- | --- |
| 0 | 1 | 0 |
| 0 | 0 | 1 |

Ones vector 1
A column of 1s (one per node)

| 1 |
| --- |
| 1 |
| 1 |

Diagonal D = diag(d1, …, dn)
Out-degrees on the diagonal (example: 2, 1, 1)

| 2 | 0 | 0 |
| --- | --- | --- |
| 0 | 1 | 0 |
| 0 | 0 | 1 |


> **Speaker Notes:** Four objects that appear in the PageRank formula. Transpose: row i becomes column i. Identity: 1s on the diagonal, acts like the number 1. The ones vector gives every node the same starting value. D holds the degrees on its diagonal.

<!-- slide:14 -->
## Slide 14

Matrix Toolkit 2: Multiplication and Trace
Social Media Analytics
(AB)ij = (row i of A) · (column j of B) = Σk Aik Bkj

| 1 | 2 |
| --- | --- |
| 3 | 4 |

×

| 5 | 6 |
| --- | --- |
| 7 | 8 |

=

| 19 | 22 |
| --- | --- |
| 43 | 50 |

(1,1): row 1 · col 1 = 1×5 + 2×7 = 5 + 14 = 19
(1,2): row 1 · col 2 = 1×6 + 2×8 = 6 + 16 = 22
(2,1): row 2 · col 1 = 3×5 + 4×7 = 15 + 28 = 43
(2,2): row 2 · col 2 = 3×6 + 4×8 = 18 + 32 = 50
Matrix × vector
A · 1 adds up each row of A
For our 5-node graph: A · 1 = [1, 3, 2, 2, 2] = the degrees
Trace Tr(M)
Sum of the diagonal entries
Tr of the result above = 19 + 50 = 69

> **Speaker Notes:** Row-times-column rule. Do cell (1,1) slowly: 1×5 + 2×7 = 19. Then show the useful trick: multiplying A by the ones vector adds up each row, which gives the degrees. Trace = add the diagonal; used in reciprocity.

<!-- slide:15 -->
## Slide 15

Matrix Toolkit 3: Determinant and Inverse
2 × 2 DETERMINANT
det
a
b
c
d
= ad − bc
Example
M =
3
1
2
4
det M =
3
1
2
4
= 3×4 − 1×2 = 12 − 2 =
10
2 × 2 INVERSE (ONLY IF det ≠ 0)
M⁻¹ =
1
det M
d
−b
−c
a
Example: swap a and d, negate b and c, divide by det
M⁻¹ =
1
10
4
−1
−2
3
=
0.4
−0.1
−0.2
0.3
Check:
3
1
2
4
0.4
−0.1
−0.2
0.3
=
1
0
0
1
✓
3 × 3 DETERMINANT (EXPAND ALONG ROW 1)
det
a
b
c
d
e
f
g
h
i
=
a
e
f
h
i
− b
d
f
g
i
+ c
d
e
g
h
signs
+
−
+
−
+
−
+
−
+
Each small determinant: cross out that entry’s row and column.
Example
A =
2
0
1
1
3
0
0
1
4
det A = 2
3
0
1
4
− 0
1
0
0
4
+ 1
1
3
0
1
= 2(3×4 − 0×1) − 0(1×4 − 0×0) + 1(1×1 − 3×0)
= 2(12) − 0 + 1(1)
= 24 − 0 + 1 = 25
Social Media Analytics

> **Speaker Notes:** Determinant: a single number from a square matrix; needed to find eigenvalues. Inverse: the matrix that undoes M (M·M⁻¹ = I); needed in PageRank and regular equivalence. Inverse exists only when det ≠ 0. 3×3 expansion: go along the first row with signs + − +.

<!-- slide:16 -->
## Slide 16

Eigenvalues and Eigenvectors: The Idea
Social Media Analytics

> **Speaker Notes:** An eigenvector is a special direction: multiplying by A does not turn it, only stretches it by λ. Recipe: solve the characteristic equation det(A − λI) = 0 for λ, then solve (A − λI)v = 0 for v. Length of a vector: square root of the sum of squares; dividing by it makes the vector length 1.

<!-- slide:17 -->
## Slide 17

A 2 × 2 Eigenvalue Example
Social Media Analytics

> **Speaker Notes:** Go line by line. The determinant of A − λI is (2−λ)(2−λ) − 1×1. Expand to λ² − 4λ + 3, factor to (λ−3)(λ−1). Take λ = 3: first row gives −x + y = 0, so y = x. Check by multiplying. Normalize by √2.

<!-- slide:18 -->
## Slide 18

Social Media Analytics
01
Centrality
How important is a node within the network?

> **Speaker Notes:** Centrality = importance of a node. Different definitions of importance give different measures.

<!-- slide:19 -->
## Slide 19

Five Ways to Say "Important"
Social Media Analytics
Degree
Has many connections
Eigenvector
Has important friends
PageRank
Eigenvector, but endorsement split among out-links
Betweenness
Sits on many shortest paths (a bridge)
Closeness
Can reach everyone quickly
Based on degree / eigenvectors
Based on shortest paths

> **Speaker Notes:** Give the one-line intuition for each. Stress that they can disagree: the same node can be top on one and average on another.

<!-- slide:20 -->
## Slide 20

Degree Centrality
Social Media Analytics
UNDIRECTED
Cd(vi) = di
Directed graphs
In-degree diin → prestige (popularity)
Out-degree diout → gregariousness
Sum diin + diout → ignore direction
Twitter analogy: followers = in-degree, following = out-degree.
v1
v2
v3
v4
v5
v6
v7
v8
v9
Star graph: Cd(v1) = 8, every other node = 1

> **Speaker Notes:** The simplest measure: count the edges. In directed graphs (Twitter), in-degree = followers = prestige; out-degree = following = gregariousness. Star graph: v1 has degree 8, every leaf has degree 1.

<!-- slide:21 -->
## Slide 21

Normalizing Degree Centrality
Social Media Analytics
By max possible degree
Cdnorm = di / (n − 1)
Compare across networks of any size
By max observed degree
Cdmax = di / maxj dj
Top node always scores 1
By degree sum
Cdsum = di / 2m
Scores add up to 1
Why 2m? Each edge adds 1 to the degree of both endpoints, so Σi di = 2m

> **Speaker Notes:** Raw degree cannot be compared across networks (a degree of 50 means a lot in a 60-node group, nothing on Facebook). Three easy normalizations. The first one is the most common and lies in [0, 1].

<!-- slide:22 -->
## Slide 22

Numerical 1: Degree Centrality, Step 1
Social Media Analytics
NUMERICAL
v1
v2
v3
v4
v5

|  | v1 | v2 | v3 | v4 | v5 | Row sum = di |
| --- | --- | --- | --- | --- | --- | --- |
| v1 | 0 | 1 | 0 | 0 | 0 | 0 + 1 + 0 + 0 + 0 = 1 |
| v2 | 1 | 0 | 1 | 1 | 0 | 1 + 0 + 1 + 1 + 0 = 3 |
| v3 | 0 | 1 | 0 | 0 | 1 | 0 + 1 + 0 + 0 + 1 = 2 |
| v4 | 0 | 1 | 0 | 0 | 1 | 0 + 1 + 0 + 0 + 1 = 2 |
| v5 | 0 | 0 | 1 | 1 | 0 | 0 + 0 + 1 + 1 + 0 = 2 |

Step 2: network totals
n = 5 nodes → n − 1 = 4
Σ di = 1+3+2+2+2 = 10 = 2m → m = 5
max degree = 3 (node v2)
Raw degree centrality Cd(vi) = di
v1 = 1, v2 = 3, v3 = 2, v4 = 2, v5 = 2
Next: normalize so values can be compared across networks.
Read the degrees directly from the matrix by adding each row. Then get the three numbers we need for normalization: n − 1, max degree, 2m. m comes from the handshake rule Σd = 2m.

<!-- slide:23 -->
## Slide 23

Numerical 1: Degree Centrality, Step 3
Social Media Analytics
NUMERICAL

| Node | di | di / (n − 1) | di / max d | di / 2m |
| --- | --- | --- | --- | --- |
| v1 | 1 | 1/4 = 0.25 | 1/3 = 0.33 | 1/10 = 0.10 |
| v2 | 3 | 3/4 = 0.75 | 3/3 = 1.00 | 3/10 = 0.30 |
| v3 | 2 | 2/4 = 0.50 | 2/3 = 0.67 | 2/10 = 0.20 |
| v4 | 2 | 2/4 = 0.50 | 2/3 = 0.67 | 2/10 = 0.20 |
| v5 | 2 | 2/4 = 0.50 | 2/3 = 0.67 | 2/10 = 0.20 |
| Check |  |  |  | sum = 1.00 ✓ |

v2 is the most central node by degree under every normalization
Divide each degree by the three denominators: 4 (n − 1), 3 (max degree), 10 (2m). Every cell shows the division. Last column must add to 1: good self-check for students. Divide by the total, and the parts must add up to the whole. That's why only the 2m column sums to 1.

<!-- slide:24 -->
## Slide 24

Eigenvector Centrality
Social Media Analytics
Idea: it is not just how many friends you have, but how important your friends are.
SCORE = SUM OF NEIGHBOURS' SCORES
ce(vi) = (1/λ) Σj Aji ce(vj)
MATRIX FORM (AN EIGENVECTOR PROBLEM)
λ Ce = AT Ce
Recipe
1
Write the adjacency matrix A
2
Solve det(A − λI) = 0 for the eigenvalues
3
Pick the largest eigenvalue λmax
4
Its eigenvector (all entries positive) gives the scores
Why the largest?
Perron–Frobenius: for a connected graph only the largest eigenvalue guarantees all-positive scores.

> **Speaker Notes:** Intuition first: knowing the Prime Minister counts more than knowing 10 random people. Each node's score is proportional to the sum of its neighbours' scores. That self-referential equation is exactly an eigenvector equation. Perron-Frobenius (plain words): for a connected graph, the LARGEST eigenvalue has an eigenvector with all-positive entries, so we pick that one.

<!-- slide:25 -->
## Slide 25

Numerical 2: Eigenvector, Steps 1–2
Social Media Analytics
NUMERICAL
Book Example 3.2: path graph
v1
v2
v3
Adjacency matrix
A =
0
1
0
1
0
1
0
1
0
v1
v2
v3
v1
v2
v3
1 = edge, 0 = no edge
Step 1: subtract λ on the diagonal
A − λI =
−λ
1
0
1
−λ
1
0
1
−λ
Only the diagonal changes: 0 − λ = −λ
Step 2: determinant, expanding along row 1
det(A − λI) =
−λ
1
0
1
−λ
1
0
1
−λ
Row 1 gives a = −λ, b = 1, c = 0; signs + − +
= (−λ)
−λ
1
1
−λ
− (1)
1
1
0
−λ
+ (0)
1
−λ
0
1
a-term:
(−λ) [(−λ)(−λ) − (1)(1)] = (−λ)(λ² − 1)
b-term:
− (1) [(1)(−λ) − (1)(0)] = −(−λ) = +λ
c-term:
+ (0) [ … ] = 0
det = (−λ)(λ² − 1) + λ + 0 = −λ³ + λ + λ = −λ³ + 2λ
det(A − λI) = λ(2 − λ²)

> **Speaker Notes:** Book Example 3.2. Path graph v1–v2–v3. Build A − λI by putting −λ on the diagonal. Expand the 3×3 determinant along row 1 using the a(ei−fh) − b(di−fg) + c(dh−eg) rule from the toolkit. Simplify to λ(2 − λ²).

<!-- slide:26 -->
## Slide 26

Numerical 2: Eigenvector, Steps 3–5
NUMERICAL
Continuing from det(A − λI) = λ(2 − λ²)
Step 3:
λ(2 − λ²) = 0 → λ = 0 or λ² = 2 → λ = −√2, 0, +√2
Largest: λ = √2 ≈ 1.414
Step 4: solve (A − √2 I) u = 0 for the eigenvector u
−√2
1
0
1
−√2
1
0
1
−√2
u₁
u₂
u₃
=
0
0
0
row 1:
−√2 u₁ + u₂ = 0 → u₂ = √2 u₁
row 3:
u₂ − √2 u₃ = 0 → u₂ = √2 u₃ ⇒ u₁ = u₃
choose:
u₁ = 1 → u = (1, √2, 1)
check:
row 2: u₁ − √2 u₂ + u₃ = 1 − 2 + 1 = 0 ✓
Diagonal −√2 = 0 − λ with λ = √2
Step 5: scale to unit length
‖u‖ = √(1² + (√2)² + 1²) = √(1 + 2 + 1) = √4 = 2
Cₑ = u ÷ 2 =
1/2
√2/2
1/2
≈
0.50
0.71
0.50
v₂ is most central; v₁ and v₃ tie
v1
v3
v2
0.50
0.71
0.50

> **Speaker Notes:** Step 3: set λ(2 − λ²) = 0, so λ = 0 or λ = ±√2. Eigenvector centrality uses the largest, √2 ≈ 1.414. Step 4: put λ = √2 into A − λI and solve (A − √2 I)u = 0. Row 1 gives u2 = √2 u1, row 3 gives u2 = √2 u3, so u1 = u3. Choose u1 = 1 to get u = (1, √2, 1); row 2 checks out: 1 − 2 + 1 = 0. Another check: A u = (√2, 2, √2) = √2 × u. Step 5: the length is √(1 + 2 + 1) = 2, so divide by 2: Ce = (0.50, 0.71, 0.50). v2 is the most central; v1 and v3 tie. The middle node is connected to more, and to better-connected, neighbours.

<!-- slide:27 -->
## Slide 27

PageRank: Share Your Endorsement
Idea: you pass your importance to the people you link to, but you split it. A celebrity who follows 1,000 people gives each only 1/1000 of their endorsement.
PageRank score of node i
C(vᵢ) =
α
Σⱼ Aⱼᵢ
C(vⱼ)
dⱼᵒᵘᵗ
+
β
α damping
how much endorsement counts (< 1, often 0.85)
Σⱼ Aⱼᵢ
add up over every j that links to i
C(vⱼ) ÷ dⱼᵒᵘᵗ
j’s score, split equally over its out-links
β base score
free score every node gets, so none is 0
Example: splitting the vote
j
score 6
3 out-links
+2
+2
+2
6 ÷ 3 = 2
Eigenvector: each gets 6
PageRank: each gets 2
Matrix form (solve with software): C = β (I − α Aᵀ D⁻¹)⁻¹ 1, D = diag(out-degrees), 1 = column of ones

|  | Eigenvector centrality | PageRank |
| --- | --- | --- |
| Score passed to each neighbour | your full score | your score ÷ your out-degree |
| Free base score β | none: a node with no in-links scores 0 | every node gets β |
| Famous use | social influence | Google web search |


> **Speaker Notes:** PageRank works like eigenvector centrality, where your importance comes from the people who link to you, with two fixes. Fix 1, split the vote: if node j has a score of 6 and links to 3 people, each gets 6 ÷ 3 = 2, not the full 6. That is the green fraction C(vj) / dj_out. A celebrity who follows 1,000 people passes only a thousandth to each. Fix 2, the base score β: every node gets a small free score, so a node nobody links to still has β instead of 0. In the formula, α (the damping factor, less than 1, often 0.85) sets how much the neighbours' endorsement counts, and Σj Aji adds up over everyone j who links to i. The matrix form gives all scores at once; in practice we solve it with software. Google's original web-search ranking was based on this idea.

<!-- slide:28 -->
## Slide 28

Numerical 3: PageRank, Step 1 (Set Up)
Social Media Analytics
NUMERICAL
v1
v2
v3
Edges: v1→v2, v1→v3, v2→v3, v3→v1
Given α = 0.5, β = 1

| Node | Out-degree | Points to it (in-neighbours) | Share received |
| --- | --- | --- | --- |
| v1 | 2 | v3 (out-degree 1) | C3 / 1 |
| v2 | 1 | v1 (out-degree 2) | C1 / 2 |
| v3 | 1 | v1 (out-degree 2), v2 (out-degree 1) | C1 / 2 + C2 / 1 |

Ci = α × (share received) + β
C1 = 0.5 × C3 + 1
C2 = 0.5 × (C1 / 2) + 1 = 0.25C1 + 1
C3 = 0.5 × (C1/2 + C2) + 1 = 0.25C1 + 0.5C2 + 1

> **Speaker Notes:** For each node ask: who points to me, and how many out-links does that node have? Each in-neighbour passes C(j)/d_out(j). Write one equation per node with α = 0.5, β = 1.

<!-- slide:29 -->
## Slide 29

Numerical 3: PageRank, Step 2 (Solve)
Social Media Analytics
NUMERICAL
Substitute C2 into C3
C3 = 0.25C1 + 0.5(0.25C1 + 1) + 1
C3 = 0.25C1 + 0.125C1 + 0.5 + 1 = 0.375C1 + 1.5
Substitute C3 into C1
C1 = 0.5(0.375C1 + 1.5) + 1 = 0.1875C1 + 0.75 + 1
C1 − 0.1875C1 = 1.75 → 0.8125C1 = 1.75
C1 = 1.75 / 0.8125 = 2.154
Back-substitute
C2 = 0.25 × 2.154 + 1 = 0.538 + 1 = 1.538
C3 = 0.375 × 2.154 + 1.5 = 0.808 + 1.5 = 2.308
Check
C1 = 0.5 × C3 + 1
= 0.5 × 2.308 + 1 = 2.154 ✓
Ranking
v3 = 2.31
v1 = 2.15
v2 = 1.54
v3 collects from two nodes

> **Speaker Notes:** Substitute C2 into C3 so C3 depends only on C1. Then substitute C3 into C1 and solve. Back-substitute for C2 and C3. Always verify with the original C1 equation.

<!-- slide:30 -->
## Slide 30

Betweenness Centrality
Idea: a node is important if many shortest paths between other nodes pass through it: it is a bridge or gatekeeper.
Betweenness of node vᵢ
Cb(vi) =
Σ
s ≠ t ≠ vi
σst(vi)
σst
Σ over pairs s, t
every pair of other nodes (vᵢ is neither end)
Top: σₛₜ(vᵢ)
shortest s–t paths that pass through vᵢ
Bottom: σₛₜ
all shortest s–t paths
Each pair adds the fraction of its shortest paths that go through vᵢ.
Star graph, n = 9
v2
v3
v4
v5
v6
v7
v8
v9
v1
Every leaf-to-leaf path goes through v₁
Normalized (0 to 1)
Cbnorm(vi) =
Cb(vi)
2 · C(n − 1, 2)
Bottom = the most any node can get
2 · C(n − 1, 2) = (n − 1)(n − 2). The 2 is there because the book counts each pair both ways: (s, t) and (t, s).
Worked example: v₁ in the star (n = 9)
Pairs of leaves:
C(8, 2) = 8 × 7 ÷ 2 = 28
Each pair:
1 shortest path, through v₁ → 1/1 = 1
Both ways:
Cb(v₁) = 28 × 2 = 56
Maximum:
(n − 1)(n − 2) = 8 × 7 = 56
Normalized = 56 / 56 = 1 (highest possible); leaves score 0

> **Speaker Notes:** Betweenness asks: how often does a node sit on the shortest route between two other nodes? Read the formula: for every pair s, t of other nodes, count how many shortest s-t paths there are (bottom, sigma_st) and how many of them go through v_i (top). Add up those fractions over all pairs. Normalising: the most any node can score is (n-1)(n-2), which is 2 times C(n-1,2); the 2 is because the book counts each pair in both directions. Star with 9 nodes: there are C(8,2) = 28 pairs of leaves, each has exactly one shortest path and it goes through v1, so each contributes 1. Counted both ways: 56. The maximum is 8 x 7 = 56, so v1's normalised betweenness is 1. Every leaf scores 0, since no shortest path passes through a leaf.

<!-- slide:31 -->
## Slide 31

Numerical 4: All Shortest Paths
Social Media Analytics
NUMERICAL
v1
v2
v3
v4
v5
5 nodes → C(5,2) = 10 pairs
σst = number of shortest paths

| Pair | Shortest path(s) | Length | σst |
| --- | --- | --- | --- |
| v1, v2 | v1–v2 | 1 | 1 |
| v1, v3 | v1–v2–v3 | 2 | 1 |
| v1, v4 | v1–v2–v4 | 2 | 1 |
| v1, v5 | v1–v2–v3–v5 and v1–v2–v4–v5 | 3 | 2 |
| v2, v3 | v2–v3 | 1 | 1 |
| v2, v4 | v2–v4 | 1 | 1 |
| v2, v5 | v2–v3–v5 and v2–v4–v5 | 2 | 2 |
| v3, v4 | v3–v2–v4 and v3–v5–v4 | 2 | 2 |
| v3, v5 | v3–v5 | 1 | 1 |
| v4, v5 | v4–v5 | 1 | 1 |


> **Speaker Notes:** List every unordered pair (C(5,2) = 10 pairs) and all of its shortest paths, using BFS distances. This table is reused for every node, so build it once. Mark the pairs with two shortest paths.

<!-- slide:32 -->
## Slide 32

Numerical 4: Betweenness of v2
Social Media Analytics
NUMERICAL
v1
v2
v3
v4
v5

| Pair (s, t) | Shortest paths | Through v2? | σst(v2) / σst |
| --- | --- | --- | --- |
| v1, v3 | v1–v2–v3 | 1 of 1 | 1/1 = 1 |
| v1, v4 | v1–v2–v4 | 1 of 1 | 1/1 = 1 |
| v1, v5 | v1–v2–v3–v5, v1–v2–v4–v5 | 2 of 2 | 2/2 = 1 |
| v3, v4 | v3–v2–v4, v3–v5–v4 | 1 of 2 | 1/2 = 0.5 |
| v3, v5 | v3–v5 | 0 of 1 | 0 |
| v4, v5 | v4–v5 | 0 of 1 | 0 |
|  |  | Sum | 3.5 |

Cb(v2) = 2 × 3.5 = 7
×2 because ordered pairs (s,t) and (t,s) both count
Only paths where v2 is an inner node count; pairs that start or end at v2 are skipped.

> **Speaker Notes:** For v2, look only at pairs that do not include v2 (6 pairs). For each, count how many of its shortest paths have v2 in the middle and divide by σ. Add up, then multiply by 2 because the book counts (s,t) and (t,s) separately.

<!-- slide:33 -->
## Slide 33

Numerical 4: Betweenness of v1, v3, v4, v5
Social Media Analytics
NUMERICAL
v1 (a leaf)
Only 1 neighbour, so it is never an inner node of any path
Cb(v1) = 0
v3
v1,v5: 1 of 2 paths (v1–v2–v3–v5) → 1/2
v2,v5: 1 of 2 paths (v2–v3–v5) → 1/2
other 4 pairs → 0
Sum 1, Cb(v3) = 2 × 1 = 2
v4
v1,v5: 1 of 2 paths (v1–v2–v4–v5) → 1/2
v2,v5: 1 of 2 paths (v2–v4–v5) → 1/2
other 4 pairs → 0
Sum 1, Cb(v4) = 2 × 1 = 2
v5
v3,v4: 1 of 2 paths (v3–v5–v4) → 1/2
other 5 pairs → 0
Sum 0.5, Cb(v5) = 2 × 0.5 = 1

> **Speaker Notes:** Same procedure for the others, using the step-1 table. v1 is a leaf: never in the middle of a path, so 0. v3 sits on one of the two v1–v5 paths and one of the two v2–v5 paths: 1/2 + 1/2. v4 is the mirror image. v5 is on one of the two v3–v4 paths.

<!-- slide:34 -->
## Slide 34

Numerical 4: Normalizing Betweenness
Social Media Analytics
NUMERICAL
Maximum value
max Cb = 2 × C(n − 1, 2)
= 2 × C(4, 2) = 2 × (4×3/2) = 2 × 6 = 12
a node on every shortest path of the other 4 nodes

| Node | Cb | Cb / 12 | Normalized |
| --- | --- | --- | --- |
| v1 | 0 | 0/12 | 0.00 |
| v2 | 7 | 7/12 | 0.58 |
| v3 | 2 | 2/12 | 0.17 |
| v4 | 2 | 2/12 | 0.17 |
| v5 | 1 | 1/12 | 0.08 |

Sanity check
Sum of Cb = 0 + 7 + 2 + 2 + 1 = 12
4 pairs at distance 2 have 1 inner node, 1 pair at distance 3 has 2: (4 + 2) × 2 = 12 ✓
v2 is the main bridge: 58% of the maximum possible.

> **Speaker Notes:** Maximum possible betweenness for n = 5: the node would sit on every path between the other 4 nodes: 2 × C(4,2) = 2 × 6 = 12. Divide each value by 12. Sanity check: the sum of raw betweenness equals 2 × the sum over pairs of (path length − 1) = 2 × 6 = 12.

<!-- slide:35 -->
## Slide 35

Closeness Centrality
Idea: a node is central if it can reach everyone else in a few steps. Short average distance → high closeness.
Closeness = 1 ÷ average distance
Cc(vi) =
1
li
li
=
1
n − 1
Σ
j ≠ i
lij
lᵢⱼ
shortest-path distance (steps) from vᵢ to vⱼ
Σ over j ≠ i
add up the distances to every other node
1 / (n − 1)
divide by how many others → the average
1 / average
flip it, so close = HIGH score
Our 5-node graph
v1
v2
v3
v4
v5
v₂ centre: close to all
v₁ edge: far from v₅
Three steps, centre vs edge (n = 5, so n − 1 = 4)

| Step | v₂ (centre) | v₁ (edge) |
| --- | --- | --- |
| 1. Distances to the others (BFS) | 1, 1, 1, 2 | 1, 2, 2, 3 |
| 2. Average: sum ÷ (n − 1) | 5 ÷ 4 = 1.25 | 8 ÷ 4 = 2 |
| 3. Closeness = 1 ÷ average | 1 ÷ 1.25 = 0.80 HIGH | 1 ÷ 2 = 0.50 LOW |


> **Speaker Notes:** Closeness asks: how quickly can this node reach everyone? Read the second formula first: l_ij is the shortest-path distance from vi to vj; add it up over every other node; divide by n - 1 to get the average distance. Then flip it: closeness is 1 divided by that average, so a short average distance gives a high score. Maximum is 1, when a node is directly linked to everyone. Example on our 5-node graph: v2 in the centre is 1, 1, 1 and 2 steps from the others, average 5/4 = 1.25, closeness 0.80. v1 on the edge is 1, 2, 2 and 3 steps away, average 2, closeness 0.50.

<!-- slide:36 -->
## Slide 36

Numerical 5: Closeness, Step 1 (BFS)
Social Media Analytics
NUMERICAL
v1
v2
v3
v4
v5

| From | Distances to the other 4 nodes (with path) |
| --- | --- |
| v1 | v2: 1 (v1v2) · v3: 2 (v1v2v3) · v4: 2 (v1v2v4) · v5: 3 (v1v2v3v5) |
| v2 | v1: 1 · v3: 1 · v4: 1 · v5: 2 (v2v3v5) |
| v3 | v1: 2 (v3v2v1) · v2: 1 · v4: 2 (v3v2v4) · v5: 1 |
| v4 | v1: 2 (v4v2v1) · v2: 1 · v3: 2 (v4v2v3) · v5: 1 |
| v5 | v1: 3 (v5v3v2v1) · v2: 2 (v5v3v2) · v3: 1 · v4: 1 |

Distances are hops along the shortest path. Each row has n − 1 = 4 entries.

> **Speaker Notes:** Run BFS from every node. For each distance, show the path that achieves it. Row v1 was done on the BFS foundation slide. Every row must have n − 1 = 4 distances.

<!-- slide:37 -->
## Slide 37

Numerical 5: Closeness, Step 2
Social Media Analytics
NUMERICAL

| Node | Sum of distances | Average = sum / 4 | Cc = 1 / average |
| --- | --- | --- | --- |
| v1 | 1 + 2 + 2 + 3 = 8 | 8/4 = 2.00 | 1/2.00 = 0.50 |
| v2 | 1 + 1 + 1 + 2 = 5 | 5/4 = 1.25 | 1/1.25 = 0.80 |
| v3 | 2 + 1 + 2 + 1 = 6 | 6/4 = 1.50 | 1/1.50 = 0.67 |
| v4 | 2 + 1 + 2 + 1 = 6 | 6/4 = 1.50 | 1/1.50 = 0.67 |
| v5 | 3 + 2 + 1 + 1 = 7 | 7/4 = 1.75 | 1/1.75 = 0.57 |

v2 is closest to everyone (0.80); the leaf v1 is farthest (0.50)

> **Speaker Notes:** For each node: add the 4 distances, divide by n − 1 = 4 to get the average, then take 1 / average. v2 has the smallest average distance and therefore the highest closeness.

<!-- slide:38 -->
## Slide 38

One Graph, Four Measures
Social Media Analytics
v1
v2
v3
v4
v5

| Node | Degree (norm) | Eigenvector | Betweenness (norm) | Closeness |
| --- | --- | --- | --- | --- |
| v1 | 0.25 | 0.26 | 0.00 | 0.50 |
| v2 | 0.75 | 0.56 | 0.58 | 0.80 |
| v3 | 0.50 | 0.47 | 0.17 | 0.67 |
| v4 | 0.50 | 0.47 | 0.17 | 0.67 |
| v5 | 0.50 | 0.44 | 0.08 | 0.57 |

Degree-type measures
Degree, eigenvector and PageRank tend to agree: they all count links.
Path-type measures
Betweenness and closeness tend to agree: they both use shortest paths.

> **Speaker Notes:** All four values computed on our 5-node graph. Here v2 wins on every measure, but v5 and v3/v4 swap places depending on the measure. Book Table 3.1 shows a bigger graph where the winners differ: degree-type measures agree with each other, path-type measures agree with each other.

<!-- slide:39 -->
## Slide 39

Group Centrality: Measuring a Team
Social Media Analytics
Group degree
# outsiders linked to any member of S
÷ |V − S|
Group betweenness
Σ σst(S)/σst over outsider pairs
÷ 2·C(|V−S|, 2)
Group closeness
1 / average distance from S to outsiders
distance = min over members
NUMERICAL
v1
v2
v3
v4
v5
S = {v2, v3}; V − S = {v1, v4, v5}

| Measure | Value | Norm. |
| --- | --- | --- |
| Group degree | 3 | 3/3 = 1 |
| Group betweenness | 2×3 = 6 | 6/6 = 1 |
| Group closeness | 1/1 = 1 | 1 |

All outsider pairs must route through S.

> **Speaker Notes:** Generalise node measures to a set S (a marketing team, a community). V − S = the outsiders. Use min distance for closeness. Book Example 3.10 style: S = {v2, v3}.

<!-- slide:40 -->
## Slide 40

Numerical 6: Group Centrality, Every Step
NUMERICAL
group S
v1
v2
v3
v4
v5
Idea: treat the group as one “super-node”
Group S = {v₂, v₃}
Outsiders V − S = {v₁, v₄, v₅}, so |V − S| = 3
Ask the usual three questions, but only about the outsiders. Then divide by the best score possible.
Result: this group scores 1 on all three. It touches every outsider and sits on every path between them.
1. Group degree
How many outsiders are directly linked to the group?
v₁ – v₂
✓
v₄ – v₃
✓
v₅ – v₃
✓
Linked outsiders = 3
÷ |V − S| = 3/3
Normalized = 1 (maximum)
2. Group betweenness
Do outsider-to-outsider shortest paths pass through the group?
v₁ → v₄: v₁–v₂–v₃–v₄
✓
v₁ → v₅: v₁–v₂–v₃–v₅
✓
v₄ → v₅: v₄–v₃–v₅
✓
3 pairs, each 1/1 = 3; ×2 = 6
÷ 2·C(3, 2) = 6/6
Normalized = 1 (maximum)
3. Group closeness
How far is each outsider from the NEAREST group member?
v₁: nearest is v₂
1 step
v₄: nearest is v₃
1 step
v₅: nearest is v₃
1 step
Average = (1 + 1 + 1) / 3 = 1
Closeness = 1 ÷ 1
Normalized = 1 (maximum)

> **Speaker Notes:** Group centrality: treat the group S = {v2, v3} as one super-node, and ask the same questions as before, but only about the outsiders, V - S = {v1, v4, v5}. There are 3 outsiders. Group degree: how many outsiders are directly linked to the group? v1 to v2, v4 to v3, v5 to v3, so all 3. Divide by 3: 1. Group betweenness: take every pair of outsiders, C(3,2) = 3 pairs. Each pair has exactly one shortest path, and it runs through the group, so each adds 1/1. Sum 3; the book counts each pair both ways, so 6. The maximum is 2 x C(3,2) = 6, so 6/6 = 1. Group closeness: for each outsider, the distance to the NEAREST member of the group. All three are 1 step away. Average 1, closeness 1/1 = 1. This group scores the maximum on all three: it touches every outsider and sits on every path between them.

<!-- slide:41 -->
## Slide 41

Social Media Analytics
02
Transitivity & Reciprocity
How do links form between people?

> **Speaker Notes:** Two classic linking behaviours: triangles closing (friend of a friend) and links being returned (follow-back).

<!-- slide:42 -->
## Slide 42

Transitivity: Closing Triangles
Social Media Analytics
v1
v2
v3
Open triple (no v1–v3 edge yet)
v1
v2
v3
Closed triple = triangle
Seen everywhere
Classmates of your classmates become friends
LinkedIn "people you may know"
Facebook friend suggestions
Two ways to measure it
Global clustering coefficient → one number for the whole network. Local clustering coefficient → one number per node.

> **Speaker Notes:** If v1–v2 and v2–v3 exist, and v3–v1 also forms, the triple is closed: a triangle. More triangles = denser, more cliquish network. A path of length 2 is open if the third edge is missing. We measure transitivity with the clustering coefficient: globally for the network, locally for a node.

<!-- slide:43 -->
## Slide 43

Triples and Triangles: Definitions
Question: do my friends know each other? Look at every chain a – b – c and check whether a and c are linked too.
a
b
c
Connected triple
Chain a – b – c: edges a–b and b–c.
b (orange) is the centre.
✗
a
b
c
Open triple
The ends a and c are NOT linked.
Two of b’s friends who don’t know each other.
a
b
c
Closed triple
The ends a and c ARE linked, so it forms a triangle.
b’s friends know each other.
Counting triples at a node v
Each pair of v’s neighbours gives one triple centred at v:
# triples at v = C(dᵥ, 2) e.g. degree 3 → C(3, 2) = 3
One triangle = 3 closed triples
x
y
z
centre x:
y – x – z
x
y
z
centre y:
x – y – z
x
y
z
centre z:
x – z – y
So closed triples = 3 × triangles
C = global clustering coefficient
(also called transitivity): one number for the whole network
C =
closed triples
connected triples
=
3 × triangles
connected triples
The share of a – b – c chains that close into a triangle.
C = 0: no triangles (a star or a tree). C = 1: every chain closes.

> **Speaker Notes:** This slide builds up to C, the global clustering coefficient, also called transitivity. Start with the question: do my friends know each other? A connected triple is any chain a - b - c, with b in the centre. If a and c are not linked, it is an open triple: two of b's friends who don't know each other. If a and c are linked, it is a closed triple, and the three nodes form a triangle. Every triangle contains three closed triples, one centred at each corner, which is why closed triples = 3 x triangles. C is the share of all connected triples that are closed: C = closed triples / connected triples = 3 x triangles / connected triples. It runs from 0 (no triangles at all, like a star) to 1 (every chain closes). To count connected triples, each node v contributes C(dv, 2), one for every pair of its neighbours; add these over all nodes.

<!-- slide:44 -->
## Slide 44

Triple vs Triangle
Social Media Analytics
Everyday words: B is you. A and C are two of your friends. Do A and C know each other?
1. Triple
A
B
C
You + two of your friends.
B knows A, and B knows C. That is all a triple needs. B (orange) is the centre.
2. Open triple
✗
A
B
C
A and C do NOT know each other.
The chain stays open: no triangle.
3. Closed triple = triangle
A
B
C
A and C DO know each other.
All three are friends: a triangle.
One triangle = 3 closed triples
B
A
C
A in the middle
A
B
C
B in the middle
A
C
B
C in the middle
Each corner can be the centre, so the formula uses 3 × triangles.
The difference
Triple: one person in the middle plus two of their friends. It may or may not close.
Triangle: three people who are ALL friends with each other.
Clustering asks: how often do triples close into triangles?

> **Speaker Notes:** A triple is any three people in a chain: you, and two of your friends. You are the centre. If your two friends don't know each other, the triple is open. If they do know each other, it is closed, and the three of you form a triangle: everyone is friends with everyone. The difference: a triple is about one person in the middle and two of their friends; a triangle is three people who are all friends. One triangle contains three closed triples, because each of its three corners can be the person in the middle. That is why the clustering formula multiplies triangles by 3. Clustering asks: of all the times someone has two friends, how often do those two friends also know each other?

<!-- slide:45 -->
## Slide 45

Numerical 7: Global Clustering, Step 1
NUMERICAL
v1
v2
v3
v4
triangle 1
triangle 2
Red dashed: v₂–v₄ is NOT an edge
Degrees: v₁ = 3, v₂ = 2, v₃ = 3, v₄ = 2
How to read the table
1. Pick a centre node and list its neighbours.
2. Every pair of neighbours makes one triple. A node with d neighbours has C(d, 2) pairs (column 2).
3. Are the two ends linked? Yes = closed, no = open.

| Centre | Triples here = pairs of neighbours | Triple (end – centre – end) | Ends linked? | Type |
| --- | --- | --- | --- | --- |
| v₁ (d = 3) neighbours: v₂, v₃, v₄ | C(3, 2) = 3 3 pairs | v₂ – v₁ – v₃ | v₂–v₃ ✓ | closed |
|  |  | v₂ – v₁ – v₄ | v₂–v₄ ✗ | open |
|  |  | v₃ – v₁ – v₄ | v₃–v₄ ✓ | closed |
| v₂ (d = 2) neighbours: v₁, v₃ | C(2, 2) = 1 1 pair | v₁ – v₂ – v₃ | v₁–v₃ ✓ | closed |
| v₃ (d = 3) neighbours: v₁, v₂, v₄ | C(3, 2) = 3 3 pairs | v₁ – v₃ – v₂ | v₁–v₂ ✓ | closed |
|  |  | v₁ – v₃ – v₄ | v₁–v₄ ✓ | closed |
|  |  | v₂ – v₃ – v₄ | v₂–v₄ ✗ | open |
| v₄ (d = 2) neighbours: v₁, v₃ | C(2, 2) = 1 1 pair | v₁ – v₄ – v₃ | v₁–v₃ ✓ | closed |

Totals
Connected triples = 3 + 1 + 3 + 1 = 8 (add up column 2)
Closed = 6 Open = 2 (both open ones are missing the v₂–v₄ edge)
Check: 2 triangles × 3 closed triples each = 6 ✓
Next (Step 2): C = closed ÷ connected

> **Speaker Notes:** Step 1 is just careful counting. Go node by node. Take v1: its neighbours are v2, v3 and v4. Every pair of neighbours gives one triple with v1 in the middle, and 3 neighbours make C(3,2) = 3 pairs. That is what column 2 counts. For each triple, ask: are the two ends linked? v2-v3 yes, so closed; v2-v4 no, so open; v3-v4 yes, closed. Do the same for v2 (one pair, closed), v3 (three pairs, one open) and v4 (one pair, closed). Totals: 8 connected triples, 6 closed, 2 open. Both open triples are missing the same edge, v2-v4. Check: the graph has 2 triangles, each containing 3 closed triples, so 6 closed. In Step 2 we divide: C = 6 / 8.

<!-- slide:46 -->
## Slide 46

Numerical 7: Global Clustering, Step 2
Social Media Analytics
NUMERICAL
C = share of triples that are closed
1
Count triples (from the Step 1 table)
Connected triples = 3 + 1 + 3 + 1 = 8
Closed = 6 Open = 2 (both missing the v₂–v₄ edge)
2
Count triangles (a quick check)
{v₁, v₂, v₃} and {v₁, v₃, v₄} → 2 triangles
Each triangle = 3 closed triples → 2 × 3 = 6 ✓ matches the table
3
Apply the formula
C =
closed triples
connected triples
=
3 × triangles
connected triples
=
3 × 2
8
=
6
8
= 0.75
v₁
v₂
v₃
v₄
triangle 1
triangle 2
Red dashed: v₂–v₄ is not an edge (the 2 open triples)
C = 0.75
75% of connected triples are closed.
In words: 3 out of every 4 times someone has two friends, those two friends also know each other.

> **Speaker Notes:** Step 2 puts the counts together. From the Step 1 table: 8 connected triples, 6 closed and 2 open; both open triples are missing the same edge, v2-v4. Quick check with triangles: the graph has two triangles, v1-v2-v3 and v1-v3-v4. Each triangle contains 3 closed triples, so 2 x 3 = 6, matching the table. Now the formula: C = closed triples / connected triples = 3 x triangles / connected triples = 6 / 8 = 0.75. Meaning: 75% of friend-of-friend chains close into a triangle; three out of every four times someone has two friends, those friends also know each other.

<!-- slide:47 -->
## Slide 47

Local Clustering Coefficient
Social Media Analytics
HOW TIGHTLY KNIT ARE MY FRIENDS?
C(vi) = (# pairs of vi's neighbours that are connected) / (di(di − 1)/2)
v1
v2
v3
v4
C(v1) = 3/3 = 1
v1
v2
v3
v4
C(v1) = 1/3
v1
v2
v3
v4
C(v1) = 0/3 = 0
Green = neighbours connected; red dashed = missing link. Range: 0 (no friends know each other) to 1 (all do).

> **Speaker Notes:** For one node: of all pairs of its neighbours, what fraction are themselves friends? d neighbours give d(d−1)/2 pairs. Show the three pictures: v1 with 3 neighbours, 3 links among them → 1; 1 link → 1/3; none → 0.

<!-- slide:48 -->
## Slide 48

Numerical 8: Local Clustering
Social Media Analytics
NUMERICAL
Local C asks one node: of my friends, how many pairs know each other?
v₁
v₂
v₃
v₄
Red dashed: v₂–v₄ is NOT an edge
Formula
C(vᵢ) =
pairs of neighbours linked
all pairs of neighbours
= dᵢ(dᵢ − 1) / 2 = C(dᵢ, 2)
0 = none of my friends know each other
1 = all my friends know each other
One value per node, unlike global C.

| Node | Neighbours (d) | All pairs d(d − 1)/2 | Which pairs are linked? | C(vᵢ) |
| --- | --- | --- | --- | --- |
| v₁ | v₂, v₃, v₄ (3) | 3 × 2 / 2 = 3 | v₂–v₃ ✓ v₂–v₄ ✗ v₃–v₄ ✓ | 2 ÷ 3 = 0.67 |
| v₂ | v₁, v₃ (2) | 2 × 1 / 2 = 1 | v₁–v₃ ✓ | 1 ÷ 1 = 1 |
| v₃ | v₁, v₂, v₄ (3) | 3 × 2 / 2 = 3 | v₁–v₂ ✓ v₁–v₄ ✓ v₂–v₄ ✗ | 2 ÷ 3 = 0.67 |
| v₄ | v₁, v₃ (2) | 2 × 1 / 2 = 1 | v₁–v₃ ✓ | 1 ÷ 1 = 1 |

Average local clustering
avg C =
0.67 + 1 + 0.67 + 1
4
= 3.33 ÷ 4 = 0.83
Why not 0.75 (global C)? Global C pools all 8 triples, so v₁ and v₃ (3 triples each, lower C) count more. The average gives every node equal weight. Different measures: don’t mix them up.

> **Speaker Notes:** Local clustering looks at one node at a time: of my friends, how many pairs know each other? For v1: its neighbours are v2, v3 and v4, which make 3 pairs. Two of those pairs are linked (v2-v3 and v3-v4), one is not (v2-v4). So C(v1) = 2/3 = 0.67. v2 has only two neighbours, v1 and v3: one pair, and it is linked, so C(v2) = 1. v3 is like v1: 2 of 3 pairs, 0.67. v4 is like v2: 1. The average local clustering is (0.67 + 1 + 0.67 + 1) / 4 = 0.83. That is not the same as the global C of 0.75: global C pools all triples together, so nodes with more triples (v1 and v3, which have lower clustering) count more, while the average gives every node an equal vote.

<!-- slide:49 -->
## Slide 49

Reciprocity: Definitions
Social Media Analytics
Question: if I follow you, do you follow me back? Reciprocity measures how often links are returned.
Reciprocal (mutual) edge
u → v AND v → u both exist
e.g. mutual followers on X / Instagram
Reciprocity R (in words)
R =
arrows that are returned
all arrows (m)
0 = nothing returned
1 = everything mutual
Same thing with the adjacency matrix
R =
Tr(A²)
m
m = number of directed edges (arrows)
Tr = add up the diagonal of a matrix
Aᵤᵥ · Aᵥᵤ = 1 only when both arrows exist.
(A²)ᵢᵢ = Σⱼ Aᵢⱼ Aⱼᵢ = number of mutual links of vᵢ.
So Tr(A²) = total returned arrows (each mutual pair gives 2).
u
v
Reciprocal: u ⇄ v
u
v
Not reciprocal: only u → v
Quick example
a
b
c
a ⇄ b mutual
b → c one-way
Arrows m = 3; returned = 2 (a→b, b→a)
Tr(A²) = 1 (a) + 1 (b) + 0 (c) = 2
R = 2 ÷ 3 = 0.67

> **Speaker Notes:** Reciprocity asks: if I follow you, do you follow me back? A reciprocal or mutual edge means both arrows exist, u to v and v to u, like mutual followers. Reciprocity R is simply the fraction of arrows that are returned: returned arrows divided by all arrows m. It runs from 0 (nobody follows back) to 1 (every link is mutual). With the adjacency matrix: A_uv times A_vu is 1 only when both arrows exist. The diagonal entry (A squared)_ii adds that up over j, so it counts node i's mutual links. The trace adds the diagonal, giving the total number of returned arrows; each mutual pair contributes 2. Divide by m. Example: a follows b, b follows a, b follows c. Three arrows, two of them returned, so R = 2/3. The matrix gives the same: Tr(A squared) = 1 + 1 + 0 = 2.

<!-- slide:50 -->
## Slide 50

Numerical 9: Reciprocity, Step 1
Social Media Analytics
NUMERICAL
Goal: Tr(A²) = the sum of the DIAGONAL of A². We only need 3 cells, not all 9.
v₁
v₂
v₃
v₁ ⇄ v₂ mutual v₁→v₃, v₃→v₂ one-way
A (row = from, column = to)

|  | v₁ | v₂ | v₃ |
| --- | --- | --- | --- |
| v₁ | 0 | 1 | 1 |
| v₂ | 1 | 0 | 0 |
| v₃ | 0 | 1 | 0 |

Cell (1,1) of A²
row 1 of A: 0, 1, 1 column 1: 0, 1, 0
0·0 + 1·1 + 1·0 = 1
v₁ has 1 mutual link (with v₂)
Cell (2,2) of A²
row 2 of A: 1, 0, 0 column 2: 1, 0, 1
1·1 + 0·0 + 0·1 = 1
v₂ has 1 mutual link (with v₁)
Cell (3,3) of A²
row 3 of A: 0, 1, 0 column 3: 1, 0, 0
0·1 + 1·0 + 0·0 = 0
v₃ has no mutual link
Full A²

|  | v₁ | v₂ | v₃ |
| --- | --- | --- | --- |
| v₁ | 1 | 1 | 0 |
| v₂ | 0 | 1 | 1 |
| v₃ | 1 | 0 | 0 |

Only the orange diagonal matters here.
Tr(A²)
= 1 + 1 + 0
= 2
returned arrows
Why row i · column i? Each term is Aᵢⱼ·Aⱼᵢ, which is 1 only when i → j AND j → i. Next: R = Tr(A²) ÷ m

> **Speaker Notes:** For reciprocity we need Tr(A squared), the sum of the diagonal of A squared, so we only compute the three diagonal cells. Cell (i, i) is row i of A times column i of A. Each term is A_ij times A_ji, which is 1 only when the arrow goes both ways, so the cell counts node i's mutual links. Cell (1,1): row 1 is 0, 1, 1 and column 1 is 0, 1, 0, giving 1: v1 has one mutual link, with v2. Cell (2,2): row 2 is 1, 0, 0 and column 2 is 1, 0, 1, giving 1: v2's mutual link with v1. Cell (3,3): row 3 is 0, 1, 0 and column 3 is 1, 0, 0, giving 0: v3 has no mutual link. The full A squared is shown for reference, but the off-diagonal cells are not needed here. Tr(A squared) = 1 + 1 + 0 = 2, the number of returned arrows. In Step 2 we divide by m = 4.

<!-- slide:51 -->
## Slide 51

Numerical 9: Reciprocity, Step 2
Social Media Analytics
NUMERICAL
Goal: R = returned arrows ÷ all arrows. We have the top from Step 1; now count the bottom.
v₁
v₂
v₃
1
2
3
4
4 arrows, so m = 4. Orange = returned
Cross-check: is each arrow returned?
1
v₁ → v₂
✓ yes (v₂ → v₁)
2
v₂ → v₁
✓ yes (v₁ → v₂)
3
v₁ → v₃
✗ no
4
v₃ → v₂
✗ no
2 of 4 returned = Tr(A²) ✓
1
Top: returned arrows (from Step 1)
Tr(A²) = 1 + 1 + 0 = 2
2
Bottom: count all arrows
v₁→v₂, v₂→v₁, v₁→v₃, v₃→v₂ → m = 4
3
Divide
R =
Tr(A²)
m
=
2
4
= 0.5
R = 0.5
Half of all follows are followed back.

> **Speaker Notes:** Reciprocity is returned arrows divided by all arrows. The top we already have from Step 1: Tr(A squared) = 1 + 1 + 0 = 2. For the bottom, count every arrow in the graph: v1 to v2, v2 to v1, v1 to v3 and v3 to v2, so m = 4. Divide: R = 2/4 = 0.5. Cross-check by looking at each arrow: arrows 1 and 2 are each other's return, so both are returned; arrows 3 and 4 are one-way. Two of the four arrows are returned, the same 2 as the trace. So half of all follows are followed back.

<!-- slide:52 -->
## Slide 52

Social Media Analytics
03
Balance & Status
Do signed (+ / −) relationships stay consistent?

> **Speaker Notes:** Signed graphs: + = friend / higher status, − = foe / lower status. Two social theories tell us what 'consistent' means.

<!-- slide:53 -->
## Slide 53

Signed Graphs and Multiplying Signs
Social Media Analytics
Idea: real networks have friends AND foes. A signed graph records which is which.
1. Signed graph
Every edge carries a sign:
+ = friend / trust / like − = foe / distrust
e.g. Slashdot friend/foe, Epinions trust/distrust
+
−
A
B
C
A and B are friends; B and C are foes
2. Turn each sign into a number
Edge weight wij: +1 for a + edge, −1 for a − edge
Now we can test signs by multiplying them.
3. Triad
Three nodes that are all connected: a triangle. It has 3 signs.
+
+
−
Sign multiplication table

| × | +1 | −1 |
| --- | --- | --- |
| +1 | +1 | −1 |
| −1 | −1 | +1 |

Same signs → +
Different → −
Just like ordinary multiplication: (−1)(−1) = +1
Example: multiply three signs (+1)(−1)(−1)
Two at a time:
first (+1)(−1) = −1
then (−1)(−1) = +1
Shortcut: count the minus signs
even → +, odd → − (here 2 minus signs → +)

> **Speaker Notes:** Real social networks contain both friends and foes. A signed graph records this: every edge carries a plus sign (friend, trust, like) or a minus sign (foe, distrust). Slashdot's friend/foe lists and Epinions' trust/distrust are real examples. To work with signs, we turn them into numbers: plus becomes +1 and minus becomes -1. Then checking a group of edges is just multiplication. Same signs give +, different signs give -. For a longer product, multiply two at a time, or use the shortcut: count the minus signs. An even number of minus signs gives +, an odd number gives -. A triad is three nodes that are all connected: a triangle. On the next slide, we multiply a triangle's three signs to decide whether it is balanced.

<!-- slide:54 -->
## Slide 54

Social Balance Theory
Social Media Analytics
Idea: a triangle of relationships is stable (balanced) when its three signs make sense together.
BALANCED
+
+
+
You
A
B
0 minus signs
(+1)(+1)(+1) = +1
“The friend of my friend is my friend.”
BALANCED
−
+
−
You
A
B
2 minus signs
(−1)(+1)(−1) = +1
“The enemy of my enemy is my friend.”
UNBALANCED
+
+
−
You
A
B
1 minus sign
(+1)(+1)(−1) = −1
Two of my friends are enemies: I am stuck in the middle.
UNBALANCED
−
−
−
You
A
B
3 minus signs
(−1)(−1)(−1) = −1
Three mutual enemies: two of them will team up.
The balance test for a triangle (i, j, k)
wij · wjk · wki = +1 → balanced
w = +1 for friend, −1 for foe. Product is +1 exactly when there is an even number of − edges (0 or 2).
Whole network
A network is balanced only if every triangle in it is balanced. One unbalanced triangle is enough to fail.

> **Speaker Notes:** Balance theory, also called structural balance, says a triangle of relationships is stable when its signs make sense together. The test: multiply the three signs. If the product is +1, which happens when there are zero or two minus signs, the triangle is balanced. If it is -1, with one or three minus signs, it is unbalanced. The proverbs match: the friend of my friend is my friend (no minus signs); the enemy of my enemy is my friend, and the friend of my enemy is my enemy (two minus signs). Unbalanced cases feel uncomfortable: if two of my friends are enemies of each other, I am stuck in the middle; and three mutual enemies tend to see two of them team up. A whole network is balanced when every triangle in it is balanced.

<!-- slide:55 -->
## Slide 55

Numerical 10: Is This Network Balanced?
Social Media Analytics
NUMERICAL
A network is balanced only if EVERY triangle is balanced. So: find each triangle, then test it.
+
+
+
−
+
−
−
B
E
A
C
D
Shaded: the unbalanced triangle B-C-E
1
Find every triangle
A-B-C, A-C-D, B-C-E
2
Test each triangle: count the − signs

| Triangle | Its three signs | # of − | Product | Verdict |
| --- | --- | --- | --- | --- |
| A-B-C | AB +, BC +, AC + | 0 | +1 | Balanced |
| A-C-D | AC +, CD −, AD − | 2 | +1 | Balanced |
| B-C-E | BC +, CE +, BE − | 1 | −1 | Unbal. |

Even number of − → +1 → balanced. Odd → −1 → unbalanced.
Conclusion: the network is NOT balanced (1 of the 3 triangles fails)
Why B-C-E fails: B and E are both friends of C but enemies of each other, so C is stuck in the middle.
To fix it: if B and E became friends (B-E turned to +), every triangle would be balanced.

> **Speaker Notes:** Step 1: find every triangle. In this graph there are three: A-B-C, A-C-D and B-C-E. Step 2: read the three signs of each triangle from the graph. Step 3: count the minus signs, or multiply. A-B-C has no minus signs, product +1, balanced. A-C-D has two minus signs (C-D and A-D), product +1, balanced. B-C-E has one minus sign (B-E), product -1, unbalanced. Since one triangle is unbalanced, the whole network is not balanced. The story: B and E are both friends of C but enemies of each other, so C is stuck in the middle. If B and E became friends (B-E turned to +), every triangle would be balanced.

<!-- slide:56 -->
## Slide 56

Social Status Theory
Social Media Analytics
Idea: here a signed, DIRECTED edge says who ranks higher. Status must behave like a ranking.
How to read an edge
X
Y
+
Y has HIGHER status than X (X looks up to Y)
X
Y
−
Y has LOWER status than X
The rule
If X > Y and Y > Z, then X > Z.
A triangle that breaks this order is unbalanced.
UNBALANCED
+
+
+
v₂
v₁
v₃
v₁ →(+) v₂: v₂ > v₁
v₂ →(+) v₃: v₃ > v₂
Ranking: v₃ > v₂ > v₁
v₃ →(+) v₁ claims v₁ > v₃ ✗
BALANCED
+
+
−
v₂
v₁
v₃
v₁ →(+) v₂: v₂ > v₁
v₂ →(+) v₃: v₃ > v₂
Ranking: v₃ > v₂ > v₁
v₃ →(−) v₁ says v₁ < v₃ ✓
Balance vs status: balance reads edges as friend / foe; status reads them as higher / lower. The left triangle is all +, so balance theory calls it balanced, yet status theory calls it unbalanced.

> **Speaker Notes:** Status theory reads signed, directed edges as statements about rank. An edge from X to Y with a plus sign means Y has higher status than X: X looks up to Y. A minus sign means Y has lower status than X. Status must behave like a ranking: if X is above Y and Y is above Z, then X must be above Z. Left example: v1 to v2 is plus, so v2 is above v1; v2 to v3 is plus, so v3 is above v2. That ranks v3 above v2 above v1. The bottom edge v3 to v1 is plus, which claims v1 is above v3: a contradiction, so the triangle is unbalanced. Right example: same top two edges, but v3 to v1 is minus, saying v1 is below v3, which agrees with the ranking, so it is balanced. Notice that the left triangle has three plus signs, so balance theory would call it balanced, while status theory calls it unbalanced. The two theories ask different questions.

<!-- slide:57 -->
## Slide 57

Social Media Analytics
04
Similarity
Which users are alike, judged only by the network?

> **Speaker Notes:** Network similarity uses who you are connected to. Content similarity (what you post) comes in Chapter 5.

<!-- slide:58 -->
## Slide 58

Two Kinds of Network Similarity
Social Media Analytics
Question: which two users are alike, judged only by WHO they are connected to (not what they post)?
Structural equivalence
share the SAME neighbours
Mom
Dad
Sis
A
B
Example: two brothers. Same mother, same father, same sister: the very same people.
Measured by: overlap of neighbour lists (Jaccard, cosine)
Regular equivalence
have SIMILAR neighbours
Coach₁
Player₁
Coach₂
Player₂
A
B
Example: two team captains. Different people, but the same KINDS of contacts: a coach and players.
Measured by: regular equivalence (later slides)
Key difference: structural = the same actual people. Regular = the same KINDS of people (same colours above).

> **Speaker Notes:** Similarity asks which two users are alike, judged only by who they are connected to, not by what they post. There are two kinds. Structural equivalence: two nodes share the SAME neighbours. Two brothers have the same mother, father and sister: the very same people. We measure it by the overlap of their neighbour lists, using Jaccard and cosine on the next slides. Regular equivalence: two nodes have SIMILAR neighbours, not the same ones. Two team captains know different people, but the same KINDS of people: a coach and players. We measure it with regular equivalence later in this section. Key difference: structural means the same actual people; regular means the same kinds of people.

<!-- slide:59 -->
## Slide 59

Jaccard and Cosine Similarity
Social Media Analytics
Idea: count the friends two people share, then scale it to a number between 0 and 1.
Example: N(A) = {x, y, z}, N(B) = {y, z, w}
x
y
z
w
N(A)
N(B)
∩ = in both = {y, z} ∪ = in either = {x, y, z, w}
|S| = how many members S has
1
Raw overlap = |N(A) ∩ N(B)|
shared friends: but popular people share more just by having more
= |{y, z}| = 2
2
Jaccard: shared ÷ everyone either knows
Jaccard =
|Ni ∩ Nj|
|Ni ∪ Nj|
=
2
4
= 0.50
3
Cosine: shared ÷ √(size × size)
Cosine =
|Ni ∩ Nj|
√(|Ni| · |Nj|)
=
2
√(3·3)
= 0.67
N(v) = neighbourhood of v
the nodes linked to v (v itself not included). Nᵢ is short for N(vᵢ).
Both range from 0 (nothing shared) to 1 (identical neighbourhoods). Cosine is never smaller than Jaccard.

> **Speaker Notes:** These two measure structural similarity: how many friends two people share, scaled to a number between 0 and 1. N(v) is the neighbourhood of v: the nodes linked to v, not counting v itself. Intersection means in both lists; union means in either list, counted once. The raw count of shared neighbours is not enough, because popular people share more friends just by having more friends. So we divide. Jaccard divides by the union: shared friends out of everyone either person knows. Cosine divides by the square root of the product of the two list sizes. Example: N(A) = x, y, z and N(B) = y, z, w. They share y and z, so the overlap is 2. The union has 4 members, so Jaccard = 2/4 = 0.50. Each list has 3, so cosine = 2 / sqrt(3 x 3) = 2/3 = 0.67. Both are 0 when nothing is shared and 1 when the neighbourhoods are identical. Cosine is never smaller than Jaccard.

<!-- slide:60 -->
## Slide 60

Numerical 11: Jaccard and Cosine for (v₂, v₅)
Social Media Analytics
NUMERICAL
How alike are v₂ and v₅? Compare their lists of neighbours.
v₁
v₂
v₃
v₄
v₅
v₆
● pair compared ● shared neighbour
1
List each neighbourhood (read it off the graph)
N(v₂) = {v₁, v₃, v₄} → size 3
N(v₅) = {v₃, v₆} → size 2
2
Shared (∩, in both) and combined (∪, in either)
∩ = {v₃} → |∩| = 1
∪ = {v₁, v₃, v₄, v₆} → |∪| = 4 (no repeats)
3
Jaccard
|∩|
|∪|
=
1
4
= 0.25
4
Cosine
|∩|
√(3 × 2)
=
1
2.449
= 0.41
Result: Jaccard = 0.25, Cosine = 0.41
v₂ and v₅ share just 1 neighbour (v₃) out of 4 different neighbours between them, so they are only weakly alike.
Cosine: √6 ≈ 2.449, so 1 ÷ 2.449 = 0.41 (the book rounds this to 0.40).

> **Speaker Notes:** Book Example 3.14. Step 1: read each neighbourhood off the graph. v2 is linked to v1, v3 and v4, so its list has 3 members. v5 is linked to v3 and v6: 2 members. Step 2: the intersection is who appears in both lists: only v3, so 1. The union is everyone in either list, counted once: v1, v3, v4, v6, so 4. Step 3: Jaccard = shared / union = 1/4 = 0.25. Step 4: cosine = shared / sqrt(3 x 2) = 1/sqrt(6) = 1/2.449 = 0.41; the book rounds to 0.40. So v2 and v5 share just one friend out of four different friends between them: they are only weakly similar.

<!-- slide:61 -->
## Slide 61

Numerical 11: Try Another Pair (v₁, v₄)
Social Media Analytics
NUMERICAL
How alike are v₁ and v₄? Compare their lists of neighbours.
v₁
v₂
v₃
v₄
v₅
v₆
● pair compared ● shared neighbour
1
List each neighbourhood (read it off the graph)
N(v₁) = {v₂, v₃} → size 2
N(v₄) = {v₂, v₆} → size 2
2
Shared (∩, in both) and combined (∪, in either)
∩ = {v₂} → |∩| = 1
∪ = {v₂, v₃, v₆} → |∪| = 3 (no repeats)
3
Jaccard
|∩|
|∪|
=
1
3
= 0.33
4
Cosine
|∩|
√(2 × 2)
=
1
2
= 0.50

| Pair | Jaccard | Cosine |
| --- | --- | --- |
| (v₂, v₅) | 0.25 | 0.41 |
| (v₁, v₄) | 0.33 | 0.50 |

(v₁, v₄) is the more similar pair.
Both pairs share 1 neighbour, but v₁ and v₄ have smaller circles, so that 1 counts for more.
Cosine ≥ Jaccard always: |∪| is never smaller than √(|Nᵢ|·|Nⱼ|).

> **Speaker Notes:** Same four steps for v1 and v4. v1's neighbours are v2 and v3; v4's are v2 and v6. Each list has 2 members. They share only v2, so the intersection is 1. The union is v2, v3, v6: 3 members. Jaccard = 1/3 = 0.33. Cosine = 1 / sqrt(2 x 2) = 1/2 = 0.50. Compare with the previous pair: both pairs share exactly one neighbour, but v1 and v4 have smaller neighbourhoods, so that one shared friend is a bigger fraction, and both scores are higher. Cosine is always at least as large as Jaccard, because the union is never smaller than the square root of the product of the sizes.

<!-- slide:62 -->
## Slide 62

Cheat Sheet: All Measures at a Glance
Social Media Analytics

| Block | Measure | Question it answers | Formula | Range |
| --- | --- | --- | --- | --- |
| Centrality | Degree | How many direct links? | dᵢ / (n − 1) | 0 to 1 |
|  | Eigenvector | Are my friends important? | λC = Aᵀ C (largest λ) | > 0 |
|  | PageRank | Endorsement split by out-links | C = β (I − αAᵀD⁻¹)⁻¹ 1 | ≥ β |
|  | Betweenness | On many shortest paths? | Σ σst(vᵢ) / σst; ÷ (n−1)(n−2) | 0 to 1 (norm.) |
|  | Closeness | Near everyone? | 1 / average distance | 0 to 1 |
|  | Group centrality | How central is a team? | same ideas, counting outsiders V − S | 0 to 1 (norm.) |
| Links | Global clustering | Do triples close into triangles? | 3 × triangles / connected triples | 0 to 1 |
|  | Local clustering | Do my friends know each other? | linked pairs / C(dᵢ, 2) | 0 to 1 |
|  | Reciprocity | Are follows returned? | Tr(A²) / m | 0 to 1 |
| Signs | Balance | Do friend / foe signs fit? | each triangle: product of signs = +1 | yes / no |
|  | Status | Is the ranking consistent? | if X > Y and Y > Z, then X > Z | yes / no |
| Similarity | Jaccard | Shared friends vs. all friends | \|Ni ∩ Nj\| / \|Ni ∪ Nj\| | 0 to 1 |
|  | Cosine | Shared friends vs. list sizes | \|Ni ∩ Nj\| / √(\|Ni\| \|Nj\|) | 0 to 1 |
|  | Regular equivalence | Are my neighbours similar? | σ = (I − αA)⁻¹ | ≥ 0 |


> **Speaker Notes:** Use this as the revision slide. Every measure from today is here, grouped into the four blocks: centrality, how links form, signed relationships, and similarity. Read each row left to right: the question the measure answers, the formula, and the range of values. Every formula students need for the exam is on this one slide.

<!-- slide:63 -->
## Slide 63

Practice Problems: Try It Yourself
Social Media Analytics
The graph (n = 6 nodes, 7 edges)
A
B
C
D
E
F
Two friend groups: A-B-C and D-E-F.
One bridge: the friendship C – D (orange).
Edges: A–B, A–C, B–C, C–D, D–E, D–F, E–F
How to work
Use the cheat sheet for each formula. Show every step. Answers follow on the next three slides.
Q1
Degree centrality of C
Find C’s degree, then normalise by n − 1.
Q2
Betweenness centrality of C
Book convention: count each pair both ways (× 2). Then normalise.
Q3
Closeness centrality of C and of A
Distances to everyone (BFS) → average → 1 ÷ average.
Q4
Local clustering of A and of C
How many pairs of their neighbours are linked?
Q5
Global clustering of the graph
3 × triangles ÷ connected triples.
Q6
Jaccard and cosine similarity of A and B
Compare N(A) and N(B).

> **Speaker Notes:** Give students 10 to 15 minutes. The graph is two friend groups, the triangles A-B-C and D-E-F, joined by a single friendship C-D. Each question says which measure to use, so students can look it up on the cheat sheet. Answers are on the next three slides.

<!-- slide:64 -->
## Slide 64

Practice Solutions: Q1 and Q2
Social Media Analytics
A
B
C
D
E
F
C is the bridge into the other group
Q1
Degree of C
N(C) = {A, B, D} → dC = 3
n = 6 nodes → n − 1 = 5
(the most links C could have)
normalised =
3
5
= 0.60
Q2
Betweenness of C
Pairs that don’t include C: C(5, 2) = 10. A path goes through C only if the two nodes are on opposite sides of the bridge.

| Pair | Shortest path | Via C? | Pair | Shortest path | Via C? |
| --- | --- | --- | --- | --- | --- |
| A, B | A–B | ✗ 0 | B, E | B–C–D–E | ✓ 1/1 |
| A, D | A–C–D | ✓ 1/1 | B, F | B–C–D–F | ✓ 1/1 |
| A, E | A–C–D–E | ✓ 1/1 | D, E | D–E | ✗ 0 |
| A, F | A–C–D–F | ✓ 1/1 | D, F | D–F | ✗ 0 |
| B, D | B–C–D | ✓ 1/1 | E, F | E–F | ✗ 0 |

6 pairs go through C (A or B with D, E or F: 2 × 3 = 6)
Sum = 6. Book counts each pair both ways: Cb(C) = 2 × 6 = 12
Maximum = 2 × C(5, 2) = 2 × 10 = 20
normalised =
12
20
= 0.60

> **Speaker Notes:** Q1: C is linked to A, B and D, so its degree is 3. There are 6 nodes, so the most links C could have is n - 1 = 5. Normalised degree = 3/5 = 0.60. Q2: look at every pair of nodes other than C. There are C(5,2) = 10 such pairs. A pair's shortest path runs through C exactly when the two nodes sit on opposite sides of the bridge: one from A or B, the other from D, E or F. That is 2 x 3 = 6 pairs, each with one shortest path, all through C. Pairs on the same side never use C. So the sum is 6. The book counts each pair in both directions, so C's betweenness is 2 x 6 = 12. The maximum possible is 2 x C(5,2) = 20, so the normalised value is 12/20 = 0.60.

<!-- slide:65 -->
## Slide 65

Practice Solutions: Q3 and Q4
Social Media Analytics
A
B
C
D
E
F
● C ● A
Q3
Closeness of C and of A

| From | A | B | C | D | E | F | Sum | Average | Closeness |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | 1 | 1 | – | 1 | 2 | 2 | 7 | 7 ÷ 5 = 1.4 | 1 ÷ 1.4 = 0.71 |
| A | – | 1 | 1 | 2 | 3 | 3 | 10 | 10 ÷ 5 = 2 | 1 ÷ 2 = 0.50 |

How: distance (steps) from the node to every other node → add → divide by n − 1 = 5 → take 1 ÷ average.
C is closer to everyone (0.71 vs 0.50) because it sits on the bridge.
Q4
Local clustering of A
N(A) = {B, C}
pairs: C(2, 2) = 1
B – C linked ✓
clustering(A) = 1 ÷ 1 = 1
Q4
Local clustering of C
N(C) = {A, B, D} → C(3, 2) = 3 pairs
A–B ✓ A–D ✗ B–D ✗
clustering(C) = 1 ÷ 3
= 0.33
Insight: C is close to everyone (closeness 0.71) but its friends barely know each other (clustering 0.33). That is the typical profile of a bridge between two groups.

> **Speaker Notes:** Q3, closeness: find the distance from the node to every other node with BFS, add them, divide by n - 1 = 5 to get the average, then take 1 over it. From C: A, B and D are 1 step away, E and F are 2 steps. Sum 7, average 1.4, closeness 1/1.4 = 0.71. From A: B and C are 1 step, D is 2, E and F are 3. Sum 10, average 2, closeness 1/2 = 0.50. C is much closer to everyone because it sits on the bridge. Q4, local clustering: A's neighbours are B and C. That is 1 pair, and B-C is linked, so A scores 1/1 = 1. C's neighbours are A, B and D: 3 pairs. Only A-B is linked; A-D and B-D are not. So C scores 1/3 = 0.33. C is close to everyone but its friends barely know each other: typical of a bridge.

<!-- slide:66 -->
## Slide 66

Practice Solutions: Q5 and Q6
Social Media Analytics
Q5
Global clustering
Triangles: {A, B, C} and {D, E, F} → 2, so closed triples = 3 × 2 = 6

| Node | A | B | C | D | E | F | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| degree | 2 | 2 | 3 | 3 | 2 | 2 |  |
| C(d, 2) | 1 | 1 | 3 | 3 | 1 | 1 | 10 |

Global C =
3 × triangles
triples
=
6
10
= 0.60
Q6
Similarity of A and B
N(A) = {B, C} N(B) = {A, C}
∩ = {C} → 1 ∪ = {A, B, C} → 3
Jaccard =
1
3
= 0.33
Cosine =
1
√(2 × 2)
= 0.50
A and B appear in each other’s lists because they are friends.
A
B
C
D
E
F
Triangles A-B-C and D-E-F
Answer key

| Q | Asked | Answer |
| --- | --- | --- |
| 1 | Degree of C | 3 → 0.60 |
| 2 | Betweenness of C | 12 → 0.60 |
| 3 | Closeness C, A | 0.71, 0.50 |
| 4 | Local clust. A, C | 1, 0.33 |
| 5 | Global clustering | 0.60 |
| 6 | Jaccard, cosine | 0.33, 0.50 |


> **Speaker Notes:** Q5, global clustering: there are 2 triangles, A-B-C and D-E-F, so 3 x 2 = 6 closed triples. Count connected triples node by node with C(d, 2): A, B, E and F each have degree 2, giving 1 triple each; C and D have degree 3, giving 3 each. Total 10. So global clustering = 6/10 = 0.60. Q6: A's neighbours are B and C; B's neighbours are A and C. They share only C. Together they cover A, B and C: 3 nodes. Jaccard = 1/3 = 0.33. Cosine = 1/sqrt(2 x 2) = 1/2 = 0.50. Notice that A and B each appear in the other's list, because they are friends. The answer key on the right collects all six answers.
