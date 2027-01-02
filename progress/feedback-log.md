# Feedback Log

This file is the append-only source log for learner feedback across ChatGPT, Pi, Claude Code, and other agents.

## Recording rules

- Add an entry when the learner provides a reading result, correction, preference, or actionable comment about a reader or the learning workflow.
- Record the source channel/agent when known. Use `unknown` when the source is unavailable; never guess.
- Keep the learner's wording concise and faithful. Quote only the relevant portion; summarize longer messages without changing their meaning.
- Separate observed evidence from interpretation and from the resulting calibration decision.
- Mark missing measurements as `not reported`; do not estimate reading time, word counts, or scores.
- Link every entry to a Reader ID when one exists. Use `workflow` for feedback about the Skill or process itself.
- Append new entries chronologically. Correct an earlier entry with a dated correction note; preserve the original audit trail.
- Avoid personal or sensitive information unrelated to English learning.
- After adding an entry, update `learner-state.md` when the learner's current level, needs, or next-reader criteria materially change. Update `SKILL.md` or references only when the operating rules change.
- Commit the log and any related state/specification changes together when the agent can make an atomic commit. If the available GitHub interface requires separate file commits, make the related changes sequentially and document the set in the changelog.

## Entry template

```markdown
### FB-YYYYMMDD-NN — SER-XXXX / workflow

- Date: YYYY-MM-DD
- Source: ChatGPT / Pi / Claude Code / other / unknown
- Reader: SER-XXXX / workflow
- Feedback type: reading result / difficulty / vocabulary / comprehension / preference / correction / workflow
- Observed evidence:
  - Level and approximate word count: ...
  - Reading time: ...
  - Comprehension score and question types: ...
  - Unknown words (count and list): ...
  - Meaning blocked by unknown words: yes / no / partly / not reported
  - Translation / dictionary dependence: none / occasional / frequent / not reported
  - Rereading frequency: none / once or twice / frequent / not reported
  - Independent gist summary (learner's own words): ... / not reported
  - Context-guessing attempt: yes / no / not reported
- Learner difficulty judgment: Very Easy / Easy / About Right / Difficult / Very Difficult / not reported
- Learner feedback: ...
- Interpretation: ...
- Calibration action: ...
- State update: yes / no — reason
```

## Data collection principle

The additional fluency and strategy fields are prospective. Do not backfill them for earlier readers unless the learner explicitly supplies the information. Missing data remains `not reported`.

## Log

### FB-20261229-01 — SER-0001

- Date: 2026-12-29
- Source: ChatGPT conversation
- Reader: SER-0001 — A Small Garden
- Feedback type: reading result / difficulty
- Observed evidence:
  - Approximate length: 90 words
  - Reading time: about 10 minutes
  - Comprehension: 2/2
  - Unknown words: approximately 8
  - Meaning blocked: unfamiliar words noticeably disrupted sentence comprehension
- Learner feedback: The text was judged Very Difficult; some sentences were understandable, while unfamiliar vocabulary made comprehension difficult.
- Interpretation: Correct answers coexisted with a high vocabulary burden; independent reading fluency is not yet established at this text difficulty.
- Calibration action: Begin at L0 with a 50–80-word text, short simple SVO sentences, high-frequency vocabulary, approximately 2–3 potentially unfamiliar items, and brief Chinese support for essential meanings.
- State update: yes — establishes the current starting point and next-reader criteria.

### FB-20261229-02 — SER-0002

- Date: 2026-12-29
- Source: ChatGPT conversation
- Reader: SER-0002 — My First Morning
- Feedback type: reading result / difficulty / formatting preference
- Observed evidence:
  - Level: L0
  - Approximate length: 60 words
  - Reading time: 5 minutes
  - Comprehension: 3/3 (A, B, B; all correct)
  - Unknown words: not reported
  - Meaning blocked: not reported
