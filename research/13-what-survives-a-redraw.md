# What Survives a Redraw?

*The Universe Knowing Itself · Research note 13 · Round 08 · 14 December 2026*

A machine always carries its original setting forward. A second machine redraws that setting after every successful step. Every run length, and even a single reading taken during the run, has the same distribution in both machines. **Keep one comparison between readings and the machines become easy to distinguish.**

## Two ways of keeping the same chance

Start with $U$ uniform on $[0,1]$. At each block, continue with probability $p(U)=U^2(1-U^2)$ using fresh independent randomness. Count the last block in the duration $K$. With probability one there are two settings $a<b$ with the same $p$. They satisfy $a^2+b^2=1$.

- Machine A keeps the original $U$.
- Machine B keeps $p$. After each success it independently draws one of the two settings from the conditional law of $U$ given $p$.

The weights are $b/(a+b)$ for $a$ and $a/(a+b)$ for $b$. They follow from the inverse slopes $1/|p'(u)|$ at the roots. Equal weights would describe a different process.

Conditional on $p$, both machines give $P(K\ge k\mid p)=p^{k-1}$. The continuation decisions are independent of branch at fixed $p$. A single setting from any specified reached block has the same law even jointly with $K$. Both machines have the [Mean Waiting Constant τ](constants/C.md) from [note 03](03-two-universes-identical-observations.md),

$$
\tau=C=\int_0^1\frac{du}{1-u^2+u^4}
=\frac{\pi}{4}+\frac{\log(2+\sqrt3)}{2\sqrt3}.
$$

## The bit and its price

Keep only runs with $K\ge2$. Ask whether the first two settings fall on opposite sides of the same threshold $t$. Machine A never crosses. Every distinct pair of roots straddles $t=1/\sqrt2$ except on a null set. Every other threshold in $[0,1]$ misses a positive mass of distinct pairs. This optimum assumes an ideal sensor.

At fixed $p$ the chance that two independent branch draws differ is $2ab/(a+b)^2$. Reaching the second block has probability $\mu=\int_0^1p(u)\ \mathrm{d}u=2/15$. The first setting in this sample has density $p(u)/\mu$. To integrate over the two branches put $a=\sin x$, $b=\cos x$ for $0\le x\le\pi/4$. The combined length element is $(a+b)\ \mathrm{d}x$, and $p=a^2b^2$. Substitute $y=b-a$ so $|dy|=(a+b)\ \mathrm{d}x$, $2ab=1-y^2$ and $(a+b)^2=2-y^2$. A threshold separates the roots when $y\ge |t-\sqrt{1-t^2}|$, up to endpoints. Hence in B

$$
P(\text{cross at }t\mid K\ge2)
=\frac{15}{8}\int_{|t-\sqrt{1-t^2}|}^1\frac{(1-y^2)^3}{2-y^2}\ \mathrm{d}y.
$$

At the best threshold the lower limit is zero. Divide the integrand into $1-y^2+y^4-1/(2-y^2)$. We call this conditional probability the [Branch Switching Constant σ](constants/D.md) and retain the original symbol $D$ in the calculations.

$$
\boxed{\sigma=D=\frac{13}{8}-\frac{15\log(1+\sqrt2)}{8\sqrt2}
=0.456452674737\ldots}
$$

With equal priors, choose B if at least one of four **independent qualifying runs** crosses, otherwise A. Accuracy is $1-(1-D)^4/2=95.64$%. Four qualifying runs cost an average of $4/\mu=30$ starts. Counting only the four saved bits hides most of the cost.

## Is D just another expression for C?

The numbers $1,C,D$ are linearly independent over the algebraic numbers. Take the logarithms $i\pi,\log(2+\sqrt3),\log(1+\sqrt2)$. In a rational relation the imaginary part forces the first coefficient to vanish. Clear the denominators and exponentiate. In $\mathbb Q(\sqrt2,\sqrt3)$ change the sign of $\sqrt3$ while fixing $\sqrt2$. This inverts the first positive base and preserves the second. Divide the two identities. Both integer exponents must be zero.

[Baker's theorem, as stated by Masser in section 4, equation (28)](https://arxiv.org/pdf/2010.10256#page=11), gives linear independence of these logarithms together with 1 over the algebraic numbers. Substitute the displayed forms of $C,D$. In particular $D$ is transcendental. The argument leaves nonlinear relations open. We claim neither historical priority nor a physical constant.

## Two measurements for two kinds of change

A follow-up calculation allows a full uniform redraw with probability $q$ after each success. Otherwise resample the branch conditional on $p$ with probability $r$ or keep the setting. The two observable rates are

$$
T=P(K\ge3)=\frac4{225}+(1-q)\frac4{525},
\qquad Z=P(\text{cross}\mid K\ge2)=qH+(1-q)rD.
$$

Here $\mathbb E[p^2]=8/315$ and $\mu^2=4/225$. Before a full redraw the selected first value is below the threshold with probability $7/(8\sqrt2)$. The new value is uniform. Thus $H=15/(8\sqrt2)-7/8\approx0.4508252$.

A complete reset and a branch redraw rate $H/D$ at $q=0$ give the same $Z$. Measuring $T$ separates them. Exact rates determine $q$ and then $r=(Z-qH)/[(1-q)D]$ whenever $q<1$. Near one this inversion magnifies errors. At one the branch option is never used.

## A machine with a secret archive

An opponent can save the original setting forever while making its display follow B exactly. Another display always goes from $b$ to $a$ and switches from $a$ to $b$ with probability $a/b$. The two probability flows balance, preserving each single reading. Its crossing rate is $2-7/(4\sqrt2)\approx76.26$% in qualifying runs. This saturates the bound of twice the smaller conditional branch mass, averaged over selected runs.

Observations constrain how a system uses a record. A perfectly preserved archive can be invisible if nobody ever consults it.

[Check the integrals](../experiments/README.md#round-08) · [Next, calibrating a noisy sensor](14-can-agents-find-the-threshold.md)

[Research index](README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
