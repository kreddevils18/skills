### Improve

**You own the change to seo-mode and the evidence for it.** Turn what the work showed into a change to this skill's own files. Each proposed change waits for the user's approval.

1. Pick the input. Name it before you touch a file.
   - **The outcomes table.** Go to step 2.
   - **A correction from the user.** Follow `playbooks/correct.md`. The mistake class becomes a check in `scripts/` or a rule at the highest level that works.
   - **A long run.** Follow `playbooks/reflect.md` over the transcript. Its findings route to edits on seo-mode's files.
   - **Prose that grew.** Follow `playbooks/no-prose.md` over the seo-mode folder. Its ablation uses `playbooks/eval.md`.
   - **The approval history of one site.** Go to step 5.
2. For the outcomes table, run `python3 <seo-mode>/scripts/outcomes.py calibrate` in the site repo. Record observed positions first with `outcomes.py observe` for every shipped keyword past 8 weeks. A gate threshold changes only with 10 or more observed rows of its own profile. With fewer, report the table and the count, change nothing, and say when to look again. `calibrate` reports each `--profile` apart. Read each profile by gate verdict and KD bucket: a bucket whose PASS rows rarely reach the top 10 means the threshold is too loose; a bucket whose UNKNOWN or FAIL rows reach it often means too tight. Label every number measured (Search Console, live SERP) or estimated (KD, volume), with its window and market (**explain-the-number**), and name what else could explain a miss, such as one page's weak content.
3. Propose the change as a PR to the defaults in `scripts/gate.py` (`--max-kd`, `--max-authority`, `--min-weak`, `--min-volume`), with the table as evidence in the PR's `Why`. Name the profile the change applies to (`default`, `striking`, `gap` or `bofu`). Move one threshold of one profile at a time, and add or update the case in `scripts/tests/test_scripts.py` that pins the new value. Show the diff and the table to the user, and wait for approval.
4. Edit a local copy of seo-mode, never a copy under `~/.claude/plugins/cache/`. Run `cd <seo-mode> && python3 -m unittest discover -s scripts/tests` and `python3 <seo-mode>/scripts/lint_prose.py` on each prose file you touched. Ship through `playbooks/ship.md`. Never push without the user's approval.
5. For the approval history, list the agent's PRs on the site by kind of change (`gh pr list --author @me --state all`), and mark each merged as written, edited by the user, closed or reverted. Propose that a kind stop pausing after 20 in a row merged as written. Every edit or rejection also goes through `playbooks/correct.md`. Record an approved change in the site memory and wait for the user's yes.
6. Log what changed and the evidence in the site memory's research log, so the next run reads it instead of rediscovering it.

**Reply:** the input you picked, the evidence (the outcomes table with its count, the correction, or the findings), each proposed change with its destination and its status (approved, waiting, rejected), and the check that proves it.
