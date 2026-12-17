import copy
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


APP_STORE = {
    "store": "app_store",
    "brand_terms": ["Wishlyr"],
    "competitors": ["Rival"],
    "locales": {
        "en-US": {
            "name": "Wishlyr Planner",
            "subtitle": "Pause before you spend",
            "keywords": "budget,savings,impulse,tracker",
            "promotional_text": "Pause before every purchase.",
            "description": "Wishlyr helps you wait before buying.",
            "whats_new": "Bug fixes.",
        }
    },
}

PLAY = {
    "store": "google_play",
    "brand_terms": ["YNAB"],
    "competitors": ["Rival"],
    "locales": {
        "en-US": {
            "title": "Wishlyr Planner",
            "short_description": "Pause before you spend and save more",
            "full_description": "Wishlyr helps you wait before buying. Add a wish, set a timer, decide later.",
        }
    },
}


def listing(base, locale="en-US", **fields):
    data = copy.deepcopy(base)
    data["locales"][locale].update(fields)
    return data


def check(data, *flags):
    out = run("metadata.py", "--json", *flags, stdin=json.dumps(data))
    issues = json.loads(out.stdout)["issues"] if out.stdout.strip() else []
    return out.returncode, issues


def hits(issues, field, severity=None, text=None):
    return [
        i for i in issues
        if i["field"] == field
        and (severity is None or i["severity"] == severity)
        and (text is None or text in i["message"])
    ]


class CleanListings(unittest.TestCase):
    def test_clean_app_store_listing_passes(self):
        code, issues = check(APP_STORE)
        self.assertEqual((code, issues), (0, []))

    def test_clean_play_listing_passes(self):
        code, issues = check(PLAY)
        self.assertEqual((code, issues), (0, []))

    def test_missing_fields_are_skipped(self):
        data = {"store": "app_store", "locales": {"de-DE": {"name": "Wishlyr"}}}
        self.assertEqual(check(data), (0, []))

    def test_default_output_is_a_markdown_table_with_summary(self):
        out = run("metadata.py", stdin=json.dumps(listing(APP_STORE, name="N" * 31)))
        self.assertEqual(out.returncode, 1)
        self.assertIn("| severity | locale | field | message |", out.stdout)
        self.assertIn("| error | en-US | name |", out.stdout)
        self.assertIn("1 error(s), 0 warning(s)", out.stdout)

    def test_clean_default_output_reports_zero(self):
        out = run("metadata.py", stdin=json.dumps(APP_STORE))
        self.assertIn("0 error(s), 0 warning(s)", out.stdout)

    def test_json_shape(self):
        out = run("metadata.py", "--json", stdin=json.dumps(listing(APP_STORE, description="D" * 4001, subtitle="Planner again")))
        body = json.loads(out.stdout)
        self.assertEqual(set(body), {"errors", "warnings", "issues"})
        self.assertEqual(body["errors"], 1)
        self.assertEqual(body["warnings"], 1)
        self.assertEqual(set(body["issues"][0]), {"severity", "locale", "field", "message"})

    def test_locale_is_named_in_each_issue(self):
        data = listing(APP_STORE)
        data["locales"]["de-DE"] = {"name": "N" * 31}
        _, issues = check(data)
        self.assertEqual([i["locale"] for i in issues], ["de-DE"])


class AppStoreLimits(unittest.TestCase):
    LIMITS = {
        "name": 30, "subtitle": 30, "keywords": 100,
        "promotional_text": 170, "description": 4000, "whats_new": 4000,
    }

    def test_each_field_over_its_limit_is_an_error(self):
        for field, limit in self.LIMITS.items():
            with self.subTest(field=field):
                text = ",".join(["q"] * 51)[: limit + 1] if field == "keywords" else "x" * (limit + 1)
                unit = "bytes" if field == "keywords" else "characters"
                code, issues = check(listing(APP_STORE, **{field: text}))
                self.assertEqual(code, 1)
                self.assertTrue(hits(issues, field, "error", f"{limit + 1} {unit}, limit {limit}"))

    def test_each_field_at_its_limit_passes(self):
        for field, limit in self.LIMITS.items():
            with self.subTest(field=field):
                text = "".join("qz"[i % 2] for i in range(limit)) if field != "keywords" else ",".join(f"k{i}" for i in range(40))[:limit]
                _, issues = check(listing(APP_STORE, **{field: text}))
                self.assertFalse(hits(issues, field, "error"))

    def test_characters_are_counted_not_bytes(self):
        code, issues = check(listing(APP_STORE, name="é" * 30, subtitle="ü" * 30))
        self.assertFalse(hits(issues, "name", "error"))
        self.assertFalse(hits(issues, "subtitle", "error"))


