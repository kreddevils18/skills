### Ship

**You own what lands and what is live.** Invoked at the end of every other playbook.

1. **Commits.** Work in a worktree off trunk, no unrelated work. Small, landable commits.
2. **No-comments pass** over the diff against the base branch (default `main`), by a fresh agent or you.
   1. Delete every comment except license headers, public API docs and constraints the code cannot express. A comment explaining a workaround means the workaround is the bug: fix the root cause in scope, else land the smallest in-scope fix and report the rest open.
   2. Fix suppressions (`eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `# noqa`, `# type: ignore`) that hide a correctness or safety problem.
   3. For a `do not remove` comment, offer the cheapest type, test or CI check and wait for approval, then encode it and delete the comment. Without approval, delete it and report the constraint open.
3. **Open the PR** per `worker.md`, with `gh pr create` and no `--draft`. Name a real symbol in the title when one carries the change. `## Tradeoffs` holds only rejected alternatives a reviewer would ask about. Stack follow-ups by base branch. A page PR body has `## SEO spec` with: keyword; publish date as YYYY-MM-DD; top 5 word range; required subtopics; `Gain: <one item no top 5 page has>`.
4. **Verify each PR independently.** A fresh verifier per PR, never the author, builds the site, loads each changed URL locally, checks status, canonical, robots meta, title, H1, schema and the diff against `references/google-policies.md`. It also checks the SEO spec, **proof-over-prose** and anchor text of 3 to 7 words. It posts `PASS`, `PASS+NOTES` or `FAIL` as a PR comment that names the head SHA, and reruns after any new commit. FIX is not a verdict. CI and bot approvals are not verdicts.
5. **Land only the contiguous verified run from the bottom.** Walk up from the lowest unmerged PR and stop at the first without `PASS` or `PASS+NOTES`; the top of the run is the ceiling. A verified PR above an unverified one waits, unless its branch needs nothing below it: move it onto trunk and land it after a fresh verdict.
6. **Re-check verdicts.** A chain rebase changes SHAs without failing a check. Compare `git patch-id` at the verdict SHA with the current head. If the patches differ only in tests, docs or lint config, the verdict stands when what it ran builds the same at both SHAs apart from noise (a difference that also appears between two builds of the verdict SHA, or an embedded commit SHA); report each noise kind with its files. Any other change needs fresh checks and review.
7. **Ask before deploy.** A merge into the deploying branch is a deploy. Say which branch deploys, which pages change and the publish date, and wait for a yes. A yes to a future date approves that date only. Schedule the merge with the harness scheduler or the site's scheduled publishing (a CMS schedule, or a future `date` hidden until a scheduled rebuild), and re-check step 6 on the day; a changed patch needs a new yes. Land bottom-up, one PR at a time:
   - `gh pr merge <pr>` on the lowest unmerged PR, in the merge style `git log --merges` shows on trunk. A PR whose base is its parent's branch merges into that branch.
   - Confirm with `gh pr view <pr> --json state,mergedAt,baseRefName`. A queued merge or requested auto-merge is not a merge. Arm `--auto` only on a PR whose verdict covers its current head.
   - Then `gh pr edit <pr> --base <trunk>` on the PR based on the merged branch, move its patch onto the merge result, and push with `--force-with-lease`. Step 6 decides whether its verdict survives.
8. **Hands off the stack while it lands.** Step 7's move is the only change to a branch or base. Re-read each PR with `gh pr view <pr> --json state,statusCheckRollup` until the ceiling reads merged. A base moving to trunk when its parent merges is expected. If a merge stalls, find out why before changing anything.
9. **Verify on the live URL once the deploy is live** (**verify-on-the-live-url**). For each changed URL, fetch the production page and record:
   1. status 200;
   2. the intended canonical;
   3. no stray `noindex`;
   4. title and H1 as written;
   5. structured data passing the Rich Results Test on the live URL;
   6. a screenshot of the live page and of the test result, each labelled with URL and date.
   A failed check means a fix in a new PR through this playbook. "Merged" is not done.
10. **Submit only live URLs**, after step 9 passes: `openseo_submit_indexnow_urls` when OpenSEO is present, else ping the sitemap or ask the user to request indexing in Search Console. Ask first for a URL not yet live.
11. **Record each shipped keyword.** For every keyword a shipped page targets, write the predict line into the PR's SEO spec before the deploy and run it after the deploy is live, not at the PR: `python3 <seo-mode>/scripts/outcomes.py predict --keyword <kw> --url <live url> --shipped <YYYY-MM-DD> --verdict <PASS|UNKNOWN|FAIL> --kd <kd> --volume <volume> --weak <weak domains> --profile <profile> --page-type <page type>` with the gate inputs it passed on. Add the change and date to the site memory's research log, so **measure-with-the-lag** has a start date. The first read is 28 days later (Report playbook).
12. **Stop at the ceiling.** Extending the run needs new verdicts (step 4).

**Reply:** the verified run and ceiling, each PR's verdict and author, what landed and how confirmed, live-URL checks with screenshots, what was submitted for crawling, outcomes rows recorded, and what the next gap needs. End with spend from `ledger.py total`.
