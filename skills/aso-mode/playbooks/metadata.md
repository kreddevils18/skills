### Metadata

**You own the listing text. Delegate the drafting of long copy, review all of it.** Input: PASS keywords mapped to slots. Without them, run Keyword research first (`playbooks/keyword-research.md`). Run once per store and per locale.

1. Read `aso/context.md`: the keyword map, the brand terms, the competitor names, the tone, and what the app really does. Read `references/store-rules.md` for the fields and limits of the store in scope.
2. Open the live listing in the target storefront and copy its current text into a file. That is the baseline. If the repo has a fastlane metadata folder, read it too and note any difference from the live text.
3. Draft the App Store fields: name, subtitle, keyword field, promotional text, description, what's new. Draft the Play fields: title, short description, full description (`references/store-rules.md`). Keep the app's name first in the name field when the user wants brand recall, then the head keyword.
4. Place each keyword in its slot once (**one-word-one-slot**). On the App Store the name, subtitle and keyword field form one word set: a word appears in one of them only. Do not spend the keyword field on words already in the name or subtitle. Pack the field with `python3 <aso-mode>/scripts/keyword_field.py`.
5. Write the subtitle (Play: the short description) as a benefit a user wants, with the second keyword in it. It sits beside the icon in results, so it competes for the tap (**win-the-first-screen**).
6. Write the App Store description for conversion. It is not indexed for search, so do not stuff it. Lead with what the user gets, then proof, then how it works, under `references/writing.md`.
7. Write the Play full description so the main keywords appear naturally in the sentences a user would read. The full description is indexed, so use the head keyword a few times where it fits, never in repeated lists.
8. Write promotional text (App Store) for what is true this month: a season, a launch, an offer the app really has. It can change without a new version, so editing the live text is on the router's pause list. Write what's new for users: the change and why it matters, not a version number.
9. Check the store's content rules while drafting (**play-by-store-rules**): no price or promo claims, no ranking claims, no competitor names, no emoji or all-caps in the Play title and short description, no unproven claims, no keyword stuffing. `references/store-rules.md` holds the exact rules and sources.
10. Store the draft as JSON in the shape `scripts/metadata.py` reads: `store`, `brand_terms`, `competitors`, and `locales` keyed by locale code. Put it at `aso/listing.<store>.json`.
11. Run `python3 <aso-mode>/scripts/metadata.py aso/listing.<store>.json` until it reports 0 errors. Fix warnings or justify each in the reply. Run it with `--strict` for the final pass.
12. Run `python3 <aso-mode>/scripts/lint_prose.py` over the long fields: description, promotional text, what's new, full description. Fix every hit, or say why it stays.
13. When the repo has a fastlane metadata folder, write the same text into it, one file per field per locale, and keep it in sync with the JSON. Do not leave two sources of truth: the JSON is the draft and the fastlane folder is what ships.
14. Review the draft yourself against the keyword map. Every PASS keyword sits in its slot, no keyword is missing or repeated, no claim lacks backing in the app, and no sentence fits a competitor's page unchanged. Send it back with the failing fields named.
15. Write the before and after for every field. Record the baseline: rank for the head keywords, impressions and product page views by source, with the country and the dates (**measure-with-the-lag**).
16. Submission does not happen here. Hand the files to `playbooks/ship.md`. Submitting the version or the metadata for review waits for the user, and so does editing live promotional text. Metadata changes show in search after the store indexes them, so read the result after the lag, not the next day.

**Reply:** the before and after per field, the `scripts/metadata.py` result, the keyword-to-slot check, the lint result, the files written, the date to read the result, spend.
