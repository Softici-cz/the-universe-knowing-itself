# Seven uses of the oscillator curve

*The Universe Knowing Itself · Worked examples for [note 09](09-one-curve-in-three-worlds.md) · 16 December 2026*

A filter and a vibrating mass can have the same natural frequency and damping, yet pass different amounts of noise. Which quantity does the sensor measure?

Write $x=f/f_0$, $\omega_0=2\pi f_0$ and $Q=1/(2\zeta)>0$, where $f_0$ is the undamped natural frequency and $\zeta$ is the damping ratio. [Note 09](09-one-curve-in-three-worlds.md) gives the two integrals we need.

$$
G_Q(x)=\frac{1}{(1-x^2)^2+x^2/Q^2},\qquad
\int_0^\infty G_Q(x)\ \mathrm{d}x
=\int_0^\infty x^2 G_Q(x)\ \mathrm{d}x
=\frac{\pi Q}{2}.
$$

Use **one-sided power spectral densities per Hz** except for the explicit two-sided convention in example 5. For a flat input density $S$, the output variance is $S f_0$ times the area under the squared gain plotted against $x$. These examples assume linear systems in steady state and ideal white excitation. With measured spectra, integrate the actual input density times the squared gain over the available band.

## 1. Random vibration

For a mass attached to a moving base by a spring and a viscous damper, the transfer from base acceleration to **absolute mass acceleration** is $(1+ix/Q)/(1-x^2+ix/Q)$. Its squared gain is $(1+x^2/Q^2)G_Q(x)$. The two integrals give

$$
a_{\mathrm{rms}}^2=S_a f_0\frac{\pi}{2}\left(Q+\frac1Q\right).
$$

