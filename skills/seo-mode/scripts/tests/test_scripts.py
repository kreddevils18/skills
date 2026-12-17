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

    def test_a_row_with_only_openseo_field_names_passes(self):
        raw = {
            "keyword": "no buy year rules", "search_volume": 880, "keyword_difficulty": 12, "main_intent": "informational",
            "page_intent": "informational", "serp_format": "guide", "page_format": "guide",
            "serp": [{"url": "a", "authority": 12}, {"url": "b", "authority": 25}],
        }
        self.assertEqual(verdicts([raw]), {"no buy year rules": "PASS"})
        failing = {**raw, "keyword": "hard", "keyword_difficulty": 40, "search_volume": 3, "main_intent": "transactional"}
        out = run("gate.py", stdin=json.dumps([failing]))
        for reason in ("kd 40 >= 20", "volume 3 < 10", "intent transactional != page informational"):
            self.assertIn(reason, out.stdout)

    def test_short_names_win_over_openseo_names(self):
        self.assertEqual(verdicts([row(search_volume=1, keyword_difficulty=99, main_intent="transactional")]), {"no buy year rules": "PASS"})

    def test_null_openseo_fields_stay_unknown(self):
        raw = row(volume=None, kd=None, intent=None, search_volume=None, keyword_difficulty=None, main_intent=None)
        out = run("gate.py", stdin=json.dumps([raw]))
        self.assertEqual(out.returncode, 0)
        self.assertIn("unknown volume; unknown kd; unknown intent", out.stdout)

    def test_serp_rows_with_domain_rank_and_no_authority_stay_unknown(self):
        serp = [{"domain": f"site{i}.com", "domain_rank": 120 + i} for i in range(10)]
        self.assertEqual(verdicts([row(serp=serp)]), {"no buy year rules": "UNKNOWN"})
        mixed = serp[:3] + [{"domain": "weak.com", "authority": 10}, {"domain": "weak2.com", "authority": 20}]
        self.assertEqual(verdicts([row(serp=mixed)]), {"no buy year rules": "PASS"})

    def test_null_domain_rows_are_ignored_for_the_weak_domain_count(self):
        strong = [{"domain": f"big{i}.com", "authority": 80} for i in range(8)]
        weak = [{"domain": "weak1.com", "authority": 10}, {"domain": "weak2.com", "authority": 15}]
        videos = [{"domain": None, "url": "https://yt/1", "authority": None}, {"domain": None, "url": "https://yt/2"}]
        self.assertEqual(verdicts([row(serp=videos + strong + weak)]), {"no buy year rules": "PASS"})
        self.assertEqual(verdicts([row(serp=videos + weak + strong)]), {"no buy year rules": "PASS"})
        only_videos = row(serp=videos)
        self.assertEqual(verdicts([only_videos]), {"no buy year rules": "UNKNOWN"})

    def test_null_domain_rows_do_not_use_up_top_ten_slots(self):
        videos = [{"domain": None, "authority": None} for _ in range(3)]
        strong = [{"domain": f"big{i}.com", "authority": 80} for i in range(8)]
        weak = [{"domain": "weak1.com", "authority": 10}, {"domain": "weak2.com", "authority": 15}]
        self.assertEqual(verdicts([row(serp=videos + strong + weak)]), {"no buy year rules": "PASS"})

    def test_thresholds_are_flags(self):
        self.assertEqual(verdicts([row(kd=25)], "--max-kd", "30"), {"no buy year rules": "PASS"})

    def test_bad_input_is_refused(self):
        out = run("gate.py", stdin=json.dumps([row(intent="buy-ish")]))
        self.assertEqual(out.returncode, 2)

    def test_unknown_format_is_refused_and_lists_the_page_types(self):
        for field in ("serp_format", "page_format", "page_type"):
            with self.subTest(field=field):
                out = run("gate.py", stdin=json.dumps([row(**{field: "landing-page"})]))
                self.assertEqual(out.returncode, 2)
                self.assertIn("listicle", out.stderr)
                self.assertIn("alternatives", out.stderr)

    def test_every_listed_page_type_is_accepted_and_missing_stays_unknown(self):
        for kind in ("guide", "how-to", "alternatives", "landing", "glossary"):
            with self.subTest(kind=kind):
                self.assertEqual(verdicts([row(serp_format=kind, page_format=kind, page_type=kind)]), {"no buy year rules": "PASS"})
        self.assertEqual(verdicts([row(page_format=None)]), {"no buy year rules": "UNKNOWN"})

    def test_profile_is_printed_above_the_table(self):
        out = run("gate.py", "--profile", "gap", stdin=json.dumps([row(competitors_in_top10=3)]))
        self.assertEqual(out.stdout.splitlines()[0], "profile: gap")

    def test_striking_needs_a_position_in_range_and_skips_the_weak_domain_rule(self):
        strong = [{"url": "a", "authority": 90}, {"url": "b", "authority": 80}]
        rows = [
            row(keyword="in range", kd=8, volume=150, position=9, serp=strong),
            row(keyword="too high", kd=8, volume=150, position=2, serp=strong),
            row(keyword="no position", kd=8, volume=150, serp=strong),
        ]
        self.assertEqual(verdicts(rows, "--profile", "striking"), {"in range": "PASS", "too high": "FAIL", "no position": "UNKNOWN"})
        out = run("gate.py", "--profile", "striking", stdin=json.dumps(rows))
        self.assertIn("position 2 outside 4-15", out.stdout)
        self.assertEqual(verdicts([rows[0]]), {"in range": "FAIL"})

    def test_gap_needs_competitors_in_the_top_ten(self):
        rows = [
            row(keyword="gap", kd=25, volume=25, competitors_in_top10=3),
            row(keyword="no competitors", kd=25, volume=25, competitors_in_top10=1),
        ]
        self.assertEqual(verdicts(rows, "--profile", "gap"), {"gap": "PASS", "no competitors": "FAIL"})
        out = run("gate.py", "--profile", "gap", stdin=json.dumps(rows))
        self.assertIn("1 competitors in top 10, need 2", out.stdout)

    def test_bofu_accepts_zero_volume_and_needs_business_potential(self):
        rows = [
            row(keyword="vs", volume=0, business_potential=3),
            row(keyword="weak money", volume=0, business_potential=1),
        ]
        self.assertEqual(verdicts(rows, "--profile", "bofu"), {"vs": "PASS", "weak money": "FAIL"})
        self.assertEqual(verdicts([rows[0]]), {"vs": "FAIL"})

    def test_traffic_potential_replaces_volume(self):
        rows = [
            row(keyword="big topic", volume=5, traffic_potential=500),
            row(keyword="small topic", volume=5000, traffic_potential=3),
        ]
        self.assertEqual(verdicts(rows), {"big topic": "PASS", "small topic": "FAIL"})
        out = run("gate.py", stdin=json.dumps(rows))
        self.assertIn("| 500 (traffic potential) |", out.stdout)
        self.assertIn("traffic potential 3 < 10", out.stdout)

    def test_zero_business_potential_fails_and_missing_shows_a_question_mark(self):
        rows = [row(keyword="no money", business_potential=0), row(keyword="unscored")]
        self.assertEqual(verdicts(rows), {"no money": "FAIL", "unscored": "PASS"})
        out = run("gate.py", stdin=json.dumps(rows))
        self.assertIn("no business potential", out.stdout)
        self.assertRegex(out.stdout, r"\| PASS \| unscored \| 880 \| 12 \| \? \|")

    def test_business_potential_out_of_range_is_refused(self):
        self.assertEqual(run("gate.py", stdin=json.dumps([row(business_potential=4)])).returncode, 2)

    def test_flags_override_a_profile(self):
        gap = row(keyword="gap", kd=25, volume=25, competitors_in_top10=3)
        self.assertEqual(verdicts([gap], "--profile", "gap"), {"gap": "PASS"})
        self.assertEqual(verdicts([gap], "--profile", "gap", "--max-kd", "20"), {"gap": "FAIL"})
        self.assertEqual(verdicts([gap], "--profile", "gap", "--min-competitors", "4"), {"gap": "FAIL"})
        strong = row(keyword="strong", kd=8, volume=150, position=9, serp=[{"url": "a", "authority": 90}, {"url": "b", "authority": 80}])
        self.assertEqual(verdicts([strong], "--profile", "striking", "--min-weak", "2"), {"strong": "FAIL"})

    def test_unknown_profile_is_refused(self):
        self.assertEqual(run("gate.py", "--profile", "nope", stdin="[]").returncode, 2)

    def test_known_strong_domains_count_as_strong_without_authority(self):
        big = [{"domain": d} for d in ("pinterest.com", "www.etsy.com", "shop.etsy.com", "youtube.com", "reddit.com")]
        weak = [{"domain": "weak.com", "authority": 10}, {"domain": "other.com", "authority": 20}]
        measured = [{"domain": "a.com", "authority": 80}, {"domain": "b.com", "authority": 90}]
        self.assertEqual(verdicts([row(serp=big + weak)]), {"no buy year rules": "PASS"})
        out = run("gate.py", stdin=json.dumps([row(serp=big + measured + weak[:1])]))
        self.assertIn("1 weak of 8 (3 measured, 5 known strong, 0 unmeasured), need 2", out.stdout)
        self.assertEqual(verdicts([row(serp=big + measured + weak[:1])]), {"no buy year rules": "FAIL"})

    def test_strong_domains_flag_overrides_and_empty_disables_the_list(self):
        serp = [{"domain": "pinterest.com"}, {"domain": "etsy.com"}, {"domain": "weak.com", "authority": 10}]
        self.assertEqual(verdicts([row(serp=serp)]), {"no buy year rules": "FAIL"})
        self.assertEqual(verdicts([row(serp=serp)], "--strong-domains", ""), {"no buy year rules": "UNKNOWN"})
        custom = os.path.join(tempfile.mkdtemp(), "strong.txt")
        with open(custom, "w") as f:
            f.write("weak.com\n\n")
        self.assertEqual(verdicts([row(serp=serp)], "--strong-domains", custom), {"no buy year rules": "UNKNOWN"})
        serp = [{"domain": "pinterest.com", "authority": 5}, {"domain": "a.com", "authority": 10}, {"domain": "b.com", "authority": 12}]
        self.assertEqual(verdicts([row(serp=serp)], "--strong-domains", custom), {"no buy year rules": "PASS"})
        self.assertEqual(run("gate.py", "--strong-domains", "/nope/missing.txt", stdin=json.dumps([row()])).returncode, 2)

    def test_unmeasured_rows_that_could_reach_the_bar_keep_the_verdict_unknown(self):
        serp = [{"domain": "pinterest.com"}, {"domain": "etsy.com"}, {"domain": "weak.com", "authority": 10}, {"domain": "unknown.com"}]
        self.assertEqual(verdicts([row(serp=serp)]), {"no buy year rules": "UNKNOWN"})
        out = run("gate.py", stdin=json.dumps([row(serp=serp[:3])]))
        self.assertIn("1 weak of 3 (1 measured, 2 known strong, 0 unmeasured), need 2", out.stdout)

    def test_meaning_match_false_fails_before_anything_else(self):
        raw = row(meaning_match=False, volume=None, kd=None, serp=None)
        out = run("gate.py", "--json", stdin=json.dumps([raw]))
        self.assertEqual(json.loads(out.stdout)[0]["verdict"], "FAIL")
        self.assertEqual(json.loads(out.stdout)[0]["reasons"], ["SERP means something else"])
        self.assertEqual(verdicts([row(meaning_match=True)]), {"no buy year rules": "PASS"})
        self.assertEqual(verdicts([row(meaning_match=None)]), {"no buy year rules": "PASS"})
        self.assertEqual(run("gate.py", stdin=json.dumps([row(meaning_match="no")])).returncode, 2)

    def test_kd_source_names_the_scale_unless_it_is_dataforseo(self):
        out = run("gate.py", "--json", stdin=json.dumps([row(kd=25, kd_source="serpstat")]))
        entry = json.loads(out.stdout)[0]
        self.assertIn("kd 25 (serpstat scale) >= 20", entry["reasons"])
        self.assertEqual(entry["kd_source"], "serpstat")
        base = json.loads(run("gate.py", "--json", stdin=json.dumps([row(kd=25, kd_source="dataforseo")])).stdout)[0]
        self.assertIn("kd 25 >= 20", base["reasons"])
        self.assertEqual(base["kd_source"], "dataforseo")
        self.assertNotIn("kd_source", json.loads(run("gate.py", "--json", stdin=json.dumps([row()])).stdout)[0])

    def test_json_passes_page_type_source_and_kd_source_through(self):
        out = run("gate.py", "--json", stdin=json.dumps([row(page_type="asset", source="programmatic", kd_source="serpstat", serp_format="asset", page_format="asset")]))
        entry = json.loads(out.stdout)[0]
        self.assertEqual((entry["page_type"], entry["source"], entry["kd_source"], entry["verdict"]), ("asset", "programmatic", "serpstat", "PASS"))

    def test_asset_is_a_page_type(self):
        self.assertEqual(verdicts([row(serp_format="asset", page_format="asset", page_type="asset")]), {"no buy year rules": "PASS"})
        self.assertEqual(verdicts([row(serp_format="asset", page_format="guide")]), {"no buy year rules": "FAIL"})

    def test_bad_json_exits_2(self):
        self.assertEqual(run("gate.py", stdin="not json").returncode, 2)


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

    def test_unpriced_spend_is_recorded_with_an_empty_usd(self):
        out = self.ledger("spend", "--tool", "openseo", "--unpriced", "--ref", "call-1")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("unpriced", out.stdout)
        with open(self.env["SEO_LEDGER"]) as f:
            header, line = f.read().splitlines()
        cells = dict(zip(header.split("\t"), line.split("\t")))
        self.assertEqual((cells["kind"], cells["tool"], cells["usd"], cells["ref"]), ("spend", "openseo", "", "call-1"))

    def test_budget_math_ignores_unpriced_rows(self):
        self.ledger("spend", "--tool", "a", "--usd", "0.6")
        self.ledger("spend", "--tool", "openseo", "--unpriced")
        self.ledger("spend", "--tool", "openseo", "--unpriced")
        self.assertEqual(self.ledger("quote", "--tool", "t", "--usd", "0.4").returncode, 0)
        self.assertEqual(self.ledger("quote", "--tool", "t", "--usd", "0.5").returncode, 3)
        self.assertIn("spent $0.6000 of $1.00, left $0.4000", self.ledger("total").stdout)

    def test_total_counts_unpriced_calls_apart_from_paid_ones(self):
        self.ledger("spend", "--tool", "a", "--usd", "0.25")
        self.assertNotIn("unpriced", self.ledger("total").stdout)
        self.ledger("spend", "--tool", "openseo", "--unpriced")
        self.ledger("spend", "--tool", "openseo", "--unpriced")
        out = self.ledger("total").stdout
        self.assertIn("1 paid call(s), 2 unpriced call(s)", out)

    def test_spend_needs_exactly_one_of_usd_or_unpriced(self):
        both = self.ledger("spend", "--tool", "t", "--usd", "0.1", "--unpriced")
        neither = self.ledger("spend", "--tool", "t")
        self.assertEqual((both.returncode, neither.returncode), (2, 2))
        self.assertFalse(os.path.exists(self.env["SEO_LEDGER"]))

    def test_a_ledger_without_unpriced_rows_still_reads(self):
        with open(self.env["SEO_LEDGER"], "w") as f:
            f.write("at\tkind\ttool\tusd\tref\tnote\n2026-12-01T00:00:00Z\tspend\told\t0.3000\t\t\n")
        out = self.ledger("total").stdout
        self.assertIn("spent $0.3000 of $1.00", out)
        self.assertIn("1 paid call(s)", out)
        self.assertNotIn("unpriced", out)

    def test_quote_takes_calls_times_unit_price(self):
        ok = self.ledger("quote", "--tool", "t", "--calls", "100", "--usd-per-call", "0.005")
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("100 calls x $0.005/call = $0.5000", ok.stdout)
        over = self.ledger("quote", "--tool", "t", "--calls", "300", "--usd-per-call", "0.005")
        self.assertEqual(over.returncode, 3)
        self.assertIn("$1.5000", over.stdout)

    def test_spend_with_calls_records_the_total_and_the_unit_price(self):
        out = self.ledger("spend", "--tool", "t", "--calls", "40", "--usd-per-call", "0.002", "--note", "serp")
        self.assertEqual(out.returncode, 0, out.stderr)
        with open(self.env["SEO_LEDGER"]) as f:
            header, line = f.read().splitlines()
        cells = dict(zip(header.split("\t"), line.split("\t")))
        self.assertEqual(cells["usd"], "0.0800")
        self.assertEqual(cells["note"], "40 calls x $0.002/call; serp")

    def test_usd_with_calls_or_a_unit_price_exits_2(self):
        for extra in (("--calls", "3"), ("--usd-per-call", "0.1"), ("--calls", "3", "--usd-per-call", "0.1")):
            with self.subTest(extra=extra):
                self.assertEqual(self.ledger("quote", "--tool", "t", "--usd", "0.5", *extra).returncode, 2)
                self.assertEqual(self.ledger("spend", "--tool", "t", "--usd", "0.5", *extra).returncode, 2)
        self.assertEqual(self.ledger("quote", "--tool", "t", "--calls", "3").returncode, 2)
        self.assertEqual(self.ledger("quote", "--tool", "t", "--usd-per-call", "0.1").returncode, 2)
        self.assertEqual(self.ledger("quote", "--tool", "t").returncode, 2)
        self.assertEqual(self.ledger("quote", "--tool", "t", "--calls", "0", "--usd-per-call", "0.1").returncode, 2)
        self.assertFalse(os.path.exists(self.env["SEO_LEDGER"]))


