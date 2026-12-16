# Does the observer determine the arrow of time?

*Physical scope of [research note 25](25-arrow-of-time.md) · Round 13 · 16 December 2026*

Two analysts can start with the **same measurements**, save equally long records and disagree about whether there is evidence of time asymmetry. This is possible even if neither analyst touches the apparatus. It concerns what their records can reveal. It gives the analysts no control over how much heat the apparatus dissipated.

We tested the distinction against published experimental rates. Choose one counted charge transition from a double dot and show its endpoints in random order. With the published rates at $+90\,\mu\mathrm V$, asking the same binary question at both ends gives 50% accuracy in the stationary reconstruction. Asking about the left charge first and the parity second gives **52.60%**. The result uses published counts per unit residence time. It is a retrospective calculation. The laboratory did not test these classifiers.

A second question has a sharper answer. Can one binary state question per frame retain the full long-run evidence for a direction? On the three-site walk it can if we see every jump. **It cannot for an irreversible stationary finite Markov chain whose entire transition matrix is strictly positive**, even when earlier answers guide later questions. Regular snapshots of an irreducible continuous-time finite chain have this positivity property. Below we prove the restriction, calculate its size and give a case where even the full snapshots lose all evidence of the direction.

[Experimental rates](#one-jump-in-an-electronic-double-dot) · [Proof](#what-changes-when-a-clock-takes-the-pictures) · [Continuous and quantum checks](#a-continuous-position) · [Reproduction](../experiments/README.md#round-13)

## What is general?

Take a path $X$ with forward law $P$. Let $Q$ be the law of the physically appropriate backward experiment **after** aligning its trajectories with forward coordinates. This can require a reversed drive and the correct reversal of velocities, magnetic fields and other time-odd quantities. Let $K(y\mid x)$ be a common recording rule. It can include independent noise, a clock, adaptive queries, forgetting and a final decision. All unrecorded inputs used by the rule must have the same conditional law under both hypotheses.

Write $P_Y=PK$ and $Q_Y=QK$. With equal prior odds, the best possible accuracy is

$$
A_Y^*=\tfrac12(1+\mathrm{TV}(P_Y,Q_Y))\le A_X^*,
\qquad \mathrm{TV}(p,q)=\tfrac12\int |dp-dq|.
$$

The optimal test selects the larger likelihood. A decision made from the record could also be made from the path by running the same recording rule. For relative entropy in nats, applying the chain rule to $(X,Y)$ in both orders gives, for finite $D(P\Vert Q)$,

$$
D(P\Vert Q)-D(P_Y\Vert Q_Y)
=\mathbb E_{P_Y}D(P_{X\mid Y}\Vert Q_{X\mid Y})\ge0 .
$$

This identity gives a precise criterion. All likelihood evidence survives exactly when the path likelihood ratio is determined by the record, up to null sets. Keeping the sign of the log ratio alone can already preserve the best binary **decision**. The magnitude typically still matters for measuring irreversibility. Two different archives of equal length need not preserve equal evidence.

### When can we put entropy units on the result?

In stochastic thermodynamics with appropriate initial ensembles, resolved reservoirs, local detailed balance and the correct reverse dynamics, the path log ratio equals total stochastic entropy production in units of $k_B$. Then

$$
k_B D(P_Y\Vert Q_Y)\le\langle\Delta S_{\mathrm{tot}}\rangle.
$$

This is an ensemble statement. It permits individual trajectories with negative entropy production. It concerns the system and environment covered by the thermodynamic model. It does not generally estimate the change in the system's state entropy. A steady current can dissipate at a constant rate while that entropy stays constant. A measuring device that changes the dynamics must be included in the physical description if its energetic contribution is at issue.

For a stationary experiment whose reversal is an involution exchanging $P$ and $Q$, there is also a lower bound from accuracy alone. If a test has population accuracy $A\ge1/2$, set $v=2A-1$. Then

$$
D(P\Vert Q)\ge v\ln\frac{1+v}{1-v}.
$$

Apply a fair mixture of the test and its reflected version with answers exchanged. The success probabilities in each direction now both equal $A$. The output is a pair of Bernoulli laws with parameters $A$ and $1-A$. Apply the chain rule above. This bounds the divergence of the **original paths**. In [Unifying thermodynamic uncertainty relations, Eq. 20](https://doi.org/10.1088/1367-2630/ab8679) the bound uses total variation. In the twelve-jump example 96.0806% certifies at least 2.94846 nats, while the path calculation gives 6.59167. Chance performance certifies only a zero lower bound.

These results build on [Seifert's stochastic thermodynamics](https://arxiv.org/abs/1205.4176), [Roldán and Parrondo's path treatment](https://arxiv.org/abs/1201.5613) and [work on consistent time reversal with memory](https://doi.org/10.1103/gwf7-6kvr). In an independent laboratory example, [Mehl and colleagues](https://doi.org/10.1103/PhysRevLett.108.220601) studied how hiding one of two driven colloids changes the inferred fluctuations.

### A false positive at equilibrium

The state of an equilibrium two-state system is redrawn independently at each tick with probabilities 0.9 and 0.1. It satisfies detailed balance. Ask “state 0?” at tick zero and “state 1?” at tick one. The two bits have probabilities 0.9 and 0.1 of being one. Playing the tape backwards exchanges them, so the two tapes can be classified with **90%** accuracy. Reversing the original two states and asking the same questions in the same order gives **50%**.

The first classifier detects the order of the questions. To replace recording the reversed path by reversing an existing record, one needs the two operations to agree in law. A sufficient condition for a deterministic observation is $K(\Theta X)=\Theta_Y K(X)$. [Dieball and Godec](https://arxiv.org/abs/2412.02675) discuss the pitfalls. The rotating probe in note 25 gives the opposite failure, where reversing the tape hides a real signal.

## One jump in an electronic double dot

[Singh et al., Physical Review B 99, 115422 (2019)](https://doi.org/10.1103/PhysRevB.99.115422) recorded the two island charges $00,01,10,11$. We extracted the twelve off-diagonal rates at each of five voltages from [Table I](https://www.pks.mpg.de/fileadmin/user_upload/MPIPKS/group_pages/BiologicalPhysics/juelicher/publications/2019/ERoEiaEDD2019.pdf#page=11). Each voltage represents at least an hour of observations. The [data file](../experiments/round-13/singh-rates.csv) uses the source state first. For example, the first pair is $00\to01$ and its reverse. The final eight columns are comparison values from Tables I and II.

Select a jump uniformly **by count**, give it a fair chance of being shown backwards and perform both readouts offline. This choice assumes that the event has already been located. It is a two-frame exercise without waiting times. In the stationary reconstruction solve $\pi G=0$, where $G$ is the row generator from the rates. For $i\ne j$ put

$$
\nu=\sum_{i\ne j}\pi_i G_{ij},\qquad
F_{ij}=\pi_i G_{ij}/\nu,\qquad F_{ii}=0 .
$$

The reversed pair law is $F^\mathsf T$. The prescription also follows from the count identity $G_{ij}=N_{ij}/\tau_i$ in Appendix D, with residence time $\tau_i$, after balancing incoming and outgoing counts. This pair calculation needs no assumption of independent successive jumps.

**Same bit.** The row and column sums of $F$ agree at each site. For any one fixed binary function applied to both states, the probability of 01 therefore equals that of 10. The entire two-bit law is invariant to reversal. Longer binary sequences can still be asymmetric.

**Different bits.** Let $L$ be the left charge and $B$ be the parity of the two charges, one when they differ. Record $L$ of the first frame and $B$ of the second. For positive voltage guess forward if they disagree, and for negative voltage guess forward if they agree. A single final bit comparing the two answers stores this decision. An observer with access to the same pair who saves only whether the two left charges differ will always be at chance, even without stationarity. Both use a one-bit final memory.

For two functions $f,g$ viewed as column vectors, the forward-minus-reverse difference for outcome 11 is $d=f^\mathsf T(F-F^\mathsf T)g$. Equal marginals under both hypotheses force the other three differences to be $d,-d,-d$. The optimal accuracy is $1/2+|d|$. We tried all seven nonconstant binary questions up to complements at each end. The parity can be computed offline from both charge readings. This keeps the bit count fixed without assuming equally simple hardware. The choice of $L,B$ and the voltage convention were exploratory.

| Bias in µV | Same question | Left then parity | Best of 49 pairs | Full endpoint states | Jump KL rate in nats/s |
| ---: | ---: | ---: | ---: | ---: | ---: |
| +90 | 50% | 52.5954% | 52.5954% | 53.6049% | 5.0978 |
| +50 | 50% | 51.0280% | 51.0280% | 51.5233% | 1.3710 |
| +25 | 50% | 50.6010% | 50.6010% | 50.8903% | 0.1571 |
| −25 | 50% | 51.3102% | 51.3102% | 51.9476% | 0.6437 |
| −50 | 50% | 50.7109% | 50.8016% | 51.1571% | 1.2877 |

The last column is $\nu D(F\Vert F^\mathsf T)$, the trajectory KL rate of the fitted stationary jump model. The paper explicitly reports detector back-action and a failure of the simple local detailed balance relation for the **averaged** rates and heat exchanges in Appendix C. We cannot convert this column directly into the complete apparatus heat divided by the electron temperature.

### Checking the numbers

The reconstructed stationary fluxes reproduce all ten printed absolute cycle affinities and 29 of 30 absolute jump entropy increments after rounding. For $00\to11$ at $-25\,\mu\mathrm V$ the reconstructed magnitude is 0.059792, while [Table II](https://www.pks.mpg.de/fileadmin/user_upload/MPIPKS/group_pages/BiologicalPhysics/juelicher/publications/2019/ERoEiaEDD2019.pdf#page=13) reports 0.07. Allowing each printed rate to vary by 0.005 Hz gives a range of 0.054192 to 0.065389 for this increment. Rounding can explain the discrepancy. Empirical residence fractions may also differ from the stationary solution.

To check the range we evaluated all $2^{12}$ corners. By the [Markov chain tree theorem](https://arxiv.org/abs/1603.09017), the stationary weight at $i$ is proportional to a sum of products of rates over trees directed towards $i$. No outgoing rate from $i$ occurs. Multiplying by $G_{ij}$ still gives a polynomial affine in each rate separately. The ratio of opposite fluxes is therefore fractional linear in each coordinate with positive denominator. Its extrema occur at corners.

**Endpoint sensitivity.** We also allowed up to one net crossing of each set of states per 15-second trace, consistent with the acquisition blocks described in the paper. Write $y_{ij}=N_{ij}/N$ and $x_i=\tau_i/N$, with $N$ the total count. For every set $C$ of states we imposed

$$
\begin{aligned}
(G_{ij}-0.005)x_i&\le y_{ij}\le(G_{ij}+0.005)x_i,\qquad i\ne j,\\
\left|\sum_{i\in C,\ j\notin C}(y_{ij}-y_{ji})\right|
 &\le \frac{\sum_i x_i}{15\,\mathrm s},\qquad \sum_{i\ne j}y_{ij}=1 .
\end{aligned}
$$

Here $G_{ij}$ is in Hz. The constraints assume pooled counts and residence times, full 15-second blocks and rounding to the nearest 0.01 Hz. Minimize and maximize the fixed decision's expected success over these nonnegative variables by linear programming. At +90 µV it lies between **52.574% and 52.617%**. A fixed binary question at both ends gives at most **50.017%** under the same allowances. All five intervals for the mixed questions clear the corresponding fixed-question ceilings.

These are sensitivity bounds for the published aggregate counts. They do not address statistical fluctuations across new trials, calibration errors, missed jumps or the choice of questions after seeing the rates. The tables share the same underlying measurements. We used the published tables, so the results do not include a held-out test on raw traces. A replication could freeze the decision rule, hold out whole experimental blocks and compare paired success rates across blocks before inspecting the outcomes.

## What changes when a clock takes the pictures?

A jump-triggered camera in note 25 always sees the particle move exactly once between frames. A clock-triggered camera can see no jump, one jump or many. The distinction matters even with perfect optics. See also [Stroboscopic measurements in Markov networks](https://arxiv.org/abs/2412.15642) for the separate task of fitting a generator from a sampled transition matrix. Knowing a generator can predict dissipation even when individual movies carry very little directional evidence.

### A bound for adaptive questions

**Assumptions.** A finite stationary first-order Markov chain has strictly positive transition probabilities $P_{ij}$ and stationary probabilities $\pi_i$. The states are even under reversal. We compare this chain with its stationary reversal $Q_{ij}=\pi_jP_{ji}/\pi_i$. An observer asks one question about the current state at each tick. The question can depend on the tick, all previous **answers** and independent randomness. The observer has no separate memory of unreported states, access to transitions, feedback on the system or future information. Take natural logarithms and set

$$
a_{ij}=\ln(P_{ij}/Q_{ij})=-a_{ji},\qquad
d=\sum_{ij}\pi_i P_{ij}a_{ij}.
$$

Over $n$ steps the full divergence is $nd$. For each two-step segment with endpoints $i,k$, the forward and reverse conditional laws for the missing middle site $j$ are

$$
u_j=\frac{P_{ij}P_{jk}}{(P^2)_{ik}},\qquad
v_j=\frac{Q_{ij}Q_{jk}}{(Q^2)_{ik}}.
$$

For a question $f$ let $f_*u$ denote the answer distribution under $u$ and define

$$
\begin{aligned}
L_{ik}(f)&=D(u\Vert v)-D(f_*u\Vert f_*v),\\
\delta&=\sum_i\pi_i\min_f\sum_k(P^2)_{ik}L_{ik}(f).
\end{aligned}
$$

The minimum ranges over every allowed state map with the specified number of output symbols. The observer may adapt to the past and still obeys

$$
\boxed{D(P_Y\Vert Q_Y)\le nd-\lfloor n/2\rfloor\delta.}
$$

**Proof.** Give the decoder every even-indexed state for free, plus the final state if needed. This can only increase the recorded divergence. Given those states, the intervening odd sites in complete pairs of steps are independent under each path law. Fix the observer's random seed and the complete answer string. The masks used at each frame are now fixed, even for an adaptive observer. Consistency with the string only restricts each odd state to its own mask. Thus the remaining conditional divergence is a sum over odd sites.

For each site average over the answer given its two neighbours and the prefix of earlier answers. The conditional loss is exactly $L_{ik}(f)$. Given the left endpoint $i$ and this prefix, the next right endpoint still has law $(P^2)_{ik}$. The question must be chosen before seeing that endpoint. This explains why the minimum is outside the sum over $k$. Average over $i$ and sum over complete pairs. Revealing an independent seed to the decoder also cannot decrease its evidence. This proves the inequality.

**When is the loss strictly positive?** Group sites $j,l$ into the same class if $a_{jk}-a_{lk}$ is constant over all $k$. These are rows equal up to an additive constant. For any fixed $i$, merging $j,l$ loses nothing for every $k$ precisely if

$$
a_{ij}+a_{jk}=a_{il}+a_{lk}\quad\text{for every }k.
$$

Indeed the two sides are the unnormalized log ratios of the two possible bridges. The condition is equivalent to membership in the same class, by antisymmetry and evaluation at $k=i$. All endpoints and middle states have positive weight. A question with fewer symbols than classes must therefore incur strictly positive average loss for each $i$. There are finitely many maps, so $\delta>0$.

Conversely, let $r(j)$ be a representative of the class of $j$, and put $\phi_j=a_{j,r(j)}$. If we save the class at every step then

$$
a_{ij}=\phi_i+a_{r(i),r(j)}-\phi_j .
$$

In a path sum only $\phi_{\mathrm{first}}-\phi_{\mathrm{last}}$ is hidden. Compatible log ratios vary by at most $2(\max\phi-\min\phi)$, independent of path length. The log ratio of a record lies between those extremes. Saving the class thus retains the entire asymptotic divergence rate.

With only one or two classes the representative term is itself a difference of potentials, since it is antisymmetric on at most two sites. A difference of potentials has zero stationary mean. Consequently **every irreversible chain under these assumptions needs at least three symbols** to preserve its full divergence rate. This leaves room for a binary observer to classify long movies extremely well. It also leaves room for a device that sees the whole path and only stores a final decision.

### Testing the theorem on the original ring

Use continuous-time clockwise and counterclockwise rates $3/4$ and $1/4$ per time unit. Their sum is one. The jump chain has a zero diagonal, so the theorem does not apply to its event record. Exponential holding times have the same law in both directions. The mean log ratio rate is $(3/4-1/4)\ln3=0.549306$ nats per time unit. In an isothermal driven ring satisfying local detailed balance this is also the entropy production rate in units of $k_B$.

At any fixed spacing $\Delta>0$ the sampled matrix $P=\exp(G\Delta)$ is strictly positive. Compare the KL rates below. The third column is an upper bound $[d-\delta/2]/\Delta$ for any allowed binary scheme over an even number of steps. For the last two columns the observer rotates by one site per picture over twelve intervals. The total time varies across rows.

| Clock spacing | Full snapshots | Binary upper bound | Rotating probe | Rotating accuracy |
| ---: | ---: | ---: | ---: | ---: |
| 0.01 | 0.535821 | 0.529498 | 0.446675 | 52.47% |
| 0.10 | 0.428588 | 0.383332 | 0.270034 | 63.59% |
| 0.25 | 0.295570 | 0.234702 | 0.139331 | 66.79% |
| 0.50 | 0.158727 | 0.111955 | 0.060856 | 65.97% |
| 1.00 | 0.044591 | 0.028829 | 0.015696 | 61.75% |
| 2.00 | 0.002977 | 0.001882 | 0.001098 | 54.50% |

At spacing one, twelve intervals span the **mean** duration of twelve jumps. The actual jump count is random. The event-triggered accuracy was 96.08%. At $\Delta=4\pi/\sqrt3$ even the full snapshots are reversible. The generator's two nonzero eigenvalues are $-3/2\pm i\sqrt3/4$. The two corresponding eigenvalues of the sampled matrix coincide and the circulant matrix is symmetric. The driving and dissipation persist.

**Applying a clock to the double dot.** If the printed mean rates describe a homogeneous continuous-time Markov chain, at +90 µV and 5 ms spacing the predicted path KL rates fall from 5.098 nats/s with all jumps to 0.416 with all four states at each clock tick. The binary upper bound is 0.296. Alternating the left charge with the parity over thirteen frames gives 0.121 nats/s and 52.33% accuracy. Watching the left charge alone gives 50.0007%. These are predictions conditional on the extra model, separate from the single-jump count calculation. The published paper reports time variation of the rates.

## A continuous position

Consider a planar overdamped particle in an isothermal trap driven by a nonconservative torque. The two positions are even under reversal. Take the Langevin model

$$
dX=(-\lambda I+\omega J)X\,dt+\sqrt{2D_0}\,dW,\qquad
J(x,y)=(-y,x),\qquad \lambda,D_0>0 .
$$

Here $D_0$ is the diffusion coefficient. The stationary covariance is $(D_0/\lambda)I$. The stationary current divided by the density is $\omega JX$, giving $\langle|\omega JX|^2\rangle/D_0=2\omega^2/\lambda$ in units of $k_B$ per time. See [Godrèche and Luck](https://arxiv.org/abs/1807.00694) for the general Gaussian dynamics.

Every fixed scalar linear projection yields a stationary real Gaussian process with an even autocovariance. Its whole path law is reversible. An arbitrarily precise archive of that projection gives exactly 50%. This loss survives taking any function of that archive with the same rule in both directions.

Now store the sign of the first coordinate at time zero and of the second at $\Delta$. Write $r=e^{-\lambda\Delta}$ and $\theta=\omega\Delta$. Their underlying correlation is $r\sin\theta$ in one direction and the negative in the other. The [Gaussian quadrant formula](https://arxiv.org/abs/0912.2816) and the Gaussian transition law give

$$
A^*_{\mathrm{signs}}=\frac12+\frac{|\arcsin(r\sin\theta)|}{\pi},\qquad
D_{\mathrm{full\ pair}}=\frac{4r^2\sin^2\theta}{1-r^2}.
$$

For the second formula the two conditional means are rotations by opposite angles times $r$, with the same covariance $(D_0/\lambda)(1-r^2)I$. Average their squared separation in units of twice that covariance.

At $\lambda=D_0=1$, $\omega=2$, $\Delta=0.5$, two signs give **67.05%** accuracy. A check on 250,000 independent Gaussian pairs gave 66.87% with a standard error of 0.094 percentage points. At $\Delta=\pi/2$ even the full sampled positions carry zero evidence, with continuous entropy production still $8k_B$ per unit time. This is a solved model and a simulation.

## A quantum distinction without heat production

For two specified density matrices with equal prior odds, the [Holevo–Helstrom theorem](https://cs.uwaterloo.ca/~watrous/TQI/TQI.double.pdf#page=68) gives $A^*=1/2+\|\rho_+-\rho_-\|_1/4$. A common quantum channel cannot improve this accuracy, since a measurement after the channel can be performed as a measurement on the input. Intervening measurements on a running quantum process can change its future. Such interventions require their own dynamical model.

Consider two resonant qubits in an isolated exchange. Start with probabilities 0.9 and 0.1 for $|10\rangle$ and $|01\rangle$. Write $X,Y$ for Pauli matrices and let

$$
U_\pm=\exp\left[\mp i\frac\pi4\frac{X\otimes X+Y\otimes Y}{2}\right].
$$

The two outputs are complex conjugates in this basis. They have identical joint energy distributions, and each individual qubit is maximally mixed. Either local state or both output energies give 50%. The product of an $X$ measurement on the first qubit and a $Y$ measurement on the second has mean $-0.8$ or $+0.8$ for the two operations. Its sign reaches the optimal **90%**. This assumes a common phase reference. Total energy and the joint von Neumann entropy remain unchanged. The bit identifies the orientation of a coherent operation. No heat bath is needed. [Micadei et al.](https://doi.org/10.1038/s41467-019-10333-7) experimentally studied a different question about correlations and heat flow.

## Does the thermodynamic arrow have to follow expansion?

Take the same two internally equilibrated gases as in [note 25](25-arrow-of-time.md). Fix one orientation of proper time, including through contraction, and let ordinary internal heat transfer act with $\gamma>0$. The first law gives

$$
\dot S_{\mathrm{gas}}=C_V\gamma\frac{(T_1-T_2)^2}{T_1T_2}>0
\qquad (T_1\ne T_2).
$$

There is no sign of $H$ in this source. In a contracting interval $H<0$ it yields $H\dot S_{\mathrm{gas}}<0$. In an expanding interval without exchange the gas entropy can stay constant. The [symmetric cosmology](arrow-of-time-cosmology.md) imposes relaxation outwards on each branch. The inequality there follows from that assumption. Neither the expansion history nor the observer's memory supplies it. See also a [recollapsing model with growing field entropy](https://arxiv.org/abs/gr-qc/9912114).

**Conclusion.** The observer can lose evidence, sometimes all of it. A common passive record cannot manufacture a difference between two identical path laws. The amount of evidence retained depends on the dynamics, the observation schedule and the stored correlations. These results establish no universal equivalence between the direction of heat flow, a quantum phase, psychological time and cosmic expansion.

[Research note 25](25-arrow-of-time.md) · [Sampling checks](../experiments/round-13/sampling.py) · [Experimental rate analysis](../experiments/round-13/double_dot.py) · [Reproduction and outputs](../experiments/README.md#round-13) · [CC BY-SA 4.0](../LICENSE)
