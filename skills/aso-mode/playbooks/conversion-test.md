### Conversion test

**You own the test design and the reading of the result. The user owns starting a test, applying a winner and anything else that changes the live page.**

1. Confirm a test is the right tool. A test needs enough traffic to the product page to reach the store's confidence in a sensible time. Read `aso/context.md` and the store's own analytics for product page views in the last 30 days. If traffic is too thin to separate a plausible lift, say so and do the change without a test, with a before and after read in `playbooks/report.md`.
2. Pick the store tool. App Store: product page optimization in App Store Connect. Play: store listing experiments in Play Console. Treatment limits, what can be tested (icon, screenshots, preview video, text) and the duration rules are in `references/store-rules.md`; confirm them in the console before promising anything.
3. One variable per test (**test-one-variable**). Pick the asset the first screen turns on (**win-the-first-screen**): the icon, the first three screenshots or the preview video. A new set of screenshots that differs in order, copy and style at once is several variables. Split it, or accept that the test says only whether the whole set beat the old one, and write that into the plan.
4. Build the variant through its playbook: `playbooks/screenshots.md` for assets, checked by `scripts/screenshots.py`. Do not touch metadata in the same window, a rank change would confuse the result (**measure-with-the-lag**).
5. Preregister before anything starts, in `aso/context.md` with the date:
   - the hypothesis, one sentence, with the reason the variant should convert better;
   - the primary metric, normally conversion rate from product page view to download or first install;
   - the minimum traffic per variant and the minimum run length, from the console's estimate;
   - the stop rule: the store's confidence level on the primary metric, or the maximum duration, whichever comes first.
   Change none of these after the test starts.
6. Starting a test is a pause. Show the user the plan: variable, metric, traffic, stop rule, the treatment and the traffic split. Wait for the yes, then the user starts it in the console (**never-block-on-the-human**: finish the next playbook step while the test is queued).
7. Do not peek and stop early. Read the result once the preregistered stop rule is met. Confirm the test ran through whole weeks so weekday mix does not skew it.
8. Read the result at the store's confidence. Report the control and variant numbers, the interval or confidence the store shows, and the traffic behind them (**explain-the-number**). A loss is an answer. A tie is an answer. Do not call a tie a win because one number is higher.
9. Applying a winner is a pause. State the expected effect from the measured range, not the best case, and wait. Applying changes the live listing and may need a version submission; route that through `playbooks/ship.md`.
10. After applying, check the live page in the target storefront and keep a labelled screenshot (**verify-on-the-live-listing**). Read conversion again over equal windows after the lag.
11. Log the test in `aso/context.md`: variable, dates, result, decision and what it teaches about this app's audience. Add a row to the outcomes table only if the test also moved a tracked keyword.

**Reply:** the plan or the result, the one variable, the metric and its numbers with the traffic behind them, the verdict (win, loss or tie), what waits for the user, spend.