class Outcomes(unittest.TestCase):
    def setUp(self):
        self.env = {"SEO_OUTCOMES": os.path.join(tempfile.mkdtemp(), "outcomes.tsv")}

    def out(self, *args):
        return run("outcomes.py", *args, env=self.env)

    def ship(self, kw, day, verdict="PASS", kd="12", *extra):
        self.assertEqual(self.out("predict", "--keyword", kw, "--url", "/" + kw, "--shipped", day, "--verdict", verdict, "--kd", kd, *extra).returncode, 0)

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

    def test_calibrate_keeps_profiles_apart(self):
        for i in range(10):
            self.ship(f"default {i}", "2026-09-01")
            self.out("observe", "--keyword", f"default {i}", "--day", "2026-11-30", "--position", "5")
        self.ship("gap one", "2026-09-01", "PASS", "25", "--profile", "gap", "--page-type", "alternatives")
        self.out("observe", "--keyword", "gap one", "--day", "2026-11-30", "--position", "40")
        table = self.out("calibrate", "--today", "2026-12-17").stdout
        default_part, gap_part = table.split("profile: gap")
        self.assertIn("profile: default", default_part)
        self.assertIn("| PASS | kd 10-19 | 10 | 10 | 10 | 10 | 100% |", default_part)
        self.assertNotIn("too few", default_part)
        self.assertIn("| PASS | kd 20-39 | 1 | 1 | 1 | 0 | 0% |", gap_part)
        self.assertIn("1 matured observation(s) for profile gap: too few to change a threshold", gap_part)

    def test_profile_and_page_type_are_stored(self):
        self.ship("alt", "2026-09-01", "PASS", "12", "--profile", "bofu", "--page-type", "alternatives")
        with open(self.env["SEO_OUTCOMES"]) as f:
            header, line = f.read().splitlines()
        cells = dict(zip(header.split("\t"), line.split("\t")))
        self.assertEqual((cells["profile"], cells["page_type"]), ("bofu", "alternatives"))

    def test_predict_refuses_an_unknown_profile_or_page_type(self):
        base = ("predict", "--keyword", "k", "--url", "/k", "--shipped", "2026-09-01", "--verdict", "PASS")
        self.assertEqual(self.out(*base, "--profile", "nope").returncode, 2)
        self.assertEqual(self.out(*base, "--page-type", "nope").returncode, 2)

    def test_old_tsv_without_the_new_columns_still_calibrates(self):
        old = ["kind", "keyword", "url", "day", "verdict", "kd", "volume", "weak", "position", "clicks", "impressions", "note"]
        rows = [
            ["predict", "legacy", "/legacy", "2026-09-01", "PASS", "12", "", "", "", "", "", ""],
            ["observe", "legacy", "", "2026-11-30", "", "", "", "", "4", "", "", ""],
        ]
        with open(self.env["SEO_OUTCOMES"], "w") as f:
            for r in [old, *rows]:
                f.write("\t".join(r) + "\n")
        table = self.out("calibrate", "--today", "2026-12-17").stdout
        self.assertIn("profile: default", table)
        self.assertIn("| PASS | kd 10-19 | 1 | 1 | 1 | 1 | 100% |", table)

    def test_new_rows_join_an_old_tsv_under_the_new_header(self):
        old = ["kind", "keyword", "url", "day", "verdict", "kd", "volume", "weak", "position", "clicks", "impressions", "note"]
        with open(self.env["SEO_OUTCOMES"], "w") as f:
            f.write("\t".join(old) + "\n" + "\t".join(["predict", "legacy", "/legacy", "2026-09-01", "PASS", "12", "", "", "", "", "", ""]) + "\n")
        self.ship("fresh", "2026-09-01", "PASS", "25", "--profile", "gap")
        table = self.out("calibrate", "--today", "2026-12-17").stdout
        self.assertIn("profile: default", table)
        self.assertIn("profile: gap", table)
        self.assertIn("| PASS | kd 10-19 | 1 | 1 | 0 | 0 | n/a |", table)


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


class DataDir(unittest.TestCase):
    def test_ledger_and_outcomes_default_to_the_data_folder(self):
        data = os.path.join(tempfile.mkdtemp(), "example.com")
        env = {k: v for k, v in os.environ.items() if k not in ("SEO_LEDGER", "SEO_OUTCOMES")}
        env.update({"SEO_DATA": data, "SEO_BUDGET_USD": "1.00"})
        here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        subprocess.run([sys.executable, os.path.join(here, "ledger.py"), "spend", "--tool", "t", "--usd", "0.01"], env=env, check=True, capture_output=True)
        subprocess.run([sys.executable, os.path.join(here, "outcomes.py"), "predict", "--keyword", "k", "--url", "https://example.com/k", "--shipped", "2026-12-17", "--verdict", "PASS"], env=env, check=True, capture_output=True)
        self.assertTrue(os.path.exists(os.path.join(data, "spend.tsv")))
        self.assertTrue(os.path.exists(os.path.join(data, "outcomes.tsv")))
