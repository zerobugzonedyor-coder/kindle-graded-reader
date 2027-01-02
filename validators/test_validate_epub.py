import tempfile
import unittest
import zipfile
from pathlib import Path

from validate_epub import validate_epub


class EpubValidatorTests(unittest.TestCase):
    def build_epub(self, path: Path, include_nav: bool = True):
        container = """<?xml version="1.0"?>
<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container" version="1.0">
  <rootfiles><rootfile full-path="OEBPS/package.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>"""
        nav_manifest = '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>' if include_nav else ""
        nav_file = '<html xmlns="http://www.w3.org/1999/xhtml"><body><nav><ol><li><a href="chapter.xhtml">Chapter</a></li></ol></nav></body></html>'
        opf = f"""<?xml version="1.0"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="bookid">test</dc:identifier><dc:title>Test</dc:title><dc:language>en</dc:language></metadata>
  <manifest>
    {nav_manifest}
    <item id="chapter" href="chapter.xhtml" media-type="application/xhtml+xml"/>
  </manifest>
  <spine><itemref idref="chapter"/></spine>
</package>"""
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
            archive.writestr("META-INF/container.xml", container)
            archive.writestr("OEBPS/package.opf", opf)
            archive.writestr("OEBPS/nav.xhtml", nav_file)
            archive.writestr("OEBPS/chapter.xhtml", '<html xmlns="http://www.w3.org/1999/xhtml"><body><p>Hello</p></body></html>')

    def test_valid_epub(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.epub"
            self.build_epub(path)
            self.assertEqual(validate_epub(path), [])

    def test_missing_navigation_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.epub"
            self.build_epub(path, include_nav=False)
            self.assertTrue(any("navigation document" in error for error in validate_epub(path)))


if __name__ == "__main__":
    unittest.main()
