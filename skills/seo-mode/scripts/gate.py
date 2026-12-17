#!/usr/bin/env python3
import argparse
import json
import os
import sys
from dataclasses import dataclass
from urllib.parse import urlparse

INTENTS = ("commercial", "informational", "navigational", "transactional")
PAGE_TYPES = (
    "guide", "how-to", "definition", "listicle", "comparison", "alternatives", "tool", "template",
    "use-case", "statistics", "seasonal", "glossary", "checklist", "problem", "landing", "asset",
)
DEFAULT_STRONG_DOMAINS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "references", "strong-domains.txt")
BASE_KD_SOURCE = "dataforseo"
PROFILES = {
    "default": {"max_kd": 20, "max_authority": 30, "min_weak": 2, "min_volume": 10},
    "striking": {"max_kd": 10, "min_volume": 100, "min_weak": 0, "min_position": 4, "max_position": 15},
    "gap": {"max_kd": 30, "min_volume": 20, "min_competitors": 2},
    "bofu": {"min_volume": 0, "min_business": 2},
}


@dataclass(frozen=True)
class Thresholds:
    max_kd: float
    max_authority: float
    min_weak: int
    min_volume: int
    min_business: int | None = None
    min_competitors: int | None = None
    min_position: float | None = None
    max_position: float | None = None


@dataclass(frozen=True)
class Row:
    keyword: str
    volume: int | None
    kd: float | None
    intent: str | None
    page_intent: str | None
    serp_format: str | None
    page_format: str | None
    serp: "Serp | None"
    page_type: str | None = None
    business_potential: int | None = None
    traffic_potential: int | None = None
    competitors_in_top10: int | None = None
    position: float | None = None
    source: str | None = None
    kd_source: str | None = None
    meaning_match: bool | None = None


@dataclass(frozen=True)
class Serp:
    measured: tuple[float, ...]
    strong: int
    unmeasured: int

    @property
    def counted(self) -> int:
        return len(self.measured) + self.strong

    @property
    def listed(self) -> int:
        return self.counted + self.unmeasured


def resolve(profile: str, overrides: dict) -> Thresholds:
    values = {**PROFILES["default"], **PROFILES[profile], **{k: v for k, v in overrides.items() if v is not None}}
    return Thresholds(**values)


ALIASES = {"search_volume": "volume", "keyword_difficulty": "kd", "main_intent": "intent"}


def with_aliases(raw: dict) -> dict:
    out = dict(raw)
    for long, short in ALIASES.items():
        if long in raw and raw.get(short) in (None, ""):
            out[short] = raw[long]
    return out


def bare_domain(value: str) -> str:
    value = value.strip().lower()
    if "//" in value:
        value = urlparse(value).hostname or ""
    value = value.split("/", 1)[0].split(":", 1)[0]
    return value[4:] if value.startswith("www.") else value


def load_strong_domains(path: str) -> frozenset[str]:
    if not path:
        return frozenset()
    with open(path) as f:
        return frozenset(d for d in (bare_domain(line) for line in f) if d)


def is_strong(domain: str, strong: frozenset[str]) -> bool:
    return any(domain == s or domain.endswith("." + s) for s in strong)


def read_serp(serp: list, strong: frozenset[str]) -> Serp:
    listed = [item for item in serp if not ("domain" in item and not item["domain"])]
    measured, known, unmeasured = [], 0, 0
    for item in listed[:10]:
        domain = bare_domain(str(item.get("domain") or item.get("url") or ""))
        if domain and is_strong(domain, strong):
            known += 1
        elif item.get("authority") is not None:
            measured.append(float(item["authority"]))
        else:
            unmeasured += 1
    return Serp(tuple(measured), known, unmeasured)


def parse_row(raw: dict, strong: frozenset[str] = frozenset()) -> Row:
    raw = with_aliases(raw)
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
            raise ValueError(f"{keyword}: {key}={value!r} is not one of {list(allowed)}")
        return value

    def bounded(key, cast, low, high=None):
        value = num(key, cast)
        if value is not None and (value < low or (high is not None and value > high)):
            raise ValueError(f"{keyword}: {key}={value} is out of range")
        return value

    def flag(key):
        value = raw.get(key)
        if value is not None and not isinstance(value, bool):
            raise ValueError(f"{keyword}: {key}={value!r} must be true or false")
        return value

    serp = raw.get("serp")
    parsed = None
    if serp is not None:
        parsed = read_serp(serp, strong)

    return Row(
        keyword=keyword,
        volume=num("volume", int),
        kd=num("kd", float),
        intent=label("intent", INTENTS),
        page_intent=label("page_intent", INTENTS),
        serp_format=label("serp_format", PAGE_TYPES),
        page_format=label("page_format", PAGE_TYPES),
        serp=parsed,
        page_type=label("page_type", PAGE_TYPES),
        business_potential=bounded("business_potential", int, 0, 3),
        traffic_potential=bounded("traffic_potential", int, 0),
        competitors_in_top10=bounded("competitors_in_top10", int, 0),
        position=bounded("position", float, 1),
        source=label("source"),
        kd_source=label("kd_source"),
        meaning_match=flag("meaning_match"),
    )


