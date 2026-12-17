# Verify on the live listing

A change is done when the live store page in the target storefront shows it, not when the version is approved or the PR merges.

- Open the listing in the real store, in the target country and device language. Check the name, subtitle (Play: title, short description), promotional text, screenshots, icon and, for a custom product page, its own link.
- Confirm the keyword actually returns the app in store search, and at what rank. Say which storefront and which device.
- A page can show the old text for a while after approval. That is not a failure, but it is not done. Check again later and record each check.
- For a web change (Smart App Banner, landing page), fetch the live URL and check the rendered output, not the template.
- Evidence is a labelled screenshot of the live listing with the date, storefront, device and locale, next to a screenshot of the old one when it changed.
- A custom page or in-app event is done when its link opens in the store and shows the intended content.

The sign you skipped this: "approved" in the report and no store page that anyone opened.

## Evidence

Seen 2026-12-17.

- Source: a custom product page is searchable only once it is approved and visible, so approval alone does not prove the page is live (https://developer.apple.com/help/app-store-connect/create-custom-product-pages/configure-multiple-product-page-versions/).
- This is the operator's definition of done for this skill, not a ranking claim.
- Tested by: the live check in `playbooks/ship.md` produces a labelled screenshot per storefront; a change with no screenshot is reported as not done.
