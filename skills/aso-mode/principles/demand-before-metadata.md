# Demand before metadata

No title, subtitle, keyword field, custom product page, short description or new locale is decided before its target keywords pass `scripts/gate.py`. Ideas from users, competitors or instinct are seeds for research, not decisions.

- The keyword map starts from what the user is trying to get done, not from a list of volumes. Write the problems first, then find the store searches that describe them.
- A small app picks winnable searches: enough popularity to matter, low difficulty, and a top 10 that already lets weak apps rank. The gate's defaults (popularity 20 or more, difficulty 40 or less, at least 2 apps in the top 10 with 1,000 ratings or fewer) are the starting bar. Change a flag only with a stated reason, and write the reason in `aso/context.md`.
- Relevance is judged against the app, not the provider. A popular keyword the app cannot satisfy is `low`, and `low` fails the gate.
- Apple says App Store Connect gives no keyword-level data, so popularity comes from Apple Ads or a provider's normalized score. Label which one it is next to the number.
- Concentrate on a few keywords and the slots that carry them before spreading to more.
- A keyword the app already ranks well for comes before new discovery. Demand the listing already earns is the cheapest win.
- UNKNOWN is not PASS. Fill the missing field or leave the proposal pending research.
- A new locale follows the same gate with that locale's keywords. Translating the English keyword list is not research.

The sign you skipped this: a metadata plan whose first line is the new subtitle, not the keyword table.

## Evidence

Seen 2026-12-17.

- Source: App Store search ranks on text relevance (name, subtitle, keywords, primary category) and on user behavior (https://developer.apple.com/app-store/search/).
- Source: App Store Connect gives no keyword-level data, so popularity has to come from Apple Ads or a provider (Apple, App Store Connect Group Lab, WWDC26, https://developer.apple.com/videos/play/wwdc2026/8010/).
- Not proven: the gate defaults (popularity 20, difficulty 40, 1,000 ratings, 2 weak apps) are a starting bar chosen for this skill, not a published rule. Tested by: `scripts/outcomes.py` calibrate, once 10 or more shipped keywords have matured (`playbooks/improve.md`).
