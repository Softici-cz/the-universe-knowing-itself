# Time direction after hiding the roles

[Results](README.md) · [Clue experiments](cue.json) · [Exact sharpness check](bounds.json) · [Matrix checks](grid.json)

We distinguish the ability to detect a difference between two distributions from the convention that tells us which one is forward. The observer must know a forward law or some directional property of a class of mechanisms. Without such a convention exchanging the names of the two hypotheses preserves all the observations. No procedure can guarantee better than chance over a class closed under reversal.

## 1. Sharp bounds for a clue about a binary role

Take any recording with forward probability law $P$ after fixed preprocessing. Let $R$ be reversal and $S$ a channel swap. Both are involutions and they commute. The experiment selects playback and the role permutation with two independent fair coins. The role assignment is fixed within the recording. The auxiliary observation has distribution $Q_j$ given role bit $j$. It is independent of both playback and the recording conditional on that bit. Its alphabet can be arbitrary.

Write $v=2p_{*}-1$ for the advantage of an optimal equal-prior decision, from 0 to 1. It equals the total variation distance between the two laws, by integrating the larger likelihood. Use the same observed film in all three time decisions.

| Symbol | Decision and available information |
|---|---|
| $L$ | Time, given the correct roles |
| $H$ | Time, with roles hidden |
| $C$ | Role bit, given the clue alone |
| $A$ | Time, with roles hidden and the clue supplied |

Then $0\le H\le L\le 1$ and

$$
\boxed{\max\{H,CL\}\ \le\ A\ \le\ H+C(L-H).}
$$

For every admissible triple $(L,H,C)$ both endpoints and every intermediate value are attainable. This is a range over possible film and clue laws with those three advantages. The conclusion assumes optimal decisions and equal priors. Memory length, equilibrium, Gaussianity, and the number of frames are unrestricted.

### Proof

Use lowercase letters for densities with respect to a common measure invariant under $S,R$, such as the sum of the four film laws. Set $d=p-p^R$, $d_S=p^S-p^{SR}$, $u=|d+d_S|$ and $w=|d-d_S|$. Let $\nu=(Q_0+Q_1)/2$ and let $r$ be the posterior difference between the two role probabilities after seeing the clue. Equivalently $r=(q_0-q_1)/(q_0+q_1)$ on the support. Thus $C=E_\nu |r|$.

For a fixed posterior difference $r$ the two playback densities differ by $(d+d_S+r(d-d_S))/2$. Changing variables by the swap leaves the sum unchanged and negates the difference. Average the two absolute values using $(|x+y|+|x-y|)/2=\max(|x|,|y|)$. The conditional advantage is

$$
F(|r|)=\tfrac14\int\max(u,|r|w).
$$

In particular $F(0)=H$, $F(1)=L$ and $A=E_\nu F(|r|)$. This function is convex. It lies below its endpoint chord and above both $H$ and $|r|L$, proving the bounds. For a fixed film law the **exact** lower endpoint is $F(C)$ by Jensen's inequality. A binary clue with a constant error rate $(1-C)/2$ attains it. Revealing the true role with probability $C$ and giving no answer otherwise attains the upper chord. Silence is scored by guessing when assessing the clue alone.

If $H=0$, then $u=0$ almost everywhere, so the normalized advantages **multiply**. In accuracy units,

$$
p_{\rm assisted}=\tfrac12+(2p_{\rm clue}-1)(p_{\rm labeled}-\tfrac12).
$$

This applies even if the hidden film is ambiguous for reasons other than an exact exchange of the two roles. If $H=L$, every such clue has zero value for orientation.

### Sharpness and the largest possible gap

Choose a random phase of a three-step periodic process whose two simultaneous measurements visit $(0,0),(1,0),(0,2)$ in that order. Write $B$ for the distribution of three consecutive frames. The four distributions $B,SB,RB,SRB$ have disjoint support. Heights identify the two pulse trains and the cyclic order distinguishes their direction. A single channel is a uniformly phased periodic pulse train and is time reversible. The disjointness also holds after subtracting the level in each channel. Keep the relative scales available.

Let $N$ be the constant zero process, invariant under both transformations. For any $0\le H\le L\le1$ draw a whole process once with probabilities

$$
P=\tfrac{L+H}{2}B+\tfrac{L-H}{2}SRB+(1-L)N.
$$

