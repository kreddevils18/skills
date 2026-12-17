### Improve

**You own the change to aso-mode and the evidence for it.** Turn what the work showed into a change to this skill's own files. Each proposed change waits for the user's approval.

1. Pick the input. Name it before you touch a file.
   - **The outcomes table.** Go to step 2.
   - **A correction from the user.** Follow `playbooks/correct.md`. The mistake class becomes a check in `scripts/` or a rule at the highest level that works.
   - **A long run.** Follow `playbooks/reflect.md` over the transcript. Its findings route to edits on aso-mode's files.
   - **Prose that grew.** Follow `playbooks/no-prose.md` over the aso-mode folder. Its ablation uses `playbooks/eval.md`.
2. For the outcomes table, run `python3 <aso-mode>/scripts/outcomes.py calibrate` in the app repo. Record observed ranks first with `outcomes.py observe --keyword <kw> --store <store> --country <cc> --day <YYYY-MM-DD> --rank <n>` for every shipped keyword past the matured window (the `--min-weeks` default of 4). Leave `--rank` empty when the app is not found. A gate threshold changes only when calibrate shows 10 or more matured observations. With fewer, it prints `too few to change a threshold. Keep collecting.` Report the table and the count, change nothing, and say when to look again. Read it by gate verdict and difficulty bucket: a bucket whose PASS rows rarely reach the top 10 means the threshold is too loose; a bucket whose UNKNOWN or FAIL rows reach it often means too tight. Label every number measured (a live store search, App Store Connect or Play Console data) or estimated (popularity, difficulty), with its window and storefront (**explain-the-number**), and name what else could explain a miss, such as a weak page, a paid campaign or featuring.
3. Propose the change as a PR to the defaults in `scripts/gate.py` (`--min-popularity`, `--max-difficulty`, `--max-ratings`, `--min-weak`), with the table as evidence in the PR's `Why`. Move one threshold per PR, and add or update the case in `scripts/tests/test_scripts.py` that pins the new value. Show the diff and the table to the user, and wait for approval.
4. Edit a local copy of aso-mode, never a copy under `~/.claude/plugins/cache/`. Run `cd <aso-mode> && python3 -m unittest discover -s scripts/tests` and `python3 <aso-mode>/scripts/lint_prose.py` on each prose file you touched. Ship through `playbooks/ship.md`. Never push without the user's approval.
5. Log what changed and the evidence in the research log of `aso/context.md`, so the next run reads it instead of rediscovering it.

**Reply:** the input you picked, the evidence (the outcomes table with its count, the correction, or the findings), each proposed change with its destination and its status (approved, waiting, rejected), and the check that proves it.
