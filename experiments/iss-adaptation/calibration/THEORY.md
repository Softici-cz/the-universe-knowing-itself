# How much calibration protects the arrow of time?

[Results](README.md) · [Watching longer](TIME.md) · [Original plan](PLAN.md) · [Extension](GENERAL_PLAN.md)

The observer knows the family of models. Someone who knows the actual assignment of roles saves a message **before seeing the film**. The observer sees this message and a film played in a fair random direction. The goal is to identify the playback direction. We assume unlimited processing and access to the whole observed film. All probabilities below refer to this experiment.

## 1. Exact decision rule

Let $N$ be the number of possible assignments, initially equiprobable. Let $p_i^+$ and $p_i^-$ denote the two densities of the observed record for assignment $i$. They include the measurement protocol. The sum of the $2N$ probability laws is one possible dominating measure. Put $d_i=p_i^+-p_i^-$. Write $V_K=2p_K^*-1$ for the advantage of the best encoder and decoder with up to $K$ messages. Define $H=V_1$ and $L=V_N$. With $L>0$, set $h=H/L$.

An encoder partitions the assignments into message cells. Within a cell the sign of the sum of the differences gives the Bayes decision, with ties worth half a success. Total variation gives

$$
V_K=\frac{1}{2N}\max_{\mathcal P,\ |\mathcal P|\le K}
\int \sum_{B\in\mathcal P}\left|\sum_{i\in B}d_i(x)\right|\,dx .
$$

Randomized encoding cannot increase this optimum. The objective is convex in the encoding probabilities, and with shared randomness we can fix a best seed. For prior probabilities $\pi_i$ independent of playback, replace $d_i$ by $N\pi_i d_i$.

**Exactly preserving labeled accuracy.** Connect two assignments if $d_i(x)d_j(x)<0$ on a set of positive measure. By equality in the triangle inequality a cell loses no advantage precisely when it contains no edge. The least number of messages is the chromatic number of this graph. This handles zeros, ties and disjoint supports. A fixed-length binary message costs the ceiling of the base-two logarithm of that number. This condition is about expected decision loss. Reconstructing the full posterior would be a different task.

## 2. Why a long film can need much less calibration

Suppose a fixed finite group acts by relabeling the channels of a known stationary ergodic process, the group element is uniform, and the action commutes with reversal. Use the complete observations, or observations for which these hypotheses still hold. Consider the orbit of the forward law and that of the reversed law.

Distinct stationary ergodic laws in this finite collection can be distinguished consistently. For each pair choose a finite block event with different probabilities. Empirical frequencies converge by the ergodic theorem, so the closest vector of probabilities identifies the displayed law with error tending to zero. This uses a standard measurable path space with cylinder events determining the law.

- If the labeled law is reversible, all messages give accuracy $1/2$.
- If the two orbits are disjoint, the displayed law alone fixes the direction asymptotically.
- Otherwise the orbits coincide. For an irreversible labeled law, reversal pairs distinct laws with no fixed point. All orbit elements have equal multiplicity, so hiding the assignment gives exactly $1/2$ at every length. Give the two ends of each pair opposite colors. Save the color of the actual forward law. Compare it with the color of the displayed law. One bit suffices for accuracy tending to one.

This proof gives no uniform rate as the number of assignments grows. Section 4 gives a stationary counterexample when ergodicity fails. [The time calculation](TIME.md) gives a rate for a specific growing family.

## 3. Coupled Gaussian cycles

Let $P_c$ carry each of $d\ge3$ coordinates to the next in a directed circular order $c$. With independent standard Gaussian noise and $0<r<1$, use

$$
Z_{t+1}=rP_cZ_t+\sqrt{1-r^2}\,\epsilon_{t+1},\qquad Z_0\sim\mathcal N(0,I).
$$

The process is stationary and ergodic. All scalar marginals have the same reversible stationary Gaussian law. The reversed vector process uses $P_c^\top$. Uniform relabeling gives $N=(d-1)!$ different orders after anchoring coordinate zero. Every order and its reflection have equal prior mass.

We remove arbitrary channel offsets by subtracting each clip mean. Write $A_c=P_c-P_c^\top$. On a centered test record $z$ with both endpoints zero the log forward-to-reverse likelihood ratio is

$$
\frac{r}{1-r^2}\sum_t z_{t+1}^{\top} A_c z_t.
$$

To see why centering allows this formula here, integrate the stationary density over all constant shifts $a$. The exponent before integration is

$$
-\frac{\|z_0+a\|^2}{2}
-\frac{\sum_t\|z_{t+1}-rP_c z_t+(I-rP_c)a\|^2}{2(1-r^2)}.
$$

