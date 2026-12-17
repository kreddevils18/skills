#!/usr/bin/env python3
import argparse
import json
import sys
from dataclasses import dataclass

STORES = {"app_store", "google_play"}
RELEVANCE = {"high", "medium", "low"}


@dataclass(frozen=True)
class Thresholds:
    min_popularity: float
    max_difficulty: float
    max_ratings: int
    min_weak: int


@dataclass(frozen=True)
class Row:
    keyword: str
    store: str
    country: str
    popularity: float | None
    difficulty: float | None
    relevance: str | None
    ratings: tuple[int, ...] | None
    rank: str


def parse_row(raw: dict) -> Row:
    if not isinstance(raw, dict):
        raise ValueError(f"row is not an object: {raw}")
    keyword = str(raw.get("keyword", "")).strip()
    if not keyword:
        raise ValueError(f"row without keyword: {raw}")

    store = str(raw.get("store", "")).strip().lower()
    if store not in STORES:
        raise ValueError(f"{keyword}: store={store!r} is not one of {sorted(STORES)}")

    def num(key):
        value = raw.get(key)
        return None if value is None or value == "" else float(value)

    scale = raw.get("popularity_scale")
    scale = 100 if scale is None or scale == "" else str(scale).strip()
    if scale not in (100, "100", "5"):
        raise ValueError(f"{keyword}: popularity_scale={scale!r} is not 100 or 5")
    popularity = num("popularity")
    if scale == "5" and popularity is not None:
        if not 1 <= popularity <= 5:
            raise ValueError(f"{keyword}: popularity={popularity:g} is outside 1 to 5 for popularity_scale 5")
        popularity = (popularity - 1) * 25

    relevance = raw.get("relevance")
    if relevance is None or relevance == "":
        relevance = None
    else:
        relevance = str(relevance).strip().lower()
        if relevance not in RELEVANCE:
            raise ValueError(f"{keyword}: relevance={relevance!r} is not one of {sorted(RELEVANCE)}")

    results = raw.get("results")
    ratings = None
    if results is not None:
        if not isinstance(results, list):
            raise ValueError(f"{keyword}: results must be a list")
        ratings = tuple(int(item["ratings"]) for item in results[:10] if item.get("ratings") not in (None, ""))

    rank = raw.get("rank")
    return Row(
        keyword=keyword,
        store=store,
        country=str(raw.get("country") or "").strip().lower(),
        popularity=popularity,
        difficulty=num("difficulty"),
        relevance=relevance,
        ratings=ratings,
        rank="" if rank is None else str(rank),
    )


def judge(row: Row, t: Thresholds) -> tuple[str, list[str]]:
    fails, unknowns = [], []

    if row.popularity is None:
        unknowns.append("popularity")
    elif row.popularity < t.min_popularity:
        fails.append(f"popularity {row.popularity:g} < {t.min_popularity:g}")

    if row.difficulty is None:
        unknowns.append("difficulty")
    elif row.difficulty > t.max_difficulty:
        fails.append(f"difficulty {row.difficulty:g} > {t.max_difficulty:g}")

    if not row.ratings:
        unknowns.append("results")
    else:
        weak = sum(1 for r in row.ratings if r <= t.max_ratings)
        if weak < t.min_weak:
            fails.append(f"{weak} of top {len(row.ratings)} at {t.max_ratings} ratings or fewer, need {t.min_weak}")

    if row.relevance is None:
        unknowns.append("relevance")
    elif row.relevance == "low":
        fails.append("relevance low")

    if fails:
        return "FAIL", fails + [f"unknown {u}" for u in unknowns]
    if unknowns:
        return "UNKNOWN", [f"unknown {u}" for u in unknowns]
    return "PASS", []


def main() -> int:
    p = argparse.ArgumentParser(description="Keyword gate: PASS only when popularity, difficulty, weak store results and relevance all check out.")
    p.add_argument("file", nargs="?", help="JSON list of keyword rows (default stdin)")
    p.add_argument("--min-popularity", type=float, default=20, help="popularity below this fails")
    p.add_argument("--max-difficulty", type=float, default=40, help="difficulty above this fails")
    p.add_argument("--max-ratings", type=int, default=1000, help="a top result with this many ratings or fewer counts as weak")
    p.add_argument("--min-weak", type=int, default=2, help="weak apps needed in the top 10")
    p.add_argument("--json", action="store_true", help="print JSON instead of a markdown table")
    args = p.parse_args()

    t = Thresholds(args.min_popularity, args.max_difficulty, args.max_ratings, args.min_weak)
    try:
        data = json.load(open(args.file) if args.file else sys.stdin)
        if not isinstance(data, list):
            raise ValueError("input must be a JSON list of rows")
        rows = [parse_row(r) for r in data]
    except (ValueError, KeyError, TypeError, OSError) as e:
        print(f"gate: bad input: {e}", file=sys.stderr)
        return 2

    results = [(r, *judge(r, t)) for r in rows]
    order = {"PASS": 0, "UNKNOWN": 1, "FAIL": 2}
    results.sort(key=lambda x: (order[x[1]], -(x[0].popularity or 0)))

    if args.json:
        print(json.dumps([
            {"keyword": r.keyword, "store": r.store, "country": r.country, "popularity": r.popularity, "verdict": v, "reasons": why}
            for r, v, why in results
        ], indent=2))
    else:
        print(f"gate: popularity >= {t.min_popularity:g}, difficulty <= {t.max_difficulty:g}, >= {t.min_weak} top-10 apps at {t.max_ratings} ratings or fewer, relevance not low")
        print("| verdict | keyword | store | popularity | difficulty | reasons |")
        print("|---|---|---|---|---|---|")
        for r, v, why in results:
            pop = f"{r.popularity:g}" if r.popularity is not None else "?"
            dif = f"{r.difficulty:g}" if r.difficulty is not None else "?"
            print(f"| {v} | {r.keyword} | {r.store} | {pop} | {dif} | {'; '.join(why)} |")
        counts = {k: sum(1 for _, v, _ in results if v == k) for k in order}
        print(f"\n{counts['PASS']} pass, {counts['UNKNOWN']} unknown, {counts['FAIL']} fail")
    return 0


if __name__ == "__main__":
    sys.exit(main())
