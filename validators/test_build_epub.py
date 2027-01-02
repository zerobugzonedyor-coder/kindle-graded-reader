import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from validate_epub import validate_epub


class EpubBuilderTests(unittest.TestCase):
    def test_builds_epub_from_reader_batch(self):
        root = Path(__file__).resolve().parents[1]
        source = root / "readers" / "SER-0011-0020.md"
        builder = root / "tools" / "build_epub.py"
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "book.epub"
            result = subprocess.run(
                [sys.executable, str(builder), str(source), "--output", str(output)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue(output.is_file())
            self.assertEqual(validate_epub(output), [])


if __name__ == "__main__":
    unittest.main()
