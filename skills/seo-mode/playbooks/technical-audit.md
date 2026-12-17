### Technical audit

**You own the triage. Fix root causes, not symptoms.**

1. Crawl with `openseo_run_site_audit` (quote it first). With no connector, fetch the sitemap and key templates. Meanwhile read robots.txt and Search Console coverage.
2. Free checks on the live site:
   - robots.txt does not block the whole site, CSS or JS.
   - A nonexistent URL returns 404, not 200.
   - Canonical, hreflang and sitemap agree on one URL per page.
   - AI search crawlers (OAI-SearchBot, PerplexityBot, Claude-SearchBot) are not blocked. Training crawlers are the user's choice: report, change nothing.
   - A locale stays only when fully translated and earning 5% of the default locale's clicks. Otherwise list it for the user.
   - Thin pages above about 10% of indexable URLs get noindex first. Disallow only after they leave the index, since a blocked URL cannot show its noindex.
3. Run `python3 <seo-mode>/scripts/link_graph.py` (ORPHAN: no inbound link; NAV-ONLY: only nav or footer links; UNDERLINKED: 1 or 2 contextual; click depth over 3; anchors outside 3 to 7 words) and `python3 <seo-mode>/scripts/image_audit.py`.
4. Group by cause, not URL: one template bug breaking 400 canonicals is one finding.
5. Rank by tier, then organic impact. Fix every FATAL first. FATAL blocks crawling or indexing of money pages. REVENUE hurts pages that earn. COMPOUNDING is slow structural gain. FLUFF is cosmetic.
6. Find where each fix first goes wrong: template, router, CMS field, build step (**fix-root-causes**).
7. Delegate to a `builder` agent, one unit per commit, each proven by refetching affected URLs locally or on a preview (**prove-it-works**). A redirect or noindex on a page with traffic waits for the user.
8. A domain move, subdomain merge or bulk slug rename goes through Migration.
9. Ship through Ship, then verify the affected set live and recrawl (**verify-on-the-live-url**).

**Reply:** findings by tier and cause with counts, fixes and their proof, what is left for the user, spend.
