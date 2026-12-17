#!/usr/bin/env python3
import argparse
import json
import os
import struct
import sys

MB8 = 8 * 1024 * 1024
IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
SOF_MARKERS = {m for m in range(0xC0, 0xD0) if m not in (0xC4, 0xC8, 0xCC)}

APP_STORE_SIZES = {
    "iphone-6.9": [(1260, 2736), (1290, 2796), (1320, 2868)],
    "iphone-6.5": [(1242, 2688), (1284, 2778)],
    "iphone-6.1": [(1179, 2556), (1206, 2622)],
    "ipad-13": [(2064, 2752), (2048, 2732)],
}
PLAY_DEVICES = ("phone", "tablet-7", "tablet-10", "feature-graphic")
DEVICES = {"app_store": tuple(APP_STORE_SIZES), "google_play": PLAY_DEVICES}
ALL_DEVICES = tuple(APP_STORE_SIZES) + PLAY_DEVICES

SET = "(set)"


def read_png(f):
    if f.read(8) != PNG_SIGNATURE:
        raise ValueError("not a PNG")
    width = height = None
    alpha = False
    first = True
    while True:
        header = f.read(8)
        if len(header) < 8:
            break
        length, kind = struct.unpack(">I4s", header)
        if first and kind != b"IHDR":
            raise ValueError("PNG does not start with IHDR")
        first = False
        if kind == b"IHDR":
            if length < 13:
                raise ValueError("short IHDR")
            data = f.read(13)
            if len(data) < 13:
                raise ValueError("short IHDR")
            width, height, _, color_type = struct.unpack(">IIBB", data[:10])
            alpha = alpha or color_type in (4, 6)
            f.seek(length - 13 + 4, 1)
        elif kind == b"tRNS":
            alpha = True
            break
        elif kind in (b"IDAT", b"IEND"):
            break
        else:
            f.seek(length + 4, 1)
    if not width or not height:
        raise ValueError("PNG has no usable IHDR")
    return width, height, alpha


def read_jpeg(f):
    if f.read(2) != b"\xff\xd8":
        raise ValueError("not a JPEG")
    while True:
        byte = f.read(1)
        if not byte:
            raise ValueError("JPEG has no frame header")
        if byte != b"\xff":
            continue
        marker = f.read(1)
        while marker == b"\xff":
            marker = f.read(1)
        if not marker:
            raise ValueError("JPEG has no frame header")
        value = marker[0]
        if value in (0x00, 0x01) or 0xD0 <= value <= 0xD8:
            continue
        if value == 0xD9:
            raise ValueError("JPEG has no frame header")
        raw = f.read(2)
        if len(raw) < 2:
            raise ValueError("JPEG has no frame header")
        (length,) = struct.unpack(">H", raw)
        if value in SOF_MARKERS:
            data = f.read(5)
            if len(data) < 5:
                raise ValueError("short JPEG frame header")
            _, height, width = struct.unpack(">BHH", data)
            if not width or not height:
                raise ValueError("JPEG has no usable frame header")
            return width, height, False
        f.seek(max(length - 2, 0), 1)


def read_image(path):
    with open(path, "rb") as f:
        head = f.read(8)
        f.seek(0)
        if head == PNG_SIGNATURE:
            return read_png(f)
        if head[:2] == b"\xff\xd8":
            return read_jpeg(f)
    raise ValueError("unknown image format, expected PNG or JPEG")


def gather(paths):
    files = []
    for path in paths:
        if os.path.isdir(path):
            names = sorted(n for n in os.listdir(path) if n.lower().endswith(IMAGE_EXTENSIONS) and os.path.isfile(os.path.join(path, n)))
            files.extend(os.path.join(path, n) for n in names)
        elif os.path.isfile(path):
            files.append(path)
        else:
            raise FileNotFoundError(path)
    return files


