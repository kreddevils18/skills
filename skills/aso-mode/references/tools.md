# Tool routing

Take the first connector present in a row, then the fallback, then "Without a connector". Prices seen 2026-12-17 and they move: confirm (treg `catalog_get`, Monid `monid_inspect`) before quoting a batch. Never call a paid tool before the spend is inside the run budget. Free lookups (`catalog_search`, `catalog_get`, `monid_discover`, `monid_inspect`) and web reading need none.

Check connectors before the first data call. treg tools: `catalog_search`, `catalog_get`, `call`. Monid tools: `monid_discover`, `monid_inspect`, `monid_run`. Absent on 2026-12-17: Appfigures, AppTweak, Sensor Tower, App Store Connect and Play Console connectors. Do not tell the user to buy one.

| Capability | First | Fallback | Price seen | Without a connector |
|---|---|---|---|---|
| App memory, goals, rivals, research log | none | none | free | `aso/context.md` |
| First-party impressions, page views, conversion, downloads | none (optional connector) | App Store Connect API or Google Play Developer API, user's keys | free | user exports App Store Connect analytics and Play Console statistics and acquisition reports. Record date and window in `aso/context.md` |
| Store search results for a keyword | App Store: treg `crawl4ai.app-store.search.apps` or `litescrape.app_store.search.apps`. Play: treg `litescrape.google_play.search.apps` | App Store: treg `serpapi.app-store.search.apps`, Monid Litescrape `/app-store/search`. Play: treg `serpapi.google-play.search.apps` | treg $0.00015 (crawl4ai, litescrape), $0.015 (serpapi); Monid $0.00015 | App Store: iTunes Search API `https://itunes.apple.com/search?term=...&entity=software&country=us`, free, about 20 calls a minute, limit 1 to 200. Order may differ from store search: label ranks approximate. Play: read the store search by hand |
| Our rank for a keyword over time | treg `dataforseo.x.app-data-apple-app-searches-task-post` (async, depth up to 200), one-off, dated | repeated store search results, logged by date | $0.0024 a task | "App Store search" source in App Store Connect or Play Console acquisition by search, equal windows; or a hand-logged search each week |
| Keyword ideas from seeds | treg `treg.google.keywords.ideas` (web demand, weak proxy: label it) | app reviews, rivals' titles and descriptions | $0.00099 to $0.015 a call | search suggestions typed in the App Store and Play search box, one seed at a time, dated |
| Keyword popularity | none (optional connector) | none | n/a | user reads Apple Ads keyword popularity, free. Scale is 5 to 100 per third parties, 1 to 5 per Apple's help: record the raw reading. A 1 to 5 reading goes into the gate row with `"popularity_scale": 5`; `scripts/gate.py` turns it into `(n - 1) * 25`, so the floor reading fails the default bar. Play: none. No reading: UNKNOWN, the gate row cannot PASS, say so |
| Keyword difficulty | none (optional connector) | weak rivals from store search results and rating counts (the gate's `results` field) | n/a | UNKNOWN: the gate row cannot PASS, say so. A weak-rival count alone never makes a PASS |
| App details and metadata of any app | App Store: treg `crawl4ai.app-store.app.detail` or `litescrape.app_store.product`. Play: treg `crawl4ai.google-play.app.detail` or `litescrape.google_play.product` | Monid Crawl4AI `/app-store/app`, Monid AnyAPI `/appstore.app`, Monid DataForSEO `/app-store/app-info` | treg $0.00015 a call; Monid $0.00014, $0.00045 to $0.00085, $0.0012 | App Store: iTunes Search API lookup `https://itunes.apple.com/lookup?id=...&country=us`, free. Play: read the store page |
| Reviews of any app | treg `litescrape.app_store.reviews` or `litescrape.google_play.reviews` | Monid Litescrape `/app-store/reviews`; treg `dataforseo.x.app-data-google-app-reviews-task-post` for Play at depth | $0.00015 a call; DataForSEO task $0.00075 | user's own reviews, exported or read in the console |
| Top charts | treg `serpapi.google-play.search.apps`  | Monid DataForSEO `/app-store/app-list` | $0.015; $0.0024 | store chart page, labelled unlocalized |
| Competitor ratings history | none (optional connector) | snapshot a rival's rating and rating count (app details row) each run into `aso/context.md`, dated | per app details row | same snapshots; say how long the history is |
| Screenshots of a listing | screenshot URLs in the app details row | none | per app details row | capture the store page; label storefront and date |
| Submitting metadata | none (optional connector) | fastlane `deliver` (App Store) and `supply` (Play) if the repo has metadata folders; App Store Connect API or Google Play Developer API, user's keys | free | user pastes the fields into the console. Submitting, releasing and editing live promotional text always wait for the user |
| Conversion tests | none | none | n/a | user starts App Store product page optimization or a Play store listing experiment, reads results in the console |
| Web search, news | Monid free search (`monid_discover` finds it) | Monid paid search, then treg page endpoints | free tier, then per call | your own web search |
| Read a page | your own fetch or browser | Monid page fetch, then treg page endpoints | per URL | same |

Avoid treg `dataforseo.x.app-data-apple-app-listings-search-live` ($0.60 a call, seen 2026-12-17) and Monid DataForSEO `/app-store/listings` ($0.001 a result plus $0.10 flat).

## Gate inputs

`scripts/gate.py` needs popularity, difficulty, relevance and top store results with rating counts. Fill `results` from the store search rows, `relevance` from the app, popularity from the user's Apple Ads reading. Never write a guess into a field to get a PASS.

## Optional connectors

Appfigures, AppTweak, Sensor Tower, App Store Connect and Play Console connectors. None is required. Check tool list and price first. A present one goes first in its row and is noted in `aso/context.md`.

## Free official sources

iTunes Search API: `https://itunes.apple.com/search` and `https://itunes.apple.com/lookup`, docs `https://performance-partners.apple.com/search-api`, up to 200 results a call. App Store Connect API and Google Play Developer API: the user's keys, never ask for the key in chat. fastlane `deliver` and `supply` folders: read from the repo.

Recurring billing (keyword trackers, scheduled rank pulls, Apple Ads campaigns) always waits for the user, whatever the budget.
