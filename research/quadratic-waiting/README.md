# Quadratic waiting time for a fixed finite-state test of a slowly switching binary chain

*The Universe Knowing Itself contributors · [Research Note 26](../26-arrow-of-time.md) · Preprint v1 · 18 December 2026*

[Read the paper (PDF)](quadratic-waiting.pdf) · [LaTeX](quadratic-waiting.tex) · [Source bundle (ZIP)](quadratic-waiting-source.zip) · [Python check](../../experiments/round-13/check_quadratic.py) · [Expected output](../../experiments/round-13/quadratic-waiting-output.txt)

A sensor keeps reporting the same sign. Does a run of a thousand plus signs carry a thousand pieces of evidence? In this model, a hidden refresh creates a new draw with probability $q$ at each step. Otherwise the sign repeats. The observer sees every sign and never sees the refresh flag.

## Result

Start in stationarity. The chance of a plus sign on a fresh draw is $p\in\{1/4,1/2,3/4\}$. The task is to stop and identify $p$ with error at most 5% in each class for every $0<q\le 1$. Count every observation, including repetitions. The correlation time is $\tau_c=-1/\log(1-q)\sim 1/q$ as $q\downarrow 0$.

| Resources | Sharp order of the mean number of observations |
| --- | --- |
| One fixed finite-state test for all $q$, with or without fresh randomness | $\Theta(\tau_c^2)$ |
| A fixed number of states and a sampling coin calibrated to $q$ | $\Theta(\tau_c)$ |
| An unbounded counter with $q$ unknown | $\Theta(\tau_c)$ |

In the first row the initial law and both sign-dependent update rules are fixed across all times, classes and refresh probabilities. There is no external clock. Each qualifying test has its own positive lower-bound constant. A single deterministic test matches the exponent for all three classes.

**Why the square appears.** A run takes order $1/q$ observations. For any fixed finite controller the probabilities of its states at the end of a run differ by at most order $q$ between adjacent classes with the same initial sign. Coupling these states shows why order $1/q$ runs are needed. The proof includes controllers that stop inside a run.

**How to attain the bound.** Pair consecutive runs. If exactly one run in a pair has length one, vote for the sign of the longer run. Otherwise skip the pair. After 64 votes, use the number of plus votes to decide. With $d=p(1-p)$ the mean waiting time including the final switch is

$$
\mathbb E_{p,q}\tau_{\mathrm{fixed}}=1+\frac{64}{q^2 d(1-2qd)}.
$$

An unbounded counter can compare both lengths even when they exceed one. It gets the same distribution of accepted votes and accepts more pairs.

**Physical scope.** This is a result about statistical inference. Reversing the sequence of signs preserves the law of this stationary two-state chain. A reversal that also flips the signs, as for signed displacements, exchanges $p$ and $1-p$. That distinction matters when interpreting a bias as evidence for a direction of time.

## Reproduce the calculation

From the repository root, run Python 3.8 or later with assertions enabled. Only the standard library is needed.

~~~sh
python3 -B experiments/round-13/check_quadratic.py
~~~

The script solves a 12-state system with exact fractions, consuming one sign per transition. For 25 values of $q$, three classes and two initial signs it checks the probability of a plus vote and the mean duration against the formulas. It also checks the binomial success probabilities and the counter calculation. The last line should read **Verified 150 starting conditions exactly.** The grid checks the construction. Section 1 of the paper proves the lower bound.

To rebuild the paper, unpack the [source bundle](quadratic-waiting-source.zip) into an empty directory. From that directory run the following commands with a LaTeX installation that includes Latin Modern.

~~~sh
pdflatex -no-shell-escape -halt-on-error quadratic-waiting.tex
pdflatex -no-shell-escape -halt-on-error quadratic-waiting.tex
python3 -B check_quadratic.py
~~~

## Citation and status

> The Universe Knowing Itself contributors (2026). *Quadratic waiting time for a fixed finite-state test of a slowly switching binary chain*. Research Note 26, companion preprint v1, 18 December 2026. [Project archive](https://github.com/Softici-cz/the-universe-knowing-itself/tree/main/research/quadratic-waiting).

This AI-assisted preprint has not undergone peer review. The paper discusses related work on its last page and makes no claim of historical priority. When citing a specific version, use its GitHub permalink. [Credit and reuse](../../README.md#credit-and-reuse) · [CC BY-SA 4.0](../../LICENSE)
