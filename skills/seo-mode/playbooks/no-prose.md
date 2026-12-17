### No prose

**You own what stays as prose.** Replace enforceable rules with code, types, lints or tests, and keep only prose that proves its value under blinded ablation. Scope is the seo-mode folder, or what the caller names.

1. **Inventory and classify.** List every unstructured agent-facing file in scope: `SKILL.md`, `worker.md`, playbooks, principles and references; for a site repo also `AGENTS.md`, `CLAUDE.md`, `.claude/rules/**`, `.claude/skills/**` and spec docs. Record bytes per file and in total before and after. Classify each claim: restates code or types, mechanically enforceable, or irreducible judgment.
2. **Enforce first, delete dead prose** (`principles/encode-lessons-in-structure.md`).
   1. Delete claims that restate code, types, scripts or rules a linter or compiler already enforces.
   2. Convert enforceable claims into types, lints whose errors name the replacement, or tests (in seo-mode, `scripts/`). Verify each new check fails on a real violation, then delete the replaced prose.
   3. Keep operational, risk and policy guardrails until real enforcing code exists and passes.
   4. Shrink always-on root files (`AGENTS.md`, `CLAUDE.md`) to what checks cannot catch. Judgment calls go in on-demand skills or path-scoped rules.

   If no prose survives, or a single short file's survivors are unencodable guardrails, stop and reply briefly with no ablation section. For an audit-only request over several docs, close with a pointer to step 3.
3. **Blinded ablation of surviving prose**, per `playbooks/eval.md`.
   1. Pick 1 or 2 real tasks with an objective rubric and automated probe tests.
   2. Preregister the prune rule, for example: drop the larger text set unless its median beats the smaller by at least 2 points with no probe regressions.
   3. Run 3 fresh isolated replicates per condition on clean commits that differ only in the text under test: A full current instructions and skills; B domain-only instructions; C minimal root instructions, no skills, no extra docs.
   4. Audit raw transcripts for files actually opened (not merely in the system prompt) and cross-condition reads of git history, sibling branches or other runs.
   5. Grade blinded diffs and built artifacts only, with branch names, SHAs and agent notes stripped, using probe tests plus a judge from another vendor and counterbalanced pairwise order.
4. **Report, prune, encode.**
   1. Scorecard across A, B and C: medians, replicate spreads, probe pass rates, bytes before and after.
   2. List every doc never opened, every leak or blinding defect, and every case where extra text helped or hurt.
   3. Delete whatever fails the preregistered rule.
   4. Turn each recurring failure into a test, type or lint, not new prose.

**Reply:** what was deleted, what became a check, what survived and why, and the scorecard when step 3 ran.
