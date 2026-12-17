# Writing for store readers

Answer "does this app do what I need?" in the first line, prove it with specifics, stop.

## Rules

- The first line of the description (Play: short description and first lines of the full one) and the promotional text carry the benefit, not the app's name.
- One idea per sentence. Plain verbs. Give the number, the name, the date.
- Screenshot captions are benefit-first: "Plan a week of meals in one tap". The first three screenshots carry the story alone.
- What's new says what changed for the user: "Fixed a crash when opening a shared list", not "Bug fixes and improvements". No internal names.
- App Store promotional text is not indexed: write it for people. Editing it live pauses for the user.
- App Store description: no keyword lists. Play full description is indexed: use the main phrases where they read naturally, never stacked (`scripts/metadata.py` flags repeats).
- Review replies are short: name what the reviewer said, answer it, say what happens next, never argue. Posting one pauses for the user.
- Every claim has a fact or a named source. Cut a sentence that fits unchanged on a rival's page.
- Write each locale in that language, by a person or a checked draft.
- No store-banned wording (`principles/play-by-store-rules.md`).
- No dashes as punctuation, no filler openers, no closing summary, no unnamed sources.
- A fact you do not have is a gap to list. Never invent a number, review, rating, award or download count.

## Check

Run `python3 <aso-mode>/scripts/lint_prose.py draft.md`. Rewrite every hit, or keep it only when the use is literal (a quote, a product name) and say why. Run `python3 <aso-mode>/scripts/metadata.py listing.json`. Then reread for claims without a source, one thing renamed repeatedly, lists of three for rhythm, and a voice that changes between fields.
