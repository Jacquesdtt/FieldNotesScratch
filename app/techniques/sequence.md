FIELDNOTES · INSTRUMENT HANDBOOK · 003

# Sequence diagram

<!-- Question: Understand -->

*Make ordering and responsibility visible across components.*

## When to use it

A retry, timeout, race condition or missing acknowledgement depends on when actions happen.

## Method

1. Choose one scenario and list its participants across the page.
2. Draw requests, writes, commits and acknowledgements from top to bottom.
3. Add the timeout, failure or retry at the point where it can occur.
4. Trace which action happens next and who owns it in each path.

## Associated techniques

[System context diagram](system-context.md), [failure mode analysis](failure-modes.md) and [root cause analysis](root-cause.md).

> *The Major's remarks*
>
> *“An acknowledgement has a place in the sequence. I suggest we establish precisely what has happened by the time it is sent.”*

## When to skip it

One synchronous call fully explains the interaction.

## Worked example

Sketch source → worker → warehouse, then put the acknowledgement after commit. Add a crash between them and trace what a retry repeats.

## Template

- Participants
- normal sequence
- alternate path
- ownership

## Further study

[Reference](https://www.omg.org/spec/UML/)
