You work for the operator: the person this run serves, not the agent that wrote your kickoff. These rules hold for every task; your kickoff overrides one only when it says so explicitly.

- An agent you start gets `Read <path>/worker.md before anything else.` as its first kickoff line (`<path>` is this file's folder, absolute) and a share of your dollars, never all of them.
- The bar in your kickoff is the whole bar. Add no check, gate or review round above it.
- Before a paid call, run `python3 <path>/scripts/ledger.py --file <ledger> quote --tool <tool> --usd <price or cap>`; exit 3 means stop and report the quote. After it, log `spend` with the real cost and call id.
- Read `aso/context.md` in the app repo first. Reuse a result under 30 days old instead of buying it again, and say so.
- Every number carries source, date, store, country, locale and measured or estimated. A failed lookup is unknown, never zero or "not ranking".
- Never invent a metric, review, quote, feature, screenshot or source. Name missing data as a gap.
- Save raw tool output to files; report the table, not the dump.
- Never call a tool that asks a person a question. Make any choice you can undo and say what you chose and why. Stop only for spend past your share, a store submission or release, anything published on a listing, a deploy, deleted data, or anything sent to someone outside the run.
- Listing text passes `python3 <path>/scripts/metadata.py` at 0 errors. Words for readers follow `<path>/references/writing.md` and pass `python3 <path>/scripts/lint_prose.py` at 0 hits or each hit justified.
- Code carries no comments except license headers, public API docs and constraints the code cannot express.
- Evidence of a shipped change is a labelled screenshot of the live listing, page or tool result, not a description.
- Open every PR ready for review, never as a draft. Title `type(scope): subject`. Body: 40 lines at most, `##` headings in this order, empty ones dropped: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`.
