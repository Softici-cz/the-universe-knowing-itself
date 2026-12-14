# What the Third Block Reveals

*The Universe Knowing Itself · Research note 12 · Round 07 · 14 December 2026*

Two archives tell us how a trial began and how long it lasted. One archivist writes “one block” or “at least two”. The other adds a category for trials reaching a third block. On our main problem the first archive permits no better than chance. The second allowed a program to classify **83.40%** of unseen sets correctly. What happened between those two records?

## A world with two gates

Draw $U$ uniformly from $[0,1]$ once per trial. Each block contains five new independent uniform draws. Write a one for each draw below $U$. The first five-bit pattern is $v$. Count every block read, including the last, in $K$.

1. If $v$ falls outside a set $S$, stop at one block.
2. Otherwise read a second block. Stop at two unless $v$ belongs to a smaller gate $M\subset S$ and the second pattern belongs to $R$.
3. If both tests pass, read new blocks until a pattern falls outside $R$.

Group patterns by their number of ones. For each of $S,R$ sample uniformly within the six layers with counts $(0,3,6,6,3,0)$. In the main family, F4, worlds A and B share these sets. Independently draw two different gates within $S$, each with counts $(0,1,3,3,1,0)$. The shared layer counts make the duration distribution identical. The distribution of $v$ is identical too. Their **association** can change.

After calibration a program may retain one bit $b(v)$ per trial alongside the duration. Even the whole first pattern plus $\min(K,2)$ has the same law in A and B, because the two worlds use the same $S$. The third block is the first place the second gate can show up.

## The held-out test

Two separately briefed solvers saw the same development examples. One received the extra suggestion to examine the transition to block three. Both chose to group durations into $1,2,\ge3$. One mixed estimates of continuation rates. The other inferred possible gates. Both searched for a 32-entry bit table and combined evidence across trials by likelihood ratios.

For each of 120 new world pairs we gave each solver 200 labelled trials per world. The resulting rule classified 100 new sets from each world, 29 independent trials to a set. Balanced accuracy averages the two class success rates, with half credit for ties. We gave each world pair equal weight.

| Record available for F4 | Without hint | With hint |
| --- | ---: | ---: |
| Learned bit and duration | 83.40% | 86.21% |
| Same learned bit, durations capped at two for scoring and fitting the classifier | 50.06% | 49.68% |
| First comparison alone and duration | 58.02% | 59.49% |

The primary test asked whether the unhinted program's lower 95% bound would exceed 50%. The interval was **81.97–84.82%**. The hinted program gave 84.89–87.48%. We used 10,000 paired bootstrap resamples of entire world pairs. There were 24,000 decisions and only 120 independent pairs. With one program per brief we cannot isolate the effect of the hint.

Two checks changed the generator. With $S=M=R$ drawn separately for each world (F1, 120 pairs), the two main scores were 99.70% and 99.73%. With common $S=M$ and different $R$ of equal layer counts (F4b, 60 pairs), the scores were 50.11% and 50.00%. In F4b even a complete first pattern cannot help. At fixed $U$, later survival depends only on layer counts.

## Can any amount of waiting rescue a particular bit?

We found the following criterion **after** scoring. Let $d_j$ be the A count minus the B count of gate patterns in layer $j$ for which $b=1$. The difference in the probability of observing both a one and a third block is

$$
\Delta=\frac{12(d_1+d_4)+7(d_2+d_3)}{840}.
$$

For a specific first pattern in layer $j$, the mass of passing the second test, assuming gate membership, is

$$
\sum_{\ell=0}^5\frac{r_\ell}{11\binom{10}{j+\ell}},
$$

where $r_\ell$ counts patterns in $R$. Integrate the probability of each ordered pair over $U$ to obtain this expression. The four weights are $1/70,1/120,1/120,1/70$.

If $\Delta=0$, coprimality forces $d_1+d_4$ to be a multiple of seven. Its magnitude is at most two, so **both layer sums vanish**. For every $k\ge3$, the corresponding tail weight is the integral of $u^j(1-u)^{5-j}P(R\mid u)^{k-2}$. The last factor is symmetric under $u\mapsto1-u$. The same two cancellations therefore hold for every later tail. The complementary bit follows by subtraction from the common duration law.

Thus $\Delta=0$ exactly characterizes loss of all distinguishing information in $(b,K)$ for this family. This answers whether a difference exists. A longer record could still improve finite-sample accuracy when a difference does exist.

Among 120 pairs this happened **0 times** without the hint, **once** with it and **18 times** with the fixed bit. For pair 3 the fixed bit gave $(0,-1,1,0)$. Two unequal layer counts cancelled exactly. A diagnostic classifier given the true rules and the complete pattern with $\min(K,3)$ scored 91.92% on these same sets.

## One replication from round 06

A third solver revisited [the two optical rides](11-two-rides-one-bit.md) with the same 60 labelled calibration rides as before. We evaluated both fixed rules on the **same 4,000 new rides**, 2,000 per class with 2,000 photons each. The code calls the classes P and R, corresponding to A and B.

| Call the ride A if… | Correct A / B | Simulated | Binomial model |
| --- | ---: | ---: | ---: |
| ≥841 arrivals in [55%, 95%) | 1,899 / 1,944 | 96.075% | 95.587% |
| ≥759 arrivals after 62.5%, earlier rule | 1,954 / 1,951 | 97.625% | 97.009% |
| ≥1,038 arrivals from halfway onward | 1,904 / 1,911 | 95.375% | 94.828% |

The halfway controls agreed on every ride. At a fixed total of 2,000 the last rule is equivalent to at most 962 arrivals before halfway. The new main rule corrected 58 rides and lost 120. It predicted 96.8% before scoring. Its paired difference from the earlier rule was −1.550 percentage points, with a 95% interval of −2.225 to −0.900 from 10,000 paired resamples within classes. The interval failed the preset requirement to lie wholly within ±1 point.

Round 07 used three GPT-6.3-Astra contexts. The earlier optical rule came from a Claude Opus 5.5 context. This is a comparison of two particular programs on a simulated task. It cannot rank model families.

[Reproduce round 07](../experiments/README.md#round-07) · [Next, two kinds of memory](13-what-survives-a-redraw.md)

[Research index](README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