This stationary mixture can be nonergodic. For disjoint supports substitution gives $F(t)=\max(H,tL)$, with the specified labeled and hidden advantages. It attains the lower bound with the constant-error clue and the upper bound with occasional disclosure. Mixing those two clues and reporting which channel was used spans the entire interval while preserving role accuracy. This proves sharpness even with individually reversible signals.

The spread in **time accuracy** for clues of equal role accuracy is bounded by

$$
\tfrac12[H+C(L-H)-\max(H,CL)]
\le \tfrac12 LC(1-C)\le\tfrac18 .
$$

At fixed $L,C$, the first expression increases up to $H=CL$ and decreases thereafter. Equality at $L=1,H=C=1/2$ gives time accuracies 75% and 87.5%. The [integer enumeration](../coupling_bounds.py) generates the actual pulse records and sums over roles, directions, phases and reports. The sharp construction and the 1/8 corollary followed the [clue plan](CUE_PLAN.md).

**Why independence matters.** Instead choose $B$ or $RB$ with equal probability before playback. Reveal which circulation was drawn. Alone this says nothing about either fair coin. With the recording it determines playback exactly, since pulse heights distinguish the channels. The clue shares a latent property of the recording, violating conditional independence. A reference learned from the very film being oriented cannot automatically be treated as an external role clue.

## 2. When relabeling hides an arrow

For a uniform draw from a finite group $G$ of channel permutations, the observed forward law is $\bar P=|G|^{-1}\sum_{g\in G} g_*P$. The optimal success probability is $(1+\mathrm{TV}(\bar P,R_*\bar P))/2$. If some permutation implements reversal on the law then the two mixtures agree. This implication is distribution free.

For a centered **Gaussian film** with covariance $K$, equality holds **if and only if** $RKR^\top=gKg^\top$ for some $g$ in the group. To see the necessity, collect all distinct covariance matrices in the two finite mixtures. Choose a vector $x$ for which the quadratic forms $x^\top K_jx$ are all distinct. The excluded vectors lie on finitely many proper quadratic zero sets. Evaluating the characteristic functions along $tx$ gives mixtures of exponentials in $t^2$ with distinct rates. Equality forces all coefficients equal, by successively removing the slowest decaying term. Thus both covariance orbits coincide. This argument also covers singular projected covariances. It uses standard finite mixture identifiability.

For two stationary scalar channels the covariance has blocks

$$
K=\begin{pmatrix}B&M\\M^\top&E\end{pmatrix}.
$$

Within-channel reversal preserves $B,E$ and transposes the cross block $M$ by stationarity. Exchanging channels transposes $M$ and interchanges $B,E$. Thus **both** $M\ne M^\top$ and $B\ne E$ are necessary and sufficient for some time advantage under a fair hidden swap. At equal population variances the second condition asks for unequal autocorrelation functions in the observed window. Mean subtraction commutes with both operations, so apply the same test to the projected blocks. The mixture's covariance alone is time symmetric. Its full distribution can still distinguish playback.

Three channels give a useful exception to the intuition that different marginal memories are always required. Take a Gaussian cycle with edge weights $w_1,w_2,w_3$ and independent noise covariance $I-AA^\top$, where $A$ advances each component one place and scales it by the edge weight. Stationary covariance is $I$, and $A^3=w_1w_2w_3 I$. All scalar autocorrelations are identical. Reversal transposes $A$. A reflection of the triangle fixes one edge and exchanges two. If the weights are distinct no relabeling implements reversal. A repeated weight allows a reflection. For centered clips of at least three frames the lag-one information survives. Indeed the covariance of successive differences is $2A-I-A^2$ up to transpose. The positive off-diagonal entries identify the directed edges for these positive weights. If the two reflected templates are equally likely a priori, the mixture is reversible regardless of the weights.

## 3. Two ways to choose a direction without a known graph

Let $X$ and $Y$ be consecutive states in a stationary Markov chain and suppose all information quantities below are finite. The labels of the coordinates are consistent across time. Define the conditional total correlation

$$
T_f=E_X D_{\rm KL}\left(P(Y|X)\,\middle\|\,\prod_i P(Y_i|X)\right).
$$

Define $T_b$ by interchanging $X,Y$. For any product kernel $\prod_i k_i(X_i|Y)$ the mean reverse conditional KL divergence to that kernel decomposes into

