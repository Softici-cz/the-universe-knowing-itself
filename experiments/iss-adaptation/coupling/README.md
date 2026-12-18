# Can we tell which way time runs without knowing which signal drives which?

18 December 2026 · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · [Proofs](THEORY.md) · [Czech interactive example](roles-cs.html) · [Reproduction](#reproduction)

**Yes in some systems. In others even an unlimited recording cannot help.** If exchanging two unknown roles has the same effect on the observed distribution as reversing time, then a fair random exchange makes the two directions indistinguishable. In one experiment, known roles gave 6,000 correct decisions out of 6,000. Hiding them made every single likelihood comparison a tie. The two components had different retention parameters.

A general result concerns **how much independent information about the roles can restore**. It applies to arbitrary dynamics when the hidden assignment is a single fair swap. We also tested two ways to infer orientation without supplying a graph. Both fail outside their assumptions. The flight data remain inconclusive.

![A Gaussian experiment loses the time direction under a role swap. Two equally reliable role clues can differ by 12.5 percentage points in time accuracy.](orientation.svg)

## A bound independent of the dynamics

The observer sees a film or its reverse with equal odds. Independently, another coin decides whether the two channel labels are exchanged for the whole film. The observer knows the statistical model but never sees the starting state before recording. A clue about the exchange is independent of the recording and playback given the exchange bit.

Convert each optimal accuracy $p$ to an advantage $2p-1$, so chance is zero and certainty is one. Let $L$ be the advantage in judging playback with labels known, $H$ with labels hidden, $C$ in judging the swap from the clue alone, and $A$ in judging playback from the film plus the clue. Then

$$
\max(H,CL)\le A\le H+C(L-H).
$$

**If the hidden recording alone is useless, the two advantages multiply.** For example, take a film whose direction can be judged with 90% accuracy given the correct roles, and only 50% otherwise. A clue that identifies the roles with 75% accuracy gives exactly 70% time accuracy. Even a very long film cannot beat the clue's role accuracy in this case.

Both bounds are sharp across recording laws. Our [periodic example](THEORY.md#sharpness-and-the-largest-possible-gap) has two individually reversible pulse trains. With labels supplied, their joint recording gives 100% time accuracy. Hiding the labels leaves 75%.

| Role clue | Accuracy for the swap | Optimal accuracy for time |
|---|---:|---:|
| A report on every trial, wrong one time in four | 75% | 75% |
| Correct label on half the trials, silence on the rest | 75% | 87.5% |

With silence the observer can still use the film. The **12.5 percentage point gap is the largest possible** under the assumptions. This is a decision-theoretic bound. It does not specify a physical time constant. If a cue reports a property of the same trajectory, the bound may fail. [One explicit counterexample](bounds.json) then goes from chance to certainty.

### Numerical checks of the bounds

- [Integer enumeration](bounds.json) reached both endpoints for all 4,851 triples on a grid with step 0.05 in advantage. [Direct probability calculations](cue.json) on 5,000 finite laws and role channels gave a maximum identity error below $3\times10^{-16}$. Half the laws were constructed to have complete role ambiguity.
- For a seven-frame binary input and a delayed noisy copy, exact labeled accuracy was 94.31%. Hidden accuracy was 50%. Both clues of 75% reliability gave **72.16%**, as predicted. In a separate binary XOR model the hidden recording retained information and the two clues gave 79.46% and 79.75%.
- In the Gaussian example with $a=0.6$ and 16 frames, labeled accuracy averaged over likelihoods was 98.83%. A 75% clue predicted 74.41%. The direct trials gave 74.44% and 74.54%. With $a=0.5$ and 64 frames the two direct accuracies separated to 77.15% and 83.72%. Each setting used 30,000 fresh clips. Across the 100 film and clue combinations direct results were within 0.59 percentage points of the likelihood averages on the same samples. The latter have estimated Monte Carlo standard errors under 0.10 percentage point.

## A cancellation between memory and coupling

The [previous test](../arrow/README.md) told the observer which channel supplied the input. Here the driver keeps a fraction $a$ of its previous state. The response keeps a fraction $b$ and receives $c$ times the previous driver. Each receives fresh independent unit Gaussian noise. We start in stationarity, standardize the population variances, remove both levels, and hide roles by shuffling the channels. Every scalar signal is time reversible.

Let $D=c^2/(1-ab)$ be the labeled divergence per transition in nats. With $c\ne0$, for three or more frames the exact condition for complete ambiguity in this model is

$$
a=b(1+D).
$$

At this point both channels have identical autocorrelations **despite different self-retentions**. Their cross-lag asymmetry survives if roles are known. With roles hidden, reversal has the same effect as swapping the two channels. For any positive $D$ we can choose $b=a/(1+D)$ and adjust $c$ accordingly. The [matrix checks](grid.json) extend to $D=1000$. The observer gets no help from different units or labeled noise scales.

| Driver retention $a$ at $b=0.3$, $D=1$ | Known roles, 16 frames | Hidden roles, 16 | Hidden roles, 256 | Hidden roles, 1,024 |
|---:|---:|---:|---:|---:|
| 0.10 | 98.75% | 81.48% | 100% | 100% |
| 0.35 | 98.77% | 67.93% | 98.33% | 100% |
| 0.50 | 98.97% | 58.27% | 82.70% | 96.67% |
| **0.60** | **99.08%** | **50%** | **50%** | **50%** |
| 0.70 | 98.93% | 58.05% | 83.03% | 97.50% |
| 0.85 | 98.78% | 71.50% | 99.52% | 100% |
| 0.95 | 98.52% | 81.05% | 99.98% | 100% |

These are [simulated decisions](trials.json) with a known forward model, integrating over assignments when needed. A reported 100% means all sampled clips were correct. Only the exact equalities proved separately hold for arbitrary recording lengths.

### Three channels can carry a different kind of information

For any centered Gaussian recording and a finite group of uniformly hidden permutations, the arrow disappears exactly when **some allowed relabeling turns the covariance into its time reverse**. This criterion applies after level removal. [The proof](THEORY.md#2-when-relabeling-hides-an-arrow) works for singular projected covariances as well.

Consider three channels in a cycle with identical individual autocorrelations. The edge weights in the reference direction are 0.25, 0.55 and 0.85. With a known cyclic order but unknown channel labels, the optimal rule scored 83.00% on 16 frames and **98.33%** on 64. Repeating a weight allowed a reflection and gave exactly 50%. Mixing both reflected orders with equal probability also gave exactly 50%. A fixed template guessed 50.77% in that last 64-frame control. The known order is real prior information.

## Two tests without a supplied graph

These observers use only the recording and a directional assumption. Neither receives the parameters, channel names, baseline or a labeled training set.

1. **Independent updates.** Fit all new values from the entire previous state in both directions. Choose the direction in which the remaining errors are less dependent across channels. The population score compares conditional total correlations.
2. **Autonomous component.** Look for any channel whose own present predicts its next state as well as the full present does. For each direction take the smallest improvement from including the other channels. Choose the direction with the smaller minimum. We added this rule after finding the sampling failure below.

| System and frames | Known model, hidden roles | Independent updates | Autonomous component |
|---|---:|---:|---:|
| Pair $a=0.35$, every step, 1,024 | 100% | 98.97% | 71.75% |
| Same dynamics, every second step, 1,024 | 97.00% | **3.15%** | **61.67%** |
| Pair $a=0.85$, every second step, 1,024 | 99.95% | 99.93% | 91.02% |
| Three different retentions, 64 | 100% | 99.60% | 57.77% |
| Three distinct weights on a cycle, 64 | 98.33% | 50.68% | 50.08% |
| Two binary signals, XOR updates, 64 | 99.94% | 99.92% | 49.12% |
| Same binary signals, every second step, 64 | 50% | 49.93% | 50.73% |

**Sampling can reverse the verdict.** Hidden intermediate events cause shared prediction errors. In 160 of 352 positive-retention, coupled, nonambiguous grid entries, taking every second frame reversed the population sign of the first rule. The grid contains both coupling signs and is a stress test, not a population frequency. In the 3.15% example the second rule improved accuracy by 58.52 percentage points with a paired Monte Carlo standard error of 0.69 points.

In the coupled triangular model with positive retentions away from cancellation, the second population rule gives the correct sign at every finite stride. We checked 312 additional cases. The smallest gap was just $7.9\times10^{-10}$ nats, too small to treat as a practical guarantee. A memoryless driver or an autonomous channel in both directions can defeat the rule. In the [binary process](THEORY.md#5-a-non-gaussian-example), retaining every second frame removes all orientation information even for the known model. See [binary results](binary.json) for the enumeration of every path up to seven frames.

## Flight data remain inconclusive

We tried both fixed rules on every unordered marker pair in the existing [Skylab group summaries](../responses/README.md), using log₂ measurements with no preflight reference, dates or gaps. In a two-channel model a regression with an intercept leaves $n-4$ residual degrees of freedom from $n$ visits. A full-rank two-dimensional residual covariance requires at least six visits. The four OSD-530 visits per phase and five aligned ISS visits cannot support this comparison. We did not pool unrelated markers to manufacture extra time steps.

| Skylab window | Pairs | Independent updates | Autonomous component | Common shuffles at least as high as first rule |
|---|---:|---:|---:|---:|
| First eight visits | 105 | 62/105 (59.05%) | 50/105 (47.62%) | 150/2,000 |
| Ten visits, 1989 edition | 91 | 53/91 (58.24%) | 46/91 (50.55%) | 362/2,000 |
| Ten visits, 1974 edition | 91 | 51/91 (56.04%) | 43/91 (47.25%) | 559/2,000 |

No original pairs were singular. In the 1989 edition the first rule gave 53.85% in raw units and ranged from 53.85% to 62.82% on omitting one marker at a time. See [all controls](flight.json). These are shared, uneven visits and previously studied group means. The [1974 NASA tables](https://ntrs.nasa.gov/citations/19750006310) and the [later reproduction](https://ntrs.nasa.gov/citations/19890010705) cover the same missions. ACTH and insulin differ in late coverage. Many pairs reuse the same measurements. Common time shuffles are diagnostics only. None of these counts establishes a physiological mechanism or a thermal arrow.

## Design and reproduction

The [initial plan](https://github.com/Softici-cz/the-universe-knowing-itself/blob/045c9df64af512020f103fa7654023846765cb4e/experiments/iss-adaptation/coupling/PLAN.md) preceded scoring. The [sampling extension](https://github.com/Softici-cz/the-universe-knowing-itself/blob/b25e4d543e07f85ea1ab23d17a32c64efa8bbd6f/experiments/iss-adaptation/coupling/STRIDE_PLAN.md) followed the first population calculations. The [role-clue plan](https://github.com/Softici-cz/the-universe-knowing-itself/blob/b22cc7256af11b3b6d4a4d2792c7565b058e0516/experiments/iss-adaptation/coupling/CUE_PLAN.md) followed the first simulations. The sharpness example and the 1/8 bound are further deductions. [Related literature and assumptions](THEORY.md#context-and-scope) limit any claim of originality.

Gaussian and binary main settings use 6,000 independent clips each, with shorter lengths sharing prefixes. We use random playback and random channel assignment. Ties within numerical tolerance earn half. The largest possible Monte Carlo standard error for an individual accuracy is about 0.65 percentage point. That uncertainty concerns simulated films only. The binary likelihoods know the binary alphabet. Gaussian likelihoods integrate out the unknown levels. The fitted rules estimate their own parameters.

Use Python 3.12 and the [pinned packages](../requirements.txt). The runs use no network or private records. From the repository root run

```sh
cd experiments/iss-adaptation
export OPENBLAS_NUM_THREADS=1
python3 -W error -m unittest -q
python3 coupling_trials.py > coupling/trials.json
python3 coupling_binary.py > coupling/binary.json
python3 coupling_flight.py > coupling/flight.json
python3 coupling_grid.py > coupling/grid.json
python3 coupling_cue.py > coupling/cue.json
python3 coupling_bounds.py > coupling/bounds.json
python3 coupling_figure.py
```

Open [roles-cs.html](roles-cs.html) locally to explore the bounds without an internet connection. The [offline tests](../test_coupling.py) compare the projected likelihood to a full first-difference calculation and check the exact finite examples. OpenAI Codex (GPT-6, 18 December 2026) assisted with mathematical development, source checks, programming, experiments, visualization and writing. Independent review remains open.
