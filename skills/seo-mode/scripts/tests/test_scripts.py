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
        "keyword": "no buy year rules", "volume": 880, "kd": 12,
        "intent": "informational", "page_intent": "informational",
        "serp_format": "guide", "page_format": "guide",
        "serp": [{"url": "a", "authority": 12}, {"url": "b", "authority": 25}, {"url": "c", "authority": 80}],
    }
    base.update(over)
    return base


def verdicts(rows, *flags):
    out = run("gate.py", "--json", *flags, stdin=json.dumps(rows))
    assert out.returncode == 0, out.stderr
    return {r["keyword"]: r["verdict"] for r in json.loads(out.stdout)}


class Gate(unittest.TestCase):
    def test_winnable_keyword_passes(self):
        self.assertEqual(verdicts([row()]), {"no buy year rules": "PASS"})

    def test_each_rule_can_fail_a_keyword(self):
        cases = {
            "hard": row(keyword="hard", kd=20),
            "strong serp": row(keyword="strong serp", serp=[{"url": "a", "authority": 90}, {"url": "b", "authority": 31}]),
            "wrong intent": row(keyword="wrong intent", intent="transactional"),
            "wrong format": row(keyword="wrong format", serp_format="tool"),
            "no demand": row(keyword="no demand", volume=5),
        }
        self.assertEqual(set(verdicts(list(cases.values())).values()), {"FAIL"})

    def test_missing_data_is_unknown_not_pass(self):
        self.assertEqual(verdicts([row(serp=None, kd=None)]), {"no buy year rules": "UNKNOWN"})

    def test_thresholds_are_flags(self):
        self.assertEqual(verdicts([row(kd=25)], "--max-kd", "30"), {"no buy year rules": "PASS"})

    def test_bad_input_is_refused(self):
        out = run("gate.py", stdin=json.dumps([row(intent="buy-ish")]))
        self.assertEqual(out.returncode, 2)


class Ledger(unittest.TestCase):
    def setUp(self):
        self.env = {"SEO_LEDGER": os.path.join(tempfile.mkdtemp(), "run.tsv"), "SEO_BUDGET_USD": "1.00"}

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
        with open(os.path.join(home, ".claude", "rules", "seo-mode-models.md"), "w") as f:
            f.write("# budget: medium (high)\n# spend: 0.20\nscout: haiku\n")
        env = {**self.env, "HOME": home, "SEO_BUDGET_USD": ""}
        over = run("ledger.py", "quote", "--tool", "t", "--usd", "0.30", env=env)
        under = run("ledger.py", "quote", "--tool", "t", "--usd", "0.10", env=env)
        self.assertEqual((over.returncode, under.returncode), (3, 0))

    def test_total_reports_spend(self):
        self.ledger("spend", "--tool", "a", "--usd", "0.25")
        self.ledger("spend", "--tool", "b", "--usd", "0.5")
        self.assertIn("spent $0.7500 of $1.00", self.ledger("total").stdout)


class Outcomes(unittest.TestCase):
    def setUp(self):
        self.env = {"SEO_OUTCOMES": os.path.join(tempfile.mkdtemp(), "outcomes.tsv")}

    def out(self, *args):
        return run("outcomes.py", *args, env=self.env)

    def ship(self, kw, day, verdict="PASS", kd="12"):
        self.assertEqual(self.out("predict", "--keyword", kw, "--url", "/" + kw, "--shipped", day, "--verdict", verdict, "--kd", kd).returncode, 0)

    def test_observation_needs_a_prediction(self):
        self.assertEqual(self.out("observe", "--keyword", "ghost", "--day", "2026-12-01", "--position", "3").returncode, 2)

    def test_calibrate_counts_only_matured_pages_in_the_top(self):
        self.ship("ranked", "2026-09-01")
        self.ship("missed", "2026-09-01")
        self.ship("too new", "2026-12-01")
        self.out("observe", "--keyword", "ranked", "--day", "2026-11-30", "--position", "4.2")
        self.out("observe", "--keyword", "missed", "--day", "2026-11-30", "--position", "23")
        self.out("observe", "--keyword", "too new", "--day", "2026-12-15", "--position", "2")
        table = self.out("calibrate", "--today", "2026-12-17").stdout
        self.assertIn("| PASS | kd 10-19 | 3 | 2 | 2 | 1 | 50% |", table)
        self.assertIn("too few to change a threshold", table)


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

    def test_each_added_rule_fires_on_its_tell(self):
        cases = {
            "ai-vocab": "Additionally, the app showcases your doodles.",
            "copula-dodge": "The calendar serves as a family diary.",
            "ing-tail": "Sales rose 12%, highlighting the demand.",
            "rather-than": "Log the purchase rather than buy it.",
            "connection-vague": "Retention is closely linked to streaks.",
            "bold-label-bullet": "- **Price:** $4 a month",
            "missing-info-disclaimer": "Detailed information is not available for this plan.",
            "challenges-ending": "Despite its challenges, the future looks bright.",
            "curly-quote": "The \u201cpreferred\u201d label shows in Top Stories.",
            "emoji": "Ship it \U0001F680",
            "placeholder": "Add a quote from [insert customer name].",
            "ai-vocab-vi": "Ứng dụng giúp nâng tầm trải nghiệm vẽ.",
        }
        for rule, text in cases.items():
            with self.subTest(rule=rule):
                out = self.lint(text + "\n")
                self.assertEqual(out.returncode, 1, out.stdout)
                self.assertIn(f"[{rule}]", out.stdout)

    def test_literal_uses_are_not_flagged(self):
        text = "A byline linked to an author page.\nShoot screenshots in landscape orientation.\n- Price: $4 a month\n"
        self.assertEqual(self.lint(text).returncode, 0, self.lint(text).stdout)

    def test_code_blocks_are_ignored(self):
        self.assertEqual(self.lint("```\nleverage --flag\n```\n").returncode, 0)


if __name__ == "__main__":
    unittest.main()