The linear term in $a$ vanishes for these records. The remaining shift quadratic is invariant under transposing $P_c$. Thus the integral contributes equal factors. For general clips the integration correction matters. [The implementation](../coupling_models.py) includes it.

For two different orders write $A,B$ for their skew matrices. Choose a basis vector $u$ on which they differ and put $v=(A-B)u$. Both $Au$ and $Bu$ have norm $\sqrt 2$. The centered record

$$
(0,\ u,\ v,\ -u-v,\ 0)
$$

has signed sums $2v^\top Au>0$ and $2v^\top Bu<0$. Appending zeros preserves both signs. The projected Gaussian density is positive on the whole centered subspace, and the inequalities hold in an open neighborhood. **Every pair conflicts for every finite length of at least five frames.** Exactly matching labeled accuracy requires all $(d-1)!$ messages. This is a sufficient length for the proof, with no minimality claim.

Meanwhile the sample lag covariance of the centered film converges to $rP_c$ in forward playback and to its transpose in reverse. One possible color bit asks whether the successor of channel zero has a smaller observed label than its predecessor. It changes under reflection. This yields the consistent one-bit rule of section 2 even with the unknown offsets. [The simulations](../calibration_cycles.py) average likelihoods over orders agreeing with the bit. We make no claim that this color is optimal for short films.

## 4. A sharp guarantee with opposite pairs

Assume $N=2q$ and the differences occur in opposite pairs $d_{i,-}=-d_{i,+}$. Then $H=0$. Let $w(t)$ be the expected absolute sum of $t$ independent fair signs. We have $w(0)=0$ and, by summing the binomial probabilities,

$$
w(t)=t\binom{t-1}{\lfloor(t-1)/2\rfloor}2^{1-t}\quad(t\ge1).
$$

For $K\ge2$ the smallest possible $V_K/L$ over these models is

$$
F_{q,K}=\frac{1}{2q}
\max_{\substack{\sum_j t_j=2q\\0\le t_j\le q}}
\sum_{j=1}^K w(t_j),\qquad t_j\ \text{integers}.
$$

**Lower bound.** Make the messages vertices of a multigraph. Each pair is an edge with opposite signed contributions at its endpoints. A loop contributes zero. Moving a loop to any two distinct vertices with random orientation cannot reduce the expected objective by convexity. A deterministic choice does at least as well. Without loops the degrees obey the displayed constraints. Conversely place consecutive blocks of $t_j$ slots around a circle of $2q$ slots and match opposite positions. No block can contain both ends of a match.

Randomly permute the $q$ pairs over the edges and independently choose their orientations. At a record $x$ put $a_i=|d_{i,+}(x)|$. A vertex of degree $t$ sees a uniform sample of $t$ entries without replacement and independent signs. Its expected absolute sum is convex and symmetric in the $a_i$. Averaging over permutations shows it is minimized at equal entries with the same sum. Hence it is at least $w(t)\sum_i a_i/q$. Sum, integrate and compare with the fully labeled total $2\sum_i a_i$. Some single encoder attains at least the average.

**Sharp example.** Put uniform independent initial phases on $q$ three-site rings. One ring favors either sign with probability $3/4$ and the rest take fair steps. Observe one complete transition per ring. Relative to the all-neutral law the signed differences for the $q$ positive assignments are the $q$ independent fair step signs. Every loopless code attains precisely the corresponding degree expression. For $K=2$ the optimum is $w(q)/q$, asymptotic to $\sqrt{2/(\pi q)}$. This is the classical INDEX game bias.

**Persistent ambiguity.** Draw those steps once and keep each velocity forever. The process is stationary because the phases are uniform. It is a nonergodic mixture. All subsequent frames are determined by the first transition, each scalar site indicator is reversible, and the fraction stays $F_{q,K}$ for arbitrarily long films. At $q=4$ one bit retains only $3/8$ of the labeled advantage. Compare this with fresh steps in [the growing family](TIME.md).

**Evaluation.** For $K=2$ both degrees equal $q$. For $K\ge2q$ use singletons. For even $4\le K<2q$ take the largest odd $a\le 2q/K$ and use $q-Ka/2$ entries $a+2$ with the rest $a$. The degrees used are at most $q$. The polygon joining $(0,0)$ and the odd arguments of $w$ is a concave majorant, since $w(2j)=w(2j-1)$ and $w(2j+1)-w(2j)=\binom{2j}{j}/4^j$ decreases. The chosen degrees attain this majorant at the mean. [The integer program](../calibration_codes.py) also handles odd $K$.

## 5. Arbitrary assignments with a specified hidden advantage

