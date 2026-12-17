# The store is the spec

The live search results in the target storefront define the bar: which apps show, what their name and subtitle (Play: title and short description) say, what their icon looks like, what the first screenshots tell, how many ratings they hold. Search the store before you write the metadata.

- Run the keyword in the real store, in the target country and device language, and read the top 5. Note the format each one uses: a feature promise, a category label, a brand name, a problem statement.
- Record the query, store, country, language, date and how many results came back. A failed lookup is unknown, never "not in the top 20".
- Mixed results mean mixed intent. Pick the intent the app can serve, or skip the keyword.
- Results that are all large brands mean the keyword is not winnable on metadata alone. The gate's weak-app count (`results` with `ratings`) shows this before you spend more.
- Look at the first three screenshots and the icon of every top 5 app. If they all lead with the same message, either match the bar or pick a different angle on purpose and write why.
- A claim about a competitor's listing needs the store page or a screenshot of it as evidence, not keyword rows.
- Search suggestions and related searches in the store are part of the spec. Note them with the date.

The sign you skipped this: a subtitle written from the keyword alone, before anyone opened a store search.

## Evidence

Seen 2026-12-17.

- Source: the apps at the top of a store search already win on text relevance and user behavior, the two inputs Apple names (https://developer.apple.com/app-store/search/).
- Source: the first one to three screenshots show in search results when there is no app preview (https://developer.apple.com/app-store/product-page/).
- Not proven: that matching the format of the top 5 raises rank or conversion for this app. Tested by: the weak-app count in `scripts/gate.py`, scored later by `scripts/outcomes.py` calibrate; a first-screen format change goes through `playbooks/conversion-test.md`.
