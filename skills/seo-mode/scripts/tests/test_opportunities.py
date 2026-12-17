import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)


def run(*args, stdin=None):
    return subprocess.run(
        [sys.executable, os.path.join(SCRIPTS, "opportunities.py"), *args],
        input=stdin, capture_output=True, text=True,
    )


def row(head, **kw):
    base = {"head": head, "page_type": "guide", "source": "gap", "verdict": "PASS"}
    base.update(kw)
    return base


def ranked(rows, *flags):
    out = run("--json", *flags, stdin=json.dumps(rows))
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)


class Scoring(unittest.TestCase):
    def test_score_order_follows_formula(self):
        data = ranked([
            row("low", volume=100),
            row("high", volume=1000),
            row("hard", volume=1000, effort="L"),
            row("unsure", volume=1000, verdict="UNKNOWN"),
            row("money", volume=100, money=True, has_proof=True, business_potential=3),
        ])
        by_head = {r["head"]: r for r in data["ranked"]}
        self.assertEqual([r["head"] for r in data["ranked"]], ["high", "hard", "money", "low", "unsure"])
        self.assertAlmostEqual(by_head["high"]["score"], 1000 * 1 * 0.5 / 2)
        self.assertAlmostEqual(by_head["hard"]["score"], 1000 * 0.5 / 4)
        self.assertAlmostEqual(by_head["unsure"]["score"], 1000 * 0.3 * 0.5 / 2)
        self.assertAlmostEqual(by_head["money"]["score"], 100 * 1 * 1.0 * 1.5 * 1.2 / 2)
        self.assertEqual([r["rank"] for r in data["ranked"]], [1, 2, 3, 4, 5])

    def test_weights_are_flags(self):
        data = ranked([row("a", volume=100, effort="S")], "--cost-s", "5", "--bp-missing", "3")
        self.assertAlmostEqual(data["ranked"][0]["score"], 100 * 1.0 / 5)

    def test_fail_rows_are_dropped(self):
        data = ranked([row("keep", volume=10), row("gone", volume=9999, verdict="FAIL", reasons=["kd 40 >= 20"])])
        self.assertEqual([r["head"] for r in data["ranked"]], ["keep"])
        self.assertEqual(data["dropped"], [{"head": "gone", "page_type": "guide", "source": "gap", "reason": "kd 40 >= 20"}])
        self.assertEqual(data["summary"], "2 candidates, 1 ranked, 1 dropped, top: keep")

    def test_demand_labels(self):
        data = ranked([
            row("with tp", traffic_potential=500, volume=50),
            row("with vol", volume=300),
            row("with neither"),
        ])
        got = {r["head"]: (r["demand"], r["demand_label"]) for r in data["ranked"]}
        self.assertEqual(got, {"with tp": (500, "tp"), "with vol": (300, "vol"), "with neither": (0, "none")})

    def test_refresh_versus_new_page(self):
        data = ranked([
            row("owned", volume=100, owner_url="https://example.com/blog/owned"),
            row("fresh", volume=50, owner_url=None),
        ])
        got = {r["head"]: r["action"] for r in data["ranked"]}
        self.assertEqual(got["owned"], "refresh https://example.com/blog/owned")
        self.assertEqual(got["fresh"], "new page")

    def test_defaults_missing_bp_and_effort(self):
        data = ranked([row("a", volume=100)])
        self.assertEqual(data["ranked"][0]["bp"], 1)
        self.assertEqual(data["ranked"][0]["effort"], "M")


