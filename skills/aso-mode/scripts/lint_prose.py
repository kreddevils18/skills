#!/usr/bin/env python3
import argparse
import re
import sys

RULES = [
    ("dash", r"[—–]|\s--\s", "use a period, comma, colon or parentheses"),
    ("opener", r"\b(in today's (fast-paced|digital|ever-changing)|in the (ever-evolving|fast-paced) world|when it comes to)\b", "start with the answer"),
    ("puffery", r"\b(plays? a (crucial|vital|pivotal|key) role|is a testament to|stands as a|rich tapestry|game[- ]changer|cutting-edge|seamless(ly)?|robust|leverag(e|es|ing)|unlock(s|ing)? the power|delve|elevate|empower|navigate the)\b", "say what it does, with a number"),
    ("vague-source", r"\b(experts (say|agree|believe)|studies (show|suggest)|many (people|users|teams) (find|say|believe)|it is widely (known|believed))\b", "name the source or drop the claim"),
    ("contrast", r"\b(not (just|only) [^.]{1,40}, but( also)?|it'?s not [^.]{1,40}, it'?s)\b", "state the claim directly"),
    ("closer", r"^(in conclusion|in summary|to sum up|overall|ultimately)[,:]", "end when the content ends"),
    ("chat", r"\b(i hope this helps|certainly!|great question|feel free to|let me know if)\b", "delete chat leftovers"),
    ("hedge", r"\b(it is important to note that|it'?s worth noting that|needless to say)\b", "delete the hedge"),
    ("vi-puffery", r"(đóng vai trò (then chốt|quan trọng)|minh chứng cho|khẳng định vị thế|mang tính đột phá|trong bối cảnh)", "nói nó làm gì, kèm con số"),
    ("vi-contrast", r"(không chỉ[^.]{1,40}mà còn|không phải là[^.]{1,40}mà là)", "nói thẳng ý chính"),
    ("vi-closer", r"^(tóm lại|nhìn chung|nói tóm lại)[,:]?", "dừng khi hết nội dung"),
    ("vi-chat", r"(hy vọng bài viết này hữu ích|đừng ngần ngại|chắc chắn rồi)", "xóa câu thừa"),
    ("vi-vague-source", r"(các chuyên gia cho rằng|nhiều người nhận định)", "nêu nguồn hoặc bỏ"),
]
COMPILED = [(name, re.compile(rx, re.IGNORECASE | re.MULTILINE), hint) for name, rx, hint in RULES]
CODE_FENCE = re.compile(r"^(```|~~~)")


def lint(name: str, text: str) -> list[str]:
    hits, in_code = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if CODE_FENCE.match(line.strip()):
            in_code = not in_code
            continue
        if in_code or line.lstrip().startswith(("import ", "export ", "<!--")):
            continue
        for rule, rx, hint in COMPILED:
            m = rx.search(line)
            if m:
                hits.append(f"{name}:{n}: [{rule}] {m.group(0).strip()} -> {hint}")
    return hits


def main() -> int:
    p = argparse.ArgumentParser(description="Lint store copy and other reader-facing prose (EN and VI) for filler, puffery and other machine-writing tells.")
    p.add_argument("files", nargs="*", help="markdown, MDX or text files (default stdin)")
    args = p.parse_args()
    hits = []
    if args.files:
        for f in args.files:
            hits += lint(f, open(f, encoding="utf-8").read())
    else:
        hits += lint("stdin", sys.stdin.read())
    print("\n".join(hits + [f"{len(hits)} hit(s)"]))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
