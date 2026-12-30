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
  - Reading time: ...
  - Comprehension: ...
  - Unknown words: ...
  - Meaning blocked: ...
- Learner feedback: ...
- Interpretation: ...
- Calibration action: ...
- State update: yes / no — reason
```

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
