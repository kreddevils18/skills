#!/usr/bin/env python3
import argparse
import csv
import json
import os
import sys
from dataclasses import dataclass, field

PAGE_TYPES = ("guide", "how-to", "definition", "listicle", "comparison", "alternatives", "tool", "template",
              "use-case", "statistics", "seasonal", "glossary", "checklist", "problem", "landing", "asset")
SOURCES = ("striking", "gap", "tool", "vs", "template", "use-case", "statistics", "seasonal", "question",
           "ai-prompt", "site-search", "community", "competitor-new", "changelog", "refresh", "programmatic")
VERDICTS = ("PASS", "UNKNOWN", "FAIL")
EFFORTS = ("S", "M", "L")
STATUSES = ("proposed", "accepted", "building", "shipped", "rejected", "dropped")
TIERS = {"PASS": 1, "UNKNOWN": 2}
BACKLOG_FIELDS = ["head", "status", "page_type", "source", "action", "verdict", "demand", "demand_label",
                  "bp", "effort", "score", "merged", "notes"]


@dataclass(frozen=True)
class Weights:
    win_pass: float
    win_unknown: float
    bp_missing: float
    money: float
    proof: float
    cost_s: float
    cost_m: float
    cost_l: float

    def win(self, verdict: str) -> float:
        return {"PASS": self.win_pass, "UNKNOWN": self.win_unknown}.get(verdict, 0.0)

    def cost(self, effort: str) -> float:
        return {"S": self.cost_s, "M": self.cost_m, "L": self.cost_l}[effort]


@dataclass(frozen=True)
class Candidate:
    head: str
    page_type: str
    source: str
    verdict: str
    effort: str
    traffic_potential: float | None
    volume: float | None
    business_potential: float | None
    money: bool
    has_proof: bool
    owner_url: str | None
    keywords: tuple[str, ...]
    reason: str


@dataclass
class Ranked:
    candidate: Candidate
    demand: float
    label: str
    bp: float
    score: float
    merged: list[str] = field(default_factory=list)
    rank: int = 0

    @property
    def tier(self) -> int:
        return TIERS.get(self.candidate.verdict, len(TIERS) + 1)

    @property
    def action(self) -> str:
        url = self.candidate.owner_url
        return f"refresh {url}" if url else "new page"


def parse_candidate(raw, index: int) -> Candidate:
    if not isinstance(raw, dict):
        raise ValueError(f"row {index}: not an object")
    head = raw.get("head") or raw.get("keyword")
    if not isinstance(head, str) or not head.strip():
        raise ValueError(f"row {index}: head must be a non-empty string")
    head = head.strip()

    def choice(key, allowed, fold):
        value = raw.get(key)
        if not isinstance(value, str) or fold(value.strip()) not in allowed:
            raise ValueError(f"{head}: {key}={value!r} is not one of {sorted(allowed)}")
        return fold(value.strip())

    def number(key, lo=None, hi=None):
        value = raw.get(key)
        if value is None or value == "":
            return None
        if isinstance(value, bool):
            raise ValueError(f"{head}: {key} must be a number")
        try:
            value = float(value)
        except (TypeError, ValueError):
            raise ValueError(f"{head}: {key}={value!r} must be a number") from None
        if (lo is not None and value < lo) or (hi is not None and value > hi):
            raise ValueError(f"{head}: {key}={value:g} is outside {lo}..{hi}")
        return value

    def flag(key):
        value = raw.get(key, False)
        if value is None:
            return False
        if not isinstance(value, bool):
            raise ValueError(f"{head}: {key} must be true or false")
        return value

    owner = raw.get("owner_url")
    if owner is not None and not isinstance(owner, str):
        raise ValueError(f"{head}: owner_url must be a string or null")
    owner = owner.strip() if owner and owner.strip() else None

    keywords = raw.get("keywords") or []
    if not isinstance(keywords, list) or not all(isinstance(k, str) for k in keywords):
        raise ValueError(f"{head}: keywords must be a list of strings")

    reason = raw.get("reason", raw.get("reasons", ""))
    if isinstance(reason, list):
        reason = "; ".join(str(r) for r in reason)

    return Candidate(
        head=head,
        page_type=choice("page_type", PAGE_TYPES, str.lower),
        source=choice("source", SOURCES, str.lower),
        verdict=choice("verdict", VERDICTS, str.upper),
        effort=choice("effort", EFFORTS, str.upper) if raw.get("effort") is not None else "M",
        traffic_potential=number("traffic_potential", lo=0),
        volume=number("volume", lo=0),
        business_potential=number("business_potential", lo=0, hi=3),
        money=flag("money"),
        has_proof=flag("has_proof"),
        owner_url=owner,
        keywords=tuple(k.strip().casefold() for k in keywords if k.strip()),
        reason=str(reason).strip(),
    )


