### Keyword research

**You own the shortlist.** Output: gated keywords, each mapped to one slot. No metadata. Run per store, locale and storefront country.

1. **Read `aso/context.md` and its research log.** Reuse results under 30 days old for the same keyword, store and country, and say so.
2. **Collect seeds** from the app's reviews, support mail, rivals' reviews, exported console search terms (**demand-before-metadata**), and the target storefront's search suggestions, to a dated file. Take rivals' words, never their wording (`references/writing.md`). Pick 1 to 3 head keywords.
3. **Expand** with the keyword connector in `references/tools.md`, 1 to 5 seeds a call. Quote each paid batch with `scripts/ledger.py quote` and stop on exit 3 (**price-before-you-pull**). Missing popularity or difficulty makes the gate answer UNKNOWN: name the field and the cheapest source. Call no such row PASS.
4. **Pull the live top 10** per candidate with rating counts, to a file (**guard-the-context-window**).
5. **Judge relevance.** `high` exact job, `medium` one feature, `low` a user would feel misled. `low` fails the gate.
6. **Run the gate.** One JSON row per keyword: `keyword`, `store`, `country`, `popularity`, `difficulty`, `relevance`, `results`, and `rank` when known. Run `python3 <aso-mode>/scripts/gate.py rows.json` and keep the table. Change a threshold flag (`--min-popularity`, `--max-difficulty`, `--max-ratings`, `--min-weak`) only with a stated reason.
7. **Map each PASS keyword to one slot** (**one-word-one-slot**): name, subtitle, keyword field or one custom product page. Strongest in the name, then the subtitle, the rest in the keyword field. Play has none.
8. **Pack the keyword field** with `python3 <aso-mode>/scripts/keyword_field.py terms.txt --name "..." --subtitle "..."`, candidates in priority order. Keep the dropped table. The script checks the 100 byte limit.
9. **Write the keyword map** (keyword, store, country, slot, verdict, popularity, difficulty, date) and a dated log line to `aso/context.md`. Hand the shortlist to `playbooks/metadata.md`, CPP keywords to `playbooks/custom-pages.md`.
10. **Saved keyword trackers and recurring rank checks wait for the user.** Run `python3 <aso-mode>/scripts/outcomes.py predict` only when a change ships.

**Reply:** gate table per store and locale, keyword-to-slot map, packed keyword field, failures and why, UNKNOWN rows, spend.
