### Technical audit

**You own the triage. Fix root causes, not symptoms.**

1. Start a crawl with `openseo_run_site_audit` (quote it first). With no connector, fetch the sitemap and the key templates yourself. While it runs, read robots.txt, the sitemap and Search Console coverage.
2. Run the free checks on the live site:
   - robots.txt does not block the whole site, and does not block CSS or JS.
   - A random nonexistent URL returns 404. A 200 is a soft 404.
   - Canonical, hreflang and the sitemap agree on one URL per page.
   - AI search crawlers (OAI-SearchBot, PerplexityBot, Claude-SearchBot) are not blocked. Training crawlers are a separate choice for the user: report what robots.txt does and change nothing.
   - A locale stays only when it is fully translated and earns 5% of the default locale's clicks. Otherwise list it as a finding for the user.
   - Thin pages: when they exceed about 10% of indexable URLs, add noindex first. Disallow only after they drop out of the index, because a blocked URL cannot show its noindex.
3. Run `python3 <seo-mode>/scripts/link_graph.py` for orphans (under 3 contextual inbound links) and click depth over 3, and `python3 <seo-mode>/scripts/image_audit.py` for images. Keep the raw output in files and read the tables.
4. Group every issue by cause, not by URL: one template bug that breaks 400 canonicals is one finding.
5. Rank each finding in a tier, then by organic impact inside it (pages with impressions or buyer intent first):

| Tier | Meaning |
|---|---|
| FATAL | Blocks crawling or indexing of money pages |
| REVENUE | Hurts pages that earn |
| COMPOUNDING | Slow structural gains |
| FLUFF | Cosmetic |

   Fix every FATAL before touching FLUFF.
6. For each fix, find the first place it goes wrong in the code (**fix-root-causes**): the template, the router, the CMS field, the build step.
7. Delegate fixes to a `builder` agent, one verifiable unit per commit. Each commit is proven by refetching the affected URLs locally or on a preview (**prove-it-works**). A redirect or noindex on a page with traffic waits for the user.
8. A domain move, subdomain merge or bulk slug rename goes through the Migration playbook.
9. Ship through the Ship playbook, then verify the affected set on the live URLs and recrawl it (**verify-on-the-live-url**).

**Reply:** findings by tier and cause with counts, what was fixed and how it was proven, what is left for the user, spend.
