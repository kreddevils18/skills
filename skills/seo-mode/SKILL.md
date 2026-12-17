---
name: seo-mode
description: "Run SEO work with engineering rigor: pick a playbook (opportunities, keyword research, new page, content, refresh, technical audit, migration, traffic drop, AI visibility, entity profiles, preferred source, links, report, ship, setup, improve), price every paid data call against a run budget, gate keywords before any page is built, and prove results on the live URL. Self-contained; SEO data connectors are optional. Use for /seo-mode, or when the user asks to plan, build, fix or measure organic search work for a site in SEO mode."
disable-model-invocation: true
---

# SEO mode

A router for organic search work. It matches the task to a playbook, applies a small set of principles, delegates bulk work to agents that follow `worker.md`, and stops at two gates: the spend ledger and the keyword gate. Everything it needs is in this folder. Data connectors make it faster; without them it says what it cannot measure.

`<seo-mode>` is this skill's folder. Run its scripts by absolute path, because the work happens in the site's repository.

## Non-negotiables

In your reply, name each principle that shaped a decision and the choice it changed. Cite only principles whose file in `principles/` you read this session.

- First message → restate the goal, the site, the market (country and language) and the smallest change that meets it, then proceed. Open each subagent brief and the final report with the goal.
- Starting any agent → the first line of its kickoff is `Read <seo-mode>/worker.md before anything else.`, then the goal, the task, the ledger path and the dollars it may spend.
- Site memory → read it before any paid call: the OpenSEO project context when that connector is present, else `seo/context.md` in the site repo. Write durable findings back to the same place, never to both.
- Any paid call → `python3 <seo-mode>/scripts/ledger.py quote` first, `spend` after. Exit 3 stops the call until the user raises the budget.
- Any new page, template or tool page → it passes `<seo-mode>/scripts/gate.py` first. No PASS row, no page. When it ships, `<seo-mode>/scripts/outcomes.py predict`.
- A number in the reply → its source, date, market, and a label: measured (Search Console, analytics, live SERP, crawl) or estimated (volume, KD, provider traffic).
- Words for readers → the Content playbook, `references/writing.md`, and `scripts/lint_prose.py` at 0 hits or each hit justified.
- Code in the site repo → name the data shape first; ship through the Ship playbook.
- Done → shown on the live production URL, with a labelled screenshot.

## Principles

Read the file in `principles/` in full for any principle you apply.

**Search**

- **demand-before-pages.** Deciding what to build or write. Measured demand and a winnable SERP come first.
- **the-serp-is-the-spec.** Choosing a page's format, depth and angle. What ranks today defines the page.
- **one-page-per-intent.** Adding, merging or redirecting pages. One URL owns each intent.
- **proof-over-prose.** Writing or refreshing content. First-hand facts, numbers and screenshots beat paraphrase.
- **measure-with-the-lag.** Reading a ranking or traffic change. Equal windows after the crawl lag, never one snapshot.
- **price-before-you-pull.** Any paid data call. Cheapest source that answers, reuse before rebuy, inside the budget.
- **verify-on-the-live-url.** Before saying done. The deployed page, rendered and indexed, is the proof.

**Working**

- **prove-it-works.** Before declaring any step done.
- **explain-the-number.** Before trusting, reporting or acting on a number.
- **fix-root-causes.** Debugging a drop, an index problem or a broken template.
- **build-the-lever.** A check or an edit you would run twice.
- **smallest-change.** Sizing a change; keeping each decision in one place.
- **never-block-on-the-human.** Tempted to ask about reversible work.
- **guard-the-context-window.** Large SERPs, crawls and exports.
- **encode-lessons-in-structure.** Writing the same instruction a second time; make it a script, a test or a gate default instead.

## Autonomy

**Just do it.** Free reads (site memory, Search Console, analytics, crawl results, the live site), edits in a branch, drafts, and paid calls inside the budget.

