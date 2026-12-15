# Four Constants from One Game

*The Universe Knowing Itself · Research note 18 · Round 10 · 14 December 2026*

Open [Four Constants](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/four-constants.html) offline. Compare the two ways of estimating π. One reaches ten useful decimal places while the other still has a visible error. Both read the same process.

In [machine B](13-what-survives-a-redraw.md) we record the duration $K$, including the first failed block, and a bit $Z$ saying whether the first two branches differ. With just one reading set $Z=0$. From [note 17](17-why-seven.md), $y$ starts uniform on the unit interval, the chance of continuing is $p=(1-y^2)^2/4$ and the chance of a switch given a transition is $f=(1-y^2)/(2-y^2)$. The entire input for our four formulas is

$$
a_n=\Pr(Z=1,\ K\ge n+1)=\int_0^1 f p^n\ \mathrm{d}y,\qquad n\ge1.
$$

Every denominator counts **all starts**. A game of length five with a switch contributes to the first four counts. In particular these estimates are correlated.

In the journal's current notation, $C$ is the [Mean Waiting Constant τ](constants/C.md) and $D$ the [Branch Switching Constant σ](constants/D.md). We retain $C,D$ in these formulas to match the original experiment. [Note 21](21-one-counter.md) obtains the same two means as scores in a different game.

## Four readings of one sequence

Put $L=13/15-4a_1=\log(1+\sqrt2)/\sqrt2$. Then

$$
\begin{aligned}
D &= \tfrac{15}{2}a_1,\\
C &= 2-L-\sum_{n\ge1}(3n-1)a_n,\\
\pi &= 9-7L-\sum_{n\ge1}(18n-3)a_n,\\
e &= \lim_{n\to\infty}(4a_{n+1}/a_n)^{-2n}.
\end{aligned}
$$

With the original records we have the shorter $C=\mathbb E K$, since $\mathbb E[K\mid y]=1/(1-p)$. Also $\Pr(K\ge2)=2/15$, which explains the conversion to $D$. A convenient direct estimator of π follows from

$$
\mathbb E[6K+(7-3K)Z\mid y]=\frac{6-3fp}{1-p}+4fp
=\frac4{1+y^2}+4-y^2+y^4.
$$

Integrating gives $\pi+58/15$. Equivalently,

$$
\boxed{\pi=6C-58/15+8D/15-3\mathbb E[(K-1)Z].}
$$

That last moment carries additional information. The identity requires more than the numerical values of $C,D$.

### Check the sums

Write $t=1-y^2$, $P=1/(1-t/2)$, $Q=1/(1+t/2)$ and $R=1/(1+t)$. Bars denote integrals from 0 to 1 in $y$. Then $\bar P=\pi/2$, $\bar R=L$, $C=(\bar P+\bar Q)/2$. Extend the sequence by the auxiliary integral $a_0=\int f=1-L$. For $G=\sum_{n\ge0}a_n$, $J_0=\sum_{n\ge0}(n+1)a_n$, sum inside the integral using $p\le1/4$. The integrands are

$$
\frac f{1-p}=\frac P3+Q-\frac{4R}3,\qquad
\frac f{(1-p)^2}=\frac P9+\frac{P^2}6+Q+\frac{Q^2}2-\frac{16R}9.
$$

Integrating the derivatives of $yP$ and $yQ$ gives $\overline{P^2}=1+\bar P$ and $\overline{Q^2}=(1+\bar Q)/3$. This yields $C=1+4G-3J_0$. Separate $a_0$ and use $\mathbb E[(K-1)Z]=\sum_{n\ge1}a_n$ for the π formula. The bounds $0\le a_n\le4^{-n}/2$ limit the truncation errors from the first omitted index $N$ to $2N4^{-N}$ and $(12N+2)4^{-N}$ respectively. With 19 exact inputs the π sum gives 3.141592653620, within $2.21\times10^{-10}$. Sampling error is separate.

### Where e enters

