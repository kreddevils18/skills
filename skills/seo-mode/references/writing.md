# Writing for search readers

A reader lands with one question. Answer it, prove it, stop. Answer engines quote passages that answer on their own.

## Rules

- Answer in the first 40 words. On a list or comparison, name the top pick there.
- One idea per sentence. Say what a thing is with "is", "has", "costs". Give the number, name and date.
- Every claim has a fact or a named source. A sentence that would fit unchanged on a competitor's page is cut or rewritten around something only this site knows.
- Heading and comparison-block rules: `references/on-page.md`.
- No dashes as punctuation, no filler openers, no closing summary, no "experts say".
- A fact you do not have is a gap to list, never a number to invent.

## Check

Run `python3 <seo-mode>/scripts/lint_prose.py draft.md`. Rewrite every hit, or keep it only when the use is literal (a quote, a product name, a real hyperlink) and say why.

Then reread once for what the lint cannot see:

| Look for | Fix |
|---|---|
| A claim with no fact, number or named source | Add the source or cut it |
| One thing renamed every sentence (app, tool, platform, solution) | Pick one name |
| Lists of three added for rhythm | Keep items that carry a fact |
| Every paragraph the same length and shape | Vary by content |
| Bold scattered through sentences | Bold only a term the reader must find again |
| A heading per paragraph | Fewer headings |
| A tone that changes between sections | Read it aloud as one person |
| A closing line that restates the page | Stop after the last fact |
