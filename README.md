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
- `references/` — level framework, calibration, methodology, language and Kindle standards.
- `templates/` — reader and reading-record templates.
- `validators/` — EPUB and reader quality checks.
- `progress/learner-state.md` — current learner profile, diagnostic history, and next-reader criteria.
- `progress/feedback-log.md` — append-only feedback history from ChatGPT, Pi, Claude Code, and other agents.
- `CHANGELOG.md` — version history.

## Feedback and continuity

Agents use the same feedback format and append learner-provided feedback to `progress/feedback-log.md`. Meaningful changes to the learner's current needs or next-reader criteria are reflected in `progress/learner-state.md`.

This is agent-assisted repository logging. Kindle reading behavior is not collected automatically; the learner must provide results or connect a separate data-collection workflow.

## Current learner calibration

The first diagnostic reader, `SER-0001 — A Small Garden`, was rated **Very Difficult**. The reader answered 2/2 comprehension questions correctly, spent about 10 minutes, and reported roughly 8 unfamiliar words in a text of about 90 words. Unknown vocabulary disrupted sentence-level understanding.

The next reader starts at **L0**:
- `SER-0002 — My First Morning`
- Target length: 50–80 words
- Short, clear, mostly simple SVO sentences
- Target unfamiliar vocabulary: 2–3 items
- Brief Chinese support for essential meanings
- Kindle-ready EPUB as the default deliverable

## Default reader edition

1. Before Reading
2. Main Story
3. Comprehension Check
4. Vocabulary Notes
5. Answers & Feedback

## Version

Current specification: **2.2.0**.
