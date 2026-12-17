#!/usr/bin/env python3
import argparse
import gzip
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, deque
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import Request, urlopen

CHROME_TAGS = {"nav", "header", "footer", "aside"}
CHROME_ROLES = {"navigation", "banner", "contentinfo"}
MAIN_TAGS = {"main", "article"}
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
OK_FROM = 3
ANCHOR_MIN = 3
ANCHOR_MAX = 7
MAX_DEPTH = 3
MAX_SITEMAP_NESTING = 3


@dataclass(frozen=True)
class PageLinks:
    contextual: tuple[str, ...]
    chrome: tuple[str, ...]
    everything: tuple[str, ...]
    anchors: tuple[tuple[str, str], ...] = ()


class Extractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.chrome = 0
        self.main = 0
        self.has_main = False
        self.links = []
        self.open_link = None

    def close_link(self):
        if self.open_link is not None:
            href, in_chrome, in_main, parts = self.open_link
            self.links.append((href, in_chrome, in_main, " ".join("".join(parts).split())))
            self.open_link = None

    def handle_data(self, data):
        if self.open_link is not None:
            self.open_link[3].append(data)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "img" and self.open_link is not None and attrs.get("alt"):
            self.open_link[3].append(f" {attrs['alt']} ")
        if tag == "a":
            self.close_link()
            if attrs.get("href") is not None:
                self.open_link = (attrs["href"], self.chrome > 0, self.main > 0, [])
        if tag in VOID_TAGS:
            return
        roles = set((attrs.get("role") or "").lower().split())
        is_chrome = tag in CHROME_TAGS or bool(roles & CHROME_ROLES)
        is_main = tag in MAIN_TAGS
        self.stack.append((tag, is_chrome, is_main))
        self.chrome += is_chrome
        self.main += is_main
        self.has_main = self.has_main or is_main

    def handle_endtag(self, tag):
        if tag == "a":
            self.close_link()
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for _, is_chrome, is_main in self.stack[i:]:
                    self.chrome -= is_chrome
                    self.main -= is_main
                del self.stack[i:]
                return


def normalise(href: str, base: str, netloc: str) -> str | None:
    href = href.strip()
    if not href or href.startswith("#"):
        return None
    parts = urlsplit(urljoin(base, href))
    if parts.scheme not in ("http", "https") or parts.netloc.lower() != netloc:
        return None
    return unquote(parts.path or "/").rstrip("/") or "/"


def extract(html: str, own_path: str, base: str, netloc: str) -> PageLinks:
    parser = Extractor()
    parser.feed(html)
    parser.close()
    parser.close_link()
    contextual, chrome, everything, anchors = [], [], [], []
    for href, in_chrome, in_main, text in parser.links:
        target = normalise(href, base, netloc)
        if target is None or target == own_path:
            continue
        everything.append(target)
        if in_chrome:
            chrome.append(target)
        elif in_main or not parser.has_main:
            contextual.append(target)
            anchors.append((target, text))
    return PageLinks(tuple(contextual), tuple(chrome), tuple(everything), tuple(anchors))


def band(contextual_inbound: int, chrome_inbound: int, any_inbound: int) -> str:
    if contextual_inbound >= OK_FROM:
        return "OK"
    if contextual_inbound == 0 and any_inbound == 0:
        return "ORPHAN"
    if contextual_inbound == 0 and chrome_inbound > 0:
        return "NAV-ONLY"
    return "UNDERLINKED"


def anchor_warnings(pages: dict[str, PageLinks], low: int, high: int) -> list[dict]:
    found = set()
    for source, links in pages.items():
        for target, text in links.anchors:
            words = len(text.split())
            if words < low or words > high:
                found.add((source, target, text, words))
    return [
        {"source": s, "target": t, "text": x, "words": w, "issue": "short" if w < low else "long"}
        for s, t, x, w in sorted(found)
    ]


def click_depths(pages: dict[str, PageLinks]) -> dict[str, int]:
    if "/" not in pages:
        return {}
    depth = {"/": 0}
    queue = deque(["/"])
    while queue:
        node = queue.popleft()
        for target in pages[node].everything if node in pages else ():
            if target not in depth:
                depth[target] = depth[node] + 1
                queue.append(target)
    return depth


