### Opportunities

**You own the backlog and the proposal.** Output: a ranked list, the top 3 proposed, `$SEO_DATA/backlog.tsv` current. Nothing is built without the user's pick.

1. Read the site memory and `$SEO_DATA/backlog.tsv` (proposed, accepted, building, shipped, rejected). A rejected row returns only when its inputs changed.
2. Collect ideas from the sources in `references/page-types.md`, free first. Competitor sitemaps: `python3 <seo-mode>/scripts/sitemap_diff.py diff <sitemap> --store $SEO_DATA/competitors/<host>.txt` (the first run for a host only takes a `snapshot` and proposes nothing). Quote paid sources through the ledger (**price-before-you-pull**).
3. Turn ideas into seeds with the query patterns for their page type. For a URL idea, write the keyword its page targets. Keep `source` and `page_type` on every seed.
4. Run steps 6 (hydrate), 7 (URLs, cluster), 8 (gate) and 9 (UNKNOWN) of `playbooks/keyword-research.md`. `--profile`: `striking` for positions 4 to 15, `gap` for competitor gaps, `bofu` for vs and alternatives, else `default` (**demand-before-pages**). Lock each type from the live top 5 (**the-serp-is-the-spec**). A type the SERP does not show is dropped. FAIL rows go to the backlog with their reason as status `dropped`, through `opportunities.py --backlog`. PASS rows rank above UNKNOWN rows.
5. Score business potential 0 to 3 (`references/page-types.md`) with a one-line reason. A 0 fails the row.
6. Check the sitemap and key pages (**one-page-per-intent**). A URL that owns the intent is `owner_url` and the row is a refresh, else a new page.
7. Write one JSON row per candidate: `head`, `page_type`, `source`, `verdict`, and when known `effort` (S, M, L), `traffic_potential`, `volume`, `business_potential`, `money`, `has_proof`, `owner_url`, `keywords`. Run `python3 <seo-mode>/scripts/opportunities.py rows.json --top 10 --backlog $SEO_DATA/backlog.tsv`. Score = demand (traffic potential, else volume) x win (PASS 1, UNKNOWN 0.3, FAIL 0) x (business potential + 1) / 4 x 1.5 for a money keyword x 1.2 with proof on hand / effort (S 1, M 2, L 4). Weights are our rule, not sourced.
8. Propose the top 3 with next playbook (`new-page`, `refresh`, or `content` when only words are missing). Status proposed, accepted on the user's pick. Stop.
9. Log date, sources, spend, the top 3 and rejected rows.

`/seo-mode` with no task runs this playbook. The monthly report ends with it.

**Reply:** top 10 table, top 3 with type, cluster, verdict, effort, proof and next playbook, failures, backlog counts, spend.
