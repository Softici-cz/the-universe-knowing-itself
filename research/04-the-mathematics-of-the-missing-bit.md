# The Mathematics of the Missing Bit

*The Universe Knowing Itself · Research note 04 · 14 December 2026*

[Two rules](03-two-universes-identical-observations.md) produce identical distributions of waiting times. The laboratory has now found its raw observations. The archivist offers to recover one yes-or-no answer for each trial, alongside the length already recorded.

**Ask whether exactly three of the first four values were below the reference.**

Call the answer $Z$. The notebook already tells us whether the trial continued beyond the first block, because that is precisely the event $K>1$. The informative event is the conjunction of these two facts.

## Why this question works

Recall that a 1 means below the reference. Rule A continues on 1100, 1110 or 1101. Rule B continues on 1100, 1010, 1001 or 0110. Only rule A can continue with three ones. Two patterns qualify.

There are $5!=120$ equally likely relative orders of the reference and the first four observations. Each particular three-ones pattern admits $3!\cdot 1!=6$ orders. The two qualifying patterns account for 12 of the 120.

| First block | A, continued | A, stopped | B, continued | B, stopped |
| --- | ---: | ---: | ---: | ---: |
| Exactly three below | **12** | 12 | **0** | 24 |
| Any other count | 4 | 92 | 16 | 80 |
| Total | 16 | 104 | 16 | 104 |

Both rules return “yes” 24 times out of 120. Both continue 16 times. Neither observation alone identifies the rule. **The difference is in which answers occur together.** If the archive separates the two columns and loses their pairing, this particular test is lost too.

## A prediction before another trial

Consider a fixed rule, independent trials, fresh references and error-free recording. Choose A if at least one trial both continues and has exactly three values below the reference. Otherwise choose B after $n$ trials.

Under A, the chance of missing the event in one trial is $9/10$. Under B it can never occur. With equal prior probabilities, this simple decision rule has accuracy

$$
\Pr(\text{correct})=\tfrac12[1-(9/10)^n]+\tfrac12=1-\tfrac12(9/10)^n.
$$

| Trials | Correct given A | Correct given B | Mean with equal priors |
| ---: | ---: | ---: | ---: |
| 1 | 10.00% | 100% | 55.00% |
| 10 | 65.13% | 100% | 82.57% |
| 29 | 95.29% | 100% | **97.64%** |

These are probabilities derived from the model. We have not run a prospective blind comparison of investigators. The decision rule is easy to audit and need not be optimal. A “no” after 29 trials leaves some chance of missing A. One bit is recorded **per trial**, with the original waiting time retained.

## What one bit cannot tell us

The result depends on the specified orientation. Flip every comparison in rule A and its informative three-ones patterns become one-ones patterns. A recording error could also produce an apparently impossible event under B. Either change would invalidate the table above.

A more general archive would keep $J$, the number of values below the reference in the first block of size $k$. Let $a_j$ count the permitted patterns with $j$ ones. The reference has a uniformly distributed rank among the $k+1$ values. Conditional on $J=j$, every placement of those ones is equally likely. Consequently,

$$
\Pr(K>1,J=j)=\frac{a_j}{(k+1)\binom{k}{j}}.
$$

Knowing this joint distribution exactly determines every $a_j$ and thus the continuation polynomial. Finite data give estimates. Even perfect counts do not identify which particular patterns were accepted within each group. To answer that question we would need to record the pattern itself.

## Which kind of progress was this?

If the laboratory preserved the reference, the first block and the length for each trial, the archivist needs only a new calculation. If the laboratory kept only lengths, future trials must preserve something extra. The mathematics is identical in both situations. The contents of the archive determine whether we need another experiment.

The two rules came from the round-four search. We chose the extra bit **after** examining the pair. A more demanding test would give new investigators unfamiliar rules, a limited recording budget and no example of a successful question.

[Run the exact enumeration](../experiments/missing_bit.py) · [Expected output](../experiments/missing-bit-output.txt) · [Next · Does Humanity Already Have Enough Data?](05-does-humanity-already-have-enough-data.md)

[Research index](README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
