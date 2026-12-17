# Demand before metadata

No title, subtitle, keyword field, custom product page, short description or new locale is decided before its target keywords pass `scripts/gate.py`. Ideas from users, competitors or instinct are seeds for research.

- Start from what the user is trying to get done, then find the searches that describe it.
- Gate defaults are the bar: popularity 20 or more, difficulty 40 or less, at least 2 apps in the top 10 with 1,000 ratings or fewer. Change a flag only with a reason in `aso/context.md`.
- A popular keyword the app cannot satisfy is `low`, and `low` fails.
- Label whether popularity comes from Apple Ads or a provider score.
- A keyword the app already ranks for comes first.
- UNKNOWN is not PASS.
- A new locale needs its own research, not a translated list.

## Evidence

Seen 2026-12-17.

- Source: search ranks on text relevance and user behavior (https://developer.apple.com/app-store/search/).
- Source: App Store Connect has no keyword-level data, so popularity comes from Apple Ads or a provider (WWDC26, https://developer.apple.com/videos/play/wwdc2026/8010/).
- Not proven: the gate defaults are this skill's starting bar, not a published rule. Tested by: `scripts/outcomes.py` calibrate, once 10 or more shipped keywords have matured (`playbooks/improve.md`).
