# Can the Noise Share Estimate Q?

*The Universe Knowing Itself · Research note 10 · 14 December 2026*

A filter designer might like to replace a fit to a whole spectrum with two power readings. The identity in [note 09](09-one-curve-in-three-worlds.md) makes that look plausible. **The proposed shortcut missed the accuracy target at every hidden setting.** A second version did better, though the established fit remained more accurate.

These results come entirely from simulation. We had no independently calibrated physical recording for this comparison.

## What the two readings measure

Take a linear oscillator driven by white force noise. Let $f_0$ denote its undamped natural frequency. Divide the displacement noise power below $f_0$ by the total displacement power. In the ideal model that fraction is $B(Q)$, independent of the drive amplitude. Since $B$ decreases strictly, a measured fraction determines a unique estimate of $Q$ whenever it lies in the range of $B$.

There is a second way to measure the same number. Velocity weights the spectrum by the square of frequency. The identity $G_Q(1/x)=x^4G_Q(x)$ therefore makes the fraction of velocity power **above** $f_0$ equal to $B(Q)$ in an unlimited band. We call the average of these two fractions the mirror share.

An error in the dividing frequency moves one fraction up and the other down. In the ideal model their derivatives at $f_0$ have equal magnitude, so the error cancels **to first order**. Finite bandwidth matters. In this setup the velocity fraction shifted by about +0.0007 to +0.0056.

## The test fixed before evaluation

A separately briefed AI context specified the methods before the four hidden settings were generated from a committed seed. Isolation relied on instructions. This was an internal protocol. Each setting had 100 records of duration $512/f_0$ sampled at $64f_0$. We used three criteria.

1. **Accuracy.** Median absolute relative error no greater than 5% and at least 95% valid estimates at every hidden setting.
2. **Practical advantage.** Beat a debiased Whittle fit to the full spectrum, or run faster with the upper limit of the paired 95% interval for excess error at most one percentage point.
3. **Diagnostics.** Detect specified violations of the model using the residual power in frequency bands.

## Median absolute relative error

The table gives the median of $\lvert\widehat Q/Q-1\rvert$ across simulated records. The width method uses the −3 dB peak width.

| Method | Q = 0.608 | Q = 1.018 | Q = 1.767 | Q = 4.170 |
| --- | ---: | ---: | ---: | ---: |
| **Displacement share, primary** | **6.01%** | **6.42%** | **10.32%** | **21.41%** |
| Mirror share | 2.77% | 2.86% | 3.31% | 3.52% |
| Full fit | 1.22% | 1.93% | 2.65% | 2.82% |
| Width | 97% invalid | 27.3% with 21% invalid | 13.95% | 15.78% |

The primary method missed both accuracy and practical advantage. Archived median CPU times for the particular implementation were 3.6 ms for the primary share and 117.5 ms for the full fit. These times exclude the cost of building and operating a measurement system.

The mirror share passed the accuracy criterion. Its excess error over the full fit was 1.55, 0.93, 0.66 and 0.70 percentage points respectively. Upper limits of paired 95% intervals from 10,000 bootstrap resamples were 1.98, 1.63, 1.53 and 1.67 points. All exceeded the allowed one point. This secondary method was specified before testing and leaves the primary verdict unchanged.

**The diagnostic passed its four specified checks, with an important exception in a follow-up.** It raised 26 false alarms in 400 clean records and detected 400 of 400 examples of each disturbance below. With nonlinear damping in a separate stress test, all methods were biased by about −17% and the diagnostic flagged only 4–8% of records.

## Why this fails

The share compresses the entire positive range of $Q$ into an interval of width one half. Inverting it amplifies relative errors. The numerically estimated amplification $\lvert B/(Q B')\rvert$ reached a minimum of about 6.7 and exceeded 10 at both extremes. Even with four times as much data the primary method's median error at the largest $Q$ was 11.1%. With a 1% error in $f_0$, it reached 53.0% there. The mirror version stayed between 2.8% and 3.6% over the four settings in that frequency test.

| Disturbance | Share error | Mirror error | Full fit error |
| --- | ---: | ---: | ---: |
| Low-pass measurement filter at twice the natural frequency | 29–37% | 27–94% | 1,290–1,590% |
| Coloured driving force with the same cut-off | 38–42% | 17–63% | 745–770% |
| White readout noise at 1% of the low-frequency level | 46–606% | 6–83% | No valid estimate |
| Unmodelled second resonance at 2.6 times the natural frequency | 82–158% | 7–48% | 1.6–37% |

Ranges cover the four setting-specific medians. Every share estimate passed its numerical validity check even when the answer was badly wrong. An ordinary anti-aliasing filter could also trigger the diagnostic every time while leaving the mirror estimate useful. A change in the spectrum's shape is only indirect evidence about accuracy.

## Where this leaves the experiment

A second implementation found similar errors under ideal assumptions. When it had to estimate $f_0$ from the same record, the full fit with free $f_0$ again did better. A practical next test would compare the mirror share as a fast preliminary estimate against an independently calibrated resonator with known $f_0$.

For the underlying spectrum see [Pottier and Bellon](https://arxiv.org/abs/1703.02811). The [companion calculation](../experiments/curve_and_rides.py) checks the ideal formula. The tables here summarize archived simulations. That short calculation does not rerun the estimator benchmark.

*Round 06 used separate contexts of Claude Opus 5.5. No physical oscillator was measured.*

[Research index](README.md) · [Next · Two Rides, One Bit](11-two-rides-one-bit.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
