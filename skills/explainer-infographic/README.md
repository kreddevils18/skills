# explainer-infographic

Turns a list, a workflow, a comparison or a few numbers into one explainer image for an X post, in a "sticker card" style: a cream dot-grid board, a heavy lowercase title with a tilted color pill, and white cards with thick colored borders and solid drop shadows. It builds the image as an artboard on a Claude Design canvas, which you export as a PNG.

The style, colors, layouts and a working 1200×750 card grid template are all in `SKILL.md`. The default footer handle is `@kien_hoang18`; change it there, or name your own handle when you ask.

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
| --- | --- |
| "Make an infographic: launch on $0, 4 free channels" | Picks the card grid, writes one card per channel and builds a 1200×750 artboard |
| "Turn these numbers into a chart image for my thread" | Picks a bar or line chart and adds a source line under it |
| "Carousel slide comparing before and after" | Builds a 1080×1350 before/after artboard |

## What it covers

- Five layouts: card grid, flow, bar chart, line chart and before/after, with a table for picking one.
- Exact type, color and card rules, with every accent passing 4.5:1 contrast for white text.
- Copy rules: short lowercase titles, one idea per card, real numbers only with their source, `[NUMBER]` placeholders instead of invented ones.
- A fit check before handing the image over.

Not covered: posting the image, or styles other than the sticker card. It needs a Claude Design canvas to render the artboard; in another agent, use the template as plain HTML and screenshot it.

## Security audit

Passed 7 of 7 checks on 2026-12-12 (manual review plus `quick_validate.py`): no scripts, no secrets, no data sent anywhere. The only network loads are Google Fonts in the template. See [`audits/explainer-infographic.json`](../../audits/explainer-infographic.json).
