# Tool routing

Each row is a capability. Use the first connector that is present; fall back down the row; with none, follow "Without a connector". Prices were seen on 2026-12-17 and move: confirm them (treg `catalog_get`, Monid `monid_inspect`) before quoting a batch. Never call a paid tool before the spend is inside the run budget.

Check which connectors this session has before the first data call. treg tools sit on a server whose instructions name treg (`catalog_search`, `catalog_get`, `call`). Monid tools are `monid_discover`, `monid_inspect`, `monid_run`. Free lookups (`catalog_search`, `catalog_get`, `monid_discover`, `monid_inspect`) and web reading never need a budget check.

On 2026-12-17 these were not present: Appfigures, AppTweak, Sensor Tower, an App Store Connect connector, a Google Play Console connector. They are optional. A user who adds one gets what the "Optional connector" section below says, and nothing in this skill requires any of them. Do not tell the user to buy one.

| Capability | First | Fallback | Bills | Price seen | Without a connector |
|---|---|---|---|---|---|
| App memory, goals, rivals, research log | none | none | free | free | `aso/context.md` in the app repo |
| First-party impressions, product page views, conversion, downloads | none present. Optional: an App Store Connect or Play Console connector. | App Store Connect API or Google Play Developer API with keys the user owns | the user's store account | free | the user exports App Store Connect analytics (impressions, product page views, conversion rate, source "App Store search") and Play Console statistics and store listing acquisition reports; record the export date and window in `aso/context.md` |
| Store search results for a keyword | App Store: treg `crawl4ai.app-store.search.apps` or `litescrape.app_store.search.apps`. Play: treg `litescrape.google_play.search.apps` | App Store: treg `serpapi.app-store.search.apps`, Monid Litescrape `/app-store/search`. Play: treg `serpapi.google-play.search.apps` | treg / Monid | treg $0.00015 a call for crawl4ai and litescrape, $0.015 for serpapi; Monid $0.00015 | App Store: the iTunes Search API, `https://itunes.apple.com/search?term=...&entity=software&country=us`, free, about 20 calls a minute, limit 1 to 200 (docs page seen 2026-12-17; it does not say the order matches the store's search order, so label ranks from it as approximate). Play: open the store search on a device or the web store page and record the order by hand |
| Our rank for a keyword over time | treg `dataforseo.x.app-data-apple-app-searches-task-post` (apps ranking for a keyword, async task, depth up to 200), run as a one-off and logged by date | repeated store search results from the row above, logged by date | treg | $0.0024 a task | the "App Store search" source in App Store Connect analytics, or Play Console acquisition by search, equal windows; a hand-logged store search on a fixed day each week |
| Keyword ideas from seeds | treg `treg.google.keywords.ideas` (web demand, a weak proxy for store demand, label it) | the app's own reviews, rivals' titles and descriptions, a store search results page | treg | $0.00099 to $0.015 a call | search suggestions typed in the App Store and Play search box on a device, one seed at a time, recorded with the date |
| Keyword popularity | none present. Optional: Appfigures, AppTweak, Sensor Tower. | none | n/a | n/a | the user reads Apple Ads keyword popularity in their own Apple Ads account when building a search campaign, free, no spend needed to view it. Scale: third-party sources say 5 to 100, Apple's help pages describe a 1 to 5 display, so confirm in the account which one shows and write down the raw reading. A 1 to 5 reading goes into the gate row with `"popularity_scale": 5`, and `scripts/gate.py` turns it into `(n - 1) * 25`, so the floor reading fails the default bar. Play has no equivalent. Without a reading, popularity is UNKNOWN: the gate row cannot PASS, and the report says so |
| Keyword difficulty | none present. Optional: Appfigures, AppTweak, Sensor Tower. | derive weak rivals from the store search results and their rating counts (the gate's `results` field) | n/a | n/a | difficulty UNKNOWN: the gate row cannot PASS, and the report says so. The weak-rival count alone never makes a PASS |
| App details and metadata of any app | App Store: treg `crawl4ai.app-store.app.detail` or `litescrape.app_store.product`. Play: treg `crawl4ai.google-play.app.detail` or `litescrape.google_play.product` | Monid Crawl4AI `/app-store/app`, Monid AnyAPI `/appstore.app`, Monid DataForSEO `/app-store/app-info` | treg / Monid | treg $0.00015 a call; Monid $0.00014, $0.00045 to $0.00085, $0.0012 | App Store: the iTunes Search API lookup, `https://itunes.apple.com/lookup?id=...&country=us`, free. Play: read the store page with your own fetch or browser |
| Reviews of any app | treg `litescrape.app_store.reviews` or `litescrape.google_play.reviews` | Monid Litescrape `/app-store/reviews`; treg `dataforseo.x.app-data-google-app-reviews-task-post` for Play at depth | treg / Monid | $0.00015 a call; DataForSEO task $0.00075 | the user's own reviews from App Store Connect or Play Console, exported or read in the console |
| Top charts | treg `serpapi.google-play.search.apps` (also returns store charts) | Monid DataForSEO `/app-store/app-list` | treg / Monid | $0.015; $0.0024 | the store's chart page, read with your own fetch or browser, labelled unlocalized |
| Competitor ratings history | none present. Optional: Appfigures, AppTweak, Sensor Tower. | snapshot a rival's rating and rating count from the app details row each run and append it to `aso/context.md` with the date | per snapshot | per the app details row | the same snapshots; a history only exists from the first snapshot forward, so say how long it is |
| Screenshots of a listing | the screenshot URLs in the app details row | none | per the app details row | per the app details row | open the store page in a browser and capture it; label the storefront and date |
| Submitting metadata | none present. Optional: an App Store Connect or Play Console connector. | fastlane `deliver` (App Store) and `supply` (Play) when the repo has the metadata folders; the App Store Connect API or Google Play Developer API with keys the user owns | the user's store account | free | the user pastes the drafted fields into App Store Connect or Play Console. Submitting, releasing and editing live promotional text always wait for the user |
| Conversion tests | none | none | n/a | n/a | the user starts App Store product page optimization or a Play store listing experiment in the console; read results from the console after the run |
| Web search, news | Monid free search (`monid_discover` finds the endpoint) | Monid paid search, then treg page endpoints | Monid | free tier, then per call | your own web search tool |
| Read a page's text | your own fetch or browser | Monid page fetch, then treg page endpoints | Monid / treg | per URL | your own fetch or browser |

Avoid treg `dataforseo.x.app-data-apple-app-listings-search-live` ($0.60 a call, seen 2026-12-17) and Monid DataForSEO `/app-store/listings` ($0.001 a result plus $0.10 flat). The cheaper rows above answer the same questions.

## Gate inputs

The keyword gate (`scripts/gate.py`) needs popularity, difficulty, relevance and the top store results with rating counts. No connector present on 2026-12-17 returns popularity or difficulty. Fill `results` from the store search rows, judge `relevance` against the app, and take popularity from the user's Apple Ads reading when one exists. A missing popularity or difficulty makes the row UNKNOWN. Never write a guess into the field to get a PASS.

## Optional connectors

A user may add one. None is required and none replaces the free sources above.

| Connector | What it adds |
|---|---|
| Appfigures | first-party downloads and revenue, ratings and review feeds, rank history for keywords and charts |
| AppTweak | keyword popularity and difficulty scores, keyword rank history, competitor metadata history |
| Sensor Tower | store intelligence on rivals: downloads and revenue estimates, keyword and category data |
| App Store Connect or Google Play Console connector | our own impressions, page views, conversion and downloads without a manual export, and metadata submission |

Check the connector's own tool list and price before use. When one is present, put it first in its row for that session and note it in `aso/context.md`.

## Free official sources

- iTunes Search API: `https://itunes.apple.com/search` and `https://itunes.apple.com/lookup`. Free, about 20 calls a minute (subject to change), up to 200 results a call. Docs: `https://performance-partners.apple.com/search-api`.
- Apple Ads keyword popularity: read by the user in their own Apple Ads account.
- Store search suggestions: typed in the App Store and Play search box on a device.
- App Store Connect analytics and Play Console statistics: exported by the user.
- App Store Connect API and Google Play Developer API: with keys the user owns. Never ask for the key in chat.
- fastlane `deliver` and `supply` metadata folders: read from the repo when they exist.

Recurring billing (keyword trackers, scheduled rank pulls, Apple Ads campaigns) always waits for the user, whatever the budget.
