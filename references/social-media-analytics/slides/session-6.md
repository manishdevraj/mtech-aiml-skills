---
source: session 6.pptx
course: social-media-analytics
kind: slides
module: unspecified
total_slides: 39
ingested_at: 2026-12-15
---

# session 6

<!-- slide:1 -->
## Slide 1: Social Media Analytics

Dr Vedika Gupta

<!-- slide:2 -->
## Slide 2

DSE ZG557, Social Media Analytics
Session 6: Network Models

<!-- slide:3 -->
## Slide 3

Today's Plan
Social Media Analytics
0
Refresher and new terms
Probability, logarithms, components, path length
the maths toolkit
1
Properties of real networks
Power-law degrees, high clustering, short paths
What must a model reproduce?
2
Random graphs
Every pair of people links by pure chance
Can chance alone explain networks?
3
Regular ring lattice
Everyone befriends only their nearby neighbours
Can order create clustering?
4
Preferential attachment
Newcomers prefer popular people: the rich get richer
Where do hubs come from?
Every block ends with solved numericals. Five practice problems with full solutions close the session.

> **Speaker Notes:** Session 5 measured networks: degree, centrality, clustering, similarity. Session 6 asks a different question: WHY do real networks look the way they do? We answer it with network models. Block 0 is a short refresher of the maths we need: probability, logarithms, components and path length. Block 1 lists the three properties every real social network shows. These become our test. Blocks 2, 3 and 4 are three models, each a simple rule for how friendships form: pure chance, only nearby neighbours, and the rich get richer. After each model we check which of the three properties it reproduces. Every block ends with solved numericals, and there are five practice problems at the end.

<!-- slide:4 -->
## Slide 4

Why Do We Model Networks?
Social Media Analytics
721 M
Facebook users (May 2011)
190
friends per user, on average
68.5 B
friendships (edges)
Problem: no one can study 68.5 billion friendships one by one. So we ask: what simple rule could have produced a network like this?
Network model = a simple rule for how links form, which a computer can use to generate synthetic networks.
How a model is tested
1
Assume a rule
e.g. "links form by pure chance"
2
Generate
a computer builds a synthetic network
3
Measure
the same 3 properties as the real network
4
Compare
match → the rule explains reality
Today: three rules. Random graphs, the regular ring lattice, preferential attachment.

> **Speaker Notes:** Facebook in May 2011: 721 million users, 190 friends each on average, 68.5 billion friendships. Nobody can study a network that size friendship by friendship. So we ask a smaller question: what simple rule for making friends could have produced a network that looks like this? That rule is a network model. The method has four steps. One: assume a rule, for example 'everyone links by pure chance'. Two: let a computer generate a synthetic network using that rule. Three: measure the same properties we measure on real networks. Four: compare. If the synthetic network looks like the real one, the rule is a good explanation, and we can now run cheap experiments on synthetic copies instead of the real network. Today we try three rules.

<!-- slide:5 -->
## Slide 5

Social Media Analytics
00
Refresher and New Terms
The few maths ideas this chapter needs

> **Speaker Notes:** Three short refresher slides: probability, logarithms, and components and path length. Everything later in the session uses them.

<!-- slide:6 -->
## Slide 6

Probability Basics
Social Media Analytics
1
Probability P
How likely an event is: 0 = never, 1 = certain
Example: a fair coin lands heads with P = 0.5
2
Independent events → multiply
One event does not affect the other
Example: two heads in a row: 0.5 × 0.5 = 0.25
3
Expected value E
The average outcome over many repeats
Example: 100 tosses: E[heads] = 100 × 0.5 = 50
Link to networks
A
B
C
D
4 people → C(4, 2) = 6 possible friendships
C(n, 2) = n(n − 1) / 2 = number of pairs
Each pair = a coin toss with p = 0.5 → expect 6 × 0.5 = 3
This run: 4 appeared (solid), 2 did not (dashed)
Rule for the whole session: N independent tries, chance p each → expect N × p successes on average

> **Speaker Notes:** Three ideas are enough for this chapter. Probability: a number from 0, never, to 1, certain. A fair coin lands heads with probability 0.5. Independent events: one does not affect the other, so we multiply. Two heads in a row: 0.5 times 0.5 = 0.25. Expected value: the average outcome if we repeat many times. Toss a coin 100 times and you expect 100 times 0.5 = 50 heads. The general rule, which we will use all session: N independent tries, each succeeding with chance p, gives N times p successes on average. Link to networks. With 4 people there are C(4,2) = 6 possible friendships. C(n,2) means the number of pairs, n times (n minus 1) over 2. In a random network every possible friendship is a coin toss with chance p. With p = 0.5 we expect 6 times 0.5 = 3 friendships. One actual run is drawn: 4 appeared as solid lines, 2 did not, shown dashed. Expected is an average, not a promise for one run.

<!-- slide:7 -->
## Slide 7

Logarithms in Two Minutes
Social Media Analytics
ln x (natural log)
the power you raise e ≈ 2.718 to, to get x
e.g. ln 1 = 0, because e0 = 1
Why we need it today
A log turns a power into a plain multiplication, so a curved power law becomes a straight line (next section).

| Rule | In words | Example |
| --- | --- | --- |
| ln(a × b) = ln a + ln b | product → sum | ln 6 = ln 2 + ln 3 = 0.693 + 1.099 = 1.792 |
| ln(ab) = b · ln a | power → multiplier ★ | ln 8 = ln 23 = 3 × 0.693 = 2.079 |
| ln(1/a) = −ln a | reciprocal → minus | ln 0.5 = ln(1/2) = −0.693 |
| ln 1 = 0 | log of one is zero | because e0 = 1 |


| x | 1 | 2 | 3 | 4 | 8 | 10 | 20 | 1,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ln x | 0 | 0.693 | 1.099 | 1.386 | 2.079 | 2.303 | 2.996 | 6.908 |

Most-used rule today: ln(k−2) = −2 · ln k. In the exam: use the ln key on your calculator.

> **Speaker Notes:** ln is the natural logarithm. ln x answers: to what power must I raise e, about 2.718, to get x? For example ln 1 = 0 because e to the 0 is 1. Why we need it: power laws, coming next, contain k to a power. A log turns a power into an ordinary multiplication, and that turns a curve into a straight line. Four rules. A product becomes a sum: ln 6 = ln 2 + ln 3. A power becomes a multiplier: ln 8 = ln 2 cubed = 3 ln 2. This one matters most today. A reciprocal becomes a minus sign: ln 0.5 = minus ln 2. And ln 1 = 0. The table at the bottom has values we use later. In the exam simply use the ln key on the calculator.

<!-- slide:8 -->
## Slide 8

Components and Path Length
Social Media Analytics
Two components:
blue (5 nodes, the largest) and red (2 nodes)
No path joins blue to red.
Connected component
a group in which every node can reach every other
Giant component
the largest component, holding a large share of all nodes (here 5 of 7)
Distance & diameter
distance = hops on the shortest path; diameter = the LONGEST distance (blue: 2)
Average path length l
l =
sum of distances over all pairs
number of pairs = C(n, 2)
Next: Numerical 3 computes the average path length and diameter of a 5-node network step by step.

