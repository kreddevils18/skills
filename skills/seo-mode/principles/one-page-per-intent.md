# One page per intent

Each search intent has one URL on the site that owns it. Before adding a page, check whether a page already targets the same intent (`openseo_get_ranked_keywords` with `scope: "exact_url"`, and the site's own sitemap).

- Find cannibalisation in Search Console's query by page view: one query with impressions on two of our URLs.
- Two pages for one intent: merge into the stronger one and redirect the other, with the user's approval when the weaker page has traffic. Check the redirects with `scripts/verify_redirects.py`.
- Languages and markets are separate intents only with their own URL, hreflang and market data.
- Keep a locale only when it is fully translated and earns at least 5% of the default locale's clicks. Otherwise noindex or remove it.
- A syndicated copy elsewhere sets its canonical to our original.
- Keyword maps are tables (keyword, intent, owning URL), kept in the site memory as key pages, not in prose. `scripts/cluster.py` groups keywords by shared results.

The sign you skipped this: two URLs from the same site trading places for one query.
