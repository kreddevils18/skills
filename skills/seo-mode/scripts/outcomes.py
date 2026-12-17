#!/usr/bin/env python3
import argparse
import csv
import os
import sys
from datetime import date, datetime, timezone

FIELDS = ["kind", "keyword", "url", "day", "verdict", "kd", "volume", "weak", "position", "clicks", "impressions", "note"]


def path(args) -> str:
    return args.file or os.environ.get("SEO_OUTCOMES") or "seo/outcomes.tsv"


def read(file: str) -> list[dict]:
    if not os.path.exists(file):
        return []
    with open(file, newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def append(file: str, row: dict) -> None:
    new = not os.path.exists(file)
    os.makedirs(os.path.dirname(os.path.abspath(file)), exist_ok=True)
    with open(file, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter="\t")
        if new:
            w.writeheader()
        w.writerow({k: str(row.get(k, "")).replace("\t", " ").replace("\n", " ") for k in FIELDS})


def kd_bucket(kd: str) -> str:
    if kd == "":
        return "kd ?"
    k = float(kd)
    return "kd <10" if k < 10 else "kd 10-19" if k < 20 else "kd 20-39" if k < 40 else "kd 40+"


def calibrate(rows: list[dict], min_weeks: int, top: int, today: date) -> list[tuple]:
    shipped = {r["keyword"]: r for r in rows if r["kind"] == "predict"}
    latest = {}
    for r in rows:
        if r["kind"] == "observe" and r["keyword"] in shipped:
            if r["keyword"] not in latest or r["day"] >= latest[r["keyword"]]["day"]:
                latest[r["keyword"]] = r

    groups: dict[tuple, dict] = {}
    for kw, p in shipped.items():
        weeks = (today - date.fromisoformat(p["day"])).days / 7
        key = (p["verdict"], kd_bucket(p["kd"]))
        g = groups.setdefault(key, {"shipped": 0, "matured": 0, "observed": 0, "hit": 0})
        g["shipped"] += 1
        if weeks < min_weeks:
            continue
        g["matured"] += 1
        o = latest.get(kw)
        if o is None or date.fromisoformat(o["day"]) < date.fromisoformat(p["day"]):
            continue
        g["observed"] += 1
        if o["position"] != "" and float(o["position"]) <= top:
            g["hit"] += 1
    return sorted((k[0], k[1], g["shipped"], g["matured"], g["observed"], g["hit"]) for k, g in groups.items())


def main() -> int:
    p = argparse.ArgumentParser(description="Prediction and outcome log for shipped SEO pages. Calibrates the keyword gate against what really ranked.")
    p.add_argument("--file", help="outcomes path (default $SEO_OUTCOMES or ./seo/outcomes.tsv, kept in the site repo)")
    sub = p.add_subparsers(dest="cmd", required=True)

    pr = sub.add_parser("predict", help="record a page shipped for a keyword, with the gate inputs it passed on")
    pr.add_argument("--keyword", required=True)
    pr.add_argument("--url", required=True)
    pr.add_argument("--shipped", required=True, help="YYYY-MM-DD the page went live")
    pr.add_argument("--verdict", required=True, choices=["PASS", "UNKNOWN", "FAIL"], help="gate verdict; FAIL means shipped against the gate")
    pr.add_argument("--kd", default="")
    pr.add_argument("--volume", default="")
    pr.add_argument("--weak", default="", help="weak domains in the top 10 at ship time")
    pr.add_argument("--note", default="")

    ob = sub.add_parser("observe", help="record a measured position from Search Console or a live SERP")
    ob.add_argument("--keyword", required=True)
    ob.add_argument("--day", required=True, help="YYYY-MM-DD, end of the measured window")
    ob.add_argument("--position", default="", help="average position; empty when not found")
    ob.add_argument("--clicks", default="")
    ob.add_argument("--impressions", default="")
    ob.add_argument("--note", default="", help="source and window, e.g. 'gsc 28d us'")

    ca = sub.add_parser("calibrate", help="how often shipped keywords reached the top N, by gate verdict and KD bucket")
    ca.add_argument("--min-weeks", type=int, default=8)
    ca.add_argument("--top", type=int, default=10)
    ca.add_argument("--today", default="", help="YYYY-MM-DD, default today")

    args = p.parse_args()
    file = path(args)

    if args.cmd == "predict":
        date.fromisoformat(args.shipped)
        append(file, {"kind": "predict", "keyword": args.keyword, "url": args.url, "day": args.shipped,
                      "verdict": args.verdict, "kd": args.kd, "volume": args.volume, "weak": args.weak, "note": args.note})
        print(f"predicted: {args.keyword} -> {args.url}, shipped {args.shipped}, gate {args.verdict}")
        return 0
    if args.cmd == "observe":
        date.fromisoformat(args.day)
        known = {r["keyword"] for r in read(file) if r["kind"] == "predict"}
        if args.keyword not in known:
            print(f"outcomes: no prediction for {args.keyword!r}; record it with predict first", file=sys.stderr)
            return 2
        append(file, {"kind": "observe", "keyword": args.keyword, "day": args.day, "position": args.position,
                      "clicks": args.clicks, "impressions": args.impressions, "note": args.note})
        print(f"observed: {args.keyword} at {args.position or 'not found'} on {args.day}")
        return 0

    today = date.fromisoformat(args.today) if args.today else datetime.now(timezone.utc).date()
    table = calibrate(read(file), args.min_weeks, args.top, today)
    print(f"keywords in the top {args.top} at least {args.min_weeks} weeks after ship ({file})")
    print("| gate | kd | shipped | matured | observed | in top | hit rate |")
    print("|---|---|---|---|---|---|---|")
    for verdict, bucket, shipped, matured, observed, hit in table:
        rate = f"{hit / observed:.0%}" if observed else "n/a"
        print(f"| {verdict} | {bucket} | {shipped} | {matured} | {observed} | {hit} | {rate} |")
    total = sum(r[4] for r in table)
    if total < 10:
        print(f"\n{total} matured observation(s): too few to change a threshold. Keep collecting.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
