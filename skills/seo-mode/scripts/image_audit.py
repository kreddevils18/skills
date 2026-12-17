#!/usr/bin/env python3
import argparse
import json
import os
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import Request, urlopen

KB = 1024
COVER_MAX = 350 * KB
IMAGE_MAX = 220 * KB
ALT_MIN = 80
ALT_MAX = 160
GOOD_FORMATS = {"webp", "avif"}
RASTER_FORMATS = {"jpg", "jpeg", "jfif", "png", "gif", "bmp", "tif", "tiff"}
GENERIC_NAME = re.compile(r"^(image|img)[-_ ]?\d*$|^screen[-_ ]?shot|^untitled|^dsc[-_ ]?\d", re.I)
ALT_PREFIX = re.compile(r"^(image|picture) of\b", re.I)
SITE_WIDE_MIN = 3
SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.I)


@dataclass(frozen=True)
class Image:
    src: str
    alt: str | None
    width: str
    height: str
    loading: str
    fetchpriority: str
    size: int | None


class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.images = []
        self.noscript = 0

    def handle_starttag(self, tag, attrs):
        if tag == "noscript":
            self.noscript += 1
        elif tag == "img" and not self.noscript:
            self.images.append({k: (v if v is not None else "") for k, v in attrs})

    def handle_startendtag(self, tag, attrs):
        if tag == "img":
            self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == "noscript":
            self.noscript = max(0, self.noscript - 1)


def parse_images(html: str) -> list[dict]:
    parser = Collector()
    parser.feed(html)
    parser.close()
    return parser.images


def local_size(src: str, html_path: str, root: str) -> int | None:
    if not src or src.startswith("//") or SCHEME.match(src):
        return None
    path = unquote(urlsplit(src).path)
    base = root if path.startswith("/") else os.path.dirname(html_path)
    full = os.path.normpath(os.path.join(base, path.lstrip("/")))
    return os.path.getsize(full) if os.path.isfile(full) else None


def remote_size(url: str, timeout: float = 15) -> int | None:
    try:
        request = Request(url, method="HEAD", headers={"User-Agent": "seo-mode-image-audit/1.0"})
        with urlopen(request, timeout=timeout) as response:
            length = response.headers.get("Content-Length")
        return int(length) if length is not None and length.strip().isdigit() else None
    except Exception:
        return None


def build_images(raw: list[dict], size_of) -> list[Image]:
    images = []
    for attrs in raw:
        src = attrs.get("src", "").strip()
        images.append(Image(
            src=src,
            alt=attrs.get("alt"),
            width=attrs.get("width", "").strip(),
            height=attrs.get("height", "").strip(),
            loading=attrs.get("loading", "").strip().lower(),
            fetchpriority=attrs.get("fetchpriority", "").strip().lower(),
            size=size_of(src) if src else None,
        ))
    return images


def kb(size: int) -> str:
    return f"{size / KB:.1f} KB"


def audit_page(images: list[Image]) -> list[tuple[str, int, str, str]]:
    issues = []
    high_seen = 0
    for index, img in enumerate(images):
        def add(severity, code, message):
            issues.append((severity, index, code, message))

        if img.alt is None:
            add("ERROR", "alt-missing", "missing alt attribute")
        if not img.width or not img.height:
            missing = [n for n, v in (("width", img.width), ("height", img.height)) if not v]
            add("ERROR", "dimensions-missing", f"missing {' and '.join(missing)}")
        if img.fetchpriority == "high":
            high_seen += 1
            if index > 0:
                add("ERROR", "fetchpriority-not-first", 'fetchpriority="high" on an image that is not the first')
            if high_seen > 1:
                add("ERROR", "fetchpriority-multiple", 'fetchpriority="high" on more than one image')
        if index == 0 and img.loading == "lazy":
            add("ERROR", "lazy-cover", 'loading="lazy" on the first image')
        if img.size is not None:
            limit = COVER_MAX if index == 0 else IMAGE_MAX
            if img.size > limit:
                role = "cover" if index == 0 else "image"
                add("ERROR", "size-cover" if index == 0 else "size-image", f"{role} is {kb(img.size)}, limit {kb(limit)}")

        alt = (img.alt or "").strip()
        if alt:
            if len(alt) < ALT_MIN or len(alt) > ALT_MAX:
                add("WARN", "alt-length", f"alt is {len(alt)} characters, aim for {ALT_MIN} to {ALT_MAX}")
            if ALT_PREFIX.match(alt):
                add("WARN", "alt-prefix", 'alt starts with "image of" or "picture of"')

        if img.src and not img.src.startswith("data:"):
            path = unquote(urlsplit(img.src).path)
            stem, ext = os.path.splitext(os.path.basename(path))
            if stem and GENERIC_NAME.search(stem):
                add("WARN", "generic-filename", f"generic filename {os.path.basename(path)}")
            ext = ext.lstrip(".").lower()
            if ext in RASTER_FORMATS and ext not in GOOD_FORMATS:
                add("WARN", "format", f"{ext} is raster, prefer webp or avif")
    return issues


