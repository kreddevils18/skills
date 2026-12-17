### Localization

**You own the market choice and the review. Delegate the first drafts.**

1. Read `aso/context.md` (locales, keyword map, downloads by country). Skip languages the app lacks.
2. Pick locales from market data and gated rows from `playbooks/keyword-research.md` (**demand-before-metadata**). A candidate needs demand, reachable difficulty and an app language.
3. Some App Store locales index in more than one storefront, and some storefronts index more than one language. Use only the mapping `references/store-rules.md` confirms. For the rest write "confirm in App Store Connect" or "confirm in Play Console" in the plan.
4. Run `playbooks/keyword-research.md` per new locale in its storefront. Never translate the keyword field word for word (**one-word-one-slot**).
5. Draft each locale from its own keyword map, then the app's story. Machine translation is a first draft.
6. A native reader reviews before ship and checks padding, stock phrases and stiff phrasing (`scripts/lint_prose.py` is English only). Name who and when. With none, mark it unreviewed and let the user decide.
7. Add the locale to `aso/listing.<store>.json`. Run `python3 <aso-mode>/scripts/metadata.py` on it and `python3 <aso-mode>/scripts/keyword_field.py` per App Store locale.
8. Localize screenshot captions (`playbooks/screenshots.md`), first three frames first, re-render, check overflow. Localize preview video text.
9. Content rules apply in every language (**play-by-store-rules**). With a fastlane folder, keep each locale in sync with the JSON.
10. Baseline per locale: impressions and conversion in the target country, with dates. A new locale has none: write "none" and the ship date (**measure-with-the-lag**).
11. Adding or deleting a locale is public. Both wait for the user (`playbooks/ship.md`).
12. Screenshot the live page in the target storefront and language, labelled (**verify-on-the-live-listing**). Log locale, slots, reviewer and ship date in `aso/context.md`.

**Reply:** locale shortlist with market data, keyword map per locale, reviewer status, `scripts/metadata.py` result, what waits for the user, spend.
