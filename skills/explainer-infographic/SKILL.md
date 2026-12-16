---
name: explainer-infographic
description: Make explainer infographics for X posts, threads, articles and carousels in Kien's style on a Claude Design canvas. The layout is chosen from the shape of the data (list, steps, system, layers, ranking, trend, schedule, comparison, single number, anatomy), from a catalog of 20 layouts or as a custom layout built from the same blocks. Use when Kien asks for an infographic, explainer image, chart image, diagram, cover or carousel slide, or asks to turn notes, a workflow, a comparison or numbers into an image.
---

# Explainer infographic

One image that makes one idea obvious at a glance and is worth saving. The data decides the layout: read the content first, name its shape, then pick or invent the layout that shows that shape best. Never force content into a layout because it is the default.

## 1. Inputs

Ask only for what is missing, in one question. Otherwise decide and build.

- **content**: the topic plus the raw points, steps or numbers, in Kien's words. Real numbers only. A missing number becomes `[NUMBER]`, never an invented one.
- **where it goes** (optional): single X post (default), article figure, thread, carousel.
- **layout or look** (optional): if Kien names one, use it; otherwise follow sections 2 and 3.
- **footer**: brand name bottom left, handle bottom right. Default handle `@kien_hoang18`.

## 2. Read the data first

Before any layout, write one line for yourself: *the shape of this data is X, the one thing the reader must see is Y*. Use this table.

| If the content is... | Its shape | The eye should see |
|---|---|---|
| tips, tools, prompts, "copy these N" | set of equals | N parallel items to copy |
| how-to in order | sequence | first → last, with one action each |
| parts that pass work to each other | system / loop | who feeds whom, where it ends |
| a product, stack or bot pulled apart | layers / anatomy | what sits on top of what, what each part does |
| items ranked by one number | ranking | the gap between top and bottom |
| one metric over time | trend | the turn point and the latest value |
| a metric per week or month, maybe split by phase | periods | before vs after the change |
| a day, a week or a launch plan | schedule | when each thing happens |
| two options, old vs new, us vs them | comparison | which one wins and on what |
| several options on two traits | matrix | where each option lands |
| one result that matters most | hero number | the number, then the proof |
| drop-off between stages | funnel | where people leave |
| good / ok / bad picks | tiers | which group each item is in |
| a list of rules or a checklist | checklist | what to do and what never to do |

Content with two shapes (for example a system plus a schedule) gets a **composite board**: one main visual and one or two supporting rows (section 5).

## 3. Pick or make the layout

Never choose the layout on your own. Unless Kien already named the layout in his message, always ask before building anything: propose 2–3 layouts (from the catalog or custom, section 4), one line each, saying what each shows and why it fits the data, with your recommended one first. Then stop and wait for Kien's answer. Build only the layout he picks.

### Layout catalog

| # | Layout | Shape | Build |
|---|---|---|---|
| L1 | card grid | set of equals | 3 or 4 sticker cards in a row, 6 as 3×2; number, icon badge, title, 2–3 lines, result pill |
| L2 | step row | sequence | 3–6 cards in a row joined by arrows; big step numbers; the last card in the strongest color |
| L3 | node loop | system / loop | input nodes on the left, a hub in the middle, the output on the right, a watcher node above; dotted connectors; rule chips under the hub |
| L4 | hub and spoke | system with one center | center node, 4–8 nodes around it, one connector each |
| L5 | exploded stack | layers | isometric plates stacked top to bottom, numbered callouts alternating left and right with leader lines, tags under each callout |
| L6 | anatomy | one object with parts | a central drawing or mock screen, numbered callouts around it |
| L7 | bar ranking | ranking | horizontal bars, labels left, values right, weakest bar neutral grey |
| L8 | column chart | periods | vertical columns, value on top, phases colored (grey before, light accent for the mixed period, accent after) |
| L9 | annotated line | trend | one thick line, the before period grey, a shaded "after" zone, 2–3 annotation pills on key points, the newest point highlighted |
| L10 | hero number | hero number | one huge number with its pill, 3 small proof stats under it |
| L11 | before / after | comparison of 2 states | two big cards side by side, numbers in the after card, a center arrow chip |
| L12 | versus table | comparison of options | rows = traits, 2–3 columns = options, check and cross chips, winner column outlined |
| L13 | 2×2 matrix | matrix | two labeled axes, four tinted quadrants, items as chips placed in them |
| L14 | timeline row | schedule | time cards in a row ("8:00 am" big), arrow between each, mini icon on each |
| L15 | week grid | schedule over days | 5–7 day columns, task chips per day, one color per kind of work |
| L16 | funnel | funnel | stacked bars getting narrower, count and % per stage, the biggest drop called out |
| L17 | tier list | tiers | rows S / A / B / C with colored tier labels and item chips |
| L18 | do / don't | checklist | two columns, check chips on the left, cross chips on the right |
| L19 | quote card | one strong line | big quote in the display font, name and source small, one accent bar |
| L20 | carousel set | long story | 5–8 slides of 1080×1350: cover (hero title), one idea per slide, last slide = summary card grid |