> **Speaker Notes:** Four terms we need for the models. A connected component is a group of nodes in which everyone can reach everyone else by following edges. The picture has two components: the blue one with 5 nodes and the red one with 2. No path joins blue to red. The giant component is the largest component when it holds a large share of all nodes; here blue holds 5 of 7. The distance between two nodes is the length of their shortest path, counted in hops. The diameter is the longest of those shortest distances. In the blue component any two outer nodes are at most 2 hops apart through the centre, so its diameter is 2. The average path length l is the average distance over all pairs: add up the distances of all C(n,2) pairs and divide by the number of pairs. Numerical 3 does this calculation step by step.

<!-- slide:9 -->
## Slide 9

Social Media Analytics
01
Properties of Real Networks
What any good model must reproduce

> **Speaker Notes:** Measure many real networks and three things come out the same every time. These three are the test every model must pass.

<!-- slide:10 -->
## Slide 10

Three Properties Shared by Real Networks
Social Media Analytics
1
Degree distribution
Real networks: Power law
degree k →
Most people have a few friends; a handful (hubs) have very many
How many nodes have each degree?
2
Clustering coefficient
Real networks: High
me
A
B
my friends A and B are friends
Your friends tend to be friends with each other: many triangles
Session 5: transitivity
3
Average path length
Real networks: Small
A
B
4 hops from A to B
Any two people are only a few hops apart
the small-world phenomenon
The test: a good model must generate networks that show all three properties at the same time.

> **Speaker Notes:** Researchers measured many real networks: Facebook, Flickr, YouTube, the web, co-author networks. Three measurements come out alike every time. One: the degree distribution follows a power law. Most people have a few friends and a handful of hubs have very many. Two: the clustering coefficient is high. Your friends tend to be friends with each other, so the network is full of triangles. This is the transitivity we measured in Session 5. Three: the average path length is small. Any two people are only a few hops apart, the small-world phenomenon. These three are the test. A good model must generate networks that show all three at once.

<!-- slide:11 -->
## Slide 11

Degree Distribution
Social Media Analytics
Idea: how is popularity spread across users? Degree = number of friends (or followers).
FRACTION OF NODES WITH DEGREE k
pk = number of nodes with degree k ÷ n (total nodes)
How to compute it
1
Find every node's degree (count its edges)
2
Group nodes by degree; count each group
3
Divide each count by n
Two checks that always hold
1. Σ pk = 1
every node has some degree
2. Average degree = Σ k · pk = 2m / n
m = number of edges; each edge adds 2 to the total degree
How to read it: draw a bar chart, k on the x-axis and pk on the y-axis. Tall bars on the left + a long thin tail = very unequal popularity.

> **Speaker Notes:** The degree of a node is its number of edges: on Facebook, the number of friends. The degree distribution tells us how many nodes have each degree. p_k is the FRACTION of nodes that have degree k: count the nodes with degree k and divide by n, the total number of nodes. Three steps: find every node's degree, group the nodes by degree and count each group, then divide each count by n. Two checks always hold. All p_k values add up to 1, because every node has some degree. And the average degree equals the sum of k times p_k, which must also equal 2m over n, where m is the number of edges. We usually draw it as a bar chart: degree k along the bottom, p_k up the side. It shows how unequal popularity is.

<!-- slide:12 -->
## Slide 12

Numerical 1: Degree Distribution
Social Media Analytics
NUMERICAL
v1
v2
v3
v4
v5
v6
v7
v8
Step 1: count each node's edges

| Node | v1 | v2 | v3 | v4 | v5 | v6 | v7 | v8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Degree | 5 | 2 | 2 | 1 | 1 | 2 | 2 | 1 |

Edges m = 8 (sum of degrees 16 = 2 × 8 ✓)
Step 2: group by degree, divide by n = 8

| k | Nodes with degree k | Count | pk = count / 8 |
| --- | --- | --- | --- |
| 1 | v4, v5, v8 | 3 | 3/8 = 0.375 |
| 2 | v2, v3, v6, v7 | 4 | 4/8 = 0.500 |
| 5 | v1 | 1 | 1/8 = 0.125 |
| Sum |  | 8 | 1.000 ✓ |

Step 3: average degree, two ways
By the distribution: Σ k · pk
= 1(0.375) + 2(0.500) + 5(0.125)
= 0.375 + 1.000 + 0.625 = 2.0
By the edges: 2m / n = 2 × 8 / 8 = 2.0 ✓
Shape: many low-degree nodes and one hub (v1): a miniature of a real social network.

> **Speaker Notes:** A network of 8 nodes and 8 edges. Find its degree distribution and average degree. Step 1: count each node's edges. v1 is linked to v2, v3, v4, v5 and v6, so degree 5. v2 and v3 have 2 each, v6 and v7 have 2, and v4, v5, v8 have 1. Step 2: group by degree. Degree 1: v4, v5, v8, three nodes, so p_1 = 3/8 = 0.375. Degree 2: v2, v3, v6, v7, four nodes, p_2 = 4/8 = 0.5. Degree 5: only v1, p_5 = 1/8 = 0.125. All other degrees have p_k = 0. Step 3: check. The fractions add to 1. Average degree by the distribution: 1 times 0.375 plus 2 times 0.5 plus 5 times 0.125 = 2.0. By edges: 2m over n = 16 over 8 = 2.0. Both agree. Notice the shape: many low-degree nodes and one hub, a miniature of a real network.

<!-- slide:13 -->
## Slide 13

Power Laws and Scale-Free Networks
Social Media Analytics
POWER LAW
pk = a · k−b = a / kb
b = exponent: how fast the share falls (real: 2 to 3)
a = height: the share at k = 1
Example: pk = 0.5 / k² (a = 0.5, b = 2)
0.500
1
0.125
2
0.056
3
0.031
4
0.020
5
0.014
6
0.010
7
0.008
8
long thin tail = rare hubs
degree k
Why "scale-free"? Compare a degree k with double the degree 2k, using pk = 0.5 / k²
Step 1: work out both shares, then divide

| k vs 2k | pk = 0.5 / k² | p2k = 0.5 / (2k)² | Divide |
| --- | --- | --- | --- |
| 1 vs 2 | 0.5 / 1 = 0.5 | 0.5 / 4 = 0.125 | 0.5 ÷ 0.125 = 4 |
| 10 vs 20 | 0.5 / 100 = 0.005 | 0.5 / 400 = 0.00125 | = 4 |
| 100 vs 200 | 0.5 / 10,000 = 0.00005 | 0.5 / 40,000 = 0.0000125 | = 4 |

Step 2: why always 4?
p2k = 0.5 / (2k)² = 0.5 / 4k²
pk ÷ p2k =
0.5 / k²
0.5 / 4k²
= 4
0.5 and k² cancel, so the answer never depends on k.
In general: ÷ 2b
Scale-free = doubling the degree always divides the share by the same number (here 4), whether you compare 1 with 2 friends or 100 with 200. Seen in friend counts, website visits, city sizes, wealth.

