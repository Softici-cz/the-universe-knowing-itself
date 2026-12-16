# Can a moving reference explain the next measurement?

16 December 2026 · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · [Earlier three-input models](../combined/README.md)

This plan precedes fitting the moving reference and computing the new comparisons. All work is retrospective. The seven earlier tests have already been studied. The two additional tables have been located and inspected. We will not use them to choose parameters. Overlap between crews is possible.

## Proposed relationship

Predict the next **signed** log₂ departure $D_T$ from preflight. Distinguish the observed departure from an unobserved, moving reference $B$. Between the forecast origin $L$ and the next sample $T$, hypothesize

$$
\theta \dot D = B-D,\qquad \tau \dot B=D-B.
$$

Before $L$, update $B$ by driving the second equation with the piecewise-linear path of measured signed deviations, starting with $D=B=0$ at launch. From $L$ onward solve the joint equations without further input. Calibrate two positive time constants in days, each from 0.5, 1, 2, 5, 10, 20, 40, 80, 160, 320. Minimize unweighted mean absolute error (MAE) on the 60 earlier Skylab forecasts only. Break ties within $10^{-12}$ by shorter $\tau$, then shorter $\theta$. Freeze both constants across tests. The next measurement can enter subsequent prefixes after scoring.

Compare to repeating the latest value, averaging the last two signed values, averaging all flight visits so far, a fixed preflight reference with exponential relaxation, and the optimally weighted last two measurements (a common convex weight learned on early Skylab, smallest minimizer). A transferable improvement must strictly beat each of these in every test. Report per-test MAE and wins, including without the tiny RNA and vitamin K tests. Secondary diagnostics use the error of predicted magnitude and the fraction correctly classified as moving closer to preflight. A tie in observed magnitude means no return.

## Data

Keep [earlier calibration and test splits](../combined/PLAN.md) and [the two subsequent tables](../combined/RANK_PLAN.md), nominal dates, preflight references and separate group series. Keep the 19 selected genes in their original three panels. As a sensitivity analysis, repeat the comparison on the remaining OSD-530 features using preflight floors of 1, 10 and 100 as before. Rows overlap and the contributors are the same six astronauts.

Add all rows with positive numeric group means before flight and on flight days 15, 30, 60, 120 and 180 from these two published tables. Predict the last three of those days from previous flight visits. Use log₂ of each reported mean divided by its own preflight mean.

- [Zwart et al. (2022), Table 1](https://doi.org/10.1152/japplphysiol.00024.2022), 13 serum markers in three groups. Exclude rows with no in-flight data. Repeat excluding markers shared with the earlier iron table, treating transthyretin as prealbumin and hsCRP as CRP.
- [Vitamin K status in spaceflight (2011), Table 1](https://doi.org/10.1002/jbmr.289), three markers. Use all observations, then the paper's alternative day-60 phylloquinone mean as a sensitivity check.

## How general can the result be?

1. Quantify how much information comes from before the last two visits. Reset $B_P=D_P$ at the penultimate visit $P$ with parameters fixed. Also initialize at the first flight measurement instead of zero, fit on visit indices instead of days, omit each calibration marker and each target day from scoring in turn, and vary the nominal RNA dates as in the original experiment. Keep these separate from model choice.
2. Write the prediction as a weighted average. For the restricted forecast $D_L+q(D_P-D_L)$ determine the continuous interval of weights $q\in[0,1]$ that could strictly beat persistence, and separately both persistence and equal averaging. Use the convex piecewise-linear absolute loss. Check the intersection across tests. These are retrospective feasibility checks, separate from forecasts.
3. On the common ISS schedule, allow **every** convex combination of preflight (zero) and the available flight measurements. Use a separate weight vector for each target date shared by all series and tables. Use linear programming to minimize the worst relative MAE compared with each table's better of persistence and equal averaging. Check both table averages and individual table-by-date comparisons. Supply a lower bound verifiable without the optimizer. Check sensitivity to the two new tables, to equal-weighting markers within groups, and to dropping one table at a time. If feasible, any weights using test outcomes are optimistic limits. If infeasible, delimit the family ruled out.
4. Check for automatic reversals. In each consecutive triple count strict reversals of signed changes and compute the least-squares fraction $q$ before clipping. Compare to the values implied by permuting the order of the three measurements, allowing ties. A shared middle sample can create an apparent restoring force even with no temporal information.

These are questions about transfer between published summaries. They cannot establish physiological feedback, individual kinetics or causation. Label follow-ups prompted by the results as exploratory.
