### Report

**You own the numbers and their honesty.**

1. Name the question the report answers: did change X work, how did the site do this month, where do we rank for the money keywords.
2. Pull measured data first: Search Console and analytics for equal windows, the research log for change dates.
3. For rank tracking, use the project's tracker if one exists. A new tracker bills on a schedule, so ask first. Without one, check a fixed keyword list through a SERP API (OpenSEO, treg) and keep the results by date. Never query Google directly from a script (`references/google-policies.md`).
4. Compare each logged change's pages across equal windows after the lag. Name what else could explain the move: an algorithm update, seasonality, a tracking change, a SERP feature, a competitor (**measure-with-the-lag**, **explain-the-number**).
5. For each shipped keyword in `seo/outcomes.tsv` past 8 weeks, record its measured position with `python3 <seo-mode>/scripts/outcomes.py observe`, then run `outcomes.py calibrate` and report the table.
6. Label small samples. A query or prompt set under about 30 is "directional", never a trend. Write "not verified" instead of "indexed" for any URL without a URL Inspection result.
7. Write the report with the answer first, then what changed and what to do next, not charts. With OpenSEO, save it as a report. Without, save markdown in `seo/reports/`.
8. A report is private by default. Publish or share it only when the user asks. A re-run on the same subject replaces the previous report instead of adding a second.
9. The chat gets the link or path, the verdict and the lead action. The report holds the rest.
10. For a monthly report, end by running `playbooks/opportunities.md` on the data already pulled. Put its top 3 under "what to do next". Nothing is built without the user's pick.

**Reply:** the link or path, the verdict, the lead action, what is noise, the top 3 opportunities for a monthly report, spend.
