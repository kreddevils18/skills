### New page

**You own the page plan. Delegate writing and code, review both.** Input: keywords that passed the gate. Without a PASS row, run Keyword research first.

1. Lock the intent from the top 5 results before anything else (**the-serp-is-the-spec**). Three or more tool pages means build a tool. Three or more lists means write a list. Note the SERP features and who they cite. A mixed SERP is two intents: pick one or skip the keyword.
2. Check cannibalization (**one-page-per-intent**): no existing URL owns this intent. Check the sitemap and the site's ranked keywords.
3. For a comparison or alternatives page, follow `references/on-page.md`. List the buyer triggers, score us against each competitor on each trigger, and do not ship the page when we lose on every trigger. Report that as the answer.
4. Name the data shape: URL, title, H1, sections, schema type, internal links in and out, languages. In the site repo this is the content model or the route the code renders.
5. Pick the publish date. A seasonal page goes live 6 to 8 weeks before its peak (`references/page-types.md`). Any other page goes live as soon as it passes the checks below. Put the date in the PR body and the backlog notes.
6. Write the words through the Content playbook (`playbooks/content.md`).
7. Delegate the code to a `builder` agent. The brief lists the route, metadata, canonical, schema, sitemap entry and image attributes. One commit per unit, each verified. A copy syndicated elsewhere carries a canonical to the original on our site.
8. Per locale the site ships, the same page with its own URL, hreflang and translated proof.
9. Check internal links on ship day. Run `python3 <seo-mode>/scripts/link_graph.py` against the built site (`--html-dir`) or the sitemap (`--sitemap`). The new page needs at least 3 contextual links from existing relevant pages, is not an ORPHAN, and sits at click depth 3 or less. Add the missing links and run it again.
10. Run `python3 <seo-mode>/scripts/image_audit.py` on the page: alt text, file size, dimensions, fetchpriority. Fix every finding.
11. Ship through `playbooks/ship.md`: the PR, the deploy pause, the live check, IndexNow after the page is live.
12. Record the ship with `python3 <seo-mode>/scripts/outcomes.py predict` (keyword, URL, ship date, gate verdict and its inputs, plus `--profile` and `--page-type`) and log the date in the site memory. The first read is 28 days later (Report playbook).

**Reply:** the page and its keywords, the spec it follows, the PR, live screenshots, link and image audit results, what to measure and when, spend.
