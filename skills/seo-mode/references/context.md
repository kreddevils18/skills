# Site memory

The site memory holds what every SEO task needs to know about the site. Read it before any paid call.

## Where it lives

- Without OpenSEO connected: `seo/context.md` in the site repo.
- With OpenSEO connected: the project context holds the same fields.
- Never keep both.

## Other site files

- `seo/backlog.tsv`: the opportunities backlog, one row per idea with its status (proposed, accepted, building, shipped or rejected). Written by `scripts/opportunities.py`.
- `seo/competitors/`: one sitemap snapshot per competitor, `seo/competitors/<host>.txt`. Written by `scripts/sitemap_diff.py`.

## Rules

- Confirm facts with the user before writing them.
- Merge into a section. Never overwrite it.
- Never record Search Console as connected unless a real query returned data.
- A fact you do not have is a gap, not a guess.

## Template

```markdown
# Site context

## Business overview
What the business does, who it serves, the markets and languages, and the site stage (new, growing, mature).

## Current goal
One metric and a timeframe. Example: 200 organic signups a month by June.

## Positioning
How the site is different from what already ranks, in two or three sentences.

## Competitors
| Domain | Type (search or business) | Note |
|---|---|---|
Search competitors rank for our searches. Business competitors sell the same thing. They are often different sites.

## Key pages
10 to 30 pages.
| URL | Role (money, hub, spoke, other) | Target intent |
|---|---|---|

## Writing preferences
Voice, words to use and avoid, formats, who reviews.

## Research log
One dated line per entry. Log every shipped change and every paid research run.
- 2026-01-15: shipped new title on /pricing.
- 2026-01-16: paid keyword pull, $0.20, ledger row 3.
```
