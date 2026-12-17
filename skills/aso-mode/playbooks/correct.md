### Correct

**You own the mistake classes in this repo.** Change the repo so the next agent can't repeat a mistake the operator corrected. Assume a contributor sees only the files it opened and copies the nearest example.

1. **Find the mistake classes.** Read recent commits, reverts, review comments and agent instruction files. Group the mistakes. A class counts once it has happened twice.
2. **Fix each class at the highest level that works**, per `principles/encode-lessons-in-structure.md`.
   - **Level 1, architecture.** Eliminate it: one owner per state, one supported way per task, hidden internals so the wrong import fails, one source of truth. Delete old ways and dead code.
   - **Level 2, types and lints.** Make the bad state unwritable. If bad code still compiles, add a lint or CI check whose error names the right file or function. If the pattern is already common, fail only when a change adds more.
   - **Level 3, tests.** Test the behavior. Fix or delete tests that pass when behavior breaks or fail when only internals change.
   - **Level 4, docs.** Rules and docs come last, for judgment calls only.
3. **Fix and prove.** Fix the most frequent classes, one commit each. Prove each new check fails on a real past mistake. Run the same command locally and in CI. Exceptions sit on the offending line with a reason, expiry date and a human's approval.
4. **Keep a rule table** in the agent instruction file, each rule paired with its enforcer. On a correction, fix the mistake and add the rule. A rule that existed unenforced is a repeat: fix it at the highest level in the same change. Drop a rule once its mistake is impossible.

**Reply:** each class with its evidence, the level you picked, and why a higher level didn't work.
