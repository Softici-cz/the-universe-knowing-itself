# What makes time direction visible?

[Experiments and evidence](README.md) · [Models](../arrow_models.py) · [Signed examples](general.json) · [Scale calculations](scale.json)

Throughout, the starting value before the film is hidden. A **direction convention** is still needed. For example, we may know that a relaxation tends to slow down or that channel X drives channel B. All measured coordinates here are even under reversal. A velocity or other odd variable would also need a sign change.

## 1. What holds for any recording

Let $P$ denote the probability law of the *observed* clip under forward playback, including any selection, sampling, nuisance averaging and processing. The other hypothesis is $Q=R_*P$, where $R$ reverses the clip and $R^2=I$. With equal prior probabilities, choose the more likely orientation and break ties fairly. For densities relative to $P+Q$,

$$
p_{\rm best}=\frac12\int\max(p,q)=\frac{1+d}{2},\qquad
d=\frac12\int|p-q|=\mathrm{TV}(P,Q).
$$

This is a property of the whole path distribution. A particular statistic may perform worse. If admissible forward laws include both $P$ and $Q$ and nothing fixes their labels, the two accuracies of any given rule sum to one. Hence no such rule guarantees more than chance. Missing initial conditions and missing conventions are different inference problems.

Write $D=D_{\rm KL}(P\Vert Q)$ in nats. Reversal interchanges $P$ and $Q$, so the reverse divergence is identical. Mapping each path to the decision above gives two binary laws with success parameters $(1+d)/2$ and $(1-d)/2$. The data processing inequality gives

$$
D\ \ge\ d\log\frac{1+d}{1-d}.
$$

