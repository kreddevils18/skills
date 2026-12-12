---
name: explainer-infographic
description: Make explainer infographics for X posts in Kien's "sticker card" style (cream dot-grid board, heavy lowercase title with a tilted color pill, white cards with thick colored borders and solid drop shadows) as artboards on a Claude Design canvas. Use when Kien asks for an infographic, explainer card, carousel slide or chart image for a post, a thread or an article, or asks to turn a list, workflow, comparison or set of numbers into an image.
---

# Explainer infographic (sticker card style)

One image that explains one idea at a glance: a list, a workflow, a comparison or a few numbers. It is built to be saved, so every card hands the reader something they can copy.

## Inputs

Ask only for what is missing, in one question. Otherwise decide and build.

- **topic**: the one idea (for example "launch on $0").
- **points**: 3 to 6 items, each a name plus one or two short facts. Use Kien's own words and real numbers only. A missing number becomes a `[NUMBER]` placeholder, never an invented one.
- **layout** (optional): card grid, flow, bar chart, line chart or before/after. Pick from the table below when it is not given.
- **size** (optional): landscape 1200×750 (default, fits the X feed) or portrait 1080×1350 (carousel slide).
- **footer** (optional): brand name bottom left, handle bottom right. Default handle `@kien_hoang18`.

## Pick the layout

| Content | Layout | Cards |
|---|---|---|
| Steps, tools, tips, "copy these N" | card grid | 3 or 4 in a row, 6 as 3×2 |
| Things that feed each other, a system | flow | 3 inputs → 1 hub → 1 output, dotted lines |
| Ranking by one number | bar chart | 3 to 6 horizontal bars |
| Growth over time | line chart | one line, 2 to 3 annotation pills |
| Before vs after | before/after | 2 big cards, numbers in the after card |

## Style rules

**Board**
- Background `#FFF7EC` with a dot grid: `background-image: radial-gradient(#E9DCC8 1.6px, transparent 1.6px); background-size: 24px 24px`.
- Corner radius 28px. Padding 52px 64px 36px.
- Everything is lowercase, except handles, product names and units that need capitals.

**Type** (Google Fonts)
- Title: Inter Tight 900, 64px, letter-spacing -0.045em, `#111111`.
- Title pill: the 1 to 3 words that carry the point, Inter Tight 900, 52px, white on an accent color, radius 16px, `rotate(-2deg)`, `box-shadow: 0 7px 0 <dark accent>`.
- Subtitle: Inter 600, 25px, `#565963`, one line, says the promise or the source.
- Card title: Inter Tight 800, 29px, letter-spacing -0.03em.
- Card body: Inter 500, 18px, line-height 1.55, `#4A4D55`. Two or three short lines, no full paragraphs.
- Numbers on cards ("01"): JetBrains Mono 700, 22px, in the card's accent.

**Color** (white text on each passes 4.5:1)

| Role | Accent | Dark (shadows) |
|---|---|---|
| blue | `#1663E0` | `#0B3F99` |
| pink | `#D6246E` | `#9C1450` |
| teal | `#00806C` | `#00574A` |
| purple | `#6A3DF0` | `#4420B0` |
| neutral (the weak or "before" item) | `#BCC0CA` | `#8D919C` |

Cards go blue, pink, teal, purple in that order. The title pill takes blue unless the topic needs another. Ink is `#111111`.

**Card**
- White, `border: 4px solid <accent>`, radius 22px, `box-shadow: 0 8px 0 <accent>` (a solid sticker shadow, never blurred).
- Top row: mono number on the left, icon badge on the right.
- Icon badge: 46px square, radius 14px, accent fill, `0 4px 0 <dark>` shadow, a white stroke SVG icon inside (24-unit viewBox, stroke 2.4, round caps). Never emoji. Never another brand's mascot.
- Bottom: a "done:" or result pill, white 14px bold on the accent, radius 10px, `white-space: nowrap`, under about 22 characters.

**Flow layout extras**
- Connectors: dotted lines 3px, `#CFC3B0`, small dots at the ends. Build each node and line as separate elements, not one SVG.
- Rule chips: small solid pills (pink, blue, teal) with the system's 2 or 3 rules, under the hub.

**Charts**
- Bars: radius 12px, one accent per bar in order, the weakest bar neutral. Value in Inter Tight 800 right after the bar.
- Line: 6px blue line, white circle markers with a blue ring, the newest point pink. Annotation pills in the accent with white text. The "before" period drawn grey with a dark-text label.
- A source line at the bottom center: Inter 500, 14px, `#8D919C`. Always say where the numbers came from.

**Footer**
- Left: a 30px black rounded square plus the brand name, Inter Tight 800, 22px.
- Right: the handle in a white pill, `border: 3px solid #111111`, radius 999px, Inter Tight 800, 20px.

