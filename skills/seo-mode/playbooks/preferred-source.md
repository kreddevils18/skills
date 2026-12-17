### Preferred source

**You own the button and its check. The user owns Google account settings and every manual check.**

1. Decide whether it is worth doing. It is for sites with news or blog content that can appear in Top Stories. A landing page alone is not worth it: say so and stop. A site that lives on a subpath (`example.com/blog`) is not eligible. Facts and sources are in `references/preferred-source-facts.md`.
2. Find the canonical host in the site memory (`references/context.md`) or the code: the metadata base URL, sitemap config or `SITE_URL`. Use the host only, with no scheme or path. If no host is found, report the gap and stop.
3. Define the URL once, next to that constant: `https://www.google.com/preferences/source?q=` plus the URL-encoded host.
4. Link to it with a plain `<a href target="_blank" rel="noopener">`. Do not load Google's `publisher.js`: it is third-party code, it asks Google on page load and it ignores the site's theme toggle. If the user insists on it, say this once and follow Google's docs.
5. Have a `builder` agent write one server-rendered component in the site's framework (examples in `references/preferred-source-components.md`):
   - two variants: `default` (icon, label, short line) and `compact` (icon, label);
   - the accessible name ends in "(opens in a new tab)", and the icon is `aria-hidden`;
   - the site's own tokens and button primitive, correct in light and dark, a visible focus ring, a 44px tap target and no horizontal scroll at 375px.
6. Place it at the end of articles and in the footer (compact). Go no more prominent unless the user asked. Keep the copy short and in the site's voice, for example "Prefer us on Google".
7. Add one focused test: `href` equals the literal expected URL, `target` is `_blank`, `rel` contains `noopener`, and the accessible name contains the label and "(opens in a new tab)".
8. Run the test and the repo's lint and type checks (**prove-it-works**). Fetch a page with the button and confirm the deeplink is in the server HTML, `publisher.js` is absent, and nothing loads from `google.com` until the click. Check 375px, both themes and the focus ring.
9. Ship through `playbooks/ship.md`. The deploy waits for the user (**smallest-change**: one component, one URL).
10. **Verify on the production page** (**verify-on-the-live-url**):
    ```bash
    curl -s https://example.com/some-article | grep -o 'google.com/preferences/source[^"]*'
    curl -s https://example.com/some-article | grep -c 'publisher\.js'   # expect 0
    ```
    Take a screenshot of the live button labelled with the URL and the date.
11. Log the change in the site memory's research log. Hand the user two manual checks as pending, because you cannot confirm them: the domain appears when searched at `https://www.google.com/preferences/source`, and Search Console includes the site in Search generative AI features if they want the preferred label in AI Mode and AI Overviews.

**Reply:** whether it was worth doing and why, the URL and where the button sits, test and check results, the live screenshot, the two pending manual checks, spend (none).
