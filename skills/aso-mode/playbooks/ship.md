### Ship

**You own what lands and what is live.** Repo changes go through a verified PR. Store changes go to the user or out on a clear yes. Nothing counts as done until the live listing shows it.

1. **Sort the change.** Repo changes take steps 2 to 6. Store changes (anything made in App Store Connect or Play Console, including `fastlane deliver` or metadata uploads) take steps 7 and 8.

2. **Run the no-comments pass before commit** in a git worktree off trunk with no unrelated work, over the caller's files or else the diff against the base branch (default `main`), working tree included. A fresh agent runs it, or you when none is available. Delete every comment `worker.md` does not allow.
   - A comment explaining a workaround means the workaround is the bug. Fix the root cause if it is in scope, else land the smallest in-scope fix and report the rest open. Never add a symptom guard.
   - Fix lint and type suppressions (`eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `# noqa`, `# type: ignore`, `// swiftlint:disable`) that hide a correctness or safety problem.
   - A `do not remove`, `do not change wording` or `talk to X before changing` comment is a constraint. Offer the cheapest in-scope check and wait for approval, then encode it and delete the comment. Without approval, delete it and report it open.

3. **Open the PR.** Title `type(scope): subject`. Body per `worker.md`. Stack follow-ups by base branch. Use `gh pr create`, never `--draft`.

4. **Verify each PR independently.** A fresh agent that did not write the code runs the change as a user would and posts `PASS`, `PASS+NOTES` or `FAIL` on the PR. Fastlane metadata files go through `python3 <aso-mode>/scripts/metadata.py`. CI and bot reviews are not verdicts.

5. **Pick the contiguous verified run from the bottom.** Walk up from the lowest unmerged PR to the first one without `PASS` or `PASS+NOTES`. The PRs below it are the run, the top one the ceiling. A verified PR above an unverified one waits, unless it does not need the code below: then it lands alone on trunk after a fresh verdict.

   A chain rebase gives every PR above it a new SHA: compare `git patch-id` at the verdict SHA with the current head before trusting an older verdict. Patches differing only in tests, docs or lint config keep the verdict when what it ran builds the same at both SHAs apart from noise (a difference that also shows between two builds of the verdict SHA, or an embedded commit SHA). Report each kind of noise with its files.

6. **Ask before deploy, then merge bottom-up.** Merging into the website's deploy branch is a deploy, and an app change ships only with a new build the user submits. Say which branch deploys and which pages change, and wait for a yes. Then, one PR at a time:
   - Merge the lowest unmerged PR with `gh pr merge <pr>` in the repo's merge style (`git log --merges` on trunk). A PR based on its parent's branch merges into it.
   - Read it back with `gh pr view <pr> --json state,mergedAt,baseRefName`: a merge queue can report success when it only queued. Arm `--auto` only where the verdict covers the current head.
   - Retarget the next PR (`gh pr edit <pr> --base <trunk>`), move its patch onto the merge result and push with `--force-with-lease`. Step 5 decides whether its verdict survives.
   - Change nothing else in the stack. Poll `gh pr view <pr> --json state,statusCheckRollup` until the ceiling reads merged, and find out why before acting on a stall. Going past the ceiling takes new verdicts (step 4).

7. **Prepare store changes as files and check them.** A `listing.json` for `python3 <aso-mode>/scripts/metadata.py`, keyword terms for `python3 <aso-mode>/scripts/keyword_field.py`, the image folder for `python3 <aso-mode>/scripts/screenshots.py --store <store> --device <device>`. Fix every error. A warning stays only with a reason in the reply (**play-by-store-rules**).

8. **Hand off, or submit on a clear yes.** Give the user the files, the exact fields and the order, and say which need a new version and review (`references/store-rules.md`). The user confirms in App Store Connect or Play Console. Submit through a connector or fastlane only on a yes to that submission, since a yes to the plan is not one. Resetting ratings on release, a conversion test start, and publishing a page or event each need their own yes. Never report "submitted" as done.

9. **Verify on the live listing** (**verify-on-the-live-listing**). Per target storefront, fetch the listing: the iTunes lookup API with the app id and `country`, or the store page for fields the lookup does not return. Check each changed field and the screenshot order, and screenshot the live listing labelled with storefront and date. Old text still showing is open work with the likely reason, never done. For a website change, fetch the production URL and check the changed tag. The smart app banner has its own check in `playbooks/smart-app-banner.md`.

10. **Record each targeted keyword.** Run `python3 <aso-mode>/scripts/outcomes.py predict --keyword <kw> --store <store> --country <cc> --app <app id> --shipped <YYYY-MM-DD> --verdict <PASS|UNKNOWN|FAIL> --popularity <n> --difficulty <n> --weak <n>` with the gate inputs it passed on. Date the change in the research log in `aso/context.md`, so **measure-with-the-lag** has a start date.

**Reply:** the verified run and ceiling, each PR's verdict and who gave it, what landed and how you confirmed it, what was handed over or submitted and on whose yes, live checks per storefront with screenshots, outcomes rows, and the next gap. End with spend from `ledger.py total`.
