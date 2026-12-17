### No prose

**You own what stays as prose.** Prose stays only if checks cannot replace it and blinded ablation proves its value. Scope: the aso-mode folder, or what the caller names.

1. **Inventory and classify.** List every agent-facing prose file in scope, in an app repo including `AGENTS.md`, `CLAUDE.md`, `.claude/rules/**`, `.claude/skills/**` and spec docs. Record byte sizes. Classify each claim: restates code, mechanically enforceable, or irreducible judgment.
2. **Enforce first, delete dead prose**, per `principles/encode-lessons-in-structure.md`.
   - Delete claims that restate code, types, scripts, or rules a linter or compiler enforces. Convert mechanically enforceable claims into types, lints whose errors name the replacement, or tests (`scripts/` for aso-mode). Verify each check fails on a real violation, then delete the replaced prose. Never leave duplicates beside the check.
   - Never delete an operational, runtime or security rule until real enforcing code passes verification.
   - Keep always-on root files to what checks cannot catch. Put task-specific judgment in on-demand skills or path-scoped rules.

   If nothing survives, or only short guardrails in one file, stop and reply. An audit-only request ends with a pointer to step 3.
3. **Run a blinded ablation on surviving prose** per `playbooks/eval.md`. Pick 1 or 2 real tasks with an objective rubric and probe tests. Pre-register the prune rule: drop the larger text set unless its median beats the smaller by at least 2 points with no probe regressions. Run 3 fresh replicates per condition on clean commits differing only in the text under test: A, full current instructions and skills; B, domain-only instructions; C, minimal root instructions, zero skills, zero extra docs. Audit raw transcripts for files opened and cross-condition reads. Grade blinded diffs and built artifacts (branch names, SHAs, agent notes stripped) with probe tests plus a judge from another vendor, pairwise order counterbalanced.
4. **Report, prune, encode failures.** Report the A, B, C scorecard: medians, spreads, probe pass rates, byte sizes. List docs never opened, leaks, blinding defects, and where extra text helped or hurt. Delete every doc, rule or skill that fails the rule. Never keep prose that missed the bar. Turn each recurring failure into a test, type or lint, not prose.

**Reply:** what was deleted, what became a check, what survived and why, and the scorecard if step 3 ran.
