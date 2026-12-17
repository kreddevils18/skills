### Eval

**You own the experiment design.** Scale it to the change: skip full evals for mechanical fixes, and use only controls that can change the merge decision.

**Blinding:**

- No `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate` or `arena` in any directory, file or prompt the candidate sees. Use project-shaped names.
- The candidate prompt reads as an organic user request: the goal, not the meta. Never mention other candidates.
- Never ask which skills, principles or files it applied. Grade chain-following from code shape.
- The judge sees outputs by sanitized label, never model name.
- Comparing two variants: one judge scores both sets in one pass on one scale, blind to the set. Pairwise: swap A/B order across two passes (flips count as ties) and check whether winners are simply longer.

**Steps:**

1. **Preregister.** Freeze variants, tasks, checks, exclusion rule and promote threshold. Pair the variant with an unmodified control on identical `(task, model)` cells. Add a negative-control task when the edit could over-trigger or bloat unrelated work. Ablate multi-part edits (minimal subset or leave-one-out). Write deterministic checks first, and a 3-6 criterion rubric only for subjective dimensions. Hold both back from candidates.
2. **Sanitized environments.** One working dir per candidate with the variant in place and the context an organic task would have.
3. **Organic prompts.** Pilot the baseline once to rule out ceiling or floor effects.
4. **Spawn N candidates** on different models in one message, each with the task, its own output path, and instructions to produce the artifact and a short rationale naming alternatives rejected. If one produces nothing, proceed with N-1 and note it. Run `k >= 2` trials per cell when variance could flip the verdict, report spread or `pass^k`, and call gaps inside noise inconclusive. Set reasoning levels per the Subagents section of `SKILL.md`. An agent that only dispatches, polls or packs runs on `opus medium`.
5. **Grade deterministically first**, then spawn one blinded judge on a different model than the candidates, from another vendor when available. Skip it when deterministic checks decide. The judge is a readonly `Explore` agent that sees outputs by sanitized label and the subjective rubric only.
6. **Check adherence and contamination from transcripts.** Read each candidate's transcript at `~/.claude/projects/<slug>/<session>.jsonl` (slug is the workspace path with each `/` and `.` changed to `-`; subagent transcripts are in `<session>/subagents/`). Never glob `~/.claude/projects/*/`. Confirm treatment opened the variant and control never read sibling variants, git history or other runs. With dropouts or non-adherence, report intention-to-treat totals over all assigned runs before any per-protocol slice.
7. **Read every output yourself**, compare to the judge, and synthesize. Disagreement means a biased model or an ambiguous rubric. For prose or judgment, include blinded baseline-vs-variant pairs.

**Reply:** variant, checks and rubric, per-candidate notes, judge's verdict (if run), blinded pairs (when prose or judgment matters), synthesis, and whether to promote, trim or reject.
