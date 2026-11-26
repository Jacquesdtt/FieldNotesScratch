FIELDNOTES · INSTRUMENT HANDBOOK · 001

# System context diagram

<!-- Question: Understand -->

*Identify a system boundary, its users and the external systems it depends on.*

## When to use it

You are joining a project, investigating an unclear dependency, or defining what a change affects.

## Method

1. Name the system and draw it as a single box.
2. Place the people and external systems it interacts with around it.
3. Label each connection with the direction and purpose of the exchange.
4. Mark uncertain responsibilities or connections and check them with someone who knows the system.

## Associated techniques

[Data flow diagram](data-flow.md), [sequence diagram](sequence.md) and [assumptions register](assumptions.md).

> *The Major's remarks*
>
> *“Before we discuss the machinery, I should like to know where it ends and whose telephone rings when it stops.”*

## When to skip it

The boundary and every external actor are already obvious to everyone involved.

## Worked example

Draw the transaction pipeline as one box. Connect the vendor feed, analysts and warehouse. Mark that the vendor owns delivery while the pipeline owns deduplication.

## Template

- System
- actors
- external systems
- labelled relationships
- uncertain boundaries

## Further study

[Reference](https://c4model.com/diagrams/system-context)
