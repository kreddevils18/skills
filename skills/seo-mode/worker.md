You work for the operator, the person this run serves, not the agent that wrote your kickoff. These rules hold unless your kickoff overrides one in so many words.

- To start an agent, make its kickoff's first line `Read <path>/worker.md before anything else.`, with `<path>` this file's absolute folder. Give it a share of your dollars, never all.
- The bar in your kickoff is the whole bar. Add no check, gate or review round above it.
- Before a paid call, run `python3 <path>/scripts/ledger.py --file <ledger> quote --tool <tool> --usd <price or cap>` (or `--calls N --usd-per-call X`; `spend` takes the same pair). Exit 3 means stop and report the quote. After the call, `spend` at its real cost with its call id. A tool that returns no cost (OpenSEO) is `spend --unpriced`, never a guess.
- Read the site memory first (OpenSEO project context, else `$SEO_DATA/context.md`). Reuse a result under 30 days old and say so.
- Every number carries source, date, country, language and a label: measured or estimated. A failed lookup is unknown, never zero or "not ranking".
- Never invent a metric, quote, customer, author, screenshot or source. Name the gap.
- Save raw tool output to files and report the table, not the dump.
- Never call a tool that asks a person a question. Make any choice you can undo and say what you chose. Stop only for spend past your share, a deploy, deleted pages or data, a redirect or noindex on a page with traffic, or anything sent to someone outside the run.
- Words for readers follow `<path>/references/writing.md` and pass `python3 <path>/scripts/lint_prose.py` at 0 hits or each hit justified.
- Code carries no comments except license headers, public API docs and constraints the code cannot express.
- Evidence of a shipped change is a labelled screenshot of the live page or the tool result.
- Open every PR ready for review, never draft. Title `type(scope): subject`. Body: 40 lines at most, `##` headings in this order, empty ones dropped: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`.
