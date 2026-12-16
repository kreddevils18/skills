# skills

Agent skills by [Kien Hoang](https://kien-hoang.vercel.app/skills). Each skill is a folder with a `SKILL.md`, the open skill format, so it works in Claude Code, Codex, Cursor, OpenCode and any other agent that reads skills.

Some of them are also listed, with install commands and the full instructions, at [kien-hoang.vercel.app/skills](https://kien-hoang.vercel.app/skills).

## Skills

| Skill | Type | What it does |
| --- | --- | --- |
| [smart-app-banner](skills/smart-app-banner) | ASO | Adds, fixes or checks Apple's Smart App Banner (`apple-itunes-app` meta tag) so a website promotes its iOS app in Safari. |
| [google-preferred-source](skills/google-preferred-source) | Marketing | Adds a Google "Preferred source" button as a no-JavaScript deeplink in the site's own component, so readers can pick the site in Top Stories, AI Mode and AI Overviews. |
| [test-audit](skills/test-audit) | Dev | Classifies every test in a suite as retain, fix, consolidate or delete with evidence, then writes a cleanup plan. |
| [in-your-own-words](skills/in-your-own-words) | Thinking | Restates your goal and problem in the agent's own words (in Vietnamese) so you can correct it before work starts. |
| [organization-sameas](skills/organization-sameas) | Marketing | Decides which official profiles belong in a site's schema.org `sameAs`, ships the change and proves it is live. |
| [explainer-infographic](skills/explainer-infographic) | Design | Turns notes, a workflow, a comparison or numbers into one explainer image for X, picking the layout from the shape of the data (20-layout catalog or custom), on a Claude Design canvas. |

## Install

With the [skills CLI](https://github.com/vercel-labs/skills), install one skill:

```sh
npx skills add https://github.com/kreddevils18/skills --skill smart-app-banner
```

Or every skill in this repository:

```sh
npx skills add https://github.com/kreddevils18/skills
```

The CLI asks which agents to install for. To skip the questions, name the agents and install for every project (`-g`):

```sh
npx skills add https://github.com/kreddevils18/skills --skill smart-app-banner -g -a claude-code -a codex
```

List the skills without installing anything:

```sh
npx skills add https://github.com/kreddevils18/skills --list
```

### Copy it yourself

```sh
git clone https://github.com/kreddevils18/skills
cp -R skills/skills/smart-app-banner ~/.claude/skills/
```

| Agent | Every project | One repository |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/<skill>` | `.claude/skills/<skill>` |
| Codex | `~/.agents/skills/<skill>` | `.agents/skills/<skill>` |
| Other agents | the agent's skills folder | the agent's project skills folder |

Keep one copy per agent, or the agent sees the skill twice. Restart the agent after installing.

## Security audits

Every skill is audited before it is published, with the `audit` mode of the `ak:skill-creator` skill: structure and frontmatter validation, prompt lint, and a manual review for executable code, secrets, network access and data exfiltration, instruction overrides and dependencies.

Results live in [`audits/`](audits), one JSON file per skill. Each records the SHA-256 of the `SKILL.md` it covers, so a changed skill shows as not yet audited until it is audited again.

| Skill | Result | Audited |
| --- | --- | --- |
| smart-app-banner | Pass, 7 of 7 checks | 2026-10-14 |
| google-preferred-source | Pass, 7 of 7 checks | 2026-11-17 |
| test-audit | Pass, 7 of 7 checks | 2026-12-04 |
| in-your-own-words | Pass, 7 of 7 checks | 2026-12-04 |
| organization-sameas | Pass, 7 of 7 checks | 2026-12-04 |
| explainer-infographic | Pass, 7 of 7 checks | 2026-12-16 |

## Layout

```
skills/
  <skill-name>/
    SKILL.md     instructions the agent loads
    README.md    what the skill does and how to install it
    references/  optional detail the agent loads when SKILL.md points to it
    LICENSE      notice of the skill it derives from, when it derives from one
audits/
  <skill-name>.json   latest security audit
```

## License

MIT. Skills adapted from other projects keep the original notice in their folder.
