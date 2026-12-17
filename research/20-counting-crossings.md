# Counting Crossings in Filtered Noise

*The Universe Knowing Itself · Research note 20 · Round 10 · 14 December 2026*

Suppose an instrument counts upward crossings of a threshold. Removing the upper part of its bandwidth costs about 9.60% of the signal power in the model below. How many crossings disappear? The continuous model predicts **15.27%** if we set the threshold to the same multiple of each output's own standard deviation. Holding the comparator at one or two full-band standard deviations raises the loss to **19.65%** or **31.48%**.

Open [Four Constants](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/four-constants.html) and select **Filtered noise**. At 1 kHz, switch between **Relative threshold** and **Fixed threshold**. Try the zero, one and two deviation settings to compare the curves with the simulation.

## A deliberately chosen pair of filters

Pass ideal white Gaussian noise with zero mean through two isolated second-order low-pass stages with the same natural frequency $f_0$ and quality factors 1 and $1/\sqrt2$. For $x=f/f_0$ their normalised **power** responses are

$$
A(x)=\frac1{1-x^2+x^4},\qquad F(x)=\frac1{1+x^4}.
$$

The cascade multiplies them. Retain the band $0\le x\le1$ in a one-sided spectrum. We chose the stages with the [known integrals](09-one-curve-in-three-worlds.md) in mind. The single-stage areas are

$$
\int_0^1 A\ \mathrm{d}x=C,\qquad J=\int_0^1 F\ \mathrm{d}x
=\frac{\pi}{4\sqrt2}+\frac{13-8D}{30}.
$$

For the second formula, the areas of $F$ before and after 1 sum to $\pi/(2\sqrt2)$. Invert $x$ on the second interval. Their difference is the integral of $(1-x^2)/(1+x^4)$ on $[0,1]$. Substitution of $\sqrt2 x/(1+x^2)$ gives $\log(1+\sqrt2)/\sqrt2$.

Now $x^2 AF=A-F$ and $AF=(1-x^2)A+x^2F$. Inversion gives the second moments of the individual filters on the retained band as their complementary areas. Hence

$$
V=\int_0^1 AF\ \mathrm{d}x=2C-\frac{\pi}{2}+\frac{\pi}{2\sqrt2}-J,\qquad
M=\int_0^1 x^2 AF\ \mathrm{d}x=C-J.
$$

For the full band the same calculation using inversion gives $V_{\mathrm{all}}=\pi/(2\sqrt2)$ and $M_{\mathrm{all}}/V_{\mathrm{all}}=\sqrt2-1$.

## A measurable prediction

