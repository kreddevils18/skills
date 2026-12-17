# Writing for store readers

People reach a store page from a search or a link with one question: is this the app that does what I need? Answer it in the first line, prove it with specifics, and stop. Store search also reads the words, so plain wording that matches how people search does both jobs.

## Rules

- The first line of the description (Play: the short description and the first lines of the full description) and the promotional text carry the benefit. Say what the user can do, not what the app is called. Only the first lines show before the reader taps to expand.
- One idea per sentence. Say what a thing is with "is", "has", "does", "costs". Give the number, the name, the date.
- Screenshot captions are short and benefit-first: "Plan a week of meals in one tap", not "Meal planner feature". One idea per caption. The first three screenshots carry the story alone.
- What's new says what changed for the user, in plain words, newest and most useful change first. "Fixed a crash when opening a shared list" beats "Bug fixes and improvements". Skip internal names.
- Promotional text (App Store) can change without a new version, so use it for the current reason to download. It is not indexed on the App Store, so write it for people. Editing it live pauses for the user.
- The description reads for a person who is deciding. The App Store description is not indexed, so no keyword lists there. On Play the full description is indexed: use the main phrases where they read naturally and never stack them (`scripts/metadata.py` flags repeats).
- Review replies are short and specific. Thank by naming what the reviewer said, answer the question or the bug, say what happens next, and never argue. A reply is public, so posting one pauses for the user.
- Every claim has a fact or a named source. A sentence that would fit unchanged on a rival's page is cut or rewritten around something only this app does.
- Keep a locale's text written in that language by a person or a checked draft. A translation of the English keywords is not a localized listing.
- No store-banned wording: no price or promo terms in the App Store name or subtitle, no ranking claims, no emoji or all-caps in Play titles, no competitor names (`principles/play-by-store-rules.md`).
- No dashes as punctuation, no filler openers, no closing summary, no unnamed sources.
- A fact you do not have is a gap to list, never a number to invent. Never invent a review, a rating, an award or a download count.

## Check

Run `python3 <aso-mode>/scripts/lint_prose.py draft.md` on the text. Rewrite every hit, or keep it only when the use is literal (a quote, a product name) and say why. Run `python3 <aso-mode>/scripts/metadata.py listing.json` on the listing for length limits, repeated words and banned terms. Then reread for what the checks cannot see: claims without a source, repeated renaming of one thing, lists of three for rhythm, and a voice that changes between fields.
