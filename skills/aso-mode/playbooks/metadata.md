### Metadata

**You own the listing text. Delegate long-copy drafting, review all of it.** Input: PASS keywords mapped to slots; without them run `playbooks/keyword-research.md` first. Run per store and locale.

1. **Read the inputs.** `aso/context.md` and `references/store-rules.md`. Save the live listing text as the baseline and note differences from the fastlane folder.
2. **Draft every field** the store has.
3. **Place each keyword once** (**one-word-one-slot**). Pack the App Store keyword field with `python3 <aso-mode>/scripts/keyword_field.py`. Write the subtitle (Play: short description) as a benefit with the second keyword (**win-the-first-screen**).
4. **Write the description** per `references/writing.md`: what the user gets, proof, how it works. App Store: not indexed, no stuffing. Play: indexed, head keyword a few times in prose, never in lists.
5. **Promotional text states what is true this month.** What's new states the change and why it matters, not a version number. Editing live promotional text is on the router's pause list.
6. **Follow the content rules** (**play-by-store-rules**): no price, promo or ranking claims, no competitor names, no unproven claims, no emoji or all-caps in the Play title and short description.
7. **Save `aso/listing.<store>.json`** with `store`, `brand_terms`, `competitors` and `locales` keyed by locale code. Run `python3 <aso-mode>/scripts/metadata.py aso/listing.<store>.json` until 0 errors, justify each warning, finish with `--strict`. Run `python3 <aso-mode>/scripts/lint_prose.py` on the long fields; fix every hit or say why it stays.
8. **Mirror into fastlane,** one file per field per locale. The JSON is the draft, fastlane is what ships.
9. **Review against the keyword map.** Every PASS keyword in its slot, none repeated, every claim backed by the app, no sentence that fits a competitor's page. Send failures back with fields named.
10. **Record before and after per field.** Baseline: rank for head keywords, impressions and product page views by source, with country and dates (**measure-with-the-lag**).
11. **Hand off to `playbooks/ship.md`.** Submitting for review waits for the user. Read the result after the indexing lag.

**Reply:** before and after per field, `scripts/metadata.py` and lint results, keyword-to-slot check, files written, date to read the result, spend.
