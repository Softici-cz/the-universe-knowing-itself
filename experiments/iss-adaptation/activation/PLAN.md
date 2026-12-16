# Delayed activation · analysis plan

16 December 2026 · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8)

The [preceding analysis](../responses/README.md) asked whether adding opposing responses improves prediction. Here the fast response starts at launch. A slower response can start later. We have seen the historical publications and earlier experiments. This is a retrospective plan written before fitting the delay models.

## Time versus response level

Use $g(t;\tau,d)=1-\exp[-\max(0,t-d)/\tau]$. Fit the signed, opposing response $s[A g(t;\tau_f,0)-B g(t;30,d)]$ with $A,B\geq0$. Keep the earlier penalty of 0.01 on the sum of squared amplitudes, added to mean squared residual. Choose orientation and amplitudes per series using only earlier visits. If there is no support after the start of a term, its coefficient is zero.

Compare three rules for the second start. Each has an immediate control and a never-start control.

1. Common delay in days, chosen from 0, 1, 2, 3, 5, 7, 10, 14 and never.
2. First crossing of an absolute observed log₂ change from preflight. Use levels 0, 0.025, 0.05, 0.1, 0.2, 0.4, 0.8, 1.6 and never. Interpolate linearly from launch (zero) through the training observations to the first positive or negative crossing. Without a recorded crossing use the fast response alone. Also test activation at the first qualifying sample without interpolation.
3. Reaching a fraction $q$ of the modeled fast response. Test 0, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95 and 1 (never). For a common fast scale this is precisely a reparameterized time delay. To distinguish these hypotheses, also vary the fast scale by marker. Select it from 2, 5, 10 and 20 days by fitting a single penalized exponential to that marker's training prefix, then keep it fixed for all rules in that comparison.

Use 5 days as the main fixed fast scale. Also try three and four terms with alternating signs, the earlier 5, 30, 60 and 120 day scales, and strictly increasing finite delays for terms 2 onward from the day grid. Compare with simultaneous starts for the same term count. A fit may switch off terms.

## Choose once and transfer

Use mean absolute log₂ error, weighted equally per marker and target within each test. Forecast each target from all strictly earlier flight visits. Use the same preflight references as in the earlier experiments. The new blood chemistry study uses log ratios to the paper's main preflight means.

- **Calibration.** Choose each rule's single shared setting by forward prediction at Skylab days 13.5, 20.5, 28.5 and 38 (60 errors). Use the lowest grid setting on a tie. Never use a later visit to estimate an earlier forecast.
- **Later Skylab.** Freeze those choices. Test days 46.5 and 58.5 (30 errors). Summarize the two three-sample windows at days 73 and 82 separately under both NASA editions.
- **ISS plasma RNA.** Predict the nominal day-120 visit from days 5, 30 and 60 for the original three OSD-530 panels.
- **Additional ISS study.** Use every blood marker with in-flight measurements in [Smith et al. (2012), Table 3](https://doi.org/10.1002/jbmr.1647). Keep the two exercise groups separate. Use days 15 and 30 to start, then forecast days 60, 120 and 180 in sequence (36 errors). Group composition changes across visits.

Keep these evaluations separate. A portable threshold should be finite, nonzero, stable to deleting calibration markers or visits, and improve on immediate and absent compensation, the common clock and both the recent two-visit and all-history means in **each** of the three main tests. A clock must beat its immediate, never and average controls. For multiple terms also require improvement over the smaller models. Report full calibration profiles, trigger support, comparison with fixed or variable fast scales, and sensitivity to the amplitude penalty. Mark all later diagnostics as exploratory.

These data can test predictive transfer of a specified rule. They cannot establish a universal physiological mechanism from group averages.
