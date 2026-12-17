# Test one variable

A conversion test answers one question. Change one thing between the control and the treatment, write the metric and the decision rule before the test starts, and let the store's own confidence reading decide when it ends.

- App Store product page optimization tests up to three treatments against the original. Play store listing experiments compare listing variants. Confirm the current limits, supported assets and run rules in App Store Connect / Play Console before you design the test.
- One variable per test: the first screenshot, or the icon, or the caption wording. Never a full redesign tested as one block, because a win teaches you nothing.
- Write the metric first (conversion rate from product page views to first downloads), the smallest lift worth shipping, and the date the test is read. Pick them before you see data.
- Traffic decides what is testable. If the page gets too few views for the store to reach a confident result in a reasonable time, test a bigger change or wait for more traffic. Do not read a test the store has not called.
- Do not change metadata, ratings prompts or Apple Ads settings on the same page while a test runs. Log anything unavoidable in the research log.
- Starting or applying a test pauses for the user.
- Record the result in the research log of `aso/context.md`, including the tests that lost.

The sign you skipped this: a "test" that changed the icon, the caption and the screenshot order at once, and a win nobody can explain.

## Evidence

Seen 2026-12-17.

- Source: Google recommends testing changes to one asset at a time (https://support.google.com/googleplay/android-developer/answer/6227309).
- Source: product page optimization runs up to three treatments, planned to reach a result within 90 days (https://developer.apple.com/app-store/product-page-optimization/).
- Not proven: nothing beyond the stores' own guidance. Tested by: each test's preregistered metric and the store's confidence reading (`playbooks/conversion-test.md`).
