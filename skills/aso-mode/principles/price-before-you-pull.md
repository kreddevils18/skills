# Price before you pull

Every paid call is a decision with a cost. Quote it with `scripts/ledger.py quote`, choose the cheapest source in `references/tools.md` that answers the question, and log it with `spend`.

- Reuse first: the research log in `aso/context.md` under 30 days old, the keyword map, files from earlier in the run.
- Batch: one popularity or difficulty call for a whole list beats one call per keyword. Hydrate a fixed list instead of rediscovering it.
- Pull only what changes the decision. Stop researching when another lookup would not change which option leads.
- A store search by hand, App Store Connect analytics and Play Console are free. Use them before a provider call.
- The run budget is $1.00 unless the user set another. Over budget, recurring billing (keyword trackers, Apple Ads campaigns) and anything scheduled wait for the user.

The sign you skipped this: a ledger total nobody can tie back to a decision.

## Evidence

Seen 2026-12-17.

- This is a cost control, not a ranking claim. Source: the operator's run budget of $1.00.
- Tested by: the ledger cases in `scripts/tests/test_scripts.py` (exit 3 over budget, approve raises it) and `scripts/ledger.py` total at the end of every reply.
- Not proven: that $1.00 covers a full keyword study. Check: compare the ledger total with the gate rows left UNKNOWN for lack of data, in `playbooks/report.md`.
