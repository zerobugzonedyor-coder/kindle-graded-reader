#!/usr/bin/env python3
"""Validate the core container, package, navigation, and spine of an EPUB 3 file."""
from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

CONTAINER_NS = {"c": "urn:oasis:names:tc:opendocument:xmlns:container"}
OPF_NS = {"o": "http://www.idpf.org/2007/opf"}
NAV_NS = {"x": "http://www.w3.org/1999/xhtml"}


def validate_epub(path: Path) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"file not found: {path}"]
    try:
        with zipfile.ZipFile(path) as archive:
            names = set(archive.namelist())
            if "mimetype" not in names:
                return ["missing mimetype entry"]
            if archive.read("mimetype") != b"application/epub+zip":
                errors.append("mimetype must equal application/epub+zip")
            bad_member = archive.testzip()
            if bad_member:
                errors.append(f"corrupt ZIP member: {bad_member}")
            if "META-INF/container.xml" not in names:
                return errors + ["missing META-INF/container.xml"]

            container = ET.fromstring(archive.read("META-INF/container.xml"))
            rootfile = container.find(".//c:rootfile", CONTAINER_NS)
            if rootfile is None or not rootfile.get("full-path"):
                return errors + ["container.xml has no package rootfile"]
            opf_path = rootfile.get("full-path")
            if opf_path not in names:
                return errors + [f"package document not found: {opf_path}"]

            opf = ET.fromstring(archive.read(opf_path))
            manifest = opf.findall(".//o:manifest/o:item", OPF_NS)
            spine = opf.findall(".//o:spine/o:itemref", OPF_NS)
            ids = {item.get("id") for item in manifest}
            hrefs = {item.get("href") for item in manifest}
            if not manifest:
                errors.append("package manifest is empty")
            if not spine:
                errors.append("package spine is empty")
            for item in manifest:
                href = item.get("href")
                if not href:
                    errors.append(f"manifest item {item.get('id')} has no href")
                    continue
                target = str(Path(opf_path).parent / href)
                target = target.replace("\\\\", "/")
                if target not in names and href not in names:
                    errors.append(f"manifest resource missing: {href}")
            for itemref in spine:
                if itemref.get("idref") not in ids:
                    errors.append(f"spine references unknown manifest id: {itemref.get('idref')}")

            nav_items = [item for item in manifest if "nav" in (item.get("properties") or "").split()]
            if not nav_items:
                errors.append("manifest has no navigation document (properties=nav)")
            else:
                nav_href = nav_items[0].get("href", "")
                nav_path = str(Path(opf_path).parent / nav_href).replace("\\\\", "/")
                if nav_path not in names and nav_href not in names:
                    errors.append(f"navigation document missing: {nav_href}")
                else:
                    nav_xml = ET.fromstring(archive.read(nav_path if nav_path in names else nav_href))
                    if not nav_xml.findall(".//x:nav", NAV_NS):
                        errors.append("navigation document contains no XHTML nav element")
    except (zipfile.BadZipFile, ET.ParseError, KeyError, OSError) as exc:
        errors.append(f"cannot read EPUB: {exc}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("epub", type=Path)
    args = parser.parse_args()
    errors = validate_epub(args.epub)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print(f"PASS: EPUB structure is valid: {args.epub}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