class AppStoreKeywordField(unittest.TestCase):
    def test_keyword_field_is_limited_in_bytes_not_characters(self):
        text = ",".join(["\u4e88\u7b97\u7ba1\u7406"] * 8)
        self.assertLessEqual(len(text), 100)
        self.assertGreater(len(text.encode("utf-8")), 100)
        code, issues = check(listing(APP_STORE, keywords=text))
        self.assertEqual(code, 1)
        self.assertTrue(hits(issues, "keywords", "error", f"{len(text.encode('utf-8'))} bytes, limit 100"))

    def test_non_latin_keyword_field_within_the_byte_limit_passes(self):
        text = ",".join("".join(chr(0x4E00 + i * 3 + j) for j in range(3)) for i in range(10))
        self.assertEqual(len(text.encode("utf-8")), 10 * 9 + 9)
        _, issues = check(listing(APP_STORE, keywords=text))
        self.assertFalse(hits(issues, "keywords", "error"))

    def test_other_fields_still_count_characters(self):
        _, issues = check(listing(APP_STORE, name="\u4e88" * 30, promotional_text="\u4e88" * 170))
        self.assertFalse(hits(issues, "name", "error"))
        self.assertFalse(hits(issues, "promotional_text", "error"))

    def test_terms_of_two_characters_or_fewer_warn(self):
        for term in ("ab", "x", "go"):
            with self.subTest(term=term):
                _, issues = check(listing(APP_STORE, keywords=f"budget,{term}"))
                self.assertTrue(hits(issues, "keywords", "warn", f'"{term}" is two characters or fewer'))

    def test_terms_of_three_characters_do_not_warn(self):
        _, issues = check(listing(APP_STORE, keywords="budget,abc"))
        self.assertFalse(hits(issues, "keywords", text="two characters"))

    def test_plural_of_a_word_in_the_field_warns_once(self):
        _, issues = check(listing(APP_STORE, keywords="budget,savings,budgets"))
        found = hits(issues, "keywords", "warn", "singular and plural")
        self.assertEqual(len(found), 1)
        self.assertIn('"budget"', found[0]["message"])

    def test_es_plural_in_the_field_warns(self):
        _, issues = check(listing(APP_STORE, keywords="box,boxes"))
        self.assertTrue(hits(issues, "keywords", "warn", "singular and plural"))

    def test_plural_of_a_name_word_warns(self):
        _, issues = check(listing(APP_STORE, keywords="planners,savings"))
        self.assertTrue(hits(issues, "keywords", "warn", "singular and plural"))

    def test_plural_of_a_subtitle_word_warns(self):
        _, issues = check(listing(APP_STORE, keywords="spends,savings"))
        self.assertTrue(hits(issues, "keywords", "warn", "singular and plural"))

    def test_singular_of_a_name_word_warns(self):
        _, issues = check(listing(APP_STORE, name="Wishlyr Planners", keywords="planner,savings"))
        self.assertTrue(hits(issues, "keywords", "warn", "singular and plural"))

    def test_plural_match_ignores_case(self):
        _, issues = check(listing(APP_STORE, keywords="Budget,BUDGETS"))
        self.assertTrue(hits(issues, "keywords", "warn", "singular and plural"))

    def test_words_that_only_end_in_s_do_not_warn_as_plurals(self):
        _, issues = check(listing(APP_STORE, keywords="bus,savings,focus"))
        self.assertFalse(hits(issues, "keywords", text="singular and plural"))

    def test_space_after_comma_warns(self):
        _, issues = check(listing(APP_STORE, keywords="budget, savings"))
        self.assertTrue(hits(issues, "keywords", "warn", "space next to a comma"))

    def test_space_before_comma_warns(self):
        _, issues = check(listing(APP_STORE, keywords="budget ,savings"))
        self.assertTrue(hits(issues, "keywords", "warn", "space next to a comma"))

    def test_tight_commas_do_not_warn(self):
        _, issues = check(listing(APP_STORE, keywords="budget,savings"))
        self.assertEqual(issues, [])

    def test_a_space_inside_a_term_is_fine(self):
        _, issues = check(listing(APP_STORE, keywords="no buy,savings"))
        self.assertFalse(hits(issues, "keywords", text="space next to a comma"))

    def test_empty_term_warns(self):
        _, issues = check(listing(APP_STORE, keywords="budget,,savings"))
        self.assertTrue(hits(issues, "keywords", "warn", "empty term"))

    def test_trailing_comma_is_an_empty_term(self):
        _, issues = check(listing(APP_STORE, keywords="budget,savings,"))
        self.assertTrue(hits(issues, "keywords", "warn", "empty term"))

    def test_duplicate_term_warns_once(self):
        _, issues = check(listing(APP_STORE, keywords="budget,savings,Budget,budget"))
        found = hits(issues, "keywords", "warn", "duplicate term")
        self.assertEqual(len(found), 1)
        self.assertIn("budget", found[0]["message"])

    def test_distinct_terms_do_not_warn_as_duplicates(self):
        _, issues = check(listing(APP_STORE, keywords="budget,budgets"))
        self.assertFalse(hits(issues, "keywords", text="duplicate"))

    def test_word_already_in_name_warns(self):
        _, issues = check(listing(APP_STORE, keywords="planner,savings"))
        self.assertTrue(hits(issues, "keywords", "warn", '"planner" is already in the name'))

    def test_word_already_in_subtitle_warns(self):
        _, issues = check(listing(APP_STORE, keywords="spend,savings"))
        self.assertTrue(hits(issues, "keywords", "warn", '"spend" is already in the subtitle'))

    def test_overlap_match_ignores_case_and_handles_unicode(self):
        data = listing(APP_STORE, name="École Planner", subtitle="Pause", keywords="ÉCOLE,savings")
        _, issues = check(data)
        self.assertTrue(hits(issues, "keywords", "warn", '"école" is already in the name'))

    def test_overlap_inside_a_multi_word_term_warns(self):
        _, issues = check(listing(APP_STORE, keywords="planner tool,savings"))
        self.assertTrue(hits(issues, "keywords", "warn", '"planner"'))

    def test_wasted_words_warn(self):
        for word in ("app", "apps", "game", "games", "iphone", "ipad", "free"):
            with self.subTest(word=word):
                _, issues = check(listing(APP_STORE, keywords=f"budget,{word}"))
                self.assertTrue(hits(issues, "keywords", "warn", f'"{word}" wastes characters'))

    def test_words_that_only_contain_a_wasted_word_do_not_warn(self):
        _, issues = check(listing(APP_STORE, keywords="freedom,happy,iphones"))
        self.assertFalse(hits(issues, "keywords", text="wastes"))

    def test_keyword_rules_do_not_run_on_play(self):
        data = {"store": "google_play", "locales": {"en-US": {"title": "Wishlyr"}}}
        self.assertEqual(check(data), (0, []))


