# Can a longer recording replace a bit of memory?

18 December 2026 · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · [Czech interactive example](pamet-cs.html) · [Proofs](THEORY.md) · [Time scale](TIME.md) · [Reproduction](#reproduction)

**It depends on what the next frame can tell us.** Suppose a film of five interacting signals may have been reversed. The signals form a directed ring, but we have forgotten their order. A long film reveals which way the influence travels on screen. Without a reference we still cannot tell whether that is the usual direction. One saved yes-or-no answer about the wiring resolves that ambiguity. In 6,000 simulated films of 16 frames it gave **99.4% correct**. Hiding every detail of the wiring gave exactly **50%**.

This extends the [two-role experiment](../coupling/README.md) to many possible assignments. There are three distinct questions.

| Question | Finding |
| --- | --- |
| How many bits match the best fully informed decision exactly? | Color a graph of assignments that demand conflicting decisions. The five-channel example requires five bits for every finite length of at least five frames. |
| How many bits make errors vanish as the film grows? | At most one for an irreversible stationary ergodic process with a fixed finite group of uniformly hidden relabelings and complete observations. |
| What if the recording keeps repeating the same evidence? | One bit can leave the observer close to chance even when full calibration would give certainty. We give exact worst cases and a large-system limit. |

Here a bit stores a fact about the roles **before playback**. The observer knows the statistical model, receives no labeled initial state and sees the whole recorded film. An independent fair coin sets playback direction. We count neither the size of the film nor the memory needed to process it. [Research note 26](https://github.com/Softici-cz/the-universe-knowing-itself/blob/aa8e7ef4f9015a5e97f8c1b102ede876d1d2bb80/research/26-arrow-of-time.md) counts sensor answers per frame. Its [heat-flow experiment](https://github.com/Softici-cz/the-universe-knowing-itself/blob/aa8e7ef4f9015a5e97f8c1b102ede876d1d2bb80/research/arrow-of-time-memory.md) limits working memory between observations.

![Left, playback accuracy rises with time for one driven ring among many. Right, the worst-case fraction of the advantage retained falls as the number of possible assignments grows.](memory.svg)

On the left, each point estimates accuracy under a specified model. On the right, the lines give a limiting formula and the bars bound the finite worst case over a much larger class of models. They are mathematical bounds, independent of sampling error. The horizontal axis on the right doubles at every tick.

## Five channels, 24 possible circular orders

Each signal takes 0.6 times the previous value of its predecessor plus fresh Gaussian noise. We start in stationarity, remove all five channel means and scramble the names. The one-bit message says whether the successor of channel zero has a smaller observed label than its predecessor in the true forward order. The decoder averages over all orders consistent with its message.

| Frames | Hidden order | One bit | Full order | Decisions differing between one bit and full order |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 50% | 82.43% | 96.10% | 1,022 / 6,000 |
| 16 | 50% | 99.40% | 99.98% | 35 / 6,000 |
| 64 | 50% | 100% | 100% | 0 / 6,000 |
| 256 | 50% | 100% | 100% | 0 / 6,000 |

The same 6,000 independent clips supply prefixes at different lengths. At 16 frames the estimated standard error of one-bit accuracy was 0.10 percentage point. A 100% entry means no observed errors in that sample. For every pair of orders [a five-frame example](THEORY.md#3-coupled-gaussian-cycles) forces opposite decisions on an open set, however rare it becomes. [The checks](cycles.json) cover every pair for 3 through 6 channels, including all 7,140 pairs at six channels. The corresponding exact memory costs are 1, 3, 5 and 7 bits.

## What survives in the worst case?

Define advantage as $2p-1$ where $p$ is the probability of choosing the right playback direction. A fraction $f$ of the advantage means accuracy $1/2+f(p_{\rm full}-1/2)$. In the table, full calibration gives certainty and hidden roles give chance. We ask how well the **best message for each known model** does in the least favorable model.

| Six possible assignments, one bit | Retained fraction of advantage | Correct |
| --- | ---: | ---: |
| Worst case with three opposite pairs | 1/2 | 75% |
| First counterexample without pairing | 2/5 | 70% |
| Sharp worst case with arbitrary assignments | **12/35** | **67.14%** |

The last row mixes two kinds of three-frame pulse trains. Each individual trace looks the same in both directions. The joint order carries the signal. [The exact calculation](THEORY.md#six-roles-and-one-bit) checks 210 films and all 32 ways of grouping six assignments into at most two messages. With two bits the sharp fraction rises to $37/55$, or 83.64% correct under these assumptions.

More generally, let $N$ count possible assignments, which can greatly exceed the number of channels. If hidden roles erase the entire advantage and $2\le K=2^b=o(N)$, the worst retained fraction approaches

$$
\sqrt{\frac{2(K-1)}{\pi N}}
$$

in relative terms. At $N=1024$ with one bit, [finite bounds](scaling.json) put worst-case accuracy between 51.2457% and 51.2483% when full calibration gives certainty. The construction permits stationary mixtures that repeat the same evidence forever. The guarantee also has a [finite form](THEORY.md#5-arbitrary-assignments-with-a-specified-hidden-advantage) when the hidden film already reveals part of the direction.

## One active source among many

Consider $q$ independent rings. One chooses a favored direction and takes a fresh step in that direction with probability 0.75 each time. The others take fair steps. The saved bit tells us the favored direction, leaving the active index unknown. For four rings the first jump gives exactly 59.375% accuracy. If each ring repeats its first jump forever, accuracy stays there. With fresh steps it rises to 83.38% after twelve transitions and tends to certainty.

In this family a longer film can help identify the source. When both displayed signs become distinguishable and the active log likelihood against a neutral source concentrates at $nD$, the [leading transition](TIME.md#the-transition-with-time) occurs near

$$
b+nD/\ln 2\approx\log_2(2q),\qquad b\ge1 .
$$

Here $n$ counts transitions and $D$ is the evidence rate in nats per transition for an active source against a neutral one. At drive probability 0.75 this gives **5.30 transitions per bit** as a leading slope. The finite bounds apply to every encoding of the index and sign. Under a common central limit law the transition has a width proportional to $\sqrt n$ in bits. There is no fixed finite-sample exchange rate.

### Same leading rate, different short films

We matched $D$ across three models. The rotating sensor also preserves the long-run rate under complete jump sampling. All columns below use a single bit for the drive sign. The observer knows the family and its parameters.

| Measurement | 1 candidate, 8 steps | 64 candidates, 32 steps | 64 candidates, 64 steps |
| --- | ---: | ---: | ---: |
| Every jump of the three-site walk | 93.12% | 81.65% | 96.32% |
| Walk with pauses | 93.60% | 81.90% | 97.26% |
| Delayed noisy Gaussian copy | 84.44% | 81.01% | 96.37% |
| One rotating question per ring per frame | 92.98% | 80.94% | 96.19% |

For 4,096 candidates the full walk went from 51.07% at eight transitions to 94.46% at 96. [All 110 settings](trials.json) report both empirical decisions and mean posterior probability of the best decision. The table uses the latter. The largest estimated Monte Carlo standard errors were 0.71 and 0.23 percentage point respectively. The two estimates differed by at most 1.36 points. Each setting uses 5,000 independent trials. Different candidate counts share neutral samples within a model and length. For efficiency the active source is generated first, and the decoder uses a permutation-invariant sum. [The tests](../test_calibration.py) check invariance and compare likelihoods with independent calculations.

### A sensor can see a drive and miss the direction

[Exact counts](sensor.json) at twelve transitions use thirteen observations per ring. We optimize the one-bit role message for each case.

| Sensor | One possible ring | Four possible rings |
| --- | ---: | ---: |
| Always ask about site zero | 50% | 50% |
| Ask about sites 0, 1, 2 in turn | 96.08% | 82.35% |
| Record the full path | 96.57% | 83.38% |

The fixed probe can detect a change in return probability yet gives identical laws for the two directions. For the rotating probe the compatible jump counts span at most two for any single archive. This [controls both likelihoods](TIME.md#the-two-one-bit-probes). It requires a known probe schedule applied after selecting the playback direction and observation of every jump.

## Interpretation and limits

A long record may reveal how the components interact while leaving two opposite interpretations equally probable. Calibration can break this symmetry. Further observations help only to the extent that they distinguish the relevant alternatives. The worst-case guarantee, the long-film result and the time scale have different hypotheses.

This extension uses mathematical examples and simulated records. The [earlier flight comparisons](../coupling/README.md#flight-data-remain-inconclusive) remain inconclusive. The models do not establish an adaptation mechanism in astronauts, a thermodynamic arrow or a universal physical constant. A useful next test would hide some jumps and correlate the neutral modules, then check whether the information rate still predicts the transition. The present independence proof does not cover that setting.

## Reproduction

The [initial plan](https://github.com/Softici-cz/the-universe-knowing-itself/blob/c63789f4daf66b33a2ca99f73a6cbc7119ae6e7a/experiments/iss-adaptation/calibration/PLAN.md) preceded the numerical checks. The [extension](https://github.com/Softici-cz/the-universe-knowing-itself/blob/453b102adee2d689f07b1a356383bbeaf8e5a052/experiments/iss-adaptation/calibration/GENERAL_PLAN.md) followed the first six-role counterexample. The large-$N$ result is a further exploratory deduction. [Related work](THEORY.md#relation-to-earlier-work) includes the known one-bit INDEX game bias. No priority claim is implied.

Use Python 3.12 and the [pinned packages](../requirements.txt). For regeneration of the optimization candidates only, install [the SciPy supplement](../reference/requirements.txt). All computations run offline. From the repository root run

```sh
cd experiments/iss-adaptation
export OPENBLAS_NUM_THREADS=1
python3 -W error -m unittest -q
python3 -W error calibration_general.py
```

This verifies [110 exact certificates](general.json) including 56 direct pulse checks. To regenerate all the recorded outputs from this directory run

```sh
python3 calibration_codes.py > calibration/codes.json
python3 calibration_cycles.py > calibration/cycles.json
python3 calibration_sensor.py > calibration/sensor.json
python3 calibration_trials.py > calibration/trials.json
python3 calibration_limit.py > calibration/limit.json
python3 calibration_general.py --solve > calibration/general.json
python3 calibration_scaling.py > calibration/scaling.json
python3 calibration_figure.py
python3 calibration_demo.py
python3 -W error -m unittest -q
```

[Paired checks](codes.json) include 666 comparisons with integer optimization and 144 random comparisons with exhaustive partition search. [Large-film bounds](limit.json) use binomial tail sums. Open [pamet-cs.html](pamet-cs.html) locally to explore the simulated results and exact guarantees without a network connection. The page embeds selected output values and the refresh script updates them in place.

OpenAI Codex (GPT-6, 18 December 2026) assisted with mathematical development, literature checks, programming, experiments, visualization and writing. Independent review remains open.
