### Setup

**You own the configuration the user confirms.** Write `~/.claude/rules/aso-mode-models.md`, which sets the model per role.

1. **Detect models.** List the `model` values (`opus`, `sonnet`, `haiku`, `fable`) and `effort` values (`low`, `medium`, `high`, `xhigh`) the `Agent` tool accepts here, or ask. Never write an alias or effort you have not confirmed. `inherit-parent` is always valid.

2. **Load current state.** From the rule file if it exists, else step 4's defaults. Drop any line whose role is not in step 4, and say so.

3. **Budget, map, confirm.**
   1. Ask for a budget (AskUserQuestion if available). Name the current one, or say `medium` is the default.
      - `large (xhigh reasoning)`
      - `medium (high reasoning)`
      - `small (medium reasoning)`
   2. Apply it. Start from the skill defaults, keeping roles the user set by alias, list or `inherit-parent`. Shift the last token of each real entry (list entries included) on `xhigh` > `high` > `medium` > `low`: `large` up one (`opus high` becomes `opus xhigh`), `small` down one, never above `xhigh` or below `low`. If the target is undetected, use the highest detected one below it, else flag the role. Leave `inherit-parent` and entries with no effort token (`scout: haiku`) alone.
   3. Ask for the research spend, the per-run USD budget for paid data calls. Name the current `# spend`, or `1.00`.
   4. Show every role, flag undetected aliases and list each line step 2 dropped. A list value runs one subagent per entry. `swarm workers` is every worker's model unless a comparison assigns one per arm. Ask to accept or change.

4. **Validate, then write the rule.** Every alias must be detected, every effort at `xhigh` or below, `# spend` positive, else stop and ask again. Then overwrite the whole file, no frontmatter, never in `CLAUDE.md`. Roles: `SKILL.md` (Subagents).

   ```
   # aso-mode model configuration. One line per role. Delete a line to fall back to the skill default.
   # `inherit-parent`: the role runs on the parent chat model (omit the Agent `model`, spawn a general-purpose agent). List entries each count toward fan-out.
   # budget: medium (high)
   # spend: 1.00
   scout: haiku
   judgment: opus high
   builder: opus high
   swarm workers: sonnet high
   ```

   The rule applies to new sessions. Re-running this playbook updates it. `scripts/ledger.py` reads `# spend` unless `ASO_BUDGET_USD` or `--budget` overrides it.

5. **Check the connectors** in `references/tools.md`. treg is present when a server's instructions name treg and it has `catalog_search` and `call`. Monid is tools named `monid_*`. Appfigures, AppTweak, Sensor Tower, App Store Connect and Google Play Console are optional, matched by server or tool name. For each missing one, say what it adds and that aso-mode works without it, and propose installing it once. Never install a connector or sign up without a clear yes. Sign-in and payment are the user's.

6. **Check the app memory**, `aso/context.md` in the app's repo. If it exists, report what it marks unknown. Else offer once to copy `<aso-mode>/references/context.md` there. On yes, fill the app ids from the iTunes lookup API (by bundle id) or the repo (fastlane `Appfile`, Xcode project, Gradle `applicationId`), the rest from the repo and live store pages, and mark the rest unknown.

**Reply:** the roles as written, budget and spend, connectors present and missing, whether app memory exists, and what the user still has to do.