Dropping $1/Q$ gives the familiar [Miles approximation](https://etd.gsfc.nasa.gov/wp-content/uploads/2025/04/FEMCI-The-Book.pdf#page=64). At $f_0=120$ Hz, $Q=10$ and $S_a=0.04$ g²/Hz, it gives $75.4$ g², or **8.68 g RMS**. Keeping both terms multiplies the variance by 1.01 and gives **8.73 g RMS**. For a zero-mean response, three standard deviations correspond to about 26 g. A random peak can exceed this level.

## 2. Thermal voltage on a capacitor

In a series RLC circuit, take the voltage across the capacitor of capacitance $C$. The squared gain from the resistor's noise voltage is $G_Q$, with $Q=\sqrt{L/C}/R$ and $f_0=1/(2\pi\sqrt{LC})$. Using the [classical thermal noise density](https://courses.physics.illinois.edu/phys403/sp2019/lectures/Noise_lecture%20403_spring2018.pdf#page=5) of the resistor at temperature $T$,

$$
\langle v_C^2\rangle=4k_BTR f_0\frac{\pi Q}{2}=\frac{k_BT}{C}.
$$

Resistance and inductance change the spectrum but cancel from the total variance. With $C=1$ pF and $T=300$ K, the [Boltzmann constant](https://physics.nist.gov/cuu/Constants/Value/k.html) gives $4.14\times10^{-9}$ V², or **64.4 µV RMS**.

## 3. Equivalent noise bandwidth

The [equivalent noise bandwidth](https://wireless-systems.ece.gatech.edu/4601/lectures-2018/week5R.pdf#page=8) is the width of a rectangular filter passing the same white noise power at the specified reference gain. Each reference gain below is one.

| Filter | Squared gain | Noise bandwidth | Example |
| --- | --- | --- | --- |
| Low-pass, unity at DC | $G_Q(x)$ | $\pi Q f_0/2$ | A Butterworth pair at 1 kHz with $Q=1/\sqrt2$ gives **1,110.7 Hz**. |
| Band-pass, unity at $f_0$ | $(x/Q)^2G_Q(x)$ | $\pi f_0/(2Q)$ | At 10 kHz with $Q=20$ the half-power width $f_0/Q$ is 500 Hz and the noise bandwidth is **785.4 Hz**. |

For the low-pass example an input amplitude density of 20 nV/√Hz gives $20\sqrt{1110.7}\approx667$ nV RMS at the output.

## 4. A second-order loop

Suppose the closed-loop transfer from the noise source to the output is

$$
H(s)=\frac{\omega_0^2}{s^2+2\zeta\omega_0s+\omega_0^2}.
$$

Its squared gain is $G_Q$. Substituting for $Q$ and $f_0$ gives $B_N=\omega_0/(8\zeta)$ in Hz when $\omega_0$ is in rad/s. At $f_0=20$ Hz and $\zeta=1/\sqrt2$ this gives **22.2 Hz**. A zero in the numerator or a different point of noise injection changes the calculation.

## 5. Control and resonance

For the same $H$, use a two-sided white spectrum $W$ with integration measure $\mathrm{d}\omega/(2\pi)$. The [squared H₂ norm](https://ocw.mit.edu/courses/6-245-multivariable-control-systems-spring-2004/5bca558808b8b652b14b2be6128d8e7d_lec2_6245_2004.pdf#page=7) and output variance are

$$
\lVert H\rVert_2^2=\frac{1}{2\pi}\int_{-\infty}^{\infty}
\lvert H(i\omega)\rvert^2\ \mathrm{d}\omega
=\frac{\omega_0 Q}{2},\qquad
\sigma_y^2=W\lVert H\rVert_2^2.
$$

For $\omega_0=10$ rad/s, $\zeta=0.25$ and $W=0.01$, we get $Q=2$, $\sigma_y^2=0.1$ and $\sigma_y\approx0.316$.

Minimizing the denominator of $G_Q$ gives a [positive-frequency maximum](https://seiler.engin.umich.edu/wp-content/uploads/sites/99/2020/01/ClassicalControl_Master.pdf#page=131) only for $\zeta<1/\sqrt2$. Its location and **amplitude** gain are

$$
\frac{f_{\mathrm{peak}}}{f_0}=\sqrt{1-2\zeta^2},\qquad
M_r=\frac{1}{2\zeta\sqrt{1-\zeta^2}}.
$$

Here the peak is at $0.935f_0$ with gain **2.066** (6.3 dB). At and above the damping threshold the maximum is at DC.

## 6. Estimating cantilever stiffness

Consider a calibrated displacement spectrum $S_y$ of a single thermal mode of an atomic force microscope cantilever. Remove the readout background first. In the [oscillator model of Pottier and Bellon, equations (1) and (6)](https://arxiv.org/pdf/1703.02811#page=1), $G_Q(1)=Q^2$ and equipartition gives

$$
Q=\sqrt{\frac{S_y(f_0)}{S_y(0)}},\qquad
\langle y^2\rangle=S_y(0) f_0\frac{\pi Q}{2},\qquad
k=\frac{k_BT}{\langle y^2\rangle}.
$$

Use the model's low-frequency plateau for $S_y(0)$. A ratio of 100 at $f_0=2$ kHz gives $Q=10$. With $S_y(0)=10^{-24}$ m²/Hz and $T=300$ K the variance is $3.14\times10^{-20}$ m², the RMS displacement is **0.177 nm** and the mode stiffness is **0.132 N/m**.

## 7. The fraction below the natural frequency

For the displacement spectrum, divide the area $I(Q)$ up to $x=1$ by the full area $\pi Q/2$. This gives the [closed form for $B(Q)$](09-one-curve-in-three-worlds.md#how-much-noise-lies-below-the-natural-frequency).

| $Q$ | Area $I(Q)$ | Fraction below $f_0$ |
| --- | --- | ---: |
| $1$ | $C=\pi/4+\ln(2+\sqrt3)/(2\sqrt3)\approx1.16557$ | 74.20% |
| $1/\sqrt2$ | $(\pi+2\ln(1+\sqrt2))/(4\sqrt2)\approx0.86697$ | 78.05% |
| $10$ | $8.77720$ | 55.88% |

At $Q=1$ moving the cutoff to the spectral peak at $f_0/\sqrt2$ reduces the fraction to **51.47%**. The first row uses the [waiting constant C](constants/C.md). The second integral also appears in the [guide to D](constants/D.md#practical-checks-and-limits). [Note 10](10-can-the-noise-share-estimate-q.md) shows how estimating $Q$ from a noisy fraction can fail.

[Reproduce the examples](../experiments/README.md#physical-examples) · [Research index](README.md) · [CC BY-SA 4.0](../LICENSE)
