### Custom pages

**You own the page plan. Delegate image production, review every page.** Covers App Store custom product pages (CPPs), Play custom store listings, in-app events and Play promotional content. Limits and eligibility live in `references/store-rules.md`.

1. Read `aso/context.md`: the keyword map, the audiences, the campaigns the user runs, the store and the locales. Read the CPP, custom listing, event and promotional content rules in `references/store-rules.md`.
2. Name the reason each page exists. App Store CPPs serve an ad campaign, an audience, or a keyword cluster, up to the limit in `references/store-rules.md`. Play custom store listings serve a country, a user state or a campaign. A page with no stated reason is not built.
3. For a keyword-cluster CPP, take its keywords from the gated list. Run `python3 <aso-mode>/scripts/gate.py` on every candidate first, and keep PASS rows only (**demand-before-metadata**). A CPP built on a keyword that fails the gate is a page nobody finds.
4. Assign a unique keyword set to each CPP that matches its intent (**one-word-one-slot**). A keyword combination owns one page, the default or one CPP. Check each assigned word against the default page's name, subtitle and keyword field, and against the other CPPs, then write the assignment table: page, intent, keywords, slot.
5. Check how the store links a CPP to search and to ads. The App Store matches a CPP to a keyword set you assign in App Store Connect, and to an Apple Ads campaign. Confirm the current behavior in App Store Connect, because it changes (`references/store-rules.md` cites what is confirmed).
6. Write each page's text from its audience's goal: the first three screenshots, and the promotional text where the store allows a per-page one. Tell the same story as the default page, tuned to the intent. Follow `references/writing.md` and `playbooks/screenshots.md`.
7. Check each page's screenshots with `python3 <aso-mode>/scripts/screenshots.py`, the same device checks as the default set.
8. Keep claims true. A page for "budget tracking" shows the budget screen, not a feature the app lacks. Every page follows the same store content rules as the default (**play-by-store-rules**), and `python3 <aso-mode>/scripts/metadata.py` runs on any text field it covers.
9. For in-app events (App Store) and promotional content (Play), draft the name, short and long description, dates, the badge or type, and the card image. The event or content must happen inside the app on those dates. Check each field's limit in `references/store-rules.md`.
10. Do not run the same change on more than one page at once if you plan to read the result. One change per page, with the conversion metric chosen before publishing (**test-one-variable**).
11. Record the baseline: the default page's conversion and impressions by source, per country (**measure-with-the-lag**). A CPP reads against the default page in the same window, not against last month.
12. Save the plan and the assets under `aso/pages/<store>/<page-name>/` and write the page table into `aso/context.md`. Publishing a CPP, a custom store listing, an event or promotional content waits for the user (**never-block-on-the-human**: finish every draft and hand over a list of what is ready).
13. After the user publishes, verify on the live listing: open the CPP URL or the custom listing link in the target storefront and keep a labelled screenshot (**verify-on-the-live-listing**).

**Reply:** the page table (page, intent, keywords, slot, store), the gate result for the keywords, the screenshot checks, the assets written, what waits for the user, spend.
