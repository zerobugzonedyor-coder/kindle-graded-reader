# Kindle Graded Reader

A personalized, adaptive English graded-reading system designed to build real reading ability through short, sequential stories and Kindle-ready EPUB delivery.

## Goals

- Improve reading comprehension through sustained, level-appropriate reading.
- Calibrate difficulty from actual reading feedback, especially unknown-word burden and comprehension.
- Progress through a traceable L0–L6 learning sequence.
- Integrate reading strategies into the reading experience.
- Produce clean EPUB files suitable for Kindle and maintain a durable reading record across agents.

## Repository structure

- `SKILL.md` — operating instructions and cross-agent feedback protocol.
- `references/` — level framework, calibration, and reading strategy.
- `readers/` — authored graded-reader batches.
- `progress/learner-state.md` — current learner profile, diagnostic history, and next-reader criteria.
- `progress/feedback-log.md` — append-only feedback history from ChatGPT, Pi, Claude Code, and other agents.
- `CHANGELOG.md` — version history.

- `validators/validate_readers.py` — checks reader IDs, L0 story word counts, question count, and answer-key structure.\n- `validators/validate_epub.py` — checks EPUB ZIP integrity, package manifest, navigation document, and spine references.
- `tools/build_epub.py` — builds a navigable EPUB 3 from a Markdown reader batch.
- `delivery/README.md` — defines delivery states and credential/recipient security boundaries.\n- `.github/workflows/reader-quality.yml` — runs reader validation and unit tests on pushes, pull requests, and manual dispatch.\n\nThe validators check structural integrity only; they do not certify language quality or Kindle-device rendering. The quality workflow builds the current reader batch into an EPUB, validates it, and uploads it as a 30-day GitHub Actions artifact.

## Feedback and continuity

Agents use the same feedback format and append learner-provided feedback to `progress/feedback-log.md`. Meaningful changes to the learner's current needs or next-reader criteria are reflected in `progress/learner-state.md`.

This is agent-assisted repository logging. Kindle reading behavior is not collected automatically; the learner must provide results or connect a separate data-collection workflow.

## Current learner calibration

The first diagnostic reader, `SER-0001 — A Small Garden`, was rated **Very Difficult**. The reader answered 2/2 comprehension questions correctly, spent about 10 minutes, and reported roughly 8 unfamiliar words in a text of about 90 words. Unknown vocabulary disrupted sentence-level understanding.

Latest recorded reader: **SER-0010 — The Little Plant**. Feedback from SER-0003–SER-0010 is recorded in `progress/feedback-log.md`; three consecutive readers (SER-0008–SER-0010) were rated Difficult. The next batch, `SER-0011`–`SER-0020`, remains at L0 with short, clear sentences, familiar vocabulary, contextual repetition, comprehension questions, and vocabulary notes. See `progress/learner-state.md` for current calibration and `readers/SER-0011-0020.md` for the reader batch.

## Default reader edition

1. Before Reading
2. Main Story
3. Comprehension Check
4. Vocabulary Notes
5. Answers & Feedback

## Version

Current specification: **2.4.1**.
