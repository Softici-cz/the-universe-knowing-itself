# Two Different Histories, One Snapshot

*The Universe Knowing Itself · Research note 19 · Round 10 · 14 December 2026*

One world keeps its parameter for the lifetime of a game. The other redraws it after about 86% of successes. By changing which games we observe, we can make their **entire observed distributions** agree. Watching two more steps separates them.

Try **Cycle memory** in [Four Constants](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/four-constants.html). Select **Matching rate** and change the number of successes. The gold curve weights long games more heavily. The green one describes the games still alive after the selected number of steps.

## Survival can stabilise a distribution

Start with $y$ uniform on $[0,1]$ and $p(y)=(1-y^2)^2/4$ as in [note 17](17-why-seven.md). After a success, keep $y$ with probability $r$ or draw it again uniformly. In the original game $r=1$ because redrawing a branch preserved $y$.

Let $g_n$ be the density of $y$ at the start of the block following $n$ successes. Let $q_n$ be the chance of the next success in that group. Conditioning and applying the redraw give

$$
g_0=1,\quad q_n=\int_0^1p g_n\ \mathrm{d}y,\qquad
g_{n+1}=1-r+\frac{r p g_n}{q_n}.
$$

For $0<r<1$ the unique limiting density and success probability are

$$
g_*(y)=\frac{(1-r)\lambda}{\lambda-rp(y)},\qquad
1=(1-r)\int_0^1\frac{p(y)}{\lambda-rp(y)}\ \mathrm{d}y,\qquad r/4<\lambda<1/4.
$$

The integral on the right decreases continuously from infinity to a value below one. Integrating the fixed point equation gives normalisation. To see convergence, use the unnormalised update $Tu=rp u+(1-r)\int p u$. Divide $T^n 1$ by $\lambda^n g_*$. Each ratio at the next step is a mixture of the current ratio at that point, with weight $rp(y)/\lambda$, and the same average across all points with density $p g_*/\lambda$. Its range shrinks by a factor at most $r/(4\lambda)<1$ per step. Initial ratios have a positive lower bound. Normalisation therefore gives uniform convergence.

At $r=0$ the density stays uniform. At $r=1$ the surviving mass concentrates near zero. Example limiting chances are 13.3333% at zero retention, 17.1247% at half retention and 25% at full retention. The unconditional chance of reaching $n$ successes is at most $4^{-n}$ in every case. A stable distribution among survivors can coexist with eventual extinction of every single run almost surely.

## The matching rate

Observe the full-retention world at a random block in a long sequence of independent games, counting the last failed block too. Since the expected duration at $y$ is $1/(1-p(y))$, the density sampled this way is

$$
g_{\mathrm{time}}(y)=\frac{1}{C(1-p(y))},\qquad C=\int_0^1\frac{dy}{1-p(y)}.
$$

Now observe a late block among survivors in the second world. Set $r=r_*=1-1/C$. Substituting $\lambda=r_*$ in the fixed point equation works because $\int p/(1-p)=C-1$. It gives $g_*=g_{\mathrm{time}}$ pointwise. This choice was derived to make the snapshots match.

| Future within the selected game | Random block, full retention | Late survivors, retention $r_*$ |
| --- | ---: | ---: |
| Next success | 14.2052% | 14.2052% |
| Two successes in succession | 2.7658% | 2.0179% |
| Second succeeds given first succeeded | 19.4707% | 14.2052% |

The two-step probabilities are $\mathbb E[p^2]=1-(1+2/15)/C$ and $(\mathbb E p)^2=r_*^2$ under the matched law. Their difference is exactly the variance of $p$. One extra time interval exposes what arbitrarily many disconnected snapshots miss.

## A second appearance of e

At $r=1$, dividing consecutive beta integrals gives

$$
q_n=\frac{(2n+1)(2n+2)}{(4n+3)(4n+5)}
=\frac14\left(1-\frac1{2n}+O(n^{-2})\right).
$$

It follows that $(q_{2n}/q_n)^{4n}\to e$. For any fixed $r<1$ the same limit is one, by the geometric convergence above or by immediate reset. Finite depths can mislead. At $r=0.95$ this diagnostic is 2.035 at $n=16$ and 1.00045 at $n=2048$. Histories long enough to estimate it are exceptionally rare.

This is a model of conditioning on survivors. A physical theory of cycles would have to supply both the dynamics and a way to sample such histories. A guaranteed single successor with no selection would require a separate calculation.

[Reproduce round 10](../experiments/README.md#round-10) · [Next · Counting crossings](20-counting-crossings.md) · [Index](README.md) · [CC BY-SA 4.0](../LICENSE)
