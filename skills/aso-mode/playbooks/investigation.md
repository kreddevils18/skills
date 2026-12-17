### Investigation

**You own the answer.** Read-only: a cited explanation or recommendation, no listing, repo or campaign change.

1. **Restate the question** from `aso/context.md`: app, store, country, language, keyword or listing element.
2. **Use free data first.** The live store page, the user's console export, the repo's metadata files. Buy only the deciding gap, quoted through `scripts/ledger.py` first (**price-before-you-pull**).
3. **Where do we rank for X?** Run the store search in the target storefront and record our position, or "not in the first 50". A connector rank carries date and country. A search with no storefront is labelled unlocalized and weak (**the-store-is-the-spec**).
4. **Why does X outrank us?** Compare both live listings: name, subtitle or short description, icon, first three screenshots, rating average and count, last update date, price and in-app purchases. A listing claim needs the store page as evidence. Sort each result into search competitor, business competitor or noise, per `playbooks/competitors.md`.
5. **Is the keyword worth chasing?** Fill one gate row and run `scripts/gate.py`. Name each missing field; it stays UNKNOWN (**demand-before-metadata**).
6. **Is this allowed or too long?** Run `scripts/metadata.py` and quote `references/store-rules.md` (**play-by-store-rules**). **What changed?** compare with the last copy in `aso/` or the fastlane folder, naming field and date.
7. **What should we work on?** 5 to 10 rows from at least 3 kinds: a keyword with demand and no slot, a listing element losing to the top results, a screenshot gap, a locale with downloads and no localization. Each row has the evidence, the smallest change (**smallest-change**) and the playbook that runs it.
8. **Save raw pulls to files;** quote only deciding rows (**guard-the-context-window**). Label every number measured or estimated, with source, date and country (**explain-the-number**): popularity is an estimate, a live-store rank is a measurement.
9. **Write the answer** per `references/writing.md`, linted with `python3 <aso-mode>/scripts/lint_prose.py`: what is true, evidence, unknowns, the one action it points to.

A change re-routes to its playbook. The router's pause list applies to that change, not this answer.

**Reply:** answer, evidence table, unknowns, next playbook, spend.
