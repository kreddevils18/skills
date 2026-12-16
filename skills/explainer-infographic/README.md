# explainer-infographic

Turns notes, a workflow, a comparison or a set of numbers into one explainer image for an X post, thread, article or carousel, in a bold sticker style: a cream dot-grid board, a heavy lowercase title with a tilted color pill, and cards with thick colored borders and solid shadows. It reads the shape of the data first (list, steps, system, layers, ranking, trend, schedule, comparison, single number, anatomy), proposes 2 or 3 layouts from a catalog of 20 or a custom one, and builds the one you pick as an artboard on a Claude Design canvas, which you export as a PNG.

The style, colors, building blocks and layout catalog are all in `SKILL.md`. The default footer handle is `@kien_hoang18`; change it there, or name your own handle when you ask.

## Install

```sh
npx skills add https://github.com/kreddevils18/skills --skill explainer-infographic
```

Or paste this prompt into any agent. It loads the skill for the task without installing it:

```text
Run `npx skills use "https://github.com/kreddevils18/skills" --skill "explainer-infographic"` and follow the generated skill instructions now. Read its complete output, redirecting it to a temporary file first if necessary. Resolve relative paths from the supporting-files directory it provides.
```

Manual install for Claude Code:

```sh
git clone https://github.com/kreddevils18/skills
cp -R skills/skills/explainer-infographic ~/.claude/skills/
```

## Use

The skill loads when you ask for an infographic, an explainer card, a carousel slide or a chart image for a post. You can also call it by name: `/explainer-infographic` in Claude Code, `$explainer-infographic` in Codex.

| You say | What the agent does |
| --- | --- | --- |
| "Make an infographic: launch on $0, 4 free channels" | Names the shape (a set of equals), proposes a card grid and one or two alternatives, then builds the one you pick |
| "Turn these monthly numbers into a chart image for my thread" | Proposes a column chart or an annotated line, with a source line under it |
| "Carousel on how my stack fits together" | Proposes an exploded stack or a carousel set of 1080×1350 slides |

## What it covers

- Reading the data's shape before choosing a layout, and asking you to pick before it builds.
- A catalog of 20 layouts (card grid, step row, node loop, exploded stack, bar ranking, annotated line, versus table, 2×2 matrix, week grid, funnel, carousel set and more), plus rules for custom layouts and composite boards.
- Exact type, color and block rules (cards, chips, connectors, isometric plates, chart parts), with white text passing 4.5:1 on every accent and dark text on the neutral grey.
- Data and copy rules: real numbers only with their source, `[NUMBER]` placeholders instead of invented ones, word budgets per board.
- A fit check before handing the image over.

Not covered: posting the image. It needs a Claude Design canvas to render the artboard; in another agent, build the same blocks as plain HTML and screenshot it.

## Security audit

Passed 7 of 7 checks on 2026-12-16 (manual review plus `quick_validate.py`): no scripts, no secrets, no links and no data sent anywhere. See [`audits/explainer-infographic.json`](../../audits/explainer-infographic.json).
