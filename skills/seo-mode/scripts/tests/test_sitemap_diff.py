import gzip
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)

PAGES: dict[str, bytes] = {}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = PAGES.get(self.path)
        if body is None:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class Server(ThreadingHTTPServer):
    daemon_threads = True


def urlset(urls):
    items = "".join(f"<url><loc>{u}</loc></url>" for u in urls)
    return f'<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</urlset>'.encode()


def index(urls):
    items = "".join(f"<sitemap><loc>{u}</loc></sitemap>" for u in urls)
    return f'<?xml version="1.0"?><sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</sitemapindex>'.encode()


def run(*args):
    env = {**os.environ, "NO_PROXY": "127.0.0.1", "no_proxy": "127.0.0.1"}
    return subprocess.run([sys.executable, os.path.join(SCRIPTS, "sitemap_diff.py"), *args], capture_output=True, text=True, env=env)


class SitemapDiff(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = Server(("127.0.0.1", 0), Handler)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.store = os.path.join(self.dir.name, "state", "rival.txt")
        self.root = f"{self.base}/sitemap.xml"
        b = self.base
        self.blog = [f"{b}/blog/a", f"{b}/blog/b"]
        self.docs = [f"{b}/docs/x", f"{b}/pricing"]
        self.serve(self.blog, self.docs)

    def tearDown(self):
        self.dir.cleanup()
        PAGES.clear()

    def serve(self, plain, zipped):
        PAGES.clear()
        PAGES["/sitemap.xml"] = index([f"{self.base}/sitemap-1.xml", f"{self.base}/sitemap-2.xml.gz"])
        PAGES["/sitemap-1.xml"] = urlset(plain)
        PAGES["/sitemap-2.xml.gz"] = gzip.compress(urlset(zipped))

    def stored(self):
        with open(self.store) as f:
            return f.read().splitlines()

    def test_snapshot_follows_index_and_reads_gzip(self):
        out = run("snapshot", self.root, "--store", self.store)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(self.stored(), sorted(self.blog + self.docs))
        self.assertIn("4 URLs", out.stdout)

    def test_diff_shows_added_and_removed_grouped_and_updates_store(self):
        run("snapshot", self.root, "--store", self.store)
        b = self.base
        self.serve(
            [f"{b}/blog/a", f"{b}/blog/new-1", f"{b}/blog/new-2"],
            [f"{b}/docs/x", f"{b}/docs/y", f"{b}/vs/acme"],
        )
        out = run("diff", self.root, "--store", self.store)
        self.assertEqual(out.returncode, 0, out.stderr)
        lines = out.stdout.splitlines()
        self.assertIn("## Added (4)", lines)
        self.assertIn("### /blog (2)", lines)
        self.assertIn("### /blog (1)", lines)
        self.assertIn("### /docs (1)", lines)
        self.assertIn("### /vs (1)", lines)
        self.assertIn(f"- {b}/blog/new-1", lines)
        self.assertIn("## Removed (2)", lines)
        self.assertIn("### /pricing (1)", lines)
        self.assertIn(f"- {b}/blog/b", lines)
        self.assertEqual(lines[-1], "4 added, 2 removed, 2 unchanged, store updated")
        self.assertIn(f"{b}/vs/acme", self.stored())
        self.assertNotIn(f"{b}/blog/b", self.stored())

        again = run("diff", self.root, "--store", self.store)
        self.assertIn("## Added (0)", again.stdout)
        self.assertIn("## Removed (0)", again.stdout)

    def test_diff_json(self):
        run("snapshot", self.root, "--store", self.store)
        PAGES["/sitemap-1.xml"] = urlset(self.blog + [f"{self.base}/blog/c"])
        out = run("diff", self.root, "--store", self.store, "--json")
        self.assertEqual(out.returncode, 0, out.stderr)
        data = json.loads(out.stdout)
        self.assertEqual(data["added"], {"/blog": [f"{self.base}/blog/c"]})
        self.assertEqual(data["removed"], {})
        self.assertEqual(data["unchanged"], 4)
        self.assertTrue(data["store_updated"])

    def test_dry_run_leaves_store_unchanged(self):
        run("snapshot", self.root, "--store", self.store)
        with open(self.store) as f:
            before = f.read()
        self.serve([f"{self.base}/blog/only"], [])
        PAGES["/sitemap-2.xml.gz"] = gzip.compress(urlset([f"{self.base}/other"]))
        out = run("diff", self.root, "--store", self.store, "--dry-run")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("## Added (2)", out.stdout)
        self.assertIn("not updated", out.stdout.splitlines()[-1])
        with open(self.store) as f:
            self.assertEqual(f.read(), before)

    def test_missing_store_exits_2_with_hint(self):
        out = run("diff", self.root, "--store", self.store)
        self.assertEqual(out.returncode, 2)
        self.assertIn("snapshot", out.stderr)
        self.assertFalse(os.path.exists(self.store))

    def test_fetch_failure_exits_2_and_keeps_store(self):
        run("snapshot", self.root, "--store", self.store)
        with open(self.store) as f:
            before = f.read()
        del PAGES["/sitemap-1.xml"]
        out = run("diff", self.root, "--store", self.store)
        self.assertEqual(out.returncode, 2)
        self.assertIn("404", out.stderr)
        with open(self.store) as f:
            self.assertEqual(f.read(), before)

    def test_unreachable_host_exits_2(self):
        out = run("snapshot", "http://127.0.0.1:1/sitemap.xml", "--store", self.store, "--timeout", "2")
        self.assertEqual(out.returncode, 2)

    def test_not_a_sitemap_exits_2(self):
        PAGES["/sitemap.xml"] = b"<html><body>hi</body></html>"
        self.assertEqual(run("snapshot", self.root, "--store", self.store).returncode, 2)

    def test_index_nesting_limit(self):
        b = self.base
        PAGES.clear()
        PAGES["/l1.xml"] = index([f"{b}/l2.xml"])
        PAGES["/l2.xml"] = index([f"{b}/l3.xml"])
        PAGES["/l3.xml"] = index([f"{b}/leaf.xml"])
        PAGES["/leaf.xml"] = urlset([f"{b}/deep"])
        self.assertEqual(run("snapshot", f"{b}/l1.xml", "--store", self.store).returncode, 0)
        self.assertEqual(self.stored(), [f"{b}/deep"])
        PAGES["/l0.xml"] = index([f"{b}/l1.xml"])
        self.assertEqual(run("snapshot", f"{b}/l0.xml", "--store", self.store).returncode, 2)


if __name__ == "__main__":
    unittest.main()
