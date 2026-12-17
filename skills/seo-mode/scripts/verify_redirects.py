#!/usr/bin/env python3
import argparse
import csv
import http.client
import io
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from urllib.parse import urljoin, urlsplit

REDIRECTS = {301, 302, 303, 307, 308}
PERMANENT = {301, 308}
VERDICTS = ["PASS", "CHAIN", "WRONG", "LOOP", "FAIL"]


@dataclass
class Trace:
    hops: list = field(default_factory=list)
    error: str | None = None
    loop: bool = False
    exceeded: bool = False

    @property
    def redirects(self) -> int:
        return sum(1 for _, status in self.hops if status in REDIRECTS)

    @property
    def final_url(self) -> str | None:
        return self.hops[-1][0] if self.hops else None

    @property
    def final_status(self) -> int | None:
        return self.hops[-1][1] if self.hops else None


def fetch_once(url: str, timeout: float) -> tuple[int, str | None]:
    parts = urlsplit(url)
    cls = http.client.HTTPSConnection if parts.scheme == "https" else http.client.HTTPConnection
    conn = cls(parts.hostname, parts.port, timeout=timeout)
    try:
        target = parts.path or "/"
        if parts.query:
            target += "?" + parts.query
        conn.request("GET", target, headers={"User-Agent": "seo-mode-verify-redirects/1", "Accept": "*/*"})
        resp = conn.getresponse()
        return resp.status, resp.getheader("Location")
    finally:
        conn.close()


def trace(old: str, max_hops: int, timeout: float, fetch=fetch_once) -> Trace:
    t = Trace()
    seen = {old}
    url = old
    while True:
        try:
            status, location = fetch(url, timeout)
        except (OSError, http.client.HTTPException, ValueError) as e:
            t.error = f"timeout after {timeout:g}s" if isinstance(e, TimeoutError) else f"{type(e).__name__}: {e}".rstrip(": ")
            return t
        t.hops.append((url, status))
        if status not in REDIRECTS or not location:
            return t
        nxt = urljoin(url, location).split("#", 1)[0]
        if nxt in seen:
            t.loop = True
            t.hops.append((nxt, status))
            return t
        if t.redirects > max_hops:
            t.exceeded = True
            return t
        seen.add(nxt)
        url = nxt


def same_url(a: str, b: str) -> bool:
    def norm(u: str) -> tuple:
        s = urlsplit(u.split("#", 1)[0])
        return (s.scheme.lower(), s.netloc.lower(), s.path.rstrip("/"), s.query)
    return norm(a) == norm(b)


def is_root(url: str) -> bool:
    return urlsplit(url).path.strip("/") == "" and not urlsplit(url).query


def judge(new: str, t: Trace, max_hops: int) -> tuple[str, str]:
    if t.loop:
        return "LOOP", "URL repeats: " + " > ".join(u for u, _ in t.hops)
    if t.error:
        return "FAIL", t.error
    if t.exceeded:
        return "FAIL", f"more than {max_hops} hops"
    status, final = t.final_status, t.final_url

    if new == "410":
        if t.redirects:
            return "WRONG", f"expected 410 with no redirect, redirected {t.redirects} time(s) to {final} ({status})"
        if status == 410:
            return "PASS", ""
        if status >= 400:
            return "FAIL", f"expected 410, got {status}"
        return "WRONG", f"expected 410, got {status}"

    if status != 200:
        if status in REDIRECTS:
            return "FAIL", f"{status} without a Location header"
        return "FAIL", f"final status {status}"
    if t.redirects == 0:
        return "WRONG", "no redirect, old URL answers 200"
    first = t.hops[0][1]
    if t.redirects == 1 and first not in PERMANENT:
        return "FAIL", "not permanent"
    if not same_url(final, new):
        if is_root(final) and not is_root(new):
            return "WRONG", f"home catch-all: ends at {final}"
        return "WRONG", f"ends at {final}"
    if t.redirects == 1:
        return "PASS", ""
    temporary = [s for _, s in t.hops[:-1] if s not in PERMANENT]
    note = f"{t.redirects} hops"
    if temporary:
        note += f", temporary {'/'.join(str(s) for s in temporary)} in chain"
    return "CHAIN", note


def parse_map(text: str) -> list:
    reader = csv.reader(io.StringIO(text))
    header = next(reader, None)
    if header is None or [h.strip().lower() for h in header] != ["old", "new"]:
        raise ValueError("header must be: old,new")
    rows = []
    for n, raw in enumerate(reader, start=2):
        if not any(c.strip() for c in raw):
            continue
        if len(raw) != 2:
            raise ValueError(f"line {n}: expected 2 columns, got {len(raw)}")
        old, new = raw[0].strip(), raw[1].strip()
        for label, value in (("old", old), ("new", new)):
            if label == "new" and value == "410":
                continue
            parts = urlsplit(value)
            if parts.scheme not in ("http", "https") or not parts.netloc:
                raise ValueError(f"line {n}: {label} {value!r} is not an absolute http(s) URL")
        rows.append((old, new))
    if not rows:
        raise ValueError("no rows")
    return rows


def check(row: tuple, max_hops: int, timeout: float) -> dict:
    old, new = row
    t = trace(old, max_hops, timeout)
    verdict, reason = judge(new, t, max_hops)
    return {
        "old": old,
        "new": new,
        "verdict": verdict,
        "reason": reason,
        "hops": [{"url": u, "status": s} for u, s in t.hops],
        "final_url": t.final_url,
        "final_status": t.final_status,
    }


def cell(value) -> str:
    return str(value).replace("|", "%7C")


def main() -> int:
    p = argparse.ArgumentParser(description="Prove a redirect map: one permanent hop from every old URL to its new URL, or 410.")
    p.add_argument("file", nargs="?", help="CSV with header old,new (default stdin); new may be 410")
    p.add_argument("--max-hops", type=int, default=5)
    p.add_argument("--timeout", type=float, default=10)
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--json", action="store_true", help="print JSON instead of a markdown table")
    args = p.parse_args()

    if args.max_hops < 1 or args.timeout <= 0 or args.concurrency < 1:
        print("verify_redirects: bad input: --max-hops, --timeout and --concurrency must be positive", file=sys.stderr)
        return 2
    try:
        text = open(args.file, newline="").read() if args.file else sys.stdin.read()
        rows = parse_map(text)
    except (ValueError, OSError, csv.Error) as e:
        print(f"verify_redirects: bad input: {e}", file=sys.stderr)
        return 2

    with ThreadPoolExecutor(max_workers=args.concurrency) as pool:
        results = list(pool.map(lambda r: check(r, args.max_hops, args.timeout), rows))
    counts = {v: sum(1 for r in results if r["verdict"] == v) for v in VERDICTS}

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f"verify_redirects: PASS is one 301 or 308 hop to the new URL ending 200 (or 410 with no redirect), max {args.max_hops} hops, timeout {args.timeout:g}s")
        print("| verdict | old | new | chain | final | reason |")
        print("|---|---|---|---|---|---|")
        for r in results:
            chain = " > ".join(str(h["status"]) for h in r["hops"]) or "-"
            print(f"| {r['verdict']} | {cell(r['old'])} | {cell(r['new'])} | {chain} | {cell(r['final_url'] or '-')} | {cell(r['reason'])} |")
        print(f"\n{len(results)} rows: " + ", ".join(f"{counts[v]} {v}" for v in VERDICTS))
    return 0 if counts["PASS"] == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
