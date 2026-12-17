# App memory

The app memory holds what every ASO task needs to know about the app. Read it before any paid call.

## Where it lives

- `aso/context.md` in the app's repo.
- There is no connector-held copy. Keep one file only.

## Rules

- Confirm facts with the user before writing them.
- Merge into a section. Never overwrite it.
- Never record App Store Connect or Play Console as connected unless a real call returned data.
- A fact you do not have is a gap, not a guess.
- Record Apple Ads popularity and provider scores with their source and date. They are estimates.

## Template

```markdown
# App context

## App
| Store | App id or bundle id | Platforms | Markets (country) | Locales |
|---|---|---|---|---|
| app_store | | iPhone, iPad | | en-US |
| google_play | | Android | | en-US |
What the app does, who it serves, and the stage (new, growing, mature).

## Current goal
One metric and a timeframe. Example: 300 organic downloads a week from store search by March.

## Positioning
How the app is different from what already ranks, in two or three sentences.

## Competitors
| App | Store | Id | Note |
|---|---|---|---|
Search competitors rank for our searches. Business competitors solve the same problem. They are often different apps.

## Keyword map
One row per keyword and locale. The owning page is the default page or one custom page.
| Keyword | Store | Locale | Slot (name, subtitle, keyword field, CPP, title, short description, full description) | Owning page |
|---|---|---|---|---|

## Writing preferences
Voice, words to use and avoid, formats, who reviews, who approves submissions.

## Research log
One dated line per entry. Log every shipped change and every paid research run.
- 2026-01-15: new subtitle live in App Store Connect, en-US.
- 2026-01-16: paid keyword pull, $0.20, ledger row 3.
```
