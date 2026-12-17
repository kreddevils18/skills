# aso-mode

App Store and Google Play listing work: a playbook per task, a keyword gate before any slot, script checks on field limits and screenshot sizes, a run budget for paid data, and done only when the live listing shows it.

Self-contained: it calls no other skill. Connectors (treg, Monid, or your own provider) are optional; without them it uses the iTunes Search API and your App Store Connect and Play Console exports, and marks missing gate fields UNKNOWN.

## Install

```sh
npx skills add https://github.com/kreddevils18/skills --skill aso-mode
```

Manual install with the optional delegate agent:

```sh
git clone https://github.com/kreddevils18/skills
cp -R skills/skills/aso-mode ~/.claude/skills/
cp skills/agents/aso-agent.md ~/.claude/agents/
```

Then run `/aso-mode setup` once: it writes `~/.claude/rules/aso-mode-models.md` (model per role, run spend), checks connectors and offers to create `aso/context.md`.

## Use

`/aso-mode <task>`. The skill loads only by name.

| You say | Playbook |
| --- | --- |
| "Which keywords can this app win on the App Store?" | keyword-research |
| "Rewrite our subtitle and keyword field" | metadata |
| "Our screenshots do not convert" | screenshots, conversion-test |
| "Make a custom product page for the budgeting keywords" | custom-pages |
| "Launch the listing in German and French" | localization |
| "Downloads from search fell this month" | rank-drop |
| "Add the iOS app banner to our website" | smart-app-banner |
| "Did last month's metadata change work?" | report, improve |

## What is inside

| Folder | Holds |
| --- | --- |
| `SKILL.md`, `worker.md` | Router; rules every delegate reads first |
| `playbooks/` | 19 playbooks: tasks, setup, ship, self-improvement |
| `principles/` | One file each; store principles end with their evidence and the check that tests it |
| `references/` | Connectors, store rules, writing rules, app memory template, Smart App Banner snippets |
| `scripts/` | Python 3 standard library only, with tests: `gate.py`, `ledger.py`, `outcomes.py`, `metadata.py`, `keyword_field.py`, `screenshots.py`, `lint_prose.py` |

Run the tests with `python3 -m unittest discover -s scripts/tests` from this folder.

## Credits

The mode structure, `worker.md`, and the setup, ship, reflect, correct, no-prose and eval playbooks are adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT; its notice is in `LICENSE`. Store rules cite the Apple and Google pages listed in `references/store-rules.md`.