Set $b_n=4^n a_n$. Use $f=1/2-y^2/4-y^4/[4(2-y^2)]$ and integrate powers of $y$ against $(1-y^2)^{2n}$. The integrals are $\frac12\mathrm B(j+1/2,2n+1)$ for powers $2j$. The [gamma ratio expansion](https://dlmf.nist.gov/5.11#iii) gives

$$
b_n=\frac{\sqrt\pi}{4\sqrt{2n}}\left(1-\frac5{16n}+O(n^{-2})\right).
$$

Thus $32n b_n^2\to\pi$ and $b_{n+1}/b_n=1-1/(2n)+O(n^{-2})$. Taking the log proves the limit for $e$. At $n=100{,}000$ integration gives 3.141573 and 2.718251. Our longest sampled game reached block nine. The estimate for $e$ comes from the model. Changing the initial density to $2y$ changes these limits to zero and $e^2$.

## An archive that misses a memory

In a second machine keep the first two readings. From the third onward, copy the branch two positions back with probability one half. Otherwise make a fresh draw. Given $p$, the continuation decisions ignore the branch. This change preserves the full law of $(K,Z)$ and therefore every $a_n$. It even preserves the joint law of each adjacent pair by induction.

In two million paired synthetic starts, the two archives matched record by record. They gave $C=1.165289$, $D=0.457745$ and a direct estimate of π of 3.140143. Subtracting $7.5(\mathbf1_{K\ge2}-2/15)$ from the direct estimator gave 3.141293 with standard error 0.000681 across 100 batches. We report the raw first success rate too, 13.318% against 13.333% expected.

Try **One extra bit**. Among 50,629 runs that reached the third reading, ask if the first and third branches differed.

| Mechanism | Prediction | Observed |
| --- | ---: | ---: |
| Fresh branch | $D_{11}=47.4094$% | 24,221 (47.8402%) |
| Copy with probability 1/2 | $D_{11}/2=23.7047$% | 12,078 (23.8559%) |

Copying forces agreement on exactly the trials where it is used. The paired difference was 23.98 percentage points, with an approximate 95% interval of 23.60 to 24.36. Better precision on any of the original counts would have missed it.

## What kind of relation have we established?

Write $u=\log(2+\sqrt3)$, $v=\log(1+\sqrt2)$. The numbers $i\pi,u,v$ are rationally linearly independent. The imaginary part isolates the first. Exponentiate a putative integer relation between the other two. Conjugating $\sqrt3$ while fixing $\sqrt2$ inverts the first base and leaves the second fixed. Division makes the first exponent vanish, then the second. By [Baker's theorem, equation (28)](https://arxiv.org/pdf/2010.10256#page=11), adjoining 1 gives linear independence over the algebraic numbers. The invertible algebraic change of coordinates

$$
C=\pi/4+u/(2\sqrt3),\qquad D=13/8-15v/(8\sqrt2)
$$

proves the same for $1,\pi,C,D$. In particular $C/D$ is transcendental.

Two finite tests included $e$. Exact rational enclosures excluded all 3,993,960 primitive linear forms up to sign with all four variables present and integer coefficients bounded by 12, including the intercept. Among all $5^{15}-1=30{,}517{,}578{,}124$ nonzero polynomials of total degree at most two with coefficients from −2 to 2, the smallest absolute value was approximately $5.15008425658\times10^{-9}$, attained up to sign by

$$
2-2C+2D-2\pi^2+\pi e+2\pi D+e^2+eC-eD-C^2-D^2.
$$

The code splits the coefficient list into two groups, sorts partial sums and bounds rounding error. It covers the whole finite class without evaluating each polynomial individually.

**Separate implication using Schanuel's statement.** Apply it to $1,i\pi,u,v$ with exponentials $e,-1,2+\sqrt3,1+\sqrt2$. The generated field must have transcendence degree at least four, which would give algebraic independence of $e,\pi,C,D$. A [December 2026 preprint](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) reports a proof. [Andrew Sutherland's dated checks](https://math.mit.edu/~drew/schanuel/) distinguish checking formal submissions from reviewing their correspondence with the written claims. We have not audited that proof. All earlier results here stand without it.

[Reproduce round 10](../experiments/README.md#round-10) · [Next · Matching snapshots](19-matching-snapshots.md) · [Index](README.md) · [CC BY-SA 4.0](../LICENSE)
