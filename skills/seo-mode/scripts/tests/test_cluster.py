import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)


def run(*args, stdin=None):
    return subprocess.run(
        [sys.executable, os.path.join(SCRIPTS, "cluster.py"), *args],
        input=stdin, capture_output=True, text=True,
    )


def pages(*names):
    return [f"https://example.com/{n}" for n in names]


def kw(keyword, volume, urls, type="informational"):
    return {"keyword": keyword, "volume": volume, "type": type, "urls": urls}


def clusters(rows, *flags):
    out = run("--json", *flags, stdin=json.dumps(rows))
    assert out.returncode == 0, out.stderr
    return {c["head"]: c["keywords"] for c in json.loads(out.stdout)}


class Cluster(unittest.TestCase):
    def test_three_shared_urls_join_regardless_of_type(self):
        rows = [
            kw("no buy year", 1000, pages("a", "b", "c", "d"), "informational"),
            kw("no spend year", 500, pages("a", "b", "c", "x"), "commercial"),
        ]
        self.assertEqual(clusters(rows), {"no buy year": ["no buy year", "no spend year"]})

    def test_two_shared_join_only_with_the_same_type(self):
        head = kw("no buy year", 1000, pages("a", "b", "c"))
        same = kw("no spend year", 500, pages("a", "b", "x"), "informational")
        other = kw("buy nothing app", 400, pages("a", "b", "y"), "transactional")
        self.assertEqual(clusters([head, same, other]), {
            "no buy year": ["no buy year", "no spend year"],
            "buy nothing app": ["buy nothing app"],
        })

    def test_one_shared_url_starts_a_new_cluster(self):
        rows = [kw("a", 100, pages("a", "b", "c")), kw("b", 90, pages("a", "x", "y"))]
        self.assertEqual(clusters(rows), {"a": ["a"], "b": ["b"]})

    def test_highest_volume_keyword_becomes_the_head(self):
        rows = [kw("small", 10, pages("a", "b", "c")), kw("big", 900, pages("a", "b", "c"))]
        self.assertEqual(clusters(rows), {"big": ["big", "small"]})

    def test_joins_the_cluster_sharing_the_most_urls(self):
        rows = [
            kw("one", 900, pages("a", "b", "c", "d", "e")),
            kw("two", 800, pages("v", "w", "x", "y", "z")),
            kw("three", 100, pages("a", "b", "c", "v", "w", "x", "y")),
        ]
        self.assertEqual(clusters(rows)["two"], ["two", "three"])

    def test_thresholds_are_flags(self):
        rows = [kw("a", 100, pages("a", "b")), kw("b", 90, pages("a", "b"), "commercial")]
        self.assertEqual(len(clusters(rows)), 2)
        self.assertEqual(len(clusters(rows, "--join", "2")), 1)
        rows = [kw("a", 100, pages("a", "b", "c")), kw("b", 90, pages("a", "b", "c"))]
        self.assertEqual(len(clusters(rows, "--join", "4", "--same-type-join", "4")), 2)

    def test_urls_are_normalised_before_comparing(self):
        rows = [
            kw("a", 100, ["https://Example.com/x/", "https://www.example.com/y?utm=1", "http://example.com/z#top"]),
            kw("b", 50, ["https://example.com/x", "https://example.com/y/", "https://www.EXAMPLE.com/z"], "commercial"),
        ]
        self.assertEqual(clusters(rows), {"a": ["a", "b"]})

    def test_different_hosts_are_different_pages(self):
        rows = [
            kw("a", 100, ["https://one.com/x", "https://one.com/y", "https://one.com/z"]),
            kw("b", 50, ["https://two.com/x", "https://two.com/y", "https://two.com/z"]),
        ]
        self.assertEqual(len(clusters(rows)), 2)

    def test_table_has_summed_volume_and_the_closing_line(self):
        rows = [kw("a", 100, pages("a", "b", "c")), kw("b", 50, pages("a", "b", "c")), kw("c", 7, pages("q"))]
        out = run(stdin=json.dumps(rows))
        self.assertEqual(out.returncode, 0)
        self.assertIn("| a | informational | 150 | a, b |", out.stdout)
        self.assertEqual(out.stdout.strip().splitlines()[-1], "3 keywords, 2 clusters: one page per cluster")

    def test_reads_a_file_argument(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump([kw("a", 1, pages("a"))], f)
        try:
            self.assertEqual(run(f.name).returncode, 0)
        finally:
            os.unlink(f.name)

    def test_row_without_keyword_exits_2(self):
        out = run(stdin=json.dumps([{"volume": 10, "urls": pages("a")}]))
        self.assertEqual(out.returncode, 2)
        self.assertIn("keyword", out.stderr)

    def test_row_without_urls_exits_2(self):
        out = run(stdin=json.dumps([{"keyword": "a", "volume": 10}]))
        self.assertEqual(out.returncode, 2)
        self.assertIn("urls", out.stderr)

    def test_malformed_input_exits_2(self):
        self.assertEqual(run(stdin="not json").returncode, 2)
        self.assertEqual(run(stdin=json.dumps({"keyword": "a"})).returncode, 2)
        self.assertEqual(run("/nonexistent/file.json").returncode, 2)


if __name__ == "__main__":
    unittest.main()
