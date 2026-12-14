# A Near Miss and Infinitely Many Transcendental Waiting Times

*The Universe Knowing Itself · Research note 07 · 14 December 2026*

The two rules of [note 03](03-two-universes-identical-observations.md) share a mean waiting time, measured in blocks of four values:

$$C=\int_0^1\frac{du}{1-u^2+u^4}=\frac{\pi}{4}+\frac{\log(2+\sqrt3)}{2\sqrt3}\approx 1.1655711615.$$

Let r be the first positive root of $\tan x = 2x$, which is also the first maximum of $\sin^2 x/x$. Then $r\approx 1.1655611852$. Their first four digits after the decimal point agree. Is that a clue?

## Proven

- $C\neq r$. Two certified methods, interval arithmetic and exact rational bounds, give agreeing digits beyond 100 decimal places:
  $C-r = 9.976340710176547\ldots\times10^{-6}$.
- **C is transcendental.** Write $C=\frac{1}{4i}\,\mathrm{Log}(-1)+\frac{1}{2\sqrt3}\log(2+\sqrt3)$. The two logarithms are linearly independent over the rationals, because one is purely imaginary and the other real. By Baker's theorem (as stated in [Masser et al., §4, (4.1)](https://doi.org/10.1112/blms.12553)), the numbers $1$, $i\pi$ and $\log(2+\sqrt3)$ are linearly independent over the algebraic numbers.
- **r is transcendental.** From $\tan r=2r$ we get $e^{2ir}=(1+2ir)/(1-2ir)$. If r were algebraic, the left side would be transcendental by the Hermite–Lindemann theorem, while the right side would be algebraic.
- r is not a rational multiple of π. At most one of $C-r$ and $C/r$ can be algebraic.
## Conditional result

- **Conditional on Schanuel's conjecture,** π, $\log(2+\sqrt3)$ and r are algebraically independent. Then $C-r$, $C/r$ and every nonconstant rational function of C and r with algebraic coefficients are transcendental. We treat this as conditional throughout. Neither individual transcendence proof needs this assumption.

## How surprising is the gap?

We looked for an explanation in two ways:

- We wrote down candidate mechanisms before seeing the high-precision numbers. These included expansions around π/4, contour integrals, variational approximations, and two parameter families linking $C(s)=\int_0^1[1-su^2(1-u)^2]^{-1}du$ to roots of $\tan x=ax$.
- We derived twelve unused cases in advance, each with a tolerance.

None of the twelve predictions met the proposed tolerance. A Newton step from C to r recomputes the gap accurately, but that does not explain why the gap is small. An integer-relation search over 20 pre-registered bases at 200 digits found no relation. The search covered a finite list of expressions and cannot exclude an untested identity.

**How often does such a gap arise?** Two fixed numbers have no "probability of coincidence". A probability exists only for a specified search process:

| Search model | How often a target lands at least this close to the catalogue |
| --- | ---: |
| One random target, log-uniform on [1, π/2], 2,209 catalogue values | 3.9% |
| Same with the smaller catalogue (blocks up to 4) | 0.23% |
| Fixed r, random catalogue | 2.4–3.9% |
| All first roots of $\tan x=(p/q)x$, $1\le q<p\le12$ (45 targets) | 54–83% |
| Wider families of simple equations | 94–100% |

For fixed r, C is its nearest catalogue entry. Across all 45 slopes, the pair (r, C) ranks **fourth** by absolute log ratio. Three slopes give closer matches with other entries.

| Slope | First positive root | Nearest mean | Absolute log ratio × 1,000,000 |
| ---: | ---: | ---: | ---: |
| 7/3 | 1.237371148 | 1.237372577 | 1.155 |
| 8 | 1.486927560 | 1.486930142 | 1.737 |
| 4 | 1.393249075 | 1.393243067 | 4.312 |
| 2 | 1.165561185 | 1.165571162 | 8.559 |