- Learner feedback: "easy". Requested a less conspicuous Answer Key, placed after a clear separator line.
- Interpretation: Full comprehension and an Easy rating indicate that the current L0 text is comfortably accessible. The unreported vocabulary burden and reading-support dependence remain unknown.
- Calibration action: Keep the next reader at L0 and increase only the text length modestly (target 75–90 words). Keep familiar high-frequency vocabulary and simple sentence structures while observing unknown-word burden.
- State update: yes — the next-reader length target increases modestly; a persistent answer-key layout preference is added to the Skill.

### Correction note — FB-20261229-02 (2026-12-29)

- Additional evidence: Unknown words = 1
- Source: learner clarification (via Grok)
- Impact: Confirms low vocabulary burden for SER-0002; no change to calibration direction (remain L0, modest length increase).

### FB-20270102-01 — SER-0003 / Walk to the Park

- Date: not reported
- Source: learner-provided consolidated feedback
- Reader: SER-0003 — Walk to the Park
- Feedback type: reading result / difficulty / vocabulary
- Observed evidence:
  - Reading time: 5 minutes
  - Comprehension responses: 1-B, 2-C, 3-B (correctness not independently verified; answer key not supplied)
  - Unknown words: 7
  - Difficulty judgment: About right
  - Difficult sentence: "The sun is warm and bright."
- Learner feedback: The sentence above was identified as difficult.
- Interpretation: Self-rated difficulty is appropriate, but the reported vocabulary burden is relatively high. The specific sentence difficulty should be reviewed for vocabulary, syntax, and interpretation rather than assuming a single cause.
- Calibration action: Keep progression conservative; review lexical familiarity and sentence clarity in subsequent readers.
- State update: yes — adds evidence of a higher unknown-word burden at SER-0003.

### FB-20270102-02 — SER-0004 / The Red Lunch Box

- Date: not reported
- Source: learner-provided consolidated feedback
- Reader: SER-0004 — The Red Lunch Box
- Feedback type: reading result / difficulty / vocabulary
- Observed evidence:
  - Reading time: 3 minutes
  - Comprehension responses: 1-B, 2-A, 3-C (correctness not independently verified; answer key not supplied)
  - Unknown words: 2
  - Difficulty judgment: Just right
  - New words reported: half, box
- Learner feedback: "half" and "box" were noted as new words.
- Interpretation: Short reading time, two unknown words, and a Just right rating suggest manageable material; independent comprehension correctness remains unverified.
- Calibration action: Maintain accessible sentence structures and monitor whether new vocabulary is retained.
- State update: yes — adds a second data point with low reported vocabulary burden.

### FB-20270102-03 — SER-0005 / A Rainy Day