class Merging(unittest.TestCase):
    def test_keyword_overlap_merges_into_higher_score(self):
        data = ranked([
            row("best crm for startups", volume=100, keywords=["crm startups", "startup crm", "crm small"]),
            row("startup crm software", volume=900, keywords=["startup crm", "crm startups"]),
            row("unrelated", volume=10, keywords=["zebra"]),
        ])
        heads = [r["head"] for r in data["ranked"]]
        self.assertEqual(heads, ["startup crm software", "unrelated"])
        self.assertEqual(data["ranked"][0]["merged"], ["best crm for startups"])

    def test_small_overlap_does_not_merge(self):
        data = ranked([
            row("a", volume=100, keywords=["one", "two", "three", "four"]),
            row("b", volume=90, keywords=["one", "x", "y", "z"]),
        ])
        self.assertEqual(len(data["ranked"]), 2)

    def test_same_head_merges(self):
        data = ranked([row("Same Head", volume=100), row("same head", volume=200, source="question")])
        self.assertEqual(len(data["ranked"]), 1)
        self.assertEqual(data["ranked"][0]["demand"], 200)

    def test_markdown_lists_merged_heads_and_summary(self):
        rows = [row("a", volume=100, keywords=["k1"]), row("b", volume=50, keywords=["k1"]), row("c", verdict="FAIL")]
        out = run(stdin=json.dumps(rows))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("| rank | head | page_type | source | action | verdict | tier | demand | bp | effort | score |", out.stdout)
        self.assertIn("| 1 | a |", out.stdout)
        self.assertIn("| b |", out.stdout.splitlines()[4])
        self.assertEqual(out.stdout.strip().splitlines()[-1], "3 candidates, 1 ranked, 1 dropped, top: a")

    def test_top_limits_table(self):
        rows = [row(f"h{i}", volume=100 + i) for i in range(5)]
        out = run("--top", "2", stdin=json.dumps(rows))
        self.assertIn("h4", out.stdout)
        self.assertIn("h3", out.stdout)
        self.assertNotIn("h2", out.stdout)
        self.assertIn("5 ranked", out.stdout)


