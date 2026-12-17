# Verify on the live URL

A change is done when the production URL shows it, not when the PR merges.

- Fetch the live URL: status 200, intended canonical, no stray noindex, title, H1 and schema as written, content rendered without JavaScript errors.
- Validate structured data on the live URL (Schema Markup Validator or Rich Results Test).
- After deploy, check indexing with `openseo_inspect_urls`, then submit with `openseo_submit_indexnow_urls`, live URLs only.
- Evidence is a labelled, dated screenshot of the live page or validator result.