class AppStoreSubtitle(unittest.TestCase):
    def test_word_repeated_from_name_warns(self):
        _, issues = check(listing(APP_STORE, subtitle="Planner for impulse buys"))
        self.assertTrue(hits(issues, "subtitle", "warn", '"planner" repeats a word from the name'))

    def test_repeat_ignores_case(self):
        _, issues = check(listing(APP_STORE, subtitle="WISHLYR for calm spending"))
        self.assertTrue(hits(issues, "subtitle", "warn", "wishlyr"))

    def test_shared_stopword_is_not_a_repeat(self):
        _, issues = check(listing(APP_STORE, name="The Wishlyr", subtitle="The pause before you spend"))
        self.assertFalse(hits(issues, "subtitle", text="repeats"))

    def test_distinct_subtitle_passes(self):
        _, issues = check(listing(APP_STORE, subtitle="Pause before you spend"))
        self.assertEqual(issues, [])


class Competitors(unittest.TestCase):
    def test_competitor_in_any_app_store_field_is_an_error(self):
        for field in ("name", "subtitle", "keywords", "promotional_text", "description", "whats_new"):
            with self.subTest(field=field):
                code, issues = check(listing(APP_STORE, **{field: "Better than Rival"}))
                self.assertEqual(code, 1)
                self.assertTrue(hits(issues, field, "error", 'competitor name "Rival"'))

    def test_competitor_in_any_play_field_is_an_error(self):
        for field in ("title", "short_description", "full_description"):
            with self.subTest(field=field):
                code, issues = check(listing(PLAY, **{field: "Better than rival"}))
                self.assertEqual(code, 1)
                self.assertTrue(hits(issues, field, "error", 'competitor name "Rival"'))

    def test_multi_word_competitor_matches_in_order(self):
        data = listing(APP_STORE, description="A calmer Big Spender experience")
        data["competitors"] = ["Big Spender"]
        _, issues = check(data)
        self.assertTrue(hits(issues, "description", "error"))

    def test_competitor_inside_a_longer_word_is_not_a_match(self):
        _, issues = check(listing(APP_STORE, description="The arrivals board"))
        self.assertEqual(issues, [])

    def test_no_competitor_passes(self):
        self.assertEqual(check(listing(APP_STORE, description="Wait before buying."))[0], 0)


