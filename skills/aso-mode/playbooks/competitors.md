### Competitors

**You own the table. Scouts pull the data, you read it.** Output: 3 to 5 rivals, their listing facts, what they teach us.

1. **Read `aso/context.md`.** Reuse competitor rows under 30 days old for the same store and storefront, and say so.
2. **Pick 3 to 5 search competitors.** Apps most often in the top 10 of the gated keywords (`playbooks/keyword-research.md`). Keep them apart from business competitors, the apps the user weighs ours against; add those the user names. Rivals on both lists first.
3. **Pull each rival's** name, subtitle (Play: title and short description), category, first three screenshots, icon, description, price and in-app purchases, rating average and count, release date and last update date, from the cheapest source in `references/tools.md`. Quote paid batches through `scripts/ledger.py` first (**price-before-you-pull**). Without a connector, read the store page.
4. **Pull update rhythm and complaints.** Dates of the last 10 versions, and how many of 20 recent low-star reviews raise each point. An unfixed complaint is a gap and a keyword seed. Report counts.
5. **Save raw pulls** under `aso/competitors/<store>-<country>/<date>/`, keep only the table in context (**guard-the-context-window**).
6. **Read rival keywords** from name, subtitle, description and any connector ranked-keyword pull. Mark each measured (ranked) or inferred (from text) (**explain-the-number**).
7. **Compare each rival with the store's bar** (**the-store-is-the-spec**): what they do better, what we do better, promises they own that we do not. Rating count says weak or strong for the gate's `--max-ratings`.
8. **Never copy a rival's wording, screenshots or layout** (`references/writing.md`). Add each rival to `competitors` in the listing JSON. A rival's name never goes in our metadata; `scripts/metadata.py` errors on it in any field.
9. **Turn findings into actions,** each naming the playbook that runs it.
10. **Write the table to `aso/context.md`.** Rival, list (search or business), store, country, key keywords, rating average and count, last update date, what to learn, date pulled, plus a dated log line. Scheduled tracking bills over time and waits for the user.

**Reply:** competitor table with both lists, raw file paths, actions, unknowns, spend.
