# One word, one slot

App Store indexed text is the name, subtitle and keyword field (100 bytes). A word already in the name or subtitle gains nothing in the keyword field. The description is not indexed. On Play, assume title, short and full description count (Google does not say); repetition there reads as stuffing.

- Each word appears once across name, subtitle and keyword field. `scripts/metadata.py` warns on a repeat.
- Pack the keyword field with `scripts/keyword_field.py`: candidates in priority order, comma-separated, no spaces, within 100 bytes. It drops stopwords, duplicates, words of two characters or fewer, plurals and words already in name or subtitle, and says why.
- Spend no characters on `app`, `apps`, `game`, `games` (Apple's advice) or `iphone`, `ipad`, `free` (habit). Plurals follow `references/store-rules.md`.
- A keyword combination has one owner: the default page or one custom product page (up to 70). Record it in `aso/context.md`: keyword, store, locale, slot, owning page.
- On Play, write the description for people first. `scripts/metadata.py` warns past `--max-repeats`.

## Evidence

Seen 2026-12-17.

- Source: Apple advises against repeating name, subtitle or category words in the keyword field, against plurals, and against generic terms like "app" (https://developer.apple.com/app-store/search/).
- Source: the field holds 100 bytes, keywords longer than two characters, and app and company names are already searchable (https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information).
- Source: each keyword combination belongs to one product page (https://developer.apple.com/app-store/search/, https://developer.apple.com/app-store/custom-product-pages/).
- Not proven: Google does not publish which Play fields are indexed (`references/store-rules.md`). Tested by: Play ranks logged per store with `scripts/outcomes.py`.
