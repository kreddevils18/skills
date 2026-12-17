# On-page checks

Run these before a page ships. Each rule is checkable. Principles behind them: `principles/the-serp-is-the-spec.md`, `principles/one-page-per-intent.md`.

## Title, H1, meta description, slug

Title, H1, meta description and slug agree on the topic.

- Title: primary keyword near the front, then a modifier or benefit, then the brand.
- Keep the important words in the first 60 characters. Google truncates by pixel width, so check the longest title in a SERP preview.
- One title pattern per page, chosen by intent:

| Intent | Pattern |
|---|---|
| Beginner guide | Primary keyword for beginners: outcome |
| Complete guide (pillar) | Primary keyword: the complete guide |
| Definition | What is X? Definition and examples |
| How-to | How to do X: outcome in N steps |
| Listicle | N best X for Y in YEAR |
| Checklist | X checklist: N items to check |
| Comparison | A vs B: outcome |
| Problem | How to fix X |

- Never change a slug to update a year or a number. Put the year in the title and keep the URL.
- Meta description: answers the query and says what the page offers. About 140 to 160 characters. Unique per page.

## Headings

- Sentence case. Never skip a level.
- At least one H2 phrased as the question a reader types, followed by a 1 to 2 sentence answer.
- Pages over 1,200 words have 5 or more H2s.

## Intro

- The answer is in the first sentence. The intro is 80 to 120 words. No H2 inside it.
- Four shapes:

| Page | Intro shape |
|---|---|
| Listicle | Name the top pick |
| How-to | The outcome and the time it takes |
| Definition | The definition first |
| Debate | Each side in one line |

## Comparison and alternatives pages

- Each item gets one identical self-contained block: name, verdict, best for, trade-off, price.
- At least 5 sourced competitor facts, each with a date checked on the rival's live page.
- At least 3 "where they win" points.
- Price per seat is shown at 1, 5 and 25 seats when the product is priced per seat.
- The verdict is in the first 50 words.
- No competitor logos.
- If we lose on every buyer trigger, do not ship the page.

## Images

- Real screenshots for product UI. Charts drawn from real numbers. Never generated UI or charts.
- Descriptive filename. Alt text of 80 to 160 characters that says what the image shows, never "image of".
- Width and height set. Format webp or avif.
- Cover images 1200 px wide or more and under 350 KB. Inline images under 220 KB.
- Only the hero gets `fetchpriority="high"`. Never lazy-load the first image.
- Check with `scripts/image_audit.py`.

## Internal links

| Rule | Bar |
|---|---|
| Money page, contextual links from body text | At least 3 (nav and footer do not count). 10 or more is healthy. |
| New page on ship day | At least 3 links from existing relevant pages |
| Money link position | In the top 40% of the body |
| Links per post to money pages | 2 to 4, one per target |
| Anchors | 3 to 7 words, varied. The same exact anchor at most 3 times sitewide. |
| Attributes | No nofollow on internal links |
| Click depth from home | 3 or less |

Check with `scripts/link_graph.py`.

## Structured data

Structured data matches visible content. Never mark up what the page does not show.
