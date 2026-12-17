import json
import os
import subprocess
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)

REDIRECTS = {
    "/old-301": (301, "/new"),
    "/old-308": (308, "/new"),
    "/old-slash": (301, "/new/"),
    "/old-302": (302, "/new"),
    "/old-307": (307, "/new"),
    "/chain-a": (301, "/chain-b"),
    "/chain-b": (301, "/new"),
    "/to-home": (301, "/"),
    "/loop-a": (301, "/loop-b"),
    "/loop-b": (301, "/loop-a"),
    "/wrong": (301, "/elsewhere"),
    "/gone-redirects": (301, "/gone"),
    "/hop-1": (301, "/hop-2"),
    "/hop-2": (301, "/hop-3"),
    "/hop-3": (301, "/new"),
}
STATUSES = {"/new": 200, "/elsewhere": 200, "/": 200, "/old-live": 200, "/gone": 410, "/missing": 404, "/broken": 500}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?")[0]
        if path != "/":
            path = path.rstrip("/")
        if path == "/slow":
            threading.Event().wait(3)
        status, location = REDIRECTS.get(path, (STATUSES.get(path, 404), None))
        self.send_response(status)
        if location:
            self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *args):
        pass


class Server(ThreadingHTTPServer):
    daemon_threads = True


def run(*args, stdin=None):
    return subprocess.run(
        [sys.executable, os.path.join(SCRIPTS, "verify_redirects.py"), *args],
        input=stdin, capture_output=True, text=True,
    )


class Redirects(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = Server(("127.0.0.1", 0), Handler)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def check(self, old, new, *flags):
        csv = f"old,new\n{self.base}{old},{new if new == '410' else self.base + new}\n"
        out = run("--json", *flags, stdin=csv)
        self.assertIn(out.returncode, (0, 1), out.stderr)
        result = json.loads(out.stdout)[0]
        self.assertEqual(out.returncode, 0 if result["verdict"] == "PASS" else 1)
        return result

    def test_single_301_to_a_200_target_passes(self):
        r = self.check("/old-301", "/new")
        self.assertEqual(r["verdict"], "PASS")
        self.assertEqual([h["status"] for h in r["hops"]], [301, 200])
        self.assertEqual(r["final_url"], self.base + "/new")
        self.assertEqual(r["final_status"], 200)

    def test_308_passes(self):
        self.assertEqual(self.check("/old-308", "/new")["verdict"], "PASS")

    def test_trailing_slash_difference_still_passes(self):
        self.assertEqual(self.check("/old-slash", "/new")["verdict"], "PASS")

    def test_two_hop_chain_is_chain(self):
        r = self.check("/chain-a", "/new")
        self.assertEqual(r["verdict"], "CHAIN")
        self.assertEqual([h["status"] for h in r["hops"]], [301, 301, 200])

    def test_redirect_to_a_different_page_is_wrong(self):
        r = self.check("/wrong", "/new")
        self.assertEqual(r["verdict"], "WRONG")
        self.assertIn("/elsewhere", r["reason"])

    def test_redirect_to_the_root_is_a_home_catch_all(self):
        r = self.check("/to-home", "/new")
        self.assertEqual(r["verdict"], "WRONG")
        self.assertIn("home catch-all", r["reason"])

    def test_loop_is_loop(self):
        self.assertEqual(self.check("/loop-a", "/new")["verdict"], "LOOP")

    def test_single_302_and_307_are_not_permanent(self):
        for old in ("/old-302", "/old-307"):
            r = self.check(old, "/new")
            self.assertEqual(r["verdict"], "FAIL", old)
            self.assertEqual(r["reason"], "not permanent")

    def test_404_and_500_fail(self):
        self.assertEqual(self.check("/missing", "/new")["verdict"], "FAIL")
        self.assertEqual(self.check("/broken", "/new")["verdict"], "FAIL")

    def test_redirect_into_a_404_fails(self):
        self.assertEqual(self.check("/gone-redirects", "/new")["verdict"], "FAIL")

    def test_timeout_fails(self):
        r = self.check("/slow", "/new", "--timeout", "0.5")
        self.assertEqual(r["verdict"], "FAIL")
        self.assertIn("timeout", r["reason"])

    def test_410_row_passes_when_old_answers_410_directly(self):
        r = self.check("/gone", "410")
        self.assertEqual(r["verdict"], "PASS")
        self.assertEqual(r["final_status"], 410)

    def test_410_row_is_wrong_when_old_redirects_or_answers_200(self):
        self.assertEqual(self.check("/old-301", "410")["verdict"], "WRONG")
        self.assertEqual(self.check("/old-live", "410")["verdict"], "WRONG")

    def test_redirect_row_that_answers_410_fails(self):
        self.assertEqual(self.check("/gone", "/new")["verdict"], "FAIL")

    def test_max_hops_limits_the_walk(self):
        self.assertEqual(self.check("/hop-1", "/new")["verdict"], "CHAIN")
        r = self.check("/hop-1", "/new", "--max-hops", "2")
        self.assertEqual(r["verdict"], "FAIL")
        self.assertIn("more than 2 hops", r["reason"])

    def test_all_pass_exits_0_and_prints_the_count_line(self):
        csv = f"old,new\n{self.base}/old-301,{self.base}/new\n{self.base}/gone,410\n"
        out = run(stdin=csv)
        self.assertEqual(out.returncode, 0)
        self.assertEqual(out.stdout.strip().splitlines()[-1], "2 rows: 2 PASS, 0 CHAIN, 0 WRONG, 0 LOOP, 0 FAIL")

    def test_any_non_pass_exits_1_and_rows_keep_input_order(self):
        names = ["/old-301", "/chain-a", "/wrong", "/loop-a", "/missing", "/old-302", "/gone"]
        rows = [(n, "410" if n == "/gone" else self.base + "/new") for n in names]
        csv = "old,new\n" + "".join(f"{self.base}{o},{n}\n" for o, n in rows)
        out = run("--json", "--concurrency", "3", stdin=csv)
        self.assertEqual(out.returncode, 1)
        self.assertEqual(
            [r["verdict"] for r in json.loads(out.stdout)],
            ["PASS", "CHAIN", "WRONG", "LOOP", "FAIL", "FAIL", "PASS"],
        )
        table = run(stdin=csv).stdout
        self.assertIn("7 rows: 2 PASS, 1 CHAIN, 1 WRONG, 1 LOOP, 2 FAIL", table)

    def test_bad_input_exits_2(self):
        for bad in (
            "",
            "from,to\nhttp://a.test/x,http://a.test/y\n",
            "old,new\n",
            "old,new\n/relative,http://a.test/y\n",
            "old,new\nhttp://a.test/x,/relative\n",
            "old,new\nhttp://a.test/x\n",
        ):
            out = run(stdin=bad)
            self.assertEqual(out.returncode, 2, bad)
            self.assertIn("bad input", out.stderr)
        self.assertEqual(run("/nonexistent/map.csv").returncode, 2)


if __name__ == "__main__":
    unittest.main()
