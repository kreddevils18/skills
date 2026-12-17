# seo-mode

A mode for organic search work. It matches the task to a playbook, checks every keyword against a gate before a page is built, prices each paid data call against a run budget, and calls a change done only when the live URL proves it.

It is self-contained. It calls no other skill, and the data connectors (OpenSEO, treg, Monid) are optional: without them it says what it cannot measure and marks those gate rows UNKNOWN.

## Install

```sh
npx skills add https://github.com/kreddevils18/skills --skill seo-mode
```

Manual install for Claude Code, with the optional delegate agent:

```sh
git clone https://github.com/kreddevils18/skills
cp -R skills/skills/seo-mode ~/.claude/skills/
cp skills/agents/seo-agent.md ~/.claude/agents/
```

Then run `/seo-mode setup` once. It writes `~/.claude/rules/seo-mode-models.md` (model per role and the per-run research spend), checks which connectors are present, and offers to create `seo/context.md` as the site memory.

## Use

`/seo-mode <task>` in Claude Code. The skill only loads by name.

| You say | Playbook |
| --- | --- |
| "Which keywords can we win for this app?" | keyword-research |
| "What should we build next?" | opportunities |
| "Write a page for the keyword that passed" | new-page, content |
| "This post is stuck on page 2" | refresh |
| "Clicks dropped last week" | traffic-drop |
| "We are moving the blog from a subdomain to /blog" | migration |
| "Why does ChatGPT recommend competitors?" | ai-visibility |
| "Add our official profiles to sameAs" | entity |
| "Did last month's pages work?" | report, improve |

## What is inside

| Folder | Holds |
| --- | --- |
| `SKILL.md`, `worker.md` | The router and the rules every delegate reads first |
| `playbooks/` | 21 playbooks: one per kind of task, plus setup, shipping and self-improvement |
| `principles/` | Search principles and working principles, one file each |
| `references/` | Connectors and fallbacks, Google policies, E-E-A-T, on-page rules, page types, writing rules, proof store, site memory |
| `scripts/` | Python 3 standard library only, with tests: `gate.py`, `ledger.py`, `outcomes.py`, `cluster.py`, `opportunities.py`, `sitemap_diff.py`, `verify_redirects.py`, `link_graph.py`, `image_audit.py`, `lint_prose.py` |

Run the tests with `python3 -m unittest discover -s scripts/tests` from this folder.

## Credits

The mode structure, `worker.md`, and the setup, ship, reflect, correct, no-prose and eval playbooks are adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT. Its notice is in `LICENSE`. Search guidance cites the Google Search Central and Ahrefs pages listed in `references/eeat.md`.