> **Speaker Notes:** In real networks the degree distribution follows a power law: p_k equals a times k to the power minus b. k to the minus b simply means 1 over k to the b, so with b = 2, p_k = a over k squared. b is the exponent: how fast the share falls as the degree grows; in real social networks b is between 2 and 3. a sets the height: it is the share at k = 1. The chart uses a = 0.5 and b = 2: half the users have 1 friend, an eighth have 2, and the bars fall fast but never reach zero: a long thin tail of rare hubs. Now, why scale-free? Compare a degree with double that degree. Each share is 0.5 divided by k squared. Degree 1: 0.5 over 1 = 0.5. Degree 2: 0.5 over 4 = 0.125. 0.5 divided by 0.125 = 4. Degree 10: 0.5 over 100 = 0.005. Degree 20: 0.5 over 400 = 0.00125. Divide: again 4. Degree 100: 0.5 over 10,000 = 0.00005. Degree 200: 0.5 over 40,000 = 0.0000125. Divide: again 4. Why always 4? The share at k is a over k squared; the share at 2k is a over (2k) squared, which is a over 4 k squared. Divide the first by the second: the a cancels and the k squared cancels, leaving 4. The answer does not depend on k, so the pattern is the same at every scale. In general doubling k divides the share by 2 to the power b. A network whose degrees follow a power law is called a scale-free network.

<!-- slide:14 -->
## Slide 14

Spotting a Power Law: the Log-Log Plot
Social Media Analytics
Take ln of both sides
start
pk = a · k−b
product → sum
ln pk = ln a + ln(k−b)
power → multiplier
ln pk = −b · ln k + ln a
same shape as
y = m · x + c
y = ln pk, x = ln k, slope m = −b, intercept c = ln a
run = 0.693
rise = −1.386
0
0.5
1
1.5
2
-1
-2
-3
-4
-5
ln k →
ln pk ↓
slope = rise / run = −1.386 / 0.693 = −2
Test for a power law
1
compute pₖ for every k
2
plot ln pₖ (y) against ln k (x)
3
straight line?
4
yes → power law ✓
Slope = rise / run = change in y ÷ change in x. A line going down has a negative slope, so b itself is positive.

> **Speaker Notes:** A power law is a curve, and curves are hard to recognise by eye. Logs turn it into a straight line. Start from p_k = a times k to the minus b. Take ln of both sides. The product rule splits the right side into ln a plus ln of k to the minus b. The power rule brings the minus b down in front: ln p_k = minus b times ln k plus ln a. Compare this with the straight line y = m x + c. y is ln p_k, x is ln k, the slope m is minus b, and the intercept c is ln a. So if we plot ln p_k against ln k and the points lie on a straight line, the data follow a power law, and the slope gives b. Slope means rise over run: how much y changes divided by how much x changes. In the plot, from the first point to the second, x increases by 0.693 and y falls by 1.386, so the slope is minus 1.386 over 0.693 = minus 2, and b = 2.

<!-- slide:15 -->
## Slide 15

Numerical 2: Is It a Power Law? Find b
Social Media Analytics
NUMERICAL
Given four (k, pk) values. Is it a power law? Find b and a.

| k | pk | ln k | ln pk |
| --- | --- | --- | --- |
| 1 | 0.5 | 0 | −0.693 |
| 2 | 0.125 | 0.693 | −2.079 |
| 4 | 0.03125 | 1.386 | −3.466 |
| 8 | 0.0078 | 2.079 | −4.852 |

Use the ln key on the calculator for the two new columns.
Step 1: slope between neighbouring points
slope =
change in ln pk
change in ln k
k 1 → 2:
(−2.079 + 0.693) / (0.693 − 0)
= −1.386 / 0.693 = −2
k 2 → 4:
(−3.466 + 2.079) / (1.386 − 0.693)
= −1.387 / 0.693 ≈ −2
k 4 → 8:
(−4.852 + 3.466) / (2.079 − 1.386)
= −1.386 / 0.693 = −2
Same slope every time → straight line → power law ✓
Step 2: slope = −b = −2 → b = 2
Step 3: find a (put k = 1, the first row of the table)
Way 1, from the log line
① ln pk = −b · ln k + ln a; k = 1: ln p1 = −b · ln 1 + ln a
② ln 1 = 0 (e⁰ = 1), so −b × 0 = 0 → ln a = ln p1
③ equal logs → equal numbers: a = p1 = 0.5
Way 2, straight from the power law
p1 = a · 1−b = a × 1 = a
(1 to any power is 1)
Check: p2 = 0.5 / 2² = 0.125 ✓
Result: pk = 0.5 · k−2 a power law with exponent b = 2 and a = 0.5

> **Speaker Notes:** We are given four degrees and their shares p_k. Is this a power law, and if so what are b and a? First take ln of every k and every p_k; that gives the two right-hand columns. Step 1: compute the slope between each pair of neighbouring points: change in ln p_k divided by change in ln k. From k = 1 to 2: minus 2.079 minus minus 0.693 is minus 1.386; divided by 0.693 gives minus 2. From 2 to 4 and from 4 to 8 we get minus 2 again. The same slope every time means the points lie on one straight line, so it is a power law. Step 2: the slope equals minus b, so b = 2. Step 3: find a. Use the first row, k = 1. Take the straight-line equation ln p_k = minus b times ln k plus ln a and put k = 1: ln p_1 = minus b times ln 1 plus ln a. ln 1 is 0, because e to the power 0 is 1, so the middle term is minus b times 0 = 0, whatever b is. That leaves ln p_1 = ln a. If two numbers have the same ln, they are the same number, so a = p_1 = 0.5. An even quicker way: in the power law itself, p_1 = a times 1 to the minus b, and 1 to any power is 1, so p_1 = a. That is why a is called the share at k = 1. Check: 0.5 over 2 squared = 0.125, which matches the table. Result: p_k = 0.5 times k to the minus 2.

<!-- slide:16 -->
## Slide 16

Real Networks: Clustering and Paths
Social Media Analytics
Average local clustering coefficient high: far above what chance gives

| Web | Facebook | Flickr | LiveJournal | Orkut | YouTube |
| --- | --- | --- | --- | --- | --- |
| 0.081 | 0.14 | 0.31 | 0.33 | 0.17 | 0.13 |

Average path length small: only a few hops

| Web | Facebook | Flickr | LiveJournal | Orkut | YouTube |
| --- | --- | --- | --- | --- | --- |
| 16.12 | 4.7 | 5.67 | 5.88 | 4.25 | 5.10 |

Reading Facebook's 0.14
Pick a user and two of their friends: 14 times in 100 those two are also friends. Pure chance would give ≈ 0.0000003.
Reading Facebook's 4.7
Among 721 million users, any two are on average under 5 hops apart. (The web is higher because its links are one-way.)
Small-world phenomenon: any two people are linked by a short chain of acquaintances.
Six degrees of separation: Milgram (1960s) had letters passed hand to hand to a stranger; they took about 6 steps.

> **Speaker Notes:** Measured values from real social media sites. Clustering: Facebook's 0.14 means: pick a user and two of their friends at random, and about 14 times in 100 those two friends are also friends. That sounds small, but pure chance would give about 0.0000003 on a network of Facebook's size, as Numerical 6 will show. So 0.14 is very high. Path length: on Facebook any two users, out of 721 million, are on average only 4.7 hops apart. The web is the outlier at 16 because web links are one-way. This is the small-world phenomenon: any two people are joined by a short chain of acquaintances. In the 1960s Stanley Milgram asked people to forward a letter through acquaintances to a stranger; letters that arrived took about six steps. Hence the phrase six degrees of separation.