class AppStorePriceTerms(unittest.TestCase):
    TERMS = {
        "free": "Free budget",
        "sale": "Sale tracker",
        "discount": "Discount finder",
        "% off": "50% off planner",
        "$": "Planner for $5",
        "€": "Planner for 5€",
        "£": "Planner for £5",
    }
    CLAIMS = {"best": "Best planner", "#1": "#1 planner"}

    def test_ranking_claims_warn_as_claims_not_prices(self):
        for label, text in self.CLAIMS.items():
            for field in ("name", "subtitle"):
                with self.subTest(term=label, field=field):
                    code, issues = check(listing(APP_STORE, **{field: text}))
                    self.assertEqual(code, 0)
                    self.assertTrue(hits(issues, field, "warn", f'"{label}" is a ranking claim'))
                    self.assertFalse(hits(issues, field, text="price or promo"))

    def test_each_term_in_name_warns(self):
        for label, text in self.TERMS.items():
            with self.subTest(term=label):
                code, issues = check(listing(APP_STORE, name=text))
                self.assertEqual(code, 0)
                self.assertTrue(hits(issues, "name", "warn", f'"{label}" is a price or promo term'))

    def test_each_term_in_subtitle_warns(self):
        for label, text in self.TERMS.items():
            with self.subTest(term=label):
                _, issues = check(listing(APP_STORE, subtitle=text))
                self.assertTrue(hits(issues, "subtitle", "warn", f'"{label}" is a price or promo term'))

    def test_percent_off_with_space_warns(self):
        _, issues = check(listing(APP_STORE, subtitle="Save 50 % off today"))
        self.assertTrue(hits(issues, "subtitle", "warn", '"% off"'))

    def test_words_that_contain_a_term_do_not_warn(self):
        _, issues = check(listing(APP_STORE, name="Freedom Planner", subtitle="Bestie for calm spending"))
        self.assertEqual(issues, [])

    def test_terms_are_allowed_in_the_description(self):
        _, issues = check(listing(APP_STORE, description="Free to start. #1 in calm. Save $5 per month."))
        self.assertEqual(issues, [])

    def test_strict_turns_the_warning_into_a_failure(self):
        data = listing(APP_STORE, name="Free Planner")
        self.assertEqual(check(data)[0], 0)
        self.assertEqual(check(data, "--strict")[0], 1)


class PlayLimits(unittest.TestCase):
    LIMITS = {"title": 30, "short_description": 80, "full_description": 4000}

    def test_each_field_over_its_limit_is_an_error(self):
        for field, limit in self.LIMITS.items():
            with self.subTest(field=field):
                text = "".join("qz"[i % 2] for i in range(limit + 1))
                code, issues = check(listing(PLAY, **{field: text}))
                self.assertEqual(code, 1)
                self.assertTrue(hits(issues, field, "error", f"limit {limit}"))

    def test_each_field_at_its_limit_passes(self):
        for field, limit in self.LIMITS.items():
            with self.subTest(field=field):
                text = "".join("qz"[i % 2] for i in range(limit))
                _, issues = check(listing(PLAY, **{field: text}))
                self.assertFalse(hits(issues, field, "error"))