def check(store, device, files):
    rows = []
    infos = []

    def add(severity, file, width, height, message):
        rows.append({"severity": severity, "file": file, "width": width, "height": height, "message": message})

    for path in files:
        entry = {"path": path, "width": None, "height": None, "alpha": False, "bytes": os.path.getsize(path), "issues": []}
        try:
            entry["width"], entry["height"], entry["alpha"] = read_image(path)
        except (ValueError, OSError, struct.error) as e:
            entry["issues"].append(("error", str(e)))
        infos.append(entry)

    count = len(files)
    if store == "app_store":
        if not 1 <= count <= 10:
            add("error", SET, None, None, f"{count} files, App Store allows 1 to 10 screenshots per device size")
        sizes = APP_STORE_SIZES[device]
        accepted = set(sizes) | {(h, w) for w, h in sizes}
        accepted_text = ", ".join(f"{w}x{h}" for w, h in sizes)
        for e in infos:
            if e["width"] and (e["width"], e["height"]) not in accepted:
                e["issues"].append(("error", f"size not accepted for {device}, use {accepted_text} (or landscape swaps)"))
            if e["alpha"]:
                e["issues"].append(("error", "screenshot has an alpha channel or transparency, the App Store needs none"))
        orientations = {("portrait" if e["height"] > e["width"] else "landscape") for e in infos if e["width"] and e["width"] != e["height"]}
        if len(orientations) > 1:
            add("warn", SET, None, None, "mixed portrait and landscape screenshots in one set")
    elif device == "feature-graphic":
        if count != 1:
            add("error", SET, None, None, f"{count} files, the feature graphic is exactly one image")
        for e in infos:
            if e["width"] and (e["width"], e["height"]) != (1024, 500):
                e["issues"].append(("error", "feature graphic must be exactly 1024x500"))
            if e["alpha"]:
                e["issues"].append(("error", "feature graphic must have no alpha channel"))
            if e["bytes"] > MB8:
                e["issues"].append(("error", f"file is {e['bytes'] / 1048576:.1f} MB, over 8 MB; confirm the cap in Play Console"))
    else:
        low, high = (2, 8) if device == "phone" else (0, 8)
        if not low <= count <= high:
            add("error", SET, None, None, f"{count} files, Google Play {device} screenshots need {low} to {high}")
        for e in infos:
            if e["width"]:
                w, h = e["width"], e["height"]
                short, long_ = min(w, h), max(w, h)
                top = 3840 if device == "phone" else 7680
                if short < 320 or long_ > top:
                    e["issues"].append(("error", f"each side must be 320 to {top} pixels"))
                if device != "phone" and 320 <= short < 1080:
                    e["issues"].append(("warn", "a side is under 1080 pixels, the recommended tablet minimum; confirm in Play Console"))
                if long_ > 2.3 * short:
                    e["issues"].append(("error", f"long side is {long_ / short:.2f} times the short side, limit 2.3"))
            if e["alpha"]:
                e["issues"].append(("error", "screenshot has an alpha channel, Google Play needs 24-bit PNG or JPEG without alpha"))
            if e["bytes"] > MB8:
                e["issues"].append(("error", f"file is {e['bytes'] / 1048576:.1f} MB, limit 8 MB"))

    for e in infos:
        if not e["issues"]:
            add("ok", e["path"], e["width"], e["height"], "ok")
        for severity, message in e["issues"]:
            add(severity, e["path"], e["width"], e["height"], message)

    rank = {"error": 0, "warn": 1, "ok": 2}
    rows.sort(key=lambda r: (rank[r["severity"]], r["file"] != SET))
    return rows


def main():
    p = argparse.ArgumentParser(description="Check store screenshot sizes, counts, alpha and weight for App Store and Google Play.")
    p.add_argument("--store", required=True, choices=sorted(DEVICES))
    p.add_argument("--device", required=True, choices=ALL_DEVICES)
    p.add_argument("--json", action="store_true", help="print JSON instead of a markdown table")
    p.add_argument("paths", nargs="+", metavar="PATH", help="image files or directories of .png/.jpg/.jpeg files")
    args = p.parse_args()

    if args.device not in DEVICES[args.store]:
        print(f"screenshots: bad input: device {args.device} is not a {args.store} device, use one of {', '.join(DEVICES[args.store])}", file=sys.stderr)
        return 2
    try:
        files = gather(args.paths)
    except FileNotFoundError as e:
        print(f"screenshots: bad input: {e} does not exist", file=sys.stderr)
        return 2

    rows = check(args.store, args.device, files)
    errors = sum(1 for r in rows if r["severity"] == "error")
    warns = sum(1 for r in rows if r["severity"] == "warn")
    summary = {"files": len(files), "errors": errors, "warnings": warns}

    if args.json:
        print(json.dumps({"store": args.store, "device": args.device, "summary": summary, "results": rows}, indent=2))
    else:
        print("| severity | file | width x height | message |")
        print("|---|---|---|---|")
        for r in rows:
            dims = f"{r['width']}x{r['height']}" if r["width"] else "-"
            print(f"| {r['severity']} | {r['file'].replace('|', '%7C')} | {dims} | {r['message']} |")
        print(f"\n{len(files)} files, {errors} error(s), {warns} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
