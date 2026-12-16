# Predicting a normal decimal

Read [research note 25](../../research/25-when-randomness-depends-on-the-observer.md) or save [the bilingual demo](observer.html) and open it offline. Use the same input length on all three sections. Each score compares a single forecast with the next 1,000 digits, with no updates inside that forecast.

## Reproduce the results

Run from the repository root. The programs use only the standard libraries of Python and Node.js. We used Python 3.12.16 and Node.js 24.24.0.

~~~sh
cd experiments/normal-digits
python3 -B test_note25.py -v
node check-demo.cjs
python3 -B digits.py 1000000000000 32
~~~

[The tests](test_note25.py) run [the experiment](experiment.py), compare every field with [reference.json](reference.json) and verify small cases independently. Run `python3 -B experiment.py` to print the complete JSON. No data downloads are needed. The slowest check fits fractions repeatedly on the less successful short window. The [Node test](check-demo.cjs) checks the in-page arithmetic, languages and controls with a simulated document. Visual layout is outside its scope.

To try a block of your own, run this from the same directory. The input must be a digit string so that leading zeros survive.

~~~python
from predictor import fit, forecast
from monitor import required

seed = "1231331949984912252896268726"
print(fit(seed))                # 4092076920198/33232930569601
print(forecast(seed, 24))       # 171073008134721900640547
print(required(2))              # 15 check digits for the trial budget below
~~~

## Rechecking issue 7

Two calculations must agree at all one million places. [digits.py](digits.py) computes modular remainders for each segment. The second method sums the first four terms as exact fractions, factors out the decimal shift and runs single-digit integer division. Decimal only formats an integer. The omitted tail is below $10^{-1000000}/7^{16}$, the minimum distance of the partial sum to a strictly larger million-place grid point.

The first 100 digits, grouped in fifties, and the SHA-256 of the entire ASCII digit string without a decimal point or newline are

~~~text
14286130778842149104539775093710953769262807163681
79925031236984589754269054560599750106601375188096
c34cc714f7efb1ac574232306a62acfa3ea1f60bf6eeaf3afd41ffc7207e873a
~~~

For comparison, start with the word 2357, repeat the current word as many times as it has digits and append 7532 at each step. The result defines $\Lambda_{2357}$. Count every overlapping window, keeping leading zeros. Coverage is the one-based end of the last new block.

| Length | Distinct in $\Lambda_{2357}$ | Distinct in $X$ | Coverage in $X$ |
| ---: | ---: | ---: | ---: |
| 1 | 4 | 10 | 21 |
| 2 | 10 | 100 | 376 |
| 3 | 12 | 1,000 | 6,466 |
| 4 | 14 | 10,000 | 113,065 |
| 5 | 16 | 99,994 | Beyond the sample |

The first 100 places contain 97 distinct four-digit windows in $X$ and 11 in the comparison. The last new four-digit word is 9001. The six absent five-digit words are `03872`, `21152`, `28022`, `36650`, `40772` and `98639`. The finite checks support reproducibility. The proof of normality is in the note.

## Six uses and their limits

### 1. Learning and change detection

The [predictor](predictor.py) sees decimal symbols. The frozen experiment passes only the last 28 training digits to a rational fit. Its competing table counts successors of each triple over positions 1 through 20,028, choosing the smallest digit on a tie, then freezes. Both are evaluated on positions 20,029 through 1,020,028. The table receives the true previous triple. A separate control permutes the target with Python's `Random(37).shuffle` and scores the unchanged rational prediction. This is a designed example with a known construction. It offers no ranking of general learning systems.

The online version gets the clock and a suffix, then observes the true digit after guessing. It can reuse a shifted fraction only after checking that it is strictly inside the next interval and still within the cap. The test compares this shortcut with fresh fits. For each boundary below the observer reads 100 preceding digits, then scores the first 1,100 places from the boundary. All positions are one-based.

| New term starts | First error | Last error in window | Errors |
| ---: | ---: | ---: | ---: |
| 19,683 | 19,696 | 19,711 | 12 |
| 43,046,721 | 43,046,741 | 43,046,766 | 25 |
| 847,288,609,443 | 847,288,609,473 | 847,288,609,509 | 32 |

The frozen model's first miss is certified by the segment proof up to the second boundary, followed by direct comparison of 50 digits there. No need to traverse 43 million positions.

### 2. Information in the choice of base

