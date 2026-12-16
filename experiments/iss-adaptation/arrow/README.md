# Can we tell which way time runs without a baseline?

16 December 2026 · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · [Initial plan](https://github.com/Softici-cz/the-universe-knowing-itself/blob/3b3bc205168912f859ae724b59a66f5f60a06fe7/experiments/iss-adaptation/arrow/PLAN.md) · [Follow-up plan](https://github.com/Softici-cz/the-universe-knowing-itself/blob/6dd71ce050bc1def835211dfb481633510b652cd/experiments/iss-adaptation/arrow/SCALE_PLAN.md) · [Derivations](DERIVATION.md) · [Reproduction](#reproduction)

**Sometimes.** The same simulated system gave **50%** from its response alone and **70.9%** from changes in its input and response together. Neither needed a pre-recording value. On real flight data a fixed rule for slowing changes scored **50.82%** across eight ISS tables. It failed the planned test of transfer to every table.

A hidden starting point is compatible with a visible direction. The essential question is whether the available measurements have different distributions in forward and reverse order, and whether we know which distribution corresponds to forward playback.

## What the observer receives

We give the observer a sequence or its exact reverse with equal odds. The task is to label the playback direction. We hide the preflight reference, dates, gaps and end labels. The observer sees both ends of the clip. When using two channels we assume their identities and the expected direction of coupling are known. With no convention separating a process from its reverse the labels are interchangeable.

The [previous order test](../reference/README.md) counted turns. A recording and its reverse have the same number of turns. Our new three-frame rule calls the end with the **larger adjacent absolute change** earlier. For example, 10 → 6 → 5 is consistent with slowing down. So is 1 → 5 → 6. Reversing either sequence flips the decision. For longer records the [fixed weights](PLAN.md#flight-data) compare early and late change magnitudes. Ties count as half. For observations we score both directions of each film as a single case. The [related observer experiment](https://github.com/Softici-cz/the-universe-knowing-itself/blob/832ed2368dad156fe1552977a05aeb4d6e854840/research/26-arrow-of-time.md) concerns storage available to an observer. Here memory means persistence of a difference in the system itself.

## How memory and adaptation enter

The exact general limit on optimal accuracy is $(1+\mathrm{TV}(P,P^R))/2$, where TV measures how much the **observed** forward and reverse distributions differ. Even long memory can leave TV equal to zero.

For a more specific relation take a deterministic scalar trajectory with additive noise symmetric under time reversal and sign inversion. Write $d_0,d_1$ for the two noiseless changes. The slowing rule obeys

$$
p_{\rm slow}-\tfrac12=2\bar g(d_0^2-d_1^2).
$$

The [derivation](DERIVATION.md) defines $\bar g$ from the noise in the endpoint and curvature contrasts. For a scalar autonomous system $d_1/d_0$ measures how much of a difference between neighboring states survives one step, when $d_0\ne0$. At short equal intervals, for a smooth locally contracting scalar flow and a fixed regular noise law,

$$
p_{\rm slow}-\tfrac12 \simeq 4g(0,0)\,\frac{\text{adaptation speed}^2}{\text{local contraction time}}\,\Delta^3.
$$

This is a conditional prediction about a decision rule. It gives no universal threshold. We have no independent measurement of the latent speeds, contraction times or noise distribution in the ISS tables.

## Experiment 1 · Catching a transient

[Simulation results](trials.json) · [Scale checks](scale.json) · [Signed examples](general.json)

The initial experiment ran 140 settings with 100,000 independent clips each. It randomized playback and, for transients, the offset and direction of the departure. The largest discrepancy in 129 analytical accuracy checks was 2.66 Monte Carlo standard errors or less. Monte Carlo errors measure numerical uncertainty within the models.

![Delaying the first observation reduces accuracy. The peak of normalized short-interval gain shifts for a mixture of rates.](orientation.svg)

For exponential decay let $r$ be the fraction of a departure retained each interval and $1-r$ the fraction corrected. With $r=0.5$, initial departure four noise standard deviations and no delay, the following results use independent Gaussian measurement errors.

| Frames | Method after removing the level | Exact | Simulation |
|---:|---|---:|---:|
| 2 | One difference, unknown sign | 50.00% | 50.00% |
| 3 | Larger absolute change first | 65.31% | 65.15% |
| 5 | Fit the known shape in both directions | 85.60% | 85.62% |
| 9 | Fit the known shape in both directions | 97.47% | 97.44% |

Delaying the three-frame recording by one interval reduces its exact accuracy to **55.75%**. Waiting three intervals leaves **50.43%**. At a fixed sampling interval a longer recording lets the known-shape method see more of the approach to a stable level.

### A limited scale ratio

We wrote down a follow-up prediction after the initial results. Compare systems with a fixed delay $w>0$ before the first measurement. Let $\tau$ be initial departure divided by initial speed. For an exponential and the power family $(1+t/(p\tau))^{-p}$, the most detectable $\tau/w$ tends to **2/3** as spacing $\Delta$ becomes very short compared with the wait. This follows analytically for every $p>0$ under the [stated conditions](DERIVATION.md).

| Exponential, initial signal / noise 4 | Best $\tau/w$ | Gain over half, in probability units |
|---|---:|---:|
| $\Delta/w=1$ | 1.1413 | 0.06133 |
| $\Delta/w=0.1$ | 0.7299 | 0.000371 |
| $\Delta/w=0.001$ | 0.6673 | $4.93\times10^{-10}$ |

At the shortest spacing, five curves and four noise laws gave 0.66729–0.66734. **The advantage itself tends to zero.** We computed the smallest gains directly from probabilities. The simulation cannot resolve them. With equal contributions of two exponential rates, 0.2 and 1.8, the leading peak moved to about **0.973**. Changing the definition of the time scale also moved the ratio.

Independent simulations of 200,000 clips per setting checked the probability calculation at measurable gains. The 24 symmetric cases were within 2.88 Monte Carlo standard errors. As a negative control, skewed errors gave 57.81% for one sign of the exponential against 60.63% from the symmetry formula. The opposite sign gave 63.36% against 60.55%.

### How the rule can fail

We explored six further trajectories under the same four symmetric noise laws, 200,000 blinded clips per case. The largest difference from the signed rectangle estimate was 2.10 paired standard errors or less. Here are the independent unit Gaussian results.

| Latent triple | Interpretation | Exact | Simulation |
|---|---|---:|---:|
| 0, 4, 6 | Half of a difference retained | 79.29% | 79.39% |
| 0, 4, 7 | Three quarters retained | 65.85% | 65.89% |
| 0, 2, 4 | Constant speed | 50.00% | 49.87% |
| 0, 1, 4 | Accelerating | 20.85% | 20.85% |
| 0, 4, 0 | Symmetric pulse | 50.00% | 50.01% |
| 4, −1.296, −1.586 | Damped oscillation, first three integer times | 97.95% | 97.92% |

The first two maps are $\phi(x)=4+x/2$ and $\phi(x)=4+x/2+x^2/16$. They have the same first change and derivative at zero. Their finite-step retention differs. The accelerating path is informative in the opposite direction. On $4e^{-t/4}\cos(2t)$ over $[0,1]$ with 10,000 intervals, the exact advantage was positive in 3,389 windows and negative in 6,610. Opposing contributions can cancel when local scores are added. These overlapping windows describe one path.

## Experiment 2 · A stationary system

A random input $X$ drives a response $B$ one step later. The response retains a fraction $r$ of its old value. The unobserved starting state is drawn from stationarity. We compared observers on the same simulated clips with $r=0.5$, gain 2 and noise standard deviation 1.

| Three observed frames | Information available | Accuracy |
|---|---|---:|
| Response alone | Any rule, theoretical optimum | **50.00%** |
| Response alone | Slowing rule, simulated | 49.85% |
| Both channels | Sign of a lagged contrast, unknown levels | 60.01% |
| Both channels | Model likelihood on changes, unknown levels | **70.94%** |
| Both channels | Full likelihood with population levels known | 78.63% |

Any single fixed scalar projection of this stationary Gaussian system is time reversible. Its autocovariance is even and determines the Gaussian law. The joint record preserves the input–response lag. The full comparator integrates over the starting state. It has more information about the population levels.

In a separate sampling test we kept three frames with gaps of one, two or four time steps. The model using changes scored 70.80%, 58.79% and 52.05% respectively. Nine consecutive frames gave 94.75%. Two frames and unknown levels gave 50%.

Even the mean log likelihood ratio does not fix accuracy. At zero retention and unit gain and noise, Gaussian inputs gave 78.98% with the full likelihood. Making inputs rare pulses with the same variance gave 51.96% at a pulse probability of 1%. Both three-frame laws have **exactly 2 nats** of forward-to-reverse relative entropy. Almost all sparse clips contain no pulse. The sparse model has an [analytical ceiling](DERIVATION.md) of 51.97% overall.

## Experiment 3 · Astronaut group measurements

[Flight and postflight results](flight.json) · [Additional controls](controls.json) · [Input definitions](../arrow_data.py)

The primary test hid preflight and the first two ISS visits. It used nominal days 60, 120 and 180 on a log₂ scale. Each row represents a published group series. We required above-chance performance in every table. The table average gives the three vitamin K rows as much total weight as the 39 serum rows. The pooled result gives each row equal weight.

| Table | Correct | Wrong | Tied | Accuracy |
|---|---:|---:|---:|---:|
| Smith, blood | 4 | 4 | 4 | 50.00% |
| Crucian | 6 | 4 | 0 | 60.00% |
| Zwart, iron | 10 | 8 | 4 | 54.55% |
| Gabel | 7 | 10 | 3 | 42.50% |
| Smith, urine | 7 | 16 | 3 | 32.69% |
| Zwart, serum | 18 | 14 | 7 | 55.13% |
| Zwart, vitamin K | 2 | 1 | 0 | 66.67% |
| Okada | 9 | 11 | 0 | 45.00% |
| **Pooled** | **63** | **68** | **21** | **48.36%** |
| **Equal table weights, primary** | | | | **50.82%** |

Four tables exceeded half, one tied and three fell below. Among 120 common permutations of all five visits, 60 scored at least as highly on the final triple. This is a descriptive check. The visits need not be exchangeable. Original units gave 50.58%. Using all five visits gave 51.36% with equal table weights and 50% pooled. A classifier trained on normalized changes in the other tables gave 37.57%, or 36.29% with all Zwart tables held out together as well as both Smith tables. We kept the planned direction. Flipping it after scoring would use the test labels.

Skylab gave 7/15 correct on the first eight visits. The 14 complete ten-visit series gave 10/14 in the 1989 edition and 9/14 in the 1974 edition. They describe overlapping observations on a different and uneven calendar.

### NASA OSD-530 · A phase change

We checked the two pinned group workbooks for matching normalized means across 26,845 RNA features. We used the four flight and four postflight visits separately. The postflight columns were new to this test. Both phases come from **the same six astronauts**. The earlier analysis and published results informed the selection of 19 features. The three panels summarize their median log₂ increments.

| Four visits, no calendar supplied | During flight | After return |
|---|---:|---:|
| Previously selected rows | 19/19 | 6/19 |
| Panels | 3/3 | 0/3 |
| Other 26,826 rows, ties half | 55.11% | 45.68% |
| Other rows with positive values at all visits | 61.49% | 41.45% |

Four-frame decisions compare only the magnitudes of the first and last changes. For the selected rows the median magnitudes were 1.083 and 0.311 in flight, then 0.302 and 0.422 after return. Four of 24 whole-column orderings gave 19/19 in flight. Permutations within either endpoint pair leave its absolute change unchanged. The apparent perfect result is much less restrictive than 19 independent decisions.

We ran the following checks after seeing the phase difference.

- Subtracting the shared shift estimated as the column median of row-centered background values gave 18/19 and 9/19. Varying the log pseudocount from 0.1 to 1 to 10 left the original 19/19 and 6/19 unchanged.
- For each selected feature we matched 100 background rows by log of one plus within-phase mean abundance, allowing reuse. The mean comparison accuracies were 81.05% and 27.89%. Some matches were poor. Requiring all 100 neighbors within a factor of two in one plus mean left just six selected features in flight and nine after return. Their scores were 100% and 33.33%, compared with 67.83% and 39.44% for matched rows. The subsets can differ between phases.
- **Calendar supplied for this diagnostic only.** Dividing changes by nominal gaps gave 19/19 and 15/19. Nominal days were 5, 30, 60 and 120 after launch and 3, 30, 60 and 120 after return. Actual windows vary and the last in-flight visit could be tied to return. This check is sensitive to the assumed gaps. Even a constant slope of magnitude two in independent unit Gaussian noise gave 49.71%, 20.63% and 78.99% for gap pairs (1,1), (1,2) and (2,1) under the original blind rule.

These results do not establish reversal of a biological process. Shared normalization, different contributors, uneven sampling, selection and correlated markers can all affect the result. Row counts do not measure independent subjects. We did not apply independent binomial tests to these rows.

### Data and scope

The [ISS tables](../reference/README.md#data-and-scope) and [earlier measurements](../combined/README.md#data-and-limits) are public summaries previously analyzed in this project. For [NASA OSD-530](https://osdr.nasa.gov/bio/repo/data/studies/OSD-530) see [Husna et al.](https://doi.org/10.1038/s41467-023-41995-z) and the sampling windows in [Cope et al.](https://doi.org/10.1038/s43856-024-00532-9). Only group summaries were used. The flight analysis is retrospective. The signed examples and the local limits beyond the scale plan are exploratory.

The most informative independent test would hide dates and baseline in equally spaced recordings of a known input and its response. Compare the response alone with the paired changes, reversing each recording as a unit. Hold entire participants and studies out of any fitting. Estimate measurement noise and retention independently of the clips being scored. This would test the conditional mechanism that the existing group summaries cannot identify.

## Reproduction

Use Python 3.12 and the [pinned packages](../requirements.txt). From the repository root run

```sh
cd experiments/iss-adaptation
export OPENBLAS_NUM_THREADS=1
python3 -m unittest -q test_model test_skylab test_opposing test_delayed test_exposure test_combined test_reference test_arrow
python3 arrow_trials.py > arrow/trials.json
python3 arrow_flight.py --download > arrow/flight.json
python3 arrow_scale.py > arrow/scale.json
python3 arrow_controls.py > arrow/controls.json
python3 arrow_general.py > arrow/general.json
python3 arrow_figure.py
```

The [tests](../test_arrow.py) run offline. The flight command verifies the two [SHA-256 checksums](../source.py) and only downloads missing group workbooks. Cached files can be used without `--download`. No workbooks or participant records are committed. The JSON files preserve seeds, parameters, counts, empirical errors and control results.

OpenAI Codex (GPT-6, 16 December 2026) assisted with the hypotheses, derivations, source checks, programming, tests, visualization and writing. Independent review remains open.
