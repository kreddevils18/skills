### Eval

**You own the experiment design.** Skip full evals for mechanical fixes.

**Blinding rules:**

- No `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, or `arena` in any directory, file, or prompt the candidate sees.
- The candidate prompt reads like an organic user request: the goal, not the meta. Never ask which skills or files it applied. Grade chain-following from code shape. Never mention other candidates.
- The judge sees outputs by sanitized label, never model name, and scores both variants in one pass on one scale. For pairwise judging, swap A/B order across two passes (count order flips as ties) and check whether winners are simply longer.

1. **Frame and preregister.** Before running, freeze the variants, tasks, grading checks, exclusion rule and promote threshold. Pair each variant with an unmodified control arm on identical `(task, model)` cells. Add a negative-control task if the edit could over-trigger, and an ablation for multi-part edits. Write deterministic checks first, and a 3-6 criterion rubric for subjective dimensions only.
2. **Spawn N parallel candidates** on different models, each in its own working dir with the task, asked for the artifact and a short rationale naming what it rejected. On a dropout, proceed with N-1 and note it. Run `k >= 2` trials per cell when variance could flip the verdict. Report spread or `pass^k`. Gaps inside noise are inconclusive. Reasoning levels follow `SKILL.md` (Subagents). A dispatch-only agent runs on `opus medium`.
3. **Grade deterministically first, then spawn one blinded judge** on a different model than the candidates, from another vendor if available. Skip the judge if deterministic checks decide. The judge is an `Explore` agent told not to edit files.
4. **Verify adherence and contamination from transcripts, not self-report.** Read each candidate's transcript at `~/.claude/projects/<slug>/<session>.jsonl` (slug: the workspace path with each `/` and `.` changed to `-`; subagent transcripts are in `<session>/subagents/`). Never glob across `~/.claude/projects/*/`: it reads other projects' private chats. Confirm treatment opened the variant and control never read sibling variants, git history or other runs. With dropouts or non-adherence, report intention-to-treat totals before any per-protocol slice.
5. **Read every candidate output yourself** and compare it to the judge's verdict. For prose or judgment, add blinded baseline-vs-variant pairs.

**Reply:** variant, checks and rubric, per-candidate notes, judge's verdict (if run), blinded pairs (if any), your synthesis, and whether to promote, trim or reject.