<!-- slide:17 -->
## Slide 17

Numerical 3: Path Length and Diameter
Social Media Analytics
NUMERICAL
v1
v2
v3
v4
v5
orange = shortest path v1 → v5 (3 hops)
Step 1: number of pairs
C(5, 2) = 5 × 4 / 2 = 10 pairs
Step 2: shortest distance of every pair (count hops)

| Pair | Distance | Pair | Distance |
| --- | --- | --- | --- |
| v1, v2 | 1 | v2, v4 | 1 |
| v1, v3 | 2 | v2, v5 | 2 |
| v1, v4 | 2 | v3, v4 | 2 |
| v1, v5 | 3 | v3, v5 | 1 |
| v2, v3 | 1 | v4, v5 | 1 |

Step 3: average path length
l =
sum = 1+2+2+3+1+1+2+2+1+1 = 16
10 pairs
= 1.6
Step 4: diameter = largest distance in the table = 3 (v1 to v5)
Answer: average path length l = 1.6 hops, diameter = 3 hops.

> **Speaker Notes:** A network of 5 nodes and 5 edges: v1–v2, v2–v3, v2–v4, v3–v5, v4–v5. Find the average path length and the diameter. Step 1: how many pairs? C(5,2) = 5 times 4 over 2 = 10. Step 2: the shortest distance for every pair, by counting hops. v1 to v2 is 1. v1 to v3 goes through v2, so 2; v1 to v4 also 2. v1 to v5 needs v2 and then v3 or v4, so 3. The rest are in the table. Step 3: add all ten distances: 16. Divide by 10 pairs: average path length 1.6. Step 4: the diameter is the largest distance in the table: 3, between v1 and v5.

<!-- slide:18 -->
## Slide 18

The Scorecard Every Model Must Pass
Social Media Analytics

| Real-world property | Random graph | Ring lattice | Pref. attachment |
| --- | --- | --- | --- |
| 1 Power-law degrees (hubs) | ? | ? | ? |
| 2 High clustering | ? | ? | ? |
| 3 Short average path length | ? | ? | ? |

Each model = one simple assumption about how friendships form
2
Random graph
every pair of people links with the same probability p (pure chance)
3
Ring lattice
people befriend only their nearby neighbours (very orderly)
4
Preferential attachment
newcomers prefer to link to people who are already popular
Method: generate networks from each rule, measure the 3 properties, fill in ✓ or ✗ for each property.

> **Speaker Notes:** This is the test for the rest of the session. The rows are the three properties of real networks. The columns are the three models we will study. Each model makes one simple assumption about how friendships form, shown in the lower table. Random graph: every pair of people becomes friends with the same probability p, by pure chance. Ring lattice: people befriend only their nearby neighbours, a very orderly network. Preferential attachment: newcomers prefer to befriend people who are already popular. After each model we fill in its column with a tick or a cross. We complete the whole table in the summary.

<!-- slide:19 -->
## Slide 19

Social Media Analytics
02
Random Graphs
What if friendships formed completely at random?

> **Speaker Notes:** The simplest possible model. Unrealistic, but it gets one property right and it is the baseline for the others.

<!-- slide:20 -->
## Slide 20

The Random Graph Model G(n, p)
Social Media Analytics
Idea: what if friendships formed by pure chance? (Erdős–Rényi random graph)
DEFINITION: G(n, p)
n nodes; each of the C(n, 2) possible pairs becomes an edge, independently, with probability p
How to generate one
1
List all C(n, 2) pairs of nodes
2
For each pair, toss a coin that says "link" with probability p
3
Keep the pairs that got "link"
One run of G(12, 0.2)
66 possible pairs × 0.2 = 13.2 edges expected;
this run produced 16
Two extremes: p = 0 → no edges at all; p = 1 → everyone linked to everyone. Real networks: p is tiny.

> **Speaker Notes:** The simplest possible model, due to Erdős and Rényi: friendships form by pure chance. G(n, p) has n nodes. Every one of the C(n,2) possible pairs becomes an edge independently, with the same probability p. To generate one: list all pairs, toss a biased coin for each pair that says 'link' with probability p, and keep the pairs that got 'link'. The picture is one actual run of G(12, 0.2). There are C(12,2) = 66 possible pairs, so we expect 66 times 0.2 = 13.2 edges; this run happened to produce 16. Two extremes help intuition: p = 0 gives no edges at all, p = 1 links everyone to everyone. Real social networks sit at a tiny p.

<!-- slide:21 -->
## Slide 21

Two Basic Results for G(n, p)
Social Media Analytics
Idea: both results are number of tries × chance of success. Running example: n = 11 people, p = 0.2
Expected degree c
How many friends does ONE person get?
solid = the 2 that formed
Orange person can befriend the other 10 people:
n − 1 = 10 tries
Each try succeeds with p = 0.2
Average friends = 10 × 0.2 = 2
c = (n − 1) · p = 10 × 0.2 = 2
Expected number of edges E[|E|]
How many friendships in the WHOLE network?
all 55 possible pairs
Count pairs: each of 11 people has 10 partners → 11 × 10 = 110
A–B = B–A, so ÷ 2 → 55 pairs
Each pair links with p = 0.2
Expected = 55 × 0.2 = 11
E[|E|] = C(n, 2) · p = 55 × 0.2 = 11
Check (the two results agree)
11 people × 2 friends = 22 friend-ends; each friendship has 2 ends → 22 ÷ 2 = 11 ✓
So E[|E|] = n · c / 2
Turned around: p = c / (n − 1)
Builds a random graph that matches a real network.
e.g. 51 students, 5 friends each: p = 5 / 50 = 0.1
Remember: c = average number of friends of one person; p = chance that any one pair is linked.

> **Speaker Notes:** Both results use the rule from the probability refresher: number of tries times the chance of success. We use one example throughout: n = 11 people, p = 0.2. Left: expected degree, how many friends does ONE person get? Look at the orange person. They could befriend any of the other 10 people, so there are n minus 1 = 10 tries. Each try is a coin toss that succeeds with chance 0.2. So on average 10 times 0.2 = 2 of those 10 dashed lines become real friendships, the two solid lines. That average is called c: c = (n minus 1) times p. Right: expected number of edges, how many friendships in the WHOLE network? First count the possible pairs. Each of the 11 people has 10 possible partners: 11 times 10 = 110. But that counts every pair twice, A with B and B with A, so divide by 2: 55 pairs. That is C(n, 2) = n (n minus 1) over 2. The picture shows all 55 possible pairs. Each pair becomes an edge with chance 0.2, so we expect 55 times 0.2 = 11 edges. Check, bottom left: 11 people with 2 friends each make 22 friend-ends. Every friendship has two ends, so 22 over 2 = 11 friendships. Same answer: E[|E|] = n c over 2. Bottom right: turn the first formula around to get p = c over (n minus 1). This is how we build a random graph that matches a real network. A class of 51 students with 5 friends each on average needs p = 5 over 50 = 0.1.

<!-- slide:22 -->
## Slide 22

