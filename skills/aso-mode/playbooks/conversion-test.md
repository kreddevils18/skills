### Conversion test

**You own the design and the reading. The user owns starting a test, applying a winner and any other live-page change.**

1. **Confirm a test fits.** Check 30 days of product page views. If too thin for a plausible lift, say so and change without a test, reading before and after in `playbooks/report.md`.
2. **Pick the store tool.** App Store: product page optimization. Play: listing experiments. Limits: `references/store-rules.md`; confirm in the console.
3. **Change one variable** (**test-one-variable**) on a first-screen asset (**win-the-first-screen**): icon, first three screenshots or preview video. A set differing in order, copy and style is several variables: split it or say the test covers the whole set.
4. **Build the variant** through `playbooks/screenshots.md`. Change no metadata in that window (**measure-with-the-lag**).
5. **Preregister in `aso/context.md`,** dated and frozen at the start: hypothesis in one sentence; primary metric (normally product page view to download or first install); minimum traffic per variant and run length from the console's estimate; stop rule (store confidence on the primary metric or maximum duration, whichever comes first).
6. **Starting a test is a pause.** Show the plan and wait for the yes; the user starts it. Meanwhile do the next step (**never-block-on-the-human**). Never peek or stop early: read once the stop rule is met, over whole weeks.
7. **Read at the store's confidence.** Both numbers, interval and traffic (**explain-the-number**). A loss or tie is an answer. A higher number in a tie is not a win.
8. **Applying a winner is a pause.** State the effect from the measured range, not the best case. It may need a submission through `playbooks/ship.md`. After applying, keep a labelled screenshot of the live page (**verify-on-the-live-listing**) and read conversion over equal windows after the lag.
9. **Log it** in `aso/context.md`: variable, dates, result, decision. Add an outcomes row only if the test moved a tracked keyword.

**Reply:** plan or result, the one variable, the metric with numbers and traffic, the verdict (win, loss or tie), what waits for the user, spend.
