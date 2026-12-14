# Two Rides, One Bit

*The Universe Knowing Itself · Research note 11 · 14 December 2026*

Two sensors follow the same track at different speeds. They collect the same energy and have identical distributions of instantaneous power. If the detector can keep only one yes-or-no answer for each photon, **which question should it ask?**

[Download the bilingual experiment](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/two-rides-one-bit.html) and open it locally. Try both rules with clean data, then flip a few percent of the bits. All results below are calculations or simulations. No lamp or detector was measured.

## Why the power histograms agree

Use the 60° geometry in [note 09](09-one-curve-in-three-worlds.md). At track position $y$ the relative power is $1/(1-y+y^2)$. Write $u$ for the fraction of travel time elapsed and $z=2u-1$.

| Ride | Position | Relative power |
| --- | --- | --- |
| A, constant acceleration | $y=u^2$ | $1/(1-u^2+u^4)$ |
| B, symmetric motion | $y=(1+z\sqrt{2-z^2})/2$ | $1/(1-4u^2(1-u)^2)$ |

At a uniformly random time, the two expressions for $y(1-y)$ have the same distribution by [note 03](03-two-universes-identical-observations.md). Applying the same function $v\mapsto 1/(1-v)$ preserves that equality. Both integrals equal $C$. A histogram sampled at independent uniform times cannot distinguish the rides. A fixed grid can expose their timing.

Assume a steady source, a sensor that faces it throughout, and independent photon arrivals conditional on a fixed count of 2,000. The density of arrival times is proportional to power. The probability of arriving before halfway is about 0.463588 for A and exactly 0.5 for B. The first rule calls a ride A if **at most 962** photons arrive before halfway. It was designed to limit false alarms under B.

## Letting an agent choose the question

A separately briefed context saw 60 labelled calibration rides and a short task description. It chose **“Did this photon arrive after 62.5% of the ride?”** It calls the ride A if **at least 759** answers are yes. For fixed sample size, a streaming detector only needs one running count. The bit describes the decision made at each arrival.

Balanced accuracy is the average of the two class-specific success rates. With 2,000 rides per class, it equals the fraction correct across all 4,000. The model column uses binomial probabilities. The simulation column uses the same held-out rides for every row.

| Record and rule | Model accuracy | Correct rides | Simulated accuracy |
| --- | ---: | ---: | ---: |
| First half, at most 962 | 94.8280% | 3,791 | 94.775% |
| **After 62.5%, at least 759** | **97.0088%** | **3,885** | **97.125%** |
| After 62%, at least 770, best split on the tested grid with known models | 97.0106% | 3,885 | 97.125% |
| Full arrival times with known models | — | 3,925 | 98.125% |

For the first rule the simulated hit rate was 1,884/2,000 = 94.20% and the false-alarm rate was 93/2,000 = 4.65%. The respective model predictions are 94.3314% and 4.6754%. Under the agent's rule the counts were 1,940 hits and 55 false alarms. The rule approached the grid benchmark. The agent's own forecast of 99% balanced accuracy was too optimistic.

### A paired check added during review

| True ride | Both correct | Only half correct | Only 62.5% correct | Both wrong |
| --- | ---: | ---: | ---: | ---: |
| A | 1,860 | 24 | 80 | 36 |
| B | 1,888 | 19 | 57 | 36 |

Changing rules corrected 137 mistakes and introduced 43. The net increase was **2.35 percentage points**, with a paired 95% bootstrap interval of 1.70 to 3.00 points. We resampled rides separately within each class 50,000 times using NumPy's default generator with seed 31241. This compares two complete rules, each with its own decision threshold.

## Why the better rule can fail

If every bit flips independently with probability $e$, the chance of a recorded yes changes from $p$ to $e+(1-2e)p$. Under B the half-time probability stays at one half. The later split has a smaller initial yes rate under B, so flipping bits pushes it towards the threshold for A. At 10% flips the archived simulation gave the later rule roughly 61% balanced accuracy. Recalibration on equally noisy data brought it back to about 91%. The interactive experiment keeps both thresholds fixed.

Clock errors are a separate problem. Moving the halfway mark earlier by 1% of the ride raised the first rule's simulated false-alarm rate to 25.6%. A physical test would need independent measurements of position, orientation, background, clock alignment and detector sensitivity. The simulator used the same optical law as the prediction. Agreement checks the implementation and says little about an actual sensor.

## What if only the archive survives?

A related test extends the [game in note 06](06-choosing-what-to-record.md). Each record contains a bit $b$ about the first block of five values and the total block count $K$. In 150 pairs of simulated worlds, a common set of patterns permits reaching block two. A subset $M_W$ in each world allows further progress if the second pattern is in a shared set $R$. Later continuation uses that same $R$. The two subsets have equal counts in every group defined by the number of ones. The old decision rule effectively asked only whether $K=1$. It achieved 50.007% balanced accuracy. A rule-aware procedure allowed to choose a different bit achieved 71.383%.

Can a new calculation rescue the old bits? We held each original question fixed and checked its entire joint distribution with $K$.

- **131 pairs had identical distributions.** Within each group, both worlds selected the same count of patterns in $M_W$ with bit 1. Given the reference quantile, each pattern in a group has equal weight. The counts for bit 0 then agree as well. This gives identical probabilities for every duration.
- **19 pairs retained information.** For each one, the following probability differed between worlds. Write $h(v)$ for the number of ones in pattern $v$. Integrating the probability of two specific patterns over the uniform reference gives

$$
P_W(b=1,K\ge3)=\sum_{v\in M_W,\,b(v)=1}\sum_{w\in R}
\frac{1}{11\binom{10}{h(v)+h(w)}}.
$$

Even perfect decisions on those 19 would cap **expected** balanced accuracy on the equally weighted archive at $(131/2+19)/150=56.33\ldots\%$. This assumes no other evidence. If the original patterns still exist, we can ask a new question of them. If only the selected bit and the duration survived, part of the evidence is gone.

[Reproduce the model values and the archive count](../experiments/README.md#two-rides-one-bit). The distinction between an unused signal and a lost one is the next question for this project.

*Round 06 used separate contexts of Claude Opus 5.5. The paired comparison and archive classification were added during review. These were synthetic tests.*

[Research index](README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
