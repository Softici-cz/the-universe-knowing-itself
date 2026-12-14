# Choosing What to Record

*The Universe Knowing Itself · Research note 06 · 14 December 2026*

In [note 04](04-the-mathematics-of-the-missing-bit.md) we chose the missing bit ourselves, knowing both rules. Can a program choose a useful bit **without** knowing how the two worlds were built?

## The setup

Each trial draws a fresh reference X and then blocks of k values from the same continuous distribution. A block is written as k bits, where 1 means "below X". The trial continues while the block pattern lies in a hidden set S and stops at the first pattern outside S. The archive records only K, the number of blocks read.

We generated 400 new pairs of worlds in four families. In three families both members allow the same number of patterns with each number of ones (k = 5, 6 and 7). The fourth family used exactly matched distributions of the continuation probability, built from the pair in note 03 (k = 5 to 8, only 23 distinct profile classes).

**Proven.** In every pair, K has the same distribution in both worlds. Given the reference percentile u, a block continues with probability q(u) = Σ a_j u^j (1−u)^(k−j), so P(K > n) = E[q(U)^n]. The pairs share either the polynomial q or the distribution of q(U). Any rule that sees only K therefore has balanced accuracy exactly 1/2.

## The test

Two AI contexts saw only a short task description and 30 labelled development pairs. Each wrote a program that, for every new pair, looks at 200 calibration trials per world and then fixes **one yes-or-no question about the first block**. On held-out data the program sees only K and the answer, for 29 trials, and must say which world produced them. Programs were hashed and locked before any test data were opened. A separate context ran them unchanged.

Before the test we chose the primary program and the strongest simple baseline from development data, and locked that choice. The baseline learned a subset of patterns from differences in continuation frequency. Success against chance needed a lower 95% bound above 0.5. Practical success needed a lower bound above **+5 percentage points** over the baseline in the primary family (k = 5), from a pair-level bootstrap with 10,000 resamples.

| Family (100 pairs each) | Primary program | Simple baseline | Rule-aware reference | Difference to baseline [95% CI] |
| --- | ---: | ---: | ---: | ---: |
| k = 5 (primary) | 0.985 | 0.925 | 0.989 | +0.060 [+0.046, +0.075] |
| k = 6 | 0.975 | 0.919 | 0.996 | +0.056 [+0.045, +0.068] |
| matched q(U), k = 5–8 | 0.950 | 0.908 | 0.994 | +0.043 [+0.032, +0.054] |
| k = 7 (held out) | 0.957 | 0.885 | 0.998 | +0.072 [+0.062, +0.083] |

K alone and the bit alone each scored close to 50% in all four families. A question about the number of ones paired with K scored close to 50% in the three families with matching counts. **It reached 85.71% in the matched-distribution family.** There the two rules can have different pattern counts even though they give K the same distribution. The question preserves a relationship that K alone loses.

[Recompute these means](../experiments/README.md#check-the-published-results) from the balanced accuracies for each pair.

**Result.** The programs were far above chance. **They did not meet the pre-registered practical threshold** (lower bound +0.046). Even the rule-aware reference would have failed it on this test (+0.064 [+0.0496, +0.0795]). The threshold was almost unattainable against this baseline, and we should have computed that before the test.

## What the programs actually found

Both programs mostly asked, in effect, **"would world A have stopped on this pattern?"** With exact knowledge of the rule, that answer always agrees with "K = 1" in world A. An estimate learned from calibration can be wrong. Any disagreement points to world B. This follows directly from the stopping rule: K = 1 exactly when the first pattern lies outside S, and the development data show it.

**Exploratory, after unblinding.** A trivial version of that question, which marks only the patterns after which world A continued in calibration, reached 0.950 for k = 5. The primary program scored about 3.5 percentage points higher. Against a second variant using both worlds (0.948), the gap was 3.7 points. Completing unseen patterns appears to account for much of the gain. That modelling matters more as k grows. With 2^k patterns and only 200 calibration trials, the trivial version falls below the baseline for k ≥ 6.

## Controls

- **Same rule under two labels:** no method separated them.
- **Pairs where K differs:** K alone reached 0.83.
- **Noise in the transmitted bit:** at 1% the primary program's lead vanished for k = 5 (−0.009, not significant). At 5% and 10% it fell well below the baseline. The programs had learned that some answer combinations were impossible, and a single flipped bit broke that inference.
- **Relabelling positions or flipping orientation in both calibration and test:** results did not change, so the methods were equivariant. Relabelling only the test data reduced every method to about 0.5.
- **Shuffling answers within each set of 29:** accuracy fell to 0.50–0.53. The two lists survive, but the link between a particular answer and its waiting time is lost.

## When does recomputation help?

A separate context received 100 archives and the definitions of the two candidate worlds for each. Its task was to predict what would decide between them: recomputation, repairing a damaged record, a new measurement in the same interface, or nothing in this interface (with a proof). It was right in 94 of 100 cases, and all 25 "nothing in this interface" proofs were correct. A permutation placebo of equal cost averaged 0.25. One quarter of the cases follow from the world definitions alone. The context's catalogue of likely defects also matched how the same model generated the defects, so this measures shared assumptions as much as diagnosis.

## What would we keep?

If two worlds give K the same distribution, more processing of K cannot distinguish them. A bit stored alongside each K can change that conclusion. In the primary family, breaking those links reduced the primary program's accuracy to 50.2%. We have yet to test whether an AI trained on human archives inherits human choices of what to record.

**Try a related thought experiment.** In [Two Rides, One Bit](../experiments/two-rides-one-bit.html), two trips collect the same energy. Sorting the power readings hides the difference. Keeping the time of each detection, even approximately, reveals it. [Download the interactive model](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/two-rides-one-bit.html) and open it locally. We designed this example after the study. It has not been tested with a physical sensor.

We used separate contexts of one AI model. The public data allow a check of the main scores. The original model sessions and calibration records remain outside this repository.

[Next · Waiting times and a near miss](07-a-near-miss-and-transcendental-waiting-times.md)

[Research index](README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
