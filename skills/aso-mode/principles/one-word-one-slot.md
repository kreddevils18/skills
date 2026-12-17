# One word, one slot

On the App Store, the indexed text is the app name, the subtitle and the keyword field (100 bytes). Apple combines their words into keyword phrases, so a word already in the name or subtitle gains nothing from sitting in the keyword field too. Repeating a word wastes characters that another keyword could use. The description is not indexed on the App Store.

On Google Play, the indexed text is the title, the short description and the full description. Repetition there does not buy more rank and reads as stuffing.

- Each word appears once across name, subtitle and keyword field. `scripts/metadata.py` warns on a keyword-field word that is already in the name or subtitle, and on a subtitle word repeated from the name.
- Pack the keyword field with `scripts/keyword_field.py`: candidates in priority order, comma-separated, no spaces, within 100 bytes. It drops stopwords, duplicates, words of two characters or fewer, plurals of kept words and words already in name or subtitle, and says what it dropped and why.
- Do not spend characters on `app`, `apps`, `iphone`, `ipad` or `free`. The metadata check flags them.
- Apple asks you not to add plurals of words already in the name, subtitle or keyword field (`references/store-rules.md`). The packer drops them and the metadata check warns on them.
- A keyword combination has one owner. The default page owns it, or one custom product page does (up to 70 custom pages exist, and each can carry assigned keywords that let it appear for those keywords). Two pages assigned the same combination compete and teach you nothing.
- Write the owner in the keyword map in `aso/context.md`: keyword, store, locale, slot, owning page.
- On Play, write the full description for people first. Use the main phrase where it reads naturally. `scripts/metadata.py` warns when a word repeats past `--max-repeats`.

The sign you skipped this: the same word in the name, the subtitle and the keyword field, and a keyword field with room for nothing new.

## Evidence

Seen 2026-12-17.

- Source: Apple advises against repeating words from the name, subtitle or category in the keyword field, against plurals of words already included, and against generic terms like "app" (https://developer.apple.com/app-store/search/).
- Source: the keyword field holds 100 bytes, each keyword longer than two characters, and the app and company names are already searchable (https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information).
- Source: each keyword combination belongs to one product page, default or custom (https://developer.apple.com/app-store/search/, https://developer.apple.com/app-store/custom-product-pages/).
- Not proven: Google does not publish which Play fields are indexed, so the Play half of this principle is an assumption (`references/store-rules.md`). Tested by: Play ranks logged per store with `scripts/outcomes.py`.
