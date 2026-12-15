---
source: CS-4 Advancements in LLM Architecture_numerical examples.pptx
course: llm-for-genai
kind: slides
module: unspecified
total_slides: 15
ingested_at: 2026-12-15
---

# CS-4 Advancements in LLM Architecture_numerical examples

<!-- slide:1 -->
## Slide 1

Dr. Prasad Ramanathan
Large Language Models for Generative AI
AIML* ZG536
CS4 - Adv. in LLM Architecture –
Numerical Examples

<!-- slide:2 -->
## Slide 2

Attention: Numerical Examples

<!-- slide:3 -->
## Slide 3

Example: Self-Attention Computation…1/5

<!-- slide:4 -->
## Slide 4

Example: Self-Attention Computation…2/5

<!-- slide:5 -->
## Slide 5

Example: Self-Attention Computation…3/5

<!-- slide:6 -->
## Slide 6

Example: Self-Attention Computation…3b/5
Cats Query: z = [z₁, z₂, z₃] = [0.71, 0.00, 0.71]
eat Query: z = [z₁, z₂, z₃] = [0.71, 0.71, 1.41]
fish Query: z = [z₁, z₂, z₃] = [1.41, 0.71, 2.12]
z₁, z₂, z₃ = one Query's scores against the Cats, eat and fish Keys. Each Query has its own row.
For one Query's row of scores z = [z₁, z₂, …, zₙ], the softmax formula is:
softmax(zi) = ezᵢ / Σj=1..n ezⱼ = ezᵢ / (ez₁ + ez₂ + … + ezₙ)
Cats → Cats: softmax(z₁) = ez₁ / (ez₁ + ez₂ + ez₃) = e0.71 / (e0.71 + e0.00 + e0.71) = 2.03 / 5.06 = 0.40
Cats → eat: softmax(z₂) = ez₂ / (ez₁ + ez₂ + ez₃) = e0.00 / (e0.71 + e0.00 + e0.71) = 1.00 / 5.06 = 0.20
Cats → fish: softmax(z₃) = ez₃ / (ez₁ + ez₂ + ez₃) = e0.71 / (e0.71 + e0.00 + e0.71) = 2.03 / 5.06 = 0.40
Repeat for the eat and fish rows to get the full matrix.

|  | k_Cats (z₁) | k_eat(z₂) | k_fish (z₃) |
| --- | --- | --- | --- |
| q_Cats | 0.71 | 0.00 | 0.71 |
| q_eat | 0.71 | 0.71 | 1.41 |
| q_fish | 1.41 | 0.71 | 2.12 |

<!-- slide:7 -->
## Slide 7

Example: Self-Attention Computation…4/5

| Token | Pays attention to Cats | Pays attention to eat | Pays attention to fish | Row Sum |
| --- | --- | --- | --- | --- |
| Cats | 0.40 | 0.20 | 0.40 | 1.00 |
| eat | 0.25 | 0.25 | 0.50 | 1.00 |
| fish | 0.28 | 0.14 | 0.58 | 1.00 |

<!-- slide:8 -->
## Slide 8

Example: Self-Attention Computation…5/5

<!-- slide:9 -->
## Slide 9

Example: Multi-head attention…1/7

<!-- slide:10 -->
## Slide 10

Example: Multi-head attention…2/7

<!-- slide:11 -->
## Slide 11

Example: Multi-head attention…3/7

<!-- slide:12 -->
## Slide 12

Example: Multi-head attention…4/7

<!-- slide:13 -->
## Slide 13

Example: Multi-head attention…5/7

<!-- slide:14 -->
## Slide 14

Example: Multi-head attention…6/7

<!-- slide:15 -->
## Slide 15

Example: Multi-head attention…7/7
