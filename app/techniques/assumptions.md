FIELDNOTES · INSTRUMENT HANDBOOK · 006

# Assumptions register

<!-- Question: Anticipate -->

*Expose dependencies in your reasoning that still need evidence.*

## When to use it

A design depends on uncertain behaviour, ownership, scale or data quality.

## Method

1. Write the assumption as a claim you could check.
2. Name the decision or behaviour that depends on it and the consequence if it fails.
3. Specify what would disprove it and where to look for that evidence.
4. Check the highest-consequence claims first and record the outcome.

## Associated techniques

[Engineering spike](spike.md), [engineering experiment](experiment.md) and [failure mode analysis](failure-modes.md).

> *The Major's remarks*
>
> *“I am quite prepared to proceed on an assumption, provided someone can tell me which decision depends on it and when we shall check.”*

## When to skip it

The assumption is low consequence and immediately testable by inspection.

## Worked example

The source key looks unique. If false, the merge could be ambiguous. Check uniqueness across multiple batches, including late arrivals.

## Template

- Assumption
- implication
- falsifying evidence
- check
- outcome

## Further study

[Reference](https://sre.google/sre-book/monitoring-distributed-systems/)
