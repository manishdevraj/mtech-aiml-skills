---
subject: social-media-analytics
source_type: past_papers
original_file: "raw_sources/social-media-analytics/electives/Past Question Papers/SMA - Sep 2026 - Endsem Regular Set 1.pdf"
sha256: 16a5712d75b04789f9e5d00f9c234860084e4641be12852a7ca18f4ecd342caf
page_count: 6
---

# SMA - Sep 2026 - Endsem Regular Set 1

## [Page 1]

Birla Institute of Technology & Science, Pilani
Work Integrated Learning Programmes Division
Second Semester 2025-2026

End-Semester Test
(EC-3 Regular)

Course No. ​
​
:  S2-25_AIMLCZG522
Course Title ​ ​
:  Social Media Analytics
Nature of Exam ​
: Open Book
Weightage ​
​
:40%
Duration ​
​
:
Date of Exam ​​
:
Note to Students:
1.​
Please follow all the Instructions to Candidates given on the cover page of the answer book.
2.​
All parts of a question should be answered consecutively. Each answer should start from a fresh page.
3.​
Assumptions made if any, should be stated clearly at the beginning of your answer.




### Q1 [8M]
Answer the following questions. Each question carries 1 mark.               [8 marks]
(a)​A new company wants to compete with an established competitor and increase the market
share of its product or technology using its customer network. What strategy should the
company adopt?


(b)​In large sparse networks, why can accuracy be a misleading metric for link prediction?
(c)​ You need to model the spread of a novel COVID-19-like virus using an epidemic cascade
model. Which model is most appropriate? Give reason for your answer
(d)​A social network starts as a regular ring in which each user is connected to nearby users. A
small number of connections are then randomly rewired. The resulting network has
significantly shorter paths between users while retaining relatively high local clustering.
Identify the network model that best explains this network.
(e)​In Ratio Cut, the degree of each node is directly used to normalize the cut value. (T/F)
(f)​ Node u has two neighbors: one adopts strategy B and the other adopts strategy AB. The
payoff parameters are a=4, b=3, and c=2. If node u selects strategy AB, calculate its total
payoff.
A link prediction model is evaluated on a social network. Refer the confusion matrix
to answer the following questions:
(g)​What is the total number of actual non-edges in the dataset?
(h)​How many edges were predicted as non-edges by the model?

## [Page 2]

### Q2 [4M]
Answer the following questions. Each question carries 2 marks.                          [4 Marks]
(a)​An epidemic is spreading in your town. According to official information, an infected
person infects a new person with a probability of 0.05, and, on average, each person comes
into contact with 22 other people. Will the epidemic die out? Give reason

(b)​You are a researcher asked to model the spread of a coronavirus using the SIS
(Susceptible-Infected-Susceptible) model. Let: I = number of infected people, S = number of
susceptible people, β = infection/transmission rate, γ = recovery rate, and N=S+I = total
population. Derive dI/dS

### Q3a
nswer the following questions. Each question carries 3 marks.  ​ ​
[9 Marks]

(a)​Consider the following social network. The connections in the network are:
A–B, A–C, B–C, B–D, C–D, D–E.
Node A is initially active, while nodes B, C, D, and E are initially inactive. Assume that all
neighboring nodes have equal influence on one another. The activation thresholds of the
nodes are given below:
θB = 0.3​
θC = 0.5​
θD = 0.6​
θE = 0.5
According to the Linear Threshold Model, an inactive node becomes active when the
fraction of its active neighbors is greater than or equal to its threshold.
I.​
Determine which nodes become active in the first round. ​ ​
​
[1 marks]
II.​
Continue the activation process until no further nodes become active.​
[2 marks]
(b) Consider an undirected social network with the following edges:
A–B, A–C, B–C, B–D, C–E, D–E
Using the Katz similarity measure for link prediction, calculate the Katz similarity between
nodes D and C for β=0.1. Calculate the Katz similarity K(D,C).
(c ) A network is generated using a model in which each possible pair of nodes is connected
independently with probability p. Initially, n=100 and p=0.05. Suppose the edge probability
is increased from 0.05 to 0.10, while n remains unchanged. Without generating the network,
determine how the following quantities are expected to change:
1.​ Expected number of edges.
2.​ Expected average degree.
3.​ Network density.



### Q4
Consider a social network in which each individual chooses between two competing
technologies, A and B. An individual's payoff from adopting a technology depends on the number
of neighbors adopting the same technology.​ ​
​
​
​
​
[4 MARKS]

## [Page 3]

The payoffs are given by:
A​=3+2nA​
B​=5+nB​
where nA​ and nB​ are the numbers of neighbors adopting A and B, respectively. An individual
has 6 neighbors.
I.​
Derive the minimum number of A-adopting neighbors required for the individual to
prefer A.​
​
​
​
​
​
​
​

II.​
If 4 of the individual's neighbors adopt A and the remaining 2 adopt B, determine
the individual's preferred technology.

### Q5
Answer the following questions. Each question carries 5 marks.​ ​
[15 Marks]
(a) Consider the following undirected social network and its corresponding dendrogram.

I.​
Calculate the connection probability associated with each internal node of the given
dendrogram.​ ​
​
​
​
​
​
​
[3 marks]
II.​
Consider A−D and C–F as potential links that is currently absent from the network.
Calculate the probability of formation of the link A−D and C–F.​
[2 marks]
(b)  Consider the following undirected social network with 8 nodes. The network contains 12 edges
and is divided into the following two possible community structures:
Partition P₁:
C1​={A,B,C,D},C2​={E,F,G,H}
Partition P₂:
C1​={A,B,C},C2​={D,E,F},C3​={G,H}
The numbers of internal edges and the sum of degrees for each community are given below:
Partition
Community
Internal edges
Sum of degrees
(P_1)
(C_1)
5
13
(P_1)
(C_2)
5
13

## [Page 4]

(P_2)
(C_1)
3
8
(P_2)
(C_2)
3
8
(P_2)
(C_3)
1
5

The total number of edges in the network is 12.
answer the following:
(i) Calculate the modularity Q(P1​) of the first partition. [2 Marks]
(ii) Calculate the modularity Q(P2​) of the second partition. [2 Marks]
(iii) Which partition would be preferred according to modularity maximization? Give a brief
justification.[1 Marks]


(c)  Consider the undirected social network described below. Solid edges represent the actual edges
in the network, while dotted edges represent edges predicted by a link prediction algorithm. Using
this information, determine the following: TP, TN, FP, FN, Accuracy, Precision, and Recall. (5
Marks)
Nodes: A,B,C,D,E,F
Actual edges :
(A,B), (A,C), (B,C), (B,D), (C,D), (D,E), (E,F)
Predicted edges :
(A,B), (A,C), (B,D), (C,E), (D,F), (A,F)

## [Page 5]


<!-- vision-ocr -->
*(The provided image is entirely blank. No text or questions are present to transcribe.)*
<!-- /vision-ocr -->

## [Page 6]


<!-- vision-ocr -->
*(The provided image is entirely blank. No text or questions are present to transcribe.)*
<!-- /vision-ocr -->

