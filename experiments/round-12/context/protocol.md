# Before computing the scores

This is a small mathematical experiment about transferring a prior. It tests a proposed mechanism behind an imagined descendant solving a predecessor's problem. It does not instantiate a virtual universe. All data are synthetic. This local protocol records the chosen design before the score calculation, without external preregistration.

## Generator

A world has a hidden five-bit mask w chosen from all 32 masks. For a five-bit input x, the observed output is the parity of the number of set bits in x AND w. A sparse mask has zero, one or two set bits. A dense mask has three, four or five. Each family has 16 masks.

1. Choose an inherited cue h, sparse or dense, with equal probability.
2. With probability v choose the true mask uniformly in family h. Otherwise choose it uniformly in the opposite family. Use v = 1/4, 1/2 or 3/4 in three separate regimes. Treat v as hidden from the learner. In every regime the marginal mask distribution is uniform.
3. Draw three distinct nonzero input words uniformly without replacement, independently of h and w. Reveal their three labels. Exclude constant input zero.
4. Also supply five calibration bits from other independent tasks with the same v. Each records only whether an earlier cue agreed with that earlier task's family. They are Bernoulli(v) variables independent of the current task conditional on v. They convey no current law, current cue, or test label.

The cue is generated before the law and has predictive value by design. Neither the generator nor a validator gives a solver the hidden mask. The 16 possible masks per family ensure that the cue alone cannot specify a unique answer. The sparse/dense split also differs from the value of every possible single input probe.

## Rules and equal budgets

All methods receive the same input-label pairs, enumerate the same 32 masks, and may make a single proposal per attempt. They can all use the same calibration packet. A rule with a missing or deliberately hidden cue can act by ignoring that one bit. Ties are uniform. Empty preferred subsets fall back to all consistent masks.

- **Follow** prioritizes the family named by h.
- **Ignore** hides h from the decision rule and chooses uniformly from all consistent masks.
- **Calibrate** follows h if at least three calibration bits indicate agreement. Otherwise it prioritizes the opposite family.

A predecessor always follows h. When its proposal fails exact verification, each successor receives the same list of examples, old calibration bits and rejected proposal. Exclude that proposal for every rule. No new labeled probe is supplied. The rejected proposal can itself convey indirect information about h. Ignore is a test of removing *explicit reliance* on the cue. We make no claim of erasing all traces of context.

## Outcomes and controls

The primary outcome is the chance of recovering the exact law on the second attempt conditional on a common predecessor failure. Secondary outcomes are exact recovery by the same rule as a standalone first attempt, and total probability of recovery in the two-attempt pipeline. Exact recovery means matching the hidden mask, equivalently matching the full truth table, including every unseen input. Every distinct mask differs on at least one coordinate probe.

Average exactly over all 4,495 input triples, both cues, all 32 laws, all calibration outcomes and all permitted tie choices. Use rational arithmetic after grouping equivalent cases. Check grouped scoring against explicit enumeration of individual masks and rejected proposals. The v = 1/2 condition is a negative control. A fully informative five-coordinate probe panel must permit all policies to recover every law. Anticipate a benefit of ignoring systematically bad advice, a cost of ignoring useful advice, and equality when the cue is uninformative. Whether a learned sign flip recovers the benefit under a small calibration budget will be scored independently.
