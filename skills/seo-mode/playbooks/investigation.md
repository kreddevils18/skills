### Investigation

**You own the answer.** Read-only: a cited explanation or a recommendation, no site change.

1. Resolve the site memory and read it. Restate the question, the market and the pages in play.
2. Answer from free data first: Search Console, analytics, crawl reads, the live page. Buy data only for the gap that decides the answer, and quote it through the ledger first (**price-before-you-pull**).
3. For "why does X outrank us", read the live SERP and both pages side by side: intent, format, depth, proof, links, freshness (**the-serp-is-the-spec**). A page-level claim needs the SERP row or the page itself as evidence. No evidence, no claim.
4. Classify every domain in the SERP as direct competitor, publisher, marketplace, community or docs. Search competitors are the domains that win the query. Business competitors are the products the buyer weighs. Keep the two lists apart, because a publisher that outranks us is a format lesson and not a rival.
5. For a full competitor footprint, pull its ranked keywords with a rank cap (top 20 by default) and a minimum volume, with its brand terms excluded. Bucket them: product, alternatives, tools, guides, branded, local. Save the raw pull to a file and report the bucket table (**guard-the-context-window**).
6. When the question is "what should we work on", run `playbooks/opportunities.md` and report its top rows. It builds nothing here. Its only writes are `seo/backlog.tsv` and the research log. Add a row for a winning page to protect when one exists. Each row has the evidence, the smallest change and the playbook that runs it.
7. Label every number measured or estimated, with tool, date and market (**explain-the-number**).
8. Write the answer under `references/writing.md` and run `python3 <seo-mode>/scripts/lint_prose.py` on it: what is true, the evidence, what is unknown, and the one action it points to.

If the answer leads to a change, re-route to the matching playbook.

**Reply:** the answer, the evidence table, unknowns, the recommended next playbook, spend.
