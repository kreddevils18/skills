### Ratings and reviews

**You own the prompt logic, the review digest and the reply drafts. The user owns what gets posted and any ratings reset.**

1. **Name the job.** Ask for ratings, mine reviews, draft replies, or all three. Read `aso/context.md`.
2. **Rating prompt.** Use the platform's system prompt API, never a custom dialog. Limits and quota: `references/store-rules.md`. Ask after a success moment, never on launch, mid-task or after an error.
3. **Never gate or incentivize ratings.** No "do you like the app?" filter. No rewards, unlocks or credits (**play-by-store-rules**). If the code does, remove it as a bug fix.
4. **A `builder` agent adds the prompt** on a branch at the success event, behind an over-call guard. Ship through `playbooks/ship.md`.
5. **Mine reviews** with the cheapest connector in `references/tools.md`: console exports first, then a per-call provider (**price-before-you-pull**). One store and country at a time. Keep the raw pull in `aso/reviews/<store>-<country>-<YYYY-MM-DD>.json`.
6. **Write three files** in `aso/reviews/`, each line with count and date range: `words.md` (user phrases; seeds still face the keyword gate, **demand-before-metadata**), `bugs.md` (with app and OS versions), `asks.md`.
7. **Label small samples.** Under about 30 reviews, every count is "directional". No trend from one week, and flag reviews of a replaced version.
8. **Draft replies** under `references/writing.md` in `aso/reviews/replies-<YYYY-MM-DD>.md`, review text beside each. Posting is a pause: wait for the user's yes per batch.
9. **A ratings reset is a pause.** Resetting the rating summary with a new version (App Store or Play) loses the displayed rating and count. State that and the gain, then wait.
10. **Log it** in `aso/context.md`: top seeds, top bugs with counts, date, sample size.

**Reply:** what was found, review sample (store, country, dates, count), top words, bugs and asks with counts, drafts awaiting approval, pending reset decision, spend.
