FIELDNOTES · INSTRUMENT HANDBOOK · 005

# Desk checking

<!-- Question: Verify -->

*Manually follow values and control flow to make a concrete prediction.*

## When to use it

You are reading unfamiliar code, checking SQL transformations, or forming a test expectation.

## Method

1. Choose a small, concrete input and write down the result you expect.
2. Follow the statements or transformations in order and record the state at each step.
3. Repeat with a boundary case such as an empty input or tied keys.
4. Run both cases and identify the first point where the prediction and observation diverge.

## Associated techniques

[The Debugger](debugger.md), [engineering experiment](experiment.md) and [verification plan](verification.md).

> *The Major's remarks*
>
> *“Write the expected value in ink, if you please. It is remarkably easy to remember having predicted whatever has just appeared.”*

## When to skip it

Behaviour is already obvious and covered by a trusted, representative test.

## Worked example

Walk two rows with the same key through a sort and deduplication step. Reverse the inputs and predict whether the selected row changes.

## Template

- Input
- step
- expected state
- actual state
- difference

## Further study

[Reference](https://docs.python.org/3/library/pdb.html)