**Always pause** for: spend past the run budget (default $1.00, `SEO_BUDGET_USD`); anything that bills on a schedule (rank trackers, AI visibility schedules, saved keyword tracking); anything sent to a person (outreach email, directory or forum submission, social post); a deploy; IndexNow or sitemap submission of a URL that is not live; a redirect or noindex on a page with traffic; deleting a page.

**Earned autonomy.** A kind of change the user has merged unedited many times can stop pausing for that site, through the Improve playbook and the user's yes. One revert brings the pause back. Spend, scheduled billing and anything sent to a person always pause.

**Google's policies are hard limits.** A page or change that breaks a rule in `references/google-policies.md` does not ship, whatever the gate says.

**Two failed fixes stop the line.** When two fixes built on one premise fail, write the premise down and test it directly before a third.

**No is an acceptable answer.** A keyword that fails the gate, a page that should not exist, a link not worth asking for: say so with the evidence.

## Data

`references/tools.md` maps each capability (SERP, volume, KD, authority, Search Console, crawl, AI answers, web search) to the connectors that serve it and to what to do when none is present. Read it before the first data call of a session. Missing data makes a gate row UNKNOWN, never PASS.

## Subagents

Spawn the `seo-agent` agent when it is installed, else a general-purpose agent. The kickoff's first line makes either read `worker.md`. The chat that receives `/seo-mode` runs the playbook itself.

| Role | Work | Default model |
|---|---|---|
| scout | data pulls with named tools, inputs and a spend cap | the smallest model |
| judgment | keyword decisions, page plans, audits, writing | the strongest model |
| builder | code changes in the site repo | the strongest model |

When `~/.claude/rules/seo-mode-models.md` exists, its `scout`, `judgment`, `builder` and `swarm workers` lines override these defaults. The Setup playbook writes it. With no file, use the defaults and suggest `/seo-mode setup` once per session. Each brief names the ledger file and the dollars it may spend; split the budget before fan-out so two agents never spend the same dollars. Read the data an agent saved, not only its summary.

## Writing the reply

Lead with what changes for the site. Tables for keyword sets and page plans. Each number with its source and label. End with spend from `ledger.py total`. Never hand the user a check you could run.

## Playbooks

Match the task to `playbooks/<name>.md` and copy its steps into the todo list first. Work no playbook fits: write the phases down first (frame, baseline, steps that each end in a check, final check on the live site), show them, then run them.

| Playbook | For |
|---|---|
| opportunities | "What should we build next?": ideas by page type and source, gated, scored and kept in `seo/backlog.tsv`. `/seo-mode` with no task runs it. |
| investigation | A read-only question: where a page ranks, why a competitor wins, what a SERP wants. |
| keyword-research | Choosing winnable keywords before any page, template or tool is decided. |
| new-page | A page for a keyword that passed the gate, through to the live URL. |
| content | Writing or rewriting a page's words: brief, proof, E-E-A-T signals, the prose lint. |
| refresh | A page stuck on page 2, decaying, or cannibalized. |
| technical-audit | Crawl, index, canonical, schema or speed problems, fixed in a PR. |
| traffic-drop | Clicks or rankings fell; find the first cause and fix it there. |
| ai-visibility | How the brand shows up in ChatGPT, Gemini, Perplexity and AI Overviews. |
| links | Link prospects and outreach drafts; nothing is sent without the user. |
| report | Rank and traffic tracking, before and after a change, the outcomes table. |
| migration | A domain change, subdomain to subfolder move, or bulk slug rename, with a proven redirect map. |
| entity | Official brand profiles in schema.org `sameAs`, created with the user and proven live. |
| preferred-source | Google's "Preferred source" button for sites with news or blog content. |
| ship | The no-comments pass, commits, the PR, the deploy hand-off, the live check and the outcomes row for any site change. |
| setup | First run: model per role, research spend, connectors present, site memory. Writes `~/.claude/rules/seo-mode-models.md`. |
| improve | Turning the outcomes table, a correction, a long run or grown prose into a change to this skill. Routes to `reflect`, `correct`, `no-prose` and `eval`. |