class PlayTitleAndShort(unittest.TestCase):
    def test_emoji_in_title_is_an_error(self):
        for char in ("\U0001F4B0", "✨", "\U0001F004"):
            with self.subTest(char=char):
                code, issues = check(listing(PLAY, title=f"Wishlyr {char}"))
                self.assertEqual(code, 1)
                self.assertTrue(hits(issues, "title", "error", "emoji"))

    def test_emoji_in_short_description_is_a_warning(self):
        code, issues = check(listing(PLAY, short_description="Pause before you spend \U0001F4B0"))
        self.assertEqual(code, 0)
        self.assertTrue(hits(issues, "short_description", "warn", "emoji"))

    def test_accented_and_symbol_text_is_not_emoji(self):
        _, issues = check(listing(PLAY, title="Café Planner", short_description="Plan: save, spend, repeat (calmly)"))
        self.assertEqual(issues, [])

    def test_all_caps_word_in_title_is_an_error(self):
        code, issues = check(listing(PLAY, title="Wishlyr SAVER"))
        self.assertEqual(code, 1)
        self.assertTrue(hits(issues, "title", "error", '"SAVER" is in ALL CAPS'))

    def test_two_letter_caps_word_counts(self):
        _, issues = check(listing(PLAY, title="Wishlyr AI"))
        self.assertTrue(hits(issues, "title", "error", '"AI"'))

    def test_all_caps_word_in_short_description_is_a_warning(self):
        code, issues = check(listing(PLAY, short_description="Pause before you SPEND"))
        self.assertEqual(code, 0)
        self.assertTrue(hits(issues, "short_description", "warn", '"SPEND"'))

    def test_brand_term_in_caps_is_allowed(self):
        _, issues = check(listing(PLAY, title="YNAB Planner", short_description="Works like YNAB for calm spending"))
        self.assertEqual(issues, [])

    def test_brand_term_match_ignores_case(self):
        data = listing(PLAY, title="NASA Planner")
        data["brand_terms"] = ["Nasa"]
        self.assertEqual(check(data), (0, []))

    def test_single_capital_letter_and_title_case_are_fine(self):
        _, issues = check(listing(PLAY, title="Wishlyr A Planner", short_description="I Pause Before I Spend"))
        self.assertEqual(issues, [])

    POLICY = {
        "#1": ("Wishlyr #1 Planner", "The #1 way to pause"),
        "number one": ("Number One Planner", "Number one way to pause"),
        "app of the year": ("App Of The Year Planner", "App of the year pick"),
        "best of play": ("Best Of Play Planner", "Best of Play pick"),
        "popular": ("Popular Planner", "Popular way to pause"),
        "editor's choice": ("Editor's Choice Planner", "An editor’s choice pick"),
        "new": ("New Planner", "New way to pause"),
        "% off": ("Planner 50% off", "Save 10 % off today"),
        "cash back": ("Planner Cash Back", "$50 cashback on pausing"),
        "free for a limited time": ("Free for limited time", "Free for a limited time only"),
    }
    GUIDANCE = {
        "best": ("Best Planner", "Best way to pause"),
        "top": ("Top Planner", "Top way to pause"),
        "free": ("Free Planner", "Free way to pause"),
        "sale": ("Sale Planner", "Sale on pausing"),
        "discount": ("Discount Planner", "Discount on pausing"),
        "million downloads": ("Million Downloads Planner", "Over a million downloads"),
    }

    def test_policy_terms_in_title_are_errors(self):
        for label, (title, _) in self.POLICY.items():
            with self.subTest(term=label):
                code, issues = check(listing(PLAY, title=title))
                self.assertEqual(code, 1)
                self.assertTrue(hits(issues, "title", "error", f'"{label}" is a ranking or promo term (Play metadata policy)'))

    def test_policy_terms_in_short_description_are_warnings(self):
        for label, (_, short) in self.POLICY.items():
            with self.subTest(term=label):
                code, issues = check(listing(PLAY, short_description=short))
                self.assertEqual(code, 0)
                self.assertTrue(hits(issues, "short_description", "warn", f'"{label}" is a ranking or promo term'))

    def test_guidance_words_only_warn_even_in_title(self):
        for label, (title, short) in self.GUIDANCE.items():
            with self.subTest(term=label):
                code, issues = check(listing(PLAY, title=title, short_description=short))
                self.assertEqual(code, 0)
                for field in ("title", "short_description"):
                    self.assertTrue(hits(issues, field, "warn", f'"{label}" is a word Google advises against'))
                self.assertFalse(hits(issues, "title", "error"))

    def test_words_that_contain_a_promo_term_do_not_warn(self):
        _, issues = check(listing(PLAY, title="Desktop Newsroom", short_description="Freedom from impulse sales pressure"))
        self.assertEqual(issues, [])

    def test_play_checks_do_not_apply_to_the_play_full_description(self):
        _, issues = check(listing(PLAY, full_description="Free and best. NEW \U0001F4B0 #1 top pick."))
        self.assertEqual(issues, [])

    def test_app_store_name_is_not_held_to_play_caps_rule(self):
        _, issues = check(listing(APP_STORE, name="Wishlyr AI"))
        self.assertEqual(issues, [])


