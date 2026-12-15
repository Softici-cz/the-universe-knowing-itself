# Why Seven?

*The Universe Knowing Itself · Research note 17 · Round 09 · 14 December 2026*

In [the redraw game](13-what-survives-a-redraw.md) the probability of switching branches on the first transition, conditional on getting one, is

$$
D=\frac{13}{8}-\frac{15\log(1+\sqrt2)}{8\sqrt2}\approx0.456452674737.
$$

We found the same number in an average over seven coordinates. That dimension was initially chosen with the target integral in view. A useful test is to change the selection rule in the original game and predict **which dimension will appear next**.

## A geometric family

Choose a uniform direction in $d\ge2$ dimensions. Let $x$ be the absolute last coordinate and $S=1-x^2$ the share of squared length in the remaining coordinates. Define $D_d=\mathbb E[S/(1+S)]$. For example, two independent exponential clocks with rates $\lambda S$ and $\lambda$ give the first clock a winning probability of $S/(1+S)$ at fixed $S$. We have specified both rates. Changing the second one changes the answer.

The density of $x$ is proportional to $(1-x^2)^{(d-3)/2}$ on the unit interval. This follows by normalising a vector of independent standard normals, with the squared coordinate a beta variable of parameters $1/2,(d-1)/2$. For $m=(d-1)/2$ write

$$
I_s=\int_0^1(1-x^2)^s\ \mathrm{d}x,\quad
J_s=\int_0^1\frac{(1-x^2)^s}{2-x^2}\ \mathrm{d}x,\quad
D_d=\frac{J_m}{I_{m-1}}.
$$

Now $J_{m+1}=I_m-J_m$ and integrating the derivative of $x(1-x^2)^m$ gives $I_m=2mI_{m-1}/(2m+1)$. Thus

$$
D_{d+2}=1-\frac{d}{d-1}D_d,\quad
D_2=1-\frac1{\sqrt2},\quad
D_3=1-\frac{\log(1+\sqrt2)}{\sqrt2}.
$$

For the first seed, substitute $t=\tan\theta$ in the angular average of $1/(1+\sin^2\theta)$. For the second, integrate $1/(2-x^2)$ directly. The recurrence preserves a nonzero irrational term with rational coefficient. Even indices are algebraic irrational. Odd indices are transcendental since the nonzero logarithm of a positive algebraic number is transcendental by Hermite–Lindemann. All odd terms are rational affine functions of a single logarithm.

## A prediction made before the duration simulation

The game uses $U$ uniform on $[0,1]$ and $p=U^2(1-U^2)$. Given $p$, the two roots $a<b$ are redrawn with probabilities $b/(a+b),a/(a+b)$ after each success. Count the final failure in the duration $K$. Write $y=b-a$. It starts uniform because the set of $U$ with $\lvert U-\sqrt{1-U^2}\rvert\le z$ has length $z$. The survival chance and the switch probability at a reached transition are

$$
p(y)=\frac{(1-y^2)^2}{4},\qquad f(y)=\frac{1-y^2}{2-y^2}.
$$

Requiring $K\ge k$ weights the original density by $p^{k-1}$. This multiplies it by a constant times $(1-y^2)^{2(k-1)}$. Matching exponents gives $(d-3)/2=2(k-1)$. Therefore

$$
\boxed{\Pr(\text{first switch}\mid K\ge k)=D_{4k-1},\qquad k\ge2.}
$$

In this formula “first switch” means the first two readings differ. We keep asking about the same pair as we change the minimum duration. Reaching block two selects $D_7=D$. Each further success adds four to the effective dimension.

| Minimum blocks | Target | Prediction | Games kept out of two million | Switches | Estimate |
| ---: | --- | ---: | ---: | ---: | ---: |
| 2 | $D_7$ | 45.6453% | 267,206 | 121,895 | 45.6184% |
| 3 | $D_{11}$ | 47.4094% | 51,090 | 23,962 | 46.9015% |
| 4 | $D_{15}$ | 48.1629% | 10,755 | 5,092 | 47.3454% |
| 5 | $D_{19}$ | 48.5783% | 2,386 | 1,198 | 50.2096% |

The samples are nested. The last estimate is 1.59 standard errors high. The simulation compared four fresh draws with the current setting at every block. It never generated a seven-dimensional direction. The dimension describes selection, with no implication for physical space.

## Where the number is useful

- **An integration check.** With 500,000 uniform directions in seven dimensions the simulated average was $0.456495\pm0.000082$ (one standard error). Doubling the last coordinate before normalising moved it to 0.390502. Taking the ratio after averaging would instead give $6/13$, too high by strict concavity.
- **A square floor.** For a uniform point in a square of side $s$ the mean straight distance to the centre is $s(\sqrt2+\log(1+\sqrt2))/6$. In one of eight symmetric regions put the coordinates equal to $(x,tx)$, $0\le x\le s/2$, $0\le t\le1$. The Jacobian is $x$. Dividing the mean by the corner distance gives $(28-8D)/45\approx0.54107508$. For $s=100$ metres this is 38.26 metres. Axis-aligned paths with unrestricted turns average 50 metres. A warehouse with fixed aisles needs a routing model.
- **An arc integral.** For $I=\int_0^1 t^6/\sqrt{1+t^2}\ \mathrm{d}t$, integrating derivatives of $t^{m-1}\sqrt{1+t^2}$ for $m=2,4,6$ gives $48I=13\sqrt2-15\log(1+\sqrt2)$ and $D=6I/\sqrt2$. The weight and normalisation matter. A shared logarithm alone predicts no efficiency.

[Reproduce round 09](../experiments/README.md#round-09) · [Next · Four constants](18-four-constants.md) · [Index](README.md) · [CC BY-SA 4.0](../LICENSE)
