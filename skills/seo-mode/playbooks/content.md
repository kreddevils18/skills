### Content

**You own the brief and the review. Delegate the draft.** Writing or rewriting the words of one page. New page and Refresh call this playbook. It can also run alone for a page whose keyword already passed the gate.

1. Write the brief: the keyword set and owning URL, the SERP spec (intent, format, questions the top results answer), the market and language, and the answers to Who, How and Why from `references/eeat.md`.
2. Collect the proof before any draft (**proof-over-prose**), from the proof store in `references/proof.md`. A commercial page needs at least 4 of the 5 proof kinds. The first two sentences carry first-hand evidence, not background. List what is missing instead of filling it.
3. Map the E-E-A-T signals this page will show from the table in `references/eeat.md`: author and reviewer, sources, date and update note, disclosures.
4. Pick the intro shape and the title pattern from `references/on-page.md`. Put the answer first. Phrase H2s as the questions a reader types, each followed by a one or two sentence answer before any table or code.
5. Delegate the draft to a `judgment` agent with the brief and the proof files. The draft follows `references/writing.md` and `python3 <seo-mode>/scripts/lint_prose.py` at 0 hits, or every hit justified.
6. Plan the images per `references/on-page.md`: real screenshots first, descriptive alt text, dimensions and file size set. Check them later with `scripts/image_audit.py`.
7. Review the draft yourself against the brief. Every claim has a fact or a source, nothing is invented, no sentence fits a competitor's page unchanged, and Who, How and Why are visible on the page. Send it back with the failing lines named, not the whole draft.
8. Per extra locale, translate from the reviewed source, keep the proof, and run the lint again on the translation.
9. Hand the text back to New page or Refresh for the code and the live check.

**Reply:** the brief, the proof used and what is missing, the E-E-A-T signals on the page, the lint result, the draft's path.
