### Migration

**You own the redirect map and the proof. The user owns the launch.** For a domain change, a subdomain to subfolder move, or a bulk slug rename.

1. Pick the case (domain change, subdomain to subfolder, bulk slug rename) and write what moves: from which host and paths, to which, and what stays.
2. Inventory the old URLs from 5 sources: the sitemap, a crawl, Search Console pages over 16 months, analytics landing pages, and backlink targets. Merge them into one file, one URL per row, with clicks and linking domains per URL (**explain-the-number**).
3. Map each old URL to its closest same-topic page on the new site (**one-page-per-intent**). Answer 410 when the URL has no links and no clicks. Never send everything to the home page. Write the map as a CSV of `old,new`, with `new` set to `410` for gone URLs.
4. Remove chains: each old URL reaches its final target in one hop. Two or more hops is a defect.
5. Move the page signals to the new URLs: canonicals, hreflang, sitemaps, schema and internal links. Hand this to a `builder` agent, one verifiable unit per commit, fixing each at its source (**fix-root-causes**).
6. Check the environment: staging noindex and robots blocks must not reach production. The old domain's robots.txt must not block crawling of the redirects.
7. Prove the map before launch on a preview, then after launch on the live host:
   `python3 <seo-mode>/scripts/verify_redirects.py map.csv`
   Every row must read PASS. Fix every CHAIN, WRONG, LOOP and FAIL, then run it again (**prove-it-works**).
8. Launch through the Ship playbook. The deploy waits for the user. For a domain move, the user files Change of Address in Search Console.
9. Check on day 1 and day 14 (**measure-with-the-lag**): `verify_redirects.py` again, Search Console coverage for the new host, and clicks on the top pages against an equal window before the move.
10. Keep every redirect in place for at least a year.

Common mistakes and the check for each:

| Mistake | Check |
|---|---|
| Everything redirected to the home page | Count rows in the map whose `new` is `/`; each needs a reason |
| Redirect chains of 2 or more hops | `verify_redirects.py` reports no CHAIN rows |
| Staging noindex or robots block reaches production | Fetch the live robots.txt and a page's meta robots after deploy |
| Old domain robots.txt blocks the redirects | Fetch the old host's robots.txt; it allows the moved paths |
| Canonicals still point to old URLs | Fetch a sample per template; the canonical is the new URL |
| Hreflang, sitemap or schema keep old URLs | Search the built output and the sitemap for the old host |
| Internal links hit redirects | Run `link_graph.py` on the new site; internal targets return 200 |
| Gone URLs redirected to unrelated pages | Rows marked `410` return 410 in `verify_redirects.py` |
| Redirects removed after a few months | Redirects stay for at least a year; recheck at day 14 and monthly |

**Reply:** the case, the URL counts per source, the map summary (redirected, 410, mapped to the home page), the `verify_redirects.py` result before and after, what waits on the user, spend.