[Rebuild the catalogue and ranking](../experiments/README.md#check-the-published-results) from the allowed pattern counts. The calculation also gives the first two single-target coverage figures above.

The search windows above were chosen after the near miss was known. Counting blocks of eight values instead of four moves the mean far from r.

**Verdict.** Equality is ruled out. No deeper connection was found. How surprising the near miss is depends on the search model.

## Transcendence of nontrivial finite means

For blocks of k values, a rule continues on $a_j$ of the patterns with j values below the reference. Then
$q(u)=\sum_j a_j u^j(1-u)^{k-j}$ and the mean is $M=\int_0^1 du/(1-q(u))$.

**Theorem.** Suppose $a_0=a_k=0$, q is not identically zero, and $1-q$ has no repeated complex roots. Then M is transcendental, for **every** k.

*Proof.* Write the partial-fraction expansion over the complex roots ρ of $P=1-q$. No root lies in [0, 1]. Integrating term by term gives $M=\sum_\rho \mathrm{Log}((\rho-1)/\rho)/P'(\rho)$ with the principal branch, a linear form in logarithms of algebraic numbers with algebraic coefficients. Because $q\ge0$, we have $M\ge1$, so the form does not vanish, and Baker's theorem makes it transcendental. ∎

When P has repeated roots, $M=A+L$ with A rational, and M is transcendental exactly when $L\neq0$. We certified $L\neq0$ for every such rule with $k\le9$, with three separate computations for k ≤ 6, two for k = 7 and one for k = 8 and 9. Consequences:

- For blocks up to 5 values, the 2,210 non-trivial profile classes with finite mean give 2,208 distinct values, and all are transcendental. The only algebraic mean is the trivial value 1.
- For blocks of 6 values, the 132,887 non-trivial finite profile classes all give transcendental means.
- For k ≥ 10, the general case with repeated roots remains open in this project. From k = 8 the logarithmic part L can be negative.

## An infinite family

Continue only when the first value of the block is below the reference and the other $k-1$ are above it. Then $q_k(u)=u(1-u)^{k-1}$ and

$$T_k=\int_0^1\frac{du}{1-u(1-u)^{k-1}}=\sum_{m\ge0}\frac{1}{(km+1)\binom{km}{m}}.$$

- For every $k\ge2$, the polynomial $1-q_k$ has only simple roots, so $T_k$ is transcendental. Indeed, the derivative of $q_k$ is $(1-u)^{k-2}(1-ku)$. At the only interior critical point $1/k$, the maximum $(k-1)^{k-1}/k^k$ is below one. At the endpoint 1 the polynomial $1-q_k$ equals one.
- $T_k$ strictly decreases to 1, so the values are all different.
- $T_k-1=k^{-2}-\tfrac34k^{-3}+O(k^{-4})$.
- $T_2=2\pi/(3\sqrt3)$ is a known series ([OEIS A248897](https://oeis.org/A248897)). We did not find the general series in the literature, but that does not establish novelty.
- The family came from the research brief, not from a blind discovery.

A separately briefed agent proposed its own mechanisms, and most of them are classical:

- e from the first descent;
- $\sec1+\tan1$ from alternating runs;
- 1/e from the best-choice problem;
- $I_0(2)+I_1(2)$ from a two-step memory rule.

Its periodic-pattern family gives a transcendental value for every period, by the Lindemann–Weierstrass theorem.

## What digits show

For C, r, π, e, √2, two catalogue values and a pseudo-random stream, 10,000 digits in base 10 and 10,000 bits showed nothing unusual. We tested digit and block frequencies, longest runs and autocorrelations, and calibrated against 10,000 random streams with Holm correction. Liouville's number failed in base 10 and passed in base 2, and 1/7 failed everywhere. A test battery that passes a pseudo-random stream cannot tell normal numbers from non-normal ones. **No finite prefix decides normality, randomness or transcendence.**

## Speculation

Constants such as π and e here arise from stopping rules: the observer restarts, compares and stops. In [the first-descent experiment](02-e-at-the-first-descent.md), changing which comparisons are retained changes the mean. Finite frequencies are always rational, and transcendence lives only in the limit.

The larger repeated-root enumerations, digit tests and search simulations are reported results. The compact public scripts cover the catalogue up to five and the analytic examples. We used separate contexts of one AI model. Independent replication is still needed.

[Next · Forecast design](08-which-measurement-would-separate-the-models.md)

[Research index](README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
