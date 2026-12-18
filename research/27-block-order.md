# Block Order and Hyperbolic Volume

*The Universe Knowing Itself contributors · Research Note 27 · Preprint v1 · 18 December 2026*

[English PDF](block-order-en.pdf) · [České PDF](block-order-cs.pdf) · [Code and data](../experiments/issue-17-entropy-volume/density/) · [Discussion](https://github.com/Softici-cz/the-universe-knowing-itself/issues/17)

**Abstract.** Two cyclic words, `11221122` and `11211222`, each contain four ones, four twos and four changes of symbol. They give different hyperbolic volumes. How much of the geometry survives if we keep only those three counts?

For once-punctured torus bundles with alternating exponents in $\{1,2\}$, we give sharp bounds on the volume loss per change. The two extremal patterns are `1122` and `12`. The bounds determine every possible limiting density at fixed composition. For independent blocks with $p=\Pr(a_i=2)$ the limiting density $D_\ast(p)$ is real analytic and strictly convex. Its minimum occurs at $p\simeq0.8901687050$. At $p\simeq0.7843534030$ a random source has the same density as the deterministic all-two source.

![Possible densities at fixed composition and the minimum for independent blocks](../experiments/issue-17-entropy-volume/density/curve-en.svg)

**Figure 1.** Both vertical axes show volume per crossing in curvature $-1$. The shaded region contains all attainable limits. The green curve tracks independent blocks. The right panel changes scale to show the two points of equal density.

**Precision.** At equal probabilities the computer-assisted proof gives

$$
1.857783175667 < D_\ast(1/2) < 1.857783175674.
$$

This fixes 11 decimal places after rounding. Two numerical extrapolations agree at 26 decimal places, giving $1.85778317566894661409216933$.

*AI-assisted research preprint, pending independent review. The computations support no claim of arithmetic novelty.*

<!--page-->

## 1. Sharp bounds from three counts

Let $a=(a_1,\ldots,a_k)$ have even positive length, with $a_i\in\{1,2\}$. Write $T(a)$ for the volume of the once-punctured torus bundle with monodromy

$$
L^{a_1}R^{a_2}\cdots L^{a_{k-1}}R^{a_k},\qquad
L=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad R=L^\top.
$$

Let $n_1,n_2$ count the two symbols, $s=n_1+2n_2$ and $S$ count changes between consecutive symbols, including the last-to-first pair. The normalized density is $2T/s$. Section 9 explains the crossing interpretation.

Put $A=T(11)/2=v_3$ and $B=T(22)/2=2G$, where $v_3$ is the volume of the regular ideal tetrahedron and $G$ is Catalan’s constant. Define

$$
c_-=\frac{2A+2B-T(1122)}{2}, \qquad
c_+=\frac{A+B-T(12)}{2}.
$$

**Theorem 1.** For every such word,

$$
\boxed{c_- S\ \le\ n_1 A+n_2 B-T(a)\ \le\ c_+ S.}
$$

For $S>0$, equality on the left holds precisely for repetitions of `1122` up to cyclic shift. Equality on the right holds precisely for repetitions of `12` up to cyclic shift. Both sides are equalities for constant words. Numerically $c_-\simeq0.034183669981$ and $c_+\simeq0.090064005658$. Sections 2–3 prove the theorem.

### All limiting densities at fixed composition

**Corollary.** If $n_2/k\to p$ as $k\to\infty$ and $C(p)=(1-p)A+pB$, the set of attainable limits $D$ is exactly

$$
\frac{2[C(p)-2c_+\min(p,1-p)]}{1+p}
\ \le D\le\ \frac{2C(p)}{1+p}.
$$

Indeed $S\le 2\min(n_1,n_2)$. Two long constant runs attain the upper endpoint in the limit. To attain the lower one, alternate until the minority symbol runs out and append the remaining symbols. Replace any fraction of the alternating part by two constant runs of equal length to interpolate. Rounding block counts to even lengths costs a vanishing fraction. Section 4 justifies ignoring finitely many joins.

At $p=1/2$ the range is approximately $[1.777829856,1.897915197]$. The lower endpoint is the global minimum over all orders and compositions, since the lower bound decreases up to $1/2$ and increases thereafter.

<!--page-->

## 2. Turning angles into a bound

Following Guéritaud [1, Table 1 and §6], each block starts with a hinge layer $H$. A double block adds one non-hinge layer $N$. With consecutive parameters $u,v,w\in[0,\pi/2]$ in cyclic order, the middle layer has angles, up to exchange of $x$ and $y$,

$$
x=\begin{cases}u+v-w&(H),\\u+w&(N),\end{cases}
\qquad y=2v-x,\qquad z=\pi-2v.
$$

Feasibility requires nonnegative angles. With $\Lambda(t)=-\int_0^t\log(2\sin r)\,dr$, the layer contributes $f=\Lambda(x)+\Lambda(y)+\Lambda(z)$. The maximum of $F=\sum_i f_i$ equals $T$. For pure singles the optimum is $v_H=\pi/3$. For pure doubles it is $v_H=\pi/4,\ v_N=3\pi/8$. Substitution gives zero gradients and the values in §1 using $\Lambda(\pi/4)=G/2$.

### A posteriori error bound

At a strictly feasible vector $w$ let $g=\nabla F(w)$. If $\sin x\sin y>1/3$ in every layer, the maximizer $w^\ast$ satisfies

$$
0\le T-F(w)\le\tfrac34\|g\|_2^2,\qquad
\|w-w^\ast\|_2\le3\|g\|_2.
$$

The negative layer Hessian in $(x,y)$ has diagonal entries $\cot x+\cot z,\cot y+\cot z$ and off-diagonal entry $\cot z$. It is positive definite with determinant one. Minimizing its quadratic form at fixed $dx+dy=2\,dv$ gives the lower bound

$$
\frac{4(dv)^2}{\cot x+\cot y}
=4\frac{\sin x\sin y}{\sin z}(dv)^2.
$$

Along the segment from $w$ to $w^\ast$, concavity of sine preserves at least $1-t$ times each initial sine. For $d=w^\ast-w$, Taylor’s integral remainder with weight $1-t$ gives $T-F(w)\le g^\top d-\|d\|_2^2/3$, using $\int_0^1(1-t)^3dt=1/4$. Continuity handles a boundary endpoint. Completing the square gives the first bound, and nonnegative gain gives the second.

**Example.** Applying the local rule of §3 and rounding outwards gives disjoint intervals for the opening pair. The three counts alone give the same bounds for both.

| Word | Lower bound on $2T/s$ | Upper bound on $2T/s$ |
|:--|--:|--:|
| `11221122` | 1.875126083188 | 1.875126083189 |
| `11211222` | 1.871704987811 | 1.871791665139 |

<!--page-->

## 3. A certificate on 4,096 edges

**Local rule.** For $H_j$ read blocks $j-h,\ldots,j+h-1$. For $N_j$ read $j-h,\ldots,j+h$ with the known center omitted. Encode a single as zero, earliest bit least significant. At $h=4$ each table has 256 entries. A block volume $V_j$ and the gradient components assigned to its layers use at most $m=2h+4=12$ blocks, from $j-h-2$ to $j+h+1$. Read short words cyclically.

**Exact equality cases.** In the mathematical rule replace the entries visited by pure words, `12` and `1122` by the exact optimal parameters on those periods. The verifier [short.py](../experiments/issue-17-entropy-volume/density/short.py) checks consistency of the rounded entries and a gradient residual below $10^{-12}$ per component. The script also checks that distinct reference phases use distinct entries. By §2, at most six layers give a parameter error below $10^{-11}$. Strict concavity gives uniqueness, so repeating a period repeats its optimum. A pure period can be doubled.

Let $b_j$ equal $A$ or $B$ according to the symbol. Write $\delta_j=b_j-V_j$, let $s_j$ indicate a change from the previous block, and let $g_j^2$ sum squared gradient components in this block. By §2 it suffices to prove nonnegative cyclic sums of both weights

$$
q_j^-=\delta_j-c_-s_j-\tfrac34g_j^2,\qquad
q_j^+=c_+s_j-\delta_j.
$$

Each length-12 window is an edge from its 11-bit prefix to its 11-bit suffix. A cyclic word gives a closed walk. For each sign the critical edges form two pure loops and the corresponding equality cycle. Each such circuit has exactly zero total weight.

**Integer check.** Form approximate weights with the same rounded reference periods. Drop the vanishing gradient term on critical edges. Subtract a margin of $\lfloor4U^2/10000\rfloor/(4U^2)$ on every other edge, where $U=2^{60}$. In units of $1/(4U^2)$ the verifier constructs integer potentials in 20 and 13 relaxation rounds. It checks every adjusted edge directly,

$$
\widetilde q(u,v)+d(u)\ge d(v).
$$

The potentials telescope. Before the margin, the weight error is below $10^{-7}$ (§6). Remove complete critical circuits from any closed walk. The critical cycles are vertex-disjoint, so at most three consecutive critical edges remain between two other edges. One margin exceeds four errors. Every walk using any other edge thus has strictly positive exact sum. This proves Theorem 1, including equality. See [5] for related cycle optimization on de Bruijn graphs.

<!--page-->

## 4. A uniform local approximation

Use a second local rule, with $h=12$, on every word. The [integer verifier](../experiments/issue-17-entropy-volume/density/certificate.cpp) checks all $2^{28}$ windows. At its starting vector $w_0$ it gives $\|g_0\|_\infty<10^{-4}$. Set $g_n=\nabla F(w_n)$ and $w_{n+1}=w_n+\alpha g_n$ with $\alpha=1/25$.

### Control independent of word length

On the tube $\|w-w_0\|_\infty\le0.01$ we have $I\preceq-\nabla^2 F\preceq49 I$. The initial open intervals checked by both verifiers are

| Layer | $x$ | $y$ | $z$ |
|:--|:--|:--|:--|
| $H$ | $(0.64,1.25)$ | $(0.64,1.25)$ | $(0.89,1.85)$ |
| $N$ | $(1.46,1.94)$ | $(0.48,0.87)$ | $(0.71,0.82)$ |

Enlarge the endpoints by $(0.03,0.03,0.02)$ and $(0.02,0.04,0.02)$ respectively. The quadratic form in §2 gives the lower bound. For the upper bound drop negative terms in $\sum_\theta\cot\theta\,(d\theta)^2$. Upper bounds on positive cotangents are $(1.5,1.5,0.85)$ and $(0.2,2.2,1.3)$. By weighted Cauchy–Schwarz, $(\sum a_i d_i)^2\le\sum|a_i|\sum|a_i|d_i^2$. The middle variable contributes at most $22.8$ and each neighbor at most $9.2$. Even their sum is below 49.

Along one step the gradient is multiplied by $I+\alpha\int_0^1\nabla^2F(w_n+t\alpha g_n)\,dt$. Its spectral norm is at most $\rho=24/25$, and it reaches at most two layers away. Each row of a product of $n$ such matrices has at most $4n+1$ nonzero entries. Thus

$$
\|g_n\|_\infty\le10^{-4}\sqrt{4n+1}\,\rho^n,\qquad
\sum_{n\ge0}\alpha\|g_n\|_\infty\le10^{-4}\sqrt{97}<0.001.
$$

The second estimate is Jensen’s inequality with weights $\alpha\rho^n$. Inductively bound each planned step using the current gradient before applying the Hessian estimate along it. The smaller radius $0.001$ ensures $\sin x\sin y>1/3$ throughout. The iterates converge to the interior optimum.

Each fixed iterate uses finite windows. By §2 the per-block error vanishes uniformly. Finitely many joins therefore have vanishing normalized cost, as used in §1. For independent draws with $\Pr(a_i=2)=p$, the empirical frequencies of all finite windows converge almost surely to product probabilities. Along even prefixes this proves existence of

$$
F_\infty(p)=\lim T/k,\qquad D_\ast(p)=2F_\infty(p)/(1+p).
$$

<!--page-->

## 5. The minimum for independent blocks

**Theorem 2.** On $[0,1]$ the density $D_\ast$ is real analytic and strictly convex. It has a unique minimizer $p_0$ and exactly one point $p_1<1$ with $D_\ast(p_1)=D_\ast(1)$. Section 6 gives rigorous enclosures.

Let $F_0$ be the expected initial volume per block and $E$ the tabulated upper bound on the expected $g_j^2$. Both are Bernstein polynomials of degree 28. Coefficient $j$ is a mean conditional on exactly $j$ doubles. The largest coefficient $E_{\max}$ of $E$ is below $1.3\cdot10^{-9}$.

**Step gains.** Let $P_n$ be the expected gain per block from step $n$ to $n+1$. A window of length $M_n=30+4n$ suffices. For either layer of block $j$, the first updated parameter uses only $[j-h-2,j+h+1]$. At distance two to the right it can reach $H_{j+2}$ but never $N_{j+2}$. Each further update adds at most two blocks per side, and evaluating volume adds one per side.

Condition on the number of doubles in a cycle of exactly $M_n$ blocks. A full window uses each position once. Averaging over rotations converts the local gain into total gain divided by length. Total gain is nonnegative because $\alpha<2/49$. Concavity and contraction bound it above by $\alpha\rho^{2n}\|g_0\|_2^2$. The conditional law on a shorter window is a mixture over counts. Hence every Bernstein coefficient of $P_n$ lies in $[0,\alpha\rho^{2n}E_{\max}]$, and pointwise $P_n(p)\le\alpha\rho^{2n}E(p)$.

Write $a_j=\alpha\sum_{n\ge0}\rho^{2n}M_n^j$ and $R=F_\infty-F_0=\sum_n P_n$. The series converges locally uniformly for complex $z$ with $\rho^2(|z|+|1-z|)^4<1$, by the binomial theorem. This proves analyticity. First and second Bernstein differences give

$$
0\le R\le a_0 E,\quad |R'|\le a_1 E_{\max},\quad
|R''|\le2a_2 E_{\max}<1.04\cdot10^{-5}.
$$

In the interior, the bound for $|R'|$ also holds with $E(p)/\min(p,1-p)$ in place of $E_{\max}$, by bounding each basis function’s logarithmic derivative.

**Sign test.** Rational arithmetic gives $F_\infty''>0.194$. Thus $J=(1+p)F_\infty'-F_\infty$ increases, with $J(0)<0<J(1)<0.065$. Now $D_\ast'=2J/(1+p)^2$ changes sign once and $(1+p)^3D_\ast''/2=(1+p)^2F_\infty''-2J>0$. Finally $D_\ast(1/2)>D_\ast(1)$ gives the second crossing.

<!--page-->

## 6. How to audit the arithmetic

**Fixed point.** One unit is $\varepsilon=2^{-60}$. [coefficients.py](../experiments/issue-17-entropy-volume/density/coefficients.py) brackets $\pi$ using Machin’s formula and alternating series. For $y=(t/2)^2$ set $S(y)=\sin(2\sqrt y)/(2\sqrt y)$. The exact identity $-S'=S(-\log S)'$ generates the coefficients of $-\log S=\sum_{j\ge1}C_j y^j$. Integration gives

$$
\Lambda(t)=t\left[1-\log(2t)+\sum_{j\ge1}\frac{C_j}{2j+1}y^j\right].
$$

After reflection the argument lies in $[0.4,1.6]$. Euler’s sine product gives $C_j y^j=\zeta(2j)(t/\pi)^{2j}/j$. The tail after 32 terms is at most $2(0.26)^{33}/(33\cdot0.74)<\varepsilon$. Evaluate both $\log t$ and $\log 2$ via $\log t=2\operatorname{atanh}((t-1)/(t+1))$. The argument has magnitude at most $3/7$. The tail after power 47 is at most $2(3/7)^{49}/(49(1-9/49))<\varepsilon$.

Every division or scaled product loses less than one unit. Reflection costs at most one unit. The squared arguments and the argument of the inverse hyperbolic tangent cost at most five units each. Both Horner schemes have multiplier below $0.65$ in magnitude, coefficients at most one and exact intermediates below three. Thus $e_{i+1}\le0.65e_i+20\varepsilon$ gives less than $60\varepsilon$ per polynomial. Including final products and sums we allow $20\,000\varepsilon$ per log or $\Lambda$, $60\,000\varepsilon$ per layer volume and $200\,000\varepsilon$ per gradient component.

For §3 the additional $10^{-11}$ parameter perturbation changes angles by at most $4\cdot10^{-11}$. Here $|\Lambda'|<1$, the absolute Hessian row sums are below 49 by §4, and $|g_i|<0.1$ before perturbation. The sine product condition persists. Including the period constants, each weight changes by less than $10^{-7}$.

**Rational checks.** [check_curve.py](../experiments/issue-17-entropy-volume/density/check_curve.py) differences lower and upper coefficient bounds outwards. It brackets both roots by opposite signs, then bounds the minimum by a supporting line at the left endpoint and the value there. The results are

$$
\begin{aligned}
0.89016870497 &<p_0<0.89016870504,\\
1.8301357899118 &<D_\ast(p_0)<1.8301357899121,\\
0.78435340294 &<p_1<0.78435340296 .
\end{aligned}
$$

The same calculation gives the interval at $1/2$ on the first page. The auxiliary [rational checks](../experiments/issue-17-entropy-volume/density/check_constants.py) verify the trigonometric bounds, the two tails and the size of the graph margin.

<!--page-->

## 7. A second definition from dynamics

The minimizer has a description that uses no angle or volume integral. On the free group generated by $x,y$, let $L$ fix $x$ and send $y$ to $xy$. Let $R$ fix $y$ and send $x$ to $xy$. Compose the automorphisms in the matrix order of §1 to obtain $\varphi$. Set

$$
\Gamma=\langle x,y,t\mid t x t^{-1}=\varphi(x),\ t y t^{-1}=\varphi(y)\rangle,
\qquad M=tI-\big(\partial_j\varphi(i)\big)_{i,j=x,y}.
$$

The Fox derivative satisfies $\partial_j i=\mathbf{1}_{i=j}$ and $\partial_j(uv)=\partial_j u+u\partial_j v$ for group elements. Consider the action of $\Gamma$ on the Pontryagin dual of the left module

$$
(\mathbb Z\Gamma)^2/(\mathbb Z\Gamma)^2M.
$$

Write $h(a)$ for its **topological sofic entropy**, using natural logs. It measures the exponential growth of distinguishable approximate models of the action on finite sets.

### The normalization and its consequence

The relators $t i t^{-1}\varphi(i)^{-1}$ give $M$ after deleting the time column from their Fox matrix. The two substitutions induce $L,R$ on abelianization. Under the identification of the outer automorphism group of a rank-two free group with $\mathrm{GL}_2(\mathbb Z)$ this gives the bundle group. It is residually finite. Nonzero time survives in a finite cyclic quotient. For a nontrivial kernel element take a separating finite-index subgroup of the free group and intersect all subgroups of that index. The resulting characteristic quotient is finite and $\varphi$ has finite order on it. Taking the corresponding finite semidirect product separates the element. A nested separating sequence gives a sofic approximation.

By Kitano–Morifuji [3, Theorems 3.3–3.4], the logarithmic torsion is both $-T/(3\pi)$ and $-2\log\det_\Gamma M$. The finite trace series excludes a nonzero kernel, whose projection would force harmonic divergence. Adjoint conventions give the same spectral traces for the square matrix. Hayes [4, Theorem 1.1(ii)] now gives $h(a)=\log\det_\Gamma M$. Consequently

$$
\boxed{D_\ast(p)=12\pi\lim_{k\to\infty}\frac{h(a)}{s(a)}.}
$$

Minimizing this entropy per unit length defines the same $p_0$ even without the factor $12\pi$. Both constructions share the word and its group. The equality follows from existing theorems and applies to the whole curve.

The source’s Shannon entropy answers a different question. At $p_1$ it is about $0.752$ bits per block, whereas at $p=1$ it vanishes. The two sources have equal limiting geometric density.

<!--page-->

## 8. Two numerical estimates and a search

**Periodic words.** For each length $n\le25$, group words by rotation and reversal, retaining multiplicities. Reversal exchanges the sides of each hinge and preserves volume. For odd lengths take half the volume of the doubled word. The unaccelerated quantity is $2\mathbb E_p T_n/[n(1+p)]$. Here are selected values at $p=1/2$ with Wynn’s epsilon algorithm [6] of order $r$ on lengths $n-4r,n-4r+2,\ldots,n$.

| Length $n$ | Order $r$ | Rounded estimate |
|--:|--:|:--|
| 20 | 0 | 1.85778317558903196932365121 |
| 24 | 0 | 1.85778317566783029569456673 |
| 22 | 3 | 1.85778317566894661409216992 |
| 24 | 3 | 1.85778317566894661409216934 |
| 24 | 5 | 1.85778317566894661409216933 |
| 25 | 6 | 1.85778317566894661409216933 |

**Open-chain insertion.** Define $W_b$ by summing the layers between two boundary hinges, including both hinges. Fix those hinges at $b$ and their exterior neighbors at $\pi/3$. Maximize over interior parameters. For words $u,v$ of length $h$, form

$$
K_{uv}=(1-p)W_b(u^{\rm rev}1v)+pW_b(u^{\rm rev}2v)-W_b(u^{\rm rev}v).
$$

Seek a stationary value $\lambda$ by solving $Kz=\lambda\mathbf{1}$ with $\sum_i z_i=1$. The weights can be negative. This ansatz seeks an average insertion gain independent of the opposite context. Center at the first row and column, then eliminate with full pivoting to a threshold of $10^{-27}$. The estimate is $2\lambda/(1+p)$.

At $h=8,9$ and both $b=0.84$ and $b\simeq\pi/3$, all four estimates round to $1.85778317566894661409216933$. The two methods share the layer solver. Neither extrapolation has a proved remainder. The variation with $r$ illustrates why the final digits require caution.

**Recognition checks.** An [OEIS query](https://oeis.org/search?q=1%2C8%2C5%2C7%2C7%2C8%2C3%2C1%2C7%2C5%2C6%2C6%2C8%2C9%2C4%2C6%2C6%2C1%2C4%2C0%2C9%2C2) for 22 digits returned no match. The last expression from [RIES](https://github.com/clsn/ries) at level 5 was $\exp[(\pi+(2-1/(2+\pi))/\pi)/6]$. It exceeds the estimate by about $9.46\cdot10^{-14}$ and lies inside the rigorous interval. A bounded PSLQ search returned no relation. These tests decide neither irrationality nor priority.

<!--page-->

## 9. Scope and inference

### Two-bridge links and three-braid closures

The sharp finite-word inequalities concern bundles. For the two link families of [issue 17](https://github.com/Softici-cz/the-universe-knowing-itself/issues/17) the results transfer in the limit. A two-bridge link with continued fraction $[a_1+1,a_2,\ldots,a_{k-1},a_k+1]$ has $s+2$ crossings. By Futer [1, Appendix A], half its volume is the maximum after cutting at a hinge with both endpoints fixed to $\pi/2$. The omitted layer is flat, giving the upper bound $T$.

For a lower bound divide parameters by $\pi/2$. Set $q_i=1$ at the cut and on non-hinge layers, and $q_i=2/3$ elsewhere. Replace optimal $b_i$ by $(1-\lambda_i)b_i+\lambda_i q_i$ with $\lambda_i=(6/7)^{d(i,0)}$, using cyclic distance in layers. In the triple for an uncut layer $i$, factor out the same weight $\lambda_i$ at all three positions. Neighbor $j$ in the auxiliary triple acquires a correction $(\lambda_j/\lambda_i-1)(q_j-b_j)$ of magnitude at most $1/6$. The first two normalized auxiliary angles initially have slack at least $1/3$. The third is unchanged by neighbors. Feasibility follows, and concavity bounds the loss by $v_3\sum_i\lambda_i\le13v_3$, including the removed layer.

For the closure of $\sigma_1^{a_1}\sigma_2^{-a_2}\cdots\sigma_1^{a_{k-1}}\sigma_2^{-a_k}$ with $s$ crossings, drilling the axis gives volume $2T$. The filling estimate of Futer, Kalfagianni and Purcell [2, §§2.3–2.4 and proof of Theorem 5.6] gives a multiplicative factor $(1-O(k^{-2}))^{3/2}$. Since $T=O(k)$, the loss is $O(1/k)$. In both families normalizing by crossings removes the discrepancy.

### Recovering a source

For independent blocks, density alone does not always determine $p$. Record also the limiting switch frequency $r=2p(1-p)$. The two candidates are

$$
p=\frac{1\pm\sqrt{1-2r}}{2}.
$$

Choose the minus sign above $D_\ast(1/2)$ and the plus sign below. Equality forces $p=1/2$. This follows from decrease to the left of $1/2$, strict convexity and $D_\ast(1)<D_\ast(1/2)$. Finite samples require uncertainty bounds. With dependent blocks, the expression for $r$ can fail.

**Open problem.** Can the sharp bounds be proved directly from the geometry, without a finite graph or an integer certificate?

<!--page-->

## 10. Reproduction and references

The [reproduction guide](../experiments/issue-17-entropy-volume/density/) gives dependencies, commands and input formats. In that directory, `make quick` checks the complete short graph proof and the rational deductions from the archived table. A standard Python 3.12 installation suffices for the three scripts below.

| Command | What it checks |
|:--|:--|
| `python3 short.py` | Both potentials on all 4,096 edges |
| `python3 predict.py 11211222` | The second interval in §2 |
| `python3 check_curve.py 0.5` | Convexity, both roots and density bounds |

**Full check.** Run `make full` to regenerate the proposed table and verify all 268,435,456 windows with integer arithmetic. Run `make numeric` for the periodic and insertion estimates. The latter also tests 4,096 words against the bounds, checks eight periods using an independent multiprecision solver, and compares 1,001 grid estimates with their enclosures. Record the Git revision when repeating the computation.

### References

1. F. Guéritaud, with an appendix by D. Futer. [On canonical triangulations of once-punctured torus bundles and two-bridge link complements](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf). *Geometry & Topology* **10** (2006), 1239–1284. Table 1, §6, Appendix A.
2. D. Futer, E. Kalfagianni and J. S. Purcell. [Cusp areas of Farey manifolds and applications to knot theory](https://arxiv.org/abs/0808.2716). arXiv:0808.2716v4. §§2.3–2.4, proof of Theorem 5.6.
3. T. Kitano and T. Morifuji. [$L^2$-torsion invariants and the Magnus representation of the mapping class group](https://arxiv.org/abs/0801.4429). arXiv:0801.4429. Theorems 3.3–3.4.
4. B. Hayes. [Fuglede–Kadison Determinants and Sofic Entropy](https://arxiv.org/abs/1402.1135). *Geometric and Functional Analysis* **26** (2016), 520–606. Theorem 1.1(ii).
5. J. Bochi and Y. Zhang. [Ergodic optimization of prevalent super-continuous functions](https://arxiv.org/abs/1501.00961). arXiv:1501.00961v3.
6. NIST Digital Library of Mathematical Functions. [§3.9, Acceleration of Convergence](https://dlmf.nist.gov/3.9). Wynn’s epsilon algorithm.

### Publication record

The Universe Knowing Itself contributors (2026). *Block Order and Hyperbolic Volume*. Research Note 27, v1. [Repository and revision history](https://github.com/Softici-cz/the-universe-knowing-itself/commits/main/research/27-block-order.md) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

The question originated in a human–ChatGPT research project. AI assisted with the arguments, code, calculations and writing. Independent checks of the local rules, error budgets and geometric transfer are especially welcome.
