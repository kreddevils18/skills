### Custom pages

**You own the page plan. Delegate image production, review every page.** Covers App Store custom product pages (CPPs), Play custom store listings, in-app events and Play promotional content.

1. **Read `aso/context.md`** (keyword map, audiences, campaigns, store, locales) and the limits, eligibility and event rules in `references/store-rules.md`.
2. **Name the reason each page exists.** An ad campaign, audience or keyword cluster for CPPs; a country, user state or campaign for Play listings. No stated reason, no page.
3. **Gate the keywords.** Run `python3 <aso-mode>/scripts/gate.py` on every candidate for a keyword-cluster CPP and keep PASS rows only (**demand-before-metadata**).
4. **Give each CPP a unique keyword set** that matches its intent (**one-word-one-slot**). A keyword combination owns one page. Check each word against the default page and the other CPPs. Write the table: page, intent, keywords, slot.
5. **Confirm in App Store Connect how a CPP links to search and Apple Ads.** It changes; `references/store-rules.md` cites what is confirmed.
6. **Write each page's first three screenshots** and promotional text (where allowed) as the default story tuned to its audience (`references/writing.md`, `playbooks/screenshots.md`). Check them with `python3 <aso-mode>/scripts/screenshots.py` and `python3 <aso-mode>/scripts/metadata.py`. Keep claims true: a "budget tracking" page shows the budget screen (**play-by-store-rules**).
7. **For in-app events and Play promotional content,** draft name, short and long description, dates, badge or type and card image. The event must happen in the app on those dates.
8. **Change one thing per page** and pick the conversion metric before publishing (**test-one-variable**). Baseline: the default page's conversion and impressions by source and country, same window (**measure-with-the-lag**).
9. **Save the plan and assets** under `aso/pages/<store>/<page-name>/` and the page table into `aso/context.md`. Publishing any of them waits for the user: finish every draft first (**never-block-on-the-human**).
10. **After the user publishes,** open the CPP URL or custom listing link in the target storefront and keep a labelled screenshot (**verify-on-the-live-listing**).

**Reply:** page table (page, intent, keywords, slot, store), gate result, screenshot checks, assets written, what waits for the user, spend.
