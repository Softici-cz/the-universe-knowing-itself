# σ · Branch Switching Constant

*The Universe Knowing Itself · Constant guide · 15 December 2026*

In [the redraw game](../13-what-survives-a-redraw.md) the **Branch Switching Constant** $\sigma$ is the probability that the first two settings differ, conditional on the game reaching the second block. Earlier notes call it $D$. It equals the member $D_7$ of the [geometric family](../17-why-seven.md).

$$
\sigma=D=D_7=\frac{13}{8}-\frac{15\ln(1+\sqrt{2})}{8\sqrt{2}}.
$$

**Value** 0.456452674737067787386212349530184995…

The denominator matters. Out of all starts, only $2/15$ reach the second block. The probability of seeing a first switch per start is therefore $(2/15)\sigma$. Both machines have the same [Mean Waiting Constant τ](C.md), but the machine that keeps its setting never switches.

## What the symbol measures

In the [project's redraw model](../13-what-survives-a-redraw.md), start with $U$ uniform on $[0,1]$. Each successful block preserves the continuation probability $p=U^2(1-U^2)$ and independently resamples its branch. For the two roots $a < b$ in the unit interval, the conditional weights are $b/(a+b)$ and $a/(a+b)$. Put $y=b-a$. Before selection $y$ is uniform, since the two branches $a=\sin\theta$ and $b=\cos\theta$ together contribute $(a+b)\ \mathrm{d}\theta=|dy|$ for $0\le\theta\le\pi/4$.

Then $p=(1-y^2)^2/4$, and the conditional probability of a switch is $2ab/(a+b)^2=(1-y^2)/(2-y^2)$. Selecting games that reached the second block reweights $y$ by $p/\mathbb E[p]$, with $\mathbb E[p]=2/15$. Thus

$$
D=\Pr(\text{first switch}\mid K\ge2)
=\frac{15}{8}\int_0^1\frac{(1-y^2)^3}{2-y^2}\ \mathrm{d}y
=\frac{13}{8}-\frac{15}{8\sqrt2}\ln(1+\sqrt2).
$$

The division gives $1-y^2+y^4-1/(2-y^2)$. Here $K$ counts blocks up to and including the first unsuccessful block. The joint probability $a_1$ measured per start in round 10 is $(2/15)D$. Pooling all transitions changes the sampling law.

## What was already in the literature

Set $S=1-y^2$ after selection. Its density is $15s^2/(16\sqrt{1-s})$ on $(0,1)$, a beta distribution with parameters $3,1/2$. Integrating $S/(1+S)$ using [Euler's integral, NIST DLMF 15.6.1](https://dlmf.nist.gov/15.6#E1), with the ordinary Gauss function obtained by multiplying the regularized function there by $\Gamma(c)$, gives

$$
D=\frac67 {}_2F_1\left(1,4;\frac92;-1\right)
=1-{}_2F_1\left(1,3;\frac72;-1\right).
$$

The factor $6/7$ is $\mathbb E[S]$ and comes from the ratio of beta normalizations. The Wolfram Functions Site dates both [formula 07.23.03.3256](https://functions.wolfram.com/HypergeometricFunctions/Hypergeometric2F1/03/07/08/07/0026/) and [formula 07.23.03.3205](https://functions.wolfram.com/HypergeometricFunctions/Hypergeometric2F1/03/07/08/05/0023/) to 2 May 2007. In the first formula, setting $z=1$ gives

$$
\frac67\cdot\frac{7(15-10+8)-105\mathrm{arsinh}(1)/\sqrt2}{48}
=\frac{13}{8}-\frac{15\mathrm{arsinh}(1)}{8\sqrt2}.
$$

The second gives the complementary probability. These entries cover the analytic evaluation. They do not describe a branch redraw or give its probability a proper name.

Since $\exp(\ln(1+\sqrt2))=1+\sqrt2$ is algebraic and the logarithm is nonzero, the [Hermite–Lindemann theorem, as discussed by Masser](https://arxiv.org/pdf/2010.10256#page=10) implies that the logarithm is transcendental. The same holds for $D$ by its invertible affine relation with algebraic coefficients. No conjecture about $e$ and $\pi$ is needed here.

## The shared structure of C and D

Write $\chi_8$ for the periodic character taking $+1$ on $1,7$ and $-1$ on $3,5$ modulo 8, and $\chi_{12}$ for the character taking $+1$ on $1,11$ and $-1$ on $5,7$ modulo 12. Both vanish on the other classes. Their ordinary Dirichlet series at 1 are $L(1,\chi)=\sum_{n\ge1}\chi(n)/n$.

$$
\begin{aligned}
L(1,\chi_8)&=\int_0^1\frac{1-x^2}{1+x^4}\ \mathrm{d}x
=\frac{\ln(1+\sqrt2)}{\sqrt2}
=\frac{13-8D}{15},\\
L(1,\chi_{12})&=\int_0^1\frac{1-x^2}{1-x^2+x^4}\ \mathrm{d}x
=\frac{\ln(2+\sqrt3)}{\sqrt3}
=2C-\frac{\pi}{2}.
\end{aligned}
$$

To check the first equality in each row, sum the periodic generating function $\sum_{n\ge1}\chi(n)x^{n-1}$, integrate to $r < 1$, then take $r\uparrow1$ by Abel's theorem. For the logarithms differentiate $\mathrm{artanh}(u x/(1+x^2))/u$ with $u=\sqrt2,\sqrt3$, respectively. For the final equality in row two, the complementary numerator $1+x^2$ gives the derivative of $\arctan(x/(1-x^2))$ and contributes $\pi/2$. The denominators are the cyclotomic polynomials $\Phi_8$ and $\Phi_{12}$.

The two normalized logarithms occur as [OEIS A196525](https://oeis.org/A196525) and [A196530](https://oeis.org/A196530). Richard J. Mathar tabulated them in [section 2.2, PDF page 10](https://arxiv.org/pdf/1008.2547#page=10) and [page 12](https://arxiv.org/pdf/1008.2547#page=12) of the 2015 revision. This gives a common number-theoretic interpretation. It does not settle polynomial independence.

## Practical checks and limits

| Quantity | What is being checked |
| --- | --- |
| First branch switch | For two equally probable worlds, one preserving the initial root and one redrawing it, a rule that selects redraw upon any switch in four independent qualifying games has accuracy $1-(1-D)^4/2=0.95635651\ldots$. This assumes noiseless branch measurements and costs 30 starts on average. |
| Square warehouse | The [universal parabolic constant](https://mathworld.wolfram.com/UniversalParabolicConstant.html) is $P=\sqrt2+\ln(1+\sqrt2)$. The known [mean distance to a unit square's center](https://mathworld.wolfram.com/SquarePointPicking.html) is $P/6$, also [OEIS A103712](https://oeis.org/A103712). Relative to the center-to-corner distance, the mean is $R=P/(3\sqrt2)=(28-8D)/45=0.54107508004674\ldots$. This is an affine conversion. Obstructed aisle routes require their own model. |
| Mechanical integral | $I_m=\int_0^1 t^m/\sqrt{1+t^2}\ \mathrm{d}t$ obeys $mI_m=\sqrt2-(m-1)I_{m-2}$ for $m\ge2$. Hence $48I_6=13\sqrt2-15\ln(1+\sqrt2)$ and $D=6I_6/\sqrt2$. The exponent and normalization are model choices. |
| Filter area in round 10 | $J=\int_0^1(1+x^4)^{-1}dx=\pi/(4\sqrt2)+(13-8D)/30$ is [OEIS A181048](https://oeis.org/A181048). This area can be written entirely in terms of standard constants. |

The construction in seven dimensions uses the same beta law. It does not establish a seven-dimensional physical effect or a universal 45.65 percent efficiency.

## Independent verification

The first 110 fractional digits are

~~~text
0.45645267473706778738621234953018499502994628935018640081490979481968124147434841162312048768320007236953065232
~~~

The linked Python check proves the displayed prefix by exact rational bounds. Expand $\mathrm{artanh}(1/\sqrt2)/\sqrt2$ as a power series. In the omitted tail replace $2j+1$ by $2m+1$ and sum a geometric series.

[Run the exact Python check](../../experiments/round-12/checks/d-bound.py).

## Search limits

The name is local to this journal. A reference table from 2007 already contains the analytic evaluation after substitution and scaling. The December 2026 search checked decimal prefixes, the integrals, related hypergeometric functions, arXiv and indexed OEIS pages. Direct OEIS search was unavailable. We found no established name for the full value in the sources checked and make no claim of historical priority.

[Other constant · τ](C.md) · [Four constants](../18-four-constants.md) · [Journal](../../README.md) · [CC BY-SA 4.0](../../LICENSE)
