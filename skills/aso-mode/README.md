# aso-mode

A mode for App Store and Google Play listing work. It matches the task to a playbook, checks every keyword against a gate before it takes a slot in the listing, checks field limits, keyword duplication and screenshot sizes by script, prices each paid data call against a run budget, and calls a change done only when the live store listing shows it.

It is self-contained. It calls no other skill, and the data connectors (treg, Monid, or an app store data provider you add) are optional: without them it uses free sources such as the iTunes Search API and your own App Store Connect and Play Console exports, and marks missing gate fields UNKNOWN.

## Install

```sh
npx skills add https://github.com/kreddevils18/skills --skill aso-mode
```

Manual install for Claude Code, with the optional delegate agent:

```sh
git clone https://github.com/kreddevils18/skills
cp -R skills/skills/aso-mode ~/.claude/skills/
cp skills/agents/aso-agent.md ~/.claude/agents/
```

Then run `/aso-mode setup` once. It writes `~/.claude/rules/aso-mode-models.md` (model per role and the per-run research spend), checks which connectors are present, and offers to create `aso/context.md` as the app memory.

## Use

`/aso-mode <task>` in Claude Code. The skill only loads by name.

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
| `SKILL.md`, `worker.md` | The router and the rules every delegate reads first |
| `playbooks/` | 19 playbooks: one per kind of task, plus setup, shipping and self-improvement |
| `principles/` | Store principles and working principles, one file each. Each store principle ends with its evidence: official sources, what is not proven, and the check that tests it |
| `references/` | Connectors and fallbacks, store rules and limits, writing rules, app memory template, Smart App Banner snippets |
| `scripts/` | Python 3 standard library only, with tests: `gate.py`, `ledger.py`, `outcomes.py`, `metadata.py`, `keyword_field.py`, `screenshots.py`, `lint_prose.py` |

Run the tests with `python3 -m unittest discover -s scripts/tests` from this folder.

## Credits

The mode structure, `worker.md`, and the setup, ship, reflect, correct, no-prose and eval playbooks are adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT. Its notice is in `LICENSE`. Store limits and rules cite the Apple Developer and Play Console Help pages listed in `references/store-rules.md`.
