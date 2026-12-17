### Preferred source

**You own the button and its check. The user owns Google account settings and every manual check.**

1. Decide whether it is worth doing. It is for sites with news or blog content that can reach Top Stories. A landing page alone is not: say so and stop. A subpath site (`example.com/blog`) is not eligible. Facts: `references/preferred-source-facts.md`.
2. Find the canonical host in the site memory (`references/context.md`) or the code (metadata base URL, sitemap config, `SITE_URL`). Host only, no scheme or path. If none is found, report the gap and stop.
3. Define the URL once next to that constant: `https://www.google.com/preferences/source?q=` plus the URL-encoded host.
4. Link with a plain `<a href target="_blank" rel="noopener">`. Do not load Google's `publisher.js`. If the user insists, say why once and follow Google's docs.
5. Have a `builder` agent write one server-rendered component (examples: `references/preferred-source-components.md`):
   - variants `default` (icon, label, short line) and `compact` (icon, label);
   - accessible name ends in "(opens in a new tab)", icon `aria-hidden`;
   - the site's tokens and button primitive, correct in light and dark, visible focus ring, 44px tap target, no horizontal scroll at 375px.
6. Place it at the end of articles and in the footer (compact), no more prominent unless asked. Short copy in the site's voice, such as "Prefer us on Google".
7. Add one test: `href` equals the literal expected URL, `target` is `_blank`, `rel` contains `noopener`, accessible name contains the label and "(opens in a new tab)".
8. Run the test and the repo's lint and type checks (**prove-it-works**). Fetch a page with the button: the deeplink is in the server HTML, `publisher.js` is absent, nothing loads from `google.com` before the click. Check 375px, both themes and the focus ring.
9. Ship through `playbooks/ship.md`. The deploy waits for the user (**smallest-change**).
10. **Verify on the production page** (**verify-on-the-live-url**):
    ```bash
    curl -s https://example.com/some-article | grep -o 'google.com/preferences/source[^"]*'
    curl -s https://example.com/some-article | grep -c 'publisher\.js'   # expect 0
    ```
    Screenshot the live button, labelled with the URL and date.
11. Log the change in the research log. Hand the user two manual checks as pending: the domain appears when searched at `https://www.google.com/preferences/source`, and Search Console includes the site in Search generative AI features if they want the label in AI Mode and AI Overviews.

**Reply:** whether it was worth doing and why, the URL and where the button sits, test and check results, the live screenshot, the two pending manual checks, spend (none).
