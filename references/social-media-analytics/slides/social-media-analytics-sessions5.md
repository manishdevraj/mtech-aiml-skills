---
subject: social-media-analytics
source_type: slides
original_file: "raw_sources/social-media-analytics/sem3/Social media analytics sessions5.pdf"
sha256: 09f36a3bbc13c5f17c208c276b9d38a91576fe4232daaa60e5d06c964425c9b4
page_count: 3
---

# Social media analytics sessions5

## [Slide 1]

Social Media Companion
Session 05 · Influence Diffusion
SOCIAL MEDIA ANALYTICS
Influence & Diffusion
How things spread: cascades, the reproduction number R, influence maximisation by
seeding, and why real spread is messier.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
How things spread
The dynamics lens asks: how does a post, rumour or trend spread through a network? Diffusion
is the process; influence is the power of some nodes to trigger it. Understanding spread is how
you explain virality, plan a campaign, or slow down misinformation.
2
Cascades and the reproduction number
Spread works by cascade: a few seed nodes share something, some of their neighbours adopt
and re-share, those neighbours’ neighbours adopt, and so on. Whether it takes off depends on
the reproduction number R: the average number of new adopters each adopter creates. If
R > 1, each wave is bigger than the last and it goes viral; if R < 1, it dies out. This is the
same maths as epidemics (the SIR model).
Figure 1: Diffusion: how information cascades through a network. Read left to right.
3
Who to seed
Because spread starts from seeds, who you seed matters enormously. Seeding a few well-chosen
influential nodes (by the right centrality) can ignite a cascade that reaches far more people
than seeding many random nodes. This is influence maximisation: pick the small set of seeds
that maximises eventual reach. It is why campaigns court a handful of key influencers rather
than buying scattered ads.
1

## [Slide 2]

Social Media Companion
Session 05 · Influence Diffusion
Figure 2: Spread depends on the reproduction number R: below 1 it dies, above 1 it goes viral.
✎Worked example: Above or below one
Suppose each adopter, on average, convinces R = 1.5 new people. Starting from 10 seeds:
wave two is 15, wave three ≈23, wave four ≈34 — growing. The cascade is viral. Now
suppose R = 0.8: 10 →8 →6.4 →. . ., shrinking to nothing. The same content, the same
network, but crossing R = 1 is the difference between a flop and a phenomenon.
☞The intuition
Diffusion is like a fire. Seeds are the first sparks; the network is the fuel. Whether it
becomes a wildfire depends on how readily each burning patch ignites its neighbours —
that is R. Dry, connected fuel (an engaged, well-linked community) with R > 1 blazes;
damp or sparse fuel with R < 1 fizzles.
⋆Everyday picture
This explains why most posts flop and a rare few explode: the explosive ones happened to
cross R > 1, often by catching an influential early sharer. It also guides interventions: to
slow misinformation, you push its R below 1 — by slowing resharing, warning users, or
removing a few key spreaders.
✗Watch out
Real diffusion is messier than the simple model. R is not fixed — it changes with time,
content, and who shares. Social spread also has thresholds: some people only adopt
after several friends do (complex contagion), unlike a disease. And platform algorithms
hugely shape what spreads, so “organic” virality and algorithmic amplification are tangled
together.
2

## [Slide 3]

Social Media Companion
Session 05 · Influence Diffusion
✓Key takeaway
Diffusion is how content cascades from seeds through the network; influence is the
power to trigger it. Spread takes off when the reproduction number R > 1 (each adopter
makes >1 new adopter) and dies when R < 1 — the SIR/epidemic maths (worked: R=1.5
grows, R=0.8 shrinks). Influence maximisation picks the best seeds. Real R varies,
has thresholds, and is shaped by platform algorithms.
3
