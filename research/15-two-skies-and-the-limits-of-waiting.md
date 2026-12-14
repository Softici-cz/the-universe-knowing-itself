# Two Skies and the Limits of Waiting

*The Universe Knowing Itself · Research note 15 · Round 08 · 14 December 2026*

Two stars appear above a hill once a century. For twenty generations everyone draws the same two dots. Your grandmother also saves two spectra and writes down which star was on the left. On your one clear night, her left-hand spectrum appears on the right. Suppose each star has a distinct, stable spectrum. Who discovered the exchange?

The drawings contained accurate positions. What the next generation needed was a way to **recognize the same star twice**.

## A puzzle you can play by ear

[Download Two Universes](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/two-universes.html) · [Source](../experiments/two-universes.html) · English / Česky. Save the HTML file and open it locally. Try two readings. Then open the section on sound and listen to both patterns.

A sky repeats every twelve ticks. The bright ticks are $A=\{0,1,4,6\}$ or $B=\{0,1,3,7\}$. You arrive at an unknown, uniformly random phase. These sets are a known example from music theory, called a Z-related or homometric pair. See [Callender and Hall, 2008](https://myweb.fsu.edu/ccallender/z-relationhandout.pdf). We use them here as timing patterns.

At gap zero there are four starting phases with two bright observations. At gap six there are two. At each other gap modulo twelve there is one. The counts sum to 16 ordered bright pairs in each sky. Equal single counts and equal bright-pair counts give the entire joint law of two readings. Choosing the second time in response to the first cannot help either. Each possible transcript has the probability of the corresponding fixed pair.

Three linked readings can help. At offsets $0,1,4$ all three lights come on for one phase in A and none in B. Other outcomes can leave ambiguity. Retaining the shared time in two overlapping pairs already preserves a triple.

| Strategy | Fewest looks guaranteeing the world | How we checked |
| --- | ---: | --- |
| Consecutive ticks | 8 | Compare the sets of possible prefixes |
| Fixed times | 6 | Enumerate subsets. One of 168 shortest plans is 0, 1, 2, 3, 6, 7 |
| Choose each time using earlier answers | 5 | Search both outcomes of every informative next choice |

Keep the surviving set of world–phase pairs $S$. Its cost is zero if only one world remains. Otherwise split it by each possible tick $t$, ignore useless splits and use

$$
L(S)=1+\min_t\max\{L(S_{t,0}),L(S_{t,1})\}.
$$

Every valid first move must cover its harder branch. Taking an optimal continuation on both branches attains the bound. The app allows waiting another period to query any tick. The Python check finds the same minimum even when times must increase within one period. The cost counts looks only. A perfect sensor, exact periodicity and those two known skies are essential.

## How long can a difference hide?

A simpler machine draws a probability $P$ once per run and continues independently with that probability. The probability of reaching block $j$ is $\Pr(K\ge j)=\mathbb E[P^{j-1}]$.

| World | Distribution of P | Reach block 2 | Block 3 | Block 4 |
| --- | --- | ---: | ---: | ---: |
| A | 1/5 with weight 1/4, 3/5 with weight 3/4 | 50% | 28% | 16.4% |
| B | 2/5 with weight 3/4, 4/5 with weight 1/4 | 50% | 28% | 17.6% |

For any fixed horizon $h\ge1$ put points at $(i+1)/(h+2)$ for $0\le i\le h$. Give the even indices to one world and the odd ones to the other, each with weights $\binom hi/2^{h-1}$. The difference of their moments is a scaled finite difference of order $h$. It vanishes for powers below $h$ and equals $(-1)^h h!/[2^{h-1}(h+2)^h]$ at power $h$. A different pair of worlds can hide a difference past each proposed horizon.

Conversely, if each world has at most $m$ possible values of $P$, exact tail probabilities through block $2m$ suffice. On the union of at most $2m$ support points, polynomial interpolation represents each point indicator by a polynomial of degree at most $2m-1$. Matching those moments forces matching weights. Estimating small differences from finite samples can still be hard.

The same issue appears without waiting. Uniform binary strings of even and odd parity have identical laws on every proper subset of the positions. Each partial assignment has equally many completions of either parity. Only the complete string reveals the parity. The code checks every subset for lengths 3 to 8.

## Could time itself have no first tick?

Compare time indexed by nonnegative integers with time indexed by all integers. The laboratory has a fixed finite collection of dials, each reporting time modulo a power of two. You never learn the starting date. Wake up at −1 with a largest dial of period 1,024. The first world can reproduce **every future reading** by starting you at 1,023.

For each finite apparatus, reduce the starting time modulo its largest period. All subsequent dial readings agree, even under adaptive choices. Yet no single nonnegative date matches −1 on every power of two simultaneously. The order of the quantifiers matters. This example concerns the limits of an instrument. It supplies no cosmological observation.

## Does recursion need a final level?

Each display shows half the complement of the display below. If you stop at depth $n$ and set that display to any $b\in[0,1]$, the top reads

$$
x_k=\frac{1-x_{k+1}}2,\qquad
x_0=\frac13+\left(-\frac12\right)^n(b-\tfrac13).
$$

All bounded infinite solutions have value one third at every level. Remove the factor of one half and there is still just one constant solution, one half, yet every alternating sequence $a,1-a,a,1-a,\ldots$ works. Uniqueness of a fixed point alone cannot settle what an infinite chain displays.

A related trap concerns prediction. A lamp reads a public forecast of its final bit. If it obeys the forecast, publication can change the world and still be correct. If it inverts the announced bit, no public binary forecast can be right, even with full knowledge of the law. A sealed forecast is a different experiment.

For a world that repeats, ask which record survives, how the next observer interprets it and what observable change would follow if that record were different. Your grandmother's labels did all three jobs.

[Next · Memory or a common source?](16-memory-or-a-common-source.md)

[Reproduce the enumeration and app checks](../experiments/README.md#round-08) · [Research index](README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
