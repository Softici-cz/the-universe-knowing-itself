# Freeze a weaker claim about the order of changes

16 December 2026 · [Moving reference plan](PLAN.md) · [Initial results](results.json)

We found 204 strict reversals in 429 forecast triples, compared with an expectation of 240 under random order within each triple. Eight of nine tests were below their own expectation, with equality for the three RNA panels. Selecting the direction of this comparison after seeing those results makes it exploratory. The early Skylab calibration data and some RNA background rows already provide exceptions.

## Prediction on a further study

Use the [ISS urinary measurements in Tables 2 and 3](https://doi.org/10.1002/jbm4.10550) for both published groups, with all five numerical in-flight means. Count each quantity once, in the first reported units when there are duplicates. Use the tabulated ordering for pH. Treat derived supersaturation indices (Table 4) separately. We identified the paper and saw excerpts of it before writing this plan. No scores on the new tables were computed to choose this claim.

For three successive measurements $P,L,T$ define a strict reversal when $(L-P)(T-L)<0$. Compare the observed reversal count with the sum of the following expectations for an equally likely permutation of each observed triple.

- Three distinct values give $2/3$.
- Exactly two distinct values give $1/3$.
- Three equal values give zero.

The weaker claim predicts fewer reversals than this reference across the combined rows of Tables 2 and 3 **and within each of the two groups**. It must also hold when restricting to triples with three distinct values. Present each table and each target date separately. Do not select or refit weights.

## Controls

- Shuffle the **whole visit columns together**, recomputing the observed-minus-expected statistic in every order. Count orders at least as far below expectation as the original. Preserve simultaneous measurements, including the two groups. Repeat on each earlier test and with the same permutation for all seven prior ISS tables that share a calendar. Use both pooled counts and equal weighting of tables in this joint diagnostic. Dates can be nonexchangeable. These are descriptive controls.
- Show the effect of removing ties, leaving out one marker at a time and examining each target day. Check the two late Skylab targets (days 73 and 82 in the two published editions, complete series only) and the existing OSD-530 background thresholds separately.
- A deficit relative to shuffled order does not imply a majority of continuing changes. Count continuation, reversal and ties explicitly. Evaluate whether simply predicting continuation beats predicting reversal among consecutive nonzero changes.

This test is about signs of successive differences between published groups. It provides no evidence about clinical outcomes or individual regulation.
