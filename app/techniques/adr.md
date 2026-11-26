FIELDNOTES · INSTRUMENT HANDBOOK · 009

# Architecture decision record

<!-- Question: Design -->

*Preserve a significant decision together with its context and consequences.*

## When to use it

A choice changes a system boundary, dependency or operating model, or future engineers will ask why it was made.

## Method

1. Describe the problem, the constraints and why a decision is needed.
2. Record the viable alternatives and the evidence behind the choice.
3. State what was decided, its status and the consequences to manage.
4. Link supporting records and write a new decision if this one is superseded.

## Associated techniques

[Trade study](trade-study.md), [engineering spike](spike.md) and [assumptions register](assumptions.md).

> *The Major's remarks*
>
> *“Write down what made this choice sensible today. Whoever inherits it will have quite enough to do without reconstructing the meeting.”*

## When to skip it

The choice is local, easy to reverse and evident in the code.

## Worked example

Record the decision to merge using a stable source key. Include the uniqueness prerequisite and the follow-up needed to establish how ties are resolved.

## Template

- Context
- options
- decision
- consequences
- status
- supporting records

## Further study

[Reference](https://adr.github.io/)
