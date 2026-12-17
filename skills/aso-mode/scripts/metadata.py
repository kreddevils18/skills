#!/usr/bin/env python3
import argparse
import json
import re
import sys
from collections import Counter

LIMITS = {
    "app_store": {
        "name": 30,
        "subtitle": 30,
        "keywords": 100,
        "promotional_text": 170,
        "description": 4000,
        "whats_new": 4000,
    },
    "google_play": {
        "title": 30,
        "short_description": 80,
        "full_description": 4000,
    },
}

STOP = {
    "a", "an", "and", "the", "of", "for", "with", "to", "in", "on", "app", "apps",
    "is", "are", "was", "be", "it", "its", "this", "that", "these", "those",
    "you", "your", "we", "our", "i", "or", "as", "at", "by", "from", "but",
    "not", "no", "can", "will", "if", "so", "do", "does", "have", "has", "had",
    "my", "me", "they", "their", "there", "then", "than", "too", "very", "just",
    "also", "all", "any", "more", "most", "other", "such", "into", "out", "up",
    "about", "over", "which", "who", "what", "when", "where", "how",
}

GENERIC_KEYWORDS = {"app", "apps", "game", "games"}
HABIT_KEYWORDS = {"iphone", "ipad", "free"}

EMOJI_RANGES = ((0x1F300, 0x1FAFF), (0x2600, 0x27BF), (0x1F000, 0x1F2FF))

APP_STORE_PRICE = [
    ("free", re.compile(r"\bfree\b", re.I | re.U)),
    ("sale", re.compile(r"\bsale\b", re.I | re.U)),
    ("discount", re.compile(r"\bdiscount\b", re.I | re.U)),
    ("% off", re.compile(r"%\s*off\b", re.I | re.U)),
    ("$", re.compile(r"\$")),
    ("€", re.compile(r"€")),
    ("£", re.compile(r"£")),
]

APP_STORE_CLAIM = [
    ("best", re.compile(r"\bbest\b", re.I | re.U)),
    ("#1", re.compile(r"#\s*1(?!\d)")),
]

PLAY_POLICY = [
    ("#1", re.compile(r"#\s*1(?!\d)")),
    ("number one", re.compile(r"\bnumber\s+one\b", re.I | re.U)),
    ("app of the year", re.compile(r"\bapp\s+of\s+the\s+year\b", re.I | re.U)),
    ("best of play", re.compile(r"\bbest\s+of\s+play\b", re.I | re.U)),
    ("popular", re.compile(r"\bpopular\b", re.I | re.U)),
    ("editor's choice", re.compile(r"\beditor['’]?s\s+choice\b", re.I | re.U)),
    ("new", re.compile(r"\bnew\b", re.I | re.U)),
    ("% off", re.compile(r"%\s*off\b", re.I | re.U)),
    ("cash back", re.compile(r"\bcash\s*back\b", re.I | re.U)),
    ("free for a limited time", re.compile(r"\bfree\s+for\s+(a\s+)?limited\s+time\b", re.I | re.U)),
]

PLAY_GUIDANCE = [
    ("best", re.compile(r"\bbest\b", re.I | re.U)),
    ("top", re.compile(r"\btop\b", re.I | re.U)),
    ("free", re.compile(r"\bfree\b", re.I | re.U)),
    ("sale", re.compile(r"\bsale\b", re.I | re.U)),
    ("discount", re.compile(r"\bdiscount\b", re.I | re.U)),
    ("million downloads", re.compile(r"\bmillion\s+downloads\b", re.I | re.U)),
]


def words(text):
    return re.findall(r"\w+", text.lower())


def contains_sequence(tokens, phrase):
    n = len(phrase)
    if n == 0:
        return False
    return any(tokens[i:i + n] == phrase for i in range(len(tokens) - n + 1))


def has_emoji(text):
    return any(lo <= ord(c) <= hi for c in text for lo, hi in EMOJI_RANGES)


