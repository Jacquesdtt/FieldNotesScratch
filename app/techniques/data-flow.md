FIELDNOTES · INSTRUMENT HANDBOOK · 002

# Data flow diagram

<!-- Question: Understand -->

*Trace where information originates, changes form, is stored and is consumed.*

## When to use it

A value is wrong, missing or duplicated and you need to locate where that change first appears.

## Method

1. Pick one dataset or record and name its origin and destination.
2. Draw the transformations and stores it passes through.
3. Mark each boundary with the data exchanged, what one row represents and the key where relevant.
4. Trace the same batch or record through the boundaries to locate the first unexpected change.

## Associated techniques

[System context diagram](system-context.md), [desk checking](desk-check.md) and [verification plan](verification.md).

> *The Major's remarks*
>
> *“Do carry the same batch through the diagram. Two different deliveries can make perfectly sound machinery look quite erratic.”*

## When to skip it

The transformation is a single, obvious operation with a well-known input and output.

## Worked example

Annotate staging as one row per input record and the published table as one row per transaction key. Compare both on the same batch to locate duplication.

## Template

- Source
- process
- store
- consumer
- grain
- boundary checks

## Further study

[Reference](https://c4model.com/diagrams/dynamic)
