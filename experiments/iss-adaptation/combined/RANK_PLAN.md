# Freeze an exploratory ranking before two further tests

16 December 2026 · [Initial plan](PLAN.md) · [Search results](diagnostics.json)

The original probability model failed its transfer criterion. We then asked a weaker question. Within the same target date, can we order pairs of markers so that the marker moving closer to baseline receives a higher score than the marker that does not?

The [exploratory search](../combined_diagnostics.py) used early Skylab and **all five** already scored tests. It examined 11,540 directions and memory settings. Of these, 392 scored above half in every set. The best minimum concordance, with the tie breaks in the code, selected the following candidate.

$$
R=2z_M+z_V-z_{H_5}
$$

Use the original two endpoints of the latest interval for speed. Use the same signed linear interpolation and a five-day exponential integral. Each $z$ uses only the mean and population SD from the 60 early Skylab examples. Removing the constant and dividing by the positive magnitude coefficient gives approximately $M+1.785 V-0.167 H_5$ when time is measured in days. Use full precision in code.

## Further checks fixed before scoring the new tables

Use all markers with positive, numerical preflight and five in-flight central values in [Gabel et al., Table 2](https://doi.org/10.1136/bjsports-2020-103602) and [Smith et al. (2012), Table 4](https://doi.org/10.1002/jbmr.1647). Keep Smith's exercise groups as separate series. These tables are published and were located before this plan. No scores on them were used to select the candidate. The Gabel table uses medians. Smith's urine measurements share participants with an earlier chemistry test.

- Take the log₂ ratio to the table's preflight value. Forecast days 60, 120 and 180 from strictly earlier visits, starting with days 15 and 30.
- Within each target date compare every pair with different outcomes. A return means $|D_{\rm next}|<|D_L|$. Give each pair equal weight across target dates and ties half credit. Score the two tables separately.
- Compare the frozen rank against $M$ and all one-term deletions using the remaining weights unchanged. Report the original frozen logistic model as a further control. Report single-marker omissions, keeping the score fixed, and the same gain over magnitude for every ordering of the five flight visits. Shared markers and overlapping pairs preclude an independent-pair significance test.
- To support a transferable three-term ranking, require concordance above 0.5 and strictly above magnitude and all one-term deletions in **both** tables. Record all outcomes, including failures. Do not select any new weights from these tables.

This question concerns ordering only. The score does not supply a probability, a universal cutoff or an observed physiological onset.
