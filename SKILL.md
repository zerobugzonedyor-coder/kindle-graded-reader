---
name: kindle-graded-reader
version: 2.1.0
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
8. **Kindle usability.** Deliver a clean EPUB with navigable sections and readable typography.

## Standard workflow

### 1. Read learner state

Review the latest progress record and diagnostic notes. Preserve established series numbering and the learner's current calibration.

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

Generate a Kindle-compatible EPUB when file generation is available. Use semantic headings, a linked table of contents, comfortable spacing, and no decorative clutter. Also provide a concise plain-text preview in chat.

### 6. Collect and record feedback

Record:
- reader ID and title;
- level and approximate word count;
- reading time;
- comprehension score;
- estimated unknown-word count;
- whether unknown words blocked sentence or overall meaning;
- learner's difficulty judgment and comments;
- next-reader decision and rationale.

### 7. Calibrate the next reader

Apply the rules in `references/difficulty-calibration.md`. Keep the next step modest. Do not advance solely because the learner answered questions correctly if heavy translation or vocabulary lookup was required.

## Series and version conventions

- Reader IDs: `SER-0001`, `SER-0002`, sequential and never reused.
- Each reader displays its ID, level, and title.
- Skill specification uses semantic versioning: MAJOR for workflow/contract changes, MINOR for compatible capability additions, PATCH for clarifications and corrections.
- Each specification change is recorded in `CHANGELOG.md` with date, version, author, and concise change summary.
- Each reader record includes its creation date and author/producer label where known. Never invent a human author.

## Current learner state

The diagnostic reader `SER-0001 — A Small Garden` was approximately 90 words. The learner answered 2/2 comprehension questions correctly, took about 10 minutes, and reported approximately 8 unfamiliar words. The reader was judged **Very Difficult**; unfamiliar vocabulary materially disrupted sentence comprehension.

Next planned reader:
- ID: `SER-0002`
- Title: `My First Morning`
- Level: `L0`
- Target: 50–80 words
- Short, clear, mostly simple SVO sentences
- Familiar, high-frequency vocabulary
- Target unfamiliar vocabulary: about 2–3 items
- Brief Chinese support for essential meanings
- Gradually reduce Chinese support as independent comprehension improves

## References

- `references/grading-framework.md`
- `references/difficulty-calibration.md`
- `references/reading-strategy.md`
