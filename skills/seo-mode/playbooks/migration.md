### Migration

**You own the redirect map and the proof. The user owns the launch.** For a domain change, a subdomain to subfolder move, or a bulk slug rename.

1. Write what moves (from, to) and what stays.
2. Inventory old URLs from 5 sources: sitemap, crawl, Search Console pages over 16 months, analytics landing pages, backlink targets. One file, one URL per row, with clicks and linking domains (**explain-the-number**).
3. Map each old URL to its closest same-topic page (**one-page-per-intent**). Answer 410 when it has no links and no clicks. Never send everything to the home page. CSV of `old,new`, `new` = `410` for gone URLs.
4. Each old URL reaches its target in one hop. Two or more is a defect.
5. Move canonicals, hreflang, sitemaps, schema and internal links to the new URLs. Delegate to a `builder` agent, one verifiable unit per commit, fixed at the source (**fix-root-causes**).
6. Staging noindex and robots blocks must not reach production. The old host's robots.txt must allow the redirects.
7. Prove the map on a preview, then live: `python3 <seo-mode>/scripts/verify_redirects.py map.csv`. Every row must read PASS. Fix every CHAIN, WRONG, LOOP and FAIL, rerun (**prove-it-works**).
8. Launch through Ship. The deploy waits for the user. For a domain move, the user files Change of Address in Search Console.
9. Day 1 and day 14 (**measure-with-the-lag**): `verify_redirects.py`, Search Console coverage for the new host, clicks on top pages against an equal window before.
10. Keep every redirect for at least a year.

Also check: each row with `new` of `/` has a reason; live robots.txt and meta robots; a canonical sample per template; no old host in built output or sitemap; `link_graph.py` shows internal targets returning 200.

**Reply:** the case, URL counts per source, map summary (redirected, 410, to home), `verify_redirects.py` result before and after, what waits on the user, spend.