Numerical 4: Expected Degree and Edges
Social Media Analytics
NUMERICAL
A. Random graph G(10, 0.2)
Expected degree
c = (n − 1)p = 9 × 0.2 = 1.8
Possible edges
C(10, 2) = 10 × 9 / 2 = 45
Expected edges
E[|E|] = 45 × 0.2 = 9
Check
n · c / 2 = 10 × 1.8 / 2 = 9 ✓
Each student-node expects 1.8 links; the network ≈ 9 edges.
B. Fit p to a real network
Given
n = 101 students, average c = 4
Step 1: fit p
p = c / (n − 1) = 4 / 100 = 0.04
Step 2: pairs
C(101, 2) = 101 × 100 / 2 = 5,050
Step 3: edges
E[|E|] = 5,050 × 0.04 = 202
Check: n · c / 2 = 101 × 4 / 2 = 202 ✓
Pattern: given p → compute c and edges. Given a real c → compute p = c / (n − 1).

> **Speaker Notes:** Part A: a random graph G(10, 0.2). Expected degree c = (n minus 1) p = 9 times 0.2 = 1.8. Possible edges C(10,2) = 10 times 9 over 2 = 45. Expected edges 45 times 0.2 = 9. Check with n c over 2: 10 times 1.8 over 2 = 9. Part B goes the other way: fit a random graph to real data. A class network has 101 students, and each student has 4 friends on average. Which p should a random graph use? p = c over (n minus 1) = 4 over 100 = 0.04. Then the expected number of friendships is C(101,2) = 5,050 pairs times 0.04 = 202, and the check gives 101 times 4 over 2 = 202.

<!-- slide:23 -->
## Slide 23

Giant Component and Phase Transition
Social Media Analytics
Idea: turn p up slowly from 0 and watch the network. What decides everything is the average degree c.
c < 1
tiny islands only
c ≈ 1
islands start to join
c > 1
one GIANT component
Phase transition
the sudden point where a giant component appears (like water freezing at 0 °C)
happens at c = 1 ⇔ p = 1 / (n − 1)
Why c = 1? Count who you can reach
1 hop ≈ c people, 2 hops ≈ c², h hops ≈ ch
c < 1: reach shrinks and dies out. c > 1: reach explodes.
Rule: giant component exists ⇔ c > 1. Numerical 5 shows the numbers.

> **Speaker Notes:** Imagine slowly turning p up from zero and watching the network. What matters is the average degree c. When c is below 1, each person has on average less than one friend: we see only tiny islands, pairs and small groups. Around c = 1 the islands start to join up. Above 1, suddenly one giant component appears that holds most of the nodes. This sudden change is called the phase transition, like water suddenly freezing at 0 degrees. Why exactly at c = 1? Start at one person and count how many people you can reach. After 1 hop about c people, after 2 hops c squared, after h hops c to the power h. If c is less than 1 this number shrinks every hop, so the reach dies out. If c is greater than 1 it grows every hop and soon covers most of the network. So the giant component appears when c = 1, which by c = (n minus 1) p means p = 1 over (n minus 1).

<!-- slide:24 -->
## Slide 24

Numerical 5: Where Is the Phase Transition?
Social Media Analytics
NUMERICAL
A. Critical p = 1 / (n − 1)

| n | Critical p |
| --- | --- |
| 11 | 1 / 10 = 0.1 |
| 101 | 1 / 100 = 0.01 |
| 1,001 | 1 / 1,000 = 0.001 |

B. p = 0.05: is there a giant component?
n = 11: c = 10 × 0.05 = 0.5 < 1 → no
n = 41: c = 40 × 0.05 = 2 > 1 → yes
Same p, different answers: what decides is c, not p.
C. People reached after h hops ≈ ch

| Hops h | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| c = 0.5 | 0.5 | 0.25 | 0.125 | 0.0625 | 0.031 |
| c = 2 | 2 | 4 | 8 | 16 | 32 |

c = 0.5: reach halves every hop and dies out. c = 2: reach doubles every hop and soon covers the network.

> **Speaker Notes:** Part A: the critical p for networks of different sizes, from p = 1 over (n minus 1). With 11 nodes it is 0.1, with 101 nodes 0.01, with 1,001 nodes 0.001. Bigger networks need a much smaller p, because each node has more possible partners. Part B: the same p = 0.05 in two networks. With 11 nodes, c = 10 times 0.05 = 0.5, below 1, so no giant component. With 41 nodes, c = 40 times 0.05 = 2, above 1, so yes. Same p, different answers: what decides is c, not p. Part C shows why: the number of people reached after h hops is c to the power h. With c = 0.5 it halves every hop: 0.5, 0.25, 0.125 and dies out. With c = 2 it doubles every hop: 2, 4, 8, 16, 32 and soon covers the network.

<!-- slide:25 -->
## Slide 25

Properties of Random Graphs
Social Media Analytics
1
Degree distribution
Everyone gets roughly c friends: a hump around c (Poisson). Very large degrees practically never occur → no hubs.
✗ not a power law
2
Clustering coefficient
Are two of my friends linked? Only if their own coin toss says so: chance p.
C = p = c / (n − 1)
✗ tiny
3
Average path length
Each hop multiplies the people you can reach by ≈ c, so huge networks are crossed in a few hops. e.g. n = 1,000, c = 10: ln 1000 / ln 10 = 3 hops
l ≈ ln n / ln c
✓ short
Scorecard so far, random graph: ✗ degrees ✗ clustering ✓ path length

> **Speaker Notes:** Now we score the random graph on our three tests. We use the results, not their derivations. Degree distribution: since every link is a coin toss, almost everyone ends up with roughly c friends. The distribution is a hump around c, called a Poisson distribution, and it falls off extremely fast. A person with ten times the average number of friends practically never occurs. So there are no hubs, and it is not a power law. Fail. Clustering: take two of my friends. Are they friends with each other? Only if their own coin toss says so, which happens with chance p. So the clustering coefficient C = p, which is tiny in a big network. Fail. Path length: each hop multiplies the number of people you can reach by about c, so after l hops you reach c to the power l people. Setting that equal to n and taking logs gives l approximately ln n over ln c. For 1,000 people with 10 friends each, that is 3 hops. Short. Pass. Scorecard so far: random graphs get short paths right, and nothing else.

<!-- slide:26 -->
## Slide 26

Numerical 6: Random Graph vs Facebook
Social Media Analytics
NUMERICAL
Given: n = 721,000,000 Facebook users (2011), average degree c = 190
Step 1: edge probability p (formula from slide 21)
p = c / (n − 1) = 190 / 720,999,999 ≈ 2.6 × 10−7
Meaning: two random users are friends with chance ≈ 1 in 3.8 million
Step 2: clustering C. Why is C = p? (slide 25, row 2)
Clustering asks: if two people share a friend, are they friends too?
In a random graph every pair gets its own independent coin toss; a common friend does not change it. So the chance is just p.
C = p ≈ 0.00000026
Step 3: average path length l (slide 25 row 3; hop idea from slide 23)
Each hop multiplies reach by 190: 190 → 36,100 → 6.9 M → 1.3 B
so about 4 hops reach every user
Exact: ln n = ln 721,000,000 = 20.40; ln c = ln 190 = 5.25
l ≈ ln n / ln c = 20.40 / 5.25 = 3.89 hops

