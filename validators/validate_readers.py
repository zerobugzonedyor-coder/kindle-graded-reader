#!/usr/bin/env python3
"""Validate the structure and basic L0 constraints of Markdown reader batches."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

WORD_RE = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?")
READER_RE = re.compile(
    r"^## (SER-\d{4}) — (.+?)\s*$([\s\S]*?)(?=^## SER-\d{4} — |\Z)",
    re.MULTILINE,
)


def story_word_count(text: str) -> int:
    return len(WORD_RE.findall(text))


def validate_file(path: Path, minimum: int = 50, maximum: int = 80) -> tuple[list[str], list[str]]:
    content = path.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []
    matches = list(READER_RE.finditer(content))
    if not matches:
        return [f"{path}: no SER-XXXX reader sections found"], warnings

    ids: list[int] = []
    for match in matches:
        reader_id, title, section = match.group(1), match.group(2), match.group(3)
        number = int(reader_id[-4:])
        ids.append(number)
        prefix, marker, rest = section.partition("**Comprehension Check**")
        if not marker:
            errors.append(f"{reader_id}: missing **Comprehension Check**")
            continue

        level_match = re.search(r"\*\*Level:\*\*\s*L([0-6])", prefix)
        if not level_match:
            errors.append(f"{reader_id}: missing or invalid level")
        level = int(level_match.group(1)) if level_match else None

        story = re.sub(r"\*\*Level:\*\*\s*L[0-6]", "", prefix).strip()
        count = story_word_count(story)
        if level == 0 and not minimum <= count <= maximum:
            errors.append(f"{reader_id}: story has {count} words; L0 range is {minimum}–{maximum}")
        elif level is not None and level != 0:
            warnings.append(f"{reader_id}: L{level} word-count rules are not enforced by this validator")

        question_count = len(re.findall(r"(?m)^\d+\.\s+", rest))
        if question_count != 3:
            errors.append(f"{reader_id}: expected 3 numbered questions, found {question_count}")

        answer = re.search(r"\*\*Answer Key:\*\*\s*(.+)", rest)
        if not answer:
            errors.append(f"{reader_id}: missing answer key")
        else:
            answer_items = re.findall(r"\b\d+\s*[-–:]\s*[ABC]\b", answer.group(1), re.I)
            if len(answer_items) != question_count:
                errors.append(f"{reader_id}: answer key has {len(answer_items)} answers for {question_count} questions")

        if not title.strip():
            errors.append(f"{reader_id}: empty title")

    if len(ids) != len(set(ids)):
        errors.append(f"{path}: duplicate reader IDs")
    if ids != sorted(ids):
        errors.append(f"{path}: reader IDs are not in ascending order")
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", default=["readers"], help="Markdown files or directories")
    parser.add_argument("--min-words", type=int, default=50)
    parser.add_argument("--max-words", type=int, default=80)
    args = parser.parse_args()

    files: list[Path] = []
    for raw in args.paths:
        path = Path(raw)
        if path.is_dir():
            files.extend(sorted(path.glob("*.md")))
        elif path.is_file():
            files.append(path)
        else:
            print(f"FAIL: path not found: {path}")
            return 2
    if not files:
        print("FAIL: no Markdown reader files found")
        return 2

    all_errors: list[str] = []
    all_warnings: list[str] = []
    for path in files:
        errors, warnings = validate_file(path, args.min_words, args.max_words)
        all_errors.extend(errors)
        all_warnings.extend(warnings)
    for warning in all_warnings:
        print(f"WARN: {warning}")
    for error in all_errors:
        print(f"FAIL: {error}")
    if all_errors:
        print(f"\nFAILED: {len(all_errors)} error(s), {len(all_warnings)} warning(s)")
        return 1
    print(f"PASS: validated {len(files)} reader file(s); {len(all_warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