The empirical single-symbol entropy $H_0=-\sum_i p_i\log_2 p_i$ is 3.321924344 bits for the first million decimals and 0.127729238 bits for the first million base-70 symbols. These are different alphabets with maxima $\log_2 10$ and $\log_2 70$. Neither marginal entropy measures predictability given the past.

In fact, $X$ is **not simply normal in base 70**. For large $j$, the denominator $Q_j=7^{(j+1)^2}10^{a_j-1}$ divides $70^{a_j-1}$. Let $L_j=\lfloor (a_{j+1}-1)/2\rfloor$. The remaining tail is below $10^{-2L_j}<70^{-L_j}$. Thus positions $a_j$ through $L_j$ are zero in base 70. Since $a_j/L_j\to0$, the upper limiting zero proportion is one. For the finite check, convert the exact integer $70^{19682}S_3$ to base 70 and append zeros up to one million places. This gives 991,100 zeros. The arithmetic uses fresh digits of the real number in each base. Re-encoding a rounded million-place decimal would lose information.

### 3. Lossless compression

The shared decoder uses $6d(t)$ and guesses zero until the window is available. A 12-byte big-endian header contains the four ASCII bytes `PD01`, the length $N$ and the number of misses $E$ as unsigned 32-bit integers. Each correction stores $16(t-1)+x_t$, with a four-bit true digit and a zero-based position. For $1\le N<2^{32}$ the byte count is

$$
12+E\left\lceil\frac{\lceil\log_2 N\rceil+4}{8}\right\rceil.
$$

Decoding requires only the byte string and the shared prediction rule. For one million places, 34 corrections take 114 bytes including the header. Packing two raw digits per byte would use 500,000 bytes for the digits. The correction code expands that payload at 166,663 or more misses. Its striking size here depends on the source structure. A receiver who already knows the defining series can regenerate the entire prefix from its length alone.

### 4. Testing a source for predictable structure

#### How many check digits

Partition a million symbols into $M=20{,}000$ consecutive trials of 50. Fit the first 28 places, forecast the next $w$ without feedback, and flag a match with at most $h$ wrong digits. Ignore the rest. Under an independent uniform decimal source, conditional on the past, exactly $\sum_{i=0}^h \binom{w}{i}9^i$ possible continuations qualify. The union bound gives

$$
\Pr(\text{at least one flag})\le M10^{-w}\sum_{i=0}^h \binom{w}{i}9^i.
$$

For a selected tolerance, choose the smallest $w$ making this at most $10^{-6}$. The bound requires a forecast fixed before reading each target. Include extra attempts if searching over models or alignments. Even the sum of the three bounds below is below $10^{-6}$ for the specified tests.

| Tolerated misses $h$ | Check digits $w$ | Bound for any flag | Clean $X$ | 1% substitutions | Seeded control |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | 0.00000020000 | 19,999 | 13,524 | 0 |
| 1 | 13 | 0.00000023600 | 19,999 | 15,050 | 0 |
| 2 | 15 | 0.00000017282 | 19,999 | 15,151 | 0 |

[monitor.py](monitor.py) independently replaces each digit, including training digits, with probability $p=0.01$ by a uniformly chosen different digit (seed 107). For a cleanly predictable window, an intact seed and at most $h$ target substitutions suffice. This gives the lower bound

$$
(1-p)^{28}\sum_{i=0}^h \binom{w}{i}p^i(1-p)^{w-i}
$$

on detection probability, about 75.44% for $h=2$. The seeded control uses Python's `Random(20261216).randrange(10)`. All three rows reuse the same streams. They are illustrative simulations. Passing this one check cannot establish randomness.

### 5. Numerical access

For the first place $s$ of a requested block, compute the remainder in the note by modular exponentiation. Restart when the block reaches a boundary. The first 32 digits beginning at $10^{12}$ are `83273383523274270012342382476544`. At $10^{100}$ they are `76415368849963291184946257120130`. A separate test adds the fractional residues for individual terms with their own denominators. These make compact reference cases for testing decimal indexing and exact arithmetic.

### 6. Which bit should an observer keep?

