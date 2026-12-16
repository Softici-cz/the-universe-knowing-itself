# One Curve in Three Worlds

*The Universe Knowing Itself · Research note 09 · 14 December 2026 · Updated 16 December 2026*

What does a light sensor passing a lamp have in common with a noisy spring and the [waiting game in note 03](03-two-universes-identical-observations.md)? Under the assumptions below, the same function describes received power, a noise spectrum and a conditional mean. Each system gives the variable a different meaning.

$$
G_Q(x)=\frac{1}{(1-x^2)^2+x^2/Q^2},\qquad Q>0.
$$

Two areas will matter. The first is $I(Q)=\int_0^1 G_Q(x)\ \mathrm{d}x$. The second is the fraction $B(Q)$ of the total area that lies below 1. The substitution $x\mapsto 1/x$ gives the same integral for $G_Q$ and $x^2 G_Q$ on the positive half-line. Add the integrands and put $t=x-1/x$ to obtain

$$
2\int_0^\infty G_Q(x)\ \mathrm{d}x=\int_{-\infty}^{\infty}\frac{dt}{t^2+Q^{-2}}=\pi Q,
\qquad B(Q)=\frac{2I(Q)}{\pi Q}.
$$

## Three ways to read the curve

**Light.** Let the track length equal the initial distance to an isotropic point source. Start at rest, accelerate uniformly and always face the source. When a fraction $x$ of the time has elapsed, the sensor has covered a fraction $x^2$ of the track. The cosine rule gives the squared distance relative to the starting value as $1-2x^2\cos\theta+x^4$. Inverse-square power therefore gives $G_Q(x)$ with

$$
Q=\frac{1}{2\sin(\theta/2)},\qquad 0<\theta\le\pi.
$$

This geometry covers exactly $Q\ge1/2$. The lower endpoint occurs when the sensor moves directly away from the source. Here $I$ is the energy relative to staying at the start for the same time. A 60° angle gives $Q=1$ and the constant from [note 07](07-a-near-miss-and-transcendental-waiting-times.md),

$$
I(1)=C=\frac{\pi}{4}+\frac{\log(2+\sqrt 3)}{2\sqrt 3}=1.1655711615\ldots
$$

