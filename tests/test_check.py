import importlib.util
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("check", Path(__file__).resolve().parent.parent / "scripts" / "check.py")
check = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check)


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "assets").mkdir()
        (self.root / "assets" / "ok.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"/>\n')

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        (self.root / name).write_text(text, encoding="utf-8")
        return name

    def test_links_that_resolve_pass(self):
        name = self.write(
            "README.md",
            '[ok](assets/ok.svg) [web](https://example.com) [anchor](#top)\n'
            '<img src="assets/ok.svg"> <source srcset="assets/ok.svg">\n',
        )
        self.assertEqual(check.check_links(self.root, [name]), [])

    def test_broken_links_fail(self):
        name = self.write("README.md", '[gone](assets/missing.svg)\n<img src="nope.png">\n')
        problems = check.check_links(self.root, [name])
        self.assertEqual(len(problems), 2)
        self.assertIn("missing.svg", problems[0])

    def test_malformed_svg_fails(self):
        self.write("bad.svg", "<svg><g></svg>\n")
        self.assertEqual(check.check_svgs(self.root, ["assets/ok.svg"]), [])
        self.assertEqual(len(check.check_svgs(self.root, ["bad.svg"])), 1)

    def test_missing_final_newline_fails(self):
        good = self.write("good.md", "text\n")
        bad = self.write("bad.md", "text")
        self.assertEqual(check.check_final_newline(self.root, [good, bad]), ["bad.md: no newline at end of file"])


if __name__ == "__main__":
    unittest.main()