Compare $u_t=\{tX\}$ with $v_t=\{t/7\}$ starting at $t=0$. Record the sector $\lfloor7u_t\rfloor$ of a unit circle. Since $7X=1+1/34300+\epsilon$ with $0<\epsilon<10^{-86}$, both worlds give $t\bmod 7$ through $t=34299$. The first different sector occurs at **34,300**. Record one more bit, $\lfloor14u_t\rfloor\bmod 2$, indicating the upper half of the sector. It first differs at **17,150**. Each of the seven coarse sectors has occurred exactly 2,450 times before then. The experiment checks the bins at both rational bounds $S_2$ and $S_2+10^{-120}$ through step 34,300. This is an exact quantization example with known phase and no measurement error.

## How far the argument travels

The decimal series covered by [Bugeaud's Theorem 5.2](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=121) have the form $\sum_{i\ge1}10^{-m_i}/c^{n_i}$, with the hypotheses there. The same proof works after shifting the decimal point one place. In the unshifted version a segment starts at $m_i+1$. The residual denominator divides $c^{n_i}$. Successive terms fall by a factor of at least $10c$, so the no-carry argument applies.

Condition (5.1) makes $(m_i-m_{i-1})/c^{\gamma n_i}$ eventually bounded below by a positive constant, with $\gamma>1/2$. Consequently $c^{n_i}=O(m_i^{1/\gamma})<m_i^2$ eventually. Also $n_i\ge i$, giving only $O(\log N)$ starts up to $N$. The **same** observer with $4d(t)$ and cap $10^{2d(t)}$ therefore makes $O((\log N)^2)$ mistakes on every such fixed series. The hidden constants and initial delay depend on the series. These are sufficient bounds. We have no minimal memory theorem for general predictors.

For a comparison, use $Y=10\sum_{i\ge1}10^{-7^{i^2}}/7^{i^2}$, a specialization of Bailey and Crandall's published family. Its active denominator equals its segment start, so the smaller cap already works. The first million digits occupy quite different regimes in $X$ and $Y$.

## Priority check

Search date 16 December 2026. We checked indexed web and scholarly results for the 24-digit prefix `142861307788421491045397`, decimal shifts including $X/10$, comma-separated digits, both indexings of the powers, and combinations of Stoneham, Korobov, Liouville, prediction, logarithmic memory, finite-state compression and rational reconstruction. The [direct OEIS query](https://oeis.org/search?q=1%2C4%2C2%2C8%2C6%2C1%2C3%2C0%2C7%2C7%2C8%2C8%2C4%2C2%2C1%2C4%2C9%2C1%2C0%2C4%2C5%2C3%2C9%2C7) could not be independently retrieved. Formula indexing is incomplete and names vary.

- [Bailey and Crandall, *Random Generators and Normal Numbers*](https://doi.org/10.1080/10586458.2002.10504704), [author version, Theorem 4.8 and Corollary 4.9(v)](https://www.davidhbailey.com/dhbpapers/bcnormal.pdf#page=15), already give the governing family, a close example with square exponents and isolated-digit methods for related numbers. Bugeaud explicitly attributes his Theorem 5.2 to them.
- [Bugeaud (2002)](https://doi.org/10.1016/S1631-073X%2802%2902456-1) proved existence of normal Liouville numbers. [Becher, Heiber and Slaman](https://math.berkeley.edu/~slaman/papers/liouville.pdf) constructed a computable absolutely normal one. Our base-70 result rules out absolute normality here.
- [Bienvenu, Gimbert and Pulari](https://doi.org/10.4230/LIPIcs.FSTTCS.2025.16) discuss the classical finite-state characterizations. [Carton and Perifel](https://lmcs.episciences.org/14048/pdf) explicitly compress a normal sequence using a pushdown machine. Their machine model differs from our clock and arithmetic observer.
- [Kano (1993)](https://ir.library.osaka-u.ac.jp/repo/ouka/all/10356/ojm30_04_15.pdf#page=4) and [Bailey and Borwein](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf) give precedents for changing normality by changing the base. Kano's displayed growth condition $7^{i^2}=O(3^{(i-1)^2})$ after substitution would fail here. We used a separate elementary argument for base 70.

We found no earlier explicit match for this precise shifted series or the exact suffix rule and error bound in these searches. Their combination is a reproducible case study. The qualitative separation already follows from older constructions, and the denominator spacing and probability bounds are elementary. Historical priority is unresolved.

[Note 25](../../research/25-when-randomness-depends-on-the-observer.md) · [Experiment index](../README.md) · [CC BY-SA 4.0](../../LICENSE)
