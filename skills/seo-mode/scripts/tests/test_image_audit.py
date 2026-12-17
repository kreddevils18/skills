import functools
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "image_audit.py")
ALT = "A founder at a desk comparing two grocery receipts to see what the impulse buys cost"


def run(*args):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)


def img(src="/img/cover.webp", alt=ALT, width="1200", height="630", **extra):
    attrs = {"src": src, "width": width, "height": height, **extra}
    if alt is not None:
        attrs["alt"] = alt
    return "<img " + " ".join(f'{k}="{v}"' for k, v in attrs.items()) + ">"


def blob(root, rel, kilobytes):
    path = os.path.join(root, rel.lstrip("/"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(b"\0" * int(kilobytes * 1024))


class Audit(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        blob(self.root, "img/cover.webp", 100)
        blob(self.root, "img/second.webp", 50)

    def audit(self, *images, name="post/index.html"):
        path = os.path.join(self.root, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write("<html><body>" + "".join(images) + "</body></html>")
        out = run("--html-dir", self.root, "--json")
        self.assertIn(out.returncode, (0, 1), out.stderr)
        data = json.loads(out.stdout)
        return out.returncode, data, {i["code"] for i in data["issues"]}

    def test_clean_page_exits_zero_with_no_rows(self):
        code, data, codes = self.audit(
            img(fetchpriority="high"),
            img("/img/second.webp", loading="lazy"),
            img("images/../../img/second.webp", loading="lazy", alt=ALT + " again"))
        self.assertEqual((code, codes), (0, set()))
        self.assertEqual(data["summary"]["errors"] + data["summary"]["warnings"], 0)
        table = run("--html-dir", self.root).stdout
        self.assertNotIn("| ERROR |", table)
        self.assertNotIn("| WARN |", table)
        self.assertIn("0 error, 0 warn", table)

    def test_each_error_fires(self):
        blob(self.root, "img/big-cover.webp", 351)
        blob(self.root, "img/big.webp", 221)
        cases = {
            "alt-missing": [img(alt=None)],
            "dimensions-missing": [img(width="")],
            "dimensions-missing ": [img(height="")],
            "fetchpriority-multiple": [img(fetchpriority="high"), img("/img/second.webp", fetchpriority="high")],
            "fetchpriority-not-first": [img(), img("/img/second.webp", fetchpriority="high")],
            "lazy-cover": [img(loading="lazy")],
            "size-cover": [img("/img/big-cover.webp")],
            "size-image": [img(), img("/img/big.webp")],
        }
        for expected, images in cases.items():
            code, _, codes = self.audit(*images)
            self.assertEqual(code, 1, expected)
            self.assertIn(expected.strip(), codes)

    def test_size_limits_are_per_role(self):
        blob(self.root, "img/cover-ok.webp", 340)
        blob(self.root, "img/second-over.webp", 300)
        code, data, codes = self.audit(img("/img/cover-ok.webp"), img("/img/second-over.webp"))
        self.assertEqual(codes, {"size-image"})
        self.assertEqual(code, 1)

    def test_each_warning_fires_and_warnings_alone_exit_zero(self):
        blob(self.root, "img/photo.png", 10)
        blob(self.root, "img/image-1.webp", 10)
        blob(self.root, "img/IMG_1234.webp", 10)
        blob(self.root, "img/screenshot.webp", 10)
        blob(self.root, "img/untitled.webp", 10)
        blob(self.root, "img/DSC_0042.webp", 10)
        cases = {
            "alt-length": [img(alt="short")],
            "alt-length ": [img(alt="x" * 161)],
            "alt-prefix": [img(alt="Image of " + ALT)],
            "format": [img("/img/photo.png")],
            "generic-filename": [img("/img/image-1.webp")],
            "generic-filename  ": [img("/img/IMG_1234.webp")],
            "generic-filename   ": [img("/img/screenshot.webp")],
            "generic-filename    ": [img("/img/untitled.webp")],
            "generic-filename     ": [img("/img/DSC_0042.webp")],
        }
        for expected, images in cases.items():
            code, data, codes = self.audit(*images)
            self.assertEqual(code, 0, expected)
            self.assertIn(expected.strip(), codes)
            self.assertEqual({i["severity"] for i in data["issues"]}, {"WARN"})

    def test_picture_of_prefix_is_flagged(self):
        _, _, codes = self.audit(img(alt="picture of " + ALT))
        self.assertIn("alt-prefix", codes)

    def test_empty_alt_is_decorative_and_fine(self):
        blob(self.root, "img/divider.webp", 5)
        code, _, codes = self.audit(img(), img("/img/divider.webp", alt=""))
        self.assertEqual((code, codes), (0, set()))

    def test_missing_file_is_unknown_never_zero(self):
        code, data, codes = self.audit(img("/img/not-on-disk.webp"))
        self.assertEqual((code, codes), (0, set()))
        image = data["images"][0]
        self.assertIsNone(image["size_bytes"])
        self.assertEqual(image["size"], "unknown")
        self.assertEqual(data["summary"]["unknown_size"], 1)
        self.assertIn("1 images with unknown size", run("--html-dir", self.root).stdout)

    def test_relative_paths_resolve_next_to_the_html(self):
        blob(self.root, "post/local.webp", 400)
        code, _, codes = self.audit(img("local.webp"))
        self.assertEqual((code, codes), (1, {"size-cover"}))

    def test_noscript_fallback_images_are_not_extra_images(self):
        code, data, codes = self.audit(img(loading="eager"), "<noscript>" + img(alt=None) + "</noscript>")
        self.assertEqual((code, len(data["images"])), (0, 1))

    def test_file_arguments_and_table_rows(self):
        path = os.path.join(self.root, "single.html")
        with open(path, "w") as f:
            f.write("<img src='x.webp'>")
        out = run(path)
        self.assertEqual(out.returncode, 1)
        self.assertIn("| ERROR |", out.stdout)
        self.assertIn("missing alt attribute", out.stdout)
        self.assertIn("missing width and height", out.stdout)
        self.assertIn("error", out.stdout.splitlines()[-1])

    def write_pages(self, count, image, name="page-{}.html"):
        for n in range(count):
            with open(os.path.join(self.root, name.format(n)), "w") as f:
                f.write("<html><body>" + img(alt=ALT) + image + "</body></html>")

    def test_a_repeated_image_finding_is_reported_once_with_a_page_count(self):
        self.write_pages(5, img("/img/app-icon.png", width=""))
        data = json.loads(run("--html-dir", self.root, "--json").stdout)
        wide = {(w["src"], w["code"]): w for w in data["site_wide"]}
        self.assertEqual(set(wide), {("/img/app-icon.png", "dimensions-missing"), ("/img/app-icon.png", "format")})
        self.assertEqual({w["pages"] for w in wide.values()}, {5})
        self.assertEqual(wide[("/img/app-icon.png", "dimensions-missing")]["severity"], "ERROR")
        self.assertEqual(data["issues"], [])
        self.assertEqual((data["summary"]["errors"], data["summary"]["warnings"], data["summary"]["site_wide"]), (1, 1, 2))
        out = run("--html-dir", self.root)
        self.assertEqual(out.returncode, 1)
        self.assertEqual(out.stdout.count("/img/app-icon.png"), 2)
        self.assertIn("site-wide", out.stdout)
        self.assertIn("| ERROR | /img/app-icon.png | missing width | 5 |", out.stdout)
        self.assertIn("2 site-wide", out.stdout.splitlines()[-1])

    def test_page_specific_findings_stay_per_page_beside_site_wide_ones(self):
        self.write_pages(4, img("/img/app-icon.png", width=""))
        with open(os.path.join(self.root, "page-0.html"), "w") as f:
            f.write("<html><body>" + img(alt=None) + img("/img/app-icon.png", width="") + "</body></html>")
        data = json.loads(run("--html-dir", self.root, "--json").stdout)
        self.assertEqual([(i["page"], i["code"]) for i in data["issues"]], [("page-0.html", "alt-missing")])
        self.assertEqual(sorted(w["code"] for w in data["site_wide"]), ["dimensions-missing", "format"])

    def test_two_pages_or_one_page_stay_per_page(self):
        self.write_pages(2, img("/img/app-icon.png", width=""))
        data = json.loads(run("--html-dir", self.root, "--json").stdout)
        self.assertEqual(data["site_wide"], [])
        self.assertEqual(len(data["issues"]), 4)
        single = json.loads(run(os.path.join(self.root, "page-0.html"), "--json").stdout)
        self.assertEqual(single["site_wide"], [])
        self.assertEqual(len(single["issues"]), 2)

    def test_same_relative_src_on_different_pages_is_not_site_wide(self):
        self.write_pages(4, img("icon.png", width=""))
        data = json.loads(run("--html-dir", self.root, "--json").stdout)
        self.assertEqual(data["site_wide"], [])
        self.assertEqual(len(data["issues"]), 8)

    def test_bad_input_exits_two(self):
        for args in ([], ["--html-dir", os.path.join(self.root, "nope")], [os.path.join(self.root, "nope.html")], ["http://127.0.0.1:1/x"]):
            self.assertEqual(run(*args).returncode, 2, args)
        empty = tempfile.mkdtemp()
        self.assertEqual(run("--html-dir", empty).returncode, 2)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


class Remote(unittest.TestCase):
    def test_url_sizes_come_from_a_head_request(self):
        root = tempfile.mkdtemp()
        blob(root, "cover.webp", 400)
        blob(root, "small.webp", 10)
        html = "<html><body>" + img("/cover.webp") + img("/small.webp") + img("/gone.webp") + "</body></html>"
        with open(os.path.join(root, "page.html"), "w") as f:
            f.write(html)
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=root))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        url = f"http://127.0.0.1:{server.server_address[1]}/page.html"
        out = run(url, "--json")
        self.assertEqual(out.returncode, 1, out.stderr)
        data = json.loads(out.stdout)
        sizes = [i["size_bytes"] for i in data["images"]]
        self.assertEqual(sizes, [400 * 1024, 10 * 1024, None])
        self.assertEqual([i["code"] for i in data["issues"]], ["size-cover"])


if __name__ == "__main__":
    unittest.main()