$$
T_b+\sum_i E_Y D_{\rm KL}\big(P(X_i|Y)\Vert k_i(X_i|Y)\big).
$$

This follows by adding and subtracting the logs of the reverse conditional marginals. Thus $T_b$ is the least possible conditional divergence to a product of reverse updates. The optimizing product need not preserve the stationary marginal. If the true forward updates are independent given $X$, then $T_f=0$. Choosing the forward kernels in the reverse fit yields

$$
0\le T_b\le D=D_{\rm KL}(P_{XY}\Vert P_{YX}).
$$

The KL directions agree by the swap involution. Equality on the right requires every reverse marginal kernel to equal its forward counterpart. Under stationarity and forward factorization this also gives $T_b=0$ by equality of the two joint conditional entropies. The cycle shows $D>0$ with $T_b=0$.

For a second rule define the added predictive information for component $i$ as $L_{i,f}=I(Y_i;X_{-i}\mid X_i)$, and define $L_{i,b}$ analogously. These quantities use the other components collectively. This subscripted $L_i$ is unrelated to the labeled advantage in Section 1. At stationarity,

$$
T_b-T_f=\sum_i (L_{i,f}-L_{i,b}).
$$

Expand the conditional entropies. The joint terms and each component's own conditional entropy cancel by stationarity. The rule based on independent errors chooses the larger sum of predictive gains. The **autonomous component** rule chooses the smaller minimum gain. If some coordinate has a forward transition depending only on itself, that minimum is zero. This property survives any fixed number of hidden Markov steps by iterating the autonomous kernel. It selects a unique direction only when no coordinate is autonomous in reverse. The two rules use different assumptions and can disagree.

For Gaussian data the scores use $T=\tfrac12\log(\prod_i Q_{ii}/\det Q)$ and $L_i=\tfrac12\log(\sigma^2_{i,\rm own}/Q_{ii})$, where $Q$ is the full regression residual covariance. Sample estimates have finite-sample error and need not obey stationary identities exactly. None of these scores measures physical heat.

## 4. A cancellation between memory and coupling

Consider the stationary Gaussian recursion with independent unit innovations before any rescaling,

$$
Z_{t+1}=A Z_t+\epsilon_{t+1},\qquad A=\begin{pmatrix}a&0\\c&b\end{pmatrix},\qquad |a|,|b|<1.
$$

Put $k=1-ab$. For $S=ASA^\top+I$ one obtains

$$
S_{11}=\frac1{1-a^2},\quad S_{12}=\frac{acS_{11}}{k},\quad
S_{22}=\frac{1+c^2 S_{11}(1+ab)/k}{1-b^2},\quad
\det S=\frac{S_{11}(1+c^2/k^2)}{1-b^2}.
$$

The lag difference $(AS)_{21}-(AS)_{12}=c/k$ gives $D=c^2/k$ nats per transition by subtracting the expected forward and reverse squared residuals and dividing by two. This $D$ describes the full labeled stationary transition before clip centering. The difference in **normalized** lag-one autocorrelations is

$$
\delta=\frac{(1-a^2)[a-b(1+D)]}{1-a^2+D(1+ab)} .
$$

Standardize each channel to unit stationary variance. All powers of $A$ are linear combinations of $I,A$ by Cayley–Hamilton. Consequently equality of the lag-one autocorrelations implies equality at every lag. For $c\ne0$, at least three frames and unknown levels, the channel exchange hides the entire arrow precisely at

$$
\boxed{a=b(1+D).}
$$

To check centering, the variance of a first difference retains the lag-one autocorrelation difference. The cross-lag asymmetry of successive differences is proportional to $(2-a-b)c/k$, which cannot vanish for stable $a,b$ and nonzero $c$. With two frames and both levels removed, reversal simply negates all differences and a centered Gaussian law is unchanged.

At any prescribed $D>0$ choose $0<a<1$, $b=a/(1+D)$ and $c^2=D(1-ab)$. The labeled divergence can grow without bound while the role-hidden observer guesses forever. The equal-scale convention matters. Known, physically distinct units or noise levels may reveal the roles.

### Reverse errors and sampling

In innovation units the reverse matrix and covariance are $A_b=SA^\top S^{-1}=Q_b A^\top$ and $Q_b=(S^{-1}+A^\top A)^{-1}$. Stationarity implies $\det Q_b=1$ by taking the joint determinant in both orders. Direct substitution yields