Now allow any set of $N\ge2$ assignments with equal priors, and fix $h=H/L$. The desired guarantee is the infimum $\Gamma_{N,K}(h)$ of $V_K/L$. The best encoder may depend on the family of laws. This quantifier matters.

Give records the probability measure with density $\sum_i|d_i|/(2NL)$ and drop zero-mass records. Normalize the difference vector to $z_i=d_i/\sum_j|d_j|$. Its absolute mass is one. Flip its overall sign if necessary so $s=\sum_i z_i\ge0$. This leaves all payoffs unchanged, and $\mathbb E s=h$.

Fix a partition shape $\lambda$ of $N$ into at most $K$ nonempty cells. Shuffle the assignment names uniformly across the slots. The expected sum of absolute cell sums is a convex permutation-invariant function of $z$. Average the coordinates within each sign class. By convexity this can only reduce the payoff, simultaneously for every shape. With $r$ positive slots and $N-r$ negative slots the simplified entries are

$$
a=\frac{1+s}{2r},\qquad -b=-\frac{1-s}{2(N-r)}.
$$

Zeros may join either class. When $s=1$ the payoff is one and any $1\le r<N$ works. Each cell of size $d$ makes the expected contribution

$$
g_d(r,s)=\sum_i\frac{\binom ri\binom{N-r}{d-i}}{\binom Nd}
\left|ia-(d-i)b\right|,\qquad
g_\lambda(r,s)=\sum_{d\in\lambda}g_d(r,s).
$$

Use feasible counts only. All the functions are piecewise linear in $s$ for fixed $r$. Use as types $t=(r,s)$ the endpoints $0,1$ and all breakpoints in $[0,1]$ of the form

$$
s=\frac{rj-(N-r)i}{rj+(N-r)i},\qquad 1\le i\le r,\quad 1\le j\le N-r .
$$

Interpolating between consecutive breakpoints preserves $s$ and every payoff. A deterministic named partition does at least as well as the average shuffle for the best shape. This proves the lower bound in the following **finite optimization formula**.

$$
\Gamma_{N,K}(h)=
\min_{\substack{w_t\ge0,\ \sum_t w_t=1\\\sum_t w_t s_t=h}}
\max_\lambda\sum_t w_t g_\lambda(t).
$$

**Attainment with reversible scalar traces.** The assignment names one distinguished channel $i$ among $N$. Choose a type according to $w$. With probability $(1+s)/2$ draw a uniform subset $B$ of size $r$ containing $i$. Otherwise draw one excluding it. Make a frame with simultaneous high pulses on $B$, a frame with lower pulses on its complement, and a silent frame. Pulse heights identify the type. Play these three frames periodically from a uniform random phase. Exchange the first two frames if the subset excludes $i$.

Every scalar trace has one pulse per period and is reversible. The vector trace identifies $B$, the type and the cyclic order. Reversal exchanges the orders. With $i$ known, three frames suffice to decide perfectly. For the high-first cyclic order the signed densities across roles are proportional to $a$ on $B$ and $-b$ elsewhere, since $\binom{N-1}{r-1}=\frac rN\binom Nr$ and $\binom{N-1}r=\frac{N-r}N\binom Nr$. The other order negates this vector. Under the absolute-mass measure the type weights are $w$ and the subsets are uniform. Thus all partitions of the same shape give the stated payoff, $L=1$, and $H=h$. Adding a common all-silent film with probability $1-L_0$ realizes any desired $L_0\in(0,1]$ at the same ratio. These stationary mixtures need not be ergodic.

**Exact certificates.** A type mixture $w$ is an upper witness. For a lower witness use a probability distribution $y$ over shapes and a line $A+Bs$ such that $\sum_\lambda y_\lambda g_\lambda(t)\ge A+Bs_t$ at every type. Averaging proves a guarantee $A+Bh$. [The verifier](../calibration_general.py) checks matching values and every constraint with rational arithmetic, after floating-point optimization proposes candidates. [The saved certificates](general.json) include 110 cases, with direct enumeration of named partitions and three-frame films in 56 of them.

### Six roles and one bit

At $h=0$ we need only $s=0$, and $r$ and $6-r$ are equivalent. The possible nontrivial splits give

| Split | $r=1$ | $r=2$ | $r=3$ |
| --- | ---: | ---: | ---: |
| 1 + 5 | 1/3 | 1/3 | 1/3 |
| 2 + 4 | 8/15 | 2/5 | 4/15 |
| 3 + 3 | 3/5 | 3/10 | 2/5 |

