import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)


def run(script, *args, stdin=None, env=None):
    return subprocess.run(
        [sys.executable, os.path.join(SCRIPTS, script), *args],
        input=stdin, capture_output=True, text=True, env={**os.environ, **(env or {})},
    )


def row(**over):
    base = {
        "keyword": "spending tracker", "store": "app_store", "country": "us",
        "popularity": 45, "difficulty": 30, "relevance": "high",
        "results": [{"app": "a", "ratings": 120}, {"app": "b", "ratings": 900}, {"app": "c", "ratings": 250000}],
    }
    base.update(over)
    return base


def verdicts(rows, *flags):
    out = run("gate.py", "--json", *flags, stdin=json.dumps(rows))
    assert out.returncode == 0, out.stderr
    return {(r["keyword"], r["store"]): r["verdict"] for r in json.loads(out.stdout)}


def one(**over):
    return list(verdicts([row(**over)]).values())[0]


class Gate(unittest.TestCase):
    def test_winnable_keyword_passes(self):
        self.assertEqual(one(), "PASS")

    def test_low_popularity_fails_and_the_threshold_passes(self):
        self.assertEqual(one(popularity=19), "FAIL")
        self.assertEqual(one(popularity=20), "PASS")

    def test_high_difficulty_fails_and_the_threshold_passes(self):
        self.assertEqual(one(difficulty=41), "FAIL")
        self.assertEqual(one(difficulty=40), "PASS")

    def test_strong_top_results_fail_and_two_weak_apps_pass(self):
        strong = [{"app": "a", "ratings": 1001}, {"app": "b", "ratings": 5000}, {"app": "c", "ratings": 80}]
        self.assertEqual(one(results=strong), "FAIL")
        two_weak = [{"app": "a", "ratings": 1000}, {"app": "b", "ratings": 5}, {"app": "c", "ratings": 90000}]
        self.assertEqual(one(results=two_weak), "PASS")

    def test_only_the_top_ten_results_count(self):
        results = [{"app": f"s{i}", "ratings": 50000} for i in range(10)] + [{"app": "w1", "ratings": 1}, {"app": "w2", "ratings": 2}]
        self.assertEqual(one(results=results), "FAIL")

    def test_low_relevance_fails_and_medium_passes(self):
        self.assertEqual(one(relevance="low"), "FAIL")
        self.assertEqual(one(relevance="medium"), "PASS")

    def test_missing_data_is_unknown_never_pass(self):
        for field in ("popularity", "difficulty", "results", "relevance"):
            with self.subTest(field=field):
                self.assertEqual(one(**{field: None}), "UNKNOWN")

    def test_empty_results_are_unknown(self):
        self.assertEqual(one(results=[]), "UNKNOWN")

    def test_a_failed_rule_beats_unknown_and_lists_both(self):
        out = run("gate.py", "--json", stdin=json.dumps([row(popularity=3, difficulty=None)]))
        result = json.loads(out.stdout)[0]
        self.assertEqual(result["verdict"], "FAIL")
        self.assertTrue(any("popularity" in r for r in result["reasons"]))
        self.assertIn("unknown difficulty", result["reasons"])

    def test_thresholds_are_flags(self):
        self.assertEqual(verdicts([row(difficulty=50)], "--max-difficulty", "60"), {("spending tracker", "app_store"): "PASS"})
        self.assertEqual(verdicts([row(popularity=10)], "--min-popularity", "5"), {("spending tracker", "app_store"): "PASS"})
        self.assertEqual(verdicts([row()], "--min-weak", "3"), {("spending tracker", "app_store"): "FAIL"})
        self.assertEqual(verdicts([row()], "--max-ratings", "100"), {("spending tracker", "app_store"): "FAIL"})

    def test_the_same_keyword_is_judged_per_store(self):
        rows = [row(), row(store="google_play", popularity=5)]
        self.assertEqual(verdicts(rows), {("spending tracker", "app_store"): "PASS", ("spending tracker", "google_play"): "FAIL"})

    def test_five_point_popularity_is_normalized_before_judging(self):
        self.assertEqual(one(popularity=1, popularity_scale=5), "FAIL")
        self.assertEqual(one(popularity=2, popularity_scale=5), "PASS")
        self.assertEqual(one(popularity=5, popularity_scale="5"), "PASS")

    def test_normalized_popularity_is_shown_in_table_and_json(self):
        data = json.loads(run("gate.py", "--json", stdin=json.dumps([row(popularity=3, popularity_scale=5)])).stdout)
        self.assertEqual(data[0]["popularity"], 50)
        table = run("gate.py", stdin=json.dumps([row(popularity=2, popularity_scale=5)])).stdout
        self.assertIn("| PASS | spending tracker | app_store | 25 | 30 |", table)

    def test_hundred_scale_is_the_default_and_can_be_explicit(self):
        self.assertEqual(one(popularity=45, popularity_scale=100), "PASS")
        self.assertEqual(one(popularity=3), "FAIL")

    def test_five_point_popularity_missing_is_still_unknown(self):
        self.assertEqual(one(popularity=None, popularity_scale=5), "UNKNOWN")

    def test_bad_popularity_scale_or_range_is_refused(self):
        for over in ({"popularity_scale": 10}, {"popularity_scale": "x"}, {"popularity": 0, "popularity_scale": 5}, {"popularity": 6, "popularity_scale": 5}):
            with self.subTest(over=over):
                self.assertEqual(run("gate.py", stdin=json.dumps([row(**over)])).returncode, 2)

    def test_table_sorts_pass_then_unknown_then_fail_and_counts(self):
        rows = [row(keyword="bad", popularity=1), row(keyword="maybe", difficulty=None), row(keyword="good")]
        out = run("gate.py", stdin=json.dumps(rows)).stdout
        self.assertLess(out.index("| PASS | good"), out.index("| UNKNOWN | maybe"))
        self.assertLess(out.index("| UNKNOWN | maybe"), out.index("| FAIL | bad"))
        self.assertIn("1 pass, 1 unknown, 1 fail", out)
        self.assertIn("| verdict | keyword | store | popularity | difficulty | reasons |", out)

    def test_reads_a_file_argument(self):
        path = os.path.join(tempfile.mkdtemp(), "rows.json")
        with open(path, "w") as f:
            json.dump([row()], f)
        out = run("gate.py", path)
        self.assertEqual(out.returncode, 0)
        self.assertIn("| PASS | spending tracker | app_store |", out.stdout)

    def test_missing_or_unknown_store_is_refused(self):
        self.assertEqual(run("gate.py", stdin=json.dumps([row(store="")])).returncode, 2)
        self.assertEqual(run("gate.py", stdin=json.dumps([{k: v for k, v in row().items() if k != "store"}])).returncode, 2)
        self.assertEqual(run("gate.py", stdin=json.dumps([row(store="windows")])).returncode, 2)

    def test_bad_input_is_refused(self):
        self.assertEqual(run("gate.py", stdin=json.dumps([row(relevance="maybe")])).returncode, 2)
        self.assertEqual(run("gate.py", stdin=json.dumps([row(keyword="")])).returncode, 2)
        self.assertEqual(run("gate.py", stdin=json.dumps([row(popularity="lots")])).returncode, 2)
        self.assertEqual(run("gate.py", stdin="not json").returncode, 2)
        self.assertEqual(run("gate.py", stdin=json.dumps({"keyword": "x"})).returncode, 2)