class PlayDescriptionStuffing(unittest.TestCase):
    def test_word_repeated_over_the_limit_warns(self):
        code, issues = check(listing(PLAY, full_description=" ".join(["budget"] * 6) + " and more words"))
        self.assertEqual(code, 0)
        self.assertTrue(hits(issues, "full_description", "warn", '"budget" appears 6 times'))

    def test_word_repeated_at_the_limit_passes(self):
        _, issues = check(listing(PLAY, full_description=" ".join(["budget"] * 5) + " and more words"))
        self.assertEqual(issues, [])

    def test_max_repeats_flag_moves_the_limit(self):
        data = listing(PLAY, full_description=" ".join(["budget"] * 6))
        self.assertTrue(hits(check(data)[1], "full_description"))
        self.assertEqual(check(data, "--max-repeats", "6")[1], [])
        self.assertTrue(hits(check(data, "--max-repeats", "2")[1], "full_description"))

    def test_stopwords_may_repeat(self):
        _, issues = check(listing(PLAY, full_description=" ".join(["the", "and", "of", "app"] * 10)))
        self.assertEqual(issues, [])

    def test_counting_ignores_case_and_punctuation(self):
        text = "Budget, budget! BUDGET. Budget? budget; Budget"
        _, issues = check(listing(PLAY, full_description=text))
        self.assertTrue(hits(issues, "full_description", "warn", '"budget" appears 6 times'))

    def test_unicode_words_are_counted(self):
        text = " ".join(["épargne"] * 6)
        _, issues = check(listing(PLAY, full_description=text))
        self.assertTrue(hits(issues, "full_description", "warn", '"épargne"'))

    def test_app_store_description_is_not_checked_for_stuffing(self):
        _, issues = check(listing(APP_STORE, description=" ".join(["budget"] * 20)))
        self.assertEqual(issues, [])


class ExitCodes(unittest.TestCase):
    def test_warning_alone_exits_zero(self):
        self.assertEqual(check(listing(APP_STORE, keywords="budget, savings"))[0], 0)

    def test_warning_with_strict_exits_one(self):
        self.assertEqual(check(listing(APP_STORE, keywords="budget, savings"), "--strict")[0], 1)

    def test_clean_listing_with_strict_exits_zero(self):
        self.assertEqual(check(APP_STORE, "--strict")[0], 0)

    def test_error_exits_one(self):
        self.assertEqual(check(listing(APP_STORE, name="N" * 31))[0], 1)

    def test_file_argument_is_read(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(APP_STORE, f)
        try:
            out = run("metadata.py", f.name)
        finally:
            os.unlink(f.name)
        self.assertEqual(out.returncode, 0)
        self.assertIn("0 error(s), 0 warning(s)", out.stdout)

    def test_missing_file_is_refused(self):
        self.assertEqual(run("metadata.py", "/nonexistent/listing.json").returncode, 2)

    def test_invalid_json_is_refused(self):
        self.assertEqual(run("metadata.py", stdin="{not json").returncode, 2)

    def test_missing_store_is_refused(self):
        data = copy.deepcopy(APP_STORE)
        del data["store"]
        self.assertEqual(run("metadata.py", stdin=json.dumps(data)).returncode, 2)

    def test_unknown_store_is_refused(self):
        data = copy.deepcopy(APP_STORE)
        data["store"] = "windows_store"
        self.assertEqual(run("metadata.py", stdin=json.dumps(data)).returncode, 2)

    def test_unknown_field_is_refused(self):
        data = listing(APP_STORE, tagline="Hello")
        out = run("metadata.py", stdin=json.dumps(data))
        self.assertEqual(out.returncode, 2)
        self.assertIn("tagline", out.stderr)

    def test_app_store_field_in_a_play_listing_is_refused(self):
        self.assertEqual(run("metadata.py", stdin=json.dumps(listing(PLAY, subtitle="Hi"))).returncode, 2)

    def test_play_field_in_an_app_store_listing_is_refused(self):
        self.assertEqual(run("metadata.py", stdin=json.dumps(listing(APP_STORE, title="Hi"))).returncode, 2)

    def test_non_string_field_is_refused(self):
        self.assertEqual(run("metadata.py", stdin=json.dumps(listing(APP_STORE, name=5))).returncode, 2)

    def test_missing_locales_is_refused(self):
        self.assertEqual(run("metadata.py", stdin=json.dumps({"store": "app_store"})).returncode, 2)

    def test_top_level_list_is_refused(self):
        self.assertEqual(run("metadata.py", stdin="[]").returncode, 2)


if __name__ == "__main__":
    unittest.main()
