# When Randomness Depends on the Observer

*The Universe Knowing Itself · Research note 25 · 16 December 2026*

Two observers see the same decimal digits, one at a time. Each must guess the next digit before seeing it. The first uses a fixed rule on the last million digits. The second keeps a much shorter history at first, but lets it grow with the number of readings. **On the number below, the first observer's long-run accuracy is 10%. The second can approach 100%.**

The difference is what each observer can use. Both the sequence and the prediction rules are deterministic. [Try the offline experiment](../experiments/normal-digits/observer.html) in English or Czech. Keep the forecast targets fixed and move the history length through 16, 28 and 44 digits.

## A million correct predictions

We use the working name $X_{3,7}$ from [issue 7](https://github.com/Softici-cz/the-universe-knowing-itself/issues/7). Write $a_j=3^{j^2}$ and $q_j=7^{(j+1)^2}$. Then

$$
X=X_{3,7}=\sum_{j\ge0}\frac{10^{1-a_j}}{q_j}
=\frac17+\frac{1}{7^4\cdot10^2}+\frac{1}{7^9\cdot10^{80}}+\cdots.
$$

Number positions from one after the decimal point. Take positions 20,001 through 20,028. The input is **1231331949984912252896268726**. Among fractions with denominator at most $10^{14}$, pick the one nearest the middle of the decimal interval specified by those digits. This gives

$$
\frac{4092076920198}{33232930569601}.
$$

Continue the division. All **1,000,000** digits at positions 20,029 through 1,020,028 match. Shuffling that target once, preserving its digit counts, gave 99,918 matches with the same forecast. A table trained on the first 20,028 digits to predict the most frequent successor of each triple scored 99,776 on the original target, even with access to the true previous three digits at each step.

We chose the method with the series in view. The frozen fit itself receives just the 28 digits. Its first mistake is at **43,046,741**, where it gives 5 and the actual digit is 6. The next summand starts at 43,046,721. Its first visible effect comes twenty places later.

## Why 28 digits work

Let $S_j$ be the sum through $j$. For $a_j\le t<a_{j+1}$, the fractional part of $10^t S_j$ lies on the grid of multiples of $1/q_j$. Successive summands decrease by more than a factor of two, so

$$
0<10^t(X-S_j)<\frac{2\cdot10^{t+1-a_{j+1}}}{q_{j+1}}
\le\frac{2}{q_{j+1}}<\frac1{q_j}.
$$

There is no carry across the next integer. Each segment $[a_j,a_{j+1})$ therefore reads exactly like a rational expansion. Starting at **any** place $s$ in the segment, the remainder just before that digit is

$$
r_s=\left(\sum_{i=0}^j \frac{q_j}{q_i}10^{s-a_i}\right)\bmod q_j.
$$

Divide $r_s$ by $q_j$ until the next boundary. Its denominator is exact because only the last term in the sum survives modulo 7. Modular powers also let us [read digits at distant addresses](../experiments/normal-digits/README.md#5-numerical-access) without generating the intervening stream.

Suppose the denominator is unknown but bounded by $B=10^d$. Two distinct fractions with denominators at most $B$ differ by at least $1/B^2$. A prefix of $2d$ digits specifies a half-open interval of precisely that width. Our fraction lies strictly inside because its reduced denominator is a power of 7. It is the unique nearest fraction to the midpoint. This gives a **sufficient input length of twice the denominator's digit count**, provided the input and forecast stay in one segment.

| First position to predict | Denominator | Known denominator | Only a decimal size bound |
| ---: | ---: | ---: | ---: |
| 1,001 | $7^9$ | 8 digits | 16 digits |
| 20,029 | $7^{16}$ | 14 digits | 28 digits |
| 50,000,001 | $7^{25}$ | 22 digits | 44 digits |

If $q$ is known, the interval only needs to separate multiples of $1/q$. For an input of $k$ digits with integer value $w$, recover $r=\lceil qw/10^k\rceil$ as soon as $10^k\ge q$. With only the bound $10^d$, the worst case really can need $2d$ places. The fractions $1/(10^d-1)$ and $1/(10^d-2)$ agree through place $2d-1$ and separate at the next digit.

## Fixed and growing memory

**Fixed.** Normality in base 10 means each particular block of length $k+1$ has limiting frequency $10^{-(k+1)}$. A fixed function of the previous $k$ digits is correct on exactly $10^k$ such blocks, giving accuracy $1/10$. The rule has no external clock. The same conclusion for deterministic finite-state predictors follows by selecting the positions where each digit is guessed and applying [Agafonov's theorem](https://doi.org/10.4230/LIPIcs.FSTTCS.2025.16) to each infinite selection.

**Growing.** Let $d(t)$ count the decimal places in the positive integer $t$. Before digit $t$, use the previous $k=6d(t)$ digits and cap the denominator at $10^{k/2}$. Refit at each step. Guess zero during startup. This observer stores a clock, a suffix and integers of $O(\log t)$ bits. No change times or values of $q_j$ enter its rule.

For $j\ge4$, $q_j\le a_j^3\le t^3<10^{k/2}$ because $7^{25}<3^{48}$ and $(1+1/j)^2$ decreases. In segment 2 the cap suffices from $t=100$ since $7^9<10^9$. In segment 3 it suffices from the start since $7^{16}<10^{15}$. After the first 99 digits, an error requires the history to cross a boundary. Through position $N$ there are at most $1+\lfloor\sqrt{\log_3 N}\rfloor$ segments, each costing at most $6d(N)$ initial guesses. Hence

$$
E(N)\le 99+6d(N)\bigl(1+\lfloor\sqrt{\log_3 N}\rfloor\bigr)
=O((\log N)^{3/2}).
$$

For a million digits this gives a conservative ceiling of 267 misses. As $N$ grows, accuracy $1-E(N)/N$ tends to one. The order of the limits matters, as in [note 22](22-questions-over-time.md). No single fixed history length gets this guarantee. The [same argument for a larger class](../experiments/normal-digits/README.md#how-far-the-argument-travels) even permits $4d(t)$ eventually. Its finite performance can be poor.

| First million digits, including startup | Errors with $4d(t)$ | Errors with $6d(t)$ | Lossless bytes with $6d(t)$ |
| --- | ---: | ---: | ---: |
| $X_{3,7}$ | 889,857 | 34 | 114 |
| Earlier construction $Y$ described below | 15 | 21 | 75 |

For most of the first million places of $X$, the shorter rule's denominator cap is at most $10^{12}$. It cannot recover $7^{16}$ there. Both rows were decoded and compared digit for digit. The byte counts include a 12-byte header and three bytes per correction, assuming a shared decoder. These are costs for two structured inputs. An arbitrary file can expand under this code.

## Is it really normal and transcendental?

**Normality.** Apply [Bugeaud, Theorem 5.2, p. 103](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=121) to $X/10$, with $b=10$, $c=7$, $m_i=3^{(i-1)^2}$ and $n_i=i^2$ for $i\ge1$. The bases are coprime. Both exponent sequences increase and the required gaps $n_{i+1}-n_i=2i+1$ are nondecreasing. For $\gamma=5/9$ set $A_i=(m_i-m_{i-1})/7^{\gamma i^2}$ for $i\ge2$. Then

$$
\frac{A_{i+1}}{A_i}
=\frac{3^{2i-1}}{7^{(5/9)(2i+1)}}\,
\frac{1-3^{1-2i}}{1-3^{3-2i}}.
$$

The second factor exceeds one. The first increases because $3^9>7^5$ and exceeds one from $i=63$, checked by raising to the ninth power. This proves condition (5.1). Shifting the decimal point one place preserves normality.

**Transcendence.** Put $Q_j=q_j10^{a_j-1}$. Since $Q_j$ divides $Q_{j+1}$, $S_j=P_j/Q_j$ for an integer $P_j$. The positive error is below $2/Q_{j+1}$ and $\log Q_{j+1}/\log Q_j\to\infty$. This beats $Q_j^{-k}$ for every fixed positive integer $k$ eventually. A rational $u/v$ strictly above $S_j$ would differ by at least $1/(vQ_j)$. Thus $X$ is irrational, Liouville and transcendental.

By [Chalebgwa and Morris, Theorems 2.3–2.5 and Remark 2.6](https://doi.org/10.1017/S000497272200140X), $X$ belongs to Mahler's class $U$, $e$ to $S$ and $\pi$ to $S\cup T$. Algebraically dependent numbers share a class. This proves algebraic independence over $\mathbb Q$ separately for $(X,e)$ and $(X,\pi)$. Joint independence of the triple remains outside the argument.

## What can we use it for?

One application is to calibrate a detector of predictable structure. A million decimal digits give nearly maximal single-digit entropy, **3.321924 bits** against a maximum of 3.321928. Yet allowing two misses in a 15-digit forecast detected structure in **15,151 of 20,000** windows after 1% simulated substitution noise. Under independent uniform digits, the probability of even one such hit across that many attempts is at most $1.7282\cdot10^{-7}$ for this fixed test. The [protocol and calculation](../experiments/normal-digits/README.md#how-many-check-digits) specify the assumptions.

The observer's representation matters too. In the first million places, the same real number has **99,910 zeros in base 10 and 991,100 in base 70**. In fact it fails even simple normality in base 70. [Six experiments](../experiments/normal-digits/README.md) cover learning, information, compression, tests of randomness, direct numerical access and the [one-bit observation problem](11-two-rides-one-bit.md).

## What was already known?

[Bailey and Crandall](https://doi.org/10.1080/10586458.2002.10504704) supplied the general normality theorem. Their [Corollary 4.9(v)](https://www.davidhbailey.com/dhbpapers/bcnormal.pdf#page=17) already gives the comparison number $Y=10\sum_{i\ge1}7^{-i^2}10^{-7^{i^2}}$ up to the factor of ten. It too is Liouville by the same denominator argument. Applying our observer to that earlier example shows why the qualitative separation alone cannot establish priority.

We offer the explicit recovery bounds, a reproducible prediction task and its failure cases. The [literature and search record](../experiments/normal-digits/README.md#priority-check) leaves priority for this exact series and observer open. Everything here concerns symbolic observations of specified mathematical systems. A claim about physical randomness would require independent measurements.

[Previous · Learning from descendants](24-learning-from-descendants.md) · [Code and checks](../experiments/normal-digits/README.md) · [Next · One bit and the arrow of time](26-arrow-of-time.md) · [Research index](README.md) · [CC BY-SA 4.0](../LICENSE)