## Writing the copy

- Title: 2 to 4 words plus the pill. The pill holds the number or the hook ("4 channels", "since october", "per 1,000 views").
- Lead with "how to run it", not "why you need it": verbs, steps and things to copy.
- One idea per card. Card title 1 to 3 words. Body 2 to 3 short lines.
- Real numbers only, with their source in the footer line.

## Method

1. Read the inputs. Pick the layout and size from the tables.
2. Make a Claude Design canvas from the Design type (or add an artboard to the canvas Kien names). One infographic per artboard.
3. Start from the card grid template at the end of this file: keep its board, title, card and footer markup, then change the copy, the number of cards (`grid-template-columns: repeat(N, minmax(0, 1fr))`), the icons and the colors. For a flow or chart, keep the board, title and footer and swap the middle block, using the rules above.
4. Fit check before you hand it over: every card's title, body and pill fit inside the card; the title row fits one line; nothing overlaps the footer. Shorten copy before you shrink type.
5. Give Kien the link and one line on the layout you chose. To post it, he exports the artboard as PNG from the canvas (2x scale).

## Never

- Copy another creator's branding, mascots, handle or exact text.
- Invent stats, followers, revenue or results.
- Use gradients, blurred shadows, emoji or left-border cards.
- Put more than 6 cards or more than about 60 words of body copy on one image.

## Card grid template

