### New page

**You own the page plan. Delegate writing and code, review both.** Input: keywords that passed the gate. Without a PASS row, run Keyword research first.

1. Lock the intent from the top 5 (**the-serp-is-the-spec**). Three or more tool pages means build a tool, three or more lists means write a list. A mixed SERP is two intents: pick one or skip. Then read the top 5 pages for the consensus: subtopics that 3 or more cover are required, and the page lands inside their word-count range. Name in the PR the one thing the page adds that no top 5 page has: our data, a test, a missing table or tool, a corrected figure (**proof-over-prose**).
2. No existing URL owns the intent (**one-page-per-intent**). Check the sitemap and ranked keywords.
3. Comparison or alternatives pages follow `references/on-page.md`. Score us against each competitor on each buyer trigger. Lose every trigger and the page does not ship. Report that as the answer.
4. Name the data shape: URL, title, H1, sections, schema type, links in and out, languages.
5. Publish date: a seasonal page 6 to 8 weeks before its peak (`references/page-types.md`), any other once it passes the checks below.
6. Write the words through `playbooks/content.md`.
7. Delegate code to a `builder` agent. The brief lists route, metadata, canonical, schema, sitemap entry, image attributes. One verified commit per unit. A syndicated copy carries a canonical to our original.
8. Each shipped locale gets its own URL, hreflang and translated proof.
9. On ship day run `python3 <seo-mode>/scripts/link_graph.py` on the built site (`--html-dir`) or sitemap (`--sitemap`). Need 3 or more contextual links from relevant pages, no ORPHAN, click depth 3 or less. Add links and rerun.
10. Run `python3 <seo-mode>/scripts/image_audit.py` on the page. Fix every finding.
11. Ship through `playbooks/ship.md`: PR, deploy pause, live check, IndexNow once live.
12. Run `python3 <seo-mode>/scripts/outcomes.py predict` (keyword, URL, ship date, gate verdict and inputs, `--profile`, `--page-type`) and log the date in the site memory. First read at 28 days (Report).

**Reply:** page and keywords, spec followed, PR, live screenshots, link and image audits, what to measure and when, spend.
