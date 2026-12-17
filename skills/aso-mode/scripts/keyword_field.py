#!/usr/bin/env python3
import argparse
import json
import re
import sys

STOP = {"a", "an", "and", "the", "of", "for", "with", "to", "in", "on", "app", "apps"}


def words(text):
    return re.findall(r"\w+", text.lower())


def related_forms(word):
    forms = [word + "s", word + "es"]
    if word.endswith("es"):
        forms.append(word[:-2])
    if word.endswith("s"):
        forms.append(word[:-1])
    return forms


def pack(lines, name, subtitle, limit):
    blocked = set(words(name)) | set(words(subtitle))
    kept = []
    dropped = []
    seen = set()

    def drop(word, reason):
        if (word, reason) not in seen:
            seen.add((word, reason))
            dropped.append({"word": word, "reason": reason})

    for line in lines:
        for word in words(line):
            if word in blocked:
                drop(word, "in name/subtitle")
            elif word in STOP:
                drop(word, "stopword")
            elif len(word) <= 2:
                drop(word, "two characters or fewer")
            elif word in kept:
                drop(word, "duplicate")
            elif any(f in kept for f in related_forms(word)):
                drop(word, "plural of a kept word")
            elif any(f in blocked for f in related_forms(word)):
                drop(word, "plural of a name/subtitle word")
            elif len(",".join(kept + [word]).encode("utf-8")) <= limit:
                kept.append(word)
            else:
                drop(word, "no room")
    return kept, dropped


def read_terms(text):
    return [
        line.strip() for line in text.splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]


def main() -> int:
    p = argparse.ArgumentParser(description="Pack candidate keywords into the App Store keyword field.")
    p.add_argument("file", nargs="?", help="one candidate per line, highest priority first (default stdin)")
    p.add_argument("--name", required=True, help="app name")
    p.add_argument("--subtitle", default="", help="app subtitle")
    p.add_argument("--limit", type=int, default=100, help="keyword field limit in UTF-8 bytes")
    p.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = p.parse_args()

    if args.limit < 1:
        print("keyword_field: bad input: --limit must be at least 1", file=sys.stderr)
        return 2
    try:
        text = open(args.file).read() if args.file else sys.stdin.read()
    except OSError as e:
        print(f"keyword_field: bad input: {e}", file=sys.stderr)
        return 2

    kept, dropped = pack(read_terms(text), args.name, args.subtitle, args.limit)
    field = ",".join(kept)
    size = len(field.encode("utf-8"))

    if args.json:
        print(json.dumps({
            "field": field,
            "length": size,
            "limit": args.limit,
            "unit": "bytes",
            "kept": kept,
            "dropped": dropped,
        }, indent=2, ensure_ascii=False))
        return 0

    print(f"field: {field}")
    print(f"length: {size}/{args.limit} bytes")
    if dropped:
        print("\n| word | reason |")
        print("|---|---|")
        for d in dropped:
            print(f"| {d['word']} | {d['reason']} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
