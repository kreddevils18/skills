### Keyword research

**You own the shortlist.** Output: keywords that passed the gate, each mapped to one slot. No metadata is written here. Run it once per store and per locale, because the two stores and every storefront rank their own results.

1. Read `aso/context.md` and its research log. Reuse a result under 30 days old for the same keyword, store and country, and say so in the reply.
2. Name the scope: the store, the locale, the storefront country. A keyword list for `en-US` is not a list for `en-GB`. Repeat steps 3 to 14 for each scope.
3. Start from user problems. Write what the person is trying to do, what they type before they know the app exists, and what they type when they compare apps. Add the words real users use: the app's own reviews, support mail and the review text of the top rivals. Each phrase becomes a seed.
4. Add demand the app already has: queries and search terms from App Store Connect analytics or Play Console, when the user can export them. These are the cheapest wins (**demand-before-metadata**).
5. Add store search suggestions: type each seed into the store search in the target storefront and keep the suggestions it offers. Suggestions show what people type. Save them to a file with the date.
6. Add rivals' vocabulary: the names and subtitles (Play: titles and short descriptions) of the top results for the main seeds. Read them for words, never for wording to copy (`references/writing.md`).
7. Concentrate. Pick 1 to 3 head keywords, the ones that describe the app's core job, and let the rest support them. A long list with no head keyword is a failed brief.
8. Expand with the keyword connector in `references/tools.md`, 1 to 5 seeds a call. Quote each paid batch through `scripts/ledger.py quote` first and stop on exit 3 (**price-before-you-pull**). With no connector, use the suggestions from step 5 and mark popularity and difficulty UNKNOWN.
9. Hydrate the candidates in one metrics call. Popularity comes from Apple Ads (App Store) or a connector's normalized score. Difficulty comes from a connector. With neither, those fields stay empty and the gate answers UNKNOWN.
10. Pull the live top 10 store results for each candidate in the target storefront. Record each app and its rating count. Save the pull to a file, not to the context (**guard-the-context-window**).
11. Judge relevance yourself against the app: `high` means the app does exactly this, `medium` means it does it as one feature, `low` means a user would feel misled. A `low` row fails the gate. Do not buy a ranking for a keyword the app cannot satisfy.
12. Write one JSON row per keyword: `keyword`, `store`, `country`, `popularity`, `difficulty`, `relevance`, `results`, and `rank` when known. Run `python3 <aso-mode>/scripts/gate.py rows.json` and keep the table. A threshold flag (`--min-popularity`, `--max-difficulty`, `--max-ratings`, `--min-weak`) changes only with a reason stated in the reply.
13. With no data connector the rows are UNKNOWN. Say so, name the missing field and the cheapest source for it, and do not call any row a PASS.
14. Map each PASS keyword to one slot (**one-word-one-slot**): the name, the subtitle, the keyword field, or one custom product page. Put the strongest keyword in the name, the next in the subtitle, and the rest in the keyword field. A word in the name is not repeated in the subtitle or the keyword field. Play has no keyword field: the title, short description and full description carry the words (`references/store-rules.md`).
15. Pack the App Store keyword field with `python3 <aso-mode>/scripts/keyword_field.py terms.txt --name "..." --subtitle "..."`, candidates in priority order. Keep the dropped table. Check the 100 byte limit through the script, not by eye: a non-Latin locale fills it faster than the character count suggests.
16. Write the keyword map (keyword, store, country, slot, verdict, popularity, difficulty, date) to `aso/context.md` and append a dated line to its research log. Hand the shortlist to the Metadata playbook (`playbooks/metadata.md`). Keywords for a custom product page go to `playbooks/custom-pages.md`.
17. Saved keyword trackers and recurring rank checks bill on a schedule, so they wait for the user. Record the predicted verdict with `python3 <aso-mode>/scripts/outcomes.py predict` only when a change ships.

**Reply:** the gate table per store and locale, the keyword-to-slot map, the packed keyword field, what failed and why, what stays UNKNOWN, spend.
