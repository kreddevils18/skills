### Report

**You own the numbers and their honesty.**

1. Name the question (did change X work, the month's results, rank for money keywords).
2. Measured data first: Search Console and analytics over equal windows, the research log for change dates.
3. Rank tracking: use the project's tracker if one exists. A new tracker bills on a schedule, so ask first. Otherwise check a fixed keyword list through a SERP API (OpenSEO, treg), results kept by date.
4. Compare each logged change's pages across equal windows after the lag. Name other explanations: update, seasonality, tracking change, SERP feature, competitor (**measure-with-the-lag**, **explain-the-number**).
5. For each shipped keyword in `$SEO_DATA/outcomes.tsv` past 8 weeks, run `python3 <seo-mode>/scripts/outcomes.py observe`, then `outcomes.py calibrate` and report the table.
6. A set under about 30 queries or prompts is "directional", never a trend. Write "not verified", not "indexed", without a URL Inspection result.
7. Answer first, then what changed and what to do next. With OpenSEO, save it as a report, else markdown in `$SEO_DATA/reports/`.
8. Private by default. Publish only when the user asks. A rerun replaces the old report. The chat gets the link or path, the verdict and the lead action.
9. A monthly report ends by running `playbooks/opportunities.md` on the data already pulled. Its top 3 go under "what to do next". Nothing is built without the user's pick.

**Reply:** link or path, verdict, lead action, what is noise, top 3 opportunities (monthly), spend.
