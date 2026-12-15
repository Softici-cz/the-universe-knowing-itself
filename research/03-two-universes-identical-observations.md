# Two Universes, Identical Observations

*The Universe Knowing Itself · Research note 03 · 14 December 2026*

Imagine finding a laboratory notebook with a billion entries. Every entry is a whole number, the length of one experiment. The laboratory used one of two rules, but the page describing which rule it used has been lost.

One rule accepts three patterns. The other accepts four. **Could a sufficiently clever reader reconstruct the missing page from the lengths alone?**

For the two rules below, even an unlimited supply of independent lengths cannot help. This is a statement about what the notebook preserves. The observers who ran the experiments saw more than they wrote down.

## What the observers did

Each trial starts with a new reference value $X$. Read four fresh values at a time. Write a 1 for a value below $X$ and a 0 for one above. Each block gives a four-character pattern. If it is on the chosen list, continue with another block and keep the same reference. Otherwise stop. Enter the number $K$ of blocks read, including the final one, in the notebook.

All values, including the reference, are independent draws from one continuous distribution. Ties have probability zero. The same rule is used for every trial.

| Rule | Patterns that allow a further block | Example with reference 7 and block (2, 4, 6, 9) |
| --- | --- | --- |
| A | 1100, 1110, 1101 | 1110 permits another block |
| B | 1100, 1010, 1001, 0110 | 1110 ends the trial |

On the very same input the two rules can disagree. How can their records still look identical?

## Where the apparent paradox comes from

Let $u$ be the percentile of the reference. Given this percentile, each new value falls below it with probability $u$. A particular pattern with $j$ ones has probability $u^j(1-u)^{4-j}$. The pattern probabilities differ because all four comparisons share the same reference.

Adding the probabilities of the permitted patterns gives

$$
q_A(u)=u^2(1-u)^2+2u^3(1-u)=u^2-u^4,
$$

$$
q_B(u)=4u^2(1-u)^2.
$$

If we could set the reference at the median, the two continuation probabilities would be $3/16$ and $1/4$. The notebook instead mixes trials with different, unrecorded reference percentiles. This distinction is crucial.

## A proof for every possible waiting time

The reference percentile is uniform on the unit interval. Once it is fixed, blocks are independent. Reading more than $m$ blocks requires $m$ consecutive decisions to continue, so for integers $m\geq0$,

$$
\Pr(K>m)=\int_0^1 q(u)^m\ \mathrm{d}u.
$$

The beta integral $B(a,b)=\int_0^1 t^{a-1}(1-t)^{b-1}\ \mathrm{d}t$ lets us compare the two rules. For A, substitute $t=u^2$. For B, integrate the product of powers directly.

$$
\Pr_A(K>m)=\tfrac12 B(m+\tfrac12,m+1),
\qquad
\Pr_B(K>m)=4^m B(2m+1,2m+1).
$$

Using $B(a,b)=\Gamma(a)\Gamma(b)/\Gamma(a+b)$ and $\Gamma(n+1/2)=(2n)!\sqrt{\pi}/(4^n n!)$ reduces both sides to

$$
\boxed{\Pr_A(K>m)=\Pr_B(K>m)=\frac{4^m((2m)!)^2}{(4m+1)!}}.
$$

| Event | Rule A | Rule B |
| --- | ---: | ---: |
| At least two blocks | 2/15 | 2/15 |
| At least three blocks | 8/315 | 8/315 |
| At least four blocks | 16/3003 | 16/3003 |

Subtracting successive tail probabilities gives the probability of each individual length. The entire distribution agrees. Both rules have the same [Mean Waiting Constant τ](constants/C.md), about 1.165571 blocks. We write $\tau=C$ and keep the original $C$ in the derivation below.

Every sequence of independent notebook entries therefore has the same likelihood under A and B. With equal prior probabilities, any decision based only on the lengths succeeds **50% of the time on average**. With unequal priors the lengths leave the original odds unchanged.

