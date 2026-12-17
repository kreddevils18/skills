# seo-mode

A mode for organic search work. It matches the task to a playbook, gates every keyword before a page is built, prices each paid data call against a run budget, and calls a change done only when the live URL proves it. The data connectors (OpenSEO, treg, Monid) are optional; without them it marks those gate rows UNKNOWN.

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

Then run `/seo-mode setup` once. It writes `~/.claude/rules/seo-mode-models.md` (model per role and per-run research spend), checks connectors, and offers to create `~/.seo-mode/<domain>/context.md` as the site memory. seo-mode keeps every working file in `~/.seo-mode/<domain>/`, never in the site repo.

## Use

`/seo-mode <task>` in Claude Code. The skill loads only by name.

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

Run the tests with `python3 -m unittest discover -s scripts/tests` from this folder.

## Credits

The mode structure, `worker.md`, and the setup, ship, reflect, correct, no-prose and eval playbooks are adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT. Its notice is in `LICENSE`.