class Backlog(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "seo", "backlog.tsv")

    def tearDown(self):
        self.dir.cleanup()

    def read(self):
        with open(self.path) as f:
            lines = f.read().splitlines()
        header = lines[0].split("\t")
        return [dict(zip(header, line.split("\t"))) for line in lines[1:]]

    def test_rerun_keeps_status_and_notes_and_adds_new_heads(self):
        first = [row("alpha", volume=100), row("beta", volume=50)]
        self.assertEqual(run("--backlog", self.path, stdin=json.dumps(first)).returncode, 0)
        rows = self.read()
        self.assertEqual({r["head"]: r["status"] for r in rows}, {"alpha": "proposed", "beta": "proposed"})

        with open(self.path) as f:
            text = f.read()
        text = text.replace("alpha\tproposed", "alpha\taccepted")
        lines = text.splitlines()
        lines[1] = lines[1].rsplit("\t", 1)[0] + "\tbuild after launch"
        with open(self.path, "w") as f:
            f.write("\n".join(lines) + "\n")

        second = [row("alpha", volume=400), row("gamma", volume=70)]
        self.assertEqual(run("--backlog", self.path, stdin=json.dumps(second)).returncode, 0)
        got = {r["head"]: r for r in self.read()}
        self.assertEqual(set(got), {"alpha", "beta", "gamma"})
        self.assertEqual(got["alpha"]["status"], "accepted")
        self.assertEqual(got["alpha"]["notes"], "build after launch")
        self.assertEqual(got["alpha"]["demand"], "400")
        self.assertEqual(got["alpha"]["score"], "100")
        self.assertEqual(got["beta"]["demand"], "50")
        self.assertEqual(got["gamma"]["status"], "proposed")

    def test_running_twice_gives_same_file(self):
        data = json.dumps([row("alpha", volume=100), row("beta", volume=50), row("gone", verdict="FAIL")])
        run("--backlog", self.path, stdin=data)
        with open(self.path) as f:
            once = f.read()
        run("--backlog", self.path, stdin=data)
        with open(self.path) as f:
            twice = f.read()
        self.assertEqual(once, twice)
        self.assertEqual({r["head"]: r["status"] for r in self.read()}, {"alpha": "proposed", "beta": "proposed", "gone": "dropped"})

    def write_backlog(self, text):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, "w") as f:
            f.write(text)

    def test_fail_rows_are_written_as_dropped_with_the_reason(self):
        data = [row("alpha", volume=100), row("gone", volume=900, verdict="FAIL", reasons=["kd 40 >= 20", "no business potential"])]
        out = run("--backlog", self.path, stdin=json.dumps(data))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("1 dropped", out.stderr)
        got = {r["head"]: r for r in self.read()}
        self.assertEqual(got["gone"]["status"], "dropped")
        self.assertEqual(got["gone"]["verdict"], "FAIL")
        self.assertEqual(got["gone"]["notes"], "kd 40 >= 20; no business potential")
        self.assertEqual(got["alpha"]["status"], "proposed")

    def test_fail_without_a_reason_still_gets_a_note(self):
        run("--backlog", self.path, stdin=json.dumps([row("gone", verdict="FAIL")]))
        self.assertEqual(self.read()[0]["notes"], "gate verdict FAIL")

    def test_dropped_row_stays_dropped_while_the_head_keeps_failing(self):
        run("--backlog", self.path, stdin=json.dumps([row("gone", verdict="FAIL", reason="kd 40 >= 20")]))
        run("--backlog", self.path, stdin=json.dumps([row("gone", verdict="FAIL", reason="volume 3 < 10")]))
        got = self.read()
        self.assertEqual(len(got), 1)
        self.assertEqual((got[0]["status"], got[0]["notes"]), ("dropped", "kd 40 >= 20"))

    def test_dropped_row_returns_as_proposed_when_the_head_passes_or_is_unknown(self):
        for verdict in ("PASS", "UNKNOWN"):
            with self.subTest(verdict=verdict):
                run("--backlog", self.path, stdin=json.dumps([row("back", verdict="FAIL", reason="kd 40 >= 20")]))
                run("--backlog", self.path, stdin=json.dumps([row("back", verdict=verdict, volume=200)]))
                got = self.read()
                self.assertEqual(len(got), 1)
                self.assertEqual(got[0]["status"], "proposed")
                self.assertEqual(got[0]["verdict"], verdict)
                self.assertEqual(got[0]["demand"], "200")
                self.assertEqual(got[0]["notes"], "was dropped: kd 40 >= 20")
                run("--backlog", self.path, stdin=json.dumps([row("back", verdict=verdict, volume=200)]))
                self.assertEqual(self.read()[0]["notes"], "was dropped: kd 40 >= 20")
                os.unlink(self.path)

    def test_a_status_set_by_hand_is_never_overwritten(self):
        header = "\t".join(["head", "status", "page_type", "source", "action", "verdict", "demand", "demand_label", "bp", "effort", "score", "merged", "notes"])
        def line(head, status, notes):
            return "\t".join([head, status, "guide", "gap", "new page", "PASS", "10", "vol", "1", "M", "5", "", notes])
        self.write_backlog("\n".join([header, line("built", "building", "mine"), line("shipped one", "shipped", ""), line("rejected one", "rejected", "no")]) + "\n")
        data = [row("built", verdict="FAIL", reason="kd 40"), row("shipped one", verdict="FAIL", reason="kd 40"), row("rejected one", verdict="UNKNOWN", volume=50)]
        self.assertEqual(run("--backlog", self.path, stdin=json.dumps(data)).returncode, 0)
        got = {r["head"]: r for r in self.read()}
        self.assertEqual((got["built"]["status"], got["built"]["notes"]), ("building", "mine"))
        self.assertEqual(got["shipped one"]["status"], "shipped")
        self.assertEqual((got["rejected one"]["status"], got["rejected one"]["notes"]), ("rejected", "no"))

    def test_hand_written_dropped_status_is_accepted(self):
        self.write_backlog("head\tstatus\nalpha\tdropped\n")
        self.assertEqual(run("--backlog", self.path, stdin=json.dumps([row("alpha", verdict="FAIL")])).returncode, 0)
        self.assertEqual(self.read()[0]["status"], "dropped")

    def test_backlog_orders_pass_before_unknown_before_dropped(self):
        data = [row("fail", verdict="FAIL", volume=9000), row("unknown", verdict="UNKNOWN", volume=9000), row("pass", volume=10)]
        run("--backlog", self.path, stdin=json.dumps(data))
        self.assertEqual([r["head"] for r in self.read()], ["pass", "unknown", "fail"])

    def test_bad_status_in_backlog_exits_2(self):
        os.makedirs(os.path.dirname(self.path))
        with open(self.path, "w") as f:
            f.write("head\tstatus\nalpha\tmaybe\n")
        out = run("--backlog", self.path, stdin=json.dumps([row("alpha", volume=1)]))
        self.assertEqual(out.returncode, 2)


