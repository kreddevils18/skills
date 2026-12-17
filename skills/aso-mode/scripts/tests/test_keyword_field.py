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


def pack(terms, name="Wishlyr Planner", subtitle="Pause before you spend", *flags):
    out = run("keyword_field.py", "--name", name, "--subtitle", subtitle, "--json", *flags, stdin=terms)
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)


def reasons(result):
    return {d["word"]: d["reason"] for d in result["dropped"]}


class Packing(unittest.TestCase):
    def test_words_are_joined_with_commas_and_no_spaces(self):
        result = pack("budget\nsavings\nimpulse\n")
        self.assertEqual(result["field"], "budget,savings,impulse")
        self.assertEqual(result["kept"], ["budget", "savings", "impulse"])
        self.assertEqual(result["length"], len(result["field"]))
        self.assertEqual(result["limit"], 100)

    def test_field_never_exceeds_the_limit(self):
        terms = "\n".join(f"keyword{i} extra{i}" for i in range(60))
        for limit in (10, 25, 57, 100, 250):
            with self.subTest(limit=limit):
                result = pack(terms, "X", "", "--limit", str(limit))
                self.assertLessEqual(len(result["field"]), limit)
                self.assertEqual(result["length"], len(result["field"]))
                self.assertEqual(result["limit"], limit)

    def test_field_that_fits_exactly_is_kept(self):
        result = pack("abcde\nfghij\n", "X", "", "--limit", "11")
        self.assertEqual(result["field"], "abcde,fghij")
        self.assertEqual(result["length"], 11)

    def test_one_character_over_the_limit_is_dropped_for_no_room(self):
        result = pack("abcde\nfghij\n", "X", "", "--limit", "10")
        self.assertEqual(result["field"], "abcde")
        self.assertEqual(reasons(result), {"fghij": "no room"})

    def test_a_shorter_later_word_still_fills_the_gap(self):
        result = pack("abcde\nfghijklmnop\nxyz\n", "X", "", "--limit", "10")
        self.assertEqual(result["field"], "abcde,xyz")
        self.assertEqual(reasons(result), {"fghijklmnop": "no room"})

    def test_a_single_word_longer_than_the_limit_is_dropped(self):
        result = pack("abcdefghijkl\n", "X", "", "--limit", "5")
        self.assertEqual(result["field"], "")
        self.assertEqual(result["length"], 0)
        self.assertEqual(reasons(result), {"abcdefghijkl": "no room"})

    def test_default_limit_is_one_hundred(self):
        terms = "\n".join(f"word{i:03d}" for i in range(40))
        result = pack(terms, "X", "")
        self.assertLessEqual(result["length"], 100)
        self.assertGreater(result["length"], 90)

    def test_order_follows_priority(self):
        result = pack("zebra\napple\nmango\n")
        self.assertEqual(result["kept"], ["zebra", "apple", "mango"])

    def test_priority_decides_who_gets_the_last_room(self):
        first = pack("aaaaa\nbbbbb\n", "X", "", "--limit", "5")
        second = pack("bbbbb\naaaaa\n", "X", "", "--limit", "5")
        self.assertEqual(first["kept"], ["aaaaa"])
        self.assertEqual(second["kept"], ["bbbbb"])

    def test_multi_word_candidates_are_split_into_words(self):
        result = pack("impulse control\nsavings goal\n")
        self.assertEqual(result["kept"], ["impulse", "control", "savings", "goal"])

    def test_candidates_are_lowercased(self):
        self.assertEqual(pack("Budget\nSAVINGS\n")["kept"], ["budget", "savings"])

    def test_punctuation_is_not_part_of_a_word(self):
        self.assertEqual(pack("budget, savings!\n")["kept"], ["budget", "savings"])

    def test_unicode_words_are_kept(self):
        self.assertEqual(pack("épargne\nBudgétaire\n")["kept"], ["épargne", "budgétaire"])

    def test_empty_input_gives_an_empty_field(self):
        result = pack("")
        self.assertEqual(result["field"], "")
        self.assertEqual(result["length"], 0)
        self.assertEqual(result["kept"], [])
        self.assertEqual(result["dropped"], [])


