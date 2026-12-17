# Google policies: the rules a page must never break

Read on 2026-12-17 from Google Search Central and Search Console Help. Reread the sources when a spam update or core update lands (https://developers.google.com/search/updates/ranking), and update this file and its date.

A page that breaks a rule here does not ship, whatever the gate says. Breaking one can mean an automated demotion, which takes months to lift, or a manual action on a section or the whole site.

## Rules for seo-mode

| Google policy | Our rule | Applies to |
|---|---|---|
| Scaled content abuse | Every page adds something its rivals lack: data, a test, a screenshot, a worked example. Many pages from one template need unique data on each; stop the set when more than 10% are thin (our rule). Auto-translated pages count as scaled content, so each locale gets a reviewed translation. | new pages, programmatic sets, locales |
| Doorway abuse | No city, region or near-duplicate pages that differ by one word and lead to the same page. Each page answers its own intent (**one-page-per-intent**). | programmatic sets, use-case pages |
| Scraping | Never republish another site's text, feed or media with light changes. Quote at most a line, with the source. | content |
| Thin affiliation | An affiliate or comparison page carries our own test, pricing math or comparison, never the merchant's copy. | vs and alternatives, reviews |
| Keyword stuffing | No keyword lists, city lists or repeated phrases in copy, titles, alt text or descriptions. | content, titles |
| Hidden text and link abuse | Nothing on a page only crawlers see. Tabs, accordions and screen-reader text are fine. | content, templates |
| Cloaking, sneaky redirects | Crawlers and users get the same page. Redirects go to the page that replaces the old one (`scripts/verify_redirects.py`), never by user agent or device. | migration, code |
| Link spam | Never buy, sell or swap links that pass ranking. Paid or sponsored links carry `rel="sponsored"`, user links `rel="ugc"`. No sitewide footer links to other sites, no low-quality directories, no automated link building. Outreach asks for a link once and pays nothing for it. | links, outreach |
| Expired domain abuse | Never buy an expired domain to rank on its old links or name. | domains |
| Site reputation abuse | Never host third-party content (partners, white label, coupons) to borrow the site's rank. Third-party content we host is part of the site and edited by us. | hosting, partnerships |
| Misleading functionality | A free tool page delivers the tool on the page, with no bait ads. | tool pages |
| Malicious practices | No code that blocks the back button or traps the user, including code from ads or libraries (enforced from 2026-06-15). | code, third-party scripts |
| Machine-generated traffic | Never send automated queries to Google. Read rankings from Search Console or a SERP API (OpenSEO, treg). | report, research |
| Manipulating generative AI responses | No hidden prompts or text written to steer AI answers. Win AI citations with facts on the page. | ai-visibility |
| Scam and fraud | No fake business details, fake support pages or impersonation. | entity, schema |
| Policy circumvention | After a penalty, fix the pages. Never move them to a new subdomain or site. | recovery |

## Content signals Google warns about

From "Creating helpful, reliable, people-first content" and "Using generative AI content":
- no word-count targets, and no page written because a topic trends when the site has nothing to add;
- no changed dates without changed content (**proof-over-prose**);
- no invented authors, AI headshots or credentials; the byline is a real person who can stand behind the page;
- AI drafts are allowed; a person checks every fact, title, description, alt text and schema value before ship.

## Titles, descriptions and schema

- One title per page, unique across the site, no keyword lists, under 60 characters (`references/on-page.md`).
- One description per page, unique, summarising the page.
- Schema describes what a user sees on the page, with every required field. No markup on hidden content, no wrong type.
- No fake reviews, no reviews from other sites, no undisclosed incentivised reviews. A business never marks up reviews of itself (`LocalBusiness`, `Organization`) for stars.
- `WebSite` markup on the home page only, one block, with the real site name.
- FAQ rich results are gone (2026-06-15). Do not add `FAQPage` markup for rich results.

## If a penalty lands

1. Read the Manual Actions report in Search Console. No action listed means an automated demotion or a core update.
2. Fix every affected page, not a sample. Keep the pages crawlable.
3. For a manual action, request review once: the issue, what was fixed, examples of removed or changed content, and links removed (disavow only what you could not remove). Do not resubmit while one is pending. A review takes days to weeks.
4. For an automated demotion there is no request. Fix the pages and wait: Google says recovery takes months. Link value lost to link spam does not come back.
5. After a core update, wait a week after the rollout ends, then compare (`playbooks/traffic-drop.md`). Deleting pages is the last resort.

## Sources

- Spam policies: https://developers.google.com/search/docs/essentials/spam-policies
- Search Essentials: https://developers.google.com/search/docs/essentials
- Helpful content: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Generative AI content: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- Outbound links: https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links
- Structured data policies: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- Review snippets: https://developers.google.com/search/docs/appearance/structured-data/review-snippet
- Site names: https://developers.google.com/search/docs/appearance/site-names
- Title links: https://developers.google.com/search/docs/appearance/title-link
- Snippets: https://developers.google.com/search/docs/appearance/snippet
- Manual actions: https://support.google.com/webmasters/answer/9044175
- Spam updates: https://developers.google.com/search/updates/spam-updates
- Core updates: https://developers.google.com/search/updates/core-updates
- Back button hijacking: https://developers.google.com/search/blog/2026/04/back-button-hijacking
- Documentation changes: https://developers.google.com/search/updates
