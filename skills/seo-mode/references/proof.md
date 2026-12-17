# The proof store

One file per fact in `$SEO_DATA/proof/` keeps every page honest when a fact changes.

## File shape

One markdown file per fact. Frontmatter:

| Field | Holds |
|---|---|
| id | Stable short id pages cite |
| claim | The fact in one sentence |
| value | The number, price or text the page prints |
| source | URL or internal path (benchmark file, invoice, screenshot) |
| captured | Date checked |
| owner | Person who answers for it |
| supersedes | Id of the fact this replaces |
| superseded_by | Id of the fact that replaced this |

The body notes how it was measured or where it was read.

## Rules

- Each fact lists the URLs that print it. A page prints the value; the store keeps its source.
- Screenshots live beside the fact, with the date in the filename.
- A missing fact is a gap, never filled in.

## When a fact changes

1. Write the new file with `supersedes` set to the old id.
2. Set `superseded_by` on the old file.
3. Grep the site's content for the old value.
4. Fix every page the same day.
