### Rank drop

**You own the cause.** A drop has a first cause. Find it before changing anything.

1. Frame the drop. Write down the store, the country, the keyword or keyword set, the metric (rank, search impressions, downloads from search) and the window it fell in. If any is missing, take it from `aso/context.md` or the tracker history, and say which you assumed.
2. Check measurement first (**explain-the-number**). Rule each of these in or out by evidence before treating the drop as real:
   - The tracking source changed: a new tracker, a new device or country setting, a different query form.
   - Apple Ads or Play campaign spend changed, which moves installs and the signals ranks lean on.
   - Featuring or a promotion ended: an editorial feature, a Today mention, an in-app event or a Play promotion.
   - Seasonality: the same weeks in a past year moved the same way, or the keyword is seasonal.
   - An algorithm change: the drop starts on the same day for unrelated keywords and unrelated apps, and rivals moved too.
3. Compare equal windows after the lag (**measure-with-the-lag**). Use App Store Connect analytics, App Store search source, and Play Console acquisition by search for the app's own numbers, and the tracker for rank. Pick windows of the same length and weekday mix, one before the drop and one after it, and read the change only once the index delay after a release has passed.
4. Split what fell. Fewer impressions at steady conversion points to rank or indexing. Steady impressions with fewer downloads points to the product page (**win-the-first-screen**): icon, screenshots, rating, a competitor now sitting beside you. Name which of the two it is before looking for a cause.
5. Check our own changes on the start date: releases, metadata submissions, a localization added or removed, a screenshot or icon swap, a price change, a rating that dropped after a bad build, the keyword field rewritten (**one-word-one-slot**: a word moved from one slot to another can drop a keyword combination). Compare the listing before and after through the stored copy in `aso/context.md` and the store's version history.
6. Check the rivals the same way: the live results for the keyword (**the-store-is-the-spec**), who entered the top results and who left, their metadata and screenshot changes in `aso/context.md`, and their update dates. Use `playbooks/competitors.md` for the pull.
7. Find the first cause. Write the premise in one sentence and test it directly before any fix. Fix there, through the matching playbook: `playbooks/metadata.md`, `playbooks/screenshots.md`, `playbooks/ratings-reviews.md` or a bug fix for a rating that fell with a release (**fix-root-causes**).
8. Two failed fixes stop the line. When two fixes built on one premise do not move the number, stop, write down what the premise assumed and test that assumption instead of trying a third fix.
9. Edits that go live pass through the pauses: a metadata submission, a released version, a new page or promo asset all wait for the user. Drafts and branches just happen.
10. Name the date to read recovery, on equal windows after the lag, and add it to `playbooks/report.md` as a check. Log the finding, the cause and the date in `aso/context.md`.

**Reply:** the drop in numbers with store, country, keyword and window, the cause with its evidence, what was ruled out, the fix and its pause status, the recovery check date, spend.