class Ledger(unittest.TestCase):
    def setUp(self):
        self.env = {"ASO_LEDGER": os.path.join(tempfile.mkdtemp(), "run.tsv"), "ASO_BUDGET_USD": "1.00"}

    def ledger(self, *args):
        return run("ledger.py", *args, env=self.env)

    def test_quote_inside_budget_is_ok(self):
        self.assertEqual(self.ledger("quote", "--tool", "t", "--usd", "0.5").returncode, 0)

    def test_quote_past_budget_stops_until_approved(self):
        self.ledger("spend", "--tool", "t", "--usd", "0.9")
        self.assertEqual(self.ledger("quote", "--tool", "t", "--usd", "0.2").returncode, 3)
        self.ledger("approve", "--usd", "2")
        self.assertEqual(self.ledger("quote", "--tool", "t", "--usd", "0.2").returncode, 0)

    def test_budget_comes_from_the_setup_rule_when_no_env(self):
        home = tempfile.mkdtemp()
        os.makedirs(os.path.join(home, ".claude", "rules"))
        with open(os.path.join(home, ".claude", "rules", "aso-mode-models.md"), "w") as f:
            f.write("# budget: medium (high)\n# spend: 0.20\nscout: haiku\n")
        env = {**self.env, "HOME": home, "ASO_BUDGET_USD": ""}
        over = run("ledger.py", "quote", "--tool", "t", "--usd", "0.30", env=env)
        under = run("ledger.py", "quote", "--tool", "t", "--usd", "0.10", env=env)
        self.assertEqual((over.returncode, under.returncode), (3, 0))

    def test_env_budget_beats_the_setup_rule(self):
        home = tempfile.mkdtemp()
        os.makedirs(os.path.join(home, ".claude", "rules"))
        with open(os.path.join(home, ".claude", "rules", "aso-mode-models.md"), "w") as f:
            f.write("# spend: 0.20\n")
        env = {**self.env, "HOME": home, "ASO_BUDGET_USD": "5"}
        self.assertEqual(run("ledger.py", "quote", "--tool", "t", "--usd", "4", env=env).returncode, 0)

    def test_budget_defaults_to_one_dollar_with_no_env_and_no_rule(self):
        env = {**self.env, "HOME": tempfile.mkdtemp(), "ASO_BUDGET_USD": ""}
        self.assertEqual(run("ledger.py", "quote", "--tool", "t", "--usd", "1.00", env=env).returncode, 0)
        self.assertEqual(run("ledger.py", "quote", "--tool", "t", "--usd", "1.01", env=env).returncode, 3)

    def test_total_reports_spend(self):
        self.ledger("spend", "--tool", "a", "--usd", "0.25")
        self.ledger("spend", "--tool", "b", "--usd", "0.5")
        self.assertIn("spent $0.7500 of $1.00", self.ledger("total").stdout)

    def test_ledger_path_comes_from_the_env_file(self):
        self.ledger("spend", "--tool", "a", "--usd", "0.25")
        self.assertTrue(os.path.exists(self.env["ASO_LEDGER"]))


