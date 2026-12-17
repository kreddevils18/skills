### Ratings and reviews

**You own the prompt logic, the review digest and the reply drafts. The user owns what gets posted and any ratings reset.**

1. Name the job: ask for ratings, mine reviews, draft replies, or all three. Read `aso/context.md` first for the current rating, the rating count per store and any past prompt or reply decisions.
2. Rating prompt, App Store and Play. Ask through the system prompt API of each platform, never a custom dialog that mimics it. The per-user limits and the Play quota are in `references/store-rules.md`; do not restate numbers from memory. Place the ask after a success moment the user just completed: a finished task, a streak, an export that worked. Never on launch, never mid-task, never after an error.
3. Never gate or incentivize ratings. Do not ask "do you like the app?" and send only the happy answer to the store. Do not offer rewards, unlocks or credits for a rating or a review. Both stores forbid it (**play-by-store-rules**). If the code already does either, report it and remove it. That is a bug fix, not an option.
4. The prompt is a code change. Hand it to a `builder` agent on a branch: find the success event, call the system prompt there, and read the guard the code needs so it does not call the API more often than the store will show it. Ship it through `playbooks/ship.md`.
5. Mine the reviews. Pull them with the cheapest connector in `references/tools.md`: App Store Connect or Play Console exports first, then a data provider billed per call (**price-before-you-pull**). Quote before a paid pull and stay inside the run budget. Pull one store and one country at a time and keep the raw pull in `aso/reviews/<store>-<country>-<YYYY-MM-DD>.json`.
6. Turn the pull into three files in `aso/reviews/`, each line with a count and a date range:
   - `words.md`: the phrases users use to describe the app and the problem it solves, with counts. These are keyword seeds. They go to `playbooks/keyword-research.md` and still face the keyword gate before they touch metadata (**demand-before-metadata**).
   - `bugs.md`: defects named in reviews, grouped, with counts, app versions and OS versions where the review shows them.
   - `asks.md`: feature requests, grouped, with counts.
7. Separate signal from noise. Under about 30 reviews in the window, label every count "directional". Reviews from a version already replaced describe the old build; say so. Do not infer a trend from one week.
8. Draft replies under `references/writing.md`: thank by naming what the user said, answer the problem, state what changed if something did, no template tone, no pasted support link in every reply. Save drafts in `aso/reviews/replies-<YYYY-MM-DD>.md` with the review text beside each draft. Drafts just happen.
9. Posting a reply is public and goes to a person. Show the user the drafts and wait for their yes per batch. A reply posted on Play or in App Store Connect is also hard to take back.
10. Ratings reset on release. Choosing to reset the App Store rating summary with a new version, or any equivalent Play action, is a pause. State what is lost (the displayed rating and count start again), what is gained, and wait.
11. Log what you learned in `aso/context.md`: the top keyword seeds, the top bugs with counts, the date, the sample size. Put bugs and asks where the user will see them as work, not buried in the file.

**Reply:** what changed or was found, the review sample (store, country, dates, count), the top words, bugs and asks with counts, drafts waiting for approval, any reset decision pending, spend.