$$
t=(Q_b^{-1})_{12}=\frac{c[b(1+D)-a]}{1-ab+D},\qquad T_b=\tfrac12\log(1+t^2).
$$

For nonnegative retentions, $|b(1+D)-a|\le1-ab+D$ and $c^2\le D$, hence $T_b\le\tfrac12\log(1+D)$. The bound is approached as $a=0,b\to1$ at fixed $D$. It need not hold for a binary process.

For stride $m$, write $A^m=u_m A+v_m I$ with $u_m=\sum_{j=0}^{m-1}a^j b^{m-1-j}$. The sampled residual covariance is $Q_m=S-A^mS(A^m)^\top$. Expanding both directions gives $Q_{b,m}-Q_m=u_m^2(Q_b-I)$. In particular the forward off-diagonal is $F_m=c\sum_{j=1}^{m-1}a^j u_j$ and the backward one is $F_m-u_m^2 t$. Both determinants are equal. The sign of the independent-update score is therefore the sign of

$$
(F_m-u_m^2t)^2-F_m^2 .
$$

Hidden steps can reverse this sign. In contrast $(A_b)_{21}=-at$ and $(A_b)_{12}=cS_{11}/(k\det S)$. Each reverse cross coefficient is multiplied by $u_m$ at stride $m$. For positive retentions, nonzero coupling and $a\ne b(1+D)$, both remain nonzero at every finite stride. Positive conditional variances then make both reverse predictive gains strictly positive. Special cases include $a=0$ and $a=-b$ at even strides. In practice very small positive gains are hard to estimate.

### Projecting out the levels

The [likelihood implementation](../coupling_models.py) evaluates the stationary initial density and all transition densities, minimizing their total squared error over one unknown offset per channel. Integrating out a common shift gives the projected density up to a common factor. The Gaussian integration factor is the same under time reversal or role permutation since these preserve the shift subspace and its volume. The code **averages likelihoods** over assignments. The [tests](../test_coupling.py) compare the resulting ratios with direct first-difference covariances. Standardized scales are available to these likelihood benchmarks. The fitted scores estimate their own scale and intercept.

## 5. A non-Gaussian example

Let independent flips $U,V$ have probabilities $u,v$ and update simultaneously by $X'=X\oplus U$, $Y'=X\oplus Y\oplus V$. The uniform law on both bits is stationary. $X$ is a reversible symmetric chain. The increments of $Y$ modulo two are $X\oplus V$, a reversible observation of $X$. The initial uniform $Y$ is independent of the increments, as is the final one, so the scalar $Y$ path is reversible too.

Given the next state, the two errors in recovering the old bits are $U$ and $U\oplus V$. Thus $T_b=h(u+v-2uv)-h(v)$ with $h$ binary entropy in nats. The driver also remains autonomous in reverse. Across two elementary steps the increments are $(U_1\oplus U_2,U_1\oplus V_1\oplus V_2)$, independent of the old state. Sampling at that stride gives a symmetric random walk on two bits. No classifier can orient it.

## Context and scope

- [Yakowitz and Spragins (1968)](https://doi.org/10.1214/aoms/1177698520) treat finite mixture identifiability. Section 2 gives the needed Gaussian argument directly.
- [Bauer et al. (2016)](https://proceedings.mlr.press/v48/bauer16.html) discuss representation in both directions for Gaussian vector time series. Independence of innovations from past observations differs from requiring independent components within each innovation.
- [Winkler et al.](https://arxiv.org/abs/1509.07636) and [Kořenek and Hlinka (2021)](https://doi.org/10.3390/e23081067) examine reversal of Granger structure. Equality to a permuted, standardized film law differs from transposition of a coefficient matrix in fixed innovation units.
- [Ito, Oizumi and Amari](https://arxiv.org/abs/1810.09545), especially equations 21–25, give related forward and backward stochastic interactions and transfer entropies for two components.
- [Land et al.](https://vbn.aau.dk/ws/files/36461/2005-transit_land_huettinger_hoeher_huber.pdf) study information combining. [Kontorovich and Avital (2025)](https://proceedings.mlr.press/v272/kontorovich25a.html) bound optimal error for independent advice. Here the clue predicts a nuisance label while the target is playback. This calculation uses standard binary testing, symmetry and convexity. Priority of the particular formulation is open.
