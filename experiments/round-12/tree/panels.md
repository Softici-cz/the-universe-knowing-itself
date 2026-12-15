# Can an answer make the next question better?

This is a follow-up analysis of the depth-two data, designed after inspecting the branching laws. See [the two branching rules](../../../research/23-branching-worlds.md#the-rules). The address groups are ABC, DEF, GHI. A probe reads one of these nine leaf positions, with no error. A zero covers both an empty slot and an inactive parent. We do not observe the three parents. Both regimes have prior probability one half.

The [interactive figure](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/round-12/tree/branches.html) ([source](branches.html)) lets you select the same addresses in advance for every tree. For each visible result, guess the regime with greater probability mass, breaking ties arbitrarily. Each law has 256 equally likely assignments, so the accuracy is the sum of the larger counts for each visible result divided by 512. We test every subset of addresses.

| Reads | Worst fixed | Best fixed | Best adaptive |
| ---: | ---: | ---: | ---: |
| 0–2 | 50% | 50% | 50% |
| 3 | 50% | 75% | 75% |
| 4 | 50% | 75% | 81.25% |
| 5 | 64.0625% | 78.125% | 87.5% |
| 6 | 71.09375% | 87.5% | 90.625% |
| 7 | 84.375% | 90.625% | 93.75% |
| 8 | 92.1875% | 92.1875% | 96.875% |
| 9 | 100% | 100% | 100% |

**Five probes by hand.** First read A, D and G. If any is active, spend the remaining two probes on its siblings. The observed triple is from an active parent and its parity answers the question. If all three are empty, finish ABC and use its parity, assigning even to 000. This rule is always correct in the even regime. In the odd regime it errs only when the first parent is absent and every initial probe is zero. In that case the root must activate just the second or just the third parent, with total probability $1/2$. Its first child is empty with conditional probability $1/2$. The overall error is $(1/2)^3=1/8$ under equal prior odds.

**Proving optimality.** Let $s$ be the partial record with question marks at unread positions and let $n_E(s),n_O(s)$ count its compatible assignments. For zero remaining probes $V(s,0)=\max(n_E(s),n_O(s))$. Otherwise, with $s_{i,v}$ denoting one revealed bit,

$$
V(s,k)=\max_{i\text{ unread}}\big[V(s_{i,0},k-1)+V(s_{i,1},k-1)\big].
$$

The children partition the remaining assignments. A random mixture cannot improve on the maximum. [panels.py](panels.py) evaluates this recurrence with integers and independently enumerates every fixed panel. [panels.csv](panels.csv) gives counts out of 512, with one maximizer per size.

**Why certainty is more expensive than a one-bit report.** At any positive depth $d$, the even law can generate the all-empty frontier. The odd law can generate any chosen single occupied slot by always selecting just the next child on its path. Every address skipped along the all-zero transcript could be that one slot. Thus a zero-error observer with only individual leaf probes must inspect all $3^d$ slots in the worst case, even with adaptive choice. Computing parity from all of them then needs just one bit of output. This distinguishes the price of asking a question from the size of its answer.
