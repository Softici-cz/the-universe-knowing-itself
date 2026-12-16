# Can common calendar weights transfer?

16 December 2026 · [Original question](PLAN.md) · [Order test](ORDER_PLAN.md) · [Bounds](bounds.json)

An exploratory optimization using all outcomes in seven ISS tables found common nonnegative weights by target date. The worst table's mean absolute error divided by its own better control was 0.992171. This is a feasibility result with hindsight. When requiring improvement at every date separately, the optimum was 1.399195. The discrepancy prompted a transfer test.

## Fixed before running on the additional study

Use the full precision weights under `tables/all` in `bounds.json` to predict the three later signed log₂ deviations in [Okada et al., Tables 2 and 3](https://doi.org/10.1002/jbm4.10550). The schedule is the same. These tables were identified before fitting the weights, and we have seen some of the tabulated values. No score on this study entered the optimization. Use the same series as in the order test, excluding pH because it is already logarithmic. Use one unit for creatinine. Hold out the derived indices in Table 4. Include both published groups and use each row's preflight value.

To count as a success, the frozen weights must beat both repeating the last value and averaging the last two in MAE across the combined rows. Also report each group, each table, each date, the five new quantities in Table 3 other than calcium, and the original moving reference. Show the effect of rounding each independent weight to hundredths and assigning the remainder to the last visit. Do not select new weights on these data.

As retrospective sensitivity checks train the same minimax procedure on six earlier tables and predict the seventh, repeating for each. Check the effect of leaving out both tables from Smith (2012) together. The number of independent crews is unknown. A common rule for a particular schedule cannot imply universal time constants.
