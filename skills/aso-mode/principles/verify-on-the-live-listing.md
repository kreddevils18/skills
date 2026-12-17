# Verify on the live listing

A change is done when the live store page in the target storefront shows it, not when the version is approved or the PR merges.

- Open the listing in the real store, in the target country and device language. Check name, subtitle (Play: title, short description), promotional text, screenshots, icon and, for a custom product page, its own link.
- Confirm the keyword returns the app in store search, and at what rank.
- Old text can show for a while after approval. Check again later and record each check.
- For a web change (Smart App Banner, landing page), fetch the live URL and check the rendered output, not the template.
- Evidence is a labelled screenshot of the live listing (date, storefront, device, locale), next to the old one when it changed.
- A custom page or in-app event is done when its link opens in the store and shows the intended content.

## Evidence

Seen 2026-12-17.

- Source: a custom product page is searchable only once approved and visible (https://developer.apple.com/help/app-store-connect/create-custom-product-pages/configure-multiple-product-page-versions/).
- The operator's definition of done for this skill, not a ranking claim.
- Tested by: the live check in `playbooks/ship.md` produces a labelled screenshot per storefront; a change with no screenshot is reported as not done.
