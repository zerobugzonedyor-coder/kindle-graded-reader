# Difficulty Calibration

Version: 1.0.0  
Status: Active decision rules.

## Evidence to collect after every reader

Record the learner's:
- comprehension score and question types;
- reading time;
- estimated unknown-word count;
- word lookup or translation dependence;
- ability to understand sentence meaning despite unknown words;
- self-reported difficulty: Very Easy / Easy / About Right / Difficult / Very Difficult;
- comments about where comprehension broke down.

## Decision rules

| Evidence pattern | Next-reader adjustment |
|---|---|
| Very Difficult; unknown words repeatedly block sentence meaning | Reduce level or simplify the dominant burden; shorten text; increase high-frequency repetition and contextual support |
| Difficult; gist understood but details require effort | Hold level; reduce lexical clustering or syntax complexity |
| About Right; comprehension strong with manageable effort | Keep level and increase one dimension slightly |
| Easy; high comprehension and few unknown words | Increase one dimension modestly, such as length or vocabulary range |
| Very Easy across multiple readers | Consider a level increase after confirming independent comprehension |

## Important interpretation rules

- A high question score alone does not prove the text was appropriately graded. The learner may have relied on translation, guessing, or repeated rereading.
- Reading time is contextual evidence, not a standalone pass/fail measure.
- Unknown-word count matters together with distribution and impact. Eight unfamiliar words in a short text can create a substantial burden.
- When several dimensions are difficult, simplify more than one only as needed to restore comprehension.
- Change one or two dimensions at a time so the cause of improvement remains understandable.
- Use the learner's explicit difficulty judgment as important evidence.
- If feedback is incomplete, keep the level stable and make a conservative adjustment.

## Current calibration: after SER-0001

Observed:
- Text: `A Small Garden`
- Approximate length: 90 words
- Comprehension: 2/2
- Reading time: about 10 minutes
- Unknown vocabulary: about 8 words
- Difficulty: Very Difficult
- Effect: unfamiliar words noticeably disrupted sentence comprehension

Decision:
- Move to L0 for `SER-0002 — My First Morning`.
- Target 50–80 words.
- Use very short, mostly simple SVO sentences and familiar high-frequency words.
- Keep potentially unfamiliar vocabulary near 2–3 items.
- Add brief Chinese support for essential meanings.
- Reassess after the next reader before considering progression.

## Calibration record template

| Field | Value |
|---|---|
| Reader ID / title | |
| Level / word count | |
| Reading time | |
| Comprehension score | |
| Unknown words (estimate) | |
| Did unknown words block meaning? | |
| Difficulty judgment | |
| Learner comments | |
| Next level / changes | |
| Rationale | |
