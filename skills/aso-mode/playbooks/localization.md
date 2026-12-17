### Localization

**You own the market choice and the review. Delegate the first drafts.** Covers adding a store locale and adapting metadata and screenshots to a market. Locale behavior and limits live in `references/store-rules.md`.

1. Read `aso/context.md`: current locales, the keyword map, downloads and revenue by country, and the app's own language support. An app that is not translated inside gains little from a translated listing, so note which languages the app itself supports.
2. Pick locales from market data, not from a list. Pull downloads and impressions by country from App Store Connect or Play Console when the user can share them, and the gated keyword rows per locale from `playbooks/keyword-research.md`. A locale is a candidate when there is demand in it (gate rows with popularity), reachable difficulty, and the app serves that language (**demand-before-metadata**).
3. Check how the store maps locales to storefronts. Some App Store locales index for more than one storefront, and some storefronts index more than one language. Use only what `references/store-rules.md` confirms for the store in scope, and for anything else write "confirm in App Store Connect" or "confirm in Play Console" in the plan.
4. Research keywords per locale. Run `playbooks/keyword-research.md` for each new locale in its storefront. Never translate the keyword field word for word: people search in a locale with their own words, and a literal translation puts a word nobody types into a slot (**one-word-one-slot**).
5. Draft each locale's name, subtitle, keyword field, promotional text and description (Play: title, short and full description) from its own keyword map, then the app's story. A draft from a model or a machine translation is a first draft.
6. Have a native reader review the copy before it ships. Name who reviewed it and when. When no native reviewer exists, the plan says the locale is unreviewed and the user decides whether to add it. A wrong or odd sentence in a store listing costs trust that a missing locale does not.
7. Put the locale JSON next to the others in `aso/listing.<store>.json` and run `python3 <aso-mode>/scripts/metadata.py` on it. Limits count characters per locale, so check the longer-word languages. Run `python3 <aso-mode>/scripts/keyword_field.py` for each App Store locale.
8. Do not run `scripts/lint_prose.py` on a non-English locale and treat a clean result as quality. Its patterns are English. Ask the native reader to check for the same tells in their language: padding, stock phrases and stiff phrasing.
9. Localize screenshot captions (`playbooks/screenshots.md`): translate the captions for the first three frames first, re-render, and check that nothing overflows. Show the app in that language when the app supports it. Localize the app preview video's text or captions when it carries any.
10. Check store rules per locale (**play-by-store-rules**): the store's content rules apply in every language, and competitor names, price claims and ranking claims are as wrong in German as in English.
11. When the repo has a fastlane metadata folder, write each locale into its folder in sync with the JSON.
12. Record the baseline per locale: impressions and conversion in the target country, with dates. A new locale has no baseline, so write "none" and the date it ships (**measure-with-the-lag**).
13. Adding a locale is public. Submit it only after the user approves (`playbooks/ship.md`). Deleting a locale also waits for the user.
14. Verify on the live listing: open the store page in the target storefront and language, and keep a labelled screenshot (**verify-on-the-live-listing**). Write the locale, its slots, the reviewer and the ship date into `aso/context.md`.

**Reply:** the locale shortlist with the market data behind each, the keyword map per locale, the reviewer status, the `scripts/metadata.py` result, what waits for the user, spend.