For a differentiable stationary Gaussian process, [Rice's upcrossing formula, equation (18)](https://arxiv.org/pdf/physics/0512081#page=6) gives a rate of $f_0\sqrt{M/V}\exp(-h^2/2)$ at $h$ output standard deviations above the mean. The factors of $2\pi$ cancel when converting spectral frequency and derivative variance. At one standard deviation,

$$
\boxed{\nu_1=f_0\sqrt{\frac{C-J}{e\bigl(2C-\pi/2+\pi/(2\sqrt2)-J\bigr)}}.}
$$

The Gaussian threshold dependence supplies $e$. The expression for $D$ rewrites an area. There is no assertion that nature requires this notation or that the four numbers are fundamental couplings.

With $f_0=1$ kHz we used 32 new synthetic records of $2^{18}$ samples at 64 kHz. The sampled prediction accounts for the two adjacent values of the process and the discrete spectrum. The thresholds used the predicted standard deviations before counting. Uncertainties are one standard error across records.

| Upcrossings per second | Continuous | Sampled | Simulation |
| --- | ---: | ---: | ---: |
| Full band, zero | 643.59 | 643.44 | 643.39 ± 1.19 |
| Cut band, zero | 545.33 | 545.31 | 545.66 ± 1.03 |
| Cut band, one deviation | 330.76 | 330.71 | 332.09 ± 1.17 |
| Cut band, two deviations | 73.80 | 73.76 | 74.91 ± 0.72 |
| Cube of cut output, one new deviation | 158.90 | 158.85 | 161.39 ± 0.85 |

Cubing preserves all zero crossings but changes what one standard deviation means. For a standard normal $X$, $\mathbb E[X^6]=15$ so that threshold corresponds to $15^{1/6}$ before cubing. The final row was 2.98 standard errors high. We retained the result and ran a separate follow-up using 128 fresh records generated from complex frequency components. The cubic output gave **158.83 ± 0.48** against 158.85. The ordinary one-deviation rate gave **330.10 ± 0.52** against 330.71.

## Holding the comparator fixed

*Follow-up · 16 December 2026*

Let $r=V/V_{\mathrm{all}}=0.90400198\ldots$ be the retained fraction of power. The standard deviation after the cutoff is $\sigma_{\mathrm{cut}}=\sqrt r\,\sigma_{\mathrm{all}}$. A comparator left at $h\sigma_{\mathrm{all}}$ therefore sees a threshold of $h/\sqrt r\approx 1.05176h$ in units of the cut signal's standard deviation. Rice's formula gives

$$
\nu_{\mathrm{all}}(h)=f_0\sqrt{\sqrt2-1}\exp(-h^2/2),\qquad
\nu_{\mathrm{cut}}(h)=f_0\sqrt{M/V}\exp(-h^2/(2r)).
$$

The fraction of upcrossings lost is

$$
1-\frac{\nu_{\mathrm{cut}}(h)}{\nu_{\mathrm{all}}(h)}
=1-\sqrt{\frac{M/V}{\sqrt2-1}}\exp\left[-\frac{h^2}{2}\left(\frac1r-1\right)\right].
$$

For a relative threshold the two exponential factors cancel. Both settings agree at zero. At $f_0=1$ kHz and $h=2$, the continuous full-band rate is 87.10 per second. After the cutoff the relative setting gives 73.80 and the fixed setting gives 59.68.

### Comparing predictions with paired counts

We replayed the same 32 Gaussian records as above, filtering each draw both ways. For the **sampled** model, the finite spectrum gives standard deviations 0.18630626 and 0.17714355 in simulation units. Their squared ratio gives a slightly different retained power fraction of 0.90405692. We set the fixed threshold once from the full-band value and used it for both outputs on every record. The relative control uses the second value for the cut output. No record supplies its own calibration.

At 64 kHz we count adjacent samples with $X_i<T\le X_{i+1}$, including the last-to-first pair on the periodic FFT grid. The sampled prediction is 64,000 times that probability under the bivariate Gaussian law with the spectrum's lag-one correlation. We checked it by both conditional and angular integration.

| Fixed threshold | Model or data | Full band (/s) | After cutoff (/s) | Loss (%) |
| --- | --- | ---: | ---: | ---: |
| $1\sigma_{\mathrm{all}}$ | Continuous | 390.36 | 313.65 | 19.65 |
| | Sampled | 390.20 | 313.61 | 19.63 |
| | 32 paired records | 392.23 ± 1.06 | 314.95 ± 1.17 | 19.70 ± 0.22 |
| $2\sigma_{\mathrm{all}}$ | Continuous | 87.10 | 59.68 | 31.48 |
| | Sampled | 87.02 | 59.66 | 31.45 |
| | 32 paired records | 89.36 ± 0.65 | 61.22 ± 0.67 | 31.49 ± 0.61 |

For paired rates $a_i,b_i$ before and after the cutoff, write $q=\bar b/\bar a$. We report $100(1-q)$ with one paired standard error $100\,\mathrm{SE}(b_i-q a_i)/\bar a$ in percentage points (delta method).

The original full-band rate at $2\sigma$ was 3.56 standard errors above the sampled prediction. We kept those records and ran two further checks. With 1,024 fresh pairs the fixed losses were **19.715 ± 0.035%** and **31.427 ± 0.094%**. The first is 2.45 standard errors high. Generating 4,096 pairs directly from independent Gaussian frequency components gave **19.634 ± 0.018%** and **31.386 ± 0.046%**. The [reference table](../experiments/round-10/test/thresholds.csv) includes both modes and the zero-threshold control for each run.

A bench test would need a held-out calibration record, specified bandwidth and a definition of crossing that accounts for sampling and any comparator hysteresis. All records here were simulated.

[Reproduce round 10](../experiments/README.md#round-10) · [Index](README.md) · [CC BY-SA 4.0](../LICENSE)