### Sizes

| Use | Size (CSS px, export at 2x) |
|---|---|
| X single image, charts, grids | 1200×750 (16:10) |
| wide chart with many points | 1600×900 (16:9) |
| composite or exploded stack, article figure | 1200×1500 (4:5) |
| carousel slide | 1080×1350 (4:5) |
| square | 1080×1080 |

Choose the size from the layout and the amount of content, not out of habit. Tall layouts (stacks, composites, timelines plus cards) go 4:5.

## 4. Custom layouts

Kien wants layouts that fit the data, not only the catalog. Make a custom layout when the data has a shape the catalog does not show well (a map of a process with branches, a calendar heat map, a pyramid of priorities, a scale from cheap to expensive, a stack of prompts, a mock app screen with callouts, a dial or gauge for one score, a tree of ideas, a Venn of two audiences).

How to make one:

1. Name it in 2–4 words and describe its zones in one line ("pyramid: 3 tiers, widest at the bottom, one callout per tier on the right").
2. Build it only from the blocks in section 6, on the same board, type, colors and footer. That keeps every custom layout in the family.
3. One focal point. The eye starts on the title, lands on the main visual, then reads the supports.
4. If it could be reused, end your hand-over with one line describing it, so it can be added to this catalog.

## 5. Composite boards

When the content has a main idea plus how-it-runs or why-it-matters, stack modules on a tall board:

1. **Header**: title, subtitle, optional figure caption top right ("fig. 1 · exploded stack · 6 layers").
2. **Main visual**: one layout from the catalog (often L5, L3, L6 or L9). Takes 55–65% of the height.
3. **Support row(s)**, each with a small section label (Inter 700, 13px, letter-spacing 0.18em, uppercase, `#111111`): a timeline row (L14) "how a week runs", a row of 3 tinted mini cards "why it matters", or 3 proof stats.
4. **Footer**.

Two support rows at most. Each row uses a different block than the main visual.

## 6. Building blocks

Every layout, catalog or custom, is made of these.

- **Board**: background `#FFF7EC`, dot grid `background-image: radial-gradient(#E9DCC8 1.6px, transparent 1.6px); background-size: 24px 24px`, radius 28px, padding about 52px 64px 36px (scale with board size).
- **Title + pill** (sticker look): Inter Tight 900, 64px, letter-spacing -0.045em, lowercase; then a pill with the hook in Inter Tight 900 52px, white on an accent, radius 16px, `rotate(-2deg)`, `box-shadow: 0 7px 0 <dark accent>`.
- **Display title** (sheet look): Inter Tight 900, 96–120px, Title Case, letter-spacing -0.05em, no pill; brand line above it.
- **Subtitle**: Inter 600, 22–25px, `#565963`, one line.
- **Color rule**: a segmented bar 6px high under the subtitle, 4 solid segments in blue, purple, pink, orange (no gradient).
- **Figure caption**: top right, Inter 700, 13px, letter-spacing 0.2em, uppercase, `#111111`; second line lowercase `#6B6E76`.
- **Sticker card**: white, `border: 4px solid <accent>`, radius 22px, `box-shadow: 0 8px 0 <accent>`.
- **Mini card**: white, `border: 2px solid #E6DCCB`, radius 16px, no shadow. Tinted variant: accent at 8% as background, 2px accent border at 30%.
- **Icon badge**: 46px square, radius 14px, accent fill, `0 4px 0 <dark>`, white stroke SVG icon (24 viewBox, stroke 2.4, round caps).
- **Number**: JetBrains Mono 700 in the accent ("01"), or a black circle 36px with a white number (callouts).
- **Result pill**: white 14px bold on the accent, radius 10px, `white-space: nowrap`.
- **Tag chip**: outline chip, 1.5px border and text in the accent, background accent at 8%, radius 999px, Inter 500 15px. Neutral chip: black border, black text.
- **Annotation pill**: white bold text on the accent with a darker 4px bottom shadow, placed on a chart point.
- **Connector**: dotted line 3px `#CFC3B0` with 8px dots at the ends; leader lines for callouts are 2px solid `#111111` ending in a 6px dot on the object.
- **Arrow**: a small `→` in `#9A9DA6` between cards, or a 2px line with a chevron.
- **Isometric plate**: a square div (for example 230px) with `transform: rotateX(60deg) rotateZ(45deg)`, white or a pale tint of its accent, `border: 2px solid #111111`, `box-shadow: 10px 10px 0 <accent>` for the thick edge. A square of side s shows as a diamond s×1.41 wide and s×0.71 tall. Stack plates with 100–120px between centers, top plate drawn last. Put simple shapes on a plate (small cards, dots, a lock, a clock) inside the same rotated div so they lie flat on it. Dotted vertical guides join the side corners of the stack.
- **Chart parts**: gridlines 2px `#E6DCCB`; axis labels Inter 600 `#6B7080`; values Inter Tight 800 `#111111`; bars and columns radius 12px; the line in an inline SVG (stroke 6px, round joins), with every label and pill as separate HTML elements.
- **Source line**: Inter 500, 14px, `#6B7080`, bottom center or bottom right. Every chart has one.
- **Footer**: left, a 30px black rounded square and the brand name (Inter Tight 800, 22px); right, the handle in a white pill with a 3px black border. Sheet look: a title block on the right with 3 boxed cells ("sheet 1 of 1", "scale 1:1", handle) in Inter 700 13px uppercase.

