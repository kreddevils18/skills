# Play by the store's rules

Field limits and metadata rules are hard. A listing that breaks them is rejected, delayed or demoted, and a keyword gained by breaking them is not kept. The limits live in `references/store-rules.md` with their official source and the date they were seen. `scripts/metadata.py` enforces them.

- Run `scripts/metadata.py listing.json` before every submission. It fails on length limits, a competitor's name in any field, and on Play titles and short descriptions with emoji, all-caps words, or ranking and promo terms.
- App Review guideline 2.3.7 covers the metadata that describes the app. The App Store name and subtitle carry no price, promo or ranking terms. The metadata check warns on them.
- Google Play's metadata policy covers the title, descriptions and graphics. Keyword stuffing, unrelated keywords, misleading claims and competitor names are the usual causes of rejection.
- Never name a competitor in metadata to catch its searches. The check treats it as an error.
- Never claim what the app does not do. A claim that is not in the app is a review risk and a rating risk.
- Do not copy a rival's description or screenshots. Study them, then write your own.
- Rules change. When a rule is unclear, confirm in App Store Connect / Play Console, not from memory.
- A `--strict` run is the bar for a submission. Warnings are kept only with a written reason.

The sign you skipped this: a rejection email that names a rule the metadata check already covers.
