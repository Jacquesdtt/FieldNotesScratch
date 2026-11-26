FIELDNOTES · INSTRUMENT HANDBOOK · 012

# Verification plan

<!-- Question: Verify -->

*Identify what evidence would establish the behaviour you claim.*

## When to use it

A change is consequential enough that a successful happy-path run gives insufficient confidence.

## Method

1. State the behaviour you intend to establish.
2. Choose representative, boundary and failure scenarios that exercise the claim.
3. Define the evidence and pass criteria for each scenario before running it.
4. Record which scenarios ran, their observed results and any gaps in coverage.

## Associated techniques

[Failure mode analysis](failure-modes.md), [engineering experiment](experiment.md) and [desk checking](desk-check.md).

> *The Major's remarks*
>
> *“The first run passed. Before we report that retries work, I should like to see the second.”*

## When to skip it

A small trivial change is already covered by a clear existing test and review.

## Worked example

Verify initial load, exact rerun, late arrivals and interruption before commit. Capture row counts, key sets and transaction outcomes.

## Template

- Claim
- scenario
- acceptance criterion
- observed evidence
- gap

## Further study

[Reference](https://www.nasa.gov/reference/5-3-product-verification/)
