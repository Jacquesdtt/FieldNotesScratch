FIELDNOTES · INSTRUMENT HANDBOOK · 010

# Failure mode analysis

<!-- Question: Anticipate -->

*Work through how an operation can fail and what a person or system would observe.*

## When to use it

Partial failure, concurrency, external dependencies or irreversible operations carry meaningful consequences.

## Method

1. List the steps of the operation, including handoffs and writes.
2. For each step, ask how it could fail and what would happen next.
3. Identify who or what could detect the failure and what mitigation is available.
4. Prioritise the significant failures and turn them into verification scenarios.

## Associated techniques

[Sequence diagram](sequence.md), [assumptions register](assumptions.md) and [verification plan](verification.md).

> *The Major's remarks*
>
> *“Suppose the worker stops halfway through. What has already been written, and who will notice before the next attempt?”*

## When to skip it

Failure is cheap, visible and easily reversible.

## Worked example

Consider a worker crash after commit and before acknowledgement. Check what a retry sees, how duplicate writes are prevented and how to recognise the event in logs.

## Template

- Step
- failure
- effect
- detection
- mitigation
- test

## Further study

[Reference](https://www.nasa.gov/reference/6-4-technical-risk-management/)
