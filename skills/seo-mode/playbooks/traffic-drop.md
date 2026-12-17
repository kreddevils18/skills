### Traffic drop

**You own the cause.** Find the first cause before changing anything.

1. Quantify in Search Console: start date, size, equal windows around the lag (**measure-with-the-lag**), and the pages, queries, countries and devices carrying the loss. Label it measured.
2. Rule each cause in or out by evidence (**explain-the-number**):
   - Tracking break: analytics and Search Console disagree, a tag or consent change shipped, or one source only shows the loss.
   - Site change: deploy, template edit, redirect, robots or noindex change, or migration on or just before the start date.
   - SERP change: the live SERP for the top lost queries gained a feature (AI Overview, video, shopping, People Also Ask) or a competitor replaced the page.
   - Seasonality: the same weeks last year moved the same way.
   - Google update: the start date matches a confirmed update and the loss spreads across unrelated pages.
3. Lost impressions mean ranking or indexing. Lost clicks at steady impressions mean CTR.
4. Ranking losses: read the live SERP for the top lost queries and who replaced the page. Indexing losses: `openseo_inspect_urls` and the crawl.
5. Write the premise in one sentence and test it before any fix. When two fixes on one premise fail, test the premise (**fix-root-causes**).
6. Fix at the first cause through Technical audit or Refresh.
7. Name the recovery read date, equal windows.

**Reply:** drop in numbers, cause with evidence, what was ruled out, fix, recovery check date, spend.
