# Writing for search readers

People land from a query with one question. Answer it, prove it, and stop. The same text is what answer engines quote, so a passage that answers on its own is worth more than one that sounds good.

## Rules

- Answer in the first 40 words. On a list or comparison, name the top pick there.
- One idea per sentence. Say what a thing is with "is", "has", "costs". Give the number, the name, the date.
- Every claim has a fact or a named source. A sentence that would fit unchanged on a competitor's page is cut or rewritten around something only this site knows.
- Headings in sentence case. At least one H2 phrased as the question a reader types, followed by a one or two sentence answer before any table or code. Long guides (1,200 words or more) have five or more H2s and never skip a level.
- Comparison items each get the same self-contained block: name, verdict, best for, trade-off, price, so a quoted chunk carries its own context.
- No dashes as punctuation, no filler openers, no closing summary, no "experts say".
- A fact you do not have is a gap to list, never a number to invent.

## Check

Run `python3 <seo-mode>/scripts/lint_prose.py draft.md`. Rewrite every hit, or keep it only when the use is literal (a quote, a product name) and say why. Then reread for what the lint cannot see: claims without a source, repeated renaming of one thing, lists of three for rhythm, and a voice that changes between sections.

The rules follow public guidance: Google's people-first content questions (`references/eeat.md`, G1) and the tells catalogued on Wikipedia's "Signs of AI writing" page.
