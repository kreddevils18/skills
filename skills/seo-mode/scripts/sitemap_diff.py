#!/usr/bin/env python3
import argparse
import gzip
import io
import json
import os
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

MAX_INDEX_LEVELS = 3
MAX_BYTES = 100 * 1024 * 1024


class FetchError(Exception):
    pass


def fetch(url: str, timeout: float) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "seo-mode-sitemap-diff", "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as e:
        raise FetchError(f"{url}: HTTP {e.code}") from None
    except (urllib.error.URLError, OSError, ValueError) as e:
        raise FetchError(f"{url}: {getattr(e, 'reason', e)}") from None
    if len(body) > MAX_BYTES:
        raise FetchError(f"{url}: larger than {MAX_BYTES} bytes")
    if body[:2] == b"\x1f\x8b":
        try:
            with gzip.GzipFile(fileobj=io.BytesIO(body)) as gz:
                body = gz.read(MAX_BYTES + 1)
        except (OSError, EOFError) as e:
            raise FetchError(f"{url}: bad gzip: {e}") from None
        if len(body) > MAX_BYTES:
            raise FetchError(f"{url}: larger than {MAX_BYTES} bytes unpacked")
    return body


def parse(body: bytes, url: str) -> tuple[str, list[str]]:
    try:
        root = ET.fromstring(body)
    except ET.ParseError as e:
        raise FetchError(f"{url}: not XML: {e}") from None
    kind = root.tag.rsplit("}", 1)[-1]
    if kind not in ("sitemapindex", "urlset"):
        raise FetchError(f"{url}: root element <{kind}> is not a sitemap")
    child = "sitemap" if kind == "sitemapindex" else "url"
    locs = []
    for node in root:
        if node.tag.rsplit("}", 1)[-1] != child:
            continue
        for leaf in node:
            if leaf.tag.rsplit("}", 1)[-1] == "loc" and leaf.text and leaf.text.strip():
                locs.append(leaf.text.strip())
    return kind, locs


def collect(url: str, timeout: float) -> list[str]:
    urls: set[str] = set()
    seen: set[str] = set()

    def walk(target: str, level: int) -> None:
        if target in seen:
            return
        seen.add(target)
        kind, locs = parse(fetch(target, timeout), target)
        if kind == "urlset":
            urls.update(locs)
            return
        if level > MAX_INDEX_LEVELS:
            raise FetchError(f"{target}: sitemap index nested deeper than {MAX_INDEX_LEVELS} levels")
        for loc in locs:
            walk(loc, level + 1)

    walk(url, 1)
    if not urls:
        raise FetchError(f"{url}: no URLs found")
    return sorted(urls)


def read_store(path: str) -> list[str]:
    with open(path) as f:
        return sorted({line.strip() for line in f if line.strip()})


def write_store(path: str, urls: list[str]) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = f"{path}.tmp"
    with open(tmp, "w") as f:
        f.write("".join(f"{u}\n" for u in urls))
    os.replace(tmp, path)


def section(url: str) -> str:
    parts = [s for s in urlparse(url).path.split("/") if s]
    return f"/{parts[0]}" if parts else "/"


def group(urls: list[str]) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {}
    for u in urls:
        groups.setdefault(section(u), []).append(u)
    return dict(sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])))


def render_groups(title: str, urls: list[str]) -> list[str]:
    out = [f"## {title} ({len(urls)})"]
    for name, items in group(urls).items():
        out.append(f"### {name} ({len(items)})")
        out += [f"- {u}" for u in items]
    return out


def main() -> int:
    p = argparse.ArgumentParser(description="Watch what a competitor publishes: snapshot a sitemap, later diff it against the snapshot.")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, text in (("snapshot", "fetch the sitemap and write the sorted URL list to the store"),
                       ("diff", "fetch again, print URLs added and removed by first path segment, then update the store")):
        s = sub.add_parser(name, help=text)
        s.add_argument("sitemap_url", help="sitemap or sitemap index URL; index files are followed up to 3 levels, .gz is read")
        s.add_argument("--store", required=True, help="file holding the last snapshot, one URL per line")
        s.add_argument("--timeout", type=float, default=10, help="seconds per request")
        if name == "diff":
            s.add_argument("--dry-run", action="store_true", help="leave the store unchanged")
            s.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    args = p.parse_args()

    if args.cmd == "diff" and not os.path.exists(args.store):
        print(f"sitemap_diff: no store at {args.store}; run `snapshot {args.sitemap_url} --store {args.store}` first", file=sys.stderr)
        return 2

    try:
        current = collect(args.sitemap_url, args.timeout)
        old = read_store(args.store) if args.cmd == "diff" else []
    except (FetchError, OSError) as e:
        print(f"sitemap_diff: {e}", file=sys.stderr)
        return 2

    if args.cmd == "snapshot":
        write_store(args.store, current)
        print(f"snapshot: {len(current)} URLs from {args.sitemap_url} written to {args.store}")
        return 0

    before, now = set(old), set(current)
    added = sorted(now - before)
    removed = sorted(before - now)
    updated = not args.dry_run
    if updated:
        write_store(args.store, current)

    if args.json:
        print(json.dumps({"added": group(added), "removed": group(removed), "unchanged": len(now & before),
                          "store_updated": updated}, indent=2))
        return 0
    out = [f"sitemap_diff: {args.sitemap_url} against {args.store} ({len(old)} URLs before, {len(current)} now)", ""]
    out += render_groups("Added", added) if added else ["## Added (0)"]
    out.append("")
    out += render_groups("Removed", removed) if removed else ["## Removed (0)"]
    out += ["", f"{len(added)} added, {len(removed)} removed, {len(now & before)} unchanged, store {'updated' if updated else 'not updated (--dry-run)'}"]
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
