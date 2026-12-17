# Tool routing

Use the first connector present in each row, then the fallback, else the last column. Prices seen 2026-12-17: confirm (treg `catalog_search`, Monid `monid_inspect`, OpenSEO `estimate_*`) before quoting a batch. "Per request" means DataForSEO bills it.

Before the first data call, check which connectors exist: OpenSEO tools are `openseo_*` (directly, or through everyapp's `everyapp_search_tools`), treg tools sit on a server whose instructions name treg (`catalog_search`, `call`), Monid tools are `monid_*`. OpenSEO and treg can bill the same DataForSEO account; a separate DataForSEO server adds nothing.

| Capability | First | Fallback | Price seen | Without a connector |
|---|---|---|---|---|
| Project memory, goals, competitors, key pages, research log | `openseo_get_project_context`, `openseo_update_project_context` | none | free | `$SEO_DATA/context.md` |
| First-party clicks, impressions, positions | `openseo_get_search_console_performance` | `openseo_get_google_analytics_*` for landing pages and conversions | free | ask for a Search Console export (Performance, 16 months, by page and query) |
| Index status of URLs | `openseo_inspect_urls` | `site:` search through Monid free search, labelled weak | free | the user checks URL Inspection; record the screenshot |
| Keyword ideas from seeds | `openseo_research_keywords` | treg `google.keywords.volume` on a fixed list | per request | Search Console queries, autocomplete and People Also Ask; volume UNKNOWN |
| Volume, KD, intent for a fixed list | `openseo_get_keyword_metrics` (up to 700) | treg `serpstat.google.keywords.volume` or `seranking.google.keywords.volume` | treg $0.0005 to $0.09 a call | UNKNOWN: the gate cannot PASS |
| Live SERP for a keyword | `openseo_get_serp_results` (depth 20) | treg `treg.google.serp.organic` | treg $0.0005 to $0.015 a call | web search, labelled unlocalized and weak |
| Domain authority for SERP rows (gate input) | treg `treg.web.url.metrics` | `openseo_get_backlinks_overview` per domain | treg $0.0027 to $0.024 a domain | UNKNOWN: omit `authority`, the gate cannot PASS |
| Keywords a domain or URL ranks for | `openseo_get_ranked_keywords` | `openseo_get_domain_keyword_suggestions` | per request | Search Console for your own site; unknown for others |
| SERP competitors | `openseo_find_serp_competitors` | treg SERP competitor endpoints | per request | domains in the SERPs already pulled |
| Backlinks | `openseo_get_backlinks_profile` | treg `treg.web.backlinks.summary` | treg $0.0025 to $0.024 | Search Console Links report for your own site |
| Site crawl and issues | `openseo_run_site_audit`, then free reads | none | per crawl | fetch the sitemap and key templates; check status, canonical, robots, title, schema |
| Rank tracking over time | `openseo_create_rank_tracker`, `openseo_run_rank_tracker` | repeated `openseo_get_serp_results`, logged by date | `openseo_estimate_rank_tracker_cost` first | Search Console average position by query, equal windows |
| AI answer visibility | `openseo_research_ai_visibility_prompts`, `openseo_run_ai_visibility_check` | treg AI visibility endpoints | `openseo_estimate_ai_visibility_cost` first | ask each AI product by hand, save answers with the date |
| Local pack and Maps | `openseo_get_local_serp_results`, `openseo_get_local_rank_grid` | treg Google Maps endpoints | per request | web search with the city named, labelled weak |
| Web search, news | Monid TinyFish `/free/search` | Monid `/search`, then treg page endpoints | free tier, then $0.00175 | your own web search |
| Read a page's text | your own fetch or browser | Monid page fetch, then treg page endpoints | per URL | your own fetch or browser |
| Reddit, social, platform data | treg platform endpoints | Monid discover | per call | web search with `site:reddit.com` |
| Submit live URLs for crawling | `openseo_submit_indexnow_urls` | none | free, live URLs only | the user requests indexing in URL Inspection |
| Shareable report | `openseo_save_report` | markdown in `$SEO_DATA/reports/` | free | markdown in `$SEO_DATA/reports/` |

- The first pull of any SERP that `gate.py` or `cluster.py` will read passes `finalUrls: true` (about half the credits; the first call starts it, the same call 2 to 3 minutes later returns it free). Never re-pull a SERP only to get URLs.
- OpenSEO returns no USD cost: record its calls with `ledger.py spend --tool <tool> --unpriced`, never a guessed value.
- `serp[].authority` is the 0 to 100 domain authority from the Domain authority row. None returned: omit it and the gate reads UNKNOWN. Domains in `references/strong-domains.txt` count as strong with no call.
- KD thresholds were set on DataForSEO. KD from another provider carries `kd_source` on the row and its scale in the report.
- SE Ranking `web.url.metrics` takes 1 request a second: call it one domain at a time. A treg SERP quote is a ceiling; some routes serve it free.

Recurring billing (rank trackers, AI visibility schedules, saved keyword tracking) always waits for the user.
