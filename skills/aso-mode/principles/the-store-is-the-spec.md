# The store is the spec

The live search results in the target storefront define the bar. Search the store before you write the metadata.

- Run the keyword in the real store, in the target country and device language, and read the top 5. Note each one's format: feature promise, category label, brand name or problem statement.
- Record the query, store, country, language, date and result count. A failed lookup is unknown, never "not in the top 20".
- Mixed results mean mixed intent. Pick the intent the app can serve, or skip the keyword.
- All large brands means the keyword is not winnable on metadata alone. The gate's weak-app count (`results` with `ratings`) shows it.
- Compare the icon and first three screenshots of the top 5. If they lead with one message, match it or pick another angle and write why.
- A claim about a competitor's listing needs the store page or a screenshot, not keyword rows.
- Note search suggestions and related searches with the date.

## Evidence

Seen 2026-12-17.

- Source: top results already win on text relevance and user behavior, the two inputs Apple names (https://developer.apple.com/app-store/search/).
- Source: the first one to three screenshots show in search results when there is no app preview (https://developer.apple.com/app-store/product-page/).
- Not proven: that matching the top 5's format raises rank or conversion. Tested by: the weak-app count in `scripts/gate.py`, scored by `scripts/outcomes.py` calibrate; a first-screen format change goes through `playbooks/conversion-test.md`.
