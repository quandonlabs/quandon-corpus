# quandon-corpus

> **Assertion this repository will satisfy:**
> 50 positive patterns and 20 negative controls, each labelled with the finding a scanner
> should produce, such that any tool's recall and false-positive rate can be computed by a
> third party without trusting the tool's author.

A recall figure nobody can check is marketing. This corpus exists so that the numbers
published by [`quandon-cbom`](../../../quandon-cbom) are verifiable by the reader.

## Structure

```
corpus/
  manifest.json      ground truth - every pattern, its expected finding, implementation status
  positive/P01..P50  one directory per seeded pattern
  negative/N01..N20  controls that must NOT be flagged
```

## Design

**Positives** are graded from statically obvious to deliberately awkward: configuration-driven
algorithm selection, vendored dependencies, runtime-computed key lengths and deprecated curves
behind feature flags. A scanner that only handles the obvious cases scores well on a naive
corpus and badly here, which is the point.

**Negative controls** are the half most corpora omit. Without them a recall figure can be
reached by flagging everything, so the false-positive rate is measured on the same run and
reported beside it.

## Status

Stage 1, week 0. Manifest populated with all 70 slots; every pattern named, none implemented.

## Licence

See `LICENSE.md`. Source-available for verification. Not open source.
