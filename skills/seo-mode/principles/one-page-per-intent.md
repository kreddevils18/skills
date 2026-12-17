# One page per intent

Each search intent has one owning URL. Before adding a page, check for one (`openseo_get_ranked_keywords` with `scope: "exact_url"`, and the sitemap).

- A keyword that contains another page's keyword ("year in pixels printable" and "year in pixels") gets its own page only when the top 5 for each differ in format or intent. Otherwise it is a section of the existing page.
- Cannibalisation: one query with impressions on two of our URLs in Search Console's query by page view.
- Two pages, one intent: merge into the stronger and redirect the other, with the user's approval when the weaker has traffic. Check with `scripts/verify_redirects.py`.
- A locale is a separate intent only with its own URL, hreflang and market data. Keep it only when fully translated and earning at least 5% of the default locale's clicks; else noindex or remove it.
- A syndicated copy sets its canonical to our original.
- Keyword maps are tables (keyword, intent, owning URL) in the site memory. `scripts/cluster.py` groups keywords by shared results.
