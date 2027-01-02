import tempfile
import unittest
from pathlib import Path

from validate_readers import story_word_count, validate_file


class ReaderValidatorTests(unittest.TestCase):
    def test_word_count_handles_contractions(self):
        self.assertEqual(story_word_count("Mia's bag is red. Don't run!"), 5)

    def test_valid_reader(self):
        story = " ".join(["Mia", "has", "a", "red", "bag"] * 10)
        content = f"""## SER-0001 — Test Reader

**Level:** L0

{story}

**Comprehension Check**

1. Question one?
   - A. One
   - B. Two
   - C. Three
2. Question two?
   - A. One
   - B. Two
   - C. Three
3. Question three?
   - A. One
   - B. Two
   - C. Three

**Answer Key:** 1-A, 2-B, 3-C
"""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reader.md"
            path.write_text(content, encoding="utf-8")
            errors, warnings = validate_file(path)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_missing_answer_key_fails(self):
        content = "## SER-0001 — Test\n\n**Level:** L0\n\n" + "word " * 55 + "\n\n**Comprehension Check**\n\n1. Q\n2. Q\n3. Q\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reader.md"
            path.write_text(content, encoding="utf-8")
            errors, _ = validate_file(path)
        self.assertTrue(any("missing answer key" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
