### Keyword research

**You own the shortlist.** Output: keywords that passed the gate, each mapped to one page. No page is built here.

1. Read the site memory and research log. Reuse results under 30 days old and say so.
2. Seed from buyer problems: what they try to do, search before knowing the product, and search when comparing.
3. Add Search Console queries at positions 4 to 15 with 50 or more impressions (https://ahrefs.com/blog/low-hanging-fruit-seo/) (**demand-before-pages**). Seeds from Opportunities already carry `page_type` and `source`. Keep both.
4. Pick 1 to 3 money keywords (typed near a purchase). None is a failed brief.
5. Expand with the keyword connector in `references/tools.md` (1 to 5 seeds a call) and a named competitor's ranked keywords. Quote each paid batch. With no connector, use Search Console, autocomplete and People Also Ask, and mark volume UNKNOWN.
6. Hydrate candidates in one metrics call.
7. Pull the live top 10 per candidate and save the URLs. One JSON row per keyword: `keyword`, `volume`, `type`, `urls`. Run `python3 <seo-mode>/scripts/cluster.py`. Keywords sharing top-10 URLs share a page.
8. For each cluster head add `kd` (with `kd_source` when not DataForSEO), `intent`, `page_intent`, `serp_format`, `page_format`, `serp: [{url, authority}]` (authority from `references/tools.md`). The three format and type fields take a type from `references/page-types.md`. Optional: `page_type`, `business_potential` (0 to 3, 0 fails), `traffic_potential` (replaces volume), `competitors_in_top10`, `position`. `--profile`: `default` for a new keyword, `striking` (needs `position`), `gap` (needs `competitors_in_top10`), `bofu` (needs `business_potential`). Run `python3 <seo-mode>/scripts/gate.py rows.json --profile <profile>`. Change a threshold flag only with a reason in the reply. `gate.py` accepts OpenSEO field names directly (`search_volume`, `keyword_difficulty`, `main_intent`).
9. With no keyword-data connector, gate rows are UNKNOWN. Say so, name the missing field and its cheapest source, call no row PASS.
10. Map each PASS cluster to one owning URL, existing or proposed (**one-page-per-intent**).
11. Write key pages and competitors to the site memory, append the research log. A saved tracker or recurring tracking bills on a schedule and waits for the user.

**Reply:** cluster table, gate table, keyword-to-page map, failures, next page to build, spend.