def demand(row: Row) -> tuple[int | None, str]:
    if row.traffic_potential is not None:
        return row.traffic_potential, "traffic potential"
    return row.volume, "volume"


def kd_scale(row: Row) -> str:
    if row.kd_source and row.kd_source != BASE_KD_SOURCE:
        return f" ({row.kd_source} scale)"
    return ""


def judge(row: Row, t: Thresholds) -> tuple[str, list[str]]:
    if row.meaning_match is False:
        return "FAIL", ["SERP means something else"]

    fails, unknowns = [], []

    volume, source = demand(row)
    if volume is None:
        unknowns.append("volume")
    elif volume < t.min_volume:
        fails.append(f"{source} {volume} < {t.min_volume}")

    if row.kd is None:
        unknowns.append("kd")
    elif row.kd >= t.max_kd:
        fails.append(f"kd {row.kd:g}{kd_scale(row)} >= {t.max_kd:g}")

    if t.min_weak > 0:
        if row.serp is None or not row.serp.listed:
            unknowns.append("serp authority")
        else:
            weak = sum(1 for a in row.serp.measured if a <= t.max_authority)
            if weak < t.min_weak:
                if weak + row.serp.unmeasured >= t.min_weak:
                    unknowns.append("serp authority")
                else:
                    fails.append(
                        f"{weak} weak of {row.serp.counted} ({len(row.serp.measured)} measured, "
                        f"{row.serp.strong} known strong, {row.serp.unmeasured} unmeasured), need {t.min_weak}"
                    )

    if row.intent is None or row.page_intent is None:
        unknowns.append("intent")
    elif row.intent != row.page_intent:
        fails.append(f"intent {row.intent} != page {row.page_intent}")

    if row.serp_format is None or row.page_format is None:
        unknowns.append("format")
    elif row.serp_format != row.page_format:
        fails.append(f"serp format {row.serp_format} != page {row.page_format}")

    if row.business_potential == 0:
        fails.append("no business potential")
    elif t.min_business is not None:
        if row.business_potential is None:
            unknowns.append("business potential")
        elif row.business_potential < t.min_business:
            fails.append(f"business potential {row.business_potential} < {t.min_business}")

    if t.min_competitors is not None:
        if row.competitors_in_top10 is None:
            unknowns.append("competitors in top 10")
        elif row.competitors_in_top10 < t.min_competitors:
            fails.append(f"{row.competitors_in_top10} competitors in top 10, need {t.min_competitors}")

    if t.min_position is not None or t.max_position is not None:
        if row.position is None:
            unknowns.append("position")
        elif (t.min_position is not None and row.position < t.min_position) or (t.max_position is not None and row.position > t.max_position):
            fails.append(f"position {row.position:g} outside {position_range(t)}")

    if fails:
        return "FAIL", fails + [f"unknown {u}" for u in unknowns]
    if unknowns:
        return "UNKNOWN", [f"unknown {u}" for u in unknowns]
    return "PASS", []


def position_range(t: Thresholds) -> str:
    if t.min_position is not None and t.max_position is not None:
        return f"{t.min_position:g}-{t.max_position:g}"
    if t.min_position is not None:
        return f">= {t.min_position:g}"
    return f"<= {t.max_position:g}"


def fmt(value) -> str:
    return "?" if value is None else f"{value:g}" if isinstance(value, float) else str(value)


def describe(t: Thresholds) -> str:
    parts = [f"kd < {t.max_kd:g}"]
    if t.min_weak:
        parts.append(f">= {t.min_weak} top-10 domains at authority <= {t.max_authority:g}")
    parts.append(f"volume >= {t.min_volume}")
    if t.min_business is not None:
        parts.append(f"business potential >= {t.min_business}")
    if t.min_competitors is not None:
        parts.append(f">= {t.min_competitors} competitors in top 10")
    if t.min_position is not None or t.max_position is not None:
        parts.append(f"position {position_range(t)}")
    parts.append("intent and format match")
    return "gate: " + ", ".join(parts)


