# Page types and idea sources

The Opportunities playbook proposes pages by type and from a named source. This file holds both lists. `scripts/gate.py` uses the same 15 types for `serp_format`, `page_format` and `page_type`. The type comes from the live SERP (`principles/the-serp-is-the-spec.md`), so a keyword never gets a type the SERP does not show.

Anything stated as a number below without a URL is our rule, not sourced.

## Page types

| Type | SERP signal | Query patterns for seeds | Extra rules | Gate profile | Title pattern | Source |
|---|---|---|---|---|---|---|
| guide | Long explainers, pillar pages | "what is X", "X guide", "X for beginners" | A pillar is broad enough for 20 to 30 cluster posts. Plan the cluster before the pillar. | default | `on-page.md`: Beginner guide, Complete guide | https://blog.hubspot.com/marketing/pillar-cluster-model-transform-blog |
| how-to | Numbered steps, video | "how to VERB OBJECT", "X tutorial" | None beyond `on-page.md`. | default | `on-page.md`: How-to | none |
| definition | A definition in the first result lines, People Also Ask | "what is X", "X meaning", "X definition" | The definition is the first sentence. | default | `on-page.md`: Definition | none |
| listicle | Ranked lists, "best of" pages | "best X", "top X for Y", "X tools" | The top pick is named in the intro. | default | `on-page.md`: Listicle | none |
| comparison | Two named products side by side | "A vs B", "A or B", "A compared to B" | We win on at least one buyer trigger, and the page holds 5 sourced competitor facts. If we lose on every trigger, do not build it. | bofu | `on-page.md`: Comparison | https://ahrefs.com/blog/full-funnel-marketing/ |
| alternatives | Lists of substitutes for one product | "A alternatives", "alternative to A", "sites like A" | Same as comparison. | bofu | `on-page.md`: Comparison | https://ahrefs.com/blog/full-funnel-marketing/ |
| tool | 3 or more of the top 5 are working tools with inputs | "X calculator", "X generator", "X checker", "X converter", "free X tool" | The SERP must show real tools. Estimate build effort (S, M or L) before scoring. Skip a tool the team cannot produce. A tool attracts links only when it is promoted. | default | none in `on-page.md`: copy the pattern of the top 3 titles | https://ahrefs.com/blog/linkable-assets/ and https://ahrefs.com/blog/keyword-analysis-for-seo/ |
| template | Downloadable files or copy blocks | "X template", "X examples", "free X template" | The page ships the file or block itself, with one filled example. | default | none in `on-page.md`: copy the pattern of the top 3 titles | none |
| use-case | Pages for one persona, industry or job | "X for FREELANCERS", "X for INDUSTRY", "X for JOB" | Every page needs unique data (a number, a screenshot, a step only that case has). Swapping one variable is spam. Stop adding pages when thin pages pass 10% of the set (our rule, not sourced). | default | none in `on-page.md`: copy the pattern of the top 3 titles | https://backlinko.com/programmatic-seo, https://developers.google.com/search/docs/essentials/spam-policies and https://developers.google.com/search/docs/fundamentals/using-gen-ai-content |
| statistics | "X statistics" lists with a dated source line | "X statistics", "X stats YEAR", "X trends" | Needs measured data with sample size and method. We publish our own numbers. A restated list of other sites' numbers is not a build. Studies attract links only when promoted. | default | none in `on-page.md`: copy the pattern of the top 3 titles | https://ahrefs.com/blog/linkable-assets/ |
| seasonal | Demand that peaks in the same weeks each year | "X YEAR", "X for HOLIDAY", "X season" | Ship before the peak: publish 6 to 8 weeks ahead (our rule, not sourced). Keep one URL across years and change the year in the title only (`on-page.md`). | default | `on-page.md`: Listicle or Guide, with the year in the title | none |
| glossary | One entry per term | "X meaning", "what does X mean in FIELD" | One term, one intent, one URL. Generated at scale, it follows the use-case rules. | default | `on-page.md`: Definition | https://developers.google.com/search/docs/essentials/spam-policies |
| checklist | Checkbox lists, printable | "X checklist", "X audit checklist" | None beyond `on-page.md`. | default | `on-page.md`: Checklist | none |
| problem | Fix pages, forum threads | "how to fix X", "X not working", "X error" | None beyond `on-page.md`. | default | `on-page.md`: Problem | none |
| landing | Product or solution pages | "X software", "X app", "X platform for Y" | Build only where the SERP is product pages. A sales page cannot rank where Google shows guides. | default | none in `on-page.md`: copy the pattern of the top 3 titles | none |

