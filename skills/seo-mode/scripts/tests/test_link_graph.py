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
SCRIPT = os.path.join(os.path.dirname(HERE), "link_graph.py")
SITE = "https://example.com"


def run(*args):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)


def page(body, wrap="main"):
    inner = f"<{wrap}>{body}</{wrap}>" if wrap else body
    return f"<!doctype html><html><head><title>t</title></head><body>{inner}</body></html>"


def write(root, route, html):
    path = os.path.join(root, route.strip("/"), "index.html") if route != "/" else os.path.join(root, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(html)


def anchors(*paths):
    return "".join(f'<a href="{p}">link</a>' for p in paths)


def graph(root, *flags):
    out = run("--html-dir", root, "--site", SITE, "--json", *flags)
    assert out.returncode == 0, out.stderr
    data = json.loads(out.stdout)
    return data, {r["page"]: r for r in data["pages"]}


class HtmlDir(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()

    def test_nav_header_footer_aside_and_role_links_are_chrome(self):
        write(self.root, "/", page(anchors("/a"), wrap=None))
        write(self.root, "/a", page(
            '<nav>' + anchors("/target") + '</nav><header>' + anchors("/target") + '</header>'
            '<footer>' + anchors("/target") + '</footer><aside>' + anchors("/target") + '</aside>'
            '<div role="navigation">' + anchors("/target") + '</div><main><p>text</p></main>',
            wrap=None))
        write(self.root, "/target", page("x"))
        _, rows = graph(self.root)
        self.assertEqual(rows["/target"]["contextual_inbound"], 0)
        self.assertEqual(rows["/target"]["chrome_inbound"], 5)
        self.assertEqual(rows["/target"]["band"], "NAV-ONLY")

    def test_main_wins_over_body_and_body_is_the_fallback(self):
        write(self.root, "/", page(anchors("/outside"), wrap=None))
        write(self.root, "/with-main", page(anchors("/outside") + "<main>" + anchors("/inside") + "</main>", wrap=None))
        write(self.root, "/no-main", page(anchors("/fallback") + "<footer>" + anchors("/skipped") + "</footer>", wrap=None))
        for route in ("/inside", "/outside", "/fallback", "/skipped"):
            write(self.root, route, page("x"))
        _, rows = graph(self.root)
        self.assertEqual(rows["/inside"]["contextual_inbound"], 1)
        self.assertEqual(rows["/outside"]["contextual_inbound"], 1)
        self.assertEqual(rows["/fallback"]["contextual_inbound"], 1)
        self.assertEqual(rows["/skipped"]["contextual_inbound"], 0)

    def test_links_are_normalised_and_self_and_foreign_links_ignored(self):
        write(self.root, "/", page(anchors("/a")))
        write(self.root, "/a", page(anchors(
            "/target/?utm=1#part", "https://example.com/target", "https://other.com/target",
            "mailto:me@example.com", "tel:+1555", "#", "#top", "/a", "/a/#x", "../a/../target/")))
        write(self.root, "/target", page("x"))
        _, rows = graph(self.root)
        self.assertEqual(rows["/target"]["contextual_inbound"], 3)
        self.assertEqual(rows["/target"]["linking_pages"], 1)
        self.assertEqual(rows["/a"]["contextual_inbound"], 1)

    def test_file_names_map_to_routes(self):
        write(self.root, "/", page(anchors("/blog/post", "/about", "/")))
        write(self.root, "/blog/post", page("x"))
        with open(os.path.join(self.root, "about.html"), "w") as f:
            f.write(page("x"))
        _, rows = graph(self.root)
        self.assertEqual(set(rows), {"/", "/blog/post", "/about"})

    def test_bands_split_at_three(self):
        write(self.root, "/", page(anchors(*[f"/p{i}" for i in range(10)])))
        for i in range(10):
            targets = ["/popular"] + (["/mid"] if i < 3 else []) + (["/lone"] if i < 1 else []) + (["/pair"] if i < 2 else [])
            write(self.root, f"/p{i}", page(anchors(*targets)))
        for route in ("/popular", "/mid", "/lone", "/pair"):
            write(self.root, route, page("x"))
        _, rows = graph(self.root)
        self.assertEqual((rows["/popular"]["contextual_inbound"], rows["/popular"]["band"]), (10, "OK"))
        self.assertEqual((rows["/mid"]["contextual_inbound"], rows["/mid"]["band"]), (3, "OK"))
        self.assertEqual((rows["/pair"]["contextual_inbound"], rows["/pair"]["band"]), (2, "UNDERLINKED"))
        self.assertEqual((rows["/lone"]["contextual_inbound"], rows["/lone"]["band"]), (1, "UNDERLINKED"))

    def test_nav_only_page_is_not_an_orphan_and_a_true_orphan_is(self):
        write(self.root, "/", page("<nav>" + anchors("/nav-only") + "</nav><main><p>hi</p></main>", wrap=None))
        write(self.root, "/nav-only", page("x"))
        write(self.root, "/lost", page("x"))
        data, rows = graph(self.root)
        self.assertEqual((rows["/nav-only"]["contextual_inbound"], rows["/nav-only"]["chrome_inbound"]), (0, 1))
        self.assertEqual(rows["/nav-only"]["band"], "NAV-ONLY")
        self.assertEqual((rows["/lost"]["contextual_inbound"], rows["/lost"]["chrome_inbound"]), (0, 0))
        self.assertEqual(rows["/lost"]["band"], "ORPHAN")
        self.assertEqual((data["summary"]["NAV-ONLY"], data["summary"]["ORPHAN"]), (1, 2))
        table = run("--html-dir", self.root, "--site", SITE).stdout
        self.assertIn("| NAV-ONLY |", table)
        self.assertIn("1 nav-only", table.splitlines()[-1])

    def test_exactly_three_contextual_links_is_ok_and_two_is_underlinked(self):
        write(self.root, "/", page(anchors("/three", "/two", "/a")))
        write(self.root, "/a", page(anchors("/three", "/two")))
        write(self.root, "/b", page(anchors("/three")))
        write(self.root, "/three", page("x"))
        write(self.root, "/two", page("x"))
        _, rows = graph(self.root)
        self.assertEqual((rows["/three"]["contextual_inbound"], rows["/three"]["band"]), (3, "OK"))
        self.assertEqual((rows["/two"]["contextual_inbound"], rows["/two"]["band"]), (2, "UNDERLINKED"))

    def test_anchor_length_is_reported_outside_three_to_seven_words(self):
        write(self.root, "/", page(
            '<a href="/t">pricing</a>'
            '<a href="/t">two words</a>'
            '<a href="/t">exactly three words</a>'
            '<a href="/t">one two three four five six seven</a>'
            '<a href="/t">one two three four five six seven eight</a>'
            '<a href="/t"><img src="x.png" alt="a b c d e"></a>'
            '<a href="/t">  spaced   <b>out</b>\n anchor   text </a>'))
        write(self.root, "/t", page("x"))
        data, rows = graph(self.root)
        found = {(a["source"], a["target"], a["text"], a["issue"]) for a in data["anchors"]}
        self.assertEqual(found, {
            ("/", "/t", "pricing", "short"),
            ("/", "/t", "two words", "short"),
            ("/", "/t", "one two three four five six seven eight", "long"),
        })
        self.assertEqual(rows["/t"]["band"], "OK")
        self.assertEqual(data["summary"]["anchor_warnings"], 3)
        table = run("--html-dir", self.root, "--site", SITE).stdout
        self.assertIn("| / | /t | pricing | 1 |", table)
        self.assertIn("3 anchor warning(s)", table.splitlines()[-1])
        self.assertIn("anchors (warnings", table)

    def test_anchor_bounds_are_flags_and_chrome_anchors_are_ignored(self):
        write(self.root, "/", page("<nav>" + '<a href="/t">x</a>' + "</nav>" + '<a href="/t">two words</a>', wrap=None))
        write(self.root, "/t", page("x"))
        data, _ = graph(self.root, "--anchor-min", "2", "--anchor-max", "2")
        self.assertEqual(data["anchors"], [])
        data, _ = graph(self.root, "--anchor-min", "3", "--anchor-max", "7")
        self.assertEqual([a["text"] for a in data["anchors"]], ["two words"])
        clean = run("--html-dir", self.root, "--site", SITE, "--anchor-min", "2", "--anchor-max", "2").stdout
        self.assertNotIn("anchors (warnings", clean)

    def test_repeat_links_count_each_link_but_one_linking_page(self):
        write(self.root, "/", page(anchors("/a")))
        write(self.root, "/a", page(anchors("/t", "/t", "/t")))
        write(self.root, "/t", page("x"))
        _, rows = graph(self.root)
        self.assertEqual((rows["/t"]["contextual_inbound"], rows["/t"]["linking_pages"]), (3, 1))

    def test_depth_over_three_and_unreachable_are_flagged(self):
        write(self.root, "/", page(anchors("/d1")))
        write(self.root, "/d1", page(anchors("/d2")))
        write(self.root, "/d2", page(anchors("/d3")))
        write(self.root, "/d3", page(anchors("/d4")))
        write(self.root, "/d4", page("x"))
        write(self.root, "/island", page("x"))
        data, rows = graph(self.root)
        self.assertEqual(rows["/d3"]["depth"], 3)
        self.assertEqual(rows["/d3"]["flags"], [])
        self.assertEqual(rows["/d4"]["depth"], 4)
        self.assertEqual(rows["/d4"]["flags"], ["deep (4)"])
        self.assertEqual(rows["/island"]["flags"], ["unreachable"])
        self.assertEqual((data["summary"]["deep"], data["summary"]["unreachable"]), (1, 1))

    def test_depth_follows_chrome_links_too(self):
        write(self.root, "/", page("<nav>" + anchors("/shallow") + "</nav>", wrap=None))
        write(self.root, "/shallow", page("x"))
        _, rows = graph(self.root)
        self.assertEqual(rows["/shallow"]["depth"], 1)

    def test_money_pages_come_first_in_either_output(self):
        write(self.root, "/", page(anchors("/blog/a", "/pricing", "/use-cases/x")))
        for route in ("/blog/a", "/pricing", "/use-cases/x"):
            write(self.root, route, page("x"))
        data, _ = graph(self.root, "--money", "^/pricing", "--money", "^/use-cases/")
        self.assertEqual([r["page"] for r in data["pages"][:2]], ["/pricing", "/use-cases/x"])
        self.assertTrue(data["pages"][0]["money"])
        table = run("--html-dir", self.root, "--site", SITE, "--money", "^/pricing").stdout
        rows = [line for line in table.splitlines() if line.startswith("| /")]
        self.assertTrue(rows[0].startswith("| /pricing |"))
        self.assertIn("| ORPHAN |", table)
        self.assertIn("pages:", table.splitlines()[-1])


class BadInput(unittest.TestCase):
    def test_refused_with_exit_two(self):
        root = tempfile.mkdtemp()
        write(root, "/", page("x"))
        cases = [
            [],
            ["--html-dir", root, "--site", SITE, "--anchor-min", "5", "--anchor-max", "2"],
            ["--html-dir", root, "--site", SITE, "--anchor-min", "-1"],
            ["--html-dir", root],
            ["--html-dir", os.path.join(root, "missing"), "--site", SITE],
            ["--html-dir", root, "--site", "example.com"],
            ["--html-dir", root, "--site", SITE, "--money", "("],
            ["--html-dir", root, "--site", SITE, "--sitemap", "http://127.0.0.1:1/sitemap.xml"],
            ["--html-dir", tempfile.mkdtemp(), "--site", SITE],
            ["--sitemap", "http://127.0.0.1:1/sitemap.xml"],
        ]
        for args in cases:
            self.assertEqual(run(*args).returncode, 2, args)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


class Sitemap(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        handler = functools.partial(Quiet, directory=self.root)
        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        self.origin = f"http://127.0.0.1:{self.server.server_address[1]}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def sitemap(self, name, kind, locs):
        tag, child = ("sitemapindex", "sitemap") if kind == "index" else ("urlset", "url")
        body = "".join(f"<{child}><loc>{loc}</loc></{child}>" for loc in locs)
        with open(os.path.join(self.root, name), "w") as f:
            f.write(f'<?xml version="1.0" encoding="UTF-8"?><{tag} xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}</{tag}>')

    def test_follows_a_sitemap_index_and_counts_contextual_links(self):
        write(self.root, "/", page(anchors("/a", "/b")))
        write(self.root, "/a", page("<nav>" + anchors("/b") + "</nav>" + anchors("/b") + "<footer>" + anchors("/b") + "</footer>", wrap="article"))
        write(self.root, "/b", page("x"))
        write(self.root, "/lost", page("x"))
        self.sitemap("posts.xml", "urlset", [f"{self.origin}/a/", f"{self.origin}/b", f"{self.origin}/lost", "https://elsewhere.com/x"])
        self.sitemap("sitemap.xml", "index", [f"{self.origin}/posts.xml"])
        out = run("--sitemap", f"{self.origin}/sitemap.xml", "--json", "--concurrency", "2")
        self.assertEqual(out.returncode, 0, out.stderr)
        rows = {r["page"]: r for r in json.loads(out.stdout)["pages"]}
        self.assertEqual(set(rows), {"/", "/a", "/b", "/lost"})
        self.assertEqual(rows["/b"]["contextual_inbound"], 2)
        self.assertEqual(rows["/b"]["chrome_inbound"], 2)
        self.assertEqual(rows["/b"]["linking_pages"], 2)
        self.assertEqual(rows["/lost"]["flags"], ["unreachable"])

    def test_limit_caps_fetched_pages_and_missing_pages_are_reported(self):
        write(self.root, "/", page(anchors("/a")))
        write(self.root, "/a", page("x"))
        self.sitemap("sitemap.xml", "urlset", [f"{self.origin}/a", f"{self.origin}/gone", f"{self.origin}/other"])
        out = run("--sitemap", f"{self.origin}/sitemap.xml", "--json", "--limit", "3")
        data = json.loads(out.stdout)
        self.assertEqual(set(r["page"] for r in data["pages"]), {"/", "/a"})
        self.assertEqual(data["summary"]["failed"], 1)
        small = json.loads(run("--sitemap", f"{self.origin}/sitemap.xml", "--json", "--limit", "1").stdout)
        self.assertEqual([r["page"] for r in small["pages"]], ["/"])


if __name__ == "__main__":
    unittest.main()