def entry(row: Row, verdict: str, reasons: list[str], profile: str) -> dict:
    out = {"keyword": row.keyword, "verdict": verdict, "reasons": reasons}
    if profile != "default":
        out["profile"] = profile
    if row.page_type:
        out["page_type"] = row.page_type
    if row.volume is not None:
        out["volume"] = row.volume
    if row.traffic_potential is not None:
        out["traffic_potential"] = row.traffic_potential
        out["volume_source"] = "traffic_potential"
    if row.business_potential is not None:
        out["business_potential"] = row.business_potential
    if row.source:
        out["source"] = row.source
    if row.kd_source:
        out["kd_source"] = row.kd_source
    return out


def extra_columns(rows: list[Row], t: Thresholds) -> list[tuple[str, object]]:
    cols = []
    if any(r.page_type for r in rows):
        cols.append(("type", lambda r: r.page_type))
    if t.min_business is not None or any(r.business_potential is not None for r in rows):
        cols.append(("business", lambda r: r.business_potential))
    if t.min_position is not None or t.max_position is not None or any(r.position is not None for r in rows):
        cols.append(("position", lambda r: r.position))
    if t.min_competitors is not None or any(r.competitors_in_top10 is not None for r in rows):
        cols.append(("competitors", lambda r: r.competitors_in_top10))
    return cols


def main() -> int:
    p = argparse.ArgumentParser(description="Keyword gate: PASS only when demand, difficulty, SERP weakness, intent and format all check out.")
    p.add_argument("file", nargs="?", help="JSON list of keyword rows (default stdin)")
    p.add_argument("--profile", choices=list(PROFILES), default="default", help="threshold preset; explicit flags override it")
    p.add_argument("--max-kd", type=float, help="kd must stay below this (default 20)")
    p.add_argument("--max-authority", type=float, help="domain authority at or below this counts as weak (default 30)")
    p.add_argument("--min-weak", type=int, help="weak domains needed in the top 10; 0 skips the rule (default 2)")
    p.add_argument("--min-volume", type=int, help="volume, or traffic_potential when the row has it (default 10)")
    p.add_argument("--min-business", type=int, help="business_potential needed; a row without it is UNKNOWN")
    p.add_argument("--min-competitors", type=int, help="competitors_in_top10 needed; a row without it is UNKNOWN")
    p.add_argument("--min-position", type=float, help="our current position must be at least this; a row without position is UNKNOWN")
    p.add_argument("--max-position", type=float, help="our current position must be at most this; a row without position is UNKNOWN")
    p.add_argument("--strong-domains", default=DEFAULT_STRONG_DOMAINS, metavar="PATH", help="file of domains that always count as strong, one per line (default references/strong-domains.txt; empty string disables)")
    p.add_argument("--json", action="store_true", help="print JSON instead of a markdown table")
    args = p.parse_args()

    t = resolve(args.profile, {
        "max_kd": args.max_kd, "max_authority": args.max_authority, "min_weak": args.min_weak, "min_volume": args.min_volume,
        "min_business": args.min_business, "min_competitors": args.min_competitors,
        "min_position": args.min_position, "max_position": args.max_position,
    })
    try:
        strong = load_strong_domains(args.strong_domains)
        data = json.load(open(args.file) if args.file else sys.stdin)
        rows = [parse_row(r, strong) for r in data]
    except (OSError, json.JSONDecodeError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f"gate: bad input: {e}", file=sys.stderr)
        return 2

    results = [(r, *judge(r, t)) for r in rows]
    order = {"PASS": 0, "UNKNOWN": 1, "FAIL": 2}
    results.sort(key=lambda x: (order[x[1]], -(demand(x[0])[0] or 0)))

    if args.json:
        print(json.dumps([entry(r, v, why, args.profile) for r, v, why in results], indent=2))
    else:
        cols = extra_columns(rows, t)
        print(f"profile: {args.profile}")
        print(describe(t))
        print("| verdict | keyword | volume | kd | " + "".join(f"{name} | " for name, _ in cols) + "reasons |")
        print("|---|---|---|---|" + "---|" * len(cols) + "---|")
        for r, v, why in results:
            volume, source = demand(r)
            shown = f"{fmt(volume)} ({source})" if r.traffic_potential is not None else fmt(volume)
            extras = "".join(f"{fmt(get(r))} | " for _, get in cols)
            print(f"| {v} | {r.keyword} | {shown} | {fmt(r.kd)} | {extras}{'; '.join(why)} |")
        counts = {k: sum(1 for _, v, _ in results if v == k) for k in order}
        print(f"\n{counts['PASS']} pass, {counts['UNKNOWN']} unknown, {counts['FAIL']} fail")
    return 0


if __name__ == "__main__":
    sys.exit(main())
