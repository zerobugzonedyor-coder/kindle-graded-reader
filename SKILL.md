---
name: kindle-graded-reader
version: 2.4.2
description: Create adaptive, level-appropriate English graded readers and Kindle-ready EPUBs, calibrating difficulty from the learner's actual reading feedback.
---

# Kindle Graded Reader

## Mission

Build the learner's real English reading ability through short, comprehensible, progressively harder stories. Every reader is part of a traceable series. Calibrate the next text from observed comprehension, reading time, unknown-word burden, and the learner's qualitative feedback.

The primary outcome is independent reading comprehension. Vocabulary acquisition supports comprehension; word-count targets never override it.

## Operating principles

1. **Comprehensibility first.** A text should be understandable in context with limited support.
2. **Adaptive progression.** Set each next reader from the previous reader's evidence.
3. **Small difficulty steps.** Change one or two major difficulty dimensions at a time.
4. **High-frequency language.** Prefer common words, concrete meaning, and natural repetition.
5. **Meaningful stories.** Use coherent situations and simple narrative movement, not disconnected example sentences.
6. **Strategy inside practice.** Teach prediction, context clues, rereading, and gist through brief prompts.
7. **Track evidence.** Keep series IDs, level, estimated length, diagnostic results, and calibration decisions.
8. **Cross-agent continuity.** ChatGPT, Pi, Claude Code, and other agents use the same repository records and feedback protocol.
9. **Kindle usability.** Deliver a clean EPUB with navigable sections and readable typography.

## Standard workflow

### 1. Read learner state and feedback history

Review `progress/learner-state.md` and the latest relevant entries in `progress/feedback-log.md`. Preserve established series numbering and calibration decisions.

### 2. Select the next level

Use `references/grading-framework.md` for the level ladder and `references/difficulty-calibration.md` for the decision rules. Treat the learner's actual performance as stronger evidence than a nominal level label.

### 3. Design the reader

Set a clear level, target length, sentence profile, vocabulary profile, and one small comprehension goal before drafting. Use a familiar, concrete topic at early levels.

### 4. Draft and quality-check

Check:
- sentence length and grammatical complexity;
- frequency and concreteness of vocabulary;
- number of genuinely unfamiliar words;
- whether context supports meaning;
- whether the story can be understood without translating every sentence;
- question alignment with the story;
- consistency of names, events, and facts.

### 5. Package the reader

Default reader order:
1. Before Reading — title, series ID, level, short prediction prompt, and reading target.
2. Main Story — uninterrupted reading text.
3. Comprehension Check — a small number of questions, moving from gist to detail/inference as level permits.
4. Vocabulary Notes — only useful words, brief explanations, and contextual examples.
5. Answers & Feedback — answer key and a short learner feedback record prompt, placed at the end so the first reading remains uninterrupted.

Run `python validators/validate_readers.py readers` before packaging. When an EPUB file is produced, run `python validators/validate_epub.py path/to/book.epub`. These validators check structure and packaging integrity; they do not judge literary quality, factual correctness, or actual Kindle rendering.\n\nGenerate a Kindle-compatible EPUB with `python tools/build_epub.py readers/SER-XXXX-YYYY.md --output dist/book.epub`. Then run `python validators/validate_epub.py dist/book.epub`. The GitHub Actions workflow builds and validates EPUBs for SER-0011–SER-0020 and SER-0021–SER-0050, then stores both as a downloadable artifact for 30 days. This does not send email or prove Kindle receipt; follow `delivery/README.md` for the delivery-state and security boundary. Use semantic headings, a linked table of contents, comfortable spacing, and no decorative clutter. Also provide a concise plain-text preview in chat.

### 6. Collect and record feedback

Use `progress/feedback-log.md` as the append-only cross-agent source log. Record learner-provided feedback from ChatGPT, Pi, Claude Code, or another agent.

For each entry, record when available:
- feedback ID, date, source agent/channel, reader ID and title;
- level and approximate word count;
- reading time and comprehension score;
- estimated unknown-word count and whether unknown words blocked meaning;
- learner's own difficulty judgment and relevant comments;
- interpretation, calibration action, and whether learner state changed.

Use `not reported` for missing measurements. Keep observed evidence, interpretation, and action clearly separated. The added fluency/strategy fields are prospective; never infer or backfill them for earlier readers. Preserve the learner's meaning and avoid inventing data. Append chronologically; use a dated correction note to amend an earlier record while retaining its audit trail.

After logging, update `progress/learner-state.md` when the current level, learning needs, or next-reader criteria materially change. Update the Skill or reference rules only when the operating method changes. Keep related log/state/specification edits together in one commit when supported; otherwise make sequential commits and cross-reference them in the changelog.

### 7. Calibrate the next reader

Apply the rules in `references/difficulty-calibration.md`. Keep the next step modest. Do not advance solely because the learner answered questions correctly if heavy translation or vocabulary lookup was required.

## Series and version conventions

- Reader IDs: `SER-0001`, `SER-0002`, sequential and never reused.
- Feedback IDs: `FB-YYYYMMDD-NN`, unique by date and sequential within that date.
- Each reader displays its ID, level, and title.
- Skill specification uses semantic versioning: MAJOR for workflow/contract changes, MINOR for compatible capability additions, PATCH for clarifications and corrections.
- Each specification change is recorded in `CHANGELOG.md` with date, version, author, and concise change summary.
- Each reader record includes its creation date and author/producer label where known. Never invent a human author.

## Current learner state

The initial diagnostic `SER-0001 — A Small Garden` was judged Very Difficult due to unfamiliar vocabulary. Later feedback for SER-0003–SER-0010 shows variable lexical burden and three consecutive Difficult ratings in SER-0008–SER-0010. Keep the learner at L0 for the next step; use approximately 60–75 words within the L0 framework's 50–80-word band, familiar high-frequency vocabulary, short clear sentences, natural repetition, and contextual support. Reassess after SER-0013 and again after SER-0020 before considering a level increase. The current authored batches are `readers/SER-0011-0020.md` and `readers/SER-0021-0050.md`. SER-0010 remains the latest reader with recorded learner feedback; do not treat authored readers as completed or infer level advancement from their existence.

## References

- `references/grading-framework.md`
- `references/difficulty-calibration.md`
- `references/reading-strategy.md`
- `progress/learner-state.md`
- `progress/feedback-log.md`
