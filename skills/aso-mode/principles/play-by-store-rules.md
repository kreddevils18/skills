# Play by the store's rules

A listing that breaks field limits or metadata rules is rejected, delayed or demoted. Limits and sources are in `references/store-rules.md`. `scripts/metadata.py` enforces them.

- Run `scripts/metadata.py listing.json` before every submission. It fails on length limits, a competitor's name in any field, and Play titles with emoji, all-caps words, or a ranking or promo term the policy names. Words only Google's guidance names, and the same issues in a short description, are warnings.
- App Review guideline 2.3.7: App Store name and subtitle carry no price, promo or ranking terms. The check warns.
- Never name a competitor in metadata to catch its searches.
- Never claim what the app does not do. Do not copy a rival's description or screenshots.
- When a rule is unclear, confirm in App Store Connect / Play Console, not from memory.
- `--strict` is the bar for a submission. Keep a warning only with a written reason.

## Evidence

Seen 2026-12-17.

- Source: App Review guideline 2.3 and 2.3.7 (https://developer.apple.com/app-store/review/guidelines/#2.3.7).
- Source: Google Play metadata policy (https://support.google.com/googleplay/android-developer/answer/9898842) and listing best practices (https://support.google.com/googleplay/android-developer/answer/13393723).
- Past the text: "best" and "#1" in an App Store name, and "best", "top", "free", "sale", "discount" and "million downloads" in a Play title come from guidance, so `scripts/metadata.py` only warns.
- Tested by: each rule in `scripts/metadata.py` has a failing and a passing case in `scripts/tests/test_metadata.py`.
