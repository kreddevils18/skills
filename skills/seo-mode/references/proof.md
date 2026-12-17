# The proof store

Pages cite facts by id. One file per fact keeps every page honest when a fact changes. Principle: `principles/proof-over-prose.md`.

## Where it lives

`seo/proof/` in the site repo. One markdown file per fact.

## File shape

Frontmatter fields:

| Field | Holds |
|---|---|
| id | Stable short id the pages cite |
| claim | The fact in one sentence |
| value | The number, price or text the page prints |
| source | URL or internal path (benchmark file, invoice, screenshot) |
| captured | Date the fact was checked |
| owner | Person who answers for it |
| supersedes | Id of the fact this one replaces, if any |
| superseded_by | Id of the fact that replaced this one, if any |

The body holds notes on how it was measured or where it was read.

## Rules

- A page cites proof by id. It does not retype a number the store holds.
- Screenshots live beside the fact. The date is in the filename.
- A missing fact is listed as a gap, never filled in.

## When a fact changes

A price, plan, feature or benchmark changed:

1. Write the new file with `supersedes` set to the old id.
2. Set `superseded_by` on the old file.
3. Grep the site's content for the old value.
4. Fix every page the same day.
