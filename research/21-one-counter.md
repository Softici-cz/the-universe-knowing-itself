# One counter, three constants and infinitely many questions

*The Universe Knowing Itself · Research note 21 · Round 11 · 15 December 2026*

Put a pointer at zero on a dial with 24 positions. Move it forward once per draw. At the end of the game all we see is the final position. A game of length 2 and a game of length 26 leave exactly the same record.

With three sets of marks on this dial, the average readings are π, the [Mean Waiting Constant τ](constants/C.md) and the [Branch Switching Constant σ](constants/D.md). A separate question about each prime gives infinitely many more transcendental numbers. The proof explains why the dial can stop at 24 positions and what that restriction costs.

## A different game

Draw two independent uniform thresholds on $[0,1]$ and hold them fixed. Keep drawing fresh independent uniform values until the first value that fails to fall below **both** thresholds. Let $K$ count these draws, including the failure, excluding the two thresholds.

Their minimum $t$ has density $2(1-t)$. Thus for $k=1,2,\ldots$,

$$
w(k)=\Pr(K=k)=2\int_0^1(1-t)^2t^{k-1}dt
=\frac{4}{k(k+1)(k+2)}.
$$

This is the [Yule–Simon distribution](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.yulesimon.html) with parameter 2. Its tail is $\Pr(K\ge k)=2/[k(k+1)]$ and its mean is 2. In [the earlier game](18-four-constants.md) the **length itself** had mean $\tau$. Here the **scores** carry the constants.

## Marking the dial

Read the row at index $K\bmod m$, starting with index zero. Divide that entry by the last column. Every period $m$ divides 24.

| Target mean | Period | Entries starting at zero | Divisor |
| --- | ---: | --- | ---: |
| π | 4 | 2, 3, 4, 3 | 1 |
| τ = C | 12 | 2, 2, 3, 3, 3, 3, 4, 3, 2, 2, 3, 3 | 2 |
| σ = D | 8 | 7, 4, 1, 7, 1, 4, 7, 4 | 8 |

At position 2 the three readings are $4,3/2,1/8$. The tables were designed using the desired means. The independent mathematical question is how much information is sufficient to realize them.

### Verify the means

For a periodic score $f$ of period $m$, sum a geometric series before integrating. The mean is the integral from 0 to 1 of

$$
H_f(t)=2(1-t)^2\frac{\sum_{j=1}^m f(j)t^{j-1}}{1-t^m}.
$$

Write $L(P)=P'(t)/P(t)$, $U=1+t^2$, $V=1+t$, $W=1-t+t^2$, $X=1-t^2+t^4$ and $Y=1+t^4$. Expanding the rows and clearing denominators gives

$$
\begin{aligned}
H_\pi &= 2-4t+4/U,\\
H_\tau &= 1-2t+1/U+(1-t^2)/(2X)\\
&\quad+(L(U)-L(V))/3+L(W)/6+L(X)/12,\\
H_\sigma &=5/2-7t/4-15(1-t^2)/(8Y)\\
&\quad+(3L(U)+6L(V)-9L(Y))/16.
\end{aligned}
$$