def analyse(pages: dict[str, PageLinks], money: list[re.Pattern]) -> list[dict]:
    contextual, chrome, sources, inbound = Counter(), Counter(), {}, Counter()
    for source, links in pages.items():
        for target in links.everything:
            inbound[target] += 1
        for target in links.contextual:
            contextual[target] += 1
            sources.setdefault(target, set()).add(source)
        for target in links.chrome:
            chrome[target] += 1
    depths = click_depths(pages)
    root_known = "/" in pages
    rows = []
    for path in pages:
        depth = depths.get(path) if root_known else None
        flags = []
        if not root_known:
            flags.append("depth unknown")
        elif depth is None:
            flags.append("unreachable")
        elif depth > MAX_DEPTH:
            flags.append(f"deep ({depth})")
        rows.append({
            "page": path,
            "money": any(m.search(path) for m in money),
            "contextual_inbound": contextual[path],
            "linking_pages": len(sources.get(path, ())),
            "chrome_inbound": chrome[path],
            "band": band(contextual[path], chrome[path], inbound[path]),
            "depth": depth,
            "flags": flags,
        })
    rows.sort(key=lambda r: (not r["money"], r["contextual_inbound"], r["page"]))
    return rows


def fetch(url: str, timeout: float = 20) -> tuple[str, bytes]:
    request = Request(url, headers={"User-Agent": "seo-mode-link-graph/1.0"})
    with urlopen(request, timeout=timeout) as response:
        data = response.read()
        final = response.geturl()
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    return final, data


def sitemap_locs(url: str, limit: int, failed: list, nesting: int = 0, seen: set | None = None) -> list[str]:
    seen = seen if seen is not None else set()
    if url in seen or nesting > MAX_SITEMAP_NESTING:
        return []
    seen.add(url)
    _, data = fetch(url)
    root = ET.fromstring(data)
    is_index = root.tag.rsplit("}", 1)[-1] == "sitemapindex"
    locs = [(el.text or "").strip() for el in root.iter() if el.tag.rsplit("}", 1)[-1] == "loc"]
    locs = [loc for loc in locs if loc]
    if not is_index:
        return locs
    pages = []
    for child in locs:
        if len(pages) >= limit:
            break
        try:
            pages.extend(sitemap_locs(child, limit - len(pages), failed, nesting + 1, seen))
        except Exception as e:
            failed.append({"url": child, "error": str(e)})
    return pages


def crawl_sitemap(sitemap: str, limit: int, concurrency: int, money: list[re.Pattern]) -> tuple[str, dict[str, PageLinks], list]:
    parts = urlsplit(sitemap)
    origin = f"{parts.scheme}://{parts.netloc}"
    netloc = parts.netloc.lower()
    failed = []
    urls = {}
    for loc in sitemap_locs(sitemap, limit, failed):
        path = normalise(loc, sitemap, netloc)
        if path is not None:
            urls.setdefault(path, loc)
    urls = {"/": origin + "/", **{p: u for p, u in urls.items() if p != "/"}}
    chosen = list(urls.items())[:limit]

    def load(item):
        path, url = item
        try:
            final, data = fetch(url)
            return path, extract(data.decode("utf-8", "replace"), path, final, netloc), None
        except Exception as e:
            return path, None, {"url": url, "error": str(e)}

    pages = {}
    with ThreadPoolExecutor(max_workers=max(1, concurrency)) as pool:
        for path, links, error in pool.map(load, chosen):
            if error:
                failed.append(error)
            else:
                pages[path] = links
    return origin, pages, failed


def route_for(relative: str) -> tuple[str, str]:
    relative = relative.replace(os.sep, "/")
    if relative == "index.html":
        return "/", "/"
    if relative.endswith("/index.html"):
        route = "/" + relative[: -len("/index.html")]
        return route, route + "/"
    route = "/" + relative[: -len(".html")]
    return route, "/" + relative


def read_html_dir(directory: str, site: str) -> dict[str, PageLinks]:
    netloc = urlsplit(site).netloc.lower()
    pages = {}
    for folder, _, files in sorted(os.walk(directory)):
        for name in sorted(files):
            if not name.endswith(".html"):
                continue
            full = os.path.join(folder, name)
            route, base_path = route_for(os.path.relpath(full, directory))
            if route in pages:
                continue
            with open(full, encoding="utf-8", errors="replace") as handle:
                pages[route] = extract(handle.read(), route, site + base_path, netloc)
    return pages


def cell(text: str) -> str:
    return text.replace("|", "%7C")


def render_table(rows: list[dict], failed: list, site: str, anchors: list[dict], low: int, high: int) -> str:
    out = [f"link_graph: {site}, contextual links only (main or article, else body, minus nav, header, footer, aside)"]
    out.append("| page | money | contextual | linking pages | chrome | band | depth | flags |")
    out.append("|---|---|---|---|---|---|---|---|")
    for r in rows:
        depth = "?" if r["depth"] is None else r["depth"]
        out.append(
            f"| {cell(r['page'])} | {'yes' if r['money'] else ''} | {r['contextual_inbound']} | {r['linking_pages']} "
            f"| {r['chrome_inbound']} | {r['band']} | {depth} | {', '.join(r['flags'])} |"
        )
    if anchors:
        out.append("")
        out.append(f"anchors (warnings, contextual inbound text outside {low} to {high} words)")
        out.append("| source | target | text | words |")
        out.append("|---|---|---|---|")
        for a in anchors:
            out.append(f"| {cell(a['source'])} | {cell(a['target'])} | {cell(a['text'] or '(no text)')} | {a['words']} |")
    out.append("")
    out.append(summary_line(rows, failed, anchors))
    return "\n".join(out)


