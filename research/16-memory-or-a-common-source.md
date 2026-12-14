# Memory or a Common Source?

*The Universe Knowing Itself · Research note 16 · Round 09 · 14 December 2026*

Two worlds produce identical records. In one, a change to the middle of a history will change what follows. In the other, the future ignores that change. Could a passive observer tell the worlds apart?

[Download the experiment](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/memory-of-cycles.html) and open it offline. Try **Three readings** before switching to **Intervene**. The first state in the intervention panel is known to be zero. The first panel averages over a fair initial state.

## A test that succeeds and still leaves a question

Imagine 256 independent histories with three binary states each. Every device independently flips its reading with probability $\epsilon=0.05$. Before these read errors, set $p=0.10$ and consider three mechanisms.

- **P, a chain.** A fair first bit is passed to the next position with independent flip probability $p$ on each link.
- **H, a symmetric common source.** Each position independently copies one fair hidden bit with error $(1-\sqrt{1-2p})/2$.
- **H₂, a more flexible common source.** The middle position copies the hidden bit faithfully. Each endpoint independently flips the source with probability $p$.

The chance that neighbours disagree is 17.60% in all three worlds. Entries below give the probability of **each individual pattern**.

| Observed triple | P | H | H₂ |
| --- | ---: | ---: | ---: |
| 000 or 111 | 35.18% | 36.80% | 35.18% |
| 001, 011, 100 or 110 | 6.02% | 4.40% | 6.02% |
| 010 or 101 | 2.78% | 4.40% | 2.78% |

Remove 000 and 111. Of the $M$ remaining triples, count those with an odd middle bit, meaning it differs from both ends. Under H that count is binomial with parameters $M,1/3$. Reject H when its lower-tail probability is at most 5%. Never reject for $M=0$.

Write $a=1-2p$, $b=1-2\epsilon$. For P, the disagreement probabilities are $q=(1-ab^2)/2$ for neighbours and $z=(1-a^2b^2)/2$ for endpoints. In H take $z=q$. Every mixed triple has two disagreeing pairs, so its probability is $m=q+z/2$. Within this group the middle is exceptional with probability $1-z/m$. Average the test over $M\sim\mathrm{Bin}(256,m)$.

| History generator | Calculated rejection of H | 50,000 simulated datasets | Further million draws from the pattern table |
| --- | ---: | ---: | ---: |
| H | 3.8564% | 3.756% | 3.8535% |
| P | 87.0957% | 87.498% | 87.1124% |
| H₂ | 87.0957% | 87.300% | — |

The first simulation for P landed 2.68 standard errors above the calculation. The second check used an independent seed and exact cutoffs but shared the input table. It tests the scoring procedure. Even an ideal result here only rejects a particular symmetric model. Different read error rates of 6%, 3%, 6% in H raise the rejection rate to 20.09%.

## Why three readings cannot settle it

Let the first bit in P be $X$ and the link errors be $A,B$. The middle bit $Z=X\oplus A$ is independent of both errors together because $X$ is fair. The entire chain can therefore be written

$$
(Z\oplus A,\ Z,\ Z\oplus B).
$$

This is exactly H₂. Applying the same independent read errors preserves the equality for all admissible $p,\epsilon$. No sample size breaks it. Yet flipping the actual middle state after it forms flips the third state in P. In H₂ the source remains unchanged. Editing an entry in an existing archive would miss this difference.

## A fourth reading

This follow-up was designed after the three-reading counterexample. Encode readings as signs and write $\rho_{ij}=\mathbb E[X_i X_j]$. With one fair source and independent masks of means $b_i$, the product is $b_i b_j$. In a chain with independent read errors of possibly different rates it is $b_i b_j a^{\lvert i-j\rvert}$. Whenever the denominator is nonzero,

$$
\frac{\rho_{13}\rho_{24}}{\rho_{12}\rho_{34}}=
\begin{cases}
1 & \text{one shared source},\\
a^2 & \text{chain}.
\end{cases}
$$

For $p=0.10$ the second value is 0.64. This cancellation is related to [tetrad constraints in latent tree models](https://arxiv.org/abs/1508.00436). Here it follows directly from independence of the masks.

Avoid dividing noisy estimates. Pair independent four-reading histories $x,y$ before looking at them and compute

$$
W=(x_1x_2y_3y_4-x_1x_3y_2y_4)/2.
$$

Under the shared source $\mathbb E W=0$. Since $W$ is −1, 0 or 1, nonzero signs are fair. Test for an excess of positive signs at the one-sided 5% level. This direction assumes positive sensor reliabilities. The control extends H₂ with a fourth independent copy error $2p(1-p)$ before readout.

| Histories | Power in P | Rejection in the control |
| ---: | ---: | ---: |
| 256 | 42.24% | 3.67% |
| 512 | 69.12% | 3.89% |
| 1,024 | 93.04% | 4.21% |

## What survives the analogy to cosmology?

Even arbitrarily precise knowledge of one dimensionless coupling today cannot identify a rule for transmission across cycles. A reset can sample the same marginal law. For a test we would need a mechanism and a separately observable trace. For instance, suppose $x$ is a pre-transition variable, $y=x/2$ and $\log(g/g_0)=y/2$. A surviving trace $z=x$ predicts covariance $\mathrm{Var}(x)/4$ with the log coupling. An independent reset matching the present distribution predicts zero. We have no such trace.

The binary experiments use synthetic histories. Multiple sources, dependent errors or a prepared sequence can defeat the four-reading test. It cannot establish the direction of time, cyclic cosmology or a physical origin for dark energy.

[Reproduce round 09](../experiments/README.md#round-09) · [Next · Why seven?](17-why-seven.md) · [Index](README.md) · [CC BY-SA 4.0](../LICENSE)
