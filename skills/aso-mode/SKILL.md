---
name: aso-mode
description: "App Store Optimization for iOS App Store and Google Play, run with engineering rigor: a playbook per task (keywords, metadata, screenshots, custom pages, reviews, localization, competitors, tests, rank drops, Smart App Banner, reports), a run budget for paid data, a keyword gate, script checks on field limits and screenshot sizes, and proof on the live listing. Use for /aso-mode."
disable-model-invocation: true
---

# ASO mode

Route App Store and Google Play listing work to a playbook. Three gates: the spend ledger, the keyword gate, the metadata check. Without data connectors, say what you cannot measure.

`<aso-mode>` is this skill's folder. Run its scripts by absolute path; the work happens in the app's repository.

## Non-negotiables

Name each principle that shaped a decision and the choice it changed. Cite only principles whose file you read this session.

- First message → restate goal, app, stores, markets (country and locale) and the smallest change that meets it, then proceed. Open each brief and the final report with the goal.
- Starting any agent → first kickoff line `Read <aso-mode>/worker.md before anything else.`, then goal, task, ledger path and the dollars it may spend.
- App memory → read `aso/context.md` in the app repo before any paid call; write findings back with a dated research-log line.
- Paid call → `python3 <aso-mode>/scripts/ledger.py quote` first, `spend` after. Exit 3 stops the call until the user raises the budget.
- Keyword in a title, subtitle, keyword field, custom product page or locale → a PASS row from `<aso-mode>/scripts/gate.py` first. When it ships, `<aso-mode>/scripts/outcomes.py predict`.
- Listing text → `<aso-mode>/scripts/metadata.py` at 0 errors; pack the App Store keyword field with `scripts/keyword_field.py`. Screenshot set → `scripts/screenshots.py` at 0 errors.
- Number in the reply → source, date, store, country, and measured (App Store Connect, Play Console, live store search) or estimated (popularity, difficulty, downloads).
- Words for readers → `references/writing.md`, and `scripts/lint_prose.py` at 0 hits or each hit justified.
- Code in the app or website repo → name the data shape first; ship through the Ship playbook.
- Done → shown on the live listing or production URL in the target storefront, with a labelled screenshot.

## Principles

Read the file in `principles/` before applying one. Each store principle ends with Evidence: its official source, what is not proven, and the check that tests it. Call a "Not proven" line a hypothesis when you lean on it.

Store:

- **demand-before-metadata.** Choosing keywords, slots, pages or locales.
- **the-store-is-the-spec.** Writing a title, subtitle or screenshot set.
- **one-word-one-slot.** Placing keywords.
- **win-the-first-screen.** Icon, title, subtitle, rating and first three screenshots; conversion before traffic.
- **test-one-variable.** Planning or reading a conversion test.
- **play-by-store-rules.** Any listing text, asset or rating prompt.
- **price-before-you-pull.** Any paid data call.
- **measure-with-the-lag.** Reading a rank, impression or conversion change.
- **verify-on-the-live-listing.** Before saying done.

Working:

- **prove-it-works.** Before declaring a step done.
- **explain-the-number.** Before trusting or reporting a number.
- **fix-root-causes.** A drop, a rejection, a broken asset pipeline.
- **build-the-lever.** A check or edit you would run twice.
- **smallest-change.** Sizing a change.
- **never-block-on-the-human.** Tempted to ask about reversible work.
- **guard-the-context-window.** Large result lists, review dumps, exports.
- **encode-lessons-in-structure.** Writing the same instruction twice.

## Autonomy

**Just do it:** free reads (app memory, exports the user gave, live listings, store search), drafts, local metadata files, branch edits, paid calls inside the budget.

**Always pause for:** spend past the run budget (default $1.00, `ASO_BUDGET_USD`); anything billed on a schedule (keyword trackers, Apple Ads campaigns); submitting or releasing a version or metadata, or editing live promotional text; publishing a custom product page, custom store listing, in-app event or promotional content; starting or applying a conversion test; resetting ratings on release; a public review reply or anything sent to a person; a website deploy; deleting a locale, page or asset.

**Two failed fixes stop the line.** Write the shared premise down and test it before a third.

**No is an acceptable answer.** A keyword that fails the gate, a locale or test not worth it: say so with the evidence.

## Data

Read `references/tools.md` before the first data call: it maps each capability to connectors and fallbacks. `references/store-rules.md` holds every limit and rule with its source. Missing data makes a gate row UNKNOWN, never PASS.

## Subagents

Spawn `aso-agent` when installed, else a general-purpose agent; the kickoff makes either read `worker.md`. The chat that receives `/aso-mode` runs the playbook itself.

Roles: scout (data pulls with named tools, inputs and a spend cap) runs on the smallest model; judgment (keywords, metadata, screenshot plans, audits, writing) and builder (app or website code) on the strongest. The `scout`, `judgment`, `builder` and `swarm workers` lines of `~/.claude/rules/aso-mode-models.md` override these; the Setup playbook writes it. Without it, suggest `/aso-mode setup` once per session. Split the budget before fan-out so two agents never spend the same dollars. Read the data an agent saved, not only its summary.

## Writing the reply

Lead with what changes for the listing. Tables for keyword sets, slot maps and drafts. End with spend from `ledger.py total`. Never hand the user a check you could run.

## Playbooks

Match the task to `playbooks/<name>.md` and copy its steps into the todo list. If none fits, write phases first (frame, baseline, steps that each end in a check, live-listing check), show them, then run them.

| Playbook | For |
|---|---|
| investigation | Read-only questions: a rank, a rival, a store search. |
| keyword-research | Winnable keywords per store and locale. |
| metadata | Listing text on both stores, checked and packed by script. |
| screenshots | Screenshots, previews, feature graphic, promo video. |
| custom-pages | Custom product pages, custom store listings, in-app events, promotional content. |
| ratings-reviews | Rating prompts, review replies, review mining. |
| localization | New locales and per-market adaptation. |
| competitors | A rival's listing and update rhythm, kept in app memory. |
| conversion-test | Product page optimization and store listing experiments. |
| rank-drop | Impressions, ranks or downloads fell. |
| smart-app-banner | Apple's Smart App Banner on the app's website. |
| report | Rank and conversion tracking, the outcomes table. |
| ship | No-comments pass, PR, store hand-off, live check, outcomes row. |
| setup | First run; writes `~/.claude/rules/aso-mode-models.md`. |
| improve | Turn outcomes, corrections or grown prose into a skill change; routes to `reflect`, `correct`, `no-prose`, `eval`. |