def sharable(src: str) -> bool:
    return bool(src) and (src.startswith("/") or src.startswith("//") or bool(SCHEME.match(src))) and not src.startswith("data:")


def split_site_wide(issues: list[dict], pages: int) -> tuple[list[dict], list[dict]]:
    if pages < 2:
        return [], issues
    seen, severity = defaultdict(set), {}
    for i in issues:
        if sharable(i["src"]):
            key = (i["src"], i["code"], i["issue"])
            seen[key].add(i["page"])
            severity[key] = i["severity"]
    wide = {k for k, v in seen.items() if len(v) >= SITE_WIDE_MIN}
    site_wide = [{"severity": severity[k], "src": k[0], "code": k[1], "issue": k[2], "pages": len(seen[k])} for k in wide]
    site_wide.sort(key=lambda w: (w["severity"] != "ERROR", -w["pages"], w["src"], w["code"]))
    rest = [i for i in issues if (i["src"], i["code"], i["issue"]) not in wide]
    return site_wide, rest


def read_source(target: str, html_root: str | None) -> tuple[str, str, object]:
    if re.match(r"^https?://", target, re.I):
        request = Request(target, headers={"User-Agent": "seo-mode-image-audit/1.0"})
        with urlopen(request, timeout=20) as response:
            html = response.read().decode("utf-8", "replace")
            final = response.geturl()
        return target, html, lambda src: remote_size(urljoin(final, src))
    with open(target, encoding="utf-8", errors="replace") as handle:
        html = handle.read()
    root = html_root or os.path.dirname(os.path.abspath(target))
    return target, html, lambda src: local_size(src, os.path.abspath(target), root)


def collect_targets(args) -> list[tuple[str, str | None]]:
    targets = []
    if args.html_dir:
        root = os.path.abspath(args.html_dir)
        for folder, _, files in sorted(os.walk(root)):
            for name in sorted(files):
                if name.endswith((".html", ".htm")):
                    targets.append((os.path.join(folder, name), root))
    targets.extend((t, None) for t in args.targets)
    return targets


def main() -> int:
    p = argparse.ArgumentParser(description="Audit <img> tags for search and speed: alt, dimensions, loading, fetchpriority, weight, format.")
    p.add_argument("targets", nargs="*", help="HTML files or page URLs")
    p.add_argument("--html-dir", help="directory of built HTML; also the root for absolute image paths")
    p.add_argument("--json", action="store_true", help="print JSON instead of a markdown table")
    args = p.parse_args()

    def bad(message):
        print(f"image_audit: bad input: {message}", file=sys.stderr)
        return 2

    if args.html_dir and not os.path.isdir(args.html_dir):
        return bad(f"{args.html_dir} is not a directory")
    targets = collect_targets(args)
    if not targets:
        return bad("give --html-dir, HTML files or URLs")

    pages, issues, inventory = 0, [], []
    for target, root in targets:
        label = os.path.relpath(target, root) if root else target
        try:
            _, html, size_of = read_source(target, root)
        except Exception as e:
            return bad(f"{target}: {e}")
        images = build_images(parse_images(html), size_of)
        pages += 1
        for img in images:
            inventory.append({
                "page": label, "src": img.src, "alt": img.alt, "width": img.width or None, "height": img.height or None,
                "loading": img.loading or None, "fetchpriority": img.fetchpriority or None,
                "size_bytes": img.size, "size": kb(img.size) if img.size is not None else "unknown",
            })
        for severity, index, code, message in audit_page(images):
            issues.append({"severity": severity, "page": label, "src": images[index].src, "code": code, "issue": message})

    site_wide, issues = split_site_wide(issues, pages)
    issues.sort(key=lambda i: i["severity"] != "ERROR")
    everything = issues + site_wide
    errors = sum(1 for i in everything if i["severity"] == "ERROR")
    warns = len(everything) - errors
    unknown = sum(1 for i in inventory if i["size_bytes"] is None)
    summary = {"pages": pages, "images": len(inventory), "errors": errors, "warnings": warns, "unknown_size": unknown, "site_wide": len(site_wide)}

    if args.json:
        print(json.dumps({"summary": summary, "site_wide": site_wide, "issues": issues, "images": inventory}, indent=2))
    else:
        if site_wide:
            print(f"site-wide: same image and finding on {SITE_WIDE_MIN} or more pages, counted once")
            print("| severity | image | issue | pages |")
            print("|---|---|---|---|")
            for w in site_wide:
                print(f"| {w['severity']} | {w['src'].replace('|', '%7C')} | {w['issue']} | {w['pages']} |")
            print()
        print("| severity | page | image | issue |")
        print("|---|---|---|---|")
        for i in issues:
            print(f"| {i['severity']} | {i['page'].replace('|', '%7C')} | {i['src'].replace('|', '%7C') or '(no src)'} | {i['issue']} |")
        print(f"\n{errors} error, {warns} warn across {pages} pages and {len(inventory)} images; {unknown} images with unknown size" + (f"; {len(site_wide)} site-wide" if site_wide else ""))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
