---
subject: social-media-analytics
source_type: slides
original_file: "raw_sources/social-media-analytics/sem3/Social media analytics sessions6.pdf"
sha256: 2a7fa07cb9baa18702e3ef27255726c413b9b6210787211a5d7b849d34e15d35
page_count: 3
---

# Social media analytics sessions6

## [Slide 1]

Social Media Companion
Session 08 · Trend Detection
SOCIAL MEDIA ANALYTICS
Trend Detection
What is spiking right now: bursts above a baseline, why popularity is not trendiness,
and why trends are noisy and gameable.
Companion reader · Read beside the slides
How to use this companion. Colour boxes guide you: blue intuition, amber everyday
picture, green worked example, red watch out, purple key takeaway. Read it next to the slides,
in order.
1
What is spiking right now?
Topics are stable themes; trends are different — they are about right now. Trend detection
spots terms, hashtags or topics whose activity is suddenly surging above their normal level. It
answers “what is blowing up at this moment?”, which is a time-series question, not a clustering
one.
2
Bursts above a baseline
The core idea is the burst. Every term has a baseline — its usual rate of mentions. A trend is
when the current rate jumps far above that baseline, fast. So trend detection compares now to
normal: not just high volume, but unexpectedly high volume. A term that is always popular is
not trending; a term that just spiked is.
Figure 1: Trend detection spots bursts above the normal baseline. Read left to right.
3
Why “versus baseline” matters
The subtlety is that raw popularity is not trendiness. The word “the” is hugely frequent but
never trends. A niche hashtag that normally gets 10 mentions an hour and suddenly gets 900 is
trending, even though 900 is small compared to “the”. Trend detection therefore measures the
ratio or surprise relative to each term’s own history, not absolute counts.
1

## [Slide 2]

Social Media Companion
Session 08 · Trend Detection
Figure 2: A trend is a burst far above the usual baseline, not just a high absolute count.
✎Worked example: Spotting the spike
A hashtag averages 10 mentions per hour (its baseline). Today it suddenly hits 90 in
one hour — a 9× jump. That ratio, far above normal variation, flags it as trending.
Meanwhile a common word with 900 mentions, right at its usual rate, is not trending
despite being 10× more frequent. Surprise relative to baseline, not raw count, is what
defines a trend.
☞The intuition
Trend detection is a smoke alarm, not a thermometer. A thermometer reports the
absolute temperature (raw popularity); a smoke alarm reacts to a sudden change from
normal. You do not care that a room is warm — you care that it just got hotter, fast.
Trends are the “just got hotter, fast” of social data.
⋆Everyday picture
“Trending now” lists, breaking-news detection, and spotting an emerging crisis or a brewing
viral moment all rely on trend detection. It is how a platform surfaces a story within
minutes of it taking off, and how brands get alerted the instant their name starts spiking.
✗Watch out
Trend detection is noisy and gameable. Bots and coordinated campaigns can manu-
facture fake trends by spiking a term on purpose. Short bursts can be meaningless (a
glitch, a repeated spam phrase). And a too-sensitive detector cries wolf, while a too-slow
one misses the moment. Combine trend signals with context — is the spike organic, and
does it mean anything?
2

## [Slide 3]

Social Media Companion
Session 08 · Trend Detection
✓Key takeaway
Trend detection finds what is surging right now — a time-series question, unlike topic
clustering. A trend is a burst far above a term’s baseline, measured as surprise/ratio
relative to its own history, not raw count (worked: 10 →90 = 9× trends; a steady 900
does not). Mid-sem’s content/structure lenses are done. Trends are noisy and gameable
(bots, fake trends) — combine with context.
3