class Dropping(unittest.TestCase):
    def test_name_words_are_dropped(self):
        result = pack("planner\nbudget\n")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(reasons(result), {"planner": "in name/subtitle"})

    def test_subtitle_words_are_dropped(self):
        result = pack("spend\nbudget\n")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(reasons(result), {"spend": "in name/subtitle"})

    def test_name_and_subtitle_match_ignores_case(self):
        result = pack("WISHLYR\nPause\nbudget\n")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(reasons(result), {"wishlyr": "in name/subtitle", "pause": "in name/subtitle"})

    def test_name_and_subtitle_match_handles_unicode(self):
        result = pack("école\nbudget\n", "École Planner", "")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(reasons(result), {"école": "in name/subtitle"})

    def test_words_in_a_multi_word_candidate_are_judged_one_by_one(self):
        result = pack("planner budget\n")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(reasons(result), {"planner": "in name/subtitle"})

    def test_missing_subtitle_means_only_the_name_blocks(self):
        result = pack("spend\nplanner\n", "Wishlyr Planner", "")
        self.assertEqual(result["kept"], ["spend"])

    def test_stopwords_are_dropped(self):
        result = pack("a\nan\nand\nthe\nof\nfor\nwith\nto\nin\non\napp\napps\nbudget\n", "X", "")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(set(reasons(result).values()), {"stopword"})
        self.assertEqual(len(result["dropped"]), 12)

    def test_repeated_words_are_dropped_as_duplicates(self):
        result = pack("budget\nsavings\nbudget\nbudget tracker\n")
        self.assertEqual(result["kept"], ["budget", "savings", "tracker"])
        self.assertEqual(reasons(result), {"budget": "duplicate"})

    def test_a_duplicate_is_reported_once(self):
        result = pack("budget\nbudget\nbudget\n")
        self.assertEqual(result["dropped"], [{"word": "budget", "reason": "duplicate"}])

    def test_blank_lines_and_comments_are_ignored(self):
        result = pack("# priority list\n\nbudget\n   \n  # another note\nsavings\n")
        self.assertEqual(result["kept"], ["budget", "savings"])
        self.assertEqual(result["dropped"], [])


class Plurals(unittest.TestCase):
    def test_plural_of_a_kept_word_is_dropped(self):
        result = pack("budget\nbudgets\n")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(reasons(result), {"budgets": "plural of a kept word"})

    def test_es_plural_of_a_kept_word_is_dropped(self):
        result = pack("box\nboxes\n")
        self.assertEqual(result["kept"], ["box"])
        self.assertEqual(reasons(result), {"boxes": "plural of a kept word"})

    def test_singular_of_a_kept_plural_is_dropped(self):
        result = pack("budgets\nbudget\n")
        self.assertEqual(result["kept"], ["budgets"])
        self.assertEqual(reasons(result), {"budget": "plural of a kept word"})

    def test_pair_is_found_when_the_words_are_apart(self):
        result = pack("goal\nsavings\ngoals\n")
        self.assertEqual(result["kept"], ["goal", "savings"])
        self.assertEqual(reasons(result), {"goals": "plural of a kept word"})

    def test_priority_decides_which_form_stays(self):
        self.assertEqual(pack("budget\nbudgets\n")["kept"], ["budget"])
        self.assertEqual(pack("budgets\nbudget\n")["kept"], ["budgets"])

    def test_plural_of_a_name_word_is_dropped(self):
        result = pack("planners\nbudget\n")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(reasons(result), {"planners": "plural of a name/subtitle word"})

    def test_plural_of_a_subtitle_word_is_dropped(self):
        result = pack("spends\nbudget\n")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(reasons(result), {"spends": "plural of a name/subtitle word"})

    def test_singular_of_a_name_word_is_dropped(self):
        result = pack("planner\nbudget\n", "Wishlyr Planners", "")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(reasons(result), {"planner": "plural of a name/subtitle word"})

    def test_a_plural_dropped_for_room_does_not_block_its_singular(self):
        result = pack("budgets\nbudget\n", "X", "", "--limit", "6")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(reasons(result), {"budgets": "no room"})

    def test_words_that_only_end_in_s_are_kept(self):
        self.assertEqual(pack("bus\nsavings\nfocus\n")["kept"], ["bus", "savings", "focus"])

    def test_plural_pairs_key_is_gone(self):
        self.assertNotIn("plural_pairs", pack("budget\nbudgets\n"))

    def test_text_output_has_no_note_line(self):
        out = run("keyword_field.py", "--name", "X", stdin="budget\nbudgets\n")
        self.assertNotIn("note:", out.stdout)
        self.assertIn("| budgets | plural of a kept word |", out.stdout)