**Noise.** For a linear oscillator $m\ddot y+b\dot y+ky=F$ driven by white force noise, let $Q=\sqrt{mk}/b$ and $f_0=\sqrt{k/m}/(2\pi)$. At $x=f/f_0$, the displacement power spectrum divided by its zero-frequency value is $G_Q(x)$. An ideal second-order low-pass filter gives the same shape. Here $B$ is a fraction of noise power. See [Pottier and Bellon, eq. 6](https://arxiv.org/abs/1703.02811).

**A game.** Draw a reference from a continuous distribution and keep it throughout a game. Its quantile $x$ is uniform. In each block draw two fresh pairs from that distribution. If the first pair falls entirely below the reference, continue with probability $1-1/Q^2$. Otherwise continue exactly when both values of the second pair fall below the reference. The probability of continuing is

$$
p(x)=x^2(1-1/Q^2)+(1-x^2)x^2.
$$

Counting the final block gives a conditional mean $1/(1-p(x))=G_Q(x)$ and an unconditional mean $I(Q)$. This rule needs $Q\ge1$. Any game counting at least one block faces the same restriction for an exact match of the curve, since $G_Q(1)=Q^2$.

Matching the **mean alone** requires $I(Q)\ge1$. If we can choose any coin bias, that condition also suffices. Stop independently at each block with probability $1/I(Q)$. The resulting geometric count has mean $I(Q)$, including the case $I(Q)=1$ where the game always ends at the first block.

With comparisons alone and a **fixed finite block length** chosen for the rule, matching the **whole curve** is possible precisely for rational $Q^2\ge1$. The polynomial for a finite set of allowed relative orders has rational coefficients. Conversely a rational coin probability can be realised by ranking a sufficiently large extra group of independent draws and accepting a specified fraction of its permutations. For this particular game at $Q=1$, refreshing the reference every block changes the mean to $1/(1-\int_0^1 p(x)\ \mathrm{d}x)=15/13$.

## Evaluating the two areas

To evaluate the integral, write $2G_Q=(1+x^2)G_Q+(1-x^2)G_Q$. In the first integral use $x-1/x$ and in the second use $x+1/x$. This yields

$$
I(Q)=\frac{\pi Q}{4}+\frac12\int_2^\infty\frac{dt}{t^2+Q^{-2}-4}.
$$

For $Q>1/2$ put $d=\sqrt{4Q^2-1}$, and for $0<Q<1/2$ put $\psi=\arccos(2Q)$. Integrating gives

$$
B(Q)=\frac12+
\begin{cases}
\log(2Q+d)/(\pi d) & Q>1/2,\\
1/\pi & Q=1/2,\\
\psi/(\pi\sin\psi) & 0<Q<1/2.
\end{cases}
$$

The middle value gives $I(1/2)=\pi/8+1/4$. The formulas join continuously. $I$ increases strictly with $Q$ by its integrand. $B$ decreases strictly, as seen from $\psi/\sin\psi$ below the boundary and $v/\sinh v$ with $v=\mathrm{arcosh}(2Q)$ above it.

### How much noise lies below the natural frequency?

The dividing frequency in $B(Q)$ is the undamped natural frequency $f_0$. The displacement spectrum [peaks at a lower frequency](oscillator-examples.md#5-control-and-resonance) when $Q>1/\sqrt2$. For $0<Q\le1/\sqrt2$ its maximum is at zero.

For $Q>1/2$ put $c=\sqrt{1-1/(4Q^2)}$. Since $d=2Qc$ and $\mathrm{artanh}(c)=\ln(2Q+d)$, the fraction follows without numerical integration.

$$
B(Q)=\frac12+\frac{\mathrm{artanh}(c)}{2\pi Qc}
=\frac12+\frac{\ln(4Q)}{2\pi Q}
+O\left(\frac{\ln Q}{Q^3}\right)
\quad (Q\to\infty).
$$

At $Q=10$ the exact formula gives $0.558774$ to six places and the large-$Q$ estimate gives $0.558710$. Both round to **55.9%**.

In the overdamped case $0<Q<1/2$, write $c=ir$ with $r=\sqrt{1/(4Q^2)-1}$. Then $\mathrm{artanh}(ir)=i\arctan r$, so the real correction to $1/2$ is $\arctan(r)/(2\pi Qr)$. Both quotients $\mathrm{artanh}(c)/c$ and $\arctan(r)/r$ tend to 1 at critical damping.

[Seven worked examples](oscillator-examples.md) use the same integrals for vibration, thermal noise, filters, control and a cantilever measurement.

### How much light does the sensor collect?

In the optical geometry $c=\cos(\theta/2)$. The half-angle identity gives $\mathrm{artanh}(c)=\ln\cot(\theta/4)$. Substituting into $I=\pi QB/2$ gives, for $0<\theta<\pi$,

$$
I\left(\frac{1}{2\sin(\theta/2)}\right)
=\frac{\pi}{8\sin(\theta/2)}
+\frac{\ln\cot(\theta/4)}{4\cos(\theta/2)}.
$$

At $60^\circ$, $\cot(15^\circ)=2+\sqrt3$ recovers $C$. At $180^\circ$ the second term has limit $1/4$, so the total is $\pi/8+1/4$. The [numerical check](../experiments/physical_examples.py) integrates the inverse squared distance directly.

## Where the arithmetic changes

An **algebraic number** is a root of a nonzero polynomial with integer coefficients. A number outside this class is transcendental. The distinction concerns the exact value. An irregular string of decimal digits cannot establish transcendence.

### Why the area and the share have different exceptions

We use [Baker's theorem on logarithms, as stated by Masser in §4](https://arxiv.org/pdf/2010.10256) and [this application to integrals](https://doi.org/10.1112/blms.12553). Logarithms of algebraic numbers that are linearly independent over the rationals remain linearly independent over the algebraic numbers, even with 1 adjoined. Equivalently for the argument below, one can first choose a rational basis of the logarithms.

- **Every positive algebraic $Q$ gives a transcendental $I(Q)$.** Away from the boundary it is a nonzero algebraic linear combination of logarithms. Use $i\pi=\log(-1)$ and either the real logarithm above or $i\psi=\log(2Q+i\sin\psi)$. At the boundary the conclusion follows from the transcendence of $\pi$.
- **For algebraic $Q\ge1/2$, $B(Q)$ is transcendental.** Above the boundary, a positive real logarithm and $i\pi$ are rationally independent. An algebraic share would contradict Baker's theorem. At the boundary use $1/2+1/\pi$.
- **For algebraic $0<Q<1/2$, $B(Q)$ is algebraic exactly when $\psi/\pi$ is rational.** If the ratio were algebraic and irrational, the two imaginary logarithms would be rationally independent while satisfying an algebraic linear relation. The converse follows by substitution.

### Two consequences of the classification

1. **The only rational share for positive algebraic $Q$ is $5/6$.** In the remaining interval, a rational share forces a rational $\psi/\pi$ and a rational $\sin\psi=(\psi/\pi)/(B-1/2)$. By [Niven's theorem](https://mathworld.wolfram.com/NivensTheorem.html), the only possibility in the open first quadrant is $\sin\psi=1/2$. Thus $\psi=\pi/6$, $Q=\sqrt 3/4$ and $B=5/6$.
2. **If $Q$ itself is positive and rational, only $Q=1/4$ has an algebraic share.** Apply the same theorem to $\cos\psi=2Q$. Now $\psi=\pi/3$, giving the irrational algebraic value $B=1/2+2\sqrt 3/9$.

These consequences follow from existing theorems. We make no priority claim. An experimental estimate of $Q$ cannot determine its exact arithmetic class.

## Ratios and independence

For distinct algebraic $Q_1,Q_2>1/2$, the ratio of the two areas is transcendental. If it were algebraic, clearing the ratio would give a linear relation. Baker's theorem separates the $i\pi$ term from the real logarithms, even if those real logarithms are rationally dependent. The coefficient of $\pi$ must vanish, forcing the ratio to be $Q_1/Q_2$ and hence equal shares. Strict monotonicity rules this out. The same separation works for $Q_1>1/2\ge Q_2>0$ with algebraic parameters, since the nonzero real logarithm cannot cancel against imaginary logarithms or a constant. Ratios of shares have the same classification in these cases. Below the boundary, for example, $I(1/4)/I(\sqrt3/4)=(4+3\sqrt3)/15$.

Three areas nevertheless satisfy an exact relation,

$$
273I(1)-208I(7/2)+35I(13)=0.
$$

Indeed $2Q+d$ at these inputs is respectively the first, second and third power of $2+\sqrt3$. All three areas are algebraic linear combinations of $\pi$ and $\log(2+\sqrt3)$. For **two distinct algebraic parameters above one half**, Schanuel's conjecture would imply algebraic independence of their areas, excluding every nonzero polynomial relation with rational coefficients. We have no unconditional proof of that stronger statement.

## What can be tested

Only the oscillator covers $0<Q<1/2$ among these three constructions. In the optical model a rational multiple of $\pi$ for the angle gives algebraic $Q$. Arbitrary angles admit other outcomes. For instance, continuity and monotonicity give a unique $Q\approx0.83547109237$ with $I(Q)=1$. This $Q$ must be transcendental.

An internal simulation used three filter settings to predict three optical curves. All fell inside the chosen tolerances. The same role wrote both the prediction and the simulator. No physical measurement was made. [Note 10](10-can-the-noise-share-estimate-q.md) tests how well the noise fraction estimates $Q$. [Note 11](11-two-rides-one-bit.md) asks what a detector can discard. The [numerical checks](../experiments/curve_and_rides.py) let you compare the formulas with direct integration.

*Round 06 used separate contexts of Claude Opus 5.5. The two arithmetic consequences were added during review. This journal has not undergone peer review.*

[Research index](README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
