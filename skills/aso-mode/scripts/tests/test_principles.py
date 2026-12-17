import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
STORE = [
    "demand-before-metadata", "the-store-is-the-spec", "one-word-one-slot", "win-the-first-screen",
    "test-one-variable", "play-by-store-rules", "price-before-you-pull", "measure-with-the-lag",
    "verify-on-the-live-listing",
]
PATH = re.compile(r"`((?:scripts|playbooks|principles|references)/[\w./-]+)`")


def evidence(name):
    text = open(os.path.join(SKILL, "principles", f"{name}.md"), encoding="utf-8").read()
    if "\n## Evidence\n" not in text:
        return None
    return [l[2:] for l in text.split("\n## Evidence\n", 1)[1].splitlines() if l.startswith("- ")]


class Evidence(unittest.TestCase):
    def test_every_store_principle_has_an_evidence_section(self):
        missing = [n for n in STORE if not evidence(n)]
        self.assertEqual(missing, [], "add a ## Evidence section with Source, Not proven and Tested by lines")

    def test_every_source_line_names_a_url_or_the_operator(self):
        for name in STORE:
            for line in evidence(name) or []:
                if line.startswith("Source:"):
                    with self.subTest(principle=name, line=line[:60]):
                        self.assertTrue("https://" in line or "operator" in line, "a Source line needs a URL")

    def test_every_unproven_claim_says_how_it_is_tested(self):
        for name in STORE:
            for line in evidence(name) or []:
                if line.startswith("Not proven:"):
                    with self.subTest(principle=name, line=line[:60]):
                        self.assertRegex(line, r"Tested by:|Check:", "say which check would prove or refute it")

    def test_every_check_named_in_evidence_exists(self):
        for name in STORE:
            for line in evidence(name) or []:
                for path in PATH.findall(line):
                    with self.subTest(principle=name, path=path):
                        self.assertTrue(os.path.exists(os.path.join(SKILL, path)), path)


if __name__ == "__main__":
    unittest.main()
