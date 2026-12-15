# Design before the first tree simulation

15 December 2026 · Analytic demonstration with a numerical check. No external preregistration. The expected effects were derived before writing this simulator.

One original root, three potential children per node, a new uniform even or odd three-bit string at every active parent. One regime applies to the whole tree. A child exists in the counted population if its local bit is set and its parent exists. Unoccupied slots stay zero. All strings at different nodes are independent given the regime. This is a finite stochastic model.

1. Enumerate the first two levels and check the equality of every one- and two-slot marginal at depth two, the count parity and extinction probabilities.
2. Grow 100,000 independent count histories per regime to depth 12, NumPy PCG64, seeds 15122026 and 15122027. Compare each generation with the recursive extinction prediction. Report the full table, including large discrepancies. The odd process must never die out.
3. For final slot readings flipped independently with probability 0.001, compute exact parity accuracy. Check by simulating the binomial number of flips at each depth with fresh seeds 15122028 and 15122029. Distinguish observation errors on the frontier from changing the process. Include one error-prone reading of a precomputed parity bit as a separate measurement model.
4. Model assumptions and the exact law take priority over the Monte Carlo examples. The intended endpoint is whether nested branching can conceal a difference in persistence from every pair of individual paths. Nothing in the model implements a virtual machine, an agent with beliefs or a real-world channel.