This also follows from [Sason, Proposition 4](https://arxiv.org/abs/1403.7164). It gives an upper bound on accuracy. The sparse example below shows why its converse fails. For context on distinguishing forward and backward ensembles see [Feng and Crooks](https://doi.org/10.1103/PhysRevLett.101.090602) and [Roldán et al.](https://arxiv.org/abs/1508.02018). We do not infer thermodynamic entropy production from the astronaut data.

## 2. A signed relation for any fixed triple

Let $Y_i=m_i+\epsilon_i$, with the noiseless values $m_i$ held fixed. Assume that the additive error vector is invariant under reversal and under a simultaneous sign flip, with a continuous joint density for its two contrasts. Independent errors are sufficient when identically distributed and symmetric. Correlated errors can also qualify. Define

$$
d_0=m_1-m_0,\quad d_1=m_2-m_1,\quad
a=m_0-m_2,\quad b=m_0-2m_1+m_2,
$$

$$
U=\epsilon_0-\epsilon_2,\qquad V=\epsilon_0-2\epsilon_1+\epsilon_2 .
$$

Call the larger absolute change earlier. In chronological order the difference of the two squared changes is $(a+U)(b+V)$. The rule is correct when this is positive. Reversal flips $U$ alone. The simultaneous sign flip together with reversal flips $V$ alone. Conditional on $|U|,|V|$, the four sign patterns are equally likely.

If either noise magnitude exceeds the corresponding signal contrast, at least one sign is fair and independent of the other sign conditional on the magnitudes. Otherwise the product has the sign of $ab$. Thus the exact probability for this rule is

$$
p_{\rm slow}-\frac12
=\frac12\,\mathrm{sgn}(ab)\Pr\bigl(|U|<|a|,\ |V|<|b|\bigr)
=2\bar g_{a,b}(d_0^2-d_1^2).
$$

Here $\bar g_{a,b}$ is the average joint density on that centered rectangle. The gain is zero if either contrast vanishes. The second equality uses $ab=d_0^2-d_1^2$. No distribution for the starting state appears. The difference of squares supplies the **sign** whenever the density factor is positive. A calibrated probability also requires the noise law. With a random latent path one must average the conditional results. Noise that depends on the path needs the symmetries conditional on that path.

### Where memory enters

For equally spaced values of a scalar autonomous system $m_{i+1}=\phi(m_i)$ with $d_0\ne0$,

$$
R_{\rm step}=\frac{\phi(m_1)-\phi(m_0)}{m_1-m_0}=\frac{d_1}{d_0},\qquad
p_{\rm slow}-\frac12=2\bar g_{a,b}\,d_0^2(1-R_{\rm step}^2).
$$

$R_{\rm step}$ measures how much of a **difference between two states** survives one step. It is a secant slope across the visited interval. It equals the usual retention $r$ for an affine relaxation. For a nonlinear response it can differ from the derivative at the first state. For a driven or partially observed system, the ratio of adjacent changes need not measure memory at all. The formula uses latent changes. Plugging in noisy increments from the very same clip would be circular.

Take smooth $m(t)$ and a fixed error law with density $g$ continuous at the origin. As the interval $\Delta$ shrinks, Taylor expansion gives $a=-2\dot m\Delta+O(\Delta^2)$ and $b=\ddot m\Delta^2+o(\Delta^2)$. Consequently,

$$
p_{\rm slow}-\frac12=-4g(0,0)\dot m\,\ddot m\,\Delta^3+o(\Delta^3).
$$

For a one-dimensional autonomous flow $\dot m=f(m)$, neighboring states obey the linearized equation $\dot\delta=f'(m)\delta$. At a locally contracting point define $\tau_{\rm loc}=-1/f'(m)$. Since $\ddot m=f'(m)\dot m$, this gives

$$
p_{\rm slow}-\frac12=4g(0,0)\,\frac{\dot m^2}{\tau_{\rm loc}}\,\Delta^3+o(\Delta^3).
$$

The local signal grows with adaptation speed squared at fixed contraction time. Slower contraction reduces it at fixed speed. These quantities may co-vary. This local result assumes the noise contrast distribution stays fixed as sampling gets finer. It does not apply unchanged to a continuous noise process whose adjacent samples become perfectly correlated.

### Cancellation over a longer record

Apply the three-frame rule to overlapping windows and sum the *expected signed gains*. For $N$ intervals of length $\Delta=T/N$, write $d_i=m((i+1)\Delta)-m(i\Delta)$. Replacing each average density by $g(0,0)$ telescopes the sum. The absolute replacement error is at most $2\omega\sum_i|d_i^2-d_{i+1}^2|$, where $\omega$ is the largest deviation from $g(0,0)$ on any rectangle used. For a twice continuously differentiable path over a fixed duration and the same error law in each window, $\omega$ tends to zero and the sum of absolute differences is $O(\Delta^2)$. Hence

$$
\lim_{\Delta\to0}\Delta^{-2}\sum_{i=0}^{N-2}(p_i-\tfrac12)
=2g(0,0)\bigl(\dot m(0)^2-\dot m(T)^2\bigr).
$$

Opposite local signals can cancel even on a highly structured path. The sum is a diagnostic of local decisions. It gives neither accuracy for the full recording nor an independent sample count. [Numerical checks](../arrow_general.py) use $4/(1+t)$, $(1+t)^2$ and $4e^{-t/4}\cos(2t)$ over $[0,1]$.

## 3. Exponential relaxation and the number of frames

Use $Y_j=\mu+A r^{k+j}+\sigma Z_j$, with $Z_j$ independent standard normal variables, $r=e^{-\Delta/\tau}$ and delay $k$ intervals. Write $s=|A|r^k/\sigma$. Gaussian $U,V$ are uncorrelated and independent with variances $2\sigma^2,6\sigma^2$. Inserting the two contrasts into the rectangle yields

$$
p_3=\frac12+\frac12\,\mathrm{erf}\!\left(\frac{s(1-r^2)}2\right)
                    \mathrm{erf}\!\left(\frac{s(1-r)^2}{\sqrt{12}}\right).
$$

For weak signal the leading gain is proportional to $r^{2k}(1-r)^3(1+r)$. Its maximum occurs at $r=2k/(1+\sqrt{1+4k(k+2)})$ for $k>0$. With no wait the fastest relaxation wins. With a wait a fast system can be finished before frame one.

For $n$ frames and known $r$, subtract the sample mean from the vector $(1,r,\ldots,r^{n-1})$ to obtain $q$. Write $q^R$ for its reverse. Fitting the offset and signed amplitude separately under each orientation selects the larger absolute inner product. The decision depends on the product of the projections onto $q+q^R$ and $q-q^R$. These vectors are orthogonal because $q$ and $q^R$ have equal norms. Each projected Gaussian signal has mean in noise units of magnitude $s\|q\pm q^R\|/2$. This gives the same formula as above with the two error function arguments replaced by $s\|q\pm q^R\|/(2\sqrt{2})$. With only two frames $q+q^R=0$. After eliminating the level the lone signed difference has the same law in both directions for balanced signs. Three frames give exactly the slowing rule for $r<1$.

## 4. Why a ratio of two thirds appears

Let $m(t)=\mu+A F(t/\tau)$, with $F(0)=1$, $F'(0)=-1$. This defines the **initial slope time** $\tau$. Write $z=w/\tau$ at a fixed wait $w>0$. For fixed $z$ and $\Delta/w$ tending to zero, the leading gain is

$$
4g(0,0)A^2(\Delta/w)^3 H(z),\qquad H(z)=z^3[-F'(z)]F''(z).
$$

- For $F(z)=e^{-z}$, $H(z)=z^3e^{-2z}$.
- For $F(z)=(1+z/p)^{-p}$ with $p>0$, $H(z)=(1+1/p)z^3(1+z/p)^{-2p-3}$.

Both log derivatives vanish only at $z=3/2$, and the functions decay to zero on either side at the limits. For these curves the magnitudes of the first and second derivatives decrease. With $h=z\Delta/w$, the contrasts are bounded by $2|A|h|F'(z)|$ and $|A|h^2 F''(z)$. The bounds tend uniformly to zero as $\Delta/w$ shrinks. For a fixed continuous density positive at the origin they bound the scaled gains in the tails by a constant times $H(z)$. On compact interior intervals Taylor expansion is uniform. Thus the maximizing $\tau/w$ tends to $2/3$.

The two-rate curve $(e^{-0.2z}+e^{-1.8z})/2$ has the same normalization, yet $H(1.02750)=0.06559$ exceeds $H(1.5)=0.05618$. It is a direct counterexample. Even the clock definition matters. For the power family the time to reach $1/e$ is $\tau p(e^{1/p}-1)$, making its limiting ratio to the wait about 1.1455 for $p=1$. The optimum compares systems at fixed wait and signal. It gives no universal biological constant.

[The scale script](../arrow_scale.py) uses analytic Gaussian integrals. For independent unit-variance Laplace and uniform errors it integrates the positive quadrant of the rectangle by Gauss–Legendre quadrature, split at $u=v$. In general the joint density there is $\frac12\int f(x)f(x-u)f(x-(u+v)/2)\,dx$ for a common error density $f$. Sorting the three shifts yields the piecewise formulas in the code. The Gaussian correlation control holds correlation at lag one fixed at 0.6.

## 5. Stationary memory with a hidden arrow

Take independent standard normal sequences $X_t,Z_t$ and

$$
B_{t+1}=rB_t+\beta X_t+\sigma Z_{t+1},\qquad
\beta=G(1-r),\qquad 0\le r<1 .
$$

At stationarity the starting response has variance $S=(\beta^2+\sigma^2)/(1-r^2)$ and is independent of the future inputs. Every single fixed scalar projection of $(X,B)$ is stationary Gaussian. Its covariance is even in lag, so all its finite Gaussian distributions are unchanged by reversal. No scalar-only procedure beats chance on this model. See [Lucente et al.](https://arxiv.org/abs/2205.08961).

With both channel identities and a known positive coupling, use the product $(2X_1-X_0-X_2)(B_2-B_0)$ without either level. Its factors have covariance $(2-r)\beta$ and variances $6$ and $2(\beta^2+\sigma^2)$. The bivariate normal sign identity gives

$$
p_{\rm lag}=\frac12+\frac{1}{\pi}\arcsin\!\left(\frac{(2-r)\beta}{\sqrt{12(\beta^2+\sigma^2)}}\right).
$$

If model parameters are available, use both first-difference sequences together as $v$. With covariance $C$ for $v$ and within-channel reversal matrix $J$, reversing changes $v$ to $-Jv$. The log likelihood ratio is $\tfrac12 v^\top(JC^{-1}J-C^{-1})v$. This is optimal for the level-free Gaussian observations. With only two frames the two differences both change sign, so their law is invariant.

As a separate comparator with known population levels, use full observations. Both hypotheses include the stationary marginal density of the proposed first response. The expected log marginal difference is zero. Each forward innovation has expected square $\sigma^2$. The reverse residual $B_t-r B_{t+1}-\beta X_{t+1}$ has expected square $\sigma^2+2\beta^2$. Thus the full divergence is $(n-1)\beta^2/\sigma^2$. Subsampling every $m$ steps replaces $r,\beta,\sigma^2$ by $r^m,\beta r^{m-1},(\beta^2+\sigma^2)\sum_{j=0}^{m-1}r^{2j}-\beta^2r^{2m-2}$, since intermediate inputs go unseen.

For $r=0$ replace the Gaussian input by zero with probability $1-u$ and by equally likely $\pm 1/\sqrt{u}$ otherwise. The variance and full divergence remain unchanged. The stationary marginal is a three-component Gaussian mixture. If all $n+1$ inputs including the preceding one are zero the clip is reversible. Even a perfect classifier on all other clips could score at most $1-\tfrac12(1-u)^{n+1}$. This tends to chance with fixed positive divergence. Rare, very informative paths can dominate a mean log likelihood ratio.
