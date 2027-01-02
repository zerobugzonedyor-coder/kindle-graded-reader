## [2.4.2] — 2027-01-02

### Added
- Authored 30 additional L0 readers, SER-0021–SER-0050, each with three comprehension questions, vocabulary notes, and an answer key.
- Extended the GitHub Actions quality workflow to build, validate, and upload EPUBs for both SER-0011–SER-0020 and SER-0021–SER-0050.

### Changed
- Updated learner-state and repository documentation to distinguish the latest reader with recorded feedback (SER-0010) from the latest authored reader (SER-0050).
- Kept the new batch at L0 because feedback for SER-0011–SER-0020 has not yet been recorded; no level advancement is inferred.

### Notes
- Story lengths in the new batch are 57–66 words, within the formal L0 50–80-word range.
- GitHub Actions EPUB validation and Kindle delivery remain separate states; email sending and Kindle receipt are not claimed.

## [2.4.1] — 2027-01-02

### Added
- End-to-end unit test that builds the current reader batch and validates the resulting EPUB.
- Kindle delivery-state protocol, explicitly separating build validation, provider acceptance, and confirmed Kindle receipt.

### Security
- Documented that recipient addresses and mail credentials must never be committed to the public repository.
- Email sending remains a separate, explicitly authorized step; no automatic sending was enabled.

## [2.4.0] — 2027-01-02

### Added
- Reproducible EPUB 3 builder with a text cover, linked table of contents, chapter files, semantic headings, and readable stylesheet.
- CI now builds the SER-0011–SER-0020 EPUB, validates the generated file, and uploads it as a 30-day workflow artifact.

### Notes
- This workflow produces and validates an EPUB artifact; it does not send email or confirm Kindle delivery.
- The cover is typographic, not an image cover. Device-specific visual QA remains a manual step.

## [2.3.0] — 2027-01-02

### Added
- Reader-batch validator for sequential IDs, L0 word-count bounds, question structure, and answer-key presence/shape.
- EPUB structural validator for ZIP integrity, container metadata, package manifest, navigation document, and spine references.
- GitHub Actions quality workflow and reader-validator unit tests.
- Prospective feedback fields for translation dependence, rereading, independent gist summary, and context-guessing attempts.

### Changed
- Corrected the SER-0011–SER-0020 batch header to the current 60–75-word practical target within the formal L0 50–80-word band.
- Updated the Skill and README to document the available validators and their limits.

### Notes
- New diagnostic fields are prospective; no historical learner data was fabricated or backfilled.
- Structural validation does not replace editorial review or on-device Kindle rendering checks.

## [2.2.3] — 2027-01-02

### Changed
- Aligned the Skill version with the repository's 2.2.2 specification baseline and this corrective patch.
- Resolved the L0 length conflict: the formal band remains 50–80 words; the practical target for the current learner is 60–75 words.
- Clarified that the existing SER-0011–SER-0020 batch (59–67 words per story) remains valid L0 material and should not be mechanically expanded.
- Set calibration checkpoints after SER-0013 and SER-0020.

### Notes
- This patch corrects specification drift; it does not change the authored reader batch or claim a formal CEFR equivalence.

## [2.2.2] — 2027-01-02

### Added
- Recorded learner feedback for SER-0003 through SER-0010 in the append-only feedback log.
- Added the authored L0 reader batch SER-0011 through SER-0020.

### Changed
- Updated learner state and repository overview to reflect SER-0010 as the latest recorded reader and the conservative L0 continuation after three consecutive Difficult ratings.

### Notes
- Answer selections were preserved, but correctness was not independently verified because answer keys for SER-0003–SER-0010 were not supplied.
- Individual reading dates were not supplied; entries are marked accordingly.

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
