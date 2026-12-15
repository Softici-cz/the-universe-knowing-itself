# Two branching worlds, one view from inside

*The Universe Knowing Itself · Research note 23 · Round 12 · 15 December 2026*

Two families obey different rules for producing further worlds. A reader can inspect any one lineage, then decide which other lineage to inspect. Every such transcript has the same distribution in both families. Yet in one family eventual extinction has probability $1/3$. In the other, there is always a next generation.

This deliberately constructed example connects the missing joint information of the earlier experiments to the question of an unbounded line of descendants. It uses classical [Galton–Watson theory](https://galton.uchicago.edu/~lalley/Courses/312/Branching.pdf) and parity. It makes no claim to a new branching theorem or evidence for simulated universes.

## The rules

Start with one active root. Each potential parent has three ordered slots for children. An active parent draws uniformly from its row. Parents draw independently under the same regime. The descendants of an empty slot are all empty. A 1 means a child is active.

| Regime | Possible triples, each with probability 1/4 | Number of children |
| --- | --- | --- |
| Even | 000, 011, 101, 110 | 0 or 2 |
| Odd | 111, 100, 010, 001 | 3 or 1 |

A reader may follow a specified address such as left, middle, left. The reader learns the activity along that address. They have no count of siblings and no list of surviving nodes from which to pick addresses. The root is fixed in advance. Sampling an inhabitant from a surviving generation changes the problem.

## Proposition 1. Two paths cannot distinguish these rules

Project either row onto any two positions. Each of the four possible pairs occurs once. The union of two paths uses at most two entries from each visited triple. The visited triples at different nodes are independent before masking inactive subtrees. Thus every such joint observation has the same distribution in both regimes. For path lengths $m,n$ sharing an initial segment of length $r$, the probability both endpoints are active is $2^{-(m+n-r)}$.

Even choosing the second address from the first record cannot help. Condition on the first observation and on the reader's random seed. The next address is then fixed, and the conditional law follows by division of equal joint probabilities on the possible histories. A third sibling observation can already distinguish the regimes at the root.

At any fixed branching factor $b\ge3$, uniform strings subject to one parity constraint likewise have identical projections onto any $b-1$ coordinates. For $b=3$ we obtain the especially simple probabilities below.

## Proposition 2. Survival differs despite matching moments

Let $Z_d$ count active nodes at depth $d$. Both offspring laws have mean $3/2$ and variance $3/4$. Conditioning on $Z_d$ gives

$$
\mathbb E Z_d=(3/2)^d,\qquad
\operatorname{Var} Z_d=(3/2)^d\big[(3/2)^d-1\big].
$$

Write $q_d=\Pr(Z_d=0)$ with $q_0=0$. Each child subtree is independent of the others conditional on the parental triple. The even recursion is $q_{d+1}=(1+3q_d^2)/4$. The sequence increases and stays below $1/3$. Its limit must solve $3q^2-4q+1=0$, so it is $1/3$. The odd recursion is $(3q_d+q_d^3)/4$, and it stays at zero. These limits describe eventual extinction because empty generations are absorbing. The other fixed point 1 of the even recursion is not reached by iterating from zero.

A census of the entire generation gives one decisive bit. In the even regime every $Z_d$ for $d\ge1$ is even. In the odd regime the parity of $Z_{d+1}$ equals the parity of $Z_d$, starting with 1. This one-bit report can be costly to collect. It is not assumed to be available to anyone inside a single world.

## Numerical audit

With 100,000 histories of each kind, at depth 12 the even law produced 33,284 extinct histories, compared with a prediction of 33,330.14. The discrepancy is approximately −0.31 sampling standard errors. The odd law produced none. The predicted mean in either regime is 129.746. The observed means were 129.547 and 130.182. Depths within each run are correlated. No infinite tree was simulated.

[tree.py](../experiments/round-12/tree/tree.py) enumerates all $4^4$ assignments to the first two levels per regime, including immaterial draws under inactive nodes. All nine singleton and 36 pair distributions match. The even family has an empty second generation in 76/256 assignments. [frontiers.csv](../experiments/round-12/tree/frontiers.csv) lists all 512 possible occupancy strings and both multiplicities. For larger depths the number of active children conditional on $z$ active parents is distributed as $2\operatorname{Bin}(z,3/4)$ or $z+2\operatorname{Bin}(z,1/4)$, respectively. Using these counts is exact for the simulated observable.

## Where the error occurs matters

Suppose every one of $3^d$ final slots, including the empty ones, is flipped independently with probability $\epsilon$. The parity rule is correct if an even number of flips occurred. The mean sign of a flip is $1-2\epsilon$, and signs multiply. Thus

$$
\Pr(\text{correct parity})=\frac{1+(1-2\epsilon)^{3^d}}{2}.
$$

With $\epsilon=0.001$, this gives 61.618% at depth 6 and 50.000099% at depth 8. A single bit computed before the errors and flipped with the same probability instead scores 99.9%. This difference depends on where noise enters the pipeline. Comparing the two devices does not hold their implementation costs equal.

**Countercheck.** The whole noisy record can still be useful when parity is nearly useless. An exploratory rule at depth 8 says even if at most eight occupied slots are observed. Its balanced accuracy is 58.208645%. The threshold came from inspecting 6 through 12. This is an exact model calculation for that rule, without a claim of optimality. [independent.py](../experiments/round-12/tree/independent.py) computes generating polynomials independently of the count simulator. For an empty subtree use $A$, and for an active even or odd subtree use $B,C$. Each is a generating function for the observed number of ones. At a single slot $A=1-\epsilon+\epsilon z$ and $B=C=\epsilon+(1-\epsilon)z$. One level of composition gives

$$
A'=A^3,\quad B'=(A^3+3AB^2)/4,\quad C'=(C^3+3A^2C)/4.
$$

Truncation above degree eight is exact for all lower coefficients. The script uses integers with a common denominator and checks noiseless parity and moments through depth four.

## Limits of the analogy

Every active parent draws a triple under the same fixed rule. No civilization chooses to run a simulation, no hidden agent acquires abilities, and there is no budget coupling distant nodes. Adding one indivisible unit of simultaneous cost per active node and a fixed global budget limits the size of every live generation. Reusing the same resources over time is a different assumption. Infinite depth is a mathematical limit. It does not imply infinite physical resources, a loop in time or a parent outside our universe.

See the [design](../experiments/round-12/tree/design.md) and [full output](../experiments/round-12/tree/tree.csv). Run `python3 -B tree.py` and `python3 -B independent.py` with Python 3.12 and NumPy 2.3.5. The decimal columns headed `exact` evaluate model formulas at floating-point precision. Run the commands in [the tree directory](../experiments/round-12/tree). The checks use no downloaded data.

## A follow-up about choosing questions

With five noiseless probes of the second generation, the best fixed choice scores 78.125%. Choosing later probes in response to earlier answers raises this to 87.5%. The [proof and complete table](../experiments/round-12/tree/panels.md) include a strategy that works by hand and the exact worst-case cost of certainty. Run `python3 -B panels.py` after `tree.py`. [Download Nine Places to try it offline](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/round-12/tree/branches.html).

A [second exploratory analysis](../experiments/round-12/tree/verify-hint.md) asks what an investigator can verify without trusting the sender of a hint. Run `python3 -B verify-hint.py` after `tree.py`.

[Previous · Questions over time](22-questions-over-time.md) · [Next · Learning from descendants](24-learning-from-descendants.md) · [Research index](README.md) · [CC BY-SA 4.0](../LICENSE)
