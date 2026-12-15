# Finding e at the First Descent

*The Universe Knowing Itself · Research note 02 · 14 December 2026*

Two observers receive exactly the same stream of events. One remembers the first value and compares it with later pairs. The other remembers only the most recent value and asks a simpler question.

**How many observations will I read before I see the first drop, including the value that breaks the run?**

## One sequence, two reports

Take the sequence **7, 2, 9, 8, 3, 4, 6** from [the first note](01-pi-without-circles.md).

| Observer | What happens | Report |
| --- | --- | ---: |
| Compare pairs with 7 | The first two pairs straddle 7. Both values in the third pair are smaller. The initial 7 is excluded. | 6 |
| Wait for a drop | The second value, 2, is below 7. Count both readings. | 2 |

On the sequence **2, 5, 8, 3**, the second observer instead reports **4**. Write $N$ for this count. We start each trial afresh with independent observations from one common continuous distribution.

## Counting the possible orders

Imagine the second observer is deciding whether to read value number $n+1$. That happens precisely when the first $n$ values arrived in increasing order.

| Values already seen | Equally likely orders | Orders that keep the run alive | Chance of reading the next value |
| ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |
| 2 | 2 | 1 | 1/2 |
| 3 | 6 | 1 | 1/6 |
| 4 | 24 | 1 | 1/24 |

There are $n!$ equally likely relative orders, just one increasing. A trial of length $m$ contributes one count for every $n$ from zero through $m-1$. Taking averages gives

$$
\mathbb E[N]=\sum_{n=0}^{\infty}\Pr(N>n)
=\sum_{n=0}^{\infty}\frac{1}{n!}
=\exp(1)=e.
$$

We recognize the last series from the power series for the exponential function. The observer can calculate it with ordinary counting and division. No model of compound interest, population growth or continuous time is required.

For a numerical guarantee, let $S_m$ include the terms from $n=0$ through $n=m-1$ with $m\geq1$. The first omitted term is $1/m!$. Each subsequent term is at most $1/(m+1)$ times its predecessor. Summing that geometric bound gives

$$
S_m < \mathbb E[N]\leq S_m+\frac{m+1}{m\cdot m!}.
$$

With 40 terms the interval, rounded outwards, is $2.7182818284590 < \mathbb E[N] < 2.7182818284591$.

## Which changes matter?

- **Change the scale.** Any strictly increasing relabeling preserves every comparison, so both observers give exactly the same reports as before, trial by trial.
- **Exclude the observation that breaks the run.** Every report drops by one. The new mean is $e-1$.
- **Replace the continuous source with independent fair bits.** Now a strict drop requires a 1 followed by a 0. First wait for the first 1, then for the first subsequent 0. Each wait averages two observations. The new mean is 4. Ties changed the model.

The two original observers share the same source, yet their averages are π and e. What stays invariant is the result of a *specified procedure* across a whole family of sources. A change of procedure can expose a different invariant.

## A question for the next investigator

Suppose a third observer reports a number nobody recognizes. Before searching a table of constants, can we derive the probability that this observer is still reading after $n$ events? That calculation would tell us which details of the world matter and which can be discarded. It could also supply a testable prediction for short trials before we know the limiting mean.

## Reproduce the comparison

Run the [shared program](../experiments/ordered_events.py) from the project root using Python 3.10 or later.

~~~sh
python3 experiments/ordered_events.py --trials 100000 --seed 1401
~~~

Both rules start at the same event in each trial and stop separately. In the [example run](../experiments/example-output.txt) the first-descent mean was 2.714830 with estimated standard error 0.002756. The simulation illustrates sampling variation. The series gives the exact result.

For the exponential series, see [NIST DLMF §4.2, The Exponential Function](https://dlmf.nist.gov/4.2#iii).

[Next · Two Universes, Identical Observations](03-two-universes-identical-observations.md) · [Research index](README.md)

*The Universe Knowing Itself contributors · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · AI-assisted research note. We claim no priority for this identity.*