A working 1200×750 Claude Design artboard (`Main.dc.html`). Copy it whole, then change the copy, card count, icons and colors.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Launch on $0: 4 free channels</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@700;800;900&family=Inter:wght@500;600;700&family=JetBrains+Mono:wght@700&display=swap" rel="stylesheet">
<style>
body{margin:0}
a{color:#1663E0}a:hover{color:#0E4BB0}
</style>
</helmet>
<div style="width: 1200px; height: 750px; box-sizing: border-box; padding: 52px 64px 36px; display: flex; flex-direction: column; background-color: #FFF7EC; background-image: radial-gradient(#E9DCC8 1.6px, transparent 1.6px); background-size: 24px 24px; border-radius: 28px; font-family: Inter, system-ui, sans-serif; color: #111111; overflow: hidden">

<div style="display: flex; align-items: center; gap: 18px">
<h1 style="margin: 0; font-family: 'Inter Tight', Inter, sans-serif; font-weight: 900; font-size: 64px; line-height: 1; letter-spacing: -0.045em; color: #111111">launch on $0</h1>
<span style="display: inline-block; background: #1663E0; color: #FFFFFF; font-family: 'Inter Tight', Inter, sans-serif; font-weight: 900; font-size: 52px; line-height: 1; letter-spacing: -0.04em; padding: 6px 22px 12px; border-radius: 16px; transform: rotate(-2deg); box-shadow: 0 7px 0 #0B3F99">4 channels</span>
</div>
<p style="margin: 18px 0 0; font-weight: 600; font-size: 25px; line-height: 1.3; color: #565963">no ads. four ways to get users you can repeat every week.</p>

<div style="flex: 1; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 24px; margin-top: 36px; margin-bottom: 30px">

<div style="background: #FFFFFF; border: 4px solid #1663E0; border-radius: 22px; box-shadow: 0 8px 0 #1663E0; padding: 22px 22px 22px; display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; justify-content: space-between; align-items: center">
<span style="font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 22px; color: #1663E0">01</span>
<span style="width: 46px; height: 46px; border-radius: 14px; background: #1663E0; box-shadow: 0 4px 0 #0B3F99; display: flex; align-items: center; justify-content: center"><svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11v2a1 1 0 0 0 1 1h3l5 4V6L7 10H4a1 1 0 0 0-1 1z"></path><path d="M16 9a4 4 0 0 1 0 6"></path><path d="M19 6.5a8 8 0 0 1 0 11"></path></svg></span>
</div>
<h2 style="margin: 0; font-family: 'Inter Tight', Inter, sans-serif; font-weight: 800; font-size: 29px; line-height: 1.08; letter-spacing: -0.03em">build in public</h2>
<p style="margin: 0; font-weight: 500; font-size: 18px; line-height: 1.55; color: #4A4D55">post what you shipped today. show real numbers. reply to everyone.</p>
<span style="margin-top: auto; align-self: flex-start; background: #1663E0; color: #FFFFFF; font-weight: 700; font-size: 14px; padding: 7px 12px; white-space: nowrap; border-radius: 10px; box-shadow: 0 4px 0 #0B3F99">done: 1 post a day</span>
</div>

<div style="background: #FFFFFF; border: 4px solid #D6246E; border-radius: 22px; box-shadow: 0 8px 0 #D6246E; padding: 22px 22px 22px; display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; justify-content: space-between; align-items: center">
<span style="font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 22px; color: #D6246E">02</span>
<span style="width: 46px; height: 46px; border-radius: 14px; background: #D6246E; box-shadow: 0 4px 0 #9C1450; display: flex; align-items: center; justify-content: center"><svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h13"></path><path d="M13 4l4 4-4 4"></path><path d="M20 16H7"></path><path d="M11 12l-4 4 4 4"></path></svg></span>
</div>
<h2 style="margin: 0; font-family: 'Inter Tight', Inter, sans-serif; font-weight: 800; font-size: 29px; line-height: 1.08; letter-spacing: -0.03em">alternative pages</h2>
<p style="margin: 0; font-weight: 500; font-size: 18px; line-height: 1.55; color: #4A4D55">one "[rival] alternative" page per competitor. catch people ready to switch.</p>
<span style="margin-top: auto; align-self: flex-start; background: #D6246E; color: #FFFFFF; font-weight: 700; font-size: 14px; padding: 7px 12px; white-space: nowrap; border-radius: 10px; box-shadow: 0 4px 0 #9C1450">done: 5 pages live</span>
</div>

<div style="background: #FFFFFF; border: 4px solid #00806C; border-radius: 22px; box-shadow: 0 8px 0 #00806C; padding: 22px 22px 22px; display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; justify-content: space-between; align-items: center">
<span style="font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 22px; color: #00806C">03</span>
<span style="width: 46px; height: 46px; border-radius: 14px; background: #00806C; box-shadow: 0 4px 0 #00574A; display: flex; align-items: center; justify-content: center"><svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="6" height="6" rx="1.5"></rect><rect x="14" y="4" width="6" height="6" rx="1.5"></rect><rect x="4" y="14" width="6" height="6" rx="1.5"></rect><rect x="14" y="14" width="6" height="6" rx="1.5"></rect></svg></span>
</div>
<h2 style="margin: 0; font-family: 'Inter Tight', Inter, sans-serif; font-weight: 800; font-size: 29px; line-height: 1.08; letter-spacing: -0.03em">directories</h2>
<p style="margin: 0; font-weight: 500; font-size: 18px; line-height: 1.55; color: #4A4D55">list the product on startup and tool directories. each one is a backlink too.</p>
<span style="margin-top: auto; align-self: flex-start; background: #00806C; color: #FFFFFF; font-weight: 700; font-size: 14px; padding: 7px 12px; white-space: nowrap; border-radius: 10px; box-shadow: 0 4px 0 #00574A">done: 20 listings</span>
</div>

<div style="background: #FFFFFF; border: 4px solid #6A3DF0; border-radius: 22px; box-shadow: 0 8px 0 #6A3DF0; padding: 22px 22px 22px; display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; justify-content: space-between; align-items: center">
<span style="font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 22px; color: #6A3DF0">04</span>
<span style="width: 46px; height: 46px; border-radius: 14px; background: #6A3DF0; box-shadow: 0 4px 0 #4420B0; display: flex; align-items: center; justify-content: center"><svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.5 7.2L4 20l1-4.5A8 8 0 1 1 21 12z"></path><path d="M9 11h.01"></path><path d="M13 11h.01"></path><path d="M17 11h.01"></path></svg></span>
</div>
<h2 style="margin: 0; font-family: 'Inter Tight', Inter, sans-serif; font-weight: 800; font-size: 29px; line-height: 1.08; letter-spacing: -0.03em">communities</h2>
<p style="margin: 0; font-weight: 500; font-size: 18px; line-height: 1.55; color: #4A4D55">answer questions where your buyers already ask. help first, link last.</p>
<span style="margin-top: auto; align-self: flex-start; background: #6A3DF0; color: #FFFFFF; font-weight: 700; font-size: 14px; padding: 7px 12px; white-space: nowrap; border-radius: 10px; box-shadow: 0 4px 0 #4420B0">done: 3 replies a day</span>
</div>

</div>

<div style="display: flex; justify-content: space-between; align-items: center">
<div style="display: flex; align-items: center; gap: 10px">
<span style="width: 30px; height: 30px; border-radius: 9px; background: #111111; display: inline-block"></span>
<span style="font-family: 'Inter Tight', Inter, sans-serif; font-weight: 800; font-size: 22px; letter-spacing: -0.02em">indie notes</span>
</div>
<span style="border: 3px solid #111111; background: #FFFFFF; border-radius: 999px; padding: 6px 18px; font-family: 'Inter Tight', Inter, sans-serif; font-weight: 800; font-size: 20px">@kien_hoang18</span>
</div>

</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1200,"height":750}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
```
