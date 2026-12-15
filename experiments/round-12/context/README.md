# Can a successor solve a problem by setting aside inherited advice?

**Round 12 · Finite mathematical experiment · 15 December 2026**

A solver makes one guess and fails. A successor inherits the failed guess and exactly the same observations. Should it inherit the solver's preference as well?

In this example, **ignoring advice helped when the cue was systematically wrong and hurt when it was useful**. A successor could often do better by learning when to reverse the cue. A change in the environment could make that calibration unreliable too.

## A case small enough to solve by hand

A hidden law selects some of five switches. The output is one if an odd number of selected switches are on. A law can be written as an integer mask. Call a law sparse when it selects at most two switches and dense otherwise.

Suppose we turn on each of the three lowest switches individually and observe 1, 0, 0. Four possible masks remain, 1, 9, 17 and 25. The first three are sparse. Suppose the actual mask is 25, the cue says sparse and the predecessor tries mask 1. Its guess is rejected.

- A successor following the cue chooses 9 or 17 and fails.
- A successor ignoring the cue chooses uniformly among 9, 17 and 25. It succeeds one third of the time.
- A successor that reverses the cue chooses 25 and succeeds.

If the truth were 9, reversing would fail. We therefore count the entire task space.

## Main result

The primary score is the probability that a successor recovers the exact hidden law given that the common predecessor failed. Each successor has the same three observations, one rejected proposal and one new proposal. All can inspect the same five calibration bits from other tasks. Only the decision rule differs. Each validity regime has the same marginal distribution of laws.

| Chance that the cue names the correct family | Follow the cue | Ignore the cue | Calibrate with five prior cases |
| ---: | ---: | ---: | ---: |
| 25% | 22.44% | 32.62% | **39.23%** |
| 50% | 32.57% | 32.57% | 32.57% |
| 75% | **46.17%** | 32.50% | 43.57% |

The cue is a single bit recommending one of two families. Calibration counts how often advice was correct in five independent historical cases. It follows the cue on three or more agreements, otherwise it reverses. At 25% validity this rule reverses with probability 459/512. The reliability regime is hidden from the solver.

At 25% validity, removing the preference gains **10.18 percentage points** over following it. At 75% validity, removing it costs **13.66 points**. With the uninformative cue all three scores agree exactly. With five independent coordinate probes the task is fully determined and every rule succeeds on the first attempt.

The failure condition changes which tasks a successor encounters. Compare policies *within* rows. For example, the small difference between 32.62% and 32.50% in the ignore column is a selection effect.

### Control for selecting failed tasks

We also let each policy make the very first guess, before any failure is known.

| Current cue validity | Follow | Ignore | Calibrate |
| ---: | ---: | ---: | ---: |
| 25% | 13.55% | 24.57% | 33.31% |
| 50% | 24.57% | 24.57% | 24.57% |
| 75% | 35.59% | 24.57% | 33.31% |

The same trade-off appears. The unconditional probability that either the predecessor or its successor succeeds is in [scores.csv](scores.csv), along with exact fractions for all three outcomes.

## Exploratory check after the main calculation

What if the old world rewarded inherited advice more than the new one does? We held the current task generator fixed at 25% cue validity and varied the source of the five calibration cases.

| Past cue validity | Calibrated successor after failure |
| ---: | ---: |
| 25% | 39.23% |
| 50% | 31.80% |
| 75% | 24.38% |

Ignoring the cue still yields 32.62%. When calibration is stale, it can be better to set the inherited preference aside. The complete sensitivity grid is in [sensitivity.csv](sensitivity.csv). This additional comparison was selected after examining the main result.

## How to reproduce it

Run from this directory using Python 3.10 or later. There are no external packages, random seeds, model downloads, or network calls.

~~~sh
python3 -B experiment.py
python3 -B sensitivity.py
~~~

[Protocol](protocol.md) gives the generator, budget, calibration and masking choices. [Main script](experiment.py) regenerates [evidence.csv](evidence.csv) and [scores.csv](scores.csv). [Sensitivity script](sensitivity.py) regenerates [sensitivity.csv](sensitivity.csv). Use Python's normal assertion mode. The results are exact expectations for the stipulated generator. Percentages in the text are rounded. There is no sampling uncertainty in the enumeration.

### Audit of the calculation

There are 32 masks, two possible cues and 4,495 unordered triples of distinct nonzero probes. For each triple, group the 32 candidate masks by their three visible labels. Each group yields two counts, a for laws in the recommended family and b for the others. Both cue orientations are counted. These counts are recorded in [evidence.csv](evidence.csv).

For cue validity v the group weight is a v + b (1 − v), omitting the common denominator 2 × 16 × 4,495. Each candidate in the favoured group has weight v, each other candidate has weight 1 − v. A uniform choice across all candidates therefore has hit weight [a v + b (1 − v)] / (a + b). A uniform choice in a nonempty favoured family has hit weight v. If that family is empty the rule falls back to the remaining candidates.

The predecessor guesses within the favoured family whenever possible. On failure, removing that proposal reduces a by one if a is positive, otherwise b by one. Apply the same hit-weight calculation to the reduced counts. Summing these weights and dividing by total predecessor failure weight gives the conditional rescue probability. For each distinct pair of counts the script checks this shortcut by explicitly summing over individual truths, parent guesses and successor choices. It also checks the calibration probability against all 32 five-bit calibration packets.

## What this tells us about a simulated descendant

The effect comes from the information transferred, its predictive reliability, and the decision rule. No larger world, additional intelligence or physical nesting was required. A useful next test would compare different problem representations at a fixed total cost, including the cost of generating and validating alternative solutions.

The calibration set is synthetic. The family cue is deliberately predictive or misleading. All solvers know the correct class of laws, can enumerate it, and can call an exact verifier once per proposal. The failed proposal itself may contain a trace of the predecessor's preference. Ignoring the cue removes direct reliance on that bit only. Equal proposals and observations do not equalize the cost of building solvers. No inference about conscious minds, novel discoveries or the probability that our universe is simulated follows from these numbers.
