#!/usr/bin/env python3
import argparse
import csv
import os
import sys
from datetime import datetime, timezone

FIELDS = ["at", "kind", "tool", "usd", "ref", "note"]


def path(args) -> str:
    return args.file or os.environ.get("SEO_LEDGER") or os.path.join(os.environ.get("SEO_DATA") or os.path.expanduser("~/.seo-mode/local"), "spend.tsv")


def default_budget() -> float:
    if os.environ.get("SEO_BUDGET_USD"):
        return float(os.environ["SEO_BUDGET_USD"])
    rules = os.path.expanduser("~/.claude/rules/seo-mode-models.md")
    if os.path.exists(rules):
        for line in open(rules):
            if line.startswith("# spend:"):
                return float(line.split(":", 1)[1])
    return 1.00


def read(file: str) -> list[dict]:
    if not os.path.exists(file):
        return []
    with open(file, newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def spent(rows: list[dict]) -> float:
    return sum(float(r["usd"]) for r in rows if r["kind"] == "spend" and (r.get("usd") or "").strip())


def unpriced(rows: list[dict]) -> int:
    return sum(1 for r in rows if r["kind"] == "spend" and not (r.get("usd") or "").strip())


def append(file: str, kind: str, tool: str, usd: float | None, ref: str, note: str) -> None:
    new = not os.path.exists(file)
    os.makedirs(os.path.dirname(os.path.abspath(file)), exist_ok=True)
    with open(file, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter="\t")
        if new:
            w.writeheader()
        w.writerow({
            "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "kind": kind,
            "tool": tool,
            "usd": "" if usd is None else f"{usd:.4f}",
            "ref": ref,
            "note": note.replace("\t", " ").replace("\n", " "),
        })


def price_error(args) -> str | None:
    batch = args.calls is not None or args.usd_per_call is not None
    if args.usd is not None and batch:
        return "--usd cannot be combined with --calls or --usd-per-call"
    if batch and (args.calls is None or args.usd_per_call is None):
        return "--calls and --usd-per-call go together"
    if batch and (args.calls < 1 or args.usd_per_call < 0):
        return "--calls must be at least 1 and --usd-per-call at least 0"
    if args.cmd == "quote":
        return None if args.usd is not None or batch else "quote needs --usd, or --calls with --usd-per-call"
    priced = args.usd is not None or batch
    if priced == args.unpriced:
        return "spend needs exactly one of --usd, --calls with --usd-per-call, or --unpriced"
    return None


def price(args) -> tuple[float | None, str]:
    if args.calls is not None:
        return args.calls * args.usd_per_call, f"{args.calls} calls x ${args.usd_per_call:g}/call"
    return args.usd, ""


def main() -> int:
    p = argparse.ArgumentParser(description="Spend ledger for paid SEO data calls. One TSV per run.")
    p.add_argument("--file", help="ledger path (default $SEO_LEDGER, else $SEO_DATA/spend.tsv)")
    p.add_argument("--budget", type=float, help="run budget in USD (default $SEO_BUDGET_USD, else the # spend line of ~/.claude/rules/seo-mode-models.md, else 1.00)")
    sub = p.add_subparsers(dest="cmd", required=True)

    q = sub.add_parser("quote", help="check a planned call against the budget; exit 3 when it would go over")
    q.add_argument("--tool", required=True)
    q.add_argument("--usd", type=float, help="price or max_cost cap of the planned call")
    q.add_argument("--calls", type=int, help="number of planned calls; use with --usd-per-call instead of --usd")
    q.add_argument("--usd-per-call", type=float, help="unit price of one call; total is --calls times this")
    q.add_argument("--note", default="")

    s = sub.add_parser("spend", help="record a call that ran, at its real cost")
    s.add_argument("--tool", required=True)
    s.add_argument("--usd", type=float, help="real cost of the call")
    s.add_argument("--calls", type=int, help="number of calls made; use with --usd-per-call instead of --usd")
    s.add_argument("--usd-per-call", type=float, help="unit price of one call; total is --calls times this, the unit price is added to the note")
    s.add_argument("--unpriced", action="store_true", help="the provider returned no USD cost; record the call without one")
    s.add_argument("--ref", default="", help="call id, run id or report id")
    s.add_argument("--note", default="")

    a = sub.add_parser("approve", help="record that the user raised the budget for this run")
    a.add_argument("--usd", type=float, required=True, help="new budget for the run")
    a.add_argument("--note", default="")

    sub.add_parser("total", help="print spent, budget and what is left")

    args = p.parse_args()
    if args.cmd in ("quote", "spend"):
        error = price_error(args)
        if error:
            print(f"ledger: bad input: {error}", file=sys.stderr)
            return 2
        total, unit_note = price(args)
        if unit_note:
            args.note = f"{unit_note}; {args.note}" if args.note else unit_note
    file = path(args)
    rows = read(file)
    approvals = [float(r["usd"]) for r in rows if r["kind"] == "approve"]
    budget = approvals[-1] if approvals else (args.budget if args.budget is not None else default_budget())
    used = spent(rows)

    if args.cmd == "quote":
        after = used + total
        shown = f"{args.tool} {unit_note} = ${total:.4f}" if unit_note else f"{args.tool} ${total:.4f}"
        if after > budget + 1e-9:
            print(f"OVER: {shown} would bring the run to ${after:.4f}, budget ${budget:.2f}. Ask the user, then `approve --usd <new budget>`.")
            return 3
        print(f"OK: {shown}, run at ${after:.4f} of ${budget:.2f}")
        return 0
    if args.cmd == "spend":
        if args.unpriced:
            append(file, "spend", args.tool, None, args.ref, args.note)
            print(f"logged {args.tool} unpriced; run at ${used:.4f} of ${budget:.2f}, {unpriced(rows) + 1} unpriced call(s)")
            return 0
        append(file, "spend", args.tool, total, args.ref, args.note)
        print(f"logged ${total:.4f} for {args.tool}; run at ${used + total:.4f} of ${budget:.2f}")
        return 0
    if args.cmd == "approve":
        append(file, "approve", "user", args.usd, "", args.note)
        print(f"budget for this run is now ${args.usd:.2f}")
        return 0
    line = f"spent ${used:.4f} of ${budget:.2f}, left ${budget - used:.4f}, {sum(1 for r in rows if r['kind'] == 'spend') - unpriced(rows)} paid call(s)"
    if unpriced(rows):
        line += f", {unpriced(rows)} unpriced call(s)"
    print(f"{line}, ledger {file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
