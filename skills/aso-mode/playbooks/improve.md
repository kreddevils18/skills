### Improve

**You own the change to aso-mode and the evidence for it.** Each proposed change waits for the user's approval.

1. **Pick and name the input before touching a file.**
   - **The outcomes table.** Go to step 2.
   - **A correction from the user.** `playbooks/correct.md`.
   - **A long run.** `playbooks/reflect.md` over the transcript.
   - **Prose that grew.** `playbooks/no-prose.md` over the aso-mode folder (ablation: `playbooks/eval.md`).
2. **Read the outcomes table.** In the app repo, record ranks with `outcomes.py observe --keyword <kw> --store <store> --country <cc> --day <YYYY-MM-DD> --rank <n>` for every shipped keyword past the matured window (`--min-weeks` default 4). Leave `--rank` empty when the app is not found. Then run `python3 <aso-mode>/scripts/outcomes.py calibrate`. Change a gate threshold only with 10 or more matured observations. With fewer it prints `too few to change a threshold. Keep collecting.`: report table and count, change nothing, say when to look again. PASS rows that rarely reach the top 10 mean a threshold is too loose. UNKNOWN or FAIL rows that often do mean too tight. Label every number measured or estimated, with window and storefront (**explain-the-number**).
3. **Propose the change as a PR** to the defaults in `scripts/gate.py` (`--min-popularity`, `--max-difficulty`, `--max-ratings`, `--min-weak`), with the table as evidence in the PR's `Why`. One threshold per PR, update its pinning case in `scripts/tests/test_scripts.py`. Show diff and table, then wait.
4. **Edit a local copy of aso-mode**, never one under `~/.claude/plugins/cache/`. Run `cd <aso-mode> && python3 -m unittest discover -s scripts/tests` and `python3 <aso-mode>/scripts/lint_prose.py` on each prose file you touched. Ship through `playbooks/ship.md`. Never push without approval.
5. **Log both** in the research log of `aso/context.md`.

**Reply:** the input, the evidence (outcomes table with count, correction, or findings), each proposed change with destination and status (approved, waiting, rejected), the check that proves it.
