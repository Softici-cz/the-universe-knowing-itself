# Discovering π in a Universe Without Circles

*The Universe Knowing Itself · Research note 01 · 14 December 2026*

Two civilizations send us their most carefully measured constants. One reports a number derived from how often a wandering particle comes home. The other reports how long it waits for two events to fall on the same side of a reference. Neither has ever seen a circle or a sphere.

**Could they prove to each other that they have found the same number, even before we tell them its name?**

Yes, under the assumptions below. We will first let each civilization define a number in its own language. Then we will show how to translate between them. We can identify the shared value with π after proving that the two procedures agree.

## 1. The people who count returns

Their universe is a line. A particle starts at home. At every tick it takes one step of fixed length, independently choosing left or right with equal probability.

After two steps, two of four possible paths end at home. After four steps, six of sixteen do. A particle that came home earlier still counts if it is home at the appointed tick. Asking about its **first** return would give a different experiment.

To be home after $2n$ steps, exactly $n$ must point right. Every path has probability $1/4^n$. The return probability is therefore

$$
P_n=\frac{\binom{2n}{n}}{4^n}.
$$

### What might prompt a discovery?

Imagine reading only the first two columns below. Multiplying the duration of a long walk by 100 roughly divides the return probability by 10. Squaring the probability should turn that factor of 10 into a factor of 100. That suggests looking at $nP_n^2$. The observers choose to report its reciprocal, $A_n=1/(nP_n^2)$.

| Steps $2n$ | Probability of being home | $A_n$ |
| ---: | ---: | ---: |
| 2 | 0.5000000000 | 4.000000 |
| 20 | 0.1761970520 | 3.221089 |
| 200 | 0.0563484790 | 3.149456 |
| 2,000 | 0.0178390111 | 3.142378 |
| 20,000 | 0.0056418253 | 3.141671 |

These are rounded results of counting all possible paths. A finite sample of walks will fluctuate. The choice to count *pairs* of steps also matters. Using $2n$ in the denominator would halve every entry in the last column.

For now, call the proposed limit $A$. We still owe the observers a proof that it exists.

## 2. The people who count waiting time

Now remove the line, the particle, distance and direction. Keep an ordered sequence of events. Each event has a property whose values the observer can compare. The observer can remember one value, count events and recognize which came first.

We assume that the values are **independent draws from the same continuous distribution**. This rules out ties with probability one. The observer needs no units, coordinates or numerical readout. The assumptions about the source are substantial. The passage of time alone would give us no such guarantee.

### Try their rule

1. Remember the first value as a reference. Leave it out of the count.
2. Read two fresh values. Add two to the count.
3. If one is below the reference and the other above it, go back to step 2.
4. Otherwise, record the count, including the last pair. Start the next trial with a fresh reference.

For a concrete example, use the reference **7**.

| New pair | Compared with 7 | Running count | Decision |
| --- | --- | ---: | --- |
| 2, 9 | Below, above | 2 | Continue |
| 8, 3 | Above, below | 4 | Continue |
| 4, 6 | Below, below | 6 | Stop |

The report for this trial is **6**. Every possible report is even. The average need not be an integer.

### Count the possible orders

Let $Y$ be the reported count. To read past $k$ pairs, every one of them must have straddled the reference. Among the first $2k+1$ values, including the reference, all relative orders are equally likely.

For a successful run the reference must have middle rank. Each pair has two choices for which member lies below it. The $k$ lower ranks can then be assigned in $k!$ ways and so can the upper ranks. Thus

$$
s_k=\Pr(Y>2k)=\frac{2^k(k!)^2}{(2k+1)!}.
$$

For instance, of the six possible orders of three events, two put the reference in the middle. One third of trials reach a second pair. Of the 120 orders of five events, 16 reach a third pair.

Every trial contributes two counts for the first pair, another two if it reaches the second, and so on. The population mean is

$$
B=\mathbb E[Y]=2\sum_{k=0}^{\infty}s_k
=2\left(1+\frac13+\frac{2}{15}+\frac{2}{35}+\cdots\right).
$$

The ratio $s_{k+1}/s_k=(k+1)/(2k+3)$ is below one half. Keeping the first $m$ terms leaves at most $4/2^m$ uncounted. Forty terms give the following bounds, rounded outwards.

$$
3.1415926535892 < B < 3.1415926535930.
$$

This calculation uses integers and fractions alone. It would work even if nobody had invented trigonometry.

## 3. Can the two civilizations recognize each other's number?

A matching string of digits could be a coincidence. We can do better. For **every** $n\geq1$, the waiting-time mean lies between two numbers computed from the probability of returning home.

$$
\boxed{\frac{2}{(2n+1)P_n^2}<B<\frac{1}{nP_n^2}}
$$

Dividing the upper bound by the lower gives $1+1/(2n)$. The bounds close in on $B$, proving that $A$ exists and equals $B$. For example, the return probability after 200 steps alone puts the second civilization's mean between 3.13378 and 3.14946 under the stated model.

### Proof of the bounds

