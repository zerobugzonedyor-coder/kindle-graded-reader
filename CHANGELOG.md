# Changelog

All notable changes to this Skill are documented here.

## [2.2.1] — 2026-12-29

### Changed
- Added a restrained Answer Key presentation rule: keep answers at the end, place a clear divider before them, and use low-emphasis styling to reduce accidental spoilers.
- Updated learner calibration after SER-0002: 3/3 correct, 5-minute reading time, Easy; keep L0 and increase the next reader's length modestly to 75–90 words.

### Notes
- Author: ChatGPT, based on learner feedback.

## [2.2.0] — 2026-12-29

### Added
- Cross-agent feedback protocol for ChatGPT, Pi, Claude Code, and other agents.
- Append-only `progress/feedback-log.md` with a consistent feedback entry template and source attribution.
- Learner-state update rules that separate observed evidence, interpretation, and calibration action.
- Feedback IDs using the `FB-YYYYMMDD-NN` convention.

### Changed
- Skill workflow now requires agents to review feedback history and record learner-provided feedback.
- Learner state now includes a concise current learning profile and links the diagnostic record to its feedback-log entry.

### Notes
- Logging is a repository workflow: an agent records feedback when it receives or is given that feedback and has repository access/write permission. Kindle reading behavior is not collected automatically by this Skill.
- Author: ChatGPT, prepared from the user's approval and established learning workflow.

## [2.1.0] — 2026-12-29

### Added
- Initial repository specification for the adaptive Kindle graded-reading workflow.
- L0–L6 working grading framework.
- Evidence-based difficulty calibration rules.
- Embedded reading-strategy progression.
- Current learner calibration from SER-0001 and plan for SER-0002.
- Sequential reader ID convention and semantic versioning guidance.

### Notes
- This is a working baseline. Future changes should follow actual reading evidence and preserve the learner's series history.
- Author: ChatGPT, prepared from the user's established workflow and feedback.