class Tiers(unittest.TestCase):
    def test_pass_ranks_above_unknown_whatever_the_score(self):
        data = ranked([
            row("big unknown", volume=100000, verdict="UNKNOWN"),
            row("small pass", volume=20),
            row("mid unknown", volume=5000, verdict="UNKNOWN"),
            row("mid pass", volume=300),
        ])
        self.assertEqual([r["head"] for r in data["ranked"]], ["mid pass", "small pass", "big unknown", "mid unknown"])
        self.assertEqual([r["tier"] for r in data["ranked"]], [1, 1, 2, 2])
        self.assertEqual([r["rank"] for r in data["ranked"]], [1, 2, 3, 4])

    def test_table_shows_the_tier(self):
        out = run(stdin=json.dumps([row("a", volume=10, verdict="UNKNOWN"), row("b", volume=5)]))
        lines = [l for l in out.stdout.splitlines() if l.startswith("| 1 |") or l.startswith("| 2 |")]
        self.assertIn("| b | guide | gap | new page | PASS | 1 |", lines[0])
        self.assertIn("| a | guide | gap | new page | UNKNOWN | 2 |", lines[1])

    def test_a_pass_absorbs_an_unknown_duplicate_even_with_a_lower_score(self):
        data = ranked([
            row("pass head", volume=10, keywords=["k1"]),
            row("unknown head", volume=9000, verdict="UNKNOWN", keywords=["k1"]),
        ])
        self.assertEqual([r["head"] for r in data["ranked"]], ["pass head"])
        self.assertEqual(data["ranked"][0]["merged"], ["unknown head"])

class GateOutput(unittest.TestCase):
    def test_gate_json_goes_straight_in(self):
        gate = [
            {"keyword": "free cat png", "verdict": "PASS", "reasons": [], "page_type": "asset", "source": "programmatic", "kd_source": "serpstat"},
            {"keyword": "dog png", "verdict": "FAIL", "reasons": ["kd 40 >= 20", "volume 3 < 10"], "page_type": "asset", "source": "programmatic"},
        ]
        data = ranked(gate)
        self.assertEqual([r["head"] for r in data["ranked"]], ["free cat png"])
        self.assertEqual((data["ranked"][0]["page_type"], data["ranked"][0]["source"]), ("asset", "programmatic"))
        self.assertEqual(data["dropped"], [{"head": "dog png", "page_type": "asset", "source": "programmatic", "reason": "kd 40 >= 20; volume 3 < 10"}])

    def test_head_wins_over_keyword(self):
        data = ranked([row("the head", keyword="the keyword")])
        self.assertEqual(data["ranked"][0]["head"], "the head")

    def test_a_row_with_neither_head_nor_keyword_exits_2(self):
        bad = {"page_type": "asset", "source": "programmatic", "verdict": "PASS"}
        self.assertEqual(run(stdin=json.dumps([bad])).returncode, 2)

    def test_asset_page_type_and_programmatic_source_are_accepted(self):
        data = ranked([row("pngs", page_type="asset", source="programmatic", volume=50)])
        self.assertEqual(data["ranked"][0]["page_type"], "asset")


class BadInput(unittest.TestCase):
    def test_bad_page_type_exits_2(self):
        out = run(stdin=json.dumps([row("x", page_type="essay")]))
        self.assertEqual(out.returncode, 2)
        self.assertIn("page_type", out.stderr)

    def test_bad_source_exits_2(self):
        out = run(stdin=json.dumps([row("x", source="vibes")]))
        self.assertEqual(out.returncode, 2)
        self.assertIn("source", out.stderr)

    def test_bad_verdict_effort_and_bp_exit_2(self):
        for bad in (row("x", verdict="MAYBE"), row("x", effort="XL"), row("x", business_potential=4), row("x", money="yes")):
            self.assertEqual(run(stdin=json.dumps([bad])).returncode, 2, bad)

    def test_not_a_list_or_not_json_exits_2(self):
        self.assertEqual(run(stdin=json.dumps({"head": "x"})).returncode, 2)
        self.assertEqual(run(stdin="not json").returncode, 2)

    def test_reads_file_argument(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump([row("from file", volume=5)], f)
        try:
            out = run(f.name)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertIn("from file", out.stdout)
        finally:
            os.unlink(f.name)


if __name__ == "__main__":
    unittest.main()
