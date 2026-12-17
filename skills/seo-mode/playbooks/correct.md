### Correct

**You own the mistake classes in this repo.** Change the repo so the next agent can't repeat a mistake the operator keeps correcting. Assume every contributor is an agent that sees only the files it opened.

1. **Find the classes.** Read recent commits, reverts, review comments, agent instruction files and comments that explain workarounds. A class counts once it has happened twice.
2. **Fix each class at the highest level that works** (`principles/encode-lessons-in-structure.md`).
   - **Level 1, architecture.** Eliminate it: one owner per piece of state, one supported way per task, internals hidden so the wrong import fails, one source of truth instead of hand-synced lists, dead code deleted.
   - **Level 2, types and lints.** Types so the bad state can't be written. If bad code still compiles, a lint or CI check whose error names what to use instead. If the pattern is already common, fail only when a change adds more.
   - **Level 3, tests.** Test the behavior. Fix or delete tests that pass when the behavior breaks or fail when only internals change.
   - **Level 4, docs.** Agent rules last, for judgment calls only.
3. **Fix and prove.** Fix the most frequent classes now, one commit each. Prove each new check fails on a real past mistake. Run the same command locally and in CI. An exception goes on the offending line with a reason, an expiry date and a human's approval.
4. **Keep the rule table** in the agent instruction file, pairing each rule with what enforces it. If a rule already existed with nothing enforcing it, fix it at the highest level in the same change. Drop a rule once its mistake can't happen.

**Reply:** each class with its evidence, the level you picked, and why a higher level didn't work.
