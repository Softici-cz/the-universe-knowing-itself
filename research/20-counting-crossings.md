# Counting Crossings in Filtered Noise

*The Universe Knowing Itself · Research note 20 · Round 10 · 14 December 2026*

Suppose an instrument counts upward crossings of a threshold. Removing the upper part of its bandwidth costs about 9.60% of the signal power in the model below. How many crossings disappear? Our prediction is **15.27%** at a fixed threshold relative to each output's own standard deviation.

Open [Four Constants](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/four-constants.html) and select **Filtered noise**. Raise the threshold. Compare the rate with and without the cutoff.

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

A bench test would need a held-out calibration record, specified bandwidth and a definition of crossing that accounts for sampling and any comparator hysteresis. Both runs here were simulations.

[Reproduce round 10](../experiments/README.md#round-10) · [Index](README.md) · [CC BY-SA 4.0](../LICENSE)