The logarithmic derivatives cancel after integration. At zero all five polynomials are 1. At one, $U,V,Y$ are 2 and $W,X$ are 1. The integral of $1/U$ is $\pi/4$. The other two integrals follow by differentiating $\operatorname{artanh}(a t/U)/a$ with $a=\sqrt{3}$ for $X$ and $a=\sqrt{2}$ for $Y$. This gives exactly the [two logarithms in the definitions](constants/D.md#the-shared-structure-of-c-and-d). The [rational check](../experiments/round-11/counter.py) verifies the three integrand identities.

## One question for each prime

Return to the full length. For each prime $p$, ask whether $p$ divides $K$. Write

$$
A_p=\sum_{j\ge1} w(pj),\qquad
A_2=3-4\ln 2,\qquad A_3=3-\ln 3-\pi/\sqrt{3}.
$$

**Claim.** The numbers $1,\pi,\tau,\sigma$ together with all $A_p$ for prime $p$ are linearly independent over the algebraic numbers. In particular every $A_p$ is transcendental. The statement concerns every finite linear combination. General polynomial relations are a different question.

### Proof

Put $g(n)=2(f(n)-2f(n-1)+f(n-2))$ and extend $f$ periodically to all integers. Use $w(k)=2/k-4/(k+1)+2/(k+2)$ in finite sums and shift indices. The upper boundary tends to zero, giving

$$
\mathbb E f(K)=3f(0)-2f(-1)+\sum_{n\ge1}\frac{g(n)}{n}.
$$

Let $\zeta_m=\exp(2\pi i/m)$ and $\widehat g(a)=m^{-1}\sum_{n=0}^{m-1}g(n)\zeta_m^{-an}$. The zero coefficient vanishes. Fourier inversion and the logarithmic series, first inside the unit disc and then by Abel's limit, turn the sum into

$$
-\sum_{a=1}^{m-1}\widehat g(a)\operatorname{Log}(1-\zeta_m^a).
$$

For any proposed finite relation choose a number field $F$ containing the arguments of all logarithms involved. For each prime $\ell$ assign a logarithm the value

$$
V_\ell(\operatorname{Log} x)=
\frac{v_\ell(\lvert N_{F/\mathbb Q}(x)\rvert)}{[F:\mathbb Q]}.
$$

Here $N$ is the field norm and $v_\ell$ counts the exponent of $\ell$ in a rational number. Clearing denominators and exponentiating any rational relation shows that this assignment respects it. Choose a rational basis among the logarithms. By [Baker's theorem, equation (28)](https://arxiv.org/pdf/2010.10256#page=11) that basis together with 1 is linearly independent over the algebraic numbers. We may therefore extend the assignment linearly over that field with $V_\ell(1)=0$.

For the indicator of multiples of $p$, the conjugates $1-\zeta_p^a$ multiply to $p$. Their normalized valuations are $1/(p-1)$ for $\ell=p$ and zero otherwise. The Fourier coefficients sum to $g(0)$, which is 4 for $p=2$ and 2 for every other prime. Hence $V_p(A_p)=-g(0)/(p-1)\ne0$. All other $A_\ell$ have value zero under $V_p$. The arguments $-1,2+\sqrt{3},1+\sqrt{2}$ are units, so $V_p$ kills $\pi,\tau,\sigma$ as well. Applying each $V_p$ removes every prime coefficient. [Note 18](18-four-constants.md#what-kind-of-relation-have-we-established) proves independence of the remaining four numbers.

## Why the counter needs 24 states

The counter has a fixed starting state, a single deterministic time-independent transition per draw, no clock or extra input, and algebraic scores at the end. Consider any such finite counter. Its states eventually repeat with a period $m$ no larger than their number. A finite initial segment changes the mean by an algebraic number because every $w(k)$ is rational.

The Fourier formula expresses each mean using algebraic numbers and logarithms of elements of $\mathbb Q(\zeta_m)$. To realize $\tau$, Baker's theorem forces $\ln(2+\sqrt{3})$ into the rational span of those logs and $i\pi$. Otherwise a rational basis including it would contradict the formula for $\tau$. The same argument applies to $\ln(1+\sqrt{2})$ for $\sigma$. Exponentiation after clearing denominators puts a positive integer power of each base in $\mathbb Q(\zeta_m)$.

Each power generates its quadratic field, since its conjugate has reciprocal absolute value and cannot equal it. The [quadratic field criterion, Lemma 1](https://people.math.carleton.ca/~williams/papers/pdf/207.pdf#page=3) therefore requires $12\mid m$ and $8\mid m$. Their least common multiple is 24. The dial attains this bound. This counts the states of the length counter alone. A device with access to the actual readings has different options.

[Reproduce the scores](../experiments/README.md#round-11) · [Next · Questions over time](22-questions-over-time.md) · [Research index](README.md) · [CC BY-SA 4.0](../LICENSE)