- Date: not reported
- Source: learner-provided consolidated feedback
- Reader: SER-0005 — A Rainy Day
- Feedback type: reading result / difficulty / vocabulary
- Observed evidence:
  - Reading time: 3 minutes
  - Comprehension responses: 1-A, 2-B, 3-C (correctness not independently verified; answer key not supplied)
  - Unknown words: 2 (learner's stated count)
  - Difficulty judgment: Just right
  - New words/expressions supplied: puts, fall, short, brings, "foof" (spelling as supplied), soft
  - Difficult sentence: "He feels sad for a short time."
- Learner feedback: The sentence above was noted.
- Interpretation: The learner's stated unknown-word count (2) does not match the six listed words/expressions. Preserve both reports without silently reconciling them. The emotional sentence may merit a simple context or phrase-level explanation.
- Calibration action: Keep the next step stable and clarify vocabulary-counting consistency in future feedback.
- State update: yes — records a discrepancy between the count and the supplied word list.

### FB-20270102-04 — SER-0006 / A Rainy Day

- Date: not reported
- Source: learner-provided consolidated feedback
- Reader: SER-0006 — A Rainy Day
- Feedback type: reading result / difficulty / vocabulary
- Observed evidence:
  - Reading time: 3.5 minutes
  - Comprehension responses: 1-A, 2-A, 3-C (correctness not independently verified; answer key not supplied)
  - Unknown words: 2
  - Difficulty judgment: Easy
  - New words/expressions: break time, invite
- Interpretation: The learner reports low vocabulary burden and an Easy experience. The title repeats SER-0005; the two IDs are retained as separate readers.
- Calibration action: Continue modest progression while avoiding simultaneous increases in text length and lexical difficulty.
- State update: yes — adds another low-burden, Easy reading result.

### FB-20270102-05 — SER-0007 / At the Market

- Date: not reported
- Source: learner-provided consolidated feedback
- Reader: SER-0007 — At the Market
- Feedback type: reading result / difficulty / vocabulary
- Observed evidence:
  - Reading time: 3.8 minutes
  - Comprehension responses: 1-B, 2-C, 3-A (correctness not independently verified; answer key not supplied)
  - Unknown words: 6
  - Difficulty judgment: Just right
  - New words: carrots, fresh, choose, piece, carries, glad
- Interpretation: Despite six reported unfamiliar words, the learner judged the text Just right. This suggests that unknown-word count alone does not determine perceived difficulty; context and impact should also be tracked.
- Calibration action: Maintain the current level for now and observe whether unfamiliar words block gist or sentence meaning.
- State update: yes — records a higher vocabulary count without a corresponding negative difficulty judgment.

### FB-20270102-06 — SER-0008 / The Lost Key

- Date: not reported
- Source: learner-provided consolidated feedback
- Reader: SER-0008 — The Lost Key
- Feedback type: reading result / difficulty / vocabulary
- Observed evidence:
  - Reading time: 4 minutes
  - Comprehension responses: 1-B, 2-A, 3-A (correctness not independently verified; answer key not supplied)
  - Unknown words: 9
  - Difficulty judgment: Difficult
  - New words: cannot, coat, checks, shine, picks, laughs, hall, fell, pocket
- Interpretation: Nine unfamiliar words and a Difficult rating indicate a substantial lexical burden.
- Calibration action: Avoid increasing difficulty; favor familiar high-frequency vocabulary, contextual repetition, and clear sentence structures.
- State update: yes — adds evidence of a difficult reader with high vocabulary burden.

### FB-20270102-07 — SER-0009 / The Lost Key

- Date: not reported
- Source: learner-provided consolidated feedback
- Reader: SER-0009 — The Lost Key
- Feedback type: reading result / difficulty / vocabulary
- Observed evidence:
  - Reading time: 3.5 minutes
  - Comprehension responses: 1-A, 2-B, 3-C (correctness not independently verified; answer key not supplied)
  - Unknown words: 5
  - Difficulty judgment: Difficult
  - New words: hug, cut, aloud, scarf, promise
- Interpretation: The learner still rated the text Difficult with five unfamiliar words. The repeated title is retained as a separate reader ID, not treated as a duplicate record.
- Calibration action: Keep difficulty stable or simplify lexical load before increasing length or complexity.
- State update: yes — confirms difficulty persists at a lower unknown-word count than SER-0008.

### FB-20270102-08 — SER-0010 / The Little Plant

- Date: not reported
- Source: learner-provided consolidated feedback
- Reader: SER-0010 — The Little Plant
- Feedback type: reading result / difficulty / vocabulary
- Observed evidence:
  - Reading time: 5.5 minutes
  - Comprehension responses: 1-A, 2-B, 3-C (correctness not independently verified; answer key not supplied)
  - Unknown words: 8
  - Difficulty judgment: Difficult
  - New words: plant, pot, checks, soil, finger, leaf, growing, "pround" (spelling as supplied)
- Interpretation: Eight unfamiliar words and a Difficult rating suggest that vocabulary remains a significant barrier. "pround" is preserved as supplied and should be checked against the source text before correction.
- Calibration action: Prioritize familiar vocabulary and contextual support; do not infer level advancement from answer selections alone.
- State update: yes — adds the latest evidence of difficulty and high vocabulary burden.
