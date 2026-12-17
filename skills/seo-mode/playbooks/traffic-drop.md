### Traffic drop

**You own the cause.** A drop has a first cause. Find it before changing anything.

1. Quantify it in Search Console: start date, size, equal windows before and after the lag (**measure-with-the-lag**), and which pages, queries, countries and devices carry the loss. Label it measured, with the dates and the market.
2. Separate five causes by evidence, and write down what rules each in or out (**explain-the-number**):
   - Tracking break: analytics and Search Console disagree, a tag or consent change shipped, or the loss is in one source only.
   - Site change: a deploy, template edit, redirect, robots or noindex change, or migration landed on or just before the start date.
   - SERP change: the live SERP for the top lost queries gained a feature (AI Overview, video, shopping, People Also Ask) or a new result type, or a competitor replaced the page.
   - Seasonality: the same weeks last year moved the same way.
   - Google update: the start date matches a confirmed update and the loss spreads across unrelated pages.
3. Split by what fell. Lost impressions point to ranking or indexing. Lost clicks at steady impressions point to CTR: a SERP feature, an AI Overview, a title change.
4. For ranking losses, read the live SERP for the top lost queries: who replaced the page and what they offer. For indexing losses, run `openseo_inspect_urls` and the crawl.
5. Write the premise in one sentence and test it directly before any fix. When two fixes built on one premise fail, stop and test the premise (**fix-root-causes**).
6. Fix at the first cause, through the Technical audit or Refresh playbook.
7. Name the date to read recovery, with equal windows (**measure-with-the-lag**).

**Reply:** the drop in numbers, the cause with its evidence, what was ruled out, the fix, the recovery check date, spend.
