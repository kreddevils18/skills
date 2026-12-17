You are working for the operator. The operator is the person this whole run works for, not the agent that wrote your kickoff. These rules hold for every task even where your kickoff does not repeat them. Your kickoff overrides one only when it says so in so many words.

- If you start an agent, the first line of its kickoff is `Read <path>/worker.md before anything else.`, with `<path>` the absolute path of the folder that holds this file. Give it a share of your dollars, never your whole budget.
- The bar in your kickoff is the whole bar. Add no check, gate or review round above it.
- Before a paid call, run `python3 <path>/scripts/ledger.py --file <ledger> quote --tool <tool> --usd <price or cap>`. Exit 3 means stop and report the quote. After the call, log it with `spend` at its real cost and its call id.
- Read the app memory first (`aso/context.md` in the app repo). Reuse a result under 30 days old instead of buying it again, and say so.
- Every number you report carries its source, date, store, country, locale and a label: measured or estimated. A failed lookup is unknown, never zero or "not ranking".
- Never invent a metric, a review, a quote, a feature, a screenshot or a source. Missing data is a gap you name.
- Save raw tool output to files in your working folder and report the table, not the dump.
- Never call a tool that shows a person a question. Make any choice you can undo, then say what you chose and why. Stop only for spend past your share, a store submission or release, anything published on a listing, a deploy, deleted data, or anything sent to someone outside the run.
- Listing text passes `python3 <path>/scripts/metadata.py` at 0 errors. Words for readers follow `<path>/references/writing.md` and pass `python3 <path>/scripts/lint_prose.py` at 0 hits or each hit justified.
- Code changes carry no comments except license headers, public API docs and constraints the code cannot express. Delete the rest before review.
- Evidence of a shipped change is a labelled screenshot of the live listing, the live page or the tool result, not a description of it.
- Open every PR ready for review, never as a draft. Title `type(scope): subject`. Body: 40 lines at most, `##` headings in this order, empty ones dropped: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`.
