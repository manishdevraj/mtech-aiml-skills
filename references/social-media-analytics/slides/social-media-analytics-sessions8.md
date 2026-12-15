---
subject: social-media-analytics
source_type: slides
original_file: "raw_sources/social-media-analytics/sem3/Social media analytics sessions8.pdf"
sha256: 0f2d8f6b8467a11f2e6f313adb32cec22424f807d25d8e996c892ad0d351aa93
page_count: 3
---

# Social media analytics sessions8

## [Slide 1]

Social Media Companion
Session 06 · Sentiment Mining
SOCIAL MEDIA ANALYTICS
Sentiment Mining
Reading the mood: lexicon vs machine-learning sentiment, why aggregate beats
individual, and the sarcasm and context limits.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
Reading the mood
Now the content lens. Sentiment mining (or opinion mining) automatically labels the feeling
in text: is a post positive, negative, or neutral about something? Aggregated over thousands
of posts, it reveals the mood of a conversation — how people feel about a product, a brand, or
an event.
2
Two approaches
There are two main methods. Lexicon-based: use a dictionary of words tagged with sentiment
(“great” = +, “terrible” = −) and add up the scores in a post. It is simple and needs no
training, but is rigid. Machine-learning: train a classifier on labelled examples (posts marked
positive/negative) so it learns sentiment from context. Modern models handle nuance far better
than a fixed word list.
Figure 1: Sentiment mining labels the feeling in text. Read left to right.
3
Aggregate, not individual
Sentiment mining shines in aggregate. Any single post’s label may be wrong, but averaged
over thousands, the overall mood is informative and robust. “60% positive, up from 40% last
week” is a useful signal even if individual labels are noisy. The power is in the trend and the
proportions, not any one classification.
1

## [Slide 2]

Social Media Companion
Session 06 · Sentiment Mining
Figure 2: Aggregate sentiment reveals the mood of a conversation.
✎Worked example: Lexicon vs context
Take “This phone is sick!”. A lexicon might tag “sick” as negative (illness), getting it
wrong — here “sick” means great. A machine-learning model trained on real posts has
seen “sick” used as praise and labels it positive. Context flips the meaning, which is
exactly where rigid word lists fail and learned models win.
☞The intuition
A lexicon is like judging a sentence by looking up each word’s mood in a fixed dictionary
— fast, but blind to how words combine. A learned model is like a reader who has seen
thousands of real posts and understands tone, slang and context. For messy social text,
the experienced reader wins.
⋆Everyday picture
Brands watch sentiment dashboards during a product launch; analysts track public mood
around an election or a crisis. When a news story says “online reaction was overwhelmingly
negative”, that figure almost certainly came from aggregate sentiment mining over many
posts.
✗Watch out
Sentiment mining struggles with sarcasm (“oh great, another update”), irony, context,
and mixed feelings in one post. Accuracy varies a lot by domain and language. So trust
the aggregate trend, treat individual labels as noisy, and be wary of over-precise claims.
“Exactly 73.4% positive” implies a certainty the method does not have.
✓Key takeaway
Sentiment mining labels text as positive/negative/neutral to reveal a conversation’s
mood. Lexicon-based sums word sentiments (simple, rigid); machine-learning learns
2

## [Slide 3]

Social Media Companion
Session 06 · Sentiment Mining
from context (handles nuance; worked: “sick” = praise). Its power is in the aggregate
trend, not single labels. It struggles with sarcasm, context and domain shifts — trust
proportions and trends, not over-precise numbers.
3
