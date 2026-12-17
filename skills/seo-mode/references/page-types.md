# Page types and idea sources

`scripts/gate.py` uses these 15 types for `serp_format`, `page_format` and `page_type`. The type comes from the live SERP (`principles/the-serp-is-the-spec.md`). A keyword never gets a type the SERP does not show.

A number below without a URL is our rule, not sourced. The Title column names a section of `on-page.md`; "top 3" means copy the pattern of the top 3 SERP titles.

## Page types

| Type | SERP signal | Query seeds | Extra rules | Gate profile | Title | Source |
|---|---|---|---|---|---|---|
| guide | Long explainers | "what is X", "X guide", "X for beginners" | A pillar fits 20 to 30 cluster posts. Plan the cluster first. | default | Beginner guide, Complete guide | https://blog.hubspot.com/marketing/pillar-cluster-model-transform-blog |
| how-to | Numbered steps, video | "how to VERB OBJECT", "X tutorial" | - | default | How-to | - |
| definition | Definition in the first lines, People Also Ask | "what is X", "X meaning" | The definition is the first sentence. | default | Definition | - |
| listicle | Ranked lists | "best X", "top X for Y", "X tools" | Name the top pick in the intro. | default | Listicle | - |
| comparison | Two named products side by side | "A vs B", "A or B" | Win at least one buyer trigger and hold 5 sourced competitor facts. Lose every trigger, do not build. | bofu | Comparison | https://ahrefs.com/blog/full-funnel-marketing/ |
| alternatives | Substitutes for one product | "A alternatives", "sites like A" | As comparison. | bofu | Comparison | https://ahrefs.com/blog/full-funnel-marketing/ |
| tool | 3 or more of the top 5 are working tools | "X calculator", "X generator", "free X tool" | The SERP must show real tools. Estimate effort (S, M, L) first. Skip a tool the team cannot build. Links come only when promoted. | default | top 3 | https://ahrefs.com/blog/keyword-analysis-for-seo/ |
| asset | 3 or more of the top 5 are image, PNG or stock download pages | "X png", "X clipart", "X doodle" | Only with images the site owns and licenses. A gallery of variants is one page, not one per image. | default | top 3 | - |
| template | Downloadable files or copy blocks | "X template", "X examples" | Ship the file or block, with one filled example. | default | top 3 | - |
| use-case | Pages for one persona, industry or job | "X for FREELANCERS", "X for INDUSTRY" | Each page needs unique data (a number, a screenshot, a step only that case has). Swapping one variable is spam. Stop when thin pages pass 10% of the set (our rule, not sourced). | default | top 3 | - |
| statistics | "X statistics" lists with dated sources | "X statistics", "X stats YEAR" | Our own measured data, with sample size and method. A restated list is not a build. Links come only when promoted. | default | top 3 | - |
| seasonal | Demand peaks in the same weeks each year | "X YEAR", "X for HOLIDAY" | Publish 6 to 8 weeks before the peak (our rule, not sourced). One URL across years, the year changes in the title only. Window already passed: ship now and date the page for the next peak, never wait a year. | default | Listicle or Guide, with year | - |
| glossary | One entry per term | "X meaning", "what does X mean in FIELD" | One term, one URL. At scale, use-case rules apply. | default | Definition | - |
| checklist | Checkbox lists | "X checklist" | - | default | Checklist | - |
| problem | Fix pages, forum threads | "how to fix X", "X not working" | - | default | Problem | - |
| landing | Product or solution pages | "X software", "X app", "X platform for Y" | Build only where the SERP is product pages. | default | top 3 | - |

## Business potential and rankability

Business potential, 0 to 3 (our rule, not sourced):

| Score | Meaning |
|---|---|
| 3 | The product solves the searcher's problem |
| 2 | The product helps |
| 1 | It can be mentioned in passing |
| 0 | No honest way to mention it. The row fails. |

Cross it with rankability from the gate (https://ahrefs.com/blog/keyword-strategy/): high and high goes first, high and low is a long bet, low and high is a traffic play, low and low is dropped.

Demand is traffic potential when the connector returns it, else volume. Traffic potential is the organic traffic of the #1 result for the parent topic (https://help.ahrefs.com/en/articles/2138010-what-is-the-difference-between-traffic-potential-and-search-volume-in-keywords-explorer).

A page is winnable when at least one top 5 site has authority at or below ours (https://ahrefs.com/blog/keyword-analysis-for-seo/).

## Idea sources

The row's `source` value goes into `opportunities.py`. The six type sources (tool, vs, template, use-case, statistics, seasonal) come from the seeds above.

| Source | What it finds | Free tool | Paid tool (`references/tools.md`) | `source` value | Gate profile |
|---|---|---|---|---|---|
| Search Console striking distance | Positions 4 to 15, volume about 100 or more, KD about 10 or less (https://ahrefs.com/blog/low-hanging-fruit-seo/) | `openseo_get_search_console_performance`, or an export | - | striking | striking |
| Competitor ranked-keyword gaps | 2 or more competitors in the top 10, we absent, volume 20 or more, KD 30 or less. Extend a page, else create one (https://ahrefs.com/blog/content-gap-analysis/) | live SERPs already pulled | `openseo_get_ranked_keywords`, then `openseo_find_serp_competitors` | gap | gap |
| Competitor sitemap diffs | URLs published since the last snapshot | `scripts/sitemap_diff.py` | - | competitor-new | default |
| People Also Ask | Short-answer questions on the SERP | web search | - | question | default |
| AI prompts where the brand is absent | Prompts whose answer names competitors, not us | ask each AI product by hand, save the dated answer | `openseo_research_ai_visibility_prompts`. Recurring checks wait for the user. | ai-prompt | default |
| Analytics site search | What visitors type in the site's search box | `openseo_get_google_analytics_*` | - | site-search | default |
| Reviews, support and sales calls | Questions and objections in customers' words | tickets, call notes, review pages | - | question | default |
| Communities | Threads asking for what we sell | web search with `site:reddit.com` | treg platform endpoints | community | default |
| Product changelog | Shipped features no page covers | the repo's changelog | - | changelog | default |
| Refresh candidates | High traffic and low conversion (conversion work), or high conversion and low traffic (SEO work) (https://blog.hubspot.com/marketing/historical-blog-seo-conversion-optimization) | Search Console plus analytics | - | refresh | striking at positions 4 to 15, else default |
