#!/usr/bin/env python3
import argparse
import json
import sys
from dataclasses import dataclass, field
from urllib.parse import parse_qs, parse_qsl, urlencode, urlsplit


IDENTIFYING_PATHS = ("watch", "item", "p", "id")
TRACKING = ("utm_", "gclid", "fbclid")
REDIRECTS = {"/goto": ("url",), "/url": ("q", "url")}


def unwrap(text: str) -> str:
    for _ in range(5):
        parts = urlsplit(text if "//" in text else "//" + text)
        host = (parts.hostname or "").lower()
        keys = REDIRECTS.get(parts.path.rstrip("/"))
        if not keys or not (host.startswith("google.") or ".google." in f".{host}"):
            break
        query = parse_qs(parts.query)
        target = next((query[k][0] for k in keys if query.get(k) and query[k][0].strip()), None)
        if target is None:
            break
        text = target.strip()
    return text


def kept_query(host: str, path: str, query: str) -> str:
    last = path.rstrip("/").rsplit("/", 1)[-1].lower()
    if last not in IDENTIFYING_PATHS:
        return ""
    pairs = [(k, v) for k, v in parse_qsl(query, keep_blank_values=True) if not k.lower().startswith(TRACKING)]
    if last == "watch" and host.endswith("youtube.com"):
        pairs = [(k, v) for k, v in pairs if k == "v"]
    return urlencode(sorted(pairs))


def normalise(url: str) -> str:
    text = unwrap(url.strip())
    if "//" not in text:
        text = "//" + text
    parts = urlsplit(text)
    host = (parts.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    port = f":{parts.port}" if parts.port else ""
    path = parts.path.rstrip("/")
    query = kept_query(host, path, parts.query)
    return f"{host}{port}{path}" + (f"?{query}" if query else "")


@dataclass
class Keyword:
    keyword: str
    volume: int
    type: str | None
    urls: frozenset


@dataclass
class Cluster:
    head: Keyword
    members: list = field(default_factory=list)

    @property
    def volume(self) -> int:
        return sum(m.volume for m in self.members)


def parse_row(raw) -> Keyword:
    if not isinstance(raw, dict):
        raise ValueError(f"row is not an object: {raw!r}")
    keyword = str(raw.get("keyword", "")).strip()
    if not keyword:
        raise ValueError(f"row without keyword: {raw}")
    urls = raw.get("urls")
    if not isinstance(urls, list) or not all(isinstance(u, str) for u in urls):
        raise ValueError(f"{keyword}: urls must be a list of strings")
    volume = raw.get("volume")
    if volume is None or volume == "":
        volume = 0
    try:
        volume = int(volume)
    except (TypeError, ValueError):
        raise ValueError(f"{keyword}: volume {volume!r} is not a number")
    kind = raw.get("type")
    kind = str(kind).strip().lower() if kind not in (None, "") else None
    return Keyword(keyword, volume, kind, frozenset(normalise(u) for u in urls if u.strip()))


def cluster(rows: list, join: int, same_type_join: int) -> list:
    clusters: list = []
    for row in sorted(rows, key=lambda r: -r.volume):
        best, best_shared = None, 0
        for c in clusters:
            shared = len(row.urls & c.head.urls)
            eligible = shared >= join or (shared >= same_type_join and row.type is not None and row.type == c.head.type)
            if eligible and shared > best_shared:
                best, best_shared = c, shared
        if best is None:
            clusters.append(Cluster(row, [row]))
        else:
            best.members.append(row)
    clusters.sort(key=lambda c: -c.volume)
    return clusters


def main() -> int:
    p = argparse.ArgumentParser(description="Group keywords that Google answers with the same top-10 pages.")
    p.add_argument("file", nargs="?", help="JSON list of {keyword, volume, type, urls} (default stdin)")
    p.add_argument("--join", type=int, default=3, help="shared top-10 URLs that join any keyword to a cluster head")
    p.add_argument("--same-type-join", type=int, default=2, help="shared URLs that join a keyword of the same type")
    p.add_argument("--json", action="store_true", help="print JSON instead of a markdown table")
    args = p.parse_args()

    try:
        data = json.load(open(args.file) if args.file else sys.stdin)
        if not isinstance(data, list):
            raise ValueError("expected a JSON list")
        rows = [parse_row(r) for r in data]
    except (ValueError, OSError) as e:
        print(f"cluster: bad input: {e}", file=sys.stderr)
        return 2

    clusters = cluster(rows, args.join, args.same_type_join)

    if args.json:
        print(json.dumps([
            {"head": c.head.keyword, "type": c.head.type, "volume": c.volume, "keywords": [m.keyword for m in c.members]}
            for c in clusters
        ], indent=2))
    else:
        print(f"cluster: join at {args.join} shared URLs, or {args.same_type_join} when the type matches")
        print("| head | type | volume | keywords |")
        print("|---|---|---|---|")
        for c in clusters:
            print(f"| {c.head.keyword} | {c.head.type or '?'} | {c.volume} | {', '.join(m.keyword for m in c.members)} |")
        print(f"\n{len(rows)} keywords, {len(clusters)} clusters: one page per cluster")
    return 0


if __name__ == "__main__":
    sys.exit(main())
