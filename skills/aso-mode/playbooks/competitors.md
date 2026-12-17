### Competitors

**You own the table. Scouts pull the data, you read it.** Output: 3 to 5 rivals, their listing facts and what they teach us. A rival's metadata, keywords, screenshots, ratings and update rhythm go into the app memory.

1. Read `aso/context.md` for the competitor lists already there and their dates. Reuse any row under 30 days old for the same store and storefront, and say so.
2. Build two lists and keep them apart. Search competitors are the apps that win our target keywords: they sit in the top results for our gated keywords (`playbooks/keyword-research.md`). Business competitors are the products the user weighs the app against. A search competitor can be a different kind of app that ranks by accident, and a business competitor can rank nowhere.
3. Pick 3 to 5 search competitors: the apps that appear in the top 10 of the most gated keywords, the most times. Add the business competitors the user names. Rivals on both lists matter most.
4. Pull each rival's listing facts from the cheapest source in `references/tools.md`: name, subtitle (Play: title and short description), category, the first three screenshots, icon, description, price and in-app purchases, rating average, rating count, release date and last update date. Quote any paid batch through `scripts/ledger.py` first (**price-before-you-pull**). With no connector, read the live store page in the target storefront.
5. Pull the update rhythm from the version history on the listing: the dates of the last 10 versions, and how often the what's new text changes. Update rhythm shows how fast the rival ships and how active it is.
6. Pull the rival's review complaints: the low-star reviews and the most common words in them, from the live store page or a connector. A complaint a rival leaves unfixed is a gap in the market and a seed for our keyword research. Count how many of 20 recent low-star reviews raise each point, and report counts, not impressions.
7. Save every raw pull to a file under `aso/competitors/<store>-<country>/<date>/` and keep only the table in context (**guard-the-context-window**).
8. Read the rival's keywords by what its name, subtitle and description say, and by a connector's ranked-keyword pull when one exists. Mark each keyword the rival appears to target as measured (ranked) or inferred (read from its text) (**explain-the-number**).
9. Compare each rival against the bar the live store sets (**the-store-is-the-spec**). Write what they do better, what we do better, and the words and promises they own that we do not. Their rating count says whether a rival is weak or strong for the gate's `--max-ratings` rule.
10. Never copy a rival's wording, screenshots or layout. Their text is evidence of a keyword or a claim, and we write our own sentence from what our app does (`references/writing.md`). A competitor's name never appears in our metadata, which `scripts/metadata.py` flags as an error when `competitors` is filled in the JSON. Add each name to that list.
11. Turn findings into actions: a keyword to add to the gated list, a screenshot message nobody uses, a complaint to answer in our listing. Each action names the playbook that runs it.
12. Write the competitor table to `aso/context.md`: rival, list (search or business), store, country, key keywords, rating average and count, last update date, what to learn, the date pulled. Append the dated research log line.
13. Competitor tracking on a schedule, such as a rank tracker or a recurring pull, bills over time and waits for the user.

**Reply:** the competitor table with its two lists, the raw files' paths, the actions found, what is unknown, spend.