### Colors

| Role | Accent | Dark (shadows, edges) |
|---|---|---|
| blue | `#1663E0` | `#0B3F99` |
| pink | `#D6246E` | `#9C1450` |
| teal | `#00806C` | `#00574A` |
| purple | `#6A3DF0` | `#4420B0` |
| orange | `#B4530A` | `#7A3606` |
| neutral (weak, "before", grey phase) | `#BCC0CA` | `#8D919C` |

White text passes 4.5:1 on every accent except neutral: put ink `#111111` text and icons on neutral fills. Ink is `#111111`. Use colors in order blue, pink, teal, purple, orange; when the data has categories (phases, kinds of work, tiers) give each a color and keep it the same across the board. For a mixed period use blue at 60% (`#5C93EC`) with dark text on its label.

## 7. Data rules

- Bars and columns start at zero. A line chart may start near the data, but the axis is labeled.
- Show gaps honestly: a missing day is a break in the line, not an interpolation, and the source line says so.
- Round only the way the source does. Use "k" for thousands on charts.
- Every number on the board has a source in the source line or the subtitle. A caveat that changes how to read it goes in the subtitle ("week of oct 19 has both sides of the change").
- Highlight one thing: the turn point, the top bar, the biggest drop. Everything else stays calmer (grey, smaller, lighter).

## 8. Writing the copy

- Lowercase in the sticker look, except names, handles and units. Title Case only for the display title in the sheet look.
- Title 2–4 words plus the pill hook ("4 channels", "since october", "per 1,000 views").
- Lead with "how to run it", not "why you need it": verbs, steps, things to copy.
- One idea per card or callout. Card or callout title 1–3 words. Body 1–2 short lines.
- Word budget for body copy: about 60 words on a 1200×750 board, about 140 on a 4:5 composite.

## 9. Method

1. Read the content. Write the shape line (section 2).
2. Pick the layout and size (section 3), or design a custom one (section 4). Tell Kien the pick and the alternatives in a few lines when it is not obvious.
3. Make a Claude Design canvas from the Design type, or add an artboard to the canvas Kien names. One infographic per artboard. A carousel is one artboard per slide on one canvas.
4. Build from the blocks in section 6. Copy is literal markup so Kien can retype it on the canvas.
5. Fit check: every text fits its card or zone, the title row fits, callouts do not collide with the visual, nothing overlaps the footer. Shorten copy before shrinking type.
6. Hand over: the link, the layout and why it fits the data in one line, and any custom layout worth adding to the catalog. Kien exports the artboard as PNG at 2x from the canvas.

## Never

- Copy another creator's branding, mascots, handle, product names or exact text. Learn their layouts only.
- Invent stats, followers, revenue or results.
- Use blurred shadows, gradient washes, emoji or left-border cards.
- Put more than 8 layers, 8 callouts, 9 columns or 6 cards in one visual.
- Use a layout only because it was used last time.