For the proof, give the reference its percentile $u$ in the common distribution. A fresh reference has a uniformly distributed percentile between zero and one. Conditional on $u$, a pair straddles the reference with probability $q=2u(1-u)$, since either member can be the lower one.

With the reference fixed, different pairs are independent. The expected number of pairs read is $1+q+q^2+\cdots=1/(1-q)$. Average the count of **values** over the possible references and substitute $t=2u-1$.

$$
B=2\int_0^1\frac{du}{1-2u(1-u)}
=4\int_0^1\frac{dt}{1+t^2}.
$$

We can now connect this integral to the walk without using any angles. Define, for integers $m\geq0$,

$$
I_m=\int_0^\infty (1+x^2)^{-1-m/2}\ \mathrm{d}x.
$$

Substituting $x=1/t$ on the part above 1 gives $I_0=B/2$. Integrating the derivative of $x/\sqrt{1+x^2}$ gives $I_1=1$.

For $m\geq2$, the function $x(1+x^2)^{-m/2}$ vanishes at both endpoints. Integrating its derivative gives

$$
0=I_{m-2}-m(I_{m-2}-I_m),\qquad
I_m=\frac{m-1}{m}I_{m-2}.
$$

The even products reproduce $P_n=\prod_{j=1}^n(2j-1)/(2j)$. The odd products give its reciprocal with one extra factor. Explicitly,

$$
I_{2n}=\frac B2 P_n,\qquad
I_{2n+1}=\frac{1}{(2n+1)P_n},\qquad
I_{2n-1}=\frac{1}{2nP_n}.
$$

For each positive $x$, the integrand decreases as $m$ increases. Substituting these three expressions into $I_{2n+1}<I_{2n}<I_{2n-1}$ gives the claimed bounds.

### Our name for the answer

In our mathematical language the antiderivative of $1/(1+t^2)$ is $\arctan t$. We can finally identify the number.

$$
\boxed{\lim_{n\to\infty}\frac{1}{nP_n^2}
=\mathbb E[Y]=4\arctan(1)=\pi.}
$$

The two observers could agree on their constant without ever measuring a circumference. We used the familiar angle identity to translate their result into our notation. The comparison between their two experiments was already complete.

## 4. Change one assumption at a time

**Bias the walk.** Suppose each step goes right with probability $p=0.6$. With 200 steps, the uncorrected statistic rises to about 11,066. For independent steps with fixed $0<p<1$, the new return probabilities satisfy

$$
Q_n=P_n[4p(1-p)]^n,\qquad
P_n=\frac{Q_n}{(2Q_1)^n}.
$$

The two-step return probability $Q_1=2p(1-p)$ supplies a correction even when the favored direction is unknown. This identity concerns exact probabilities. Measurement errors in $Q_1$ can grow dramatically under exponentiation.

**Make steps alternate.** Choose the first direction fairly, then reverse at every tick. Every even walk ends at home. The statistic is now $1/n$, which tends to zero. Equal chances for each direction at a given tick cannot replace independence across ticks.

**Always use the population median as the reference.** Now $u=1/2$ in every trial. The mean is four values. Count pairs instead of values with the original random reference and the mean becomes $\pi/2$. These changes tell us exactly which choices the reported number depends on.

## 5. What did we learn?

A physical circle is unnecessary for these routes to π. Both civilizations do rely on mathematical structure, including counting and a model of chance. We have supplied the observers with a question to ask. Whether they would have invented it themselves is still open.

A sharper experiment would give a fresh investigator unlabeled return frequencies, withhold some walk lengths and ask for predictions. Record the proposed rule before revealing the missing entries. A successful prediction, a proof of convergence and recognition of a familiar constant are three different achievements.

The same stream of events can reveal another familiar number. In [the next note](02-e-at-the-first-descent.md), we change only the question asked of it.

## Reproduce the calculation

From the project root, run the following command with Python 3.10 or later. No third-party packages are required.

~~~sh
python3 experiments/ordered_events.py --trials 100000 --seed 1401
~~~

The [program](../experiments/ordered_events.py) counts return paths, bounds the series with exact fractions, checks small cases by enumeration and simulates both observers. It generates a random order by inserting each event into a uniformly chosen rank among the events seen so far. Neither target constant appears as a numerical input.

In the [example run](../experiments/example-output.txt) the mean count was 3.143260, with estimated standard error 0.006648. The finite walk statistic was 3.108333. It depends on a noisy return frequency and a nonlinear transformation. The rigorous interval above uses exact counts.

## Mathematical background

- [S. V. Lototsky, *A Summary of the Simple Symmetric Random Walk on the Line*](https://dornsife.usc.edu/sergey-lototsky/wp-content/uploads/sites/211/2023/06/SSRW-onR-summary.pdf) distinguishes being home at a given step from returning for the first time.
- [Wolfram MathWorld, *Wallis Formula*](https://mathworld.wolfram.com/WallisFormula.html) gives the classical product behind the walk limit.
- [NIST DLMF §4.24](https://dlmf.nist.gov/4.24) gives the inverse trigonometric identities used to name the answer.

*The Universe Knowing Itself contributors · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · AI-assisted research note. We claim no priority for these mathematical identities.*
