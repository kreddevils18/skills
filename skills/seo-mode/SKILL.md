---
name: seo-mode
description: "Run SEO work with engineering rigor: pick a playbook (opportunities, keyword research, new page, content, refresh, technical audit, migration, traffic drop, AI visibility, entity profiles, preferred source, links, report, ship, setup, improve), price paid data calls against a run budget, gate keywords before any page is built, and prove results on the live URL. Use for /seo-mode, or to plan, build, fix or measure organic search work."
disable-model-invocation: true
---

# SEO mode

`<seo-mode>` is this folder. Run its scripts by absolute path; the work happens in the site's repo. Two gates: the spend ledger and the keyword gate.

## Non-negotiables

Name each principle that shaped a decision and the choice it changed, only if you read its file this session.

- First message: restate goal, site, market (country and language) and smallest change, then proceed. Open each brief and the final report with the goal.
- Any agent kickoff starts with `Read <seo-mode>/worker.md before anything else.`, then the goal, task, ledger path and dollars it may spend.
- Site memory (OpenSEO project context, else `$SEO_DATA/context.md`): read before any paid call; write findings only there.
- `SEO_DATA` is `~/.seo-mode/<domain>/`. Export it at the start of a run. Every working file (backlog, outcomes, spend ledger, competitor snapshots, reports, proof, profile lists) lives there, never in the site repo: the repo holds only what the site serves. With OpenSEO, also log each run's verdicts in the research log.
- Paid call: `python3 <seo-mode>/scripts/ledger.py quote` first, `spend` after. Exit 3 stops it until the user raises the budget.
- New page, template or tool page: needs a PASS row from `<seo-mode>/scripts/gate.py`. On ship, run `<seo-mode>/scripts/outcomes.py predict`.
- A number: source, date, market, and a label, measured (Search Console, analytics, live SERP, crawl) or estimated (volume, KD, provider traffic).
- Words for readers: Content playbook, `references/writing.md`, `scripts/lint_prose.py` at 0 hits or each hit justified.
- Code in the site repo: name the data shape first; ship via the Ship playbook.
- Done: shown on the live production URL, with a labelled screenshot.

## Principles

Read a principle's file in `principles/` before applying it.

**Search**

- **demand-before-pages.** Deciding what to build or write.
- **the-serp-is-the-spec.** Choosing a page's format, depth, subtopics and the one gain over the top 5.
- **one-page-per-intent.** Adding, merging or redirecting pages.
- **proof-over-prose.** Writing or refreshing content.
- **measure-with-the-lag.** Reading a ranking or traffic change.
- **price-before-you-pull.** Any paid data call.
- **verify-on-the-live-url.** Before saying done.

**Working**

- **prove-it-works.** Before declaring any step done.
- **explain-the-number.** Before trusting, reporting or acting on a number.
- **fix-root-causes.** Debugging a drop, index problem or broken template.
- **build-the-lever.** A check or edit you would run twice.
- **smallest-change.** Sizing a change; one place per decision.
- **never-block-on-the-human.** Tempted to ask about reversible work.
- **guard-the-context-window.** Large SERPs, crawls and exports.
- **encode-lessons-in-structure.** Writing the same instruction a second time.

## Autonomy

**Just do it:** free reads, edits in a branch, drafts, paid calls inside the budget.

**Always pause** for: spend past the run budget (default $1.00, `SEO_BUDGET_USD`); anything that bills on a schedule (rank trackers, AI visibility schedules, saved keyword tracking); anything sent to a person (outreach email, directory or forum submission, social post); a deploy; IndexNow or sitemap submission of a URL that is not live; a redirect or noindex on a page with traffic; deleting a page.

**Earned autonomy.** A kind of change the user has merged unedited many times can stop pausing for that site, through the Improve playbook and the user's yes. One revert brings the pause back. Spend, scheduled billing and anything sent to a person always pause.

**Google's policies are hard limits.** A page or change that breaks a rule in `references/google-policies.md` does not ship, whatever the gate says.

**Two failed fixes stop the line.** When two fixes on one premise fail, write the premise down and test it before a third.

**No is an acceptable answer.** Say so, with the evidence.

## Data

Read `references/tools.md` before the first data call. Missing data makes a gate row UNKNOWN, never PASS.

## Subagents

Spawn `seo-agent` when installed, else a general-purpose agent. The chat that got `/seo-mode` runs the playbook itself.

| Role | Work | Default model |
|---|---|---|
| scout | data pulls with named tools, inputs and a spend cap | smallest |
| judgment | keyword decisions, page plans, audits, writing | strongest |
| builder | code changes in the site repo | strongest |

`~/.claude/rules/seo-mode-models.md` (written by Setup) overrides these with its `scout`, `judgment`, `builder` and `swarm workers` lines. Without it, suggest `/seo-mode setup` once per session. Split the budget before fan-out. Read the data an agent saved, not only its summary.

## Reply

Lead with what changes for the site. Tables for keyword sets and page plans. End with spend from `ledger.py total`.

## Playbooks

Copy the matching `playbooks/<name>.md` steps into the todo list first. If none fits, write the phases (frame, baseline, steps each ending in a check, live-site check), show them, then run.

| Playbook | For |
|---|---|
| opportunities | "What should we build next?", kept in `$SEO_DATA/backlog.tsv`. `/seo-mode` with no task runs it. |
| investigation | A read-only question about a ranking, a competitor or a SERP. |
| keyword-research | Winnable keywords before any page or tool is decided. |
| new-page | A page for a gated keyword, through to the live URL. |
| programmatic | Many pages of one pattern from the site's own data, through a data skill in the site repo. |
| content | Writing or rewriting a page's words. |
| refresh | A page on page 2, decaying, or cannibalized. |
| technical-audit | Crawl, index, canonical, schema or speed problems, fixed in a PR. |
| traffic-drop | Clicks or rankings fell. |
| ai-visibility | Brand in ChatGPT, Gemini, Perplexity and AI Overviews. |
| links | Link prospects and outreach drafts; nothing is sent without the user. |
| report | Rank and traffic tracking, the outcomes table. |
| migration | Domain change, subdomain to subfolder move, or bulk slug rename. |
| entity | Official brand profiles in schema.org `sameAs`, with the same name, description and logo everywhere. |
| preferred-source | Google's "Preferred source" button for news or blog sites. |
| ship | No-comments pass, PR, deploy hand-off, live check and outcomes row for any site change. |
| setup | First run: model per role, research spend, connectors, site memory. |
| improve | Outcomes table, a correction, a long run or grown prose into a change to this skill. Routes to `reflect`, `correct`, `no-prose` and `eval`. |
