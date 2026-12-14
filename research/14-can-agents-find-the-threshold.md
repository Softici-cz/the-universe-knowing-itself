# Can Agents Find the Threshold?

*The Universe Knowing Itself · Research note 14 · Round 08 · 14 December 2026*

In [the ideal experiment](13-what-survives-a-redraw.md) we knew where to put the threshold. Give an observer a distorted scale, a noisy sensor and a small calibration sample. Can it work out where to put the line? Does it help to let an AI researcher recruit another one?

## What each solver received

Three teams saw eight development examples and the same task. For each new pair of worlds the program would receive 48 labelled pairs of readings from A and 48 from B. Each pair of readings came from a separate run reaching a second block. World labels were randomly swapped. The solvers could use the following decision rule.

1. Choose a sensor threshold $t$ from 1 through 31.
2. Keep one bit per future run. For readings $x,y$ record whether $\min(x,y)<t\le\max(x,y)$.
3. For a batch of 29 qualifying runs from the same world, choose a count threshold $k$ from 0 through 30 and a label to predict when the count reaches $k$. Otherwise predict the other label.

This supplies the idea of comparing two readings. The experiment measures calibration of that idea. A separate test would be needed to find out who could invent it unaided.

## How we made the worlds

We kept the continuation probability fixed within a run. At the first success the machine resampled the branch with probability $r$ as in note 13. In each world pair the two values of $r$ were 0 and 1 for the main test, 0.3 and 0.7 for the weaker contrast. The negative control used 0 and 1 but showed the sensor only $4p(U)$, identical on both branches.

The sensor transformed its input $z$ into $\min(31,\lfloor32z^g\rfloor)$. We drew $g$ uniformly on a log scale from 0.45 to 3.8, and a replacement rate uniformly from 0.10 to 0.40, once per world pair. Each reading independently had this chance of replacement by a uniform random position from 0 to 31. Solvers saw only the integer readings and calibration labels.

## Three submissions, two controls and an upper bound

One solver worked alone. A second had an assigned statistician. A third decided what to delegate, then asked a specialist about errors correlated across nearby thresholds. The resulting program estimated a covariance matrix. The three submissions came from five separately briefed contexts in the wider round of twenty GPT-6.3-Astra roles.

The simplest adjustable rule picks the threshold with the largest absolute gap in observed crossing rates, breaking ties toward the lowest threshold. Like the fixed midpoint control, it cuts the future count at 29 times the midpoint of the two estimated rates, rounded up, and assigns high counts to the world with more observed crossings. An exact tie predicts A.

| Rule | Main, 160 pairs | Weaker, 120 pairs | Folded sensor, 80 pairs |
| --- | ---: | ---: | ---: |
| Fixed sensor threshold 16 | 71.02% | 55.82% | 50.00% |
| Largest calibration gap | **84.97%** | 59.93% | 50.00% |
| Solo | 83.96% | 59.51% | 50.00% |
| Assigned statistician | 81.77% | 57.64% | 50.00% |
| Chosen specialist | 81.95% | **60.39%** | 50.00% |
| Best permitted rule given the model | 92.25% | 72.52% | 50.00% |

For each simulated calibration we computed expected balanced accuracy on future batches. Given true crossing rates, each count is binomial. For example, if high counts predict A, accuracy is $[1+F_B(k-1)-F_A(k-1)]/2$, using the two count CDFs. Searching all $31\times31\times2=1{,}922$ choices gives the upper bound within this decision class. A separate implementation integrated the sensor model and summed the count probabilities directly. All 2,160 scores agreed within $6\times10^{-15}$.

## What did delegation buy?

The solo program met the primary target of 70% with a 95% interval of 81.63–86.10%, entirely above chance. On the main test it gained 12.94 percentage points over the fixed threshold. Against the simple largest-gap rule the difference was −1.00 point, paired interval −2.34 to +0.13. Eight of its 160 individual calibrations scored below chance.

The self-organized team scored 2.01 points below solo on the main test and 0.88 above it on the weaker task. The latter interval ran from −0.47 to +2.26 points. We resampled entire world pairs 10,000 times, preserving comparisons. These intervals describe variation across worlds with the programs held fixed.

**We obtained one program per arrangement.** The contexts shared a computing environment. Total model work was not metered. Repeating the task with independently generated teams and matched budgets would be necessary to compare delegation strategies. A cheap baseline earned a place in every future test.

The last column is a useful constraint on our original question. Once the sensor merges the two branches, no further reasoning about those records can recover which branch the machine kept.

[Reproduce round 08](../experiments/README.md#round-08) · [Next, two skies with the same pairs](15-two-skies-and-the-limits-of-waiting.md)

[Research index](README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
