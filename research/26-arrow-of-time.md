# Can an Observer Discover the Arrow of Time with One Bit?

*The Universe Knowing Itself · Research note 26 · Round 13 · 16 December 2026*

A particle moves around three sites on a ring. You are given a film that may have been reversed. You can save one yes-or-no answer per frame. Watching one site forever gives exactly a coin flip's chance of choosing the right direction. Watching sites 0, 1, 2 in turn gives **96.08%** after twelve steps. In twelve steps both observers save thirteen bits, including the first frame.

There is a catch. Run the second observer's saved bits backwards and even that observer cannot detect the reversal. It matters whether we reverse the film **before or after** choosing what to record.

[Try the offline experiment](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/round-13/arrow-of-time.html) · [English / Česky source](../experiments/round-13/arrow-of-time.html) · [Reproduce the results](../experiments/README.md#round-13) · [Expansion and BAO](arrow-of-time-cosmology.md) · [Physical scope and measured rates](arrow-of-time-physics.md) · [Memory and the second law](arrow-of-time-memory.md)

Here a bit means a yes-or-no answer. We count how often we ask, what reference we need and what we save. A single final decision can conceal considerable work.

| Question | What the observer receives | Result under the assumptions below |
| --- | --- | --- |
| Can it infer an increase of entropy without measuring an absolute temperature? | Comparisons from two probes and the relative expansion | An exact entropy identity, an unbiased estimator and a failure case |
| How little must it keep to distinguish opposite histories? | Two oscillator outputs with a common phase reference | All energy readings give 50%. One suitably chosen bit per pair gives 95.11% after nine pairs. |
| Can the visible arrow depend on which information survives? | One state question per frame of a random walk | A fixed question loses every trace of direction. A rotating question preserves the full long-run rate of directional evidence if every jump is observed in this model. |

In this film the camera captures **every jump**. The [physical follow-up](arrow-of-time-physics.md) shows why regular clock sampling changes the conclusion. With the same mean interval between pictures, accuracy falls from 96.08% to 61.75% in a continuous-time version. A separate calculation uses published charge transitions in an electronic double dot.

How much memory must the observer carry between observations? In a [separate heat exchange experiment](arrow-of-time-memory.md) it must stop on its own and choose between equal odds and either direction favoured by at least three to one. For independent equal-sized transfers, the minimum at 95% reliability in each case is **four bits with fresh randomness or five bits without it**, including the final verdict. The sensor identifies the hotter side. Resolving arbitrarily weak currents requires unbounded memory under these rules. The [comparison with earlier work](arrow-of-time-memory.md#related-work-and-scope-of-the-proof) explains the connection to three-hypothesis tests studied in 1978.

Can one memory law cover several physical systems? Our [comparison across four systems](arrow-of-time-capacity.md) holds the mean log evidence for time reversal fixed. When the sensor reports one sign per record, the required memory ranges from four to seven bits. Matching the distinguishability of single records brings the four systems onto a common response curve. The study also tests what happens when the source has memory of its own.

What if the source keeps repeating itself? The [study of correlations, energy and expansion](arrow-of-time-limits.md) shows how a finite observer can recover independent samples. In one reversible control this reduces false reports of a direction from 89.02% to 4.91%. The same study measures the cost of clearing the verdict in a model of thermal memory and asks how much evidence a diluting universe could still provide.

For the film we also find the shortest observation time. Even an observer that redesigns its question after every answer needs **ten steps** to reach 95% accuracy.

The first experiment infers a change in the entropy of two gases. The second classifies the orientation of a reversible operation. The third compares probability laws for a movie and its reversal. Confusing these tasks would make the conclusion much stronger than the evidence.

## 1. Can a thermometer that only compares reveal an arrow?

### A test with the clock hidden

Seal two gases in a fixed volume. The two heat capacities are equal and constant. Initially the hotter gas has three times the temperature of the colder one. After thermal contact they have the same temperature. We receive the two snapshots in random order, with equal prior odds.

At each snapshot take fresh independent readings of two weak classical harmonic probes, one at each temperature. Record $Z=1$ if the first probe's energy exceeds the second's. A thermal oscillator has an exponential energy distribution with mean $k_B T$ (integrate the circular Gaussian in phase space over its angle, as in [Baez's treatment of the oscillator](https://math.ucr.edu/home/baez/what_is_entropy.pdf)). Integrating the two independent densities gives

$$
P=\Pr(Z=1)=\frac{T_1}{T_1+T_2}.
$$

We label the initially hotter gas 1. Before contact $P=3/4$, after contact $P=1/2$. Choose the snapshot with more ones as earlier. For counts $i,j$ the likelihood ratio for the two orders is $3^{i-j}$, so this is optimal. Split ties evenly. With $m$ comparisons at **each** snapshot the success probability is

$$
\frac{1}{8^m}\sum_{i=0}^m {m\choose i}3^i
\left(\sum_{j=0}^{i-1}{m\choose j}+\frac12{m\choose i}\right).
$$

It first reaches 95% at $m=20$ (95.0883%, versus 94.6410% at 19). Equal heat capacities give a common final temperature twice the initial lower temperature. The two gases gain $C_V\ln(4/3)$ in entropy, where $C_V$ is the heat capacity of **one** gas. No absolute scale or clock reading enters this order test. The observer knows which process was run. Without the preparation and isolation assumptions, a change in the ratio need not mean relaxation.

### When the volume changes

Now start a separate experiment. Let $a$ be a scale factor, $V\propto a^3$ and $N=\ln(a/a_b)$. Model two gases in this volume with constant particle numbers and equal heat capacities. Each gas remains in internal equilibrium. Their thermal energies are $C_VT_i$ and their pressures satisfy $p_i V=\nu_i C_V T_i/3$ with $\nu_1=1,\ \nu_2=2$. These idealizations describe a classical ultrarelativistic gas with conserved particle number and a monatomic nonrelativistic gas. They cool at different rates. See [Zimdahl](https://arxiv.org/abs/astro-ph/9602128) for the broader two-fluid problem.

Choose an oriented time $u$, write primes for its derivatives and let $h=N'$. The only heat exchange is internal, at rate $C_V\gamma(T_1-T_2)$ with $\gamma\ge0$. The first law gives

$$
T_1'=-hT_1-\gamma(T_1-T_2),\qquad
T_2'=-2hT_2+\gamma(T_1-T_2).
$$

Start both at $T_b>0$. With $S=S_1+S_2$ and $q=2P-1=(T_1-T_2)/(T_1+T_2)$,

$$
\frac{S-S_b}{C_V}=\ln\frac{T_1T_2}{T_b^2}+3N,\qquad
\frac{S'}{C_V}=\frac{4\gamma q^2}{1-q^2},\qquad
q'=\frac{h}{2}(1-q^2)-2\gamma q .
$$

Eliminate the unknown heat transfer rate. This gives $S'/C_V=hq+[\ln(1-q^2)]'$. Over a monotone expansion from $N=0$ to $N=L$,

$$
\boxed{\frac{\Delta S}{C_V}=\int_0^L [2P(N)-1]\,dN+\ln[4P_L(1-P_L)] .}
$$

For other starting temperatures subtract $\ln[4P_0(1-P_0)]$ as well. If the gases never exchange heat, $q=\tanh(N/2)$ and the two terms cancel exactly. Expansion alone can leave this entropy unchanged.

For two time-symmetric branches take $u=|t|$, $a(-t)=a(t)$, expanding away from a nonzero minimum. If the relaxation law holds outwards on each branch, $H=d\ln a/dt$ and $\dot S=dS/dt$ satisfy

$$
H\dot S= C_V h\gamma\frac{(T_1-T_2)^2}{T_1T_2}\ge 0.
$$

We **assumed** the orientation of relaxation at the common boundary. An even scale factor does not force that assumption. An observer restricted to the same $a$ and $P$ on either branch cannot name the sign of the outside coordinate $t$. The [companion calculation](arrow-of-time-cosmology.md) derives two different powers of time near the minimum, includes gravitational feedback and tests two expansion laws against the data from [note 05](05-does-humanity-already-have-enough-data.md).

### Two histories with the same final answer

Hold the expansion fixed and let $A=a/a_b$ grow from 1 to 4. Free cooling multiplies $T_1/T_2$ by the expansion factor. An ideal short contact at fixed volume conserves $T_1+T_2$ and multiplies $q$ by $\lambda=\exp(-2\int\gamma\,du)$. Its entropy gain in units of $C_V$ is $\ln[(1-q_{\mathrm{after}}^2)/(1-q_{\mathrm{before}}^2)]$.

| History | Contact | Change of $q$ at contact | $P$ at $A=2$ after any contact | Final $P$ | $\Delta S/C_V$ |
| --- | --- | --- | ---: | ---: | ---: |
| A | $A=2,\ \lambda=3/5$ | $1/3\to1/5$ | 3/5 | 3/4 | $\ln(27/25)=0.076961$ |
| B | $A=4,\ \lambda=5/6$ | $3/5\to1/2$ | 2/3 | 3/4 | $\ln(75/64)=0.158605$ |

Even an infinite archive of independent final comparisons cannot distinguish them. Their absolute final temperatures differ. As in [note 19](19-matching-snapshots.md), the ambiguity belongs to a specified archive.

There is a sharp limit on what the final ratio can hide. For expansion, $0\le q\le\tanh(N/2)$ follows from the differential equation. Thus

$$
0\le\frac{\Delta S}{C_V}\le\ln[(1-q_L^2)\cosh^2(L/2)] .
$$

A final contact after free cooling attains the upper bound. History B does this. The lower bound is approached by keeping the temperatures arbitrarily close until $N=L-2\,\mathrm{artanh}(q_L)$ and cooling freely afterwards. These limits allow arbitrarily strong contact.

### One bit and a waiting time

[Note 18](18-four-constants.md) kept a duration and one bit. Here we keep the same two kinds of entries. The duration has no fixed upper bound.

1. Choose $N$ uniformly in $[0,L]$. Keep one comparison $Z$ there. Uniform sampling in clock time generally gives a different answer.
2. At the final state draw independent comparisons until the first change. Keep the length $K$ of the initial run. For 1110, $K=3$. The fourth reading is paid for.
3. Score the trial with the harmonic number $H_K=\sum_{j=1}^K 1/j$.

$$
Y=L(2Z-1)+\ln 4-H_K,\qquad \mathbb E Y=\Delta S/C_V .
$$

Indeed $\Pr(K\ge j)=P_L^j+(1-P_L)^j$, so $\mathbb E H_K=-\ln[P_L(1-P_L)]$. The first term estimates the integral. The expected number of readings, including the interior bit, is $2+\mathbb E K=1/[P_L(1-P_L)]$, or $16/3$ for either history. A single score may be negative. This is an application of [inverse binomial sampling](https://arxiv.org/abs/2001.03985).

The unbounded run has a purpose. With at most $m$ terminal bits, the expected score is a polynomial of degree at most $m$ in $P_L$. Varying only a final pulse leaves the interior law unchanged almost everywhere. No such polynomial can equal the log term on the resulting interval. A finite mean cost and a fixed worst-case cost are different requirements.

| One million synthetic trials per history | A | B |
| --- | ---: | ---: |
| Mean score | 0.075488 | 0.158694 |
| Standard error of the mean | 0.001496 | 0.001474 |
| Mean readings per trial | 5.33432 | 5.33344 |

**Stress test.** We generated 32 smooth transfer schedules with a final pulse making $P_L=3/4$ in each. For a uniform draw of the schedule, even an observer told the ensemble's true mean cannot improve on that constant under squared error using final ratios alone. Its root mean squared error was 0.00804. The bit and run estimator gave 0.00650 with 50,000 trials per schedule. Ignoring independent 10% read errors raised the theoretical infinite-sample error to 0.02680. These are exploratory checks for a specified family. The [code](../experiments/round-13/heat.py) gives the distributions and seeds.

**An exact failure.** Multiply both temperature histories by $e^{0.2N}$. Every comparison law survives. The change in gas entropy shifts by $0.4 C_V L$. The added common heating violates isolation. No estimator based on this archive can detect that violation in general.

## 2. What is the smallest record that distinguishes two orientations?

Consider a **reversible** contact at fixed volume. In units $k_B=1$, take independent circular complex Gaussian amplitudes $z_i$ of zero mean, with $\mathbb E|z_1|^2=3$ and $\mathbb E|z_2|^2=1$. The real and imaginary parts have equal variance. Draw a hidden sign $s$ with equal prior odds and keep it for the experiment. At angle $s\pi/4$ the two outputs are

$$
w_1=(z_1-isz_2)/\sqrt2,\qquad w_2=(z_2-isz_1)/\sqrt2.
$$

Changing $s$ inverts the mixer. Both directions conserve total energy and phase-space volume. The marginal mean energies are 2 and 2. The sum of the two marginal entropies grows by $\ln(4/3)$ in either case. The fine-grained joint entropy is unchanged. The difference is mutual information carried by correlations. A repeated relaxation model needs fresh pairs or a reason those correlations become inaccessible. For an experimental example of the role of correlations in heat flow, see [Micadei et al.](https://arxiv.org/abs/1711.03323).

**All energies.** Conjugating both inputs and changing $s$ conjugates both outputs. The input law is invariant. Consequently even the full joint energy archive has the same distribution for both signs. With equal priors, optimal accuracy is 50% at any sample size.

**A single cross term.** Vote for $+$ when $\mathrm{Re}(w_1)\mathrm{Im}(w_2)<0$. These Gaussian coordinates have correlation $-s/2$. The [normal quadrant formula](https://arxiv.org/abs/0912.2816) gives $1/2+\arcsin(1/2)/\pi=2/3$ correct. More generally, write $P_\times$ for the probability of this vote and $r$ for the coordinate correlation. For this class of mixers the determinant identity is $T'_1T'_2(1-r^2)=T_1T_2$. Hence the marginal entropy gain in units of $k_B$ equals $-\ln(1-r^2)=-2\ln[\sin(\pi P_\times)]$.

**A better single bit.** Include both cross terms. Vote for $+$ when

$$
W=-2\,\mathrm{Im}(\overline{w_1}w_2)=s(|z_1|^2-|z_2|^2)>0 .
$$

Since the input energies are independent exponentials of means 3 and 1, the chance of a correct vote is $3/4$. The full output log likelihood ratio is $2W/3$. To see this, invert the mixer under the two hypotheses. The reconstructed input energies swap places and the Gaussian normalizations cancel. Thus the sign of $W$ is the optimal one-pair decision, including among all one-bit encodings of the pair. It requires a fixed convention for the imaginary axis. Conjugating the reference as well removes the absolute orientation.

### Decision, evidence and memory are different budgets

Independent pairs give a binomial vote count for either bit. For $n$ pairs stored in full, the optimal decision uses the sign of $\sum_i W_i$. Under $+$ the two input energy sums are distributed as $3U,V$ with independent unit-scale gamma variables of shape $n$. Therefore $3U>V$ is equivalent to $V/(U+V)<3/4$. The ratio has the symmetric beta law with parameters $n,n$. Integration gives

$$
\Pr(\text{correct with full pairs})=
\sum_{j=n}^{2n-1}{2n-1\choose j}(3/4)^j(1/4)^{2n-1-j}.
$$

| Retained information | First pair count at 95% | Accuracy one pair earlier | Accuracy at threshold |
| --- | ---: | ---: | ---: |
| All output energies | Never | 50% | — |
| One cross-term sign per pair | 23 | 94.43% | 95.20% |
| Joint sign per pair | 9 | 92.94% | 95.11% |
| Full measurements, summed before deciding | 5 | 92.94% | 95.11% |
| Cross-term sign with 10% independent flips | 37 | 94.72% | 95.19% |
| Joint sign with 10% independent flips | 17 | 94.9987% | 95.97% |

Ties are split fairly. With error rate $e$, a vote of reliability $p$ has reliability $e+(1-2e)p$. Exact sums, beta integrals and a [300,000-pair check](../experiments/round-13/phase-output.txt) agree to sampling error. With 25 pairs the cross-term rule alone gives 95.8486%.

The full measurement reduces the required number of pairs from nine to five. How many bits does it take to report the answer? With no saved result a later observer cannot beat the prior. One final bit can retain a given binary decision if the full calculation happens before compression. That observer needed analog access and working storage. One sign per pair discards the magnitudes. Nine is the threshold for **this sign rule**. We have no optimality claim over all possible adaptive encoders for many pairs. No finite bundle guarantees certainty because the two full densities have common support.

## 3. Can the archive hide the entire arrow?

Start uniformly on a ring of three sites. Under the forward law $F$ each step independently moves clockwise with probability $3/4$ and counterclockwise with probability $1/4$. Reversing the hidden movie gives the law $R$ with those probabilities interchanged. Both laws are stationary. Use the same specified observer on the supplied movie in both cases. We give each direction prior probability $1/2$. For a word $w$ in the archive with forward and reverse laws $F_b,R_b$, the best decision picks the larger of the two weights. Its average accuracy is

$$
A=\frac12\sum_w\max\{F_b(w),R_b(w)\}.
$$

The [interactive experiment](../experiments/round-13/arrow-of-time.html) also displays the probability of reversal for a **particular** record, $R_b(w)/(F_b(w)+R_b(w))$. An ambiguous record can give even odds when the average accuracy is high.

For $n$ steps with $k$ counterclockwise moves, the path log likelihood ratio and its expectation under $F$ are

$$
\ell=(n-2k)\ln 3,\qquad
D(F\Vert R)=\mathbb E_F\ell=\frac n2\ln 3.
$$

Relative entropy $D$ measures directional evidence in nats. The state entropy stays at $\ln 3$. Interpreting path divergence as physical entropy production in units of $k_B$ requires an appropriate thermodynamic model, including the correct reverse dynamics and local detailed balance. See [Roldán and Parrondo](https://arxiv.org/abs/1201.5613), [time-reversal markers on a driven ring](https://doi.org/10.3389/fphy.2023.1331835) and [transition-based inference](https://arxiv.org/abs/2203.12020).

### Observer A asks the same question at every tick

Every deterministic binary function of three sites is constant or singles out a site, possibly with the labels exchanged. Reflect the ring about that site. The forward walk becomes the reverse walk and every observed bit stays fixed. **All eight fixed binary maps give exactly the same entire record law under both hypotheses, at every length.** Processing the record afterwards cannot help. In this fixed, memoryless state-sensor class, three distinct symbols are necessary and sufficient for any advantage over chance.

### Observer B rotates the question

At tick $j$ record one bit $b_j$ asking whether $X_j=j\bmod 3$. The reference clock and orientation are supplied independently of the particle. In coordinates $Y_j=X_j-j\bmod 3$, a clockwise step stays put and a counterclockwise step advances by one. A one is exactly a visit to relative site 0.

Each gap of zeros **between** two ones accounts for exactly three advances. Consecutive ones contribute none. If $C$ counts nonempty internal gaps, the incomplete beginning and end contribute at most two advances each. Even with no hits the bound holds. Therefore

$$
3C\le k\le 3C+4 .
$$

Here is the consequence for an entire archive. Conditional on the bit word, the reverse-law average of $\exp\ell$ is the likelihood ratio of that word. All compatible values of $\ell$ lie in an interval of width at most $8\ln3$, so the log ratio of the word lies in that same interval. Averaging and applying the data-processing inequality yields

$$
0\le D(F\Vert R)-D(F_b\Vert R_b)\le 8\ln3.
$$

Dividing by $n$ proves that the rotating one-bit probe preserves the **full asymptotic evidence per step**. Its finite-record loss need not vanish. This statement concerns an ideal noiseless schedule synchronized to the jumps. A single missed hit can merge two excursions. The [bound for clock sampling](arrow-of-time-physics.md#what-changes-when-a-clock-takes-the-pictures) shows that in an irreversible stationary finite Markov chain with all transition probabilities strictly positive, even an adaptive binary state probe must lose a positive amount of evidence per step in the long run.

| Steps | Fixed probe accuracy | Rotating probe accuracy | Full path accuracy | Rotating nats per step |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 50% | 66.67% | 75.00% | 0.28783 |
| 4 | 50% | 84.38% | 84.38% | 0.43785 |
| 9 | 50% | 93.67% | 95.11% | 0.49533 |
| 10 | 50% | 95.11% | 95.11% | 0.50055 |
| 12 | 50% | 96.08% | 96.57% | 0.50850 |
| 24 | 50% | 99.4761% | 99.5353% | 0.52883 |
| 48 | 50% | 99.9878% | 99.9891% | 0.53907 |
| 96 | 50% | 99.999991% | 99.999992% | 0.54419 |
| Limit | 50% | 100% | 100% | 0.54931 |

The statistic $3C/n$ differs from $k/n$ by at most $4/n$. The two laws concentrate at $1/4$ and $3/4$, so classifying by which side of $1/2$ the statistic falls on succeeds in the limit. The [enumeration](../experiments/round-13/ring.py) compares exact path weights for all words through twelve steps. A second computation propagates pairs of integer likelihood vectors and combines proportional pairs. It reproduces the short results and computes the longer rows without simulating rare words. Logarithms are evaluated numerically.

### How short can the film be?

[Note 23](23-branching-worlds.md) allowed an observer to change a later question after seeing an earlier answer. Try this here. At each frame the observer may ask **any binary question about the current site**, chosen using all previous answers. The observer knows the model and can compute freely. It has no other access to the motion and must decide after a fixed number of frames. A query about the transition itself would be a different instrument.

| Access to a nine-step film (ten frames) | Best accuracy |
| --- | ---: |
| Repeat a single binary question | 50% |
| Rotate 0, 1, 2 in order | 93.6653% |
| Choose all questions before the film | 94.0258% |
| Let earlier answers guide later questions | 94.3863% |
| Read every site in full | 95.1073% |

The best preassigned row comes from checking all $3^9$ schedules with the first site fixed by rotational symmetry. One winner watches **0 1 0 1 0 1 0 1 0 2**. This schedule uses the third site only at the end and beats steady rotation at this duration.

For an exact bound on adaptive questions, carry two vectors $f,r$ of forward and reverse weights over the current sites. Start both at $(1,1,1)$. Write $M_{i,b}$ for the mask keeping the sites whose answer to “at site $i$?” is $b$. Every nonconstant binary question is one of these up to relabeling. A constant question can be simulated by ignoring the answer. Randomizing cannot beat the best deterministic choice.

Between frames update the masked weights with $(T_F f)_j=3f_{j-1}+f_{j+1}$ and $(T_R r)_j=r_{j-1}+3r_{j+1}$, with indices modulo three. If $d$ steps remain, let $V_d$ be the best correct weight **before** the current question. Let $G_d$ be the value **after** it.

$$
\begin{aligned}
G_0(f,r)&=\max\{\textstyle\sum_j f_j,\sum_j r_j\},\\
G_d(f,r)&=V_{d-1}(T_F f,T_R r)\qquad(d\ge1),\\
V_d(f,r)&=\max_i\sum_{b=0}^1 G_d(M_{i,b}f,M_{i,b}r).
\end{aligned}
$$

The two answers lead to disjoint sets of paths. After seeing each answer the observer can choose the best continuation for that set. This proves the recursion by induction. Divide the initial $V_n$ by $6\cdot4^n$ for equal prior odds.

The [integer calculation](../experiments/round-13/policies.py) gives $61857/65536$ after nine steps and $124659/131072$ after ten. It also [replays the chosen decisions](../experiments/round-13/policies-output.txt) on every path at both lengths. Any shorter procedure can ignore the remaining frames. **Ten steps are therefore necessary and sufficient for 95% accuracy in this class.** At ten steps simple rotation already attains the full-path accuracy. That takes eleven one-bit observations. The statement concerns the observation horizon. An observer that processes the answers online may store a shorter final message.

### Two more bits recover the exact finite likelihood

At either endpoint a hit already identifies relative site 0. On a miss, one extra bit distinguishes 1 from 2. If there is a hit, add $(-Y_0\bmod3)+Y_n$ to $3C$. With no hit, $k=Y_n-Y_0$. Thus at most two extra bits suffice.

For the word **00100** the possible counts are exactly 2, 3 and 4. Each gives a different likelihood ratio. One extra bit can distinguish only two possibilities. Two bits are therefore necessary in the worst case for exact likelihood recovery **on top of this archive**. For a fresh encoding of the entire path, storing $k$ alone uses $\lceil\log_2(n+1)\rceil$ bits and is minimal among fixed-length encodings preserving every likelihood ratio. A single final bit still suffices for a predetermined decision.

### Which reversal was visible?

The rotating record alone is reversible. In relative coordinates reversing the stationary walk changes advances to retreats. Reflection $Y\mapsto -Y$ changes them back while keeping the observed site fixed. So the law of a saved bit tape and that of the same tape played backwards agree.

Scanning the reversed **hidden movie** with the original forward-moving probe changes its holding probability from $3/4$ to $1/4$. This is a different experiment. Randomizing the probe direction fairly once per movie and forgetting it makes the two hypotheses indistinguishable by reflection. The clock and orientation are resources even though they cost no bits in the saved tape.

### What if the observer makes mistakes?

An unknown starting site for the probe costs nothing here. A fixed rotation is absorbed by the uniform starting distribution. An unknown **direction** matters. If the probe runs the wrong way for an entire film with probability $e\le1/2$, reflection interchanges the two word laws. Their difference shrinks by $1-2e$. The best accuracy becomes $1/2+(1-2e)(A-1/2)$. With $e=0.1$ it can never exceed 90%, however long the film.

| One change at a time, twelve steps | Optimal accuracy |
| --- | ---: |
| Correct rotation, perfect recording | 96.08% |
| Wrong direction in 10% of films, unobserved | 86.86% |
| Correct direction, each bit flipped independently with probability 10% | 83.95% |
| Probe direction chosen by a hidden fair coin | 50% |

For independent errors the [calculation](../experiments/round-13/ring-output.txt) mixes each pair of words differing at one position with weights 9 and 1, then repeats for every position before classifying. The two 10% figures refer to different opportunities for error. One occurs once per film, the other at thirteen separate readings.

### Beyond three sites

On a ring of $m\ge3$ sites let $g=\gcd(m,2)$ and $M=m/g$. Ask whether the particle is at $j$ or, for even $m$, at either $j$ or $j+1$ modulo $m$. In the rotating frame a counterclockwise step subtracts 2. The reachable class has $M$ sites and exactly one target. Number that class from its target in steps of $-2$. Each complete excursion now takes $M$ advances, with at most $2(M-1)$ hidden at the ends. The evidence loss is bounded by $4(M-1)\ln3$ for fixed $m$. We checked every path up to eight steps for sizes 4 through 9. The impossibility proof for all fixed binary sensors was specific to three sites.

## What did the observer discover?

One observer saw an entropy increase without an absolute temperature. Another identified a reversible operation using a signed correlation. Two observers of a driven walk retained different amounts of evidence about its direction. In [note 04](04-the-mathematics-of-the-missing-bit.md) the lost evidence was a pairing. Here it can also be the relation between the measurement schedule and the movie.

The observable arrow can disappear when an archive forgets a reference or a correlation. This does not make microscopic laws, the universe's initial conditions or subjective experience consequences of the archive. A question remains open for our experiment. With independent read errors, which sequence of sites gives the largest evidence rate at one bit per frame? The proof for a perfect probe relied on counting every excursion.

[Previous · When randomness depends on the observer](25-when-randomness-depends-on-the-observer.md) · [Calculations and data](arrow-of-time-cosmology.md) · [Reproduce round 13](../experiments/README.md#round-13) · [Research index](README.md) · [CC BY-SA 4.0](../LICENSE)
