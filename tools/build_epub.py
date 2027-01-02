#!/usr/bin/env python3
"""Build a navigable EPUB 3 from a Kindle Graded Reader Markdown batch."""
from __future__ import annotations
import argparse, html, re, uuid, zipfile
from datetime import datetime, timezone
from pathlib import Path

HEADING = re.compile(r"^## (SER-\d{4}) — (.+?)\s*$", re.MULTILINE)

def parse_readers(source: str) -> list[dict[str, str]]:
    matches = list(HEADING.finditer(source))
    readers = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(source)
        section = source[match.end():end].strip()
        level = re.search(r"\*\*Level:\*\*\s*(L[0-6])", section)
        story = re.search(r"\*\*Level:\*\*\s*L[0-6]\s*(.*?)(?=\*\*Comprehension Check\*\*)", section, re.S)
        if not level or not story:
            raise ValueError(f"{match.group(1)}: missing level or story")
        readers.append({"id": match.group(1), "title": match.group(2).strip(),
                        "level": level.group(1), "story": story.group(1).strip(),
                        "questions": section[section.index("**Comprehension Check**"):]})
    if not readers:
        raise ValueError("No reader sections found")
    return readers

def inline(value: str) -> str:
    value = html.escape(value.strip())
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)

def markdown_block(value: str) -> str:
    out, in_list = [], False
    for raw in value.splitlines():
        line = raw.strip()
        if not line:
            if in_list: out.append("</ul>"); in_list = False
        elif line.startswith("**Vocabulary Notes**"):
            if in_list: out.append("</ul>"); in_list = False
            out.append("<h2>Vocabulary Notes</h2>")
        elif line.startswith("**Answer Key:**"):
            if in_list: out.append("</ul>"); in_list = False
            out.append(f'<p class="answer-key">{inline(line)}</p>')
        elif re.match(r"^\d+\.\s+", line):
            if in_list: out.append("</ul>"); in_list = False
            out.append(f'<p class="question">{inline(line)}</p>')
        elif line.startswith("- "):
            if not in_list: out.append("<ul>"); in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
        else:
            if in_list: out.append("</ul>"); in_list = False
            out.append(f"<p>{inline(line)}</p>")
    if in_list: out.append("</ul>")
    return "\n".join(out)

def xhtml(title: str, body: str) -> str:
    return f'''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en">
<head><title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="styles/book.css"/></head>
<body>{body}</body></html>'''

def build(source_path: Path, output_path: Path, title: str, author: str) -> None:
    readers = parse_readers(source_path.read_text(encoding="utf-8"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    book_id = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, str(source_path) + title))
    modified = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    manifest = ['<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
                '<item id="cover" href="cover.xhtml" media-type="application/xhtml+xml"/>',
                '<item id="css" href="styles/book.css" media-type="text/css"/>']
    spine = ['<itemref idref="cover"/>']
    nav_links = ['<li><a href="cover.xhtml">About this book</a></li>']
    chapters = []
    for reader in readers:
        filename = reader["id"].lower() + ".xhtml"
        manifest.append(f'<item id="{reader["id"]}" href="{filename}" media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="{reader["id"]}"/>')
        nav_links.append(f'<li><a href="{filename}">{reader["id"]} — {html.escape(reader["title"])}</a></li>')
        story_html = "".join(f"<p>{inline(p)}</p>" for p in reader["story"].splitlines() if p.strip())
        body = (f'<h1>{reader["id"]} — {html.escape(reader["title"])}</h1>'
                f'<p class="level">{reader["level"]}</p><h2>Story</h2>{story_html}'
                f'<section>{markdown_block(reader["questions"])}</section>')
        chapters.append((filename, xhtml(reader["title"], body)))
    cover = xhtml(title, f'<main class="cover"><p class="eyebrow">KINDLE GRADED READER</p><h1>{html.escape(title)}</h1><p>English Reading Practice</p><p class="subtitle">A short, steady step in your reading journey.</p><p class="author">{html.escape(author)}</p></main>')
    nav = xhtml("Contents", '<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>' + "".join(nav_links) + '</ol></nav>')
    opf = f'''<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" xmlns:dc="http://purl.org/dc/elements/1.1/" version="3.0" unique-identifier="bookid" xml:lang="en">
<metadata><dc:identifier id="bookid">{book_id}</dc:identifier><dc:title>{html.escape(title)}</dc:title><dc:language>en</dc:language><dc:creator>{html.escape(author)}</dc:creator><meta property="dcterms:modified">{modified}</meta></metadata>
<manifest>{''.join(manifest)}</manifest><spine>{''.join(spine)}</spine></package>'''
    css = """body { font-family: serif; line-height: 1.55; margin: 5%; }
h1 { font-size: 1.55em; text-align: center; margin: 1.4em 0; }
h2 { font-size: 1.2em; margin-top: 1.5em; }
p { margin: 0.65em 0; }
.level, .eyebrow, .author { text-align: center; }
.cover { margin-top: 25%; text-align: center; }
.cover h1 { font-size: 2em; margin: 2em 0 1em; }
.subtitle { margin-top: 3em; }
.question { margin-top: 1em; font-weight: bold; }
.answer-key { margin-top: 1.5em; font-weight: bold; }
li { margin: 0.35em 0; }"""
    with zipfile.ZipFile(output_path, "w") as epub:
        epub.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        epub.writestr("META-INF/container.xml", '''<?xml version="1.0" encoding="UTF-8"?>
<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container" version="1.0"><rootfiles><rootfile full-path="OEBPS/package.opf" media-type="application/oebps-package+xml"/></rootfiles></container>''')
        epub.writestr("OEBPS/package.opf", opf)
        epub.writestr("OEBPS/nav.xhtml", nav)
        epub.writestr("OEBPS/cover.xhtml", cover)
        epub.writestr("OEBPS/styles/book.css", css)
        for filename, content in chapters:
            epub.writestr("OEBPS/" + filename, content)

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path, default=Path("dist/kindle-graded-reader.epub"))
    parser.add_argument("--title", default="Kindle Graded Reader — Practice Edition")
    parser.add_argument("--author", default="Kindle Graded Reader")
    args = parser.parse_args()
    build(args.source, args.output, args.title, args.author)
    print(f"BUILT: {args.output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