class Outcomes(unittest.TestCase):
    def setUp(self):
        self.env = {"ASO_OUTCOMES": os.path.join(tempfile.mkdtemp(), "outcomes.tsv")}

    def out(self, *args):
        return run("outcomes.py", *args, env=self.env)

    def ship(self, kw, day, verdict="PASS", difficulty="12", store="app_store", country="us"):
        result = self.out("predict", "--keyword", kw, "--store", store, "--country", country, "--app", "id123",
                          "--shipped", day, "--verdict", verdict, "--difficulty", difficulty)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_observation_needs_a_prediction(self):
        self.assertEqual(self.out("observe", "--keyword", "ghost", "--store", "app_store", "--country", "us", "--day", "2026-12-01", "--rank", "3").returncode, 2)

    def test_observation_needs_the_same_store_and_country(self):
        self.ship("budget", "2026-09-01")
        base = ("observe", "--keyword", "budget", "--day", "2026-11-30", "--rank", "3")
        self.assertEqual(self.out(*base, "--store", "google_play", "--country", "us").returncode, 2)
        self.assertEqual(self.out(*base, "--store", "app_store", "--country", "de").returncode, 2)
        self.assertEqual(self.out(*base, "--store", "app_store", "--country", "us").returncode, 0)

    def test_bad_dates_and_countries_are_refused(self):
        bad_date = self.out("predict", "--keyword", "k", "--store", "app_store", "--country", "us", "--app", "a",
                            "--shipped", "yesterday", "--verdict", "PASS")
        bad_country = self.out("predict", "--keyword", "k", "--store", "app_store", "--country", "usa", "--app", "a",
                               "--shipped", "2026-09-01", "--verdict", "PASS")
        self.assertEqual((bad_date.returncode, bad_country.returncode), (2, 2))

    def test_calibrate_counts_only_matured_observed_rows_in_the_top(self):
        self.ship("ranked", "2026-09-01")
        self.ship("missed", "2026-09-01")
        self.ship("not found", "2026-09-01")
        self.ship("too new", "2026-12-10")
        self.ship("unwatched", "2026-09-01")
        for kw, rank in (("ranked", "4"), ("missed", "23"), ("not found", ""), ("too new", "2")):
            self.out("observe", "--keyword", kw, "--store", "app_store", "--country", "us", "--day", "2026-12-15", "--rank", rank)
        table = self.out("calibrate", "--today", "2026-12-17").stdout
        self.assertIn("| gate | difficulty | shipped | matured | observed | in top | hit rate |", table)
        self.assertIn("| PASS | diff <20 | 5 | 4 | 3 | 1 | 33% |", table)
        self.assertIn("too few to change a threshold. Keep collecting.", table)

    def test_same_keyword_in_two_stores_is_two_rows(self):
        self.ship("budget", "2026-09-01", store="app_store")
        self.ship("budget", "2026-09-01", store="google_play")
        self.out("observe", "--keyword", "budget", "--store", "app_store", "--country", "us", "--day", "2026-12-15", "--rank", "2")
        self.out("observe", "--keyword", "budget", "--store", "google_play", "--country", "us", "--day", "2026-12-15", "--rank", "40")
        table = self.out("calibrate", "--today", "2026-12-17").stdout
        self.assertIn("| PASS | diff <20 | 2 | 2 | 2 | 1 | 50% |", table)

    def test_same_keyword_in_two_countries_is_two_rows(self):
        self.ship("budget", "2026-09-01", country="us")
        self.ship("budget", "2026-09-01", country="de")
        self.out("observe", "--keyword", "budget", "--store", "app_store", "--country", "de", "--day", "2026-12-15", "--rank", "5")
        table = self.out("calibrate", "--today", "2026-12-17").stdout
        self.assertIn("| PASS | diff <20 | 2 | 2 | 1 | 1 | 100% |", table)

    def test_difficulty_buckets_and_verdicts_split_the_table(self):
        self.ship("a", "2026-09-01", difficulty="19")
        self.ship("b", "2026-09-01", difficulty="20")
        self.ship("c", "2026-09-01", difficulty="40")
        self.ship("d", "2026-09-01", difficulty="60")
        self.ship("e", "2026-09-01", difficulty="")
        self.ship("f", "2026-09-01", verdict="FAIL", difficulty="80")
        table = self.out("calibrate", "--today", "2026-12-17").stdout
        for line in ("| PASS | diff <20 |", "| PASS | diff 20-39 |", "| PASS | diff 40-59 |", "| PASS | diff 60+ |", "| PASS | diff ? |", "| FAIL | diff 60+ |"):
            self.assertIn(line, table)

    def test_min_weeks_flag_moves_maturity(self):
        self.ship("ranked", "2026-12-01")
        self.out("observe", "--keyword", "ranked", "--store", "app_store", "--country", "us", "--day", "2026-12-16", "--rank", "3")
        young = self.out("calibrate", "--today", "2026-12-17").stdout
        mature = self.out("calibrate", "--today", "2026-12-17", "--min-weeks", "2").stdout
        self.assertIn("| PASS | diff <20 | 1 | 0 | 0 | 0 | n/a |", young)
        self.assertIn("| PASS | diff <20 | 1 | 1 | 1 | 1 | 100% |", mature)

    def test_ten_matured_observations_are_enough_to_judge(self):
        for i in range(10):
            self.ship(f"kw{i}", "2026-09-01")
            self.out("observe", "--keyword", f"kw{i}", "--store", "app_store", "--country", "us", "--day", "2026-12-15", "--rank", "3")
        self.assertNotIn("too few", self.out("calibrate", "--today", "2026-12-17").stdout)


class Prose(unittest.TestCase):
    def lint(self, text):
        return run("lint_prose.py", stdin=text)

    def test_clean_text_passes(self):
        out = self.lint("Wishlyr costs $4 a month. It logs each purchase you skip.\n")
        self.assertEqual(out.returncode, 0, out.stdout)

    def test_tells_are_flagged_in_english_and_vietnamese(self):
        out = self.lint("In today's fast-paced world, this plays a crucial role.\nTóm lại, nó không chỉ rẻ mà còn nhanh.\n")
        self.assertEqual(out.returncode, 1)
        for rule in ("[opener]", "[puffery]", "[vi-closer]", "[vi-contrast]"):
            self.assertIn(rule, out.stdout)

    def test_dashes_are_flagged(self):
        self.assertEqual(self.lint("Track spending — skip the rest.\n").returncode, 1)

    def test_code_blocks_are_ignored(self):
        self.assertEqual(self.lint("```\nleverage --flag\n```\n").returncode, 0)


if __name__ == "__main__":
    unittest.main()
