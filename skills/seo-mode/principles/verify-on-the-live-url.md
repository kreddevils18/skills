# Verify on the live URL

A change is done when the production URL shows it to Google and to people, not when the PR merges.

- Fetch the live URL: status 200, the intended canonical, no stray noindex, the title, H1 and schema as written, the content rendered without JavaScript errors.
- Validate structured data on the live URL (Schema Markup Validator or Rich Results Test) and keep a screenshot.
- Check indexing with `openseo_inspect_urls` after deploy, then submit with `openseo_submit_indexnow_urls`. Only live URLs are submitted.
- Evidence is a labelled screenshot of the live page or the validator result, with the date.

The sign you skipped this: "merged" in the report and no URL that anyone opened.
