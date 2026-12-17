### Setup

**You own the configuration the user confirms.** Write `~/.claude/rules/seo-mode-models.md`, which sets the model per role for new sessions. Also check which data connectors are present and whether the site has a memory.

1. **Detect models.** List the `model` values (`opus`, `sonnet`, `haiku`, `fable`) and `effort` values (`low`, `medium`, `high`, `xhigh`) the `Agent` tool accepts here. If none can be detected, ask the user. Never write an alias or effort not confirmed available. `inherit-parent` is always valid.

2. **Load current state.** If the rule file exists, read its `# budget`, `# spend` and role values as the current choices; else start from the step 5 defaults. Drop any line whose role is not in step 5 and tell the user.

3. **Budget, map, confirm.**

   **(a) Budget.** Ask (AskUserQuestion, else plain text) with exactly these labels, naming the current budget, or saying `medium` matches the skill defaults when there is no rule:

   - `large (xhigh reasoning)`
   - `medium (high reasoning)`
   - `small (medium reasoning)`

   **(b) Apply it.** Start from the defaults, which sit at `medium`; on a re-run keep roles the user changed by alias, list or `inherit-parent`. A role's target effort is its default's moved by the budget on the ladder `xhigh` > `high` > `medium` > `low`: `medium` keeps it, `large` raises one step, `small` lowers one, capped at `xhigh`, floored at `low`. Set the last token of every real entry, list entries included, to the target. If the target is not a detected effort, use the highest detected one below it, else mark the role as needing a choice. Aliases with no effort token (`scout: haiku`) and `inherit-parent` do not change. So `large` turns `opus high` into `opus xhigh`.

   **(c) Research spend.** Ask for the per-run USD budget for paid data calls, naming the current `# spend` or `1.00`. Accept a positive number.

   **(d) Confirm.** Show every role with its value, roles needing a choice, and lines step 2 dropped. Ask to accept or change, offering detected aliases at `xhigh` or below plus `inherit-parent` (the parent chat model). A list value runs one subagent per entry, `inherit-parent` included. `swarm workers` is the default model for every worker unless a comparison assigns another per arm.

4. **Validate.** Every alias written is detected, every effort `xhigh` or below, `# spend` positive. If a chosen alias is unavailable, ask again.

5. **Write the rule.** Overwrite the whole file, no frontmatter. Never put role lines in `CLAUDE.md`.

   ```
   # seo-mode model configuration. One line per role. Delete a line to fall back to the skill default.
   # `inherit-parent` as a value: the role runs on the parent chat model (omit the Agent `model` and spawn a general-purpose agent). Entries in a list still count toward its fan-out.
   # budget: medium (high)
   # spend: 1.00
   scout: haiku
   judgment: opus high
   builder: opus high
   swarm workers: sonnet high
   ```

   `scout` collects facts read-only and decides nothing. `judgment` runs keyword decisions, page plans, audits and writing. `builder` runs code changes. `swarm workers` is the model for each worker in a fan-out.

6. **Spend.** `scripts/ledger.py` reads `# spend` when `SEO_BUDGET_USD` is unset. An exported `SEO_BUDGET_USD` or `--budget` overrides it.

7. **Check connectors.** Report which are present:

   - OpenSEO: tools named `openseo_*`, directly or listed by `everyapp_search_tools`.
   - treg: a server whose instructions name treg, with `catalog_search` and `call`.
   - Monid: tools named `monid_*`.

   For each missing one, say in one line what it adds (`references/tools.md`) and that seo-mode works without it. Propose installing it once. Install nothing and create no account without a clear yes; sign-in and payment are the user's.

8. **Check site memory.** With OpenSEO present, call `openseo_list_projects` for the site. With no OpenSEO project and no `seo/context.md`, offer once to create `seo/context.md` from `references/context.md`. On yes, copy it into the site repo, fill in what the site and repo show, and mark the rest unknown.

9. **Confirm.** The rule applies to new sessions; re-running this playbook updates it.

**Reply:** roles as written, budget and spend, connectors present and missing, whether site memory exists, and what the user still has to do.
