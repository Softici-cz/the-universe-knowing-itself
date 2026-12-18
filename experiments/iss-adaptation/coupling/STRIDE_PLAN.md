# Can an autonomous component survive the loss of intermediate frames?

18 December 2026 · [Initial plan](PLAN.md) · [Initial analytical implementation](../coupling_models.py)

The first population calculations, prior to finite-sample runs, showed a failure of the independent-update criterion. At $b=0.3$, $D=1$ the forward advantage became negative after retaining every second frame for $a=0.1,0.35,0.5$. Intermediate steps create shared errors. We keep this failure in the report. The following test is a follow-up prompted by it.

## A second directional assumption

Suppose at least one observed component evolves autonomously given its own state. The observer knows neither its identity nor the direction of any link. For each channel compute how much the remaining current values improve prediction of its next value, measured by conditional mutual information. Take the smallest improvement in the supplied orientation and in its reverse. Choose the smaller minimum. For Gaussian signals use the log ratio of residual variances with and without the other channels, divided by two. Fit both regressions with an intercept. No innovation independence is needed for this criterion.

The Markov property of an autonomous component should persist over multiple hidden steps. In the triangular Gaussian family, we predict a strictly positive reverse minimum for $a,b>0$, $c\ne0$ and $a\ne b(1+D)$ at every finite integer stride. Its size may become too small to estimate. Check $a=0$ as an extra degeneracy and allow signed retentions for potential cancellations. A cycle with no autonomous component falls outside this hypothesis. The binary process has an autonomous bit, but may also admit one backward.

## Test

- Include the new rule for all Gaussian settings from the initial plan. Use all seven planned positive driver retentions with strides 1, 2 and 4 and the four planned clip lengths. Compute population results through stride 8. Also test zero driver retention and the example $a=-b$.
- Use the exact marginalized Gaussian transition at each stride. Check it against a sum of the hidden innovations. Test a second grid for the sign of the reverse minimum. Relate the sum of the improvements to the conditional total correlation, including the independent-update failure above.
- Include both rules on the same Skylab pairs as a descriptive check. Use the same rule for omissions and common shuffles. Retain the original rank requirement for the comparison.
- A claim of generality must distinguish the properties of the data distribution, assumptions about dynamics and finite-sample power.
