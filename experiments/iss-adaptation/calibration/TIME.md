# Can watching longer replace a bit of calibration?

[Results](README.md) · [General decision problem](THEORY.md) · [Preliminary predictions](PLAN.md) · [Research note 26](https://github.com/Softici-cz/the-universe-knowing-itself/blob/aa8e7ef4f9015a5e97f8c1b102ede876d1d2bb80/research/26-arrow-of-time.md)

## One active module

Among $q$ independent modules one has a persistent drive. Its index $I$ and sign $S$ are independent and uniform. The encoder observes $(I,S)$ and sends one of $K=2^b$ messages. Playback sign $T$ is an independent fair coin. The observer sees the message and a film of $n$ transitions. The active observation has law $P_{TS}$ and the other observations have common law $Q$, conditionally independent given $(I,S,T)$. These three laws may depend on $n$. We assume $P_\pm\ll Q$. Reversing the hidden film happens **before** applying a sensor.

Use natural logarithms and write

$$
w_\pm=\frac{dP_\pm}{dQ},\qquad \ell_\pm=\ln w_\pm,\qquad
\Delta=\frac{w_+-w_-}{2},\qquad
U_\pm(t)=P_\pm(\ell_\pm>t).
$$

The advantage $V_K$ is twice the best accuracy minus one. Full calibration gives $L=\mathrm{TV}(P_+,P_-)=\mathbb E_Q|\Delta|$. No calibration gives zero advantage at any length since $S$ and $-S$ have equal prior mass. We take even $2\le K\le 2q$ and $m=2q/K$. With more messages simply transmit the assignment.

## Finite bounds for all codes

For arbitrary real $t,u$,

$$
\frac{U_+(t)+U_-(t)}2-(1-L)-2(\lceil m\rceil-1)e^{-t}
\ \le\ V_K\ \le\
\max\{U_+(u),U_-(u)\}+\sqrt{\frac{e^u}{2m}} .
$$

One can also intersect with $[0,L]$.

**Achievability.** Send the sign and one of $K/2$ balanced groups of indices. Among the candidates, find the largest likelihood of either sign. Guess the corresponding displayed sign if the maximum exceeds $e^t$ and use a fair coin otherwise. Multiply by $S$ to predict $T$. Break equal maxima symmetrically.

With just the active module the advantage is the integral under $Q$ of $|w_+-w_-|/2$ over $\max(w_+,w_-)>e^t$. It is at least the average own-law tail minus $\mathbb E_Q\min(w_+,w_-)=1-L$. Adding candidates can hurt only if a neutral module crosses the threshold for the wrong sign. Conditional on the true sign this has probability at most $(\lceil m\rceil-1)e^{-t}$ by the union bound and $\mathbb E_Q w_\pm=1$. The change in signed success is at most two.

**Converse.** Write $c_{ij}$ for the indicator that $(i,+)$ uses message $j$ minus the indicator for $(i,-)$. For any deterministic encoder its optimal advantage is

$$
\frac{1}{2q}\sum_{j=1}^K
\mathbb E_{Q^{\otimes q}}\left|\sum_i c_{ij}\Delta_i\right|,\qquad
\sum_{ij}|c_{ij}|\le 2q .
$$

This is [the partition formula](THEORY.md) with the neutral product as reference. Truncate each weight to zero above $e^u$, giving $\Delta'$ from the retained weights. The discarded part costs at most $(U_+(u)+U_-(u))/2$ in mean absolute value per entry. The absolute mean of $\Delta'$ is $|U_+(u)-U_-(u)|/2$. Together these cost at most the larger tail. The variance of $\Delta'$ is at most $e^u/2$ since $(a-b)^2\le a^2+b^2$ for nonnegative weights and each retained second moment is at most $e^u$. Independence and Cauchy–Schwarz bound the centered cost by

$$
\frac{1}{2q}\sum_j\sqrt{\frac{e^u}{2}\sum_i|c_{ij}|}
\le\sqrt{\frac{e^u}{2m}} .
$$

Randomized encoding obeys the same bound.

**One bit.** If $\Delta$ is symmetric in law under $Q$, sending $S$ is exactly optimal for $K=2$. Pairs using the same message for both signs can be split without loss by the convexity argument in [section 4](THEORY.md). After separating all pairs the two cells are opposite sums with coefficients $\pm1$. Independent sign symmetry makes the expected absolute sum identical for every such code. Full walk and full Gaussian observations have this symmetry. Rotating probes need not.

## The transition with time

Assume $L_n\to1$ and under their respective active laws $\ell_\pm/n\to D>0$ in probability. Allow the numbers of modules and messages to vary with $n$. The finite bounds imply

- $V_K\to1$ when $\limsup (\ln m)/n<D$. Use $t=n(D-\epsilon)$ above $\ln m$ by a linear margin.
- $V_K\to0$ when $\liminf (\ln m)/n>D$. Use $u=n(D+\epsilon)$ below $\ln m$ by a linear margin.

If both standardized log likelihoods $(\ell_\pm-nD)/\sqrt{nV}$ converge in distribution to a standard normal for the same $V>0$, then for a finite real $z$,

$$
\frac{\ln m-nD}{\sqrt{nV}}\to z
\quad\Longrightarrow\quad
p_K^*\to 1-\tfrac12\Phi(z).
$$

Indeed take $t=\ln m+n^{1/4}$ and $u=\ln m-n^{1/4}$. The error terms vanish, and all four tails tend to $1-\Phi(z)$. Here $\Phi$ is the standard normal distribution function. In particular the center approaches 75% correct. This argument also shows that the simple sign and group strategy attains this limit.

For $K=2^b$ the leading boundary is

$$
b+nD/\ln2\approx\log_2(2q).
$$

Its width in bits is of order $\sqrt{nV}/\ln2$. A calibration bit has the same **leading contribution** as $\ln2/D$ additional transitions in this boundary equation. The width can be much larger than one bit. This equation cannot predict a fixed change in finite accuracy from adding a bit. The sign bit is essential when the hidden mixture is exactly reversible.

The two requirements are different. The active module must reveal its own direction, and it must stand out against the neutral modules. A probe can meet the second condition while failing the first.

## Matching information rates

1. **Three-site walk.** At each transition the active ring moves one site clockwise with probability $p=3/4$ under the positive sign, or $1-p$ under the other sign. Neutral steps are fair. Initial phases are uniform. The own-law log likelihood per transition takes values $\ln(2p)$ and $\ln(2(1-p))$ with probabilities $p$ and $1-p$. Thus

$$
D(p)=p\ln(2p)+(1-p)\ln(2(1-p)),\qquad V=p(1-p)\ln^2(p/(1-p)).
$$

At $p=3/4$ this gives $D=0.13081204$ nats, $V=0.226303$ and $\ln2/D=5.2988$ steps. The divergence per step between the two displayed directions is $(2p-1)\ln(p/(1-p))=0.549306$ nats. The neutral alternative sets the time scale for locating evidence among many candidates.

2. **Intermittent walk.** Give every module move probability $D(0.75)/D(0.9)=0.35540548$. Conditional on a move the active bias is 0.9 and neutral moves are fair. Stays add zero log evidence. The mean is the same $D$ and the variance is 0.185460.

3. **Gaussian delayed copy.** Under the positive sign use independent standard Gaussian white noises $X,Z$ and $Y_{t+1}=\rho X_t+\sqrt{1-\rho^2}Z_{t+1}$. In stationarity reversal exchanges the two channels in law. A neutral module has independent standard Gaussian channels. The $n$ lagged pairs are independent in the true direction. The two unused boundary values have the neutral law. The log weight of a pair $(x,y)$ is

$$
-\tfrac12\ln(1-\rho^2)+
\frac{\rho xy-\rho^2(x^2+y^2)/2}{1-\rho^2}.
$$

Under the active law the random term is distributed as $\rho(U^2-W^2)/2$ for independent standard normal $U,W$, by diagonalizing the pair covariance. Set $\rho=\sqrt{1-e^{-2D}}=0.47979125$. Then the mean is $D$ and the variance is $\rho^2=0.230200$. These observations use known standardized levels. The separate Gaussian cycle experiment removes offsets.

Independent increments of the correct log weight give the stated limit laws in all three cases. Direction becomes identifiable by signed step counts or lag correlations. Equal $D$ permits both different transition widths and different behavior on short clips.

## The two one-bit probes

Apply the probes to every jump of the non-intermittent walk. Each probe writes one bit **per ring per frame**. It records $n+1$ answers, including the first frame. The role message is additional.

**Fixed site.** Reflection about site zero leaves its hit sequence unchanged while interchanging the signs, so $P_+=P_-$ at all lengths. Two jumps after a hit, the conditional return probability is $2p(1-p)=3/8$ versus $1/2$ in a neutral ring. This distinguishes the drive from neutrality while preserving zero directional advantage.

**Rotating site.** At displayed frame $t$ ask whether $X_t=t\bmod3$. Relative to the moving probe, clockwise steps hold the position and counterclockwise steps advance by one modulo three. Let $A$ count advances. Between successive hits there are zero advances if adjacent and exactly three if there is at least one miss. A nonempty initial stretch before a hit requires one or two advances, and a nonempty terminal stretch after a hit permits one or two. With no hits there are zero or one advances. Hence the compatible counts for **any single archive** span at most two, tightening the bound from counting both unfinished ends separately.

A full-path log likelihood against neutral is affine in $A$ with slope $\pm\ln3$. The archive likelihood ratio is the conditional average of the full ratio under the neutral law. Its logarithm therefore differs from the true full-path log ratio by at most $2\ln3$ in either direction. A compatible count divided by $n$ consistently identifies the sign. Both the limiting rate and the normal fluctuation scale survive this probe. This uses complete jump sampling and a known phase convention in displayed time. Reversing an already saved archive or missing jumps changes the experiment.

For the simulation put $a=\Pr(\text{advance})$ and $z=a/(1-a)$. Apart from the factor $[2(1-a)]^n$, each nonempty internal gap multiplies the weight by $z^3$. For an unfinished end of length $l>0$, one compatible path has one advance and $l-1$ have two, giving $z(1+(l-1)z)/l$. A zero-length end contributes one. With no hits two paths have zero advances and $n$ have one, giving $(2+nz)/(2+n)$. [The tests](../test_calibration.py) compare this filter with every feasible word through nine transitions.

### Finite checks

- [Exact integer path counts](sensor.json) cover 1, 2, 3, 5, 8, 10 and 12 transitions. Convolution over independent neutral modules checks all distinct one-bit sign assignments after separating pairs. For $q=4$ and one transition the rotating probe scores 57.407%, 57.523% and 57.292% when 0, 1 or 2 of the four sign conventions are flipped. Thus transmitting the unmodified drive sign can be suboptimal. With twelve transitions the unmodified sign is best among these three choices.
- [The large-film calculation](../calibration_limit.py) takes $k\sim\mathrm{Binomial}(n,3/4)$ for moves in the favored direction. The own log weight is $k\ln3-n\ln2$. For the rotating instrument shift thresholds by $\pm2\ln3$ and use $1-L\le2\Pr(k\le n/2+2)$ from the compatible count rule. For full data use zero shift and zero extra moves. We evaluate the bounds for a grid of positive offsets about $\ln m$ and keep the tightest valid endpoints.
- At $n=10^6$ and $\log_2m=188722$ the center prediction is 74.996%. [Numerical bounds](limit.json) give 74.649% to 75.570% with full observations and 74.557% to 75.662% for the rotating probe, to displayed precision. These are floating-point evaluations of inequalities using binomial tails. They require no simulation of an exponentially large number of rings.

Related problems include [sequential frame synchronization](https://arxiv.org/abs/0708.2911) and [second-order channel resolvability](https://arxiv.org/abs/1404.5507). The argument here concerns a binary playback decision, a single hidden active index and arbitrary messages about that index and its sign. It does not impose a stopping rule or a bound on the decoder's working memory.
