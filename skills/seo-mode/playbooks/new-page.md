### New page

**You own the page plan. Delegate writing and code, review both.** Input: keywords that passed the gate. Without a PASS row, run Keyword research first.

1. Lock the intent from the top 5 and read each page (**the-serp-is-the-spec**). The gain goes in the PR's SEO spec. Three or more tool pages means build a tool, three or more lists means write a list. A mixed SERP is two intents: pick one or skip.
2. No existing URL owns the intent (**one-page-per-intent**). Check the sitemap and ranked keywords.
3. Comparison or alternatives pages follow `references/on-page.md`. Score us against each competitor on each buyer trigger. Lose every trigger and the page does not ship. Report that as the answer.
4. Name the data shape: URL, title, H1, sections, schema type, links in and out, languages.
5. Publish date, written into the PR's SEO spec: a seasonal page per `references/page-types.md`, any other once it passes the checks below.
6. Write the words through `playbooks/content.md`.
7. When the site memory holds a design rule, such as a design frame before UI code, follow it first.
8. Delegate code to a `builder` agent. The brief lists route, metadata, canonical, schema, sitemap entry, image attributes. One verified commit per unit. A syndicated copy carries a canonical to our original. A template page ships the file plus one filled example; a generated file has a test against its source.
9. Each shipped locale gets its own URL, hreflang and translated proof.
10. On ship day run `python3 <seo-mode>/scripts/link_graph.py` on the built site (`--html-dir`) or sitemap (`--sitemap`). The page must be OK (3 or more contextual inbound links; NAV-ONLY and UNDERLINKED fail), at click depth 3 or less, with no anchor warning. Add links and rerun.
11. Run `python3 <seo-mode>/scripts/image_audit.py` on the page. Fix every finding.
12. Ship through `playbooks/ship.md`.

**Reply:** page and keywords, spec followed, PR, live screenshots, link and image audits, what to measure and when, spend.
