# Tool routing

Each row is a capability. Use the first connector that is present; fall back down the row; with none, follow "Without a connector". Prices were seen on 2026-12-17 and move: confirm them (treg `catalog_search`, Monid `monid_inspect`, OpenSEO `estimate_*`) before quoting a batch.

Check which connectors this session has before the first data call: OpenSEO tools are named `openseo_*` (directly, or through an everyapp server's `everyapp_search_tools`), treg tools sit on a server whose instructions name treg (`catalog_search`, `call`), Monid tools are `monid_*`. OpenSEO and treg can both bill the same DataForSEO account; a separate DataForSEO server adds nothing.

| Capability | First | Fallback | Bills | Price seen | Without a connector |
|---|---|---|---|---|---|
| Project memory, goals, competitors, key pages, research log | `openseo_get_project_context`, `openseo_update_project_context` | none | free | free | `seo/context.md` in the site repo |
| First-party clicks, impressions, positions | `openseo_get_search_console_performance` | `openseo_get_google_analytics_*` for landing pages and conversions | free | free | ask the user for a Search Console export (Performance, 16 months, by page and query) |
| Index status of URLs | `openseo_inspect_urls` | `site:` search through Monid free search, labelled weak | free | free | the user checks URL Inspection in Search Console; record the screenshot |
| Keyword ideas from seeds | `openseo_research_keywords` | treg `google.keywords.volume` on a fixed list | DataForSEO | per request | Search Console queries, Google autocomplete and People Also Ask from web search; volume UNKNOWN |
| Volume, KD, intent for a fixed list | `openseo_get_keyword_metrics` (up to 700) | treg `serpstat.google.keywords.volume` or `seranking.google.keywords.volume` | DataForSEO / treg | treg $0.0005 to $0.09 a call | UNKNOWN: the gate cannot PASS; say so |
| Live SERP for a keyword | `openseo_get_serp_results` (depth 20) | treg `treg.google.serp.organic` | DataForSEO / treg | treg $0.0005 to $0.015 a call | web search for the query, labelled unlocalized and weak |
| Domain authority for SERP rows (gate input) | treg `treg.web.url.metrics` | `openseo_get_backlinks_overview` per domain | treg / DataForSEO | treg $0.0027 to $0.024 a domain | UNKNOWN: the gate cannot PASS |
| Keywords a domain or URL ranks for | `openseo_get_ranked_keywords` | `openseo_get_domain_keyword_suggestions` | DataForSEO | per request | Search Console for your own site; unknown for others |
| SERP competitors | `openseo_find_serp_competitors` | treg SERP competitor endpoints | DataForSEO | per request | the domains in the live SERPs you already pulled |
| Backlinks | `openseo_get_backlinks_profile` | treg `treg.web.backlinks.summary` | DataForSEO / treg | treg $0.0025 to $0.024 | Search Console Links report for your own site |
| Site crawl and issues | `openseo_run_site_audit`, then free reads | none | DataForSEO | per crawl | fetch the sitemap and key templates yourself; check status, canonical, robots, title, schema |
| Rank tracking over time | `openseo_create_rank_tracker`, `openseo_run_rank_tracker` | repeated `openseo_get_serp_results`, logged by date | DataForSEO, recurring | `openseo_estimate_rank_tracker_cost` first | Search Console average position by query, equal windows |
| AI answer visibility | `openseo_research_ai_visibility_prompts`, `openseo_run_ai_visibility_check` | treg AI visibility endpoints | DataForSEO / treg, recurring | `openseo_estimate_ai_visibility_cost` first | ask the questions in each AI product by hand and save the answers with the date |
| Local pack and Maps | `openseo_get_local_serp_results`, `openseo_get_local_rank_grid` | treg Google Maps endpoints | DataForSEO / treg | per request | web search with the city named, labelled weak |
| Web search, news | Monid TinyFish `/free/search` | Monid `/search`, then treg page endpoints | Monid | free tier, then $0.00175 | your own web search tool |
| Read a page's text | your own fetch or browser | Monid page fetch, then treg page endpoints | Monid / treg | per URL | your own fetch or browser |
| Reddit, social, platform data | treg platform endpoints | Monid discover | treg / Monid | per call | web search with `site:reddit.com` |
| Submit live URLs for crawling | `openseo_submit_indexnow_urls` | none | free | free, only for live URLs | Search Console URL Inspection, Request indexing, by the user |
| Shareable report | `openseo_save_report` | markdown in `seo/reports/` | free | free | markdown in `seo/reports/` |

Recurring billing (rank trackers, AI visibility schedules, saved keyword tracking) always waits for the user, whatever the budget.
