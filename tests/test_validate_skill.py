import tempfile
import unittest
from pathlib import Path

from scripts.validate_skill import SKILL, validate


class SkillValidationTests(unittest.TestCase):
    def check(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "research-critique-resolve" / "SKILL.md"
            path.parent.mkdir()
            path.write_text(text, encoding="utf-8")
            return validate(path)

    def test_canonical(self):
        self.assertEqual(validate(SKILL), [])

    def test_no_frontmatter(self):
        self.assertTrue(self.check("# Instructions"))

    def test_wrong_name(self):
        self.assertTrue(self.check("---\nname: other-skill\ndescription: Test\n---\nBody"))

    def test_missing_description(self):
        self.assertTrue(self.check("---\nname: research-critique-resolve\n---\nBody"))

    def test_duplicate_field(self):
        self.assertTrue(self.check(
            "---\nname: research-critique-resolve\n"
            "description: Test\ndescription: Duplicate\n---\nBody"
        ))

    def test_empty_body(self):
        self.assertTrue(self.check(
            "---\nname: research-critique-resolve\ndescription: Test\n---\n"
        ))


if __name__ == "__main__":
    unittest.main()
