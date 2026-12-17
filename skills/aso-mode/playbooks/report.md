### Report

**You own the numbers and their honesty.**

1. **Name the question,** such as whether change X worked or where we rank for the money keywords.
2. **Pull measured data first.** App Store Connect analytics (App Store search source) and Play Console acquisition by search, over equal windows. Take change dates from the research log in `aso/context.md`.
3. **Rank checks** come from the project's tracker if one exists. A new tracker bills on a schedule, so ask first. Without one, run live store searches for a fixed keyword list per store and country, and log each result by date in `aso/context.md` (or the rank file named there). Same keywords, country, device and query form each time.
4. **Compare each logged change** over equal windows after the lag. Name other explanations: ad spend, an ended feature, seasonality, a tracking or algorithm change, a rival's update (**measure-with-the-lag**, **explain-the-number**).
5. **Calibrate.** For each shipped keyword in `aso/outcomes.tsv` past 4 weeks, record its rank with `python3 <aso-mode>/scripts/outcomes.py observe`, then run `outcomes.py calibrate` and report the table.
6. **Label small samples.** Fewer than about 30 keywords, or a few hundred product page views, is "directional", never a trend. Say "not verified" for any rank not read from the live store or the tracker.
7. **Pair conversion with rank.** A rank gain with no download gain points back to the first screen (**win-the-first-screen**). Include any finished test from `playbooks/conversion-test.md`.
8. **Write the answer first,** then what changed and what to do next. Save as `aso/reports/<YYYY-MM-DD>-<subject>.md`.
9. **Keep it private** unless the user asks to share. A re-run on the same subject replaces the previous report.
10. **Chat gets** the path, the verdict and the lead action.

**Reply:** the path, the verdict, the lead action, what is noise, spend.
