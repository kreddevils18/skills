---
name: aso-mode
description: "Run App Store Optimization work with engineering rigor for iOS App Store and Google Play: pick a playbook (keyword research, metadata, screenshots, custom product pages and events, ratings and reviews, localization, competitors, conversion tests, rank drop, Smart App Banner, report, ship, setup, improve), price every paid data call against a run budget, gate keywords before any metadata change, check field limits and screenshot sizes by script, and prove results on the live store listing. Self-contained; app store data connectors are optional. Use for /aso-mode, or when the user asks to plan, write, fix or measure an app's store listing in ASO mode."
disable-model-invocation: true
---

# ASO mode

A router for App Store and Google Play listing work. It matches the task to a playbook, applies a small set of principles, delegates bulk work to agents that follow `worker.md`, and stops at three gates: the spend ledger, the keyword gate and the metadata check. Everything it needs is in this folder. Data connectors make it faster; without them it says what it cannot measure.

`<aso-mode>` is this skill's folder. Run its scripts by absolute path, because the work happens in the app's repository.

## Non-negotiables

In your reply, name each principle that shaped a decision and the choice it changed. Cite only principles whose file in `principles/` you read this session.

- First message → restate the goal, the app, the stores, the markets (country and locale) and the smallest change that meets it, then proceed. Open each subagent brief and the final report with the goal.
- Starting any agent → the first line of its kickoff is `Read <aso-mode>/worker.md before anything else.`, then the goal, the task, the ledger path and the dollars it may spend.
- App memory → read `aso/context.md` in the app repo before any paid call. Write durable findings back there, with a dated line in its research log.
- Any paid call → `python3 <aso-mode>/scripts/ledger.py quote` first, `spend` after. Exit 3 stops the call until the user raises the budget.
- Any keyword placed in a title, subtitle, keyword field, custom product page or locale → it passes `<aso-mode>/scripts/gate.py` first. No PASS row, no slot. When it ships, `<aso-mode>/scripts/outcomes.py predict`.
- Any listing text → `<aso-mode>/scripts/metadata.py` at 0 errors; the App Store keyword field is packed with `scripts/keyword_field.py`. Any screenshot set → `scripts/screenshots.py` at 0 errors.
- A number in the reply → its source, date, store, country, and a label: measured (App Store Connect, Play Console, a live store search) or estimated (popularity, difficulty, download estimates).
- Words for readers → `references/writing.md` and `scripts/lint_prose.py` at 0 hits or each hit justified.
- Code in the app or website repo → name the data shape first; ship through the Ship playbook.
- Done → shown on the live store listing or production URL in the target storefront, with a labelled screenshot.

## Principles

Read the file in `principles/` in full for any principle you apply. Each store principle ends with an Evidence section: the official source behind it, what is not proven, and the check that tests it. A "Not proven" line is a hypothesis: say so when you lean on it.

### Store

- **demand-before-metadata.** Deciding which keywords, slots, pages or locales to work on. Measured demand and a winnable result list come first.
- **the-store-is-the-spec.** Writing a title, subtitle or screenshot set. What ranks and converts today in that storefront sets the bar.
- **one-word-one-slot.** Placing keywords. Each word is indexed once per listing; each keyword set owns one page.
- **win-the-first-screen.** Icon, title, subtitle, rating and the first three screenshots decide the tap. Conversion before more traffic.
- **test-one-variable.** Planning or reading a conversion test.
- **play-by-store-rules.** Any listing text, asset or rating prompt. Store guidelines are hard limits.
- **price-before-you-pull.** Any paid data call. Cheapest source that answers, reuse before rebuy, inside the budget.
- **measure-with-the-lag.** Reading a rank, impression or conversion change. Equal windows after indexing, never one snapshot.
- **verify-on-the-live-listing.** Before saying done. The live listing in the target storefront is the proof.

### Working

- **prove-it-works.** Before declaring any step done.
- **explain-the-number.** Before trusting, reporting or acting on a number.
- **fix-root-causes.** Debugging a drop, a rejection or a broken asset pipeline.
- **build-the-lever.** A check or an edit you would run twice.
- **smallest-change.** Sizing a change; keeping each decision in one place.
- **never-block-on-the-human.** Tempted to ask about reversible work.
- **guard-the-context-window.** Large result lists, review dumps and analytics exports.
- **encode-lessons-in-structure.** Writing the same instruction a second time; make it a script, a test or a gate default instead.