Programmatic and scaled pages: Google treats scaled content abuse as covering human and automated pages that add no value. Each page needs data that only that page has (https://backlinko.com/programmatic-seo, https://developers.google.com/search/docs/essentials/spam-policies, https://developers.google.com/search/docs/fundamentals/using-gen-ai-content).

## Business potential and rankability

Score business potential from 0 to 3. Cross it with rankability from the gate (https://ahrefs.com/blog/keyword-strategy/):

| Business potential | Rankability | Action |
|---|---|---|
| High | High | Go first |
| High | Low | A long bet |
| Low | High | A traffic play |
| Low | Low | Dropped |

The scale for each level (our rule, not sourced):

| Score | Meaning |
|---|---|
| 3 | The product solves the problem the searcher has |
| 2 | The product helps with it |
| 1 | The product can be mentioned in passing |
| 0 | There is no honest way to mention it. The row fails. |

Demand is traffic potential when the connector returns it, else volume. Traffic potential is the organic traffic of the #1 result for the parent topic (https://help.ahrefs.com/en/articles/2138010-what-is-the-difference-between-traffic-potential-and-search-volume-in-keywords-explorer). It beats volume for a keyword whose parent topic is bigger than the keyword itself.

A page is winnable when at least one site in the top 5 has authority at or below ours (https://ahrefs.com/blog/keyword-analysis-for-seo/).

## Idea sources

The `source` value goes on each row of `opportunities.py`. The six type sources (tool, vs, template, use-case, statistics, seasonal) come from the seeds in the table above. The rest come from data the site or its market already holds.

| Source | What it finds | Free tool | Paid tool (`references/tools.md`) | `source` value | Gate profile |
|---|---|---|---|---|---|
| Search Console striking distance | Queries at positions 4 to 15 with volume about 100 or more and KD about 10 or less (https://ahrefs.com/blog/low-hanging-fruit-seo/) | `openseo_get_search_console_performance`, or a Search Console export | none | striking | striking |
| Competitor ranked-keyword gaps | Keywords at least 2 competitors rank for in the top 10 where we do not, volume 20 or more, KD 30 or less. Extend an existing page, otherwise create one (https://ahrefs.com/blog/content-gap-analysis/). | the live SERPs already pulled | `openseo_get_ranked_keywords`, then `openseo_find_serp_competitors` | gap | gap |
| Competitor sitemap diffs | URLs a competitor published since the last snapshot | `scripts/sitemap_diff.py` | none | competitor-new | default |
| People Also Ask | Questions with a short answer on the SERP | web search (Monid free search, or your own) | none | question | default |
| AI prompts where the brand is absent | Prompts whose answer names competitors and not us | ask each AI product by hand and save the answer with the date | `openseo_research_ai_visibility_prompts`. Recurring checks wait for the user. | ai-prompt | default |
| Analytics site search | What visitors type into the site's own search box | `openseo_get_google_analytics_*` | none | site-search | default |
| Reviews, support and sales calls | Questions and objections in customers' words | the user's own tickets, call notes and review pages | none | question | default |
| Communities | Threads where people ask for what we sell | web search with `site:reddit.com` | treg platform endpoints | community | default |
| Product changelog | Features shipped that no page covers | the site repo's changelog or release notes | none | changelog | default |
| Refresh candidates | Existing pages with high traffic and low conversion (conversion work) or high conversion and low traffic (SEO work), from HubSpot's matrix (https://blog.hubspot.com/marketing/historical-blog-seo-conversion-optimization) | Search Console plus analytics | none | refresh | striking when the row has a position of 4 to 15, else default |