|  | Random graph | Real Facebook |
| --- | --- | --- |
| Clustering | 0.00000026 | 0.14 |
| Path length | 3.89 | 4.7 |

What the comparison tells us
✓ Path length: close (3.89 vs 4.7). Chance links alone explain short paths.
✗ Clustering: 0.14 ÷ 0.00000026 ≈ 530,000 times too low. Real Facebook: 14 in 100 pairs of your friends know each other. Random version: about 1 in 3.8 million.
Why? real friends come in groups (class, office, family) and introduce each other, closing triangles. Chance has no such mechanism.
Lesson: random friendships give short paths but almost no triangles. Next: the ring lattice builds clustering in.

> **Speaker Notes:** We build a random graph that matches Facebook in 2011 and compare it with the real network. Given: n = 721 million users, average degree c = 190. Step 1, edge probability. From slide 21, c = (n minus 1) p, turned around: p = c over (n minus 1) = 190 over 720,999,999, about 2.6 times 10 to the minus 7. In words: any two random users are friends with a chance of about 1 in 3.8 million. Step 2, clustering. Why is capital C equal to p? We saw it on slide 25, row 2. Clustering asks: if two people share a friend, how likely are they to be friends themselves? In a random graph every pair gets its own independent coin toss. Having a friend in common does not change that toss. So the chance that two of my friends are linked is just p. C = p = 0.00000026. Step 3, path length, slide 25 row 3, built on the hop-counting idea of slide 23. Each hop multiplies the number of people you can reach by about c = 190: 190 after one hop, 36,100 after two, 6.9 million after three, 1.3 billion after four, which is more than all of Facebook. So everyone is reached in about 4 hops. The exact formula: l = ln n over ln c = 20.40 over 5.25 = 3.89 hops. Compare: path length 3.89 against the real 4.7: close. Clustering 0.00000026 against the real 0.14: about 530,000 times too low. What does that tell us? On real Facebook, pick two of your friends: 14 times in 100 they know each other. In the random version, about once in 3.8 million. Real friendships form in groups, classmates, colleagues, family, and friends introduce friends, which closes triangles. Pure chance has no such mechanism. So the random graph explains short paths but not clustering. We need a model that builds clustering in: the ring lattice, next.

<!-- slide:27 -->
## Slide 27

Social Media Analytics
03
Regular Ring Lattice
Friends only among neighbours

> **Speaker Notes:** Our second model goes to the opposite extreme from pure chance: a perfectly orderly network where everyone befriends only their nearby neighbours. Does order give us the clustering that chance could not?

<!-- slide:28 -->
## Slide 28

Regular Ring Lattice
Social Media Analytics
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
n = 10, c = 4: 2 nearest neighbours each side
orange = v1 and its 4 friends
green = pairs of v1's friends who are friends
Ring lattice: nodes on a circle; each linked to its c/2 nearest neighbours on each side (villagers who know only nearby families)
1
Clustering: count it for v1
high ✓
Same definition as Session 5: linked friend-pairs ÷ all friend-pairs
v1's 4 friends → 6 pairs; linked (green): v9–v10, v10–v2, v2–v3 → 3
C(v1) = 3 / 6 = 0.5
Every node sees the same picture → network C = 0.5: half of everyone's friend-pairs are friends.
2
Path length: l ≈ n / (2c) like passing a note house to house down a street
long ✗
Step 1: typical distance
Farthest = opposite side: n/2 steps (v1 → v6 = 5).
Average ≈ halfway: n/4 steps
Step 2: jump per hop
You only know people up to c/2 steps away (c = 4: v1 → v3).
One hop ≤ c/2 steps
Step 3: hops = distance ÷ jump
(n/4) ÷ (c/2) = n / (2c)
like 20 m with 2 m strides = 10 strides
Example: n = 1,000, c = 10 → typical pair 250 steps apart ÷ 5 per hop = 50 hops (random graph: 3). Double the people → double the hops.
3 Degrees: all exactly c → no hubs ✗
Opposite of the random graph: great clustering, slow to cross.

> **Speaker Notes:** The random graph failed on clustering. Watts and Strogatz started from the opposite extreme: a perfectly regular network. Place n nodes on a circle and link each node to its c over 2 nearest neighbours on each side. Here n = 10 and c = 4: v1 is linked to v2 and v3 on one side and v10 and v9 on the other. Everyone has exactly c friends, like villagers who know only the families living close by. Clustering: same definition as Session 5, linked friend-pairs divided by all friend-pairs. v1's four friends form 6 pairs; 3 of them are linked, the green lines. So C(v1) = 3 over 6 = 0.5. Every node sees the same picture, so the network's clustering is 0.5: half of everyone's friend-pairs know each other. High. Path length. Think of passing a note house to house down a village street. You can only hand it to people near you. Step 1, how far apart is a typical pair? In our ring of 10, the farthest anyone can be from v1 is the opposite side, v6, 5 steps either way: that is n over 2. Others are closer, from 1 step up to n over 2, so on average a pair is about halfway, n over 4 steps apart. Step 2, how far can one hop jump? Each person knows people up to c over 2 steps away; with c = 4, v1 knows v2 and v3, so one hop moves at most 2 steps. Step 3, hops = distance divided by jump size, like strides: a shop 20 metres away with 2-metre strides takes 10 strides. So hops = n over 4 divided by c over 2 = n over 2c. Example: 1,000 people with c = 10. A typical pair is 250 steps apart; one hop covers 5 steps; 250 over 5 = 50 hops. A random graph of the same size needs only 3. And it gets worse as the network grows: double the people, double the hops. Real networks stay at 4 to 6 hops at any size. That is why it is marked long. Note: n over 2c is a rough estimate for big networks; use the 1,000-node example rather than the small picture. Degrees: everyone has exactly c, so no hubs. The lattice is the opposite of the random graph: great clustering, but slow to cross. For interest: Watts and Strogatz showed that turning just a few edges into random long-distance shortcuts keeps the clustering and makes paths short; that is called the small-world model. We will not go into its details.

<!-- slide:29 -->
## Slide 29

Numerical 7: Ring Lattice
Social Media Analytics
NUMERICAL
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
green = links between v1's neighbours
A. Local clustering of v1 (n = 10, c = 4), by counting
Step 1: neighbours v9, v10, v2, v3 → C(4, 2) = 6 pairs
Step 2: linked if ≤ 2 steps apart round the ring

| Pair | Steps apart | Linked? | Pair | Steps |
| --- | --- | --- | --- | --- |
| v9, v10 | 1 | ✓ yes | v9, v2 | 3 ✗ |
| v10, v2 | 2 | ✓ yes | v10, v3 | 3 ✗ |
| v2, v3 | 1 | ✓ yes | v9, v3 | 4 ✗ |

Step 3: C(v1) = linked pairs / all pairs = 3 / 6 = 0.5
Every node has the same pattern of neighbours, so all 10 nodes have 0.5 → network clustering C = 0.5
B. Path length for n = 1,000, c = 10
Lattice: l ≈ n / (2c) = 1000 / 20 = 50 hops Random graph: ln 1000 / ln 10 = 6.908 / 2.303 = 3 hops

