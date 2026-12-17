### Investigation

**You own the answer.** Read-only: a cited explanation or a recommendation, no listing, repo or campaign change.

1. Read `aso/context.md` and restate the question: which app, which store, which storefront country and language, which keyword or listing element.
2. Answer from free data first: the live store page in the target storefront, the app's own App Store Connect or Play Console analytics when the user can share an export, the repo's metadata files. Buy data only for the gap that decides the answer, and quote it through `scripts/ledger.py` first (**price-before-you-pull**).
3. For "where do we rank for X", run the store search in the target storefront and record our position, or "not in the first 50". A rank from a connector carries its date and country. A search run without a storefront set is labelled unlocalized and weak (**the-store-is-the-spec**).
4. For "why does X outrank us", open the live results and read our listing and theirs side by side: name, subtitle or short description, icon, first three screenshots, rating average and count, last update date, price and in-app purchases. A listing-level claim needs the store page as evidence. No evidence, no claim.
5. Sort every result into a search competitor (it wins the query), a business competitor (the product the user weighs us against) or noise (a different intent, a brand search for an unrelated app). Keep the two competitor lists apart, because an app that ranks for our keyword by accident teaches a keyword lesson and not a product one.
6. For the question "is the keyword worth chasing", do not answer from the gut. Fill one gate row and run `scripts/gate.py`: popularity, difficulty, judged relevance, the top 10 results with their rating counts. A missing field stays UNKNOWN and is named in the answer (**demand-before-metadata**).
7. For "is this metadata allowed or too long", run `scripts/metadata.py` on the draft or the live text and quote the rule from `references/store-rules.md`, not from memory (**play-by-store-rules**).
8. For "what changed on the store", compare the page against the last copy in `aso/` or the fastlane metadata folder, and name the field and the date.
9. For "what should we work on", build a shortlist of 5 to 10 rows drawn from at least 3 kinds: a keyword with demand and no slot, a listing element that loses against the top results, a screenshot gap, a locale with downloads and no localization. Each row has the evidence, the smallest change (**smallest-change**) and the playbook that runs it.
10. Save raw pulls to files and quote only the rows that decide the answer (**guard-the-context-window**).
11. Label every number measured or estimated, with source, date and country (**explain-the-number**). A popularity score is an estimate; a rank on the live store is a measurement.
12. Write the answer under `references/writing.md` and run `python3 <aso-mode>/scripts/lint_prose.py` on it: what is true, the evidence, what is unknown, and the one action it points to.

If the answer leads to a change, re-route to the matching playbook. The router's pause list applies to that change, not to this answer.

**Reply:** the answer, the evidence table, unknowns, the recommended next playbook, spend.
