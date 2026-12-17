### Ship

**You own what lands and what is live. Repo changes go through a verified PR, store changes go to the user or out on a clear yes, and nothing counts as done until the live listing shows it.** Invoked at the end of every other playbook.

1. **Sort the change into two paths.** A run can have both, and each follows its own steps.
   - **Repo changes** (steps 2 to 8): the website's smart app banner, the in-app rating prompt, fastlane metadata files, any file in the app or website repo.
   - **Store changes** (steps 9 and 10): metadata, screenshots, app previews, custom product pages or store listings, in-app events, conversion tests, made in App Store Connect or Play Console. Fastlane metadata files are a repo change; running `fastlane deliver` or any upload from them is a store change.

2. **Prepare the commits.** Work from a git worktree off trunk, and keep unrelated work out of it. Rebase into small, landable commits.

3. **Run the no-comments pass over the diff before commit.** Scope is the caller's files, else the diff against the base branch (default `main`), working tree included. Hand the scope to a fresh agent that did not write the code, or run it yourself when none is available, and inspect its edits.
   1. Delete every comment in the diff except license headers, public API docs and a constraint the code cannot express. A keep survives only with proof that it is about something we cannot change, such as a store or framework quirk.
   2. A comment that explains a workaround means the workaround is the bug. Make the smallest root-cause fix in scope and remove the workaround. If the root cause is out of scope, land the smallest in-scope fix and report the rest open. Never bolt on a symptom guard.
   3. Audit the diff for lint and type suppressions (`eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `# noqa`, `# type: ignore`, `// swiftlint:disable`). A suppression that hides a correctness or safety problem gets fixed, not kept.
   4. Constraint comments say `do not remove`, `do not change wording`, or `talk to X before changing`. Offer the cheapest in-scope type, runtime, test, or CI check, and wait for the user's approval. If approved, encode the constraint, then delete the comment. Otherwise delete it and report the constraint open.
   5. Count what you deleted, kept, fixed and offered.

4. **Open the PR.** Title: `type(scope): subject`, naming a real symbol when one carries the change. Body per `worker.md`: 40 lines at most, with these `##` headings in order, dropping empty ones: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (only rejected alternatives a reviewer would otherwise ask about), `## Blast Radius`, `## Verification`. Stack follow-ups by base branch. Open PRs ready with `gh pr create`, never with `--draft`.

5. **Verify each PR independently before it lands.** One verifier per PR, a fresh agent that did not write the code, runs the change the way a user would. For the website it builds the site, loads each changed URL locally and checks status and the changed tag. For the rating prompt it builds the app and runs the app's own tests. For fastlane metadata files it runs `python3 <aso-mode>/scripts/metadata.py` on them. It posts `PASS`, `PASS+NOTES`, or `FAIL` on that PR. Only a verdict from an agent that did not write the code counts, because an author checks what it meant to build. Green CI and an approving bot review are not verdicts, because neither runs the change as a user would.

6. **Land only the contiguous verified run rooted at the bottom.** Walk up from the lowest unmerged PR and stop at the first one without `PASS` or `PASS+NOTES`. The PRs below it are the run, and the top one is the ceiling. A verified PR above an unverified one waits, because it cannot land without the code below it. One whose branch neither holds nor needs that code can move onto trunk and land on its own. It needs a fresh verdict first, because its old one ran with that code beneath it and trunk does not have it. A verdict covers a patch, and a chain rebase moves every PR above it to a new SHA without failing any check. Compare `git patch-id` at the verdict SHA with the current head before trusting an older verdict. When the patches differ only in tests, docs, or lint config, the verdict stands if what it ran builds the same at both SHAs apart from noise. Noise is a difference that also shows up between two builds of the verdict SHA, or an embedded commit SHA. Report each kind of noise with its files, so a reader can check the call. The change itself still gets fresh checks and a review, because the old verdict never saw it.

7. **Ask before deploy.** A merge into the branch that deploys the website is a deploy, and an app change ships only with a new build the user submits. Say which branch deploys and which pages change, and wait for a yes. Then land bottom-up, one PR at a time. Always merge the run's lowest unmerged PR with `gh pr merge <pr>` in the merge style the repo already uses (read `git log --merges` on trunk). A PR whose base is still its parent's branch merges into that branch, not trunk. Read the PR back with `gh pr view <pr> --json state,mergedAt,baseRefName`, because a merge command can report success when a merge queue only queued the PR, and a requested auto-merge is not a merge. Arm `--auto` only on a PR whose verdict covers its current head, because it lands whatever head is ready. After a merge lands, retarget the PR whose base was the merged branch to trunk (`gh pr edit <pr> --base <trunk>`), move its patch onto the merge result, and push with `--force-with-lease`. The patch-id rule in step 6 decides whether the verdict survives.

8. **Leave the stack alone while it lands.** The move of the next PR in step 7 is the only change to a branch or base, because a merge lands whatever its branch and base hold at that moment, verdict or not. Re-read each PR with `gh pr view <pr> --json state,statusCheckRollup` until the ceiling reads merged. A base that moves to trunk when its parent merges is expected, not damage to repair. If a merge stalls, find out why before you change anything.

9. **Prepare store changes as files and check them.** Keep each change as a local file: a `listing.json` for `python3 <aso-mode>/scripts/metadata.py`, the keyword terms for `python3 <aso-mode>/scripts/keyword_field.py`, the image folder for `python3 <aso-mode>/scripts/screenshots.py --store <store> --device <device>`. Fix every error. A warning stays only with a reason in the reply (**play-by-store-rules**). The check passing proves the limits and the guideline checks, not that the change wins.

10. **Hand off, or submit on a clear yes.** Submitting is a pause in the router's autonomy list. Give the user the files, the exact fields and the order, and say which need a new version and review, citing `references/store-rules.md` and telling the user to confirm in App Store Connect.
    - App Store name, subtitle, keyword field and screenshots need a new version and its review.
    - Promotional text and the keywords assigned to a custom product page do not need a new version.
    - Play listing changes go to review without a release. Confirm in Play Console.
    Submit through a connector or fastlane only when the user says yes to that submission. A yes to the plan is not a yes to submitting. Resetting ratings on release, a conversion test start, and publishing a page or event each need their own yes. Never report "submitted" as done.

11. **Verify on the live listing once the change is live** (**verify-on-the-live-listing**). For each target storefront, fetch the listing: the iTunes lookup API with the app id and `country`, or the store page, for fields the lookup does not return. Record:
    1. the storefront, the date and the app id;
    2. the new text in each changed field, matched against the file you prepared;
    3. for screenshots, the live set in order, compared with the prepared files;
    4. a screenshot of the live listing, labelled with the storefront and the date.
    A page that still shows old text goes back as open work with the likely reason (review pending, version not released, cache). It is never reported as done. A live page proves the listing, not the rank. Rank is measured later.
    For a website change, fetch the production URL and check the changed tag. The smart app banner has its own live check in `playbooks/smart-app-banner.md`.

12. **Record each targeted keyword.** For every keyword the change targets, run `python3 <aso-mode>/scripts/outcomes.py predict --keyword <kw> --store <store> --country <cc> --app <app id> --shipped <YYYY-MM-DD> --verdict <PASS|UNKNOWN|FAIL> --popularity <n> --difficulty <n> --weak <n>`, with the gate inputs it passed on. Add the change and its date as a dated line in the research log of `aso/context.md`, so **measure-with-the-lag** has a start date. The first read comes after the index delay, in the Report playbook.

13. **Stop at the ceiling.** Extending the run takes new verdicts, so it is a new pass through step 5.

**Reply:** the verified run and its ceiling, each PR's verdict and who produced it, what landed and how you confirmed it, what was handed to the user or submitted and on whose yes, the live-listing checks per storefront with their screenshots, the outcomes rows recorded, and what the next gap needs. End with spend from `ledger.py total`.
