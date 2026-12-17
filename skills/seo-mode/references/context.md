# Site memory

What every SEO task needs to know about the site. Read it before any paid call.

## Where it lives

- Without OpenSEO connected: `$SEO_DATA/context.md`, outside the site repo (SKILL.md, `SEO_DATA`).
- With OpenSEO connected: the project context holds the same fields.
- Never both.

## Other site files

- `$SEO_DATA/backlog.tsv`: opportunities, one row per idea with status (proposed, accepted, building, shipped, rejected). Written by `scripts/opportunities.py`.
- `$SEO_DATA/competitors/<host>.txt`: one sitemap snapshot per competitor. Written by `scripts/sitemap_diff.py`.

## Rules

- Confirm facts with the user before writing them.
- Merge into a section, never overwrite.
- Never record Search Console as connected unless a real query returned data.
- A fact you do not have is a gap, not a guess.

## Template

```markdown
# Site context

## Business overview
What it does, who it serves, markets and languages, site stage (new, growing, mature).

## Current goal
One metric and a timeframe. Example: 200 organic signups a month by June.

## Positioning
How the site differs from what already ranks, in two or three sentences.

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
One dated line per shipped change and per paid research run.
- 2026-01-15: shipped new title on /pricing.
- 2026-01-16: paid keyword pull, $0.20, ledger row 3.
```