def related_forms(word):
    forms = [word + "s", word + "es"]
    if word.endswith("es"):
        forms.append(word[:-2])
    if word.endswith("s"):
        forms.append(word[:-1])
    return forms


def unique(items):
    seen = set()
    out = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


class Report:
    def __init__(self):
        self.issues = []

    def add(self, severity, locale, field, message):
        self.issues.append({"severity": severity, "locale": locale, "field": field, "message": message})

    def count(self, severity):
        return sum(1 for i in self.issues if i["severity"] == severity)


def validate(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    store = data.get("store")
    if store not in LIMITS:
        raise ValueError(f"store must be one of {sorted(LIMITS)}, got {store!r}")
    for key in ("brand_terms", "competitors"):
        value = data.get(key, [])
        if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
            raise ValueError(f"{key} must be a list of strings")
    locales = data.get("locales")
    if not isinstance(locales, dict) or not locales:
        raise ValueError("locales must be a non-empty object")
    for locale, fields in locales.items():
        if not isinstance(fields, dict):
            raise ValueError(f"locale {locale}: fields must be an object")
        for name, value in fields.items():
            if name not in LIMITS[store]:
                raise ValueError(f"locale {locale}: unknown field {name!r} for {store}")
            if not isinstance(value, str):
                raise ValueError(f"locale {locale}: field {name} must be a string")
    return store


def check_limits(store, locale, fields, report):
    for field, limit in LIMITS[store].items():
        text = fields.get(field)
        if not text:
            continue
        if store == "app_store" and field == "keywords":
            size = len(text.encode("utf-8"))
            if size > limit:
                report.add("error", locale, field, f"{size} bytes, limit {limit}")
        elif len(text) > limit:
            report.add("error", locale, field, f"{len(text)} characters, limit {limit}")


def check_competitors(locale, fields, competitors, report):
    for field, text in fields.items():
        tokens = words(text)
        for competitor in competitors:
            if contains_sequence(tokens, words(competitor)):
                report.add("error", locale, field, f'competitor name "{competitor}" appears')


def check_app_store(locale, fields, report):
    name = fields.get("name", "")
    subtitle = fields.get("subtitle", "")
    keywords = fields.get("keywords", "")
    name_words = set(words(name))
    subtitle_words = set(words(subtitle))

    for field in ("name", "subtitle"):
        text = fields.get(field, "")
        for label, pattern in APP_STORE_PRICE:
            if pattern.search(text):
                report.add("warn", locale, field, f'"{label}" is a price or promo term (App Review 2.3.7)')
        for label, pattern in APP_STORE_CLAIM:
            if pattern.search(text):
                report.add("warn", locale, field, f'"{label}" is a ranking claim (App Review 2.3.7 bars unverifiable claims)')

    for word in unique(words(subtitle)):
        if word in name_words and word not in STOP:
            report.add("warn", locale, "subtitle", f'"{word}" repeats a word from the name (one-word-one-slot)')

    if not keywords:
        return

    if re.search(r"\s,|,\s", keywords):
        report.add("warn", locale, "keywords", "a space next to a comma wastes characters")

    terms = keywords.split(",")
    empty = sum(1 for t in terms if not t.strip())
    if empty:
        report.add("warn", locale, "keywords", f"{empty} empty term(s) between commas")

    seen = set()
    reported = set()
    for term in terms:
        key = " ".join(words(term))
        if not key:
            continue
        if key in seen and key not in reported:
            report.add("warn", locale, "keywords", f'duplicate term "{key}"')
            reported.add(key)
        seen.add(key)

    for term in terms:
        stripped = term.strip()
        if stripped and len(stripped) <= 2:
            report.add("warn", locale, "keywords", f'"{stripped}" is two characters or fewer; Apple wants longer keywords')

    keyword_words = unique(w for term in terms for w in words(term))
    pool = set(keyword_words) | name_words | subtitle_words
    pairs = set()
    for word in keyword_words:
        for other in related_forms(word):
            key = frozenset((word, other))
            if other in pool and key not in pairs:
                pairs.add(key)
                report.add("warn", locale, "keywords", f'"{word}" and "{other}" are singular and plural forms; avoid plurals of words already included')
    for word in keyword_words:
        if word in name_words:
            report.add("warn", locale, "keywords", f'"{word}" is already in the name (one-word-one-slot)')
        elif word in subtitle_words:
            report.add("warn", locale, "keywords", f'"{word}" is already in the subtitle (one-word-one-slot)')
        if word in GENERIC_KEYWORDS:
            report.add("warn", locale, "keywords", f'"{word}" wastes characters in the keyword field (Apple: avoid generic terms)')
        elif word in HABIT_KEYWORDS:
            report.add("warn", locale, "keywords", f'"{word}" wastes characters in the keyword field (common practice, not an Apple rule)')


def check_play(locale, fields, brand_tokens, max_repeats, report):
    for field in ("title", "short_description"):
        text = fields.get(field, "")
        if not text:
            continue
        severity = "error" if field == "title" else "warn"
        if has_emoji(text):
            report.add(severity, locale, field, "emoji in the text (Play metadata policy)")
        for word in unique(re.findall(r"\w+", text)):
            if len(word) >= 2 and word.isalpha() and word == word.upper() and word != word.lower():
                if word.lower() not in brand_tokens:
                    report.add(severity, locale, field, f'"{word}" is in ALL CAPS (Play metadata policy)')
        for label, pattern in PLAY_POLICY:
            if pattern.search(text):
                report.add(severity, locale, field, f'"{label}" is a ranking or promo term (Play metadata policy)')
        for label, pattern in PLAY_GUIDANCE:
            if pattern.search(text):
                report.add("warn", locale, field, f'"{label}" is a word Google advises against (Play store listing guidance, not policy)')

    description = fields.get("full_description", "")
    if description:
        counts = Counter(
            w for w in words(description)
            if w not in STOP and len(w) > 1 and not w.isdigit()
        )
        for word, n in counts.most_common():
            if n > max_repeats:
                report.add("warn", locale, "full_description", f'"{word}" appears {n} times, over {max_repeats} (keyword stuffing)')


def run_checks(data, store, max_repeats):
    report = Report()
    competitors = [c for c in data.get("competitors", []) if c.strip()]
    brand_tokens = {w for b in data.get("brand_terms", []) for w in words(b)}
    for locale, fields in data["locales"].items():
        check_limits(store, locale, fields, report)
        check_competitors(locale, fields, competitors, report)
        if store == "app_store":
            check_app_store(locale, fields, report)
        else:
            check_play(locale, fields, brand_tokens, max_repeats, report)
    return report


def cell(text):
    return str(text).replace("|", "\\|")


def main() -> int:
    p = argparse.ArgumentParser(description="Check a store listing against field limits and metadata rules.")
    p.add_argument("file", nargs="?", help="listing JSON (default stdin)")
    p.add_argument("--json", action="store_true", help="print JSON instead of a markdown table")
    p.add_argument("--strict", action="store_true", help="exit 1 on warnings too")
    p.add_argument("--max-repeats", type=int, default=5, help="Play full description: most times a word may repeat")
    args = p.parse_args()

    try:
        raw = open(args.file).read() if args.file else sys.stdin.read()
        data = json.loads(raw)
        store = validate(data)
    except (OSError, ValueError) as e:
        print(f"metadata: bad input: {e}", file=sys.stderr)
        return 2

    report = run_checks(data, store, args.max_repeats)
    errors = report.count("error")
    warnings = report.count("warn")

    if args.json:
        print(json.dumps({"errors": errors, "warnings": warnings, "issues": report.issues}, indent=2, ensure_ascii=False))
    else:
        print("| severity | locale | field | message |")
        print("|---|---|---|---|")
        for i in report.issues:
            print(f"| {i['severity']} | {cell(i['locale'])} | {i['field']} | {cell(i['message'])} |")
        print(f"\n{errors} error(s), {warnings} warning(s)")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
