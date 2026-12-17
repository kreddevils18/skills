# Play by the store's rules

Field limits and metadata rules are hard. A listing that breaks them is rejected, delayed or demoted, and a keyword gained by breaking them is not kept. The limits live in `references/store-rules.md` with their official source and the date they were seen. `scripts/metadata.py` enforces them.

- Run `scripts/metadata.py listing.json` before every submission. It fails on length limits, a competitor's name in any field, and on Play titles with emoji, all-caps words, or a ranking or promo term the metadata policy names. Words that only Google's guidance names, and the same issues in a short description, are warnings.
- App Review guideline 2.3.7 covers the metadata that describes the app. The App Store name and subtitle carry no price, promo or ranking terms. The metadata check warns on them.
- Google Play's metadata policy covers the title, descriptions and graphics. Keyword stuffing, unrelated keywords, misleading claims and competitor names are the usual causes of rejection.
- Never name a competitor in metadata to catch its searches. The check treats it as an error.
- Never claim what the app does not do. A claim that is not in the app is a review risk and a rating risk.
- Do not copy a rival's description or screenshots. Study them, then write your own.
- Rules change. When a rule is unclear, confirm in App Store Connect / Play Console, not from memory.
- A `--strict` run is the bar for a submission. Warnings are kept only with a written reason.

The sign you skipped this: a rejection email that names a rule the metadata check already covers.

## Evidence

Seen 2026-12-17.

- Source: App Review guideline 2.3 and 2.3.7 (https://developer.apple.com/app-store/review/guidelines/#2.3.7).
- Source: Google Play metadata policy (https://support.google.com/googleplay/android-developer/answer/9898842) and store listing best practices (https://support.google.com/googleplay/android-developer/answer/13393723).
- Where the script goes past the text: "best" and "#1" in an App Store name, and "best", "top", "free", "sale", "discount" and "million downloads" in a Play title come from guidance, not policy, so `scripts/metadata.py` only warns on them.
- Tested by: every rule in `scripts/metadata.py` has a failing and a passing case in `scripts/tests/test_metadata.py`.