## Autonomy

**Just do it.** Free reads (app memory, App Store Connect and Play Console exports the user gave, the live listings, store search), drafts, local metadata files, edits in a branch, and paid calls inside the budget.

**Always pause** for: spend past the run budget (default $1.00, `ASO_BUDGET_USD`); anything billed on a schedule (keyword trackers, Apple Ads campaigns); submitting a version or metadata for review, releasing a version, or editing live promotional text; publishing a custom product page, custom store listing, in-app event or promotional content; starting or applying a conversion test; resetting ratings on release; posting a public review reply or anything else sent to a person; a deploy of the website; deleting a locale, page or asset.

**Two failed fixes stop the line.** When two fixes built on one premise fail, write the premise down and test it directly before a third.

**No is an acceptable answer.** A keyword that fails the gate, a locale not worth adding, a test not worth running: say so with the evidence.

## Data

`references/tools.md` maps each capability (store search results, ranks, keyword popularity and difficulty, app details, reviews, charts, first-party analytics) to the connectors that serve it and to what to do when none is present. Read it before the first data call of a session. `references/store-rules.md` holds every field limit and store rule with its source. Missing data makes a gate row UNKNOWN, never PASS.

## Subagents

Spawn the `aso-agent` agent when it is installed, else a general-purpose agent. The kickoff's first line makes either read `worker.md`. The chat that receives `/aso-mode` runs the playbook itself.

| Role | Work | Default model |
|---|---|---|
| scout | data pulls with named tools, inputs and a spend cap | the smallest model |
| judgment | keyword decisions, metadata, screenshot plans, audits, writing | the strongest model |
| builder | code changes in the app or website repo | the strongest model |

When `~/.claude/rules/aso-mode-models.md` exists, its `scout`, `judgment`, `builder` and `swarm workers` lines override these defaults. The Setup playbook writes it. With no file, use the defaults and suggest `/aso-mode setup` once per session. Each brief names the ledger file and the dollars it may spend; split the budget before fan-out so two agents never spend the same dollars. Read the data an agent saved, not only its summary.

## Writing the reply

Lead with what changes for the listing. Tables for keyword sets, slot maps and metadata drafts. Each number with its source and label. End with spend from `ledger.py total`. Never hand the user a check you could run.

## Playbooks

Match the task to `playbooks/<name>.md` and copy its steps into the todo list first. Work no playbook fits: write the phases down first (frame, baseline, steps that each end in a check, final check on the live listing), show them, then run them.

| Playbook | For |
|---|---|
| investigation | A read-only question: where the app ranks for a keyword, why a rival outranks it, what a store search shows. |
| keyword-research | Choosing winnable keywords per store and locale before any metadata, custom page or locale decision. |
| metadata | Title, subtitle, keyword field, promotional text, description and what's new (Play: title, short and full description), checked and packed by script. |
| screenshots | Screenshots, app preview video, Play feature graphic and promo video: the first-screen story, sizes checked by script. |
| custom-pages | App Store custom product pages with assigned keywords, Play custom store listings, in-app events and Play promotional content. |
| ratings-reviews | Rating prompts, review replies, mining reviews for keywords and bugs. |
| localization | New storefront locales, and adapting metadata and screenshots per market. |
| competitors | A rival's metadata, keywords, screenshots, ratings and update rhythm, kept in the app memory. |
| conversion-test | App Store product page optimization and Play store listing experiments: one variable, preregistered. |
| rank-drop | Store search impressions, ranks or downloads fell; find the first cause and fix it there. |
| smart-app-banner | Apple's Smart App Banner meta tag on the app's website, server-rendered and proven live. |
| report | Rank and conversion tracking, before and after a change, the outcomes table. |
| ship | The no-comments pass and PR for repo changes, the store submission hand-off, the live listing check and the outcomes row. |
| setup | First run: model per role, research spend, connectors present, app memory. Writes `~/.claude/rules/aso-mode-models.md`. |
| improve | Turning the outcomes table, a correction, a long run or grown prose into a change to this skill. Routes to `reflect`, `correct`, `no-prose` and `eval`. |
