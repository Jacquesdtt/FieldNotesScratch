FIELDNOTES · INSTRUMENT HANDBOOK · 004

# The Debugger

<!-- Question: Verify -->

*An instrument for observing program behaviour.*

## When to use it

When actual program behaviour differs from your understanding or expectations.

## Method

1. Predict the behaviour.
2. Establish a breakpoint.
3. Observe variable states.
4. Follow the execution path.
5. Compare observations with predictions.
6. Revise your understanding.

## Associated techniques

[Desk checking](desk-check.md), hypothesis testing through an [engineering experiment](experiment.md), and systematic debugging.

> *The Major's remarks*
>
> *“Instruments are rather more useful than speculation. Before condemning the machinery, I suggest we observe what it is actually doing.”*

## When to skip it

A test failure, traceback or existing log already explains the discrepancy.

## Worked example

A Python deduplication function keeps the older of two rows with the same key. Predict which branch should replace the first row. Set a breakpoint at the timestamp comparison and step through with two sample rows. If both timestamps are strings, inspect their formats and offsets before deciding whether the comparison reflects chronological order.

## Template

- Reproduction input
- predicted behaviour
- breakpoint
- observed state and execution path
- first divergence
- revised understanding

## Further study

[Python debugger documentation](https://docs.python.org/3/library/pdb.html)
