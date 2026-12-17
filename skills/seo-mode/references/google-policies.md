# Google policies

A page that breaks a rule here does not ship, whatever the gate says. Sources: https://developers.google.com/search/docs/essentials/spam-policies and https://developers.google.com/search/updates. Reread both when a spam or core update lands.

Known policies, not repeated here: cloaking, sneaky redirects, hidden text, keyword stuffing, link spam, scraping, doorways, thin affiliation, expired domains, scam.

Rules easy to miss:

- Back button hijacking: no code that blocks the back button or traps the user, including code from ads or libraries (enforced 2026-06-15).
- Manipulating generative AI responses: hidden prompts or text written to steer AI answers count as spam (2026-05). Win citations with facts on the page.
- FAQ rich results are gone (2026-06-15). New `FAQPage` markup earns nothing, so skip it. Existing markup that matches the page is not a violation; leave it.
- Scaled content: auto-translated pages count as scaled content. Each locale gets a reviewed translation.
- Site reputation abuse: third-party content we host (white label, partners, coupons) is part of the site and edited by us. Never host it to borrow the site's rank.
- Misleading functionality: a tool page delivers the tool on the page, with no bait ads.
- Machine-generated traffic: never query Google from a script. Read rankings from Search Console or a SERP API (OpenSEO, treg).
- Policy circumvention: after a penalty, fix the pages. Never move them to a new subdomain or site.
- Links: a paid or sponsored link carries `rel="sponsored"`, a user-posted link `rel="ugc"`.
- Schema: a business never marks up reviews of itself for stars. `WebSite` markup goes on the home page only.

Content, authorship and AI-draft rules: `references/eeat.md`. Titles, descriptions and schema checks: `references/on-page.md`.

## If a penalty lands

1. Read the Manual Actions report in Search Console. No action listed means an automated demotion or a core update.
2. Fix every affected page, not a sample. Keep the pages crawlable.
3. For a manual action, request review once: the issue, what was fixed, examples of removed or changed content, and links removed (disavow only what you could not remove). Do not resubmit while one is pending. A review takes days to weeks.
4. For an automated demotion there is no request. Fix the pages and wait: Google says recovery takes months. Link value lost to link spam does not come back.
5. After a core update, wait a week after the rollout ends, then compare (`playbooks/traffic-drop.md`). Deleting pages is the last resort.
