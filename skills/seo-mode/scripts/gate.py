#!/usr/bin/env python3
import argparse
import json
import sys
from dataclasses import dataclass

INTENTS = {"informational", "commercial", "transactional", "navigational"}


@dataclass(frozen=True)
class Thresholds:
    max_kd: float
    max_authority: float
    min_weak: int
    min_volume: int


@dataclass(frozen=True)
class Row:
    keyword: str
    volume: int | None
    kd: float | None
    intent: str | None
    page_intent: str | None
    serp_format: str | None
    page_format: str | None
    authorities: tuple[float, ...] | None


def parse_row(raw: dict) -> Row:
    keyword = str(raw.get("keyword", "")).strip()
    if not keyword:
        raise ValueError(f"row without keyword: {raw}")

    def num(key, cast):
        value = raw.get(key)
        return None if value is None or value == "" else cast(value)

    def label(key, allowed=None):
        value = raw.get(key)
        if value is None or value == "":
            return None
        value = str(value).strip().lower()
        if allowed is not None and value not in allowed:
            raise ValueError(f"{keyword}: {key}={value!r} is not one of {sorted(allowed)}")
        return value

    serp = raw.get("serp")
    authorities = None
    if serp is not None:
        authorities = tuple(float(item["authority"]) for item in serp[:10] if item.get("authority") is not None)

    return Row(
        keyword=keyword,
        volume=num("volume", int),
        kd=num("kd", float),
        intent=label("intent", INTENTS),
        page_intent=label("page_intent", INTENTS),
        serp_format=label("serp_format"),
        page_format=label("page_format"),
        authorities=authorities,
    )


def judge(row: Row, t: Thresholds) -> tuple[str, list[str]]:
    fails, unknowns = [], []

    if row.volume is None:
        unknowns.append("volume")
    elif row.volume < t.min_volume:
        fails.append(f"volume {row.volume} < {t.min_volume}")

    if row.kd is None:
        unknowns.append("kd")
    elif row.kd >= t.max_kd:
        fails.append(f"kd {row.kd:g} >= {t.max_kd:g}")

    if row.authorities is None or not row.authorities:
        unknowns.append("serp authority")
    else:
        weak = sum(1 for a in row.authorities if a <= t.max_authority)
        if weak < t.min_weak:
            fails.append(f"{weak} of top {len(row.authorities)} at authority <= {t.max_authority:g}, need {t.min_weak}")

    if row.intent is None or row.page_intent is None:
        unknowns.append("intent")
    elif row.intent != row.page_intent:
        fails.append(f"intent {row.intent} != page {row.page_intent}")

    if row.serp_format is None or row.page_format is None:
        unknowns.append("format")
    elif row.serp_format != row.page_format:
        fails.append(f"serp format {row.serp_format} != page {row.page_format}")

    if fails:
        return "FAIL", fails + [f"unknown {u}" for u in unknowns]
    if unknowns:
        return "UNKNOWN", [f"unknown {u}" for u in unknowns]
    return "PASS", []


def main() -> int:
    p = argparse.ArgumentParser(description="Keyword gate: PASS only when demand, difficulty, SERP weakness, intent and format all check out.")
    p.add_argument("file", nargs="?", help="JSON list of keyword rows (default stdin)")
    p.add_argument("--max-kd", type=float, default=20)
    p.add_argument("--max-authority", type=float, default=30, help="domain authority at or below this counts as weak")
    p.add_argument("--min-weak", type=int, default=2, help="weak domains needed in the top 10")
    p.add_argument("--min-volume", type=int, default=10)
    p.add_argument("--json", action="store_true", help="print JSON instead of a markdown table")
    args = p.parse_args()

    t = Thresholds(args.max_kd, args.max_authority, args.min_weak, args.min_volume)
    data = json.load(open(args.file) if args.file else sys.stdin)
    try:
        rows = [parse_row(r) for r in data]
    except (ValueError, KeyError, TypeError) as e:
        print(f"gate: bad input: {e}", file=sys.stderr)
        return 2

    results = [(r, *judge(r, t)) for r in rows]
    order = {"PASS": 0, "UNKNOWN": 1, "FAIL": 2}
    results.sort(key=lambda x: (order[x[1]], -(x[0].volume or 0)))

    if args.json:
        print(json.dumps([{"keyword": r.keyword, "verdict": v, "reasons": why} for r, v, why in results], indent=2))
    else:
        print(f"gate: kd < {t.max_kd:g}, >= {t.min_weak} top-10 domains at authority <= {t.max_authority:g}, volume >= {t.min_volume}, intent and format match")
        print("| verdict | keyword | volume | kd | reasons |")
        print("|---|---|---|---|---|")
        for r, v, why in results:
            print(f"| {v} | {r.keyword} | {r.volume if r.volume is not None else '?'} | {f'{r.kd:g}' if r.kd is not None else '?'} | {'; '.join(why)} |")
        counts = {k: sum(1 for _, v, _ in results if v == k) for k in order}
        print(f"\n{counts['PASS']} pass, {counts['UNKNOWN']} unknown, {counts['FAIL']} fail")
    return 0


if __name__ == "__main__":
    sys.exit(main())
