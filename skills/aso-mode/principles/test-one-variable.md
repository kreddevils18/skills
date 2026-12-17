# Test one variable

Change one thing between control and treatment. Write the metric and decision rule before the test starts. The store's confidence reading decides when it ends.

- App Store product page optimization tests up to three treatments. Play store listing experiments compare listing variants. Confirm current limits in App Store Connect / Play Console first.
- One variable per test: the first screenshot, or the icon, or the caption wording. Never a full redesign as one block.
- Write the metric (product page views to first downloads), the smallest lift worth shipping and the read date before you see data.
- Too few views for a confident result: test a bigger change or wait. Do not read a test the store has not called.
- Change no metadata, ratings prompts or Apple Ads settings on the page during a test. Log anything unavoidable in `aso/context.md`.
- Starting or applying a test pauses for the user.
- Record the result, including tests that lost.

## Evidence

Seen 2026-12-17.

- Source: Google recommends testing one asset at a time (https://support.google.com/googleplay/android-developer/answer/6227309).
- Source: product page optimization runs up to three treatments, planned to reach a result within 90 days (https://developer.apple.com/app-store/product-page-optimization/).
- Not proven: nothing beyond the stores' guidance. Tested by: each test's preregistered metric and the store's confidence reading (`playbooks/conversion-test.md`).
