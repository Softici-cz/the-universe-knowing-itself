# τ · Mean Waiting Constant

*The Universe Knowing Itself · Constant guide · 15 December 2026*

In [the comparison game](../03-two-universes-identical-observations.md) the **Mean Waiting Constant** $\tau$ is the expected number of four-reading blocks, including the first unsuccessful block. Earlier notes call it $C$. Here $\tau$ denotes this mean throughout.

$$
\tau=C=I(1)=\int_0^1\frac{dx}{1-x^2+x^4}
=\frac{\pi}{4}+\frac{\ln(2+\sqrt{3})}{2\sqrt{3}}.
$$

**Value** 1.165571161547921483381207973260078633…

## Why that integral?

The reference percentile $x$ is uniform on the unit interval. The first rule continues with probability $x^2(1-x^2)$ independently on each block at fixed $x$. The conditional mean is the reciprocal of the failure probability. Averaging over $x$ gives the integral. The [second rule](../03-two-universes-identical-observations.md#a-proof-for-every-possible-waiting-time) has a different continuation probability but exactly the same distribution of waiting times.

In [the redraw model](../13-what-survives-a-redraw.md) the same mean survives a change in what the machine remembers. The [Branch Switching Constant σ](D.md) helps reveal that change. For other interpretations see [light and filtered noise](../09-one-curve-in-three-worlds.md) and [the transcendence proof](../07-a-near-miss-and-transcendental-waiting-times.md#proven).

## Earlier formulas

The name is local to this journal. These sources document the underlying mathematics. We found no established name for the full value in the sources checked and make no claim of historical priority.

### An explicit calculation one addition away

On 9 December 2014, Aditya Hase posted an [answer to Mathematics Stack Exchange question 1058535](https://math.stackexchange.com/questions/1058535/proof-that-int-01-fracdx1x6-frac-pi-sqrt3-log2-sqrt36-wit). Its equations (2)–(4) give both definite integrals needed here. Adding them gives

$$
\begin{aligned}
C&=\int_0^1\frac{1+x^2}{1+x^6}\ \mathrm{d}x\\
&=\underbrace{\frac{\pi+\sqrt3\log(2+\sqrt3)}{6}}_{\displaystyle\int_0^1 dx/(1+x^6)}
+\underbrace{\frac{\pi}{12}}_{\displaystyle\int_0^1 x^2\ \mathrm{d}x/(1+x^6)}.
\end{aligned}
$$

The first line uses $(1+x^2)(1-x^2+x^4)=1+x^6$. The second term follows immediately by substituting $u=x^3$. The answer also works out the integral with numerator $1-x^2$ over our exact denominator. Its main question concerns the first summand. We found no claim there about the specific waiting games.

### Two established numbers on one page

[Fouvry, Levesque and Waldschmidt (2017), p. 20](https://arxiv.org/pdf/1712.09019#page=20) record the two Dirichlet values

$$
L(1,\chi_{-4})=\frac{\pi}{4},\qquad
L(1,\chi_{12})=\frac{\log(2+\sqrt3)}{\sqrt3}.
$$

With those conventions $C=L(1,\chi_{-4})+\tfrac12 L(1,\chi_{12})$. The corresponding [OEIS A196530 record](https://github.com/oeis/oeisdata/blob/main/seq/A196/A196530.seq), attributed to R. J. Mathar on 3 October 2011, identifies the **second term before division by two**. [Mathar's table, §2.2, p. 12, row (12,4,1)](https://arxiv.org/pdf/1008.2547#page=12) independently gives its digits. The OEIS entry cites Jolley's 1961 book, p. 16, equation (83). We did not independently verify that edition. For the parallel identity involving $D$, see [the guide to σ](D.md).

### What the parameterized family adds

In the [optical and noise models](../09-one-curve-in-three-worlds.md), put $G_Q(x)=1/[(1-x^2)^2+x^2/Q^2]$ and $I(Q)=\int_0^1 G_Q(x)\ \mathrm{d}x$ for $Q>0$. Distinguish the following precedents.

| Source | What agrees | Boundary of the comparison |
| --- | --- | --- |
| [Amdeberhan and Moll, equation (1.1)](https://arxiv.org/pdf/0707.2118#page=1) | Their quartic at $m=0$ and $a=1/(2Q^2)-1$ gives $\int_0^\infty G_Q(x)\ \mathrm{d}x=\pi Q/2$. | Our upper limit is 1. Replacing it by infinity gives a different number. |
| [Pottier and Bellon, equation (6)](https://arxiv.org/pdf/1703.02811#page=1) | The oscillator's displacement spectrum includes exactly $G_Q$ times a prefactor. | A separate noise floor appears in the measured spectrum. Scaling and background subtraction matter. |
| [Hiroshima University, 2016, problem (6)](https://home.hiroshima-u.ac.jp/mukaida/test/20160715.pdf) | The plus sign in $1+x^2+x^4$ gives $I(1/\sqrt3)=\log(3)/4+\pi/(4\sqrt3)$. | This is a second example in the same family. |
| [OEIS A181048](https://github.com/oeis/oeisdata/blob/main/seq/A181/A181048.seq) | $I(1/\sqrt2)=\int_0^1 dx/(1+x^4)$ is the alternating sum $\sum_{k\ge0}(-1)^k/(4k+1)$. | This member appears alongside $C$ in the [two-filter calculation](../20-counting-crossings.md). |

For a direct check, integrate $(1+x^2)G_Q$ and $(1-x^2)G_Q$ separately with $x-1/x$ and $x+1/x$. Their half-sum yields

$$
I(Q)=\frac{\pi Q}{4}+\frac12\int_2^\infty\frac{dt}{t^2+Q^{-2}-4}.
$$

When $Q>1/2$ and $d=\sqrt{4Q^2-1}$ the second term is $Q\log(2Q+d)/(2d)$. At $Q=1/2$ it is $1/4$. Below $1/2$ it is $Q\arccos(2Q)/(2\sqrt{1-4Q^2})$. The optical construction $Q=1/[2\sin(\theta/2)]$ therefore gives $C$ at $\theta=60^\circ$. The geometric interpretation requires the prescribed trajectory, inverse-square attenuation and a detector kept facing the point source.

For positive algebraic $Q$ away from $1/2$, the area is a nonzero algebraic linear combination of logarithms of algebraic numbers. Use $i\pi=\log(-1)$ and, below $1/2$, $i\arccos(2Q)=\log(2Q+i\sqrt{1-4Q^2})$. [Baker's theorem as stated by Masser, p. 11, equation (28)](https://arxiv.org/pdf/2010.10256#page=11) implies transcendence after choosing a rational basis of the logarithms. At $Q=1/2$ the area is $1/4+\pi/8$. This consequence of an established theorem has no bearing on whether anyone assigned the number a name.

## The tangent near miss

[Saarland University, §26.2](https://www.mia.uni-saarland.de/Teaching/MFI03/kap26.pdf#page=3) gives the familiar iteration $x\mapsto\arctan(2x)$ and the value $1.165561185$ for the first positive root $r$ of $\tan x=2x$. The rational calculation below confirms

$$
9.97634071017654\cdot10^{-6}<C-r<9.97634071017656\cdot10^{-6}.
$$

We also checked a broader question. Could $C$ be an exact root after replacing 2 by another small rational slope?

**If $\tan C=(p/q)C$ for positive integers $p,q$, then $q\ge 4{,}830{,}424{,}031{,}951{,}299$.** This finite bound carries no claim of historical priority. It establishes neither the irrationality of $\tan C/C$ nor a probability that the proximity is coincidental.

Let $s(x)=\tan x/x$. It is strictly increasing on $(0,\pi/2)$ because $x-\sin x\cos x$ has derivative $2\sin^2 x$ and vanishes at zero. The following rational bounds imply the claim.

$$
\frac{a}{b}=\frac{1181052357217856}{590514972454017}
<s(C)<
\frac{8479979039817729}{4239909059497282}=\frac{c}{d},
\qquad cb-ad=1.
$$

If $p/q$ is strictly between the two fractions, then $bp-aq$ and $cq-dp$ are positive integers. Thus $q=d(bp-aq)+b(cq-dp)\ge b+d$.

An independent observation concerns $\tan C$ itself. We have $e^{2iC}=i(2+\sqrt3)^{i/\sqrt3}$, where the base uses its real logarithm. The [Gelfond–Schneider theorem](https://mathworld.wolfram.com/GelfondsTheorem.html) makes this number transcendental. If $\tan C$ were algebraic, $(1+i\tan C)/(1-i\tan C)$ would be algebraic, a contradiction. This argument alone gives no classification of the quotient by $C$.

### Exact reproduction using standard Python

Use $\pi/4=\arctan(1/2)+\arctan(1/3)$ and

$$
\frac{\log(2+\sqrt3)}{2\sqrt3}
=\frac{\mathrm{artanh}(1/\sqrt3)}{\sqrt3}
=\sum_{j=0}^\infty\frac{1}{(2j+1)3^{j+1}}.
$$

After $n$ terms the remaining positive sum is at most $1/[2(2n+1)3^n]$. All other series in the check have decreasing alternating terms on the indicated intervals. An even number of terms gives a lower bound. One further term gives an upper bound. The integer endpoints, originally suggested by numerical computations, are verified as rational inequalities. Run Python with assertions enabled.

[Run the exact Python check](../../experiments/round-12/checks/c-bound.py). The final line reports the minimum possible denominator.

## Search limits

The December 2026 search used decimal prefixes, the integral, related oscillator formulas, arXiv, indexed OEIS pages and selected records in the official OEIS GitHub export. Direct OEIS search was unavailable. An unindexed source or an alternative expression could have escaped these queries.

[Other constant · σ](D.md) · [Four constants](../18-four-constants.md) · [Journal](../../README.md) · [CC BY-SA 4.0](../../LICENSE)