def score(c: Candidate, w: Weights) -> Ranked:
    if c.traffic_potential is not None:
        demand, label = c.traffic_potential, "tp"
    elif c.volume is not None:
        demand, label = c.volume, "vol"
    else:
        demand, label = 0.0, "none"
    bp_value = w.bp_missing if c.business_potential is None else c.business_potential
    bp = (bp_value + 1) / 4
    total = demand * w.win(c.verdict) * bp * (w.money if c.money else 1) * (w.proof if c.has_proof else 1) / w.cost(c.effort)
    return Ranked(c, demand, label, bp_value, round(total, 2))


def same_topic(a: Candidate, b: Candidate) -> bool:
    if a.head.casefold() == b.head.casefold():
        return True
    ka, kb = set(a.keywords), set(b.keywords)
    if not ka or not kb:
        return False
    return 2 * len(ka & kb) >= min(len(ka), len(kb))


def rank(candidates: list[Candidate], w: Weights) -> tuple[list[Ranked], list[Candidate]]:
    dropped = [c for c in candidates if c.verdict == "FAIL"]
    scored = [score(c, w) for c in candidates if c.verdict != "FAIL"]
    scored.sort(key=lambda r: (r.tier, -r.score, r.candidate.head.casefold()))
    kept: list[Ranked] = []
    for r in scored:
        for k in kept:
            if same_topic(k.candidate, r.candidate):
                if r.candidate.head.casefold() != k.candidate.head.casefold() and r.candidate.head not in k.merged:
                    k.merged.append(r.candidate.head)
                break
        else:
            kept.append(r)
    for i, r in enumerate(kept, 1):
        r.rank = i
    return kept, dropped


def cell(text) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def demand_text(r: Ranked) -> str:
    return f"{r.demand:g} {r.label}"


def summary_line(total: int, ranked: list[Ranked], dropped: list[Candidate]) -> str:
    top = ranked[0].candidate.head if ranked else "none"
    return f"{total} candidates, {len(ranked)} ranked, {len(dropped)} dropped, top: {top}"


