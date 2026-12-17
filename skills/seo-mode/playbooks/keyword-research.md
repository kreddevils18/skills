### Keyword research

**You own the shortlist.** Output: keywords that passed the gate, each mapped to one page. No page is built here.

1. Read the site memory and the research log. Reuse results under 30 days old and say so.
2. Start from buyer problems: what the customer is trying to do, what they search before they know the product exists, and what they search when they compare. Write each as a seed.
3. Add demand the site already has: Search Console queries at positions 4 to 15 with 50 or more impressions (striking distance, per https://ahrefs.com/blog/low-hanging-fruit-seo/). These are the cheapest wins (**demand-before-pages**). The Opportunities playbook can hand this playbook seeds that already carry a page type and a source. Keep both on the row.
4. Concentrate. Pick 1 to 3 money keywords, the ones a buyer types close to a purchase, and let the rest support them. A long list with no money keyword is a failed brief.
5. Expand the seeds with the keyword connector in `references/tools.md` (1 to 5 seeds a call), and with a competitor's ranked keywords when the brief names one. Quote each paid batch first. With no connector, use Search Console queries, autocomplete and People Also Ask, and mark volume UNKNOWN.
6. Hydrate the candidates in one metrics call.
7. Pull the live top 10 for each candidate and save the URLs. Write one JSON row per keyword: `keyword`, `volume`, `type`, `urls`. Run `python3 <seo-mode>/scripts/cluster.py` on the rows. Keywords that share top-10 URLs share a page, so one page per cluster. Keep the cluster table.
8. For each cluster head, add the gate fields to its row: `kd`, `intent`, `page_intent`, `serp_format`, `page_format`, `serp: [{url, authority}]`, with domain authority from `references/tools.md`. `serp_format`, `page_format` and `page_type` each take one of the page types in `references/page-types.md`. Optional fields: `page_type`, `business_potential` (0 to 3, where 0 fails), `traffic_potential` (replaces volume when present), `competitors_in_top10` and `position`. Choose the profile with `--profile`: `default` for a new keyword, `striking` for a query the site already ranks at positions 4 to 15 (needs `position`), `gap` for a keyword competitors rank for (needs `competitors_in_top10`), `bofu` for vs and alternatives pages (needs `business_potential`). Run `python3 <seo-mode>/scripts/gate.py rows.json --profile <profile>` and keep the table. A threshold flag changes only with a reason stated in the reply.
9. With no keyword-data connector the gate rows are UNKNOWN. Say so in the reply, name the field that is missing and the cheapest source for it, and do not call any row a PASS.
10. Map each PASS cluster to one owning URL, existing or proposed (**one-page-per-intent**).
11. Write the key pages and competitors back to the site memory and append the research log. A saved tracker or any recurring keyword tracking bills on a schedule, so it waits for the user.

**Reply:** the cluster table, the gate table, the keyword-to-page map, what failed and why, the next page to build, spend.
