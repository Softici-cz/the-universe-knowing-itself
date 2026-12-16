# What can a world learn from its descendants?

*The Universe Knowing Itself · Research note 24 · Round 12 · 15 December 2026*

Imagine a civilization that has tried for centuries to solve a problem. It builds a world where the same problem arises, yet the inhabitants have never heard the founders' favorite explanation. What should the founders tell them? What could the inhabitants send back that their creators could check?

[Schweiger's 2025 essay](https://simulationresearch.org/Papers%20by%20Schweiger/Case%20for%20Educational%20or%20Problem-Solving%20Simulations_250801.pdf) explores problem solving as a motive for simulation. [Wolpert](https://arxiv.org/abs/2404.16050) studies networks of simulated worlds. We can examine two parts of the idea with finite games. Neither game requires a conscious agent.

## What to pass down

One of 32 hidden rules chooses a subset of five switches. The output is 1 when an odd number of chosen switches are on. A cue suggests that the unknown rule uses at most two switches, or more than two. The first investigator receives three observations and follows that cue when possible. Suppose the first guess fails.

The successor sees those observations and the rejected guess. It has one proposal. It can follow the same cue, ignore it, or check whether it worked in at least three of five previous cases and reverse it otherwise. All three strategies have access to the same evidence.

| Reliability of cue | Follow | Ignore | Check against five earlier cases |
| ---: | ---: | ---: | ---: |
| 25% | 22.44% | 32.62% | **39.23%** |
| 50% | 32.57% | 32.57% | 32.57% |
| 75% | **46.17%** | 32.50% | 43.57% |

These are conditional probabilities of getting the exact answer after the first investigator failed. We enumerated [all 4,495 triples of distinct nonzero probes](../experiments/round-12/context/README.md). Compare strategies within each row because the initial failure selects different cases across rows.

Withholding misleading advice helped. Withholding reliable advice hurt. Historical experience can also mislead. In an exploratory follow-up the cue was right 75% of the time in the past and 25% in the new setting. Checking it against those earlier cases yielded only [24.38%](../experiments/round-12/context/sensitivity.csv).

A solver free to ignore advice at no cost can always use its previous strategy. Any advantage from hiding optional information therefore tells us something about constraints on the particular solver, its assumptions or its environment.

## What to send back

Return to the [two branching rules](23-branching-worlds.md). At depth two there are nine positions in three sibling groups, ABC, DEF and GHI. The two rules start equally likely. The reader pays for each position inspected and wants certainty. A descendant can see all nine positions. It sends a suggestion worth at most two bits.

> Look at DEF.

Suppose the reader sees 101. At least one sibling exists, so the parent was active. Its two active children identify the even rule. Any nonempty group works this way. For 000 the parent could be absent. The reader can check the remaining positions and take the parity of the total instead. Even a dishonest suggestion cannot force a wrong conclusion if the observations are accurate and fixed.

| Zero-error strategy | Mean number of readings | Worst case |
| --- | ---: | ---: |
| Best adaptive search without a message | 5.34765625 | 9 |
| Check a group nominated by a helpful sender | 3.890625 | 9 |

The [proof and complete verification](../experiments/round-12/tree/verify-hint.md) count only the reader's work. Of 512 equally weighted assignments, 436 allow a three-position check and 76 require all nine. Finding and sending the suggestion has an additional cost. The [five-reading experiment](../experiments/round-12/tree/panels.md) studies a different goal, maximizing accuracy on a fixed budget.

## Could a response identify the creator?

Consider a device with four lights. At time $t$ a learner chooses an action $a_t$. A code $f$ assigns a light to each action. Let $d_t$ be a wiring offset, with all values taken modulo four.

- An internal mechanism remembers the last offset and displays $f(a_t)+d_t-d_{t-1}$.
- An external program sends $f(a_t)-d_{t-1}$ and the device adds its current offset $d_t$.

Every action gives the same display in both descriptions. With the same prior observations and private randomness, a learner chooses the same next action, then receives the same next observation. Induction covers any finite adaptive experiment with those controls. A switch that bypasses only the external correction changes the experiment. Its ability to separate the two models was built into the switch.

The same argument permits any finite number of intermediaries that relay the signal faithfully and leave every observable unchanged. The depth of that chain cannot be inferred by this learner. A real delay measurable relative to an independent clock would change the assumptions.

## Where the analogy ends

Computing a world, exchanging messages with it and changing its future are distinct relationships. If a creator uses a descendant's answer to design a later experiment, information travels back up a hierarchy even if every world has just one parent. This gives feedback over time. It does not imply a causal loop into the past.

Whether a simulated subject could have experiences of genuine value is a further [philosophical question](https://doi.org/10.1515/disp-2017-0009). None of these experiments estimates the probability that we ourselves are simulated.

**What could a descendant discover that its creator could verify but would never have thought to ask?**

[Previous · Branching worlds](23-branching-worlds.md) · [Reproduce the experiments](../experiments/README.md#round-12) · [Next · When randomness depends on the observer](25-when-randomness-depends-on-the-observer.md) · [Research index](README.md) · [CC BY-SA 4.0](../LICENSE)
