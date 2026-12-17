# On-page checks

Run before a page ships. Each rule is checkable.

## Title, H1, meta description, slug

All four agree on the topic.

- Title: primary keyword near the front, then a modifier or benefit, then the brand. Important words in the first 60 characters. Google truncates by pixel width, so check the longest title in a SERP preview.
- Pattern by intent: beginner guide "Keyword for beginners: outcome"; pillar "Keyword: the complete guide"; definition "What is X? Definition and examples"; how-to "How to do X: outcome in N steps"; listicle "N best X for Y in YEAR"; checklist "X checklist: N items to check"; comparison "A vs B: outcome"; problem "How to fix X".
- Never change a slug to update a year or number. Put it in the title.
- Meta description: answers the query, says what the page offers, 140 to 160 characters, unique per page.

## Headings

- Sentence case, no skipped level.
- At least one H2 phrased as the question a reader types, followed by a 1 to 2 sentence answer.
- Pages over 1,200 words have 5 or more H2s.

## Intro

The answer is in the first sentence. 80 to 120 words, no H2 inside.

Shape by page: listicle names the top pick; how-to gives the outcome and the time it takes; definition gives the definition first; debate gives each side in one line.

## Comparison and alternatives pages

- Each item gets one identical self-contained block: name, verdict, best for, trade-off, price.
- At least 5 sourced competitor facts, each dated on the rival's live page.
- At least 3 "where they win" points.
- Price per seat at 1, 5 and 25 seats when priced per seat.
- Verdict in the first 50 words. No competitor logos.
- If we lose on every buyer trigger, do not ship the page.

## Images

- Real screenshots for product UI, charts drawn from real numbers. Never generated UI or charts.
- Descriptive filename. Alt text of 80 to 160 characters saying what the image shows.
- Width and height set. Format webp or avif.
- Cover images 1200 px wide or more and under 350 KB. Inline images under 220 KB.
- Only the hero gets `fetchpriority="high"`. Never lazy-load the first image.
- Check with `scripts/image_audit.py`.

## Internal links

| Rule | Bar |
|---|---|
| Money page, contextual links from body text | At least 3 (nav and footer do not count); 10 or more is healthy |
| New page on ship day | At least 3 links from existing relevant pages |
| Money link position | In the top 40% of the body |
| Links per post to money pages | 2 to 4, one per target |
| Anchors | 3 to 7 words, varied; the same exact anchor at most 3 times sitewide |
| Attributes | No nofollow on internal links |
| Click depth from home | 3 or less |

Check with `scripts/link_graph.py`.

## Structured data

Matches visible content. Never mark up what the page does not show.