> **Speaker Notes:** Part A: find the local clustering of v1 in the ring with n = 10, c = 4, by counting, using the Session 5 definition. Step 1: v1's neighbours are v2, v3, v10 and v9: four neighbours, so there are C(4,2) = 6 pairs of neighbours. Step 2: check each pair. Two nodes are linked when they are at most 2 steps apart around the ring. v9–v10 is 1 step: linked. v10–v2 is 2 steps: linked. v2–v3 is 1 step: linked. v9–v2 is 3 steps, v10–v3 is 3 steps, v9–v3 is 4 steps: not linked. Step 3: 3 linked pairs out of 6 gives C(v1) = 0.5. Every node on the ring has exactly the same pattern, so every node has 0.5, and the clustering of the whole network is 0.5. Part B: a big lattice with n = 1,000 and c = 10 has path length about 1,000 over 20 = 50 hops. A random graph with the same n and c needs only ln 1000 over ln 10 = 3 hops. The lattice is clustered but its paths are far too long.

<!-- slide:30 -->
## Slide 30

Social Media Analytics
04
Preferential Attachment
The rich get richer

> **Speaker Notes:** Barabási and Albert, 1999. The first model that produces hubs and a power law, using growth plus a preference for popular nodes.

<!-- slide:31 -->
## Slide 31

The Preferential Attachment (BA) Model
Social Media Analytics
Idea: the rich get richer: popular people attract new friends faster.
A NEWCOMER LINKS TO NODE vᵢ WITH PROBABILITY
P(vi) =
di
Σj dj
degree of vᵢ ÷ sum of all degrees
Two ingredients
Growth: new nodes keep arriving
Preference: links go to already-popular nodes
Real life
popular YouTubers gain followers faster; highly cited papers get cited more
Algorithm
1
Start with m0 nodes, each with degree ≥ 1
2
Add ONE new node
3
Link it to m existing nodes, each chosen with probability di / Σ dj
4
Repeat for t time steps
Key: twice the friends → twice the chance of the next friend. Remove either ingredient and hubs no longer form.

> **Speaker Notes:** Barabási and Albert, 1999. The first two models never produce hubs. This one does, with two ingredients. Growth: the network is not fixed; new nodes keep arriving, one at a time. Preference: each newcomer makes m links, and it prefers popular nodes. The chance of linking to node v_i is v_i's degree divided by the sum of all degrees. A node with twice the friends is twice as likely to get the next one. Algorithm: start with a small network of m-zero nodes. Add one new node. Link it to m existing nodes, each chosen with probability d_i over the sum of degrees. Repeat for t time steps. Real life: a popular YouTuber gains followers faster than a new one; a highly cited paper gets cited even more; a busy web page attracts more links. The rich get richer. Remove either ingredient and hubs no longer form.

<!-- slide:32 -->
## Slide 32

Numerical 8: Rich Get Richer
Social Media Analytics
NUMERICAL
Step 1: E arrives (m = 1). Sum of degrees = 8
A
B
C
D

| Node | d | P = d / Σd |
| --- | --- | --- |
| A | 3 | 3/8 = 0.375 |
| B | 2 | 2/8 = 0.250 |
| C | 2 | 2/8 = 0.250 |
| D | 1 | 1/8 = 0.125 |
| Sum | 8 | 1.000 ✓ |

Step 2: E linked to A; F arrives. Sum = 10
A
B
C
D
E

| Node | d | P = d / Σd |
| --- | --- | --- |
| A | 4 | 4/10 = 0.40 |
| B | 2 | 2/10 = 0.20 |
| C | 2 | 2/10 = 0.20 |
| D | 1 | 1/10 = 0.10 |
| E | 1 | 1/10 = 0.10 |
| Sum | 10 | 1.00 ✓ |

Rich get richer: A's chance rose from 0.375 → 0.40 while D's fell from 0.125 → 0.10.
Each link A wins makes its next link more likely: this is how hubs form.

> **Speaker Notes:** Start with 4 nodes and edges A–B, A–C, A–D and B–C. Degrees: A 3, B 2, C 2, D 1. Sum of degrees 8. New node E arrives with m = 1 link. Its probabilities: A 3 over 8 = 0.375, B and C 2 over 8 = 0.25 each, D 1 over 8 = 0.125. They add to 1. Suppose E links to A, the most likely choice. Update: A now has degree 4, E has degree 1, and the sum of degrees is 10. Now F arrives. A's chance is 4 over 10 = 0.40, up from 0.375. D's chance fell from 0.125 to 0.10. Each link A wins makes its next link more likely. Repeat this thousands of times and a few early, lucky nodes become hubs.

<!-- slide:33 -->
## Slide 33

Properties of Preferential Attachment
Social Media Analytics
1
Degree distribution
Rich get richer creates a few huge hubs and very many small nodes: a power law with b = 3
P(d) ∝ 1 / d³
✓ power law
2
Clustering coefficient
Newcomers link to hubs, not to each other's friends, so few triangles form. Low, and it shrinks as the network grows.
✗ too low
3
Average path length
Hubs act as shortcuts: almost everyone is a hop or two from a hub. Even shorter than a random graph.
✓ very short
∝ means "proportional to": P(d) = constant × 1/d³
Scorecard, pref. attachment: ✓ degrees ✗ clustering ✓ path length

> **Speaker Notes:** Scoring preferential attachment on our three tests. We use the results; their derivations are beyond this course. Degree distribution: the rich-get-richer rule produces a power law with exponent b = 3: the share of nodes with degree d falls like 1 over d cubed. Hubs appear, exactly as in real networks. Pass. Clustering: newcomers link to hubs, not to each other's friends, so few triangles form. The clustering coefficient is low, and it shrinks further as the network grows. Fail. Path length: the hubs act as shortcuts; almost everyone is one or two hops from a hub, so paths are even shorter than in a random graph. Pass. Scorecard: degrees pass, clustering fails, path length passes.

<!-- slide:34 -->
## Slide 34

Summary: No Single Model Wins
Social Media Analytics

| Real-world property | Random graph | Ring lattice | Pref. attachment |
| --- | --- | --- | --- |
| Power-law degrees (hubs) | ✗ bell-shaped | ✗ all exactly c | ✓ power law |
| High clustering | ✗ C = p, tiny | ✓ high | ✗ low, shrinks |
| Short path length | ✓ ln n / ln c | ✗ n / (2c), long | ✓ hubs |

Random graph
Links by pure chance.
Gets: short paths only.
Ring lattice
Friends only among neighbours.
Gets: clustering only.
Preferential attachment
Popularity attracts links.
Gets: hubs + short paths.
Big picture: each model explains a different piece; none gets all three. Real networks need ideas from all three: chance (short paths), neighbourhoods (clustering), popularity (hubs).

> **Speaker Notes:** The completed scorecard. Random graph: links by pure chance. It gets short paths, but degrees are bell-shaped with no hubs and clustering equals p, which is tiny. Ring lattice: everyone befriends only nearby neighbours. It has high clustering, but paths are long and everyone has exactly c friends, so no hubs. Preferential attachment: newcomers prefer popular nodes. It produces hubs and a power law and very short paths, but clustering is low and shrinks as the network grows. Each model explains a different piece and none reproduces all three properties: chance gives short paths, neighbourhoods give clustering, popularity gives hubs. Real networks need ideas from all three, and researchers have proposed many combined models.