## A near match with the equation tan x = 2x

The researcher who started this project noticed that the shared mean is remarkably close to the first positive solution of $\tan x=2x$ in radians. How close, and could the two values be equal?

Start with rule B and put $v=u(1-u)$. Since $0\leq 4v^2\leq1/4$, we can sum the geometric series for the mean at each reference percentile. Splitting the denominator gives

$$
C=\mathbb E[K]=\int_0^1\frac{du}{1-4v^2}
=\frac12\int_0^1\left(\frac{1}{1-2v}+\frac{1}{1+2v}\right)du.
$$

Substitution of $t=2u-1$ reduces this to two elementary integrals. The first is familiar from [the experiment with pairs](01-pi-without-circles.md).

$$
C=\int_0^1\frac{dt}{1+t^2}+\int_0^1\frac{dt}{3-t^2}
=\frac{\pi}{4}+\frac{\log(2+\sqrt 3)}{2\sqrt 3}.
$$

| Quantity | Approximate value |
| --- | ---: |
| Shared mean $C$ | 1.165571161547921 |
| First positive root $r$ | 1.165561185207211 |
| Gap $C-r$ | 0.000009976340710 |

The relative difference is **8.55926 parts per million** using $r$ as the denominator. The function $f(x)=\tan x-2x$ has derivative $\tan^2 x-1$. It falls from zero to a negative minimum at $\pi/4$, then rises to infinity before the first pole. The root in $(1,1.3)$ is therefore the first positive one.

**A check independent of floating-point rounding.** Sum the exact tail probabilities from $m=0$ through 44. The remainder is at most $(4/3)4^{-45}$. For the root, bisect the interval using rational upper and lower bounds on $\sin x-2x\cos x$ from alternating Taylor sums. The [verification script](../experiments/missing_bit.py) certifies

$$
0.000009976340710176 < C-r < 0.000009976340710177.
$$

There is a useful way to picture the comparison. The root is the first positive maximum of $\sin^2(x)/x$ because its derivative on $(0,\pi/2)$ has the sign of $2x-\tan x$. The waiting-time mean lies just to its right. We noticed this comparison after inspecting the numbers. The bounds rule out equality. We have no derivation explaining the small gap or a preselected comparison that would give it statistical significance.

## How we found this pair

In round four we grouped rules by the number of permitted patterns with each possible count of ones. Reflecting every comparison preserves the distribution of lengths. Extending a shorter block by ignoring the last observation also preserves the continuation probability. These operations let us represent rules for blocks of two through five values using counts for blocks of five.

The enumeration gave 8,778 classes up to reflection. Of these, 2,211 had a finite mean. The stored means separated into 2,209 numerical values at 40 decimal places. Numerical agreement alone would be insufficient. For the pair above, labelled G0048 and G0069 in the study, we have an identity for every length. A second pair multiplies both continuation polynomials by two, preserving the moment equality.

The distinction also matters for constants. A rule for pairs that continues only when the first value is below the reference and the second is above gives a mean of $2\pi/(3\sqrt3)$ pairs, a [known number](https://oeis.org/A248897). In [note 01](01-pi-without-circles.md) we accepted both orientations and counted individual values. That convention gives π. We have established no claim of historical priority for these identities.

## What should the notebook have kept?

A reader could buy a larger computer or ask for another billion lengths. The proof tells us why neither changes the odds. But the laboratory may still have the original observations. How little would we need to retrieve?

[Continue to note 04 · The Mathematics of the Missing Bit](04-the-mathematics-of-the-missing-bit.md)

**Verification.** Run [missing_bit.py](../experiments/missing_bit.py) for exact checks of the first 45 tail probabilities, the class counts and the first-block enumeration. The proof above covers all $m$. See also [NIST DLMF §5.12](https://dlmf.nist.gov/5.12) for the beta integral and [§5.4](https://dlmf.nist.gov/5.4) for half-integer gamma values.

[Research index](README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