def render(ranked: list[Ranked], dropped: list[Candidate], total: int, top: int) -> str:
    out = [f"Ranked (top {min(top, len(ranked))} of {len(ranked)})", "",
           "| rank | head | page_type | source | action | verdict | tier | demand | bp | effort | score | merged |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in ranked[:top]:
        c = r.candidate
        out.append(f"| {r.rank} | {cell(c.head)} | {c.page_type} | {c.source} | {cell(r.action)} | {c.verdict} | {r.tier} | "
                   f"{demand_text(r)} | {r.bp:g} | {c.effort} | {r.score:g} | {cell('; '.join(r.merged))} |")
    out += ["", "Dropped", "", "| head | page_type | source | reason |", "|---|---|---|---|"]
    for c in dropped:
        out.append(f"| {cell(c.head)} | {c.page_type} | {c.source} | {cell(c.reason or 'gate verdict FAIL')} |")
    out += ["", summary_line(total, ranked, dropped)]
    return "\n".join(out)


def as_json(ranked: list[Ranked], dropped: list[Candidate], total: int) -> dict:
    return {
        "ranked": [{"rank": r.rank, "head": r.candidate.head, "page_type": r.candidate.page_type,
                    "source": r.candidate.source, "action": r.action, "verdict": r.candidate.verdict, "tier": r.tier,
                    "demand": r.demand, "demand_label": r.label, "bp": r.bp, "effort": r.candidate.effort,
                    "score": r.score, "merged": r.merged} for r in ranked],
        "dropped": [{"head": c.head, "page_type": c.page_type, "source": c.source,
                     "reason": c.reason or "gate verdict FAIL"} for c in dropped],
        "summary": summary_line(total, ranked, dropped),
    }


def backlog_row(r: Ranked) -> dict:
    return {"head": r.candidate.head, "page_type": r.candidate.page_type, "source": r.candidate.source,
            "action": r.action, "verdict": r.candidate.verdict, "demand": f"{r.demand:g}", "demand_label": r.label,
            "bp": f"{r.bp:g}", "effort": r.candidate.effort, "score": f"{r.score:g}", "merged": "; ".join(r.merged)}


def clean(value) -> str:
    return str(value if value is not None else "").replace("\t", " ").replace("\n", " ").replace("\r", " ")


def read_backlog(path: str) -> dict[str, dict]:
    if not os.path.exists(path):
        return {}
    with open(path, newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        if reader.fieldnames is None:
            return {}
        if "head" not in reader.fieldnames:
            raise ValueError(f"{path} has no head column")
        rows: dict[str, dict] = {}
        for row in reader:
            head = (row.get("head") or "").strip()
            if not head:
                continue
            status = (row.get("status") or "proposed").strip() or "proposed"
            if status not in STATUSES:
                raise ValueError(f"{path}: {head}: status {status!r} is not one of {list(STATUSES)}")
            full = {k: clean(row.get(k)) for k in BACKLOG_FIELDS}
            full["head"], full["status"] = head, status
            rows.setdefault(head.casefold(), full)
        return rows


def backlog_order(row: dict) -> tuple:
    try:
        value = float(row["score"])
    except ValueError:
        value = 0.0
    return (TIERS.get(row["verdict"], len(TIERS) + 1), -value, row["head"].casefold())


def sync_backlog(path: str, ranked: list[Ranked], dropped: list[Candidate], w: Weights) -> tuple[int, int, int]:
    rows = read_backlog(path)
    added = updated = newly_dropped = 0
    seen = set()
    for r in ranked:
        fresh = {k: clean(v) for k, v in backlog_row(r).items()}
        key = r.candidate.head.casefold()
        seen.add(key)
        if key not in rows:
            rows[key] = {**fresh, "status": "proposed", "notes": ""}
            added += 1
        elif rows[key]["status"] == "dropped":
            old = rows[key]["notes"].strip()
            rows[key] = {**fresh, "head": rows[key]["head"], "status": "proposed", "notes": f"was dropped: {old}".strip()}
            updated += 1
        else:
            keep = {"head": rows[key]["head"], "status": rows[key]["status"], "notes": rows[key]["notes"]}
            rows[key] = {**fresh, **keep}
            updated += 1
    for c in dropped:
        key = c.head.casefold()
        if key in rows or key in seen:
            continue
        fresh = {k: clean(v) for k, v in backlog_row(score(c, w)).items()}
        rows[key] = {**fresh, "status": "dropped", "notes": clean(c.reason or "gate verdict FAIL")}
        newly_dropped += 1

    ordered = sorted(rows.values(), key=backlog_order)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = f"{path}.tmp"
    with open(tmp, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=BACKLOG_FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(ordered)
    os.replace(tmp, path)
    return added, updated, newly_dropped


def main() -> int:
    p = argparse.ArgumentParser(description="Rank candidate pages: demand x win x business potential x money x proof / effort. FAIL rows are dropped, duplicates merged.")
    p.add_argument("file", nargs="?", help="JSON list of candidate rows (default stdin)")
    p.add_argument("--top", type=int, default=10, help="rows in the ranked table")
    p.add_argument("--json", action="store_true", help="print JSON (all ranked rows) instead of markdown tables")
    p.add_argument("--backlog", metavar="PATH.tsv", help="write ranked rows to a TSV backlog; FAIL rows are written as dropped; reruns keep status and notes, never delete rows")
    p.add_argument("--win-pass", type=float, default=1.0)
    p.add_argument("--win-unknown", type=float, default=0.3)
    p.add_argument("--bp-missing", type=float, default=1.0, help="business_potential counted when a row has none")
    p.add_argument("--money", type=float, default=1.5, help="multiplier when money is true")
    p.add_argument("--proof", type=float, default=1.2, help="multiplier when has_proof is true")
    p.add_argument("--cost-s", type=float, default=1.0)
    p.add_argument("--cost-m", type=float, default=2.0)
    p.add_argument("--cost-l", type=float, default=4.0)
    args = p.parse_args()

    if args.top < 1:
        p.error("--top must be at least 1")
    w = Weights(args.win_pass, args.win_unknown, args.bp_missing, args.money, args.proof, args.cost_s, args.cost_m, args.cost_l)
    if min(w.cost_s, w.cost_m, w.cost_l) <= 0:
        p.error("effort costs must be above 0")

    try:
        data = json.load(open(args.file) if args.file else sys.stdin)
        if not isinstance(data, list):
            raise ValueError("input must be a JSON list")
        candidates = [parse_candidate(raw, i) for i, raw in enumerate(data)]
    except (OSError, json.JSONDecodeError, ValueError) as e:
        print(f"opportunities: bad input: {e}", file=sys.stderr)
        return 2

    ranked, dropped = rank(candidates, w)

    if args.backlog:
        try:
            added, updated, newly_dropped = sync_backlog(args.backlog, ranked, dropped, w)
        except (OSError, ValueError, csv.Error) as e:
            print(f"opportunities: backlog: {e}", file=sys.stderr)
            return 2
        print(f"backlog {args.backlog}: {added} added, {updated} updated, {newly_dropped} dropped", file=sys.stderr)

    if args.json:
        print(json.dumps(as_json(ranked, dropped, len(candidates)), indent=2))
    else:
        print(render(ranked, dropped, len(candidates), args.top))
    return 0


if __name__ == "__main__":
    sys.exit(main())
