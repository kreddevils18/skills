### Setup

**You own the configuration the user confirms.** Write `~/.claude/rules/aso-mode-models.md`, a rule that sets aso-mode's model per role. Claude Code loads every file in `~/.claude/rules` when a session starts. The same run checks which data connectors are present and whether the app has a memory.

1. **Detect available models.** Enumerate the `model` values the `Agent` tool accepts in this session (`opus`, `sonnet`, `haiku`, `fable`) and the `effort` values it accepts (`low`, `medium`, `high`, `xhigh`). That is the dependable source. If you cannot detect any, ask the user which they have access to. Never write a real alias or effort you have not confirmed is available. `inherit-parent` is always valid even though it is not a detected alias.

2. **Load current state.** The default role-to-model mapping is the rule shape shown in step 5. If `~/.claude/rules/aso-mode-models.md` already exists, read it and treat its `# budget` line, its `# spend` line and its role values as the current choices. Otherwise start from those defaults. A line whose role is not in step 5 is from a retired role. Drop it and tell the user.

3. **Budget, map, and confirm.**

   **(a) Ask for a budget.** Prefer AskUserQuestion over free text, and plain text when the session has no such tool. Offer these three options with these exact labels, and name the current budget when the rule records one. With no rule, say that `medium` matches the skill defaults.

   - `large (xhigh reasoning)`
   - `medium (high reasoning)`
   - `small (medium reasoning)`

   **(b) Apply it.** Build the working table from the skill defaults, which sit at `medium`, and on a re-run keep any role you changed by alias, list, or `inherit-parent`. Each role has a target effort, which is its default's effort moved by the budget. `medium` keeps it, `large` raises it one step, and `small` lowers it one step, on the ladder `xhigh` > `high` > `medium` > `low`. No role runs above `xhigh`, and a target at the bottom of the ladder stays there. Set the effort token of every real entry in the role, list entries included, to the role's target. The effort token is the last token. If the result is not a detected effort, use the highest detected effort at or below the target, else flag the role as needing a choice. An alias with no effort token, such as `scout: haiku`, and `inherit-parent` do not change. So `large` turns `opus high` into `opus xhigh` and `small` turns it into `opus medium`.

   **(c) Ask for the research spend.** The per-run budget for paid data calls, in USD. Name the current `# spend` value, or `1.00` when there is none. Accept a positive number.

   **(d) Show the roles and confirm.** Show every role with its value. A real alias that is missing from the detected set needs a choice. Also list each line step 2 dropped. Ask whether to accept as-is or change specific roles, offering the detected aliases at `xhigh` or below plus `inherit-parent` (it means: this role runs on the parent chat model) as the options. For a list value, one subagent runs per entry, `inherit-parent` entries included, so the list length sets the count. `swarm workers` is the default model for every worker unless a comparison assigns another model per arm.

4. **Validate.** Every real alias written must be in the detected set, and every effort at `xhigh` or below. `inherit-parent` always passes. `# spend` must be a positive number. If a chosen alias is missing from the detected set, stop and ask again.

5. **Write the rule.** Write `~/.claude/rules/aso-mode-models.md` with no frontmatter, then the comment lines, the `# budget` line with the chosen label and the effort that label names, the `# spend` line, and one line per role. Overwrite the whole file so re-runs stay idempotent. Never put the role lines in `CLAUDE.md`. Shape:

   ```
   # aso-mode model configuration. One line per role. Delete a line to fall back to the skill default.
   # `inherit-parent` as a value: the role runs on the parent chat model (omit the Agent `model` and spawn a general-purpose agent). Entries in a list still count toward its fan-out.
   # budget: medium (high)
   # spend: 1.00
   scout: haiku
   judgment: opus high
   builder: opus high
   swarm workers: sonnet high
   ```

   `scout` runs read-only work that collects facts (data pulls with named tools, inputs and a spend cap) and decides nothing. `judgment` runs keyword decisions, metadata, audits and writing. `builder` runs code changes in the app or website repo. `swarm workers` is the model for each worker in a fan-out.

6. **Spend.** `scripts/ledger.py` reads the `# spend` line of this rule when `ASO_BUDGET_USD` is unset. An exported `ASO_BUDGET_USD` or a `--budget` flag overrides it for one shell or one call.

7. **Check the connectors.** Look in this session for the connectors named in `references/tools.md` and report which are present and which are missing:

   - treg: a server whose instructions name treg, with `catalog_search` and `call`.
   - Monid: tools named `monid_*`.
   - App store data connectors, all optional: Appfigures, AppTweak, Sensor Tower, App Store Connect, Google Play Console. A server or tool name that carries one of these names counts.

   For each missing one, say in one line what it adds, from `references/tools.md`, and that aso-mode works without it, with its "Without a connector" column covering the gap. Propose installing it once. Never install a connector or sign up for an account without a clear yes from the user, and leave sign-in and payment to them. On no, move on without pushing.

8. **Check the app memory.** App memory is `aso/context.md` in the app's repo. If the file exists, read it and report what it still marks unknown. If it does not, offer once: "want an app memory file, so every run starts from the store ids, target storefronts, competitors, keywords and research log instead of asking again? I can create `aso/context.md` from `references/context.md`." On yes, copy `<aso-mode>/references/context.md` to `aso/context.md` in the app repo. Fill the app ids from the iTunes lookup API (by bundle id) or from the repo: the Xcode project or fastlane `Appfile` for the bundle id, the Gradle `applicationId` for the Play package. Fill the rest from what the repo and the live store pages show. Leave anything else marked unknown. On no, move on without pushing.

9. **Confirm.** Tell the user the rule was written and that it applies to new sessions. Re-running this playbook updates it.

**Reply:** the roles as written, the budget and spend, the connectors present and missing, whether app memory exists, and what the user still has to do.
