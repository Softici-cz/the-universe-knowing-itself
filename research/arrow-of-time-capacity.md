# How much of the arrow of time can an observer keep?

*The Universe Knowing Itself · Research note 26 · Tests across physical systems · 16 December 2026*

Two instruments see the same particle. One reports the direction of every displacement. The other can also tell how large it was and can let a small displacement pass without updating memory. In our drift experiment the first observer needs **five bits**. The second can manage with **three**, at the cost of waiting for strong evidence. Both must choose forward, no detectable direction or reverse with at least 95% reliability in each case.

We found a common rule for independent records. With one direction bit per record, memory depends on how accurately **one record** can be distinguished from its reversal. With access to the full record and unlimited waiting, it depends on the strongest evidence available with positive probability. Mean entropy production alone cannot determine either budget.

[Results](#four-systems-two-comparisons) · [Memory bound](#the-memory-bound) · [Information and time](#information-in-a-single-sign) · [Published measurements](#two-checks-using-published-measurements) · [Limits](#where-the-law-breaks) · [Reproduction](#reproduction)

## Four systems, two comparisons

A record is one nonzero heat transfer, one displacement, one independently prepared pair of positions, or one labelled jump. We generate the physical variables, then apply a fixed sensor and the [same four-bit controller](arrow-of-time-memory.md#finite-gates-and-the-whole-range-of-alternatives). It starts afresh for each decision. The controller sees one sign and uses fresh internal randomness. We never tune its gates to the source.

![The four-bit controller gives different success curves against mean log evidence. The same 32 simulation cells follow one curve against total variation.](../experiments/round-13/arrow-capacity.svg)

The vertical axis gives the chance of reporting forward when the source runs forward. Reverse has the same theoretical accuracy. The neutral control has its own separate error requirement. Each of the 32 cells contains 5,000 simulated decisions. The right panel averages the four cells at each horizontal coordinate. The largest deviation of any individual cell from its prediction was 2.72 binomial standard errors. At small signals the controller usually reports neutral. A score below 50% there has a different meaning from failure at a binary guessing game.

### Match the average log evidence

Let $P$ describe a forward record and $Q$ its reversal. Fix the observed divergence $D=D_{\mathrm{KL}}(P\Vert Q)=\tfrac12\ln 3$ nats per record. Write $V$ for total variation, so a calibrated observer with equal prior odds can orient a single record with probability $(1+V)/2$. The middle columns below are **minimum bits**, including three final states, for the three-way test defined below. The last column uses the same fixed controller everywhere.

| Physical model | $V$ | One sign every time | Full record, no deadline | Four-bit sign controller, forward success |
| --- | ---: | ---: | ---: | ---: |
| Equal-gap thermal exchange | 0.5000 | 4 | 4 | 95.06% |
| Drift plus Brownian noise | 0.3998 | 5 | 3 | 83.49% |
| Particle in a rotating force field | 0.3475 | 5 | 3 | 71.24% |
| Ring with two jump channels | 0.0687 | 7 | 3 | 5.84% |

These numbers are analytic predictions for the specified models. Independent samples of 500,000 records per source gave mean log evidence of 0.5511, 0.5485, 0.5501 and 0.5536 nats respectively. We used a second set of 500,000 per source to test selective reporting. The systems have different clocks. Equal evidence per record does not imply equal dissipation per second. Identifying $k_B D$ with mean total entropy production requires the appropriate physical reversal and complete observation. For a partially recorded trajectory $D$ describes the retained information.

### Match single-record distinguishability

Now set $V=0.5$ in every system. Mean log evidence varies from 0.5493 to 4 nats. The predicted directional success of the four-bit rule is 95.0644%, with 483.69 records on average. Its predicted neutral success is 95.0937%. We ran another 20,000 decisions per cell.

| Physical model | Reverse correct | Neutral correct | Forward correct | Mean forward records |
| --- | ---: | ---: | ---: | ---: |
| Thermal exchange | 95.075% | 95.205% | 95.095% | 484.74 |
| Drift | 95.035% | 95.030% | 95.335% | 485.22 |
| Rotating force | 95.115% | 95.175% | 95.025% | 480.36 |
| Two-channel ring | 95.085% | 94.945% | 95.045% | 478.26 |

A cell has about 0.15 percentage points of sampling error at one standard deviation. The 95% guarantee comes from the absorbing chain calculation. The simulations check the physical reductions and implementation. Matching $V$ deliberately matches the sign distribution, so the common curve checks a model prediction. It cannot establish a new law of nature.

## The memory bound

### The decision and its cost

Let $\Theta$ reverse a record, with $\Theta^2=1$. The observer knows which measurement changes sign under reversal and is calibrated to the forward model. The alternatives are independent identically distributed (IID) records from $P$ or $Q=\Theta_*P$. In the third case the records are IID from **any** reversal-invariant distribution. In particular this includes $C=(P+Q)/2$ drawn independently at each record. This robust null is broader than any particular laboratory equilibrium. Changing the null can change the lower bound.

Use the [autonomous controller of Note 26](arrow-of-time-memory.md#what-is-counted). There are $m$ working states and three absorbing verdicts. The observer stops almost surely with no external clock, counter or history. It can use fresh independent randomness. We charge $\lceil\log_2(m+3)\rceil$ bits of persistent state. The sensor, calibration, formation of a record, transition table, its precision and random source are outside the budget. A rejected record leaves the state unchanged. This says nothing about the space needed to learn the calibration.

Define local evidence and two ways to summarise it. All logarithms are natural unless a bit unit is indicated.

$$
L=\ln\frac{dP}{dQ},\qquad
a=\frac{dP-dQ}{dP+dQ}=\tanh(L/2),\qquad
V=\mathbb E_C|a|,\qquad U=\operatorname{ess\,sup}_C |a|.
$$

The ratio in $a$ means densities with respect to a common measure. On singular parts use $a=\pm1$ and outside the support use zero. Choose a version odd under reversal. $V$ equals the total variation distance. $U$ is the greatest contrast that can be approached on sets of nonzero probability.

### One formula for three observation rules

Choose the contrast $z$ according to the sensor.

| Observation rule | Contrast to use |
| --- | --- |
| One reversal-symmetric direction bit per record, no omissions | $z=V$ |
| A fixed memoryless sensor reports a sign on a fraction $r$ under each direction, skipping the rest symmetrically | $z=V_r$, the average of the largest fraction $r$ of values of $\lvert a\rvert$ under $C$ |
| Arbitrary use of the current full record, unlimited waiting | $z=U$ |

The first two rows optimise over sensors that interchange plus and minus under reversal, with invariant probability of acceptance. In the first row the controller receives only the sign. In the second it updates on accepted signs only. In the third, its transition kernel can depend on the entire current record and state.

For $0<z<1$, put $R=(1+z)/(1-z)$ and $h=(1-\epsilon)/\epsilon$ for maximum error $0<\epsilon<1/2$. By the [three-verdict theorem](arrow-of-time-memory.md#the-minimum-for-three-decisions), the minimum is

$$
\begin{aligned}
m_* &=\min\{m\ge 2:\ R^m-h>h^2(R^{\lfloor m/2\rfloor}+R^{\lceil m/2\rceil})\},\\
B_{\min}(z)&=\lceil\log_2(m_*+3)\rceil .
\end{aligned}
$$

The inequality is strict. At $z=0$ the directions coincide. At $z=1$ two working states suffice. A single working state fails even for disjoint supports. Under $C$ its verdict distribution is a mixture of the directional verdict distributions, weighted by their one-step exit probabilities. Both give neutral probability at most $\epsilon$.

For 95% reliability the contrast must exceed approximately 0.90235 for three bits, 0.47471 for four bits and 0.22399 for five bits. With weak evidence,

$$
m_* z \longrightarrow \ln(h^2+\sqrt{h^4+h})\simeq 6.58 \quad (\epsilon=0.05).
$$

Halving a small contrast therefore costs roughly one additional bit. This is a limit as the required discrimination gets finer. At a fixed separation an exactly neutral source is one of the ordinary test cases.

### Why these particular contrasts?

**One sign.** Represent the mean signed output at a record $y$ by $f(y)\in[-1,1]$ with $f(\Theta y)=-f(y)$. Its mean under $P$ is $\mathbb E_C[af]\le V$. Taking the sign of $a$ attains this bound, with a fair choice on ties. The mean is reversed under $Q$ and zero under every symmetric null. The sign stream is IID, so the previous theorem applies. Its necessity proof uses only the three endpoint hypotheses. Its construction also covers stronger signs. A weaker sign can also be simulated by independently flipping a stronger one.

**Selective reporting.** For even acceptance probability $w(y)\in[0,1]$ with $\mathbb E_C w=r$, the best retained mean is $\mathbb E_C[w|a|]/r$. Moving any accepted mass from a smaller to a larger $|a|$ improves it. Thus the optimal threshold takes the largest values, randomising at a tied boundary. If some symmetric null would never pass the filter, mix in arbitrarily infrequent uniform acceptance with probability $r$ and a fair sign. This preserves $r$ under both alternatives. The strict feasibility margin absorbs the arbitrarily small loss of contrast. A sequence of such thresholds approaches $U$ as $r$ decreases.

**All records.** For a lower bound it suffices to test $P,Q,C$. If $U>0$, start from a binary observation $b=\pm1$ with mean $U,-U,0$ in the three cases. Given $b$, draw a record using the same kernel in every case,

$$
K_b(dy)=\bigl(1+b\,a(y)/U\bigr)\,C(dy).
$$

Both kernels are nonnegative and integrate to one. The three mixtures give exactly $P,Q,C$. Integrating the controller's transitions against these kernels simulates any full-record rule on a binary source without adding states. This proves necessity. Threshold selection just proved sufficiency. It also explains why a continuous sensor with unbounded likelihood ratios can reach three bits even at arbitrarily small nonzero drive. This statement places no bound on time or instrument precision.

As numerical checks, we reconstructed 50 randomly drawn finite pairs and their mixtures, solved 300 selection problems by linear programming, and compared the state thresholds against rational arithmetic at 99 contrasts. The numerical checks complement the proof. They cannot establish it across all sources.

## What thermodynamics can bound

For finite observed divergence let $G(v)=2v\,\operatorname{atanh}(v)$. Reversal implies $D(P\Vert Q)=D(Q\Vert P)$. Averaging these two expressions yields $D=\mathbb E_C G(|a|)$. Convexity and monotonicity give

$$
G(V)\le D\le G(U),\qquad r G(V_r)\le D.
$$

The left inequality is the sharp symmetric divergence bound studied by [Sason](https://arxiv.org/abs/1403.7164). The selection inequality follows by applying Jensen's inequality to the retained fraction and dropping the remaining nonnegative contribution. Since memory decreases in steps as contrast increases, putting $v_D=G^{-1}(D)$ gives

$$
B_{\min}(U)\ \le\ B_{\min}(v_D)\ \le\ B_{\min}(V).
$$

Thus the same mean evidence provides an upper bound on the best full-record memory cost and a lower bound on the cost with compulsory one-bit reporting. For instance, three bits need $z>0.902351\ldots$. At $D=0.549306\ldots$, any successful fixed sign filter with this budget must report fewer than about 20.5% of records. A small retained fraction is necessary in that example. The exact achievable fraction depends on the distribution.

### An explicit physical counterexample to a law based on the mean

Take a homogeneous ring with two resolved jump channels. A fraction $w$ of the jump rate uses a driven channel whose clockwise and anticlockwise rates have ratio $\exp(A)$. The rest uses equal rates. Channel choice and jump sign are independent of the present site. The uniform stationary law and equal escape rates make time reversal exchange the two signs within each channel. These can be thermodynamic jump rates satisfying local detailed balance, with entropy measured in units of $k_B$.

Choose an affinity $A$ with $A\tanh(A/2)\ge D$ and set $w=D/[A\tanh(A/2)]$. Then

$$
V=w\tanh(A/2)=D/A,\qquad U=\tanh(A/2).
$$

As $A$ grows at fixed $D>0$, almost every jump is uninformative. Keeping only the direction eventually needs arbitrarily many bits. The observer that also sees the channel can wait for a driven jump and use three bits. At $A=\ln 3, 8, 64$ and the matched $D$ above the sign budgets are respectively 4, 7 and 10 bits. Hiding the channel from the full observer destroys its advantage and changes the observed divergence. For this family the bound $rG(V_r)\le D$ is tight at $r=w$.

## The price of waiting

Memory is the number of bits the controller can retain at once. The stream can supply much more evidence over time. Write $J$ for the Jensen–Shannon divergence between $P$ and $Q$, measured in bits. By symmetry this equals $D_{\mathrm{KL}}(P\Vert C)/\ln 2$. With equal prior probabilities it is the mutual information between the direction label and one record. Define $N=\max(\mathbb E_P\tau,\mathbb E_Q\tau)$ for stopping time $\tau$ counted in **all** records presented to the sensor. Then even with unlimited memory,

$$
N J\ \ge\ d_2(1-\epsilon\,\Vert\,\epsilon/2)
     \ =\ 4.771261\ldots \quad\text{at } \epsilon=0.05,
$$

where $d_2$ is the binary KL divergence in bits. Under the IID null $C$, at least one of the two directional verdicts has probability at most $\epsilon/2$. Under its own direction it has probability at least $1-\epsilon$. Mapping the stopped record to that event can only decrease KL. The stopped log likelihood is a sum of independent-input increments up to $\tau$. By the stopping identity its expectation in bits under this direction is $J$ times the expected record count. Independent gate randomness contributes zero. If the mean time is infinite, the bound is vacuous for $J>0$.

This adapts a [standard change-of-measure argument](https://jmlr.org/papers/v17/kaufman16a.html) to three verdicts. $NJ$ counts accumulated expected log evidence against the per-record mixture. Stored memory and the mutual information of a single direction label with the entire run are different quantities. The use of Jensen–Shannon divergence for time asymmetry follows [Feng and Crooks](https://doi.org/10.1103/PhysRevLett.101.090602). [Roldán et al.](https://doi.org/10.1103/PhysRevLett.115.250602) studied time to identify the arrow for a binary decision.

In the matched-$D$ comparison the four $J$ values were 0.18872, 0.17476, 0.15946 and 0.06841 bits. The corresponding bounds on $N$ were 25.28, 27.30, 29.92 and 69.74 records. In the two-channel example $J\le w$ bits, so even the best waiting time diverges with $A$ at fixed $D$.

### Information in a single sign

For the optimal fixed sign sensor, the Jensen–Shannon information in one bit of output is

$$
I_{\mathrm{sign}}=1-H_2\bigl((1+V)/2\bigr)
=\frac{V^2}{2\ln 2}+O(V^4),
$$

where $H_2$ is binary entropy in bits. Apply the same stopping argument to the sign stream and combine it with the weak-contrast limit. At 95% reliability,

$$
m_*\sqrt{I_{\mathrm{sign}}}\ \longrightarrow\ 5.590288\ldots,\qquad
N I_{\mathrm{sign}}\ \ge\ 4.771261\ldots .
$$

Thus four times less information per sign roughly doubles the required number of working states, costing about one extra bit. It also quadruples the lower bound on mean sample count. That bound need not be attainable by the memory-minimal controller.

| $V$ | Sign information, bits | Working states | Stored bits | Lower bound on $N$, rounded |
| ---: | ---: | ---: | ---: | ---: |
| 0.20 | 0.029049 | 33 | 6 | 164 |
| 0.10 | 0.007226 | 66 | 7 | 660 |
| 0.05 | 0.001804 | 132 | 8 | 2,645 |
| 0.025 | 0.000451 | 264 | 9 | 10,582 |

The integer calculation gives $m_*\sqrt{I_{\mathrm{sign}}}=5.59066$ at $V=0.0005$. Here the variable $N$ refers to a sign on every record. With selective reporting the time spent waiting for an accepted observation must also be counted.

### A clock changes what is useful

Take the most informative 1% in each direction and the same three-bit rule in the last three systems. The controller has five working states and three verdicts. To cover every symmetric null, with probability $10^{-6}$ we replace the filter by independent 1% acceptance and a fair sign. The table gives model calculations including this baseline. The physical neutral sources are specified below.

| Model | Eventual forward accuracy | Mean forward records | Mean neutral records | Forward and finished by 2,000 |
| --- | ---: | ---: | ---: | ---: |
| Drift | 95.63% | 17,670 | 60,020 | 5.62% |
| Rotating force | 98.67% | 12,480 | 107,400 | 6.99% |
| Two-channel ring | 98.82% | 11,620 | 25,120 | 7.26% |

All three have 95.04% eventual neutral accuracy. For the thermal exchange all nonzero records have equal evidence magnitude. Discarding any fixed fraction symmetrically leaves the four-bit requirement unchanged.

A second example uses only two working states and accepts $|L|\ge8$ with the same small uniform safeguard adjusted to the directional acceptance rate. In the drift model the selected fraction is about $5.87\times10^{-13}$. The predicted forward mean is $8.47\times10^{14}$ records. This is a tail calculation under an ideal Gaussian law. We did not simulate that waiting time. The two examples differ in both threshold and transition rule. Neither minimises duration.

The analytical durations divide mean accepted counts by acceptance probability. Deadline probabilities use a matrix power with transition $(1-q)I+qT$, where $q$ is the probability of acceptance and $T$ includes the absorbing states. In the [notation of the controller](arrow-of-time-memory.md#finite-gates-and-the-whole-range-of-alternatives), the two sets of $(m,c,e,t)$ are $(5,1/16,1/100,3/256)$ and $(2,1,1/512,5/128)$.

## How the physical records were generated

- **Exchange.** Two independent equal-gap levels have excitation probabilities $3/7$ and $1/5$. Swap their occupations and condition on an energy transfer, as in the [thermal control](arrow-of-time-memory.md#a-controlled-physical-model). The directional odds are 3. For a general contrast $v$, replace the first probability by $R/(4+R)$ with $R=(1+v)/(1-v)$. Use equal preparations for the neutral control. Here $D=G(v)$ and $U=V$.
- **Drift.** A constant force in overdamped free diffusion gives independent displacements in disjoint fixed intervals. In noise standard deviations they have law $X\sim N(s,1)$, with $s>0$. Reversal maps $X$ to $-X$. Then $L=2sX$, $V=2\Phi(s)-1$, $D=2s^2$ and $U=1$, where $\Phi$ is the normal CDF. Zero drift gives the neutral control.
- **Rotating force.** Sample a stationary planar Ornstein–Uhlenbeck particle twice, starting with an independent equilibrium-radius draw for each pair. With independent standard two-dimensional Gaussian vectors $X,\eta$, let $Y=\rho J_{90}X+\sqrt{1-\rho^2}\eta$, where $J_{90}$ rotates by a quarter turn and $0<\rho<1$. This is an exact sampling interval of linear damping plus a rotational force, with isotropic noise. Reversal exchanges the positions and changes the sign of the angle in the conditional law. The neutral control uses zero angle at the same damping. The recorded area $X_1Y_2-X_2Y_1$ changes sign.
- **Ring.** Simulate the embedded jumps of the two-channel model above with $A=8$. Keep the sign of a jump on the fair channel as an unbiased tie-breaker. Remove the drive at unchanged channel weights for the neutral control.

For the rotating force put $g=\rho/\sqrt{1-\rho^2}$ and $Z=(X_1Y_2-X_2Y_1)/\sqrt{1-\rho^2}$. The two Gaussian transition densities give $L=2g Z$. Conditional on $r=\|X\|$, $Z$ is normal with mean $gr^2$ and variance $r^2$. Since $r^2$ is chi-squared with two degrees of freedom, $\mathbb E e^{tZ}=1/(1-2gt-t^2)$ near zero. The resulting two exponential tails give

$$
V=\frac{g}{\sqrt{1+g^2}},\qquad D=4g^2,\qquad
P(\pm L\ge t)=\frac{1\pm V}{2}\exp\left[-\frac{(1/V\mp1)t}{2}\right]\quad(t\ge0).
$$

Here $U=1$. For the physical null $P_0(|L|\ge t)=\exp[-t/(2g)]$. The zero-angle and quarter-turn samples use the same calibration of area. Continuous-time trajectories contain more information than these two positions. A single projected coordinate of the stationary Gaussian pair has an exchangeable joint law and thus $V=0$.

## Two checks using published measurements

These are retrospective calculations from published aggregates. Neither experiment ran our controller. Their tables allow tests of what the proposed rule would do under stated assumptions. They do not establish independence.

### Six electrical paths per observation

From the [rates of Singh et al., Table I](https://www.pks.mpg.de/fileadmin/user_upload/MPIPKS/group_pages/BiologicalPhysics/juelicher/publications/2019/ERoEiaEDD2019.pdf#page=11) and the [transcribed CSV](../experiments/round-13/singh-rates.csv), build the embedded jump chain $T_{ij}=q_{ij}/(-q_{ii})$ for $i\ne j$. Start at 00 and take complete first returns to 00. Keep returns of exactly three jumps. The earlier [single-cycle analysis](arrow-of-time-memory.md#a-driven-electronic-device) retained one reversal pair. Here all six paths $00\to i\to j\to00$ with distinct nonzero states $i,j$ are possible. Their probabilities are proportional to $T_{00,i}T_{ij}T_{j,00}$. Reversal exchanges $i,j$.

| Bias, µV | $V$ | $U$ | Bits with one sign | Bits with full path |
| ---: | ---: | ---: | ---: | ---: |
| +90 | 0.36359 | 0.50731 | 5 | 4 |
| +50 | 0.17042 | 0.22973 | 6 | 5 |
| +25 | 0.05794 | 0.06091 | 7 | 7 |
| −25 | 0.17770 | 0.19554 | 6 | 6 |
| −50 | 0.15423 | 0.22516 | 6 | 5 |

Under a time-homogeneous Markov model the successive complete returns are independent by the strong Markov property. In this calculation each voltage has its own forward and reversed path law. Reversing a recorded path does not require equating two experiments at opposite voltages. All 4,096 corners of the printed-rate rounding box at each voltage gave the same bit counts as the central rates. This checks rounding at the corners. Statistical uncertainty in the rates remains. Detecting the return and identifying the route are sensor costs.

### Recorded steps of myosin II

[Buonocore et al., Table 2, p. 7](https://arxiv.org/pdf/q-bio/0504023#page=7) tabulate measured counts of forward and backward steps under three loads. Treating a step sign as one record gives the following point estimates. Conditional on the counts we can also average over every possible ordering without inventing a time trace.

| Load, pN | Forward / backward | Forward share and 95% IID interval | Bits at the point estimate | Four-bit run still pending at last step | Five-bit run still pending |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0–0.5 | 54 / 9 | 85.7% (74.6–93.3%) | 4 | 80.59% | 0.00% |
| 0.5–1 | 40 / 9 | 81.6% (68.0–91.2%) | 4 | 89.18% | 0.13% |
| 1–2 | 29 / 19 | 60.4% (45.3–74.2%) | 6 | 95.52% | 77.85% |

The intervals are exact binomial intervals conditional on the IID model, without a correction for clustering within a motor. In the last row the interval includes half. Those counts cannot exclude a vanishing directional contrast, so the estimate of six bits has no finite upper confidence limit from this interval. A step sign also hides displacement size, internal chemistry and dissipation.

For the last two columns, use the four-bit randomised and five-bit deterministic examples from the [previous study](arrow-of-time-memory.md#the-cost-of-the-last-available-state). If $u_{ij}$ is the distribution after a uniform random ordering of $i$ positive and $j$ negative steps and $T_\pm$ include the verdicts, condition on the last sign to obtain

$$
u_{ij}=\frac{i}{i+j}u_{i-1,j}T_+ + \frac{j}{i+j}u_{i,j-1}T_- .
$$

Omit zero-weight terms, starting at $u_{00}$ equal to the initial distribution. The pending fraction sums the working states. This compares two concrete rules on a short record. It is not a measurement of experimental error rates or the optimal speed at each memory size.

## Where the law breaks

**Temporal correlations.** Let a stationary fair sequence of signs repeat the previous sign with probability $s$. Its entire law is invariant under reversing order and flipping all signs. The four-bit controller calibrated for independence gives the following exact Markov chain predictions, computed on the joint state of the sign and observer.

| Repeat probability | 50% | 55% | 60% | 75% | 90% |
| --- | ---: | ---: | ---: | ---: | ---: |
| False direction | 4.91% | 9.19% | 16.05% | 53.40% | 89.02% |

In the [follow-up on correlated sources](arrow-of-time-limits.md#1-when-the-source-has-memory), we recover the independent guarantee with at most two extra bits for every visible irreducible binary Markov chain. A fixed finite controller pays for unknown persistence in waiting time. The follow-up also constructs two reversible sources with identical adjacent-pair laws and different error rates.

There is a stronger obstruction. For a neutral movie choose forward or reverse **once per movie** with equal probability and then use that source throughout. Its finite-length distributions are invariant under reversal. Every observer succeeding on both directional sources at 95% will report a direction on at least 95% of these neutral movies. No memory budget can satisfy the original error target for this enlarged null. In the theorem the mixture is drawn afresh at each record.

**Sensor saturation.** In the drift example at fixed $D$, clip the displacement to $[-b,b]$. At the positive endpoint, the observed odds become $\Phi(s-b)/\Phi(-s-b)$ because all larger displacements merge. These are the strongest odds since the unclipped likelihood ratio increases with displacement. With only the sign the budget is five bits. With the clipped value and $b=1$ noise standard deviation it is four, and with $b=3$ it is three. Access to an ideal tail is a physical assumption.

**An arrow in the record.** The protocol assumes a known reversal, known laws for the two directions and no leakage of direction from the apparatus. It concerns a statistical arrow in a specified observation. It establishes no general identity between observing a direction, creating entropy and experiencing time. See the [physical scope of Note 26](arrow-of-time-physics.md) for hidden variables, sampling and reversal of the recording procedure.

## Reproduction

[Code](../experiments/round-13/arrow_capacity.py) · [Reference output](../experiments/round-13/arrow-capacity-output.txt) · [Figure generator](../experiments/round-13/plot_capacity.py) · [Commands](../experiments/README.md#round-13)

The runs comprise 240,000 decisions at matched $V$ and 160,000 in the independent sweep. The fixed-$D$ checks use four million additional records. Long waiting times and the reversible correlated control are computed from transition matrices. Published experiments enter only through the specified tables.

The finite-state result uses the [earlier stopping theorem and its literature review](arrow-of-time-memory.md#related-work-and-scope-of-the-proof). The construction above compares statistical experiments by simulating one from another, a standard approach to comparing information. The bounds and calculations here are reproducible claims within a specified model. We have not established priority for them.