The balanced example alone gives $2/5$, below the opposite-pair guarantee $1/2$. The worst mixture uses weights $4/7$ and $3/7$ on $r=2$ and $r=3$. The matching lower witness puts weights $3/7$ and $4/7$ on the last two splits. Both certify **$12/35$**. With $L=1$ this means $47/70$ correct. The direct check covers 210 films and 32 partitions including an unused message. At four messages the guarantee rises to $37/55$.

## 6. Many assignments

This extension followed the finite calculations. When $h=0$, $K\ge2$ and $K=o(N)$,

$$
\Gamma_{N,K}(0)\sim\sqrt{\frac{2(K-1)}{\pi N}}.
$$

Here is a derivation including the case of growing $K$. With $X$ the hypergeometric number of positive slots in a size-$d$ cell and $\mu=dr/N$,

$$
g_d(r,0)=\frac{N\,\mathbb E|X-\mu|}{2r(N-r)},\qquad
\sigma^2=\frac{d(N-d)r(N-r)}{N^2(N-1)}.
$$

For $0<d<N$ and $j=\lfloor\mu\rfloor$ the exact value is

$$
g_d(r,0)=\frac{\binom{r-1}{j}\binom{N-r-1}{d-j-1}}{\binom Nd}.
$$

Indeed, write $P_x=\Pr(X=x)$. Sum $(rd-Nx)P_x=(r-x)(d-x)P_x-(r-x+1)(d-x+1)P_{x-1}$ through $j$, and use $\mathbb E|X-\mu|=2\mathbb E(\mu-X)_+$. The empty and full cells give zero.

Whenever $\sigma^2$ diverges, the [hypergeometric central limit theorem](https://arxiv.org/abs/math/0602276) applies. The standardized variables have second moment one, so their absolute values are uniformly integrable. Thus

$$
g_d(r,0)\sim\sqrt{\frac{2}{\pi}}\,
\frac{\sqrt{d(N-d)}}{2\sqrt{r(N-r)(N-1)}}.
$$

**Lower bound.** Shuffle slots in $K$ cells of sizes $\lfloor N/K\rfloor$ or $\lceil N/K\rceil$. Both sizes diverge and differ by at most one. For any sequence of minimizing $r$, take subsequences where the variance diverges or remains bounded. In the first case $r(N-r)\le N^2/4$ gives the claimed leading lower bound after summation. In the second, by symmetry use $r\le N/2$. Then $d\le N/2+1$ and $dr/N$ stays bounded. Write $\Pr(X=0)$ as the product of $1-\max(d,r)/(N-j)$ for $0\le j<\min(d,r)$. The number of factors is $o(N)$, each fraction stays bounded away from one and their sum is bounded. The product stays bounded below by a positive constant. The zero-count event alone gives $g_d\ge d\Pr(X=0)/(2(N-r))$, much larger than $\sqrt d/N$. This case cannot reduce the leading bound.

**Upper bound.** Use the pulse process with $r=\lfloor N/2\rfloor$. Choose $T\to\infty$ with $T=o(N/K)$. On cells with $\min(d,N-d)\ge T$ the normal approximation above is uniform, since every sequence of such cells has diverging variance. The remaining cells contribute at most $O(K\sqrt T/N)$ by Cauchy–Schwarz, negligible compared with $\sqrt{K-1}/\sqrt N$. Pad any partition to $K$ cells with zeros. Concavity gives $\sum_d\sqrt{d(N-d)}\le N\sqrt{K-1}$, summing over cells with multiplicity. This gives the matching upper bound.

[The independent finite calculation](../calibration_scaling.py) minimizes the almost-equal code over $r$ and maximizes the balanced pulse process over all shapes by dynamic programming. It computes both sides with integers and fractions before [exporting decimals](scaling.json). At $N=1024$, $K=2$, the two bounds are about 0.024916 and 0.024964 of labeled advantage. These are bounds on a worst case over models. A particular, identifiable process may do far better.

## Relation to earlier work

- [Charpenay and colleagues](https://www.mdpi.com/1099-4300/26/4/338) discuss characteristic graphs in source coding for computing. Here ties can share a message with either strict decision.
- [Ryabko](https://arxiv.org/abs/0905.4937) treats the more general problem of testing stationary processes. The fixed finite family here needs only empirical frequencies.
- [Chailloux and colleagues, section 3.2](https://arxiv.org/abs/1404.5153) give the classical INDEX bias appearing in section 4. [Junge and colleagues](https://arxiv.org/abs/1706.02653) study communication in XOR games. [Acharya and colleagues](https://arxiv.org/abs/1907.08743) study how domain compression preserves distributional separation under different quantifiers.
- The guarantees above concern a known family, a single pre-playback message, binary loss and a fixed observation rule. The derivations and computational checks are open to independent review. This comparison does not establish priority.
