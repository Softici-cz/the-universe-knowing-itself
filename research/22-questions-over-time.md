# Can we ever run out of questions?

*The Universe Knowing Itself · Research note 22 · Rounds 11–12 · 15 December 2026*

“Why is it dark?” Earth has turned our part of the world away from the Sun. “Then why don't all the other stars light up the sky?” The second question exposes an assumption the first answer left untouched. Follow it far enough and you reach the [dark-sky problem](https://science.nasa.gov/solar-system/skywatching/night-sky-network/looking-beyond-the-stars-septembers-night-sky-notes/).

A child can set an investigation in motion without knowing how to finish it. How much of that intuition can we put into mathematics?

## Every question and all questions

Fix a set of questions. Write $A(q,t)$ if we have obtained a justified answer to $q$ by time $t$. The following implication fails even if every answer is retained forever.

$$
\bigl(\forall q\;\exists t\;A(q,t)\bigr)
\quad\nRightarrow\quad
\bigl(\exists t\;\forall q\;A(q,t)\bigr).
$$

**Counterexample.** Number sealed envelopes by the positive integers. Open envelope $q$ on day $q$. Its contents supply the answer to question $q$. Then $A(q,t)$ means $q\le t$. Every question is eventually answered. On any proposed last day $t$, envelope $t+1$ is still sealed.

This establishes logical compatibility. It leaves open which scientific questions are answerable. Conversely, an infinite list can have a short description. Knowing a single positive integer exactly determines its divisibility by every prime.

## Questions that do not yet occur to us

An evaluator fixes a reporting horizon $T$. Let $Q_t$ contain the concrete question instances whose subjects have arisen by time $t$. The set grows cumulatively. Let $R_t\subseteq Q_t$ be those recognized by the observer and $Z_t\subseteq R_t$ those with justified answers.

$$
O_t=R_t\setminus Z_t,\qquad
P_t=Q_t\setminus R_t,\qquad
F_{t,T}=Q_T\setminus Q_t.
$$

| Set | What belongs there | Example |
| --- | --- | --- |
| $O_t$ | Recognized open questions | We want to know whether the machine retains its initial setting. |
| $P_t$ | Existing questions the observer has yet to recognize | Nobody has thought to compare the first and third readings in already recorded trials. |
| $F_{t,T}$ | Later instances, classified retrospectively | The actual reading produced by a particular device first built between $t$ and $T$. |

An observer might imagine a future device today. The date of the idea, the date the particular device exists, and the date someone gains access to it may all differ. The evaluator's choice of $Q_t$ matters. Even a complete inventory of an observer's open questions cannot certify that $P_t$ is empty.

This distinction has precedents in [models of unawareness](https://arxiv.org/abs/cs/0603020) and [dynamic awareness](https://proceedings.kr.org/2020/48/). [Popper, p. 71](https://www.thebritishacademy.ac.uk/documents/4924/46p039.pdf#page=33) discusses the way an answer can expose additional ignorance.

## When does a question add information?

Two possible histories are equivalent if they give the same recorded evidence. A new measurement adds a distinction if it separates at least one such pair. Here is an example using the [lengths of two games](21-one-counter.md).

| Lengths | Sum | Remainders modulo 24 | Prime divisors of each length | Is either length a square? |
| --- | ---: | --- | --- | --- |
| 12 and 48 | 60 | 12 and 0 | 2 and 3 | No |
| 36 and 24 | 60 | 12 and 0 | 2 and 3 | Yes |

Even the infinite list of prime-divisibility answers for each length misses the multiplicities of its prime factors. One question about squares separates the two histories. These pairs were selected as examples after inspecting the data.

For $n$ fixed candidate histories already divided into $k$ distinguishable classes, at most **$n-k$ successive strict refinements** are possible. Each refinement adds at least one class, and there are at most $n$. An endless stream of questions need not produce endless gains in resolution.

## When many searches help

Suppose every investigator independently draws one length from the game in note 21. At level $m\ge2$ an investigator succeeds if the length is an $m$-th power of an integer at least 2. Its success probability is

$$
B_m=\sum_{a=2}^{\infty}\frac{4}{a^m(a^m+1)(a^m+2)}.
$$

The first term multiplied by $8^m$ tends to 4. The rest after the same multiplication is bounded by

$$
4\sum_{a=3}^{\infty}(2/a)^{3m}
\le 4(2/3)^{3m}\left(1+\frac{3}{3m-1}\right),
$$

using a decreasing integral bound. Thus $8^m B_m\to4$. With $b^m$ independent attempts for an integer $b\ge1$, the probability of at least one success is

$$
1-(1-B_m)^{b^m}\longrightarrow
\begin{cases}
0 & b<8,\\
1-e^{-4} & b=8,\\
1 & b>8.
\end{cases}
$$

This follows by taking logarithms and using $\ln(1-x)/x\to-1$. See [numerical examples](../experiments/round-12/checks/power-hits.csv) and [the calculation](../experiments/round-12/checks/crosscheck.py).

The threshold depends on the smallest allowed base and on the tail of this particular distribution. If groups of investigators share identical draws, only the number of independent groups enters the formula. Someone who can construct an example can simply write down $2^m$. Searching randomly and reasoning from a rule have very different costs.

[Previous · One counter](21-one-counter.md) · [Next · Branching worlds](23-branching-worlds.md) · [Research index](README.md) · [CC BY-SA 4.0](../LICENSE)