<!-- slide:35 -->
## Slide 35

> **Speaker Notes:** This picture shows why a random graph has no hubs. Both charts answer the same question: what share of people have k friends?
[Point to the left chart] This is a random graph where people have 10 friends on average. Every friendship is a coin toss, so almost everyone ends up close to the average. The bars rise to a peak around 10 friends and fall away on both sides, like a bell. That is why we call it bell-shaped.
[Point to the red note] Look how fast the right side drops. About 0.2% of people have 20 friends, only twice the average. Thirty friends happens to about 1 person in 6 million. So in a random graph, nobody is a celebrity. There are no hubs.
[Point to the right chart] This is what real networks look like, a power law. The tallest bar is on the far left, because most people have very few friends. Then the bars fall slowly into a long, thin tail.
[Point to the green zoom box] If we zoom into that tail, it never quite reaches zero. There are still people with 50 or even 100 friends. Those are the hubs: the influencers and popular accounts.
[Summary] So in a random graph almost everyone is average, while in a real network most people are small but a few are giants. That is why the random graph gets a cross for hubs.

<!-- slide:36 -->
## Slide 36

Cheat Sheet: Formulas to Remember
Social Media Analytics

| Topic | Formula | Remember |
| --- | --- | --- |
| Degree distribution | pk = (# nodes with degree k) / n | Σ pk = 1; avg degree = Σ k·pk = 2m/n |
| Power law | pk = a · k−b | doubling k divides pk by 2b |
| Log-log test | ln pk = −b · ln k + ln a | straight line; slope = −b; a = p1 |
| Path length | l = (sum of pair distances) / C(n, 2) | diameter = largest distance |
| Random graph | c = (n − 1)p; E[\|E\|] = C(n, 2) · p | fit: p = c / (n − 1) |
| Phase transition | giant component ⇔ c > 1 | critical p = 1 / (n − 1) |
| Random graph | C = p; l ≈ ln n / ln c | no hubs, tiny clustering |
| Ring lattice | C = linked ÷ all friend-pairs = 0.5 (c = 4); l ≈ n / (2c) | high clustering, long paths |
| Pref. attachment | P(vi) = di / Σ dj; P(d) ∝ 1/d³ | rich get richer → hubs |


> **Speaker Notes:** Every formula used in today's numericals, in one place, in the order we met them. Use this slide for revision.

<!-- slide:37 -->
## Slide 37

Practice Problems: Try It Yourself
Social Media Analytics
Q1
A random graph G(21, 0.1): find the expected degree and the expected number of edges. Is there a giant component?
like Numericals 4, 5
Q2
Two points of a power law: p1 = 0.6 and p3 = 0.0667. Find the exponent b.
like Numerical 2
Q3
A ring lattice has n = 2,000 nodes and c = 10. Estimate its average path length and compare with a random graph of the same n and c.
like Numerical 7B
Q4
Degrees are A = 5, B = 3, C = 1, D = 1. A new node makes one preferential link. Find each node's probability.
like Numerical 8
Q5
A random graph has n = 10,000 nodes and average degree c = 20. Estimate its clustering and average path length.
like Numerical 6
Time: 10–15 minutes. Full step-by-step solutions on the next two slides.

> **Speaker Notes:** Give the class 10 to 15 minutes. Each question matches one numerical from today. Q1 uses the random-graph formulas and the phase transition. Q2 is the log-log slope. Q3 is the ring lattice path length. Q4 is preferential attachment. Q5 fits a random graph and checks its clustering and path length. Solutions follow on the next two slides.

<!-- slide:38 -->
## Slide 38

Practice Solutions: Q1 to Q3
Social Media Analytics
Q1
G(21, 0.1)
c = (n − 1)p = 20 × 0.1 = 2
C(21, 2) = 21 × 20 / 2 = 210
E[|E|] = 210 × 0.1 = 21 edges
check: n·c/2 = 21 × 2 / 2 = 21 ✓
c = 2 > 1 → giant component: yes
Q2
Exponent b
ln p1 = ln 0.6 = −0.511; ln 1 = 0
ln p3 = ln 0.0667 = −2.708; ln 3 = 1.099
slope = (−2.708 + 0.511) / (1.099 − 0)
= −2.197 / 1.099 = −2
slope = −b → b = 2
Q3
Ring lattice n = 2,000, c = 10
Lattice: typical pair 2000 / 4 = 500 steps apart; one hop ≤ c/2 = 5 steps → l ≈ n / (2c) = 2000 / 20 = 100 hops
Random graph: l ≈ ln n / ln c = ln 2000 / ln 10 = 7.601 / 2.303 = 3.30 hops
The lattice needs about 30 times more hops: clustered, but slow to cross.

> **Speaker Notes:** Q1: c = (n minus 1) p = 20 times 0.1 = 2. C(21,2) = 21 times 20 over 2 = 210 possible edges, times 0.1 = 21 expected edges. Check: n c over 2 = 21 times 2 over 2 = 21. Since c = 2 is greater than 1, there is a giant component. Q2: take ln. ln 0.6 = minus 0.511, ln 0.0667 = minus 2.708, ln 1 = 0, ln 3 = 1.099. Slope = (minus 2.708 plus 0.511) over (1.099 minus 0) = minus 2.197 over 1.099 = minus 2, so b = 2. Q3: ring lattice path length l is about n over 2c = 2,000 over 20 = 100 hops. A typical pair is 500 steps apart and each hop covers 5 steps. A random graph with the same n and c: ln 2,000 over ln 10 = 7.601 over 2.303 = 3.30 hops. The lattice needs about 30 times more hops.

<!-- slide:39 -->
## Slide 39

Practice Solutions: Q4 and Q5
Social Media Analytics
Q4
Preferential attachment
Σ d = 5 + 3 + 1 + 1 = 10

| Node | d | P = d / 10 |
| --- | --- | --- |
| A | 5 | 0.5 |
| B | 3 | 0.3 |
| C | 1 | 0.1 |
| D | 1 | 0.1 |
| Sum | 10 | 1.0 ✓ |

Q5
n = 10,000, c = 20
Step 1: fit p
p = c / (n − 1) = 20 / 9,999 = 0.002
Step 2: clustering
C = p = 0.002
Step 3: path length
ln 10,000 = 9.210; ln 20 = 2.996
l ≈ 9.210 / 2.996 = 3.07 hops
Answers at a glance
Q1 c = 2, 21 edges, giant component yes · Q2 b = 2 · Q3 lattice 100 hops vs random 3.30
Q4 0.5, 0.3, 0.1, 0.1 · Q5 C = 0.002, l ≈ 3.07 hops

> **Speaker Notes:** Q4: sum of degrees = 5 + 3 + 1 + 1 = 10. Divide each degree by 10: A 0.5, B 0.3, C 0.1, D 0.1. They add to 1. A, with half of all the degree, gets half the chance: rich get richer. Q5: fit p = c over (n minus 1) = 20 over 9,999 = 0.002. Clustering of a random graph is C = p = 0.002. Path length: ln 10,000 = 9.210, ln 20 = 2.996, so l is about 9.210 over 2.996 = 3.07 hops. Short paths, but almost no clustering: exactly the random-graph pattern.
