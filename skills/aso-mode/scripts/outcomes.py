#!/usr/bin/env python3
import argparse
import csv
import os
import sys
from datetime import date, datetime, timezone

FIELDS = ["kind", "keyword", "store", "country", "app", "day", "verdict", "popularity", "difficulty", "weak", "rank", "note"]
STORES = ["app_store", "google_play"]


def path(args) -> str:
    return args.file or os.environ.get("ASO_OUTCOMES") or "aso/outcomes.tsv"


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


def key_of(row: dict) -> tuple[str, str, str]:
    return (row["keyword"], row["store"], row["country"])


def difficulty_bucket(value: str) -> str:
    if value == "":
        return "diff ?"
    d = float(value)
    return "diff <20" if d < 20 else "diff 20-39" if d < 40 else "diff 40-59" if d < 60 else "diff 60+"


def calibrate(rows: list[dict], min_weeks: int, top: int, today: date) -> list[tuple]:
    shipped = {key_of(r): r for r in rows if r["kind"] == "predict"}
    latest = {}
    for r in rows:
        k = key_of(r)
        if r["kind"] == "observe" and k in shipped:
            if k not in latest or r["day"] >= latest[k]["day"]:
                latest[k] = r

    groups: dict[tuple, dict] = {}
    for k, p in shipped.items():
        weeks = (today - date.fromisoformat(p["day"])).days / 7
        key = (p["verdict"], difficulty_bucket(p["difficulty"]))
        g = groups.setdefault(key, {"shipped": 0, "matured": 0, "observed": 0, "hit": 0})
        g["shipped"] += 1
        if weeks < min_weeks:
            continue
        g["matured"] += 1
        o = latest.get(k)
        if o is None or date.fromisoformat(o["day"]) < date.fromisoformat(p["day"]):
            continue
        g["observed"] += 1
        if o["rank"] != "" and float(o["rank"]) <= top:
            g["hit"] += 1
    return sorted((k[0], k[1], g["shipped"], g["matured"], g["observed"], g["hit"]) for k, g in groups.items())


def main() -> int:
    p = argparse.ArgumentParser(description="Prediction and outcome log for shipped store keywords. Calibrates the keyword gate against what really ranked.")
    p.add_argument("--file", help="outcomes path (default $ASO_OUTCOMES or ./aso/outcomes.tsv, kept in the app repo)")
    sub = p.add_subparsers(dest="cmd", required=True)

    pr = sub.add_parser("predict", help="record a keyword shipped in store metadata, with the gate inputs it passed on")
    pr.add_argument("--keyword", required=True)
    pr.add_argument("--store", required=True, choices=STORES)
    pr.add_argument("--country", required=True, help="two-letter storefront, e.g. us")
    pr.add_argument("--app", required=True, help="app id: App Store id or Play package name")
    pr.add_argument("--shipped", required=True, help="YYYY-MM-DD the metadata went live")
    pr.add_argument("--verdict", required=True, choices=["PASS", "UNKNOWN", "FAIL"], help="gate verdict; FAIL means shipped against the gate")
    pr.add_argument("--popularity", default="")
    pr.add_argument("--difficulty", default="")
    pr.add_argument("--weak", default="", help="weak apps in the top 10 at ship time")
    pr.add_argument("--note", default="")

    ob = sub.add_parser("observe", help="record a measured rank from a live store search or a rank tracker")
    ob.add_argument("--keyword", required=True)
    ob.add_argument("--store", required=True, choices=STORES)
    ob.add_argument("--country", required=True)
    ob.add_argument("--day", required=True, help="YYYY-MM-DD of the measurement")
    ob.add_argument("--rank", default="", help="store search rank; empty when not found")
    ob.add_argument("--note", default="", help="source and device, e.g. 'live search iphone'")

    ca = sub.add_parser("calibrate", help="how often shipped keywords reached the top N, by gate verdict and difficulty bucket")
    ca.add_argument("--min-weeks", type=int, default=4)
    ca.add_argument("--top", type=int, default=10)
    ca.add_argument("--today", default="", help="YYYY-MM-DD, default today")

    args = p.parse_args()
    file = path(args)

    try:
        if args.cmd == "predict":
            date.fromisoformat(args.shipped)
            country = args.country.strip().lower()
            if len(country) != 2 or not country.isalpha():
                raise ValueError(f"country {args.country!r} is not a two-letter code")
            for field in (args.popularity, args.difficulty):
                if field != "":
                    float(field)
            append(file, {"kind": "predict", "keyword": args.keyword, "store": args.store, "country": country,
                          "app": args.app, "day": args.shipped, "verdict": args.verdict, "popularity": args.popularity,
                          "difficulty": args.difficulty, "weak": args.weak, "note": args.note})
            print(f"predicted: {args.keyword} on {args.store} {country} for {args.app}, shipped {args.shipped}, gate {args.verdict}")
            return 0
        if args.cmd == "observe":
            date.fromisoformat(args.day)
            country = args.country.strip().lower()
            if args.rank != "":
                float(args.rank)
            wanted = (args.keyword, args.store, country)
            if wanted not in {key_of(r) for r in read(file) if r["kind"] == "predict"}:
                print(f"outcomes: no prediction for {args.keyword!r} on {args.store} {country}; record it with predict first", file=sys.stderr)
                return 2
            append(file, {"kind": "observe", "keyword": args.keyword, "store": args.store, "country": country,
                          "day": args.day, "rank": args.rank, "note": args.note})
            print(f"observed: {args.keyword} on {args.store} {country} at {args.rank or 'not found'} on {args.day}")
            return 0
        today = date.fromisoformat(args.today) if args.today else datetime.now(timezone.utc).date()
    except ValueError as e:
        print(f"outcomes: bad input: {e}", file=sys.stderr)
        return 2

    table = calibrate(read(file), args.min_weeks, args.top, today)
    print(f"keywords in the top {args.top} at least {args.min_weeks} weeks after ship ({file})")
    print("| gate | difficulty | shipped | matured | observed | in top | hit rate |")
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
