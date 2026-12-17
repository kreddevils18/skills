### Report

**You own the numbers and their honesty.**

1. Name the question the report answers: did change X work, how did the app do this month, where do we rank for the money keywords, how did the first screen convert.
2. Pull measured data first. App Store Connect analytics, read on the App Store search source, and Play Console acquisition by search, for equal windows. Use the change dates in `aso/context.md`'s research log. Impressions, product page views, conversion rate and downloads from search are the app's own numbers. Everything else is secondary.
3. Rank checks come from the project's tracker if one exists. A new tracker bills on a schedule, so ask first. Without one, run live store searches for a fixed keyword list in each store and country, and log each result by date in `aso/context.md` (or the rank file named there). Same keywords, same country, same device, same query form each time.
4. Compare each logged change over equal windows after the lag. Name what else could explain the move: Apple Ads or Play campaign spend, an editorial feature or an in-app event ending, seasonality, a tracking change, an algorithm change, a rival's update (**measure-with-the-lag**, **explain-the-number**).
5. For each shipped keyword in `aso/outcomes.tsv` past 4 weeks, record its measured rank with `python3 <aso-mode>/scripts/outcomes.py observe`, then run `outcomes.py calibrate` and report the table. The table shows which gate verdicts earned their rank, and whether a threshold should move once enough has matured.
6. Label small samples. A set of fewer than about 30 keywords, or a window with a few hundred product page views, is "directional", never a trend. Say "not verified" for any rank not read from the live store or the tracker.
7. Conversion reads belong with the rank reads: a rank gain with no download gain points back to the first screen (**win-the-first-screen**). Include the result of any finished conversion test from `playbooks/conversion-test.md`.
8. Write the report with the answer first, then what changed and what to do next, not charts. Save it as markdown in `aso/reports/<YYYY-MM-DD>-<subject>.md`.
9. A report is private by default. Share it only when the user asks. A re-run on the same subject replaces the previous report instead of adding a second.
10. The chat gets the path, the verdict and the lead action. The report holds the rest.

**Reply:** the path, the verdict, the lead action, what is noise, spend.
