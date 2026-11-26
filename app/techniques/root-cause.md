FIELDNOTES · INSTRUMENT HANDBOOK · 013

# Root cause analysis

<!-- Question: Understand -->

*Explain how a failure occurred and identify contributing conditions.*

## When to use it

A recurring or consequential failure warrants more than a symptom fix.

## Method

1. Build a timeline from observations and mark gaps in the evidence.
2. List plausible explanations and test each against the timeline and any reproductions.
3. Identify the trigger, conditions that enabled the failure and gaps in detection.
4. Link each corrective action to a contributing condition and check whether the action would prevent or detect a recurrence.

## Associated techniques

[Sequence diagram](sequence.md), [engineering experiment](experiment.md) and [verification plan](verification.md).

> *The Major's remarks*
>
> *“The retry may explain when it happened. I should also like to know how it managed to write the same rows twice.”*

## When to skip it

The cause is directly established and the recurrence risk is small.

## Worked example

The trigger was a retry. Append-only writes allowed duplicates and no uniqueness check caught them. Record evidence for each statement and verify the proposed controls.

## Template

- Timeline
- evidence
- trigger
- contributing conditions
- corrective actions

## Further study

[Reference](https://sre.google/sre-book/postmortem-culture/)
