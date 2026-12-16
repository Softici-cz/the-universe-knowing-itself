# Can an arrow outlast the evidence for it?

*The Universe Knowing Itself · [Research note 26](26-arrow-of-time.md) · Correlation, energy and expansion · 16 December 2026*

Two instruments watch a current with long pauses between changes of direction. One knows an upper bound on the mean duration of a pause. The other must use the same finite set of rules however slowly the current changes. They can both reach 95% reliability. As the source slows, the first can get by with a waiting time proportional to the correlation time. **The second needs at least quadratic time.** This difference persists even if we give the second instrument more memory, as long as it remains fixed and finite.

We ask three questions about the observer in [the earlier comparison](arrow-of-time-capacity.md). It has to report forward, neutral or reverse with at most 5% error **in each case**. Forward means the calibrated orientation of a specified physical record. Neutral means a specified reversal-symmetric control. Learning the calibration and discovering a general law of thermodynamics are separate problems.

| Question | Finding | Assumption that matters |
| --- | --- | --- |
| [What if the source remembers?](#1-when-the-source-has-memory) | Four bits suffice with a known bound on persistence. Six suffice with no bound. Hidden states can destroy any uniform guarantee. | We see the Markov state and have fresh independent coins. |
| [What must be dissipated?](#2-where-the-energy-goes) | A bound on the source's entropy production and a separate bound on the work to reset the verdict. | The first needs a physical reversal. The second needs an explicit memory and reset protocol. |
| [Can the supply of evidence run out?](#3-a-finite-supply-of-future-evidence) | With 3 to 1 directional odds, even the complete future record needs a mean of about 47.94 events for three-way identification. | The specified event stream is the only evidence, with the same clock in all three cases. |

![A hidden state defeats the six-bit sampler. Excess work falls with the number of reset stages. Fewer available events lower the accuracy of even a complete-record test.](../experiments/round-13/arrow-limits.svg)

The lines for four and five bits in panel C describe two particular controllers. The green curve there is an upper bound for **every** observer of that stream. Panel B concerns a three-state output register. Each panel varies a different part of the experiment.

## 1. When the source has memory

### A binary current with long runs

The signs $X_i$ record an odd quantity such as a signed displacement. Reversal reverses the order **and** flips every sign. In the order $-,+$, let $\pi=(1-p,p)$ and

$$
P_{xy}=(1-q)\mathbf 1_{x=y}+q\pi_y,\qquad
a=P_{+,-}=q(1-p),\quad b=P_{-,+}=qp .
$$

We use stationary starts and $p=1/4,1/2,3/4$. For $0<q\le 1$ each step refreshes the sign with probability $q$. The lag-$k$ correlation is $(1-q)^k$. Near zero the correlation time in raw steps is $-1/\ln(1-q)\sim 1/q$. At $q=1$ the signs are independent. In the neutral case the repeat probability is $1-q/2$. The numerical checks also include antipersistence where both transition probabilities remain valid.

The two-state chain satisfies ordinary detailed balance. Reversing the order alone leaves its law unchanged. Flipping the odd variable exchanges $p$ and $1-p$. A reversible chain of **even** state labels would pose a different physical question. We assign no heat to this statistical model.

We use the autonomous [FAST controller](arrow-of-time-memory.md#the-cost-of-the-last-available-state) with 13 working states and three absorbing verdicts. There is no clock or external counter. All added persistent sampling states count toward memory. As before, the transition table, its precision, calibration and source of fresh coins are outside this count.

### Unknown persistence costs at most two extra bits

For any irreducible binary Markov source, including unknown $a,b>0$, the following sampler produces independent signs with plus probability $b/(a+b)=p$.

1. Choose a target sign uniformly. Wait for its first occurrence among unread symbols.
2. Read the next symbol. If the sign switched, pass the new sign to the controller. Otherwise leave the controller unchanged.
3. Consume both the target and the tested symbol. Start a fresh attempt at the next unread symbol, unless the controller has stopped.

The target is reached almost surely. By the strong Markov property the next transition has exactly its target row, even after conditioning on the whole past before the attempt. Thus the chances of emitting plus, minus or nothing are $b/2,a/2,1-(a+b)/2$ on **every** attempt. Successive attempt outcomes are independent. Discarding failures gives the stated sign law. Waiting times can depend on the outcome. A time cut can bias the retained sample.

There are two targets and two phases, waiting and testing. An independent-input controller using $m$ working states therefore needs at most $4m+3$ total states after composition. For any calibrated separation $0<v<1$ in the [independent sign theorem](arrow-of-time-capacity.md#one-formula-for-three-observation-rules), the class containing all such binary chains includes the independent cases. Hence its minimum number of bits satisfies

$$
B_{\mathrm{iid}}(v)\le B_{\mathrm{Markov}}(v)
\le \lceil\log_2(4m_*(v)+3)\rceil \le B_{\mathrm{iid}}(v)+2.
$$

Here the alternatives have $p=(1\pm v)/2$ and the null has $p=1/2$. The same sampler works on the separated tails. FAST gives $4\cdot13+3=55$ states, or six bits, at $v=1/2$. **We have not proved six necessary.** The proof counts the bit that remembers the target and the bit that remembers the phase.

| Neutral repeat probability | False direction without sampler | False direction with sampler | Mean raw observations for neutral decision with sampler |
| ---: | ---: | ---: | ---: |
| 35% | 0.47% | 4.91% | 4,292 |
| 50% | 4.91% | 4.91% | 6,045 |
| 75% | 53.40% | 4.91% | 16,120 |
| 90% | 89.02% | 4.91% | 70,523 |
| 98% | 98.12% | 4.91% | 1,360,083 |
| 99.5% | 99.21% | 4.91% | 20,552,372 |

These are absorbing-chain calculations. The sampled forward success is 95.0644% and neutral success 95.0937%. We also simulated 24,000 decisions using geometric waiting times for skipped runs and individual transition and gate draws. At 90% neutral repetition, 95.317% of 6,000 neutral trials were correct, with a binomial standard error of 0.279 percentage points. At the same $q$, 95.017% of 6,000 forward trials were correct. Another check covered 80 asymmetric transition pairs with each fixed starting sign.

### How slow must a fixed observer be?

**Claim.** For the three stationary alternatives above, one time-homogeneous finite-state controller that works for every $0<q\le1$ has mean raw decision time $\Omega(q^{-2})$ in each directional case as $q\to0$. Its states and all transition probabilities must be fixed independently of $q$. The sampler above attains order $q^{-2}$. The constants can depend strongly on the machine.

**Lower bound.** Write $T_x$ for the controller transition on sign $x$, including its absorbing verdicts. After absorption let the sign stream continue to the end of the current run. If that run has switch probability $r$ at each step, the transition of the controller from just before the run through the entire run is

$$
K_x(r)=\sum_{\ell\ge1}r(1-r)^{\ell-1}T_x^\ell
=rT_x[I-(1-r)T_x]^{-1}.
$$

Every entry is a bounded rational function of $r$ for $0<r<1$. Its singularity at zero, if present in this representation, is removable. It has a finite right derivative there. Thus for some finite $C>0$ the maximum row total variation between $K_x(q/4)$ and $K_x(3q/4)$ is at most $Cq$ for both signs at small $q$. This argument includes periodic controllers.

Couple the two directional experiments. Their first signs disagree with probability $1/2$ under maximal coupling. If they agree, the run signs alternate together. At each run couple the next controller states maximally while they still agree. The probability of a new discrepancy is at most $Cq$ conditional on reaching that run together. An absorbed verdict persists to the run boundary. The observer has no separate readout of the length of a run.

Let $R$ be the number of runs entered up to and including the run of the decision, $\tau$ the number of raw observations, and $Y$ the verdict. A union bound over reached runs gives, under either directional law,

$$
0.90\le \mathrm{TV}(\mathcal L_+(Y),\mathcal L_-(Y))
\le 1/2+Cq\,\mathbb E R
\le 1/2+Cq(1+q\,\mathbb E\tau).
$$

The first inequality uses the event of a forward verdict. For the last, each step before stopping has conditional probability at most $q$ of starting a new run at the next observation. This proves the claimed lower bound. Reading an external clock, changing the coins with $q$ or keeping an unbounded run counter breaks the fixed-machine argument.

**Upper bound.** Each sampling attempt costs at most $2+1/\min(a,b)$ raw observations in conditional expectation, and succeeds with probability $q/2$. The expected number of accepted signs required by FAST is independent of $q$. Summing these bounds over reached attempts gives $O(q^{-2})$. Under the neutral law the mean attempt length is exactly $2+1/q$, giving

$$
\mathbb E_0 \tau=(4/q+2/q^2)\times 1007.469\ldots .
$$

We solved the chain twice, once at each raw observation and once at the boundaries of whole runs. The verdict distributions agree to within $3\times10^{-8}$ on the tested grid. For the fixed sampler $q^2\mathbb E_+\tau$ is 1,544.57 at $q=0.1$, 1,315.61 at $0.01$ and 1,295.01 at $0.002$. The largest row distance between the two run kernels divided by $q$ is respectively 1.208, 1.466 and 1.493. These values check the mechanism. The proof supplies the exponent.

### What calibration buys

If a bound $0<q_{\min}\le q\le 1$ is supplied, use an independent coin to retain each raw sign with probability $s$. Skip the others without changing the state. The gaps between retained observations are geometric. The stationary retained chain has the same $p$ and persistence

$$
\rho_{\mathrm{keep}}=\mathbb E[(1-q)^{\mathrm{gap}}]
=\frac{s(1-q)}{q+s(1-q)}.
$$

This tends uniformly to zero as $s$ decreases at fixed $q_{\min}$. On the three specified hypotheses the minimum number of working states is then **exactly the independent minimum**. Necessity follows from $q=1$. Sufficiency follows by continuity of finite absorbing chains at the independent law and the [strict success margins](arrow-of-time-memory.md#a-construction-approaching-the-bound) of the independent construction. Skipping adds no persistent state.

Here is a deliberately conservative quantitative certificate for FAST. Take $s=q_{\min}/8192$, so $\rho_{\mathrm{keep}}\le1/8192$. In the 26 working states of the joint process of current sign and controller, every nonzero transition weight relative to its independent value lies between $1-\rho_{\mathrm{keep}}$ and $1+3\rho_{\mathrm{keep}}$, since each $\pi_y\ge1/4$. The initial law stays the same. In the [forest formula](arrow-of-time-memory.md#why-fewer-states-cannot-work) each product contains 26 edges. The odds of a correct verdict are at least the independent odds times $(8191/8195)^{26}$. Checking this with rational arithmetic gives success at least **95.0045%** in all three cases with four bits.

For a family of observers tuned with $q_{\min}=q$, the mean number of raw observations is the mean retained count divided by $s$. This follows by summing geometric gaps up to the stopping decision, since reaching a gap is determined before it is drawn. The retained count has bounded expectation by continuity and absorption on the compact persistence interval. Hence the mean is $O(1/q)$. The price of this conservative calibration is large. At $q=0.01$ it uses roughly 396 million raw observations in the forward case, versus 13.16 million for the six-bit sampler. The exponent compares sufficiently slow sources. Neither set of gates was optimised for speed.

### An evidence bound that survives correlations

Let $P_d$ be the observation law in direction $d$, and $P_0$ a neutral law. For at least one of the directions, its own verdict occurs with probability at most $0.025$ under $P_0$. Under that direction it occurs with probability at least $0.95$. By the KL chain rule on stopped histories and data processing,

$$
\mathbb E_d\sum_{j=1}^{\tau}
D_2\big(P_d(X_j\mid X_{<j})\Vert P_0(X_j\mid X_{<j})\big)
\ \ge\ d_2(0.95\Vert 0.025)=4.771261\ldots\ \mathrm{bits}.
$$

Here $D_2$ is relative entropy with base-two logarithms, and $d_2$ is its binary version. Independent gate coins can be included in the history and contribute zero. For an unbounded stopping time, pad the stopped record with a common symbol and take increasing finite prefixes. For a passive stream the coins give no extra predictive information conditional on the observed past. The bound uses the **conditional** law at each step. A sum of marginal single-sign informations can count the same evidence repeatedly.

In the stationary example assume the first observation is taken, and compare the three laws at a common $q$. The initial contribution is $J=1-H_2(3/4)$ bits, with $H_2$ binary entropy. Each subsequent contribution is at most $d_{\max}=\max_{u\in\{1/4,3/4\}}d_2(qu\Vert q/2)$. Thus the larger directional mean is at least $1+(4.771261\ldots-J)/d_{\max}$. Since $d_{\max}$ is of order $q$, even an observer with unrestricted memory needs order $1/q$ or more. This matches the exponent of the calibrated family. For related stopping-time analyses see [Roldán et al.](https://doi.org/10.1103/PhysRevLett.115.250602) and [Sethi et al.](https://proceedings.mlr.press/v306/sethi26a.html).

### Identical pairs can hide different physics

Take a stationary hidden sign equally likely to be plus or minus, flipping at every step with probability $\delta$. Each visible sign copies the hidden sign with probability $3/4$ independently given the hidden path. Reversing time and flipping all signs preserves the law. For $0<\delta<1/2$ it is also mixing. Its visible correlation at lag $k\ge1$ is $(1-2\delta)^k/4$.

Compare this source with a fair visible Markov chain having $1-q=(1-2\delta)/4$. **Every adjacent pair has the same probability** under the two models. Applying the identical six-bit observer nevertheless gives the following probabilities of falsely reporting a direction.

| Hidden flip probability | Visible lag-one correlation | Markov control | Hidden control |
| ---: | ---: | ---: | ---: |
| 0.5 | 0 | 4.91% | 4.91% |
| 0.01 | 0.245 | 4.91% | 55.07% |
| 0.001 | 0.2495 | 4.91% | 90.23% |
| 0.00001 | 0.249995 | 4.91% | 95.02% |

There is a general obstruction. Couple the hidden process to one whose initial hidden sign stays fixed. Up to the first hidden flip their observations agree. Any observer that stops almost surely on both independent directional inputs has a finite stopping time $\tau$ on their equal mixture. For a decision after at least one observation, the probability of a flip before that decision is at most $\mathbb E[1-(1-\delta)^{\tau-1}]$, which tends to zero by bounded convergence. The mixture gives a directional verdict with probability at least 95%. So no one observer, **even with unlimited memory**, can also keep false directions below 5% for every positive $\delta$. Each particular positive flip rate may be distinguishable with enough data. A uniform guarantee across unknown rates is the problem.

### More than two states and a measured electronic device

For a visible irreducible Markov chain on $n\ge2$ known states, use the tree sampling identity of [Lovász and Winkler](https://doi.org/10.37236/1209), in the form given by [Aldous and Fill, Corollary 9.18](https://www.stat.berkeley.edu/users/aldous/RWG/Book_Ralph/Ch9.S3.html). This also explains the two-target sampler.

Choose a root uniformly. For each other state $i$ in fixed order, wait for the next unread visit to $i$ and use the following observation as its parent. Keep the root if every vertex reaches it by following parents. Otherwise restart. Each sampled transition has its own row law independent of the previous sampled transitions, by the strong Markov property. The probability of any given rooted tree is $1/n$ times the product of its edge probabilities. Summing over trees gives the stationary root law on acceptance by the Markov chain tree theorem. Waiting for one further fresh transition from the accepted root gives a stationary directed edge. Repeating yields independent edges from one trajectory. No deadline is imposed.

A direct implementation uses at most $2n(1+n+\cdots+n^{n-2})$ modes for the root, partial parent list and waiting or testing phase, plus $2n$ to sample an edge from the root. The final tree check can be part of a transition table. At $n=4$ this gives 176 modes. Costs grow fast with the number of visible states. A known finite memory in the source can also be represented by a chain of observed words if its accessible state set is known. The observer must then pay for maintaining the current word.

We used the [measured rates, Table I of Singh et al.](https://www.pks.mpg.de/fileadmin/user_upload/MPIPKS/group_pages/BiologicalPhysics/juelicher/publications/2019/ERoEiaEDD2019.pdf#page=11) from the [existing transcription](../experiments/round-13/singh-rates.csv). Convert the generator to the embedded jump matrix $T_{ij}=Q_{ij}/(-Q_{ii})$ off the diagonal, with diagonal zero. The stationary distribution $\pi$ here counts jumps. Edge probabilities are $F_{ij}=\pi_iT_{ij}$. Reversal transposes $F$. For each voltage calibrate the emitted sign by the sign of $F_{ij}-F_{ji}$, using a fair coin on ties. The plus probability is $(1+V)/2$ for $V=\tfrac12\sum_{ij}|F_{ij}-F_{ji}|$.

| Bias, µV | Predicted plus | Simulated plus | Raw jumps per accepted edge | Bits for independent signs | Sufficient bits including sampler |
| ---: | ---: | ---: | ---: | ---: | ---: |
| +90 | 53.605% | 53.678% | 43.7 | 7 | 14 |
| +50 | 51.523% | 51.535% | 35.1 | 8 | 16 |
| +25 | 50.890% | 50.795% | 36.0 | 9 | 16 |
| −25 | 51.948% | 52.338% | 35.9 | 8 | 15 |
| −50 | 51.157% | 51.365% | 44.5 | 9 | 16 |

We generated one continuous chain at each voltage, collecting 40,000 accepted edges per chain. The predicted standard error of each plus share is about 0.25 percentage points. All five absolute lag-one correlations of accepted signs were below 0.009. Enumeration of the rooted trees independently reproduced the stationary law. The bit columns use the minimum controller for independent signs and the upper bound $\lceil\log_2(176m_*+3)\rceil$ for this specific construction. They are conditional on the fitted Markov model and exact calibration to the rounded rates. We have no raw traces to test hidden modes. The published apparatus did not run this observer.

## 2. Where the energy goes

A movie of a dissipative event can be replayed many times. Its source paid a thermodynamic cost when the event occurred. A later observer may copy an answer, preserve it, undo a calculation, erase a memory or do all of these. We can bound two of these quantities under explicit assumptions.

### Entropy produced by fresh trials

Return to **independent** records. Let $P$ and $Q$ be interchanged by a reversal involution. Require the observer to handle the independent per-record mixture $C=(P+Q)/2$ as a neutral control. Use natural logarithms for the divergences here. Write $D=D_{\mathrm{KL}}(P\Vert Q)$ and $j=D_{\mathrm{KL}}(P\Vert C)$, the Jensen–Shannon divergence by symmetry. For $N$ the larger mean number of records in the two directions, the stopped-evidence bound gives $Nj\ge4.771261\ldots\ln 2$.

The inequality between Jeffreys and Jensen–Shannon divergences gives $D\ge4j$ in this symmetric case (see [Taneja](https://arxiv.org/abs/math/0501303)). To check the factor, let $z=|dP-dQ|/(dP+dQ)$ using densities on a common support. Under $C$ the integrands for $D$ and $j$ after averaging over reversal are $2z\operatorname{atanh}z$ and $z\operatorname{atanh}z+\tfrac12\ln(1-z^2)$. Their difference with coefficient four is zero at zero and has derivative $2[z/(1-z^2)-\operatorname{atanh}z]\ge0$. At singular endpoints take limits.

If each fresh, independent physical trial produces at least $k_B D$ of mean total entropy in **each** directional experiment, then

$$
\max_{d\in\{+,-\}}\frac{\mathbb E_d\Sigma_{\mathrm{source}}}{k_B}
\ \ge\ ND\ \ge\ 4\ln 2\,d_2(0.95\Vert0.025)=13.2287445\ldots .
$$

Indeed the decision to begin the next trial is made before its entropy increment is drawn. Summing its conditional expectation over the trials begun proves the first step, allowing the increment and the observation in a trial to be dependent. Assume integrable increments and finite mean duration. Individual trajectories can produce less.

The physical premise holds, for example, for independent steps on a homogeneous driven ring with local detailed balance and complete observation of the jump direction. A forward jump produces $k_B\ln 3$ and a backward jump $-k_B\ln 3$ at odds of 3 to 1, with signs exchanged for reversed driving. FAST takes 483.69 jumps on average in a directional run, corresponding to $265.70\,k_B$ in this example. The bound is conservative. See [Parrondo, Van den Broeck and Kawai](https://arxiv.org/abs/0904.1573) for the role of the physical reverse process.

Replaying a stored record, observing a protocol with a time-dependent label, or drawing correlated samples from one trial need not satisfy this premise. The $13.23\,k_B$ figure is a **source entropy** bound for the stated three-way task. It gives no universal energy charge for reading a film.

### Work to clear the observer's verdict

Call the true class $L$ and the final verdict $Y$, and choose each class with probability $1/3$. For the three sign biases of section 1 the absorption probabilities of FAST give the channel below. Both axes run from reverse through neutral to forward.

| True class | Reverse | Neutral | Forward |
| --- | ---: | ---: | ---: |
| Reverse | 0.95064417 | 0.04935495 | 0.00000088 |
| Neutral | 0.02453128 | 0.95093745 | 0.02453128 |
| Forward | 0.00000088 | 0.04935495 | 0.95064417 |

The output distribution is $(0.325059,0.349882,0.325059)$. In bits, $H(Y)=1.584081$, $H(Y\mid L)=0.299601$ and $I(Y;L)=1.284480$. For comparison Fano's inequality gives $I(Y;L)\ge\log_2 3-H_2(0.05)-0.05=1.248566$ bits.

There is a tighter direct bound on **output entropy**. Each output must have probability at least $(1-\epsilon)/3$ from its own correct classifications alone. The most concentrated possible distribution puts all remaining mass on one output. Thus, for the uniform prior,

$$
H(Y)\ge H\left(\frac{1+2\epsilon}{3},\frac{1-\epsilon}{3},\frac{1-\epsilon}{3}\right)
=1.5814115\ldots\ \mathrm{bits}\quad (\epsilon=0.05).
$$

This bound is sharp over confusion matrices. Always report one favoured class correctly and send all allowed errors from the other two to it. We checked all 27 vertices of the three-row constraint set. This optimisation says nothing about whether a particular input stream can realise the extremal channel.

Suppose the verdict occupies a classical register with degenerate logical energies, equivalent internal states, a bath at $T$ and no usable side information. Restore it to one definite ready state at the original energies. The increase of nonequilibrium free energy gives the ideal mean work bound

$$
\langle W_{\mathrm{reset}}\rangle\ge k_BT\ln 2\,H(Y).
$$

For FAST this is $1.098001\,k_BT$ or **$4.548\times10^{-21}$ J at 300 K**. It is the same for the six-bit machine because the final verdict law is the same. The energy to implement the sampler, keep a clock, supply fresh randomness, dispose of intermediate states or operate a reliable device at speed remains unspecified.

With accessible classical information $Z$ retained intact, a conditional reset can use $H(Y\mid Z)$ under the corresponding ideal assumptions. For an exact copy, a reversible controlled permutation restores the verdict register and leaves the copy. Erasing that copy later would require separate accounting. A reversible calculation can similarly keep its inputs, copy the answer and undo its intermediate steps. The decision task alone fixes no positive universal work per recognition. For thermodynamic assumptions see [Sagawa and Ueda](https://doi.org/10.1103/PhysRevLett.102.250602), [Faist et al.](https://doi.org/10.1038/ncomms8669) and the [experimental test of Shannon entropy by Gavrilov et al.](https://arxiv.org/abs/1703.07601).

### Numerical reset experiment

To avoid infinite energy levels, aim for a reset with **0.1% residual error**. Let $w_0$ be the verdict law, $w_K=(0.999,0.0005,0.0005)$, and interpolate their square roots linearly at $K+1$ points, squaring and normalising each vector. Working in units of $k_BT$, instantaneously change the three energies from zero to $-\ln w_0$. At stage $i$ change the levels to $-\ln w_i$ at fixed state, then fully thermalise. The thermalisation kernel draws from $w_i$ regardless of the incoming state and satisfies detailed balance. Finally isolate the register and restore equal energies while keeping its logical state fixed.

With $h$ the entropy in nats, summing the work on these changes gives

$$
\frac{\langle W\rangle}{k_BT}= h(w_0)-h(w_K)+
\sum_{i=1}^{K}D_{\mathrm{KL}}(w_{i-1}\Vert w_i).
$$

The first quench costs $h(w_0)$ on average and the final quench returns $h(w_K)$. Each intermediate change costs the corresponding KL divergence. The slow limit for this **imperfect** reset is $1.089401\,k_BT$. Stage count measures the discretisation of a path with complete equilibration at every stage. It carries no specified laboratory duration.

| Stages | Calculated work in units of $k_BT$ | Simulated mean ± one standard error | Measured reset error in simulation |
| ---: | ---: | ---: | ---: |
| 1 | 5.12189 | 5.13936 ± 0.01126 | 0.102% |
| 4 | 1.65605 | 1.65534 ± 0.00435 | 0.094% |
| 16 | 1.20490 | 1.20393 ± 0.00176 | 0.095% |
| 64 | 1.11706 | 1.11651 ± 0.00106 | 0.094% |
| 256 | 1.09625 | 1.09687 ± 0.00080 | 0.086% |
| 1,024 | 1.09111 | 1.09199 ± 0.00074 | 0.088% |

Each row uses 100,000 independent paths. The simulation samples the initial verdict via the absorption channel. It sums work on energy changes and heat on state changes separately. They agree trajectory by trajectory because the endpoint energies are all zero.

For a **binary laboratory comparison**, [Jun, Gavrilov and Bechhoefer, Table I](https://arxiv.org/pdf/1408.5089#page=4) reported extrapolated work in units of $k_BT$ of $0.71\pm0.03$ for full erasure and $0.05\pm0.03$ for no erasure. The deviations from $\ln 2$ and zero are 0.56 and 1.67 times the quoted uncertainty. This tests the physical scale of erasure in a separate protocol. The three-state results above are numerical experiments.

## 3. A finite supply of future evidence

### What is the observer allowed to see?

In a flat de Sitter example $a(t)=e^{Ht}$ with $H>0$, the largest physical radius from which a signal emitted at $t$ can ever reach a given comoving worldline is

$$
R(t)=a(t)\int_t^\infty \frac{c\,du}{a(u)}=\frac{c}{H}.
$$

Consider a homogeneous population of events in this patch. Give an ideal observer every accessible event emitted after its start, including timestamps. Suppose the total rate per cosmic time is $\lambda(t)=\lambda_0 a(t)^{-\alpha}$ with $\alpha>0$. For instance, a constant rate per comoving volume and a fixed proper horizon volume yield $\alpha=3$. The model assumes a Poisson source. The expected number left at the start is

$$
\nu(t)=\int_t^\infty\lambda(u)\,du=\frac{\lambda(t)}{\alpha H}.
$$

The marks are independent. Their plus probabilities are $(1+v)/2$, $1/2$ and $(1-v)/2$ for forward, neutral and reverse respectively. These alternatives have **the same clock and geometry**. We test the orientation of a local current conditional on the expansion history. A literal reversal of the entire expanding spacetime or a movie with a visibly fading intensity could give other information. We consider that distinction below.

A physical realisation of the marks is a driven ring with both jump rates multiplied by the same positive, decreasing function. The ratios stay fixed. With local detailed balance and homogeneous rates the mean entropy production rate in the driven case is

$$
\dot S_{\mathrm{source}}=k_B\lambda(t)v\ln\frac{1+v}{1-v}>0
$$

for every finite $t$ and $0<v<1$. This is an ensemble statement. With finite $\nu$ a particular patch almost surely has a last event. The entropy generated by a physical mechanism that changes the rates is outside this mark model.

The observation starts without earlier records or incoming messages about the past. No other local clocks, dissipating devices or accessible fields carry information about the tested direction. Even a device with unlimited memory and energy can do no better than an observer given all data from this channel. Any existence claim applies to this restricted observation problem for one specified patch.

### Best possible use of the whole record

Let $N$ be the remaining event count and $K$ the number of plus marks. For fixed $v$ all the label information is in these two counts. Under forward, $K$ and $N-K$ are independent Poisson variables of means $\nu(1+v)/2$ and $\nu(1-v)/2$. Reverse interchanges them. Neutral has equal means $\nu/2$. For the two-direction decision the optimal symmetric test takes the majority with a fair choice on ties. Its accuracy is the probability that a Skellam difference is positive plus half the probability of zero.

For the three-way test, maximise the smallest of the three class accuracies. Symmetrise any rule by mixing it equally with its reflected version, which cannot decrease this minimum. Fold outcomes into cells $(n,k)$ with $k$ now the larger mark count. Let $w=1$ for ties, $2$ otherwise. Write $b_p(k\mid n)$ for a binomial probability. Define

$$
c=w\,\Pr(N=n)b_{1/2}(k\mid n),\qquad
d=\frac w2\,\Pr(N=n)b_{(1+v)/2}(k\mid n).
$$

Choosing neutral on a cell adds $c$ to neutral accuracy. Choosing the majority direction, with fair ties, adds $d$ to each directional accuracy. Among directional choices this maximises the common directional contribution. If the probability of choosing a direction on a cell is $x$, the two accuracies are $\sum dx$ and $1-\sum cx$. Starting with all cells neutral, choose cells in descending order of

$$
\ln(2d/c)=k\ln(1+v)+(n-k)\ln(1-v).
$$

Stop when the two accuracies meet, randomising on the last cell. To see optimality, at any fixed neutral cost $\sum cx$ moving mass to a higher $d/c$ can only help. The resulting directional accuracy increases continuously while neutral accuracy decreases. Their intersection maximises the smaller one. This proves optimality on the finite enumeration. For the infinite experiment take the vanishing-tail limit.

The code discards a common count tail smaller than $1.01\times10^{-13}$ and equalises the two retained success masses. The full optimum differs by at most that tail in probability, apart from floating-point error. We checked the folded solution against independent three-action linear programs on the unfolded outcomes at $\nu=1,10,50$. Their results agree within $2\times10^{-8}$. Larger means cannot hurt because independent thinning of the full record simulates every smaller mean.

| Contrast $v$ | Plus probability under forward | Mean remaining events for binary 95% | Mean for three-way 95% | Necessary three-way mean from KL alone |
| ---: | ---: | ---: | ---: | ---: |
| 0.25 | 62.5% | 42.858 | 204.069 | 104.711 |
| 0.50 | 75% | 10.379 | 47.937 | 25.282 |
| 0.75 | 87.5% | 4.353 | 18.599 | 10.453 |

The last column uses $\nu[1-H_2((1+v)/2)]\ge4.771261\ldots$ from the common clock and the conditional evidence bound. These are thresholds on an **expected count** before the experiment. The realised number is random.

At $v=0.5$ we simulated 100,000 future records per class at each of four means, 1.2 million records in total. At $\nu=47.93655$ the proportions correct were 95.054% in reverse, 95.020% at neutral and 94.950% in forward. The standard error per class there is 0.069 percentage points. At $\nu=10$ the optimum is only 71.39% while the two-way test still manages 94.67%.

### How much earlier does a particular observer lose the signal?

The ideal test is allowed to see the entire future and to know when the record ends. An autonomous controller might wait forever for another event. Count a pending decision as a failure. If $T$ is its transition averaged over a single mark, including absorbing states, the update averaged over a Poisson number of marks is $\exp[\nu(T-I)]$ by the exponential series. Take the smallest probability of reaching the correct verdict across classes.

| Mean count | Complete record | Four bits, FAST | Five bits, deterministic |
| ---: | ---: | ---: | ---: |
| 10 | 71.39% | 0.10% | 0.35% |
| 50 | 95.41% | 5.10% | 37.93% |
| 100 | 99.36% | 9.44% | 77.74% |
| 250 | 99.997% | 21.24% | 95.68% |
| 500 | >99.999% | 37.40% | 95.93% |
| Mean required for 95% | **47.94** | **7,001.30** | **205.81** |

These are the [same two controllers as before](arrow-of-time-memory.md#the-cost-of-the-last-available-state). The large difference includes their gate design and stopping rules. It gives no universal speedup per extra bit. FAST was designed for independent signs with unlimited waiting.

As the patch dilutes, the mean remaining count falls by a factor $e^\alpha$ per e-fold of expansion. If the initial supply exceeds both thresholds, the distance between crossings in $\ln a$ is $\ln(\nu_{\mathrm{controller}}/\nu_{\mathrm{ideal}})/\alpha$. With $\alpha=3$ this is 1.661 e-folds for FAST and 0.486 for the deterministic rule. As a unit conversion only, $H=H_0\sqrt{1-\Omega_m}$ with [Planck base-$\Lambda$CDM values](https://arxiv.org/abs/1807.06209) $H_0=67.4$ km/s/Mpc and $\Omega_m=0.315$ gives $H^{-1}\simeq17.53$ Gyr. These illustrative separations are 29.12 and 8.51 Gyr. We have no measured $\lambda_0$ for this hypothetical source and no predicted date for either crossing.

### When the remaining events are correlated

Keep the common Poisson clock independent of the marks. Now let successive marks follow the stationary chain in section 1 with $v=1/2$ and $0<q\le1$. This changes the information in the stream. We make no entropy assignment to this correlated mark process.

Even granting the observer the hidden flags saying which events refreshed the mark, the only independently informative signs are the first sign if present and every subsequent refresh. Their expected number is

$$
\mathbb E[\mathbf 1_{N>0}+q(N-1)_+]=q\nu+(1-q)(1-e^{-\nu}).
$$

The flags themselves have the same law under all classes. Multiplying this expectation by $1-H_2(3/4)$ must therefore give at least 4.771261 bits for a successful three-way test. The first numerical column below is this necessary bound on $\nu$, valid even for the full record. For the other columns we applied the Poisson matrix exponential to the joint process of the current sign and six-bit sampler with FAST.

| Refresh probability $q$ | Necessary mean from KL | Mean required by this six-bit rule | Required mean times $q^2$ |
| ---: | ---: | ---: | ---: |
| 1 | 25.28 | 42,004 | 42,004 |
| 0.5 | 49.56 | 112,020 | 28,005 |
| 0.2 | 122.41 | 490,105 | 19,604 |
| 0.1 | 243.82 | 1,680,353 | 16,804 |
| 0.05 | 486.64 | 6,161,244 | 15,403 |

The sampler is left on at $q=1$ to keep one fixed rule throughout. Switching it off when independence is known recovers the 7,001-event result above. At $q=0.2$ the same six-bit rule requires about 11.7 times as many events as at $q=1$. At dilution exponent three this moves its cutoff earlier by about 0.82 e-folds.

The quadratic lower bound extends to **every fixed autonomous finite machine that sees only the marks**, with pending runs counted as failures. Extend the stream beyond the random budget $N$. The expected number of runs touched by the first $N$ events is at most $1+q\nu$. With probability at least 0.9 those events fit into $k=\lceil 10(1+q\nu)\rceil$ whole runs by Markov's inequality. If the machine was correct and finished with probability at least 0.95 by $N$ in each direction, it must be correct by the end of $k$ runs with probability at least 0.85 in each. The two verdict laws at that point, allowing a pending outcome, have total variation at least 0.70. The run coupling bounds it above by $1/2+Cqk$. Hence $\nu=\Omega(q^{-2})$.

Conversely, FAST with the sampler has a strictly positive margin above 0.95 in every class. Its mean duration is $O(q^{-2})$. The probability of still waiting after the available events is bounded by $\Pr(N<\nu/2)+\Pr(\tau>\nu/2)$. A sufficiently large constant times $q^{-2}$ for $\nu$ makes both terms together smaller than the margin, by Poisson concentration and Markov's inequality. Thus the exponent is attainable. With calibrated thinning the same reasoning gives order $q^{-1}$, matching the exponent of the bound from the refresh flags.

### If the clock also carries information

For a finite movie played literally backwards the intensity may change with the label. If both directions have the same integrated intensity $\nu$, they still share the identical empty record of probability $e^{-\nu}$. Even perfect discrimination on every nonempty movie gives binary error at least $e^{-\nu}/2$ with equal priors. For three labels sharing this empty probability, the worst error is at least $2e^{-\nu}/3$. Thus a necessary mean for 95% success is $\ln 10$ for two labels or $\ln(2/0.15)$ for three. These weaker bounds allow timestamp information. The 47.94 threshold belongs specifically to the common-clock experiment.

### Infinitely many events may still carry finite information

Let both the rate and contrast vary on a common clock. The Hellinger affinity $B=\int\sqrt{dP_+\,dP_-}$ for the two marked Poisson laws follows from [Leskelä, Theorem 5.3](https://arxiv.org/pdf/2404.00294#page=13). Applying the formula to the two mark intensities gives

$$
A(t)=\int_t^\infty \lambda(u)\big[1-\sqrt{1-v(u)^2}\big]\,du,\qquad
B=e^{-A(t)},\qquad
P_{\mathrm{binary}}^*\le\frac{1+\sqrt{1-e^{-2A(t)}}}{2}.
$$

The last step follows by applying Cauchy–Schwarz to the difference of the two square roots of densities times their sum. For binary 95% one needs $A\ge-\tfrac12\ln(0.19)$. If $A(t)\to0$ no amount of storage restores reliable direction inference from the remaining marks.

For example, use a dimensionless unit rate forever and $v(u)=v_0/(1+u)$ with $v_0=1/2$. There are infinitely many events almost surely, and the mean entropy production rate of the ring stays positive at each finite time. Direct integration and numerical quadrature give

$$
A(0)=\sqrt{1-v_0^2}-1+v_0\arcsin v_0=0.12782479\ldots .
$$

Even the best binary orientation succeeds at most **73.75%** of the time with equal priors. This example separates loss of information from running out of events.

More generally $v^2/2\le 1-\sqrt{1-v^2}\le v^2$. If the **total accessible** rate scales as $a^{-\alpha}$, contrast as $a^{-\beta}$ with $\beta\ge0$, and $a(t)\propto(1+t/t_0)^\gamma$ with $\gamma>0$, the future integral is finite exactly when

$$
\gamma(\alpha+2\beta)>1.
$$

At equality it diverges logarithmically. For divergent $A$ the binary affinity tends to zero as the observation window grows, so the two directions become separable in principle. A locally bound source with persistent nonzero rate and contrast is an immediate counterexample to any inference from expansion alone.

### What follows for a universe?

A statistically directed current can persist while all observers confined to a specified supply of fresh signals fall below a chosen accuracy. An initially available archive, other gradients, observations of the expansion itself or access to a laboratory that makes new records change the experiment. Bound structures need not dilute with the scale factor. The calculation does not establish a universal epoch at which all observers in our universe lose every physical arrow. See [Krauss and Scherrer](https://arxiv.org/abs/0704.0221) on the future loss of cosmological evidence and the [two-branch model](arrow-of-time-cosmology.md) on what a common expansion history can tell us.

## Reproduction and scope

[Commands and versions](../experiments/README.md#round-13) · [Figure generator](../experiments/round-13/plot_limits.py)

| Check | Source | Saved output |
| --- | --- | --- |
| Direct and hidden Markov sources, time scaling and the double dot | [arrow_correlations.py](../experiments/round-13/arrow_correlations.py) | [arrow-correlations-output.txt](../experiments/round-13/arrow-correlations-output.txt) |
| Entropy inequalities, reset trajectories and the binary laboratory comparison | [arrow_energy.py](../experiments/round-13/arrow_energy.py) | [arrow-energy-output.txt](../experiments/round-13/arrow-energy-output.txt) |
| Poisson thresholds, linear programs, finite observers and infinite streams | [arrow_horizon.py](../experiments/round-13/arrow_horizon.py) | [arrow-horizon-output.txt](../experiments/round-13/arrow-horizon-output.txt) |

The code uses fixed seeds and the existing controllers without retuning their internal gates. Numerical tolerances in the scripts guard against implementation errors. Monte Carlo results check the models and algorithms. Experimental inputs are published aggregate measurements. There were no new laboratory or astronomical observations. The results are conditional on the specified models and we make no priority claim.