def summarise(rows: list[dict], failed: list, anchors: list[dict] | None = None) -> dict:
    bands = Counter(r["band"] for r in rows)
    return {
        "pages": len(rows),
        "ORPHAN": bands["ORPHAN"],
        "NAV-ONLY": bands["NAV-ONLY"],
        "UNDERLINKED": bands["UNDERLINKED"],
        "OK": bands["OK"],
        "deep": sum(1 for r in rows if any(f.startswith("deep") for f in r["flags"])),
        "unreachable": sum(1 for r in rows if "unreachable" in r["flags"]),
        "failed": len(failed),
        "anchor_warnings": len(anchors or ()),
    }


def summary_line(rows: list[dict], failed: list, anchors: list[dict] | None = None) -> str:
    s = summarise(rows, failed, anchors)
    line = (
        f"{s['pages']} pages: {s['ORPHAN']} orphan, {s['NAV-ONLY']} nav-only, {s['UNDERLINKED']} underlinked, {s['OK']} ok; "
        f"{s['deep']} deeper than {MAX_DEPTH} clicks, {s['unreachable']} unreachable"
    )
    if s["anchor_warnings"]:
        line += f"; {s['anchor_warnings']} anchor warning(s)"
    if failed:
        line += f"; {len(failed)} failed to fetch"
    return line


def main() -> int:
    p = argparse.ArgumentParser(description="Count contextual internal links into each page from rendered HTML, with click depth.")
    p.add_argument("--sitemap", help="XML sitemap or sitemap index URL")
    p.add_argument("--html-dir", help="directory of built HTML")
    p.add_argument("--site", help="site origin for --html-dir, such as https://example.com")
    p.add_argument("--limit", type=int, default=500, help="most pages to fetch from a sitemap")
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--money", action="append", default=[], help="regex on the path that marks a money page; repeatable")
    p.add_argument("--anchor-min", type=int, default=ANCHOR_MIN, help="warn on contextual inbound anchors with fewer words")
    p.add_argument("--anchor-max", type=int, default=ANCHOR_MAX, help="warn on contextual inbound anchors with more words")
    p.add_argument("--json", action="store_true", help="print JSON instead of a markdown table")
    args = p.parse_args()

    def bad(message):
        print(f"link_graph: bad input: {message}", file=sys.stderr)
        return 2

    if bool(args.sitemap) == bool(args.html_dir):
        return bad("give exactly one of --sitemap or --html-dir")
    if args.limit < 1 or args.concurrency < 1:
        return bad("--limit and --concurrency must be at least 1")
    if args.anchor_min < 0 or args.anchor_max < args.anchor_min:
        return bad("--anchor-min must be 0 or more and --anchor-max at least --anchor-min")
    try:
        money = [re.compile(m) for m in args.money]
    except re.error as e:
        return bad(f"--money: {e}")

    failed = []
    if args.html_dir:
        site = urlsplit(args.site or "")
        if not args.site or site.scheme not in ("http", "https") or not site.netloc:
            return bad("--html-dir needs --site with an http or https origin")
        if not os.path.isdir(args.html_dir):
            return bad(f"{args.html_dir} is not a directory")
        origin = f"{site.scheme}://{site.netloc}"
        pages = read_html_dir(args.html_dir, origin)
    else:
        parts = urlsplit(args.sitemap)
        if parts.scheme not in ("http", "https") or not parts.netloc:
            return bad("--sitemap must be an http or https URL")
        try:
            origin, pages, failed = crawl_sitemap(args.sitemap, args.limit, args.concurrency, money)
        except Exception as e:
            return bad(f"sitemap {args.sitemap}: {e}")

    if not pages:
        return bad("no pages found")

    rows = analyse(pages, money)
    anchors = anchor_warnings(pages, args.anchor_min, args.anchor_max)
    if args.json:
        print(json.dumps({"site": origin, "pages": rows, "anchors": anchors, "summary": summarise(rows, failed, anchors), "failed": failed}, indent=2))
    else:
        print(render_table(rows, failed, origin, anchors, args.anchor_min, args.anchor_max))
    return 0


if __name__ == "__main__":
    sys.exit(main())