class ShortWords(unittest.TestCase):
    def test_words_of_two_characters_or_fewer_are_dropped(self):
        result = pack("ab\ny\nbudget\n", "Wishlyr", "")
        self.assertEqual(result["kept"], ["budget"])
        self.assertEqual(reasons(result), {"ab": "two characters or fewer", "y": "two characters or fewer"})

    def test_three_character_words_are_kept(self):
        self.assertEqual(pack("abc\nbudget\n", "X", "")["kept"], ["abc", "budget"])

    def test_stopwords_keep_their_own_reason(self):
        result = pack("to\nin\nbudget\n", "X", "")
        self.assertEqual(set(reasons(result).values()), {"stopword"})

    def test_length_counts_characters_not_bytes(self):
        self.assertEqual(pack("\u00e9t\nbudget\n", "X", "")["kept"], ["budget"])


class Bytes(unittest.TestCase):
    CJK = ["".join(chr(0x4E00 + i * 10 + j) for j in range(5)) for i in range(8)]

    def test_cjk_field_that_fits_in_characters_fails_in_bytes(self):
        result = pack("\n".join(self.CJK))
        self.assertEqual(len(result["kept"]), 6)
        self.assertEqual(result["length"], 6 * 15 + 5)
        self.assertLessEqual(result["length"], 100)
        self.assertLess(len(result["field"]), 50)
        self.assertEqual(reasons(result), {self.CJK[6]: "no room", self.CJK[7]: "no room"})

    def test_vietnamese_word_does_not_fit_by_bytes_though_it_fits_by_characters(self):
        result = pack("ti\u1ebft\nki\u1ec7m\n", "X", "", "--limit", "12")
        self.assertEqual(result["kept"], ["ti\u1ebft"])
        self.assertEqual(reasons(result), {"ki\u1ec7m": "no room"})
        self.assertLessEqual(len("ti\u1ebft,ki\u1ec7m"), 12)

    def test_field_that_fits_in_bytes_is_kept(self):
        result = pack("ti\u1ebft\nki\u1ec7m\n", "X", "", "--limit", "13")
        self.assertEqual(result["field"], "ti\u1ebft,ki\u1ec7m")
        self.assertEqual(result["length"], 13)

    def test_packed_field_never_exceeds_the_limit_in_bytes(self):
        terms = "\n".join(self.CJK + ["ti\u1ebft", "ki\u1ec7m", "budget"])
        for limit in (10, 33, 64, 100):
            with self.subTest(limit=limit):
                result = pack(terms, "X", "", "--limit", str(limit))
                self.assertLessEqual(len(result["field"].encode("utf-8")), limit)
                self.assertEqual(result["length"], len(result["field"].encode("utf-8")))

    def test_unit_is_bytes(self):
        self.assertEqual(pack("budget\n")["unit"], "bytes")


class Output(unittest.TestCase):
    def test_json_shape(self):
        result = pack("planner\nbudget\n")
        self.assertEqual(set(result), {"field", "length", "limit", "unit", "kept", "dropped"})
        self.assertEqual(result["dropped"], [{"word": "planner", "reason": "in name/subtitle"}])

    def test_text_output_shows_field_length_and_dropped_table(self):
        out = run("keyword_field.py", "--name", "Wishlyr Planner", "--limit", "50", stdin="planner\nbudget\nthe\n")
        self.assertEqual(out.returncode, 0)
        self.assertIn("field: budget", out.stdout)
        self.assertIn("length: 6/50 bytes", out.stdout)
        self.assertIn("| word | reason |", out.stdout)
        self.assertIn("| planner | in name/subtitle |", out.stdout)
        self.assertIn("| the | stopword |", out.stdout)

    def test_text_output_without_drops_has_no_table(self):
        out = run("keyword_field.py", "--name", "X", stdin="budget\n")
        self.assertNotIn("| word | reason |", out.stdout)

    def test_terms_file_argument_is_read(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("budget\nsavings\n")
        try:
            out = run("keyword_field.py", f.name, "--name", "X", "--json")
        finally:
            os.unlink(f.name)
        self.assertEqual(out.returncode, 0)
        self.assertEqual(json.loads(out.stdout)["kept"], ["budget", "savings"])


class BadInput(unittest.TestCase):
    def test_missing_terms_file_is_refused(self):
        self.assertEqual(run("keyword_field.py", "/nonexistent/terms.txt", "--name", "X").returncode, 2)

    def test_missing_name_is_refused(self):
        self.assertEqual(run("keyword_field.py", stdin="budget\n").returncode, 2)

    def test_zero_limit_is_refused(self):
        self.assertEqual(run("keyword_field.py", "--name", "X", "--limit", "0", stdin="budget\n").returncode, 2)

    def test_non_numeric_limit_is_refused(self):
        self.assertEqual(run("keyword_field.py", "--name", "X", "--limit", "many", stdin="budget\n").returncode, 2)


if __name__ == "__main__":
    unittest.main()
