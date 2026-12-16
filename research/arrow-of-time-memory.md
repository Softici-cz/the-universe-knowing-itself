# How much memory does it take to learn which way heat flows?

*The Universe Knowing Itself · Research note 26, further experiment · 16 December 2026*

Give an observer two bodies and a way to tell which is hotter. Make every nonzero transfer carry the same amount of energy. After each transfer, tell the observer which way it went. Can it discover a preference for heat to flow from hot to cold, while leaving open both no preference and the opposite preference?

**Four bits suffice and are necessary** in one precise version of this experiment. The observer has a source of fresh randomness, must stop on its own and must be right at least 95% of the time in each of three cases. The transfers are independent. The cases are equal odds, odds of at least 3 to 1 in the usual direction, and odds of at least 3 to 1 in the opposite direction. **Without auxiliary randomness the minimum rises to five bits.**

No fixed finite budget works for arbitrarily weak currents under those rules. The result is about learning the sign of a measurable mean. The apparatus supplies temperature comparisons, energy measurements and direction labels. An observer that must invent those concepts, rule out hidden work or establish the second law for every system faces a different problem.

[What is counted](#what-is-counted) · [Experimental checks](#from-heat-exchanges-to-a-decision) · [Exact bound](#the-minimum-for-three-decisions) · [Deterministic proof](#without-an-auxiliary-coin) · [Related work](#related-work-and-scope-of-the-proof) · [Run the experiments](../experiments/README.md#round-13)

The [cross-system study](arrow-of-time-capacity.md) extends the bound to general independent records, including drift and rotational motion. It shows how waiting for rare events changes the memory requirement and why mean entropy production alone cannot predict it.

## What is counted?

Let $p$ be the chance of a positive sign. The observer learns from one independent sign at a time with the same unknown $p$ throughout a run. At the end it must select one of

$$
H_-:\ p\le1-p_*,\qquad H_0:\ p=1/2,\qquad H_+:\ p\ge p_* .
$$

We set $p_*=3/4$ for the main test. Intermediate biases have no accuracy guarantee. In particular a neutral verdict in the gap cannot establish equilibrium. We bound each error separately, including the total chance of reporting **either** direction at $p=1/2$. We impose no prior over the three cases.

A time-independent finite-state controller has $m$ working states and three absorbing verdict states. Its next state depends only on the current state and the new sign, with optional fresh independent randomness. The initial state distribution is independent of the source. It must stop almost surely. It has no free clock, external counter, transcript or access to the elapsed time. The stored state, including the verdict, costs $\lceil\log_2(m+3)\rceil$ bits. We count the full controller state even when a run ends early.

The transition table, its precision, temperature comparator, input conditioning, physical implementation of the random source and energy costs are outside this memory budget. At a gate of probability $137/2^{20}$, for instance, this abstraction grants a fresh random choice with that probability. A device implementing it serially may need more state. A deterministic controller has a fixed start and draws no auxiliary random numbers. It may still use all the randomness of the data.

| Decision required at 95% reliability | With fresh random choices | Deterministic |
| --- | ---: | ---: |
| Test a proposed direction, $p\le 1/2$ vs $p\ge 3/4$ | **3 bits**, 6 working + 2 verdicts | **4 bits**, example with 11 + 2 |
| Choose a direction or no current, $p_*=3/4$ | **4 bits**, 12 working + 3 verdicts | **5 bits**, example with 26 + 3 |
| Same three choices, $p_*=2/3$ | **5 bits**, 20 working + 3 verdicts | Not determined here |

The bold entries are exact minima in **bits**. For randomised rules we also determine the minimum working-state count. For deterministic rules we give constructions within the smallest bit budget, without claiming minimum state counts. Storing only the final three-way answer takes two bits. [Note 26](26-arrow-of-time.md) asks how much a sensor may record **per frame**. Here we count the memory carried **between frames**.

[Note 25](25-when-randomness-depends-on-the-observer.md) studies a deterministic number whose next digits become predictable to an observer with a growing history. Here the inputs are independent. Even with unlimited memory, an observer who already knows $p$ cannot predict the next sign better than $\max(p,1-p)$. The gain from memory is in identifying the bias shared by many signs.

## From heat exchanges to a decision

With a fixed positive energy quantum $E$ and temperatures $T_h>T_c>0$, write $X=+1$ for hot to cold and $X=-1$ otherwise. For two ideal reservoirs exchanging only this heat,

$$
\mathbb E[\Delta S_{\mathrm{reservoirs}}]
= E(1/T_c-1/T_h)(2p-1).
$$

Thus with the stated calibration a positive bias gives positive mean reservoir entropy change. We do not give the observer a formula for $p$ or tell it which hypothesis is true. An opposite bias is a diagnostic possibility. It can reflect swapped labels, an unaccounted source of work or different initial conditions. It would call for checking the experiment before drawing conclusions about the second law.

### A controlled physical model

Prepare independent two-level systems with equal level spacing and excitation probabilities $3/7$ and $1/5$. The first is hotter because its excited-to-ground ratio is larger. Swap the occupations without changing the total energy. Discard equal pairs. The forward, backward and zero probabilities per preparation are $12/35,4/35,19/35$. Hence $p=3/4$ conditional on a transfer. For Gibbs preparations the odds follow by dividing the two products of occupation probabilities,

$$
\frac{p}{1-p}=\exp[(\beta_c-\beta_h)E],
\qquad \beta_i=1/(k_B T_i).
$$

This is a simple setting for the [exchange fluctuation theorem](https://doi.org/10.1103/PhysRevLett.92.230602). Resetting the preparations is part of the laboratory protocol. Unitary exchange on an isolated pair preserves its joint entropy. The reservoir expression above is not a measurement of the entire apparatus's entropy. [Initial correlations can also change the direction of heat flow](https://doi.org/10.1038/s41467-019-10333-7).

We simulated **100,000 runs per condition** using independent preparations, including the zero transfers. At every contact a fair coin assigned the two preparations to the left and right sides. A deterministic 29-state controller saw the signs, with the input label changed as indicated. It received no condition identifier.

| Input to the controller | Positive sign share | Declared negative | Declared neutral | Declared positive |
| --- | ---: | ---: | ---: | ---: |
| Track the hotter preparation | 75.00% | 0.000% | 2.118% | **97.882%** |
| Equal preparations, each at 1/5 | 50.03% | 1.951% | **96.028%** | 2.021% |
| Forget the side assignment, retain left to right | 50.00% | 2.013% | **95.894%** | 2.093% |
| Deliberately invert the labels | 25.02% | **97.909%** | 2.091% | 0.000% |

The third row is the most revealing. The physical heat preference remains exactly as in the first row. The sensor has lost the reference needed to identify it. More memory downstream cannot restore it. The fourth row is a control for the observer's ability to reject the proposed direction. It does not simulate spontaneous macroscopic heat pumping. A simulated zero frequency is not a proof of impossibility.

### The cost of the last available state

The following probabilities and expected durations come from solving the absorbing chains with exact rational arithmetic. A duration counts **nonzero** transfers. At $p=3/4$ in the swap example, divide by $16/35$ to obtain the mean number of attempted contacts. The two randomised tests are symmetric. The deterministic one tests the positive orientation first.

| Controller | Bits | Correct at 1/2 | Correct at 3/4 | Mean transfers at 1/2 | Mean transfers at 3/4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 12 working + 3 verdicts | 4 | 95.0028% | 95.0062% | 32,187 | 24,702 |
| 13 working + 3 verdicts | 4 | 95.0937% | 95.0644% | 1,007 | 484 |
| 26 working + 3 verdicts, deterministic | 5 | 95.9271% | 97.9729% | 68 | 38 |

Using the spare sixteenth state and retuning the transition probabilities cuts the mean at $p=3/4$ by a factor of **51** in these two implementations. This comparison does not establish a minimum time. For the faster four-bit observer, 95% of runs have terminated by 1,420 transfers at $p=3/4$ and by 3,027 at $p=1/2$. There is no fixed deadline.

We also ran 100,000 simulations at each of three test points for each randomised line in this table. The faster four-bit line scored 95.011%, 95.128% and 95.082% at $p=1/4,1/2,3/4$. The smallest line scored 95.135%, 94.966% and 94.921%. Its standard error is about 0.069 percentage points per cell, larger than its theoretical margin above 95%. The guarantee comes from the exact calculation. The smallest line was simulated in blocks of 256 inputs using the absorbing transition matrix. The 13- and 27-state lines were simulated one input at a time by drawing binomial counts for groups in the same working state.

### When the energy amounts differ

A direction counter alone can be misleading. A 75% chance of receiving $+1$ and a 25% chance of receiving $-4$ give a negative mean, despite the positive majority. No sign-only observer can distinguish this distribution from one with $-1$ replacing $-4$.

Suppose a calibrated sensor gives independent signed amounts $Z$ bounded by $-B\le Z\le B$. A randomised comparator emits a positive bit with probability $(1+Z/B)/2$. Then

$$
p=\tfrac12(1+\mathbb E Z/B).
$$

The same **four-bit minimum** applies over all such distributions when the options are zero mean or either sign with magnitude at least $B/2$. The comparator gives the upper bound. Distributions supported only on $-B,+B$ give the lower bound. This extension assumes a known bound and an instantaneous randomised input channel. It makes no claim about the cost of constructing that sensor.

In one million draws of $+1$ with probability 0.6 and $-1/4$ otherwise, the signed mean was 0.50030. The positive fraction was 0.60024 and the comparator emitted 0.75008 positives. The faster four-bit rule's exact chance of calling the direction positive rises from 25.60% with raw signs to 95.06% with this comparator.

### What breaks the guarantee?

The fast four-bit rule has a 4.91% false-direction rate for independent fair signs. Draw each fair sign once and accidentally enter it twice, and this rate becomes **31.56%**. Enter each sign five times and it becomes 79.32%. These numbers come from applying the same conditional transition operator repeatedly within each block. Fresh gate randomness remains independent. Even an unbiased sensor can give false confidence if it counts correlated readings as independent.

Independent read errors change the bias to $p'=e+(1-2e)p$. At $p=3/4$, a 10% flip rate produces $p'=0.70$ and the fast four-bit test succeeds only 83.53% of the time. The exact bound below requires five bits for a three-way test designed to cover that weaker observed bias.

## Predictions from two published experiments

These are calculations from measured **summaries**. Neither source supplied a stream of individual events to the controller in this study. The state bounds treat the printed parameters as exact inputs. They are conditional predictions for fresh independent trials, without experimental confidence intervals. The minimum column sets $p_*$ to the indicated larger sign probability and allows the controller to be tuned to that threshold. The two success columns instead use fixed controllers from the simulation.

### Heat exchange between spins

[Pal, Mahesh and Agarwalla (2019)](https://doi.org/10.1103/PhysRevA.100.042119) reconstructed heat exchange distributions by NMR interferometry. In [Fig. 4(e) of their preprint](https://arxiv.org/pdf/1811.07291#page=4), take the magnitude of the experimental slope and multiply it by the nonzero transfer size of 1 kHz in their units. This gives a dimensionless log ratio $A$. With the positive sign assigned to heat entering the cooler spin, the implied conditional share is $p=1/(1+\exp(-A))$. Spin 2 is prepared at infinite effective temperature.

| Spin 1, nK | $A$ | $p$ | Minimum working states / bits | 4 bits, tuned for 3 to 1 | 5 bits, tuned for 2 to 1 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 22.53 | 2.157 | 0.89632 | 7 / 4 | 99.32% | 98.72% |
| 29.84 | 1.557 | 0.82592 | 9 / 4 | 98.84% | 98.37% |
| 63.90 | 0.701 | 0.66841 | 19 / 5 | 68.17% | 95.54% |

The weakest bias is below the four-bit limit even with optimal tuning. The five-bit example for that row uses 27 working states and averages 334 nonzero transfers. The published ensemble measurements cannot establish independence of a hypothetical event stream.

### A driven electronic device

Reuse the [measured rates](../experiments/round-13/singh-rates.csv) of [Singh et al. (2019), Table I](https://doi.org/10.1103/PhysRevB.99.115422) from the [physical follow-up](arrow-of-time-physics.md). Under the additional assumption of a time-homogeneous Markov chain, successive complete excursions from charge state 00 back to 00 are independent. Retain the three-jump paths $00\to01\to10\to00$ and their reverse. Define positive by the first sequence at positive bias and the reverse sequence at negative bias. This rule uses the voltage polarity, fixed before examining a new run.

Let $f,b$ be the two products of jump probabilities along these paths, in that order after orienting them. Then $p=f/(f+b)$ and the ratio $f/b$ equals the ratio of the two products of transition rates, since the same three exit rates cancel. The rate of usable signs is $\pi_{00}(-q_{00,00})(f+b)$, with $\pi$ stationary and $q$ the continuous-time generator. Starting from 00, dividing the expected number of accepted signs by this rate gives the mean time by the renewal identity for independent excursions. A detector for these paths needs extra memory upstream.

| Bias, µV | $p$ | Minimum bits | Usable signs/s | Fast four-bit success |
| ---: | ---: | ---: | ---: | ---: |
| +90 | 0.75366 | 4 | 1.418 | 95.48% |
| +50 | 0.61486 | 5 | 3.106 | 33.75% |
| +25 | 0.53046 | 7 | 2.532 | 5.30% |
| −25 | 0.59777 | 6 | 2.324 | 24.50% |
| −50 | 0.61258 | 5 | 2.649 | 32.41% |

At +90 µV the four-bit example would take an average of 331 seconds. At +25 µV it typically declares no current, even with a nonzero voltage. The observable here is an oriented electrical cycle. Calling it a thermometer would require a separate physical model of the drive, apparatus and reservoirs.

## The minimum for three decisions

[Hellman and Cover (1970)](https://doi.org/10.1214/aoms/1177696958) studied testing with finite memory. The [comparison with earlier work](#related-work-and-scope-of-the-proof) explains why the stopping rule and the accounting for verdict states matter here.

Write $R=p_* /(1-p_*)>1$ and $h=(1-\epsilon)/\epsilon$, with $0<\epsilon<1/2$ and $1/2<p_*<1$. Define

$$
S_m=R^{\lfloor m/2\rfloor}+R^{\lceil m/2\rceil}.
$$

**Claim.** With fresh random choices, $m$ working states and three verdicts suffice for worst-case error at most $\epsilon$ **if and only if**

$$
R^m-h > h^2 S_m .
$$

At $R=3$ and $h=19$, eleven working states fail. Twelve pass because $531422>526338$. At $R=2$ the first passing value is twenty. Dividing by $R^m$ shows that the condition gets easier as $m$ increases. The table uses the smallest passing integer for each row.

| Minimum share in the dominant direction | Working states | States including verdict | Bits |
| ---: | ---: | ---: | ---: |
| 90% | 6 | 9 | 4 |
| 80% | 10 | 13 | 4 |
| 75% | 12 | 15 | 4 |
| 70% | 16 | 19 | 5 |
| 60% | 33 | 36 | 6 |
| 55% | 66 | 69 | 7 |
| 51% | 330 | 333 | 9 |
| 50.1% | 3,292 | 3,295 | 12 |

For four bits, use all thirteen working states and solve the equality. The threshold $p_*$ must be strictly above about 0.737355. For five bits it must be above about 0.611996. The thresholds are infima over possible rules, distinct from the performance of any fixed set of gates.

As $R$ approaches one from above, the required $m$ diverges. In fact $m\log R$ tends to $2\log(h^2+\sqrt{h^4+h})$. To see this, set $z=R^{m/2}$. The factor $S_m/z$ is either 2 or $\sqrt R+1/\sqrt R$, and the minimal integer crosses the limiting equality $z^2-h=2h^2z$ in a step of ratio $\sqrt R$. In the thermal swap, $\log R=(\beta_c-\beta_h)E$ at the design point. Halving a small temperature contrast around the same positive temperature therefore costs roughly one additional bit, up to integer rounding.

### Why fewer states cannot work

Put $x=p/(1-p)$. For any controller the three probabilities of absorption are proportional to polynomials $A_-(x),A_0(x),A_+(x)$ of degree at most $m$ with nonnegative coefficients. Here is the construction, using the [harmonic tree formula of Pitman and Tang, equation (1.9)](https://doi.org/10.3150/16-BEJ916).

Remove unreachable states. Choose one outgoing edge at every working state, including the sign that selects it. Discard choices containing directed cycles. Every remaining assignment is a forest rooted in the verdicts. Give it weight equal to the product of its conditional transition probabilities times $x^j$, where $j$ edges use a positive input. A common factor $(1-p)^m$ cancels. Put that weight into the polynomial of the verdict reached from the start. For a random start average those contributions using its initial probabilities. The sum of the three polynomials is the common denominator. With deterministic transitions and a fixed start, the coefficients count assignments. Each assignment describes a choice of edges across states. A time series can visit one state repeatedly and choose different edges on different visits.

Write $A^\leftarrow(x)=x^m A(1/x)$ and $C=A_+(1)+A_-(1)>0$. The neutral case requires $A_0(1)\ge h C$. Add the requirements for the two biased cases at $R$ and $1/R$, multiplying the latter by $R^m$. They give

$$
\begin{aligned}
(R^m-h)C
&\ge A_+(R)+ A_-^\leftarrow(R)-h[A_-(R)+A_+^\leftarrow(R)] \\
&\ge h[A_0(R)+A_0^\leftarrow(R)] \\
&\ge h^2 C S_m .
\end{aligned}
$$

The first line uses $R^j-hR^{m-j}\le R^m-h$ and its reflection. The last uses $R^j+R^{m-j}\ge S_m$ for every integer $j$.

Equality would require every positive-weight forest giving the positive verdict to have exclusively positive labels, and every forest giving the negative verdict exclusively negative labels. Both kinds must exist. In a positive forest, replace the outgoing edge at one state by an edge directly into the negative verdict from a negative forest. The new edge cannot create a cycle. From the same start the result is either positive or negative, with mixed labels in both cases. This contradicts equality for $m\ge2$. For $m\le1$ even the weak inequality fails.

Why does strictness matter? At a boundary $R^m-h=h^2 S_m$, the formal weights

$$
A_-(x)=1,\qquad A_0(x)=h(x^{\lfloor m/2\rfloor}+x^{\lceil m/2\rceil}),\qquad A_+(x)=x^m
$$

meet all three endpoint requirements with equality. At $x=1$ the neutral odds are $2h/2=h$. At $x=R$ the positive odds are $R^m/(1+hS_m)=h$, and reflection gives the negative case. Positive odds increase for $x\ge R$, so the tails also pass. Thus nonnegative coefficients and the degree bound alone would allow equality. The edge replacement above rules it out for an actual stopping controller.

### A construction approaching the bound

Line up $m$ working states from left to right. Start at the middle for odd $m$, or choose fairly between the two middle states for even $m$. A positive input points right, a negative input left. Apply these rules.

1. An outward attempt past the end reports that direction with probability $e$. Otherwise stay there.
2. With even $m$, an attempt to cross the central edge reports neutral with probability $t$. Otherwise cross. With odd $m$, apply this gate before any step from the middle. If the gate does not stop the run, take the indicated step.
3. For all remaining steps, move toward the centre with certainty. Move away with probability $c$, otherwise stay.

For existence take $c=1$, choose $h<\lambda<(R^m-h)/(h S_m)$ and put $t=\lambda e$. Consider sufficiently small positive $e$. Without exits the reflected walk has stationary weights $1,x,\ldots,x^{m-1}$. In the small-exit limit the three verdict weights, in order from negative to positive, are

$$
1,\qquad \lambda(x^{\lfloor m/2\rfloor}+x^{\lceil m/2\rceil}),\qquad x^m .
$$

Indeed the expected visit row $v$ before absorption obeys $v=\mu+vT_e$ for starting row $\mu$ and transient block $T_e$. Its sum diverges as $e$ tends to zero, since the probability of stopping at any step is at most $\max(e,t)$. Every limit of the normalised row is stationary for the walk without exits. For $0<p<1$ that stationary law is unique. Multiply its weights by the exit probabilities and divide out the common scale $e(1-p)$ to get the displayed ratios.

At $x=1$ the neutral odds approach $\lambda>h$. At $x=R$ the positive odds approach $R^m/(1+\lambda S_m)>h$, and reflection gives the other endpoint. The strict margins persist at some finite positive $e$. For positive $c,e$ and $0<t<1$, these finite chains absorb almost surely. Even a long enough run of one sign can take any state to a verdict with positive probability. The monotonicity below covers the full two tails.

### Finite gates and the whole range of alternatives

Here are the gates actually used, selected by searching for small finite examples and then checked exactly. The two simulations at $p_*=3/4$ differ in their gates as well as their state counts.

| Working states | $c$ | $e$ | $t$ |
| ---: | ---: | ---: | ---: |
| 12 | $9/16$ | $1/8192$ | $137/2^{20}$ |
| 13 | $1/2$ | $1/128$ | $19/4096$ |
| 27 | $3/4$ | $1/64$ | $5/512$ |

For $m=2k$ or $2k+1$, let

$$
g(x)=\left[\sum_{j=1}^{k-1}(xc)^{-j}+(x^k c^{k-1}e)^{-1}\right]^{-1},
\qquad a=g(x),\quad b=g(1/x).
$$

Start on the innermost right site. Before the next inward attempt from that site, the probability of exiting at the right end is $a/(1+a)$. To derive it, give the inward attempt value zero and the outward exit value one. At intermediate sites the hitting probabilities satisfy $pc(u_{i+1}-u_i)=(1-p)(u_i-u_{i-1})$. Replace $c$ by $e$ in the last step. Sum the successive differences to one. Reflection gives $b/(1+b)$ on the left.

For odd $m$, every return to the centre restarts the same trial. Dividing by $1-t$ leaves the three unnormalised verdict weights

$$
\left((1-p)\frac{b}{1+b},\quad\frac{t}{1-t},\quad p\frac{a}{1+a}\right).
$$

For even $m$, let $U_R,U_L$ be the chances of a positive verdict from the two middle states. Then $(1+a)U_R=a+(1-t)U_L$ and $(1+b)U_L=(1-t)U_R$. Solve and average the two starts. With the reflected solution and the remaining neutral mass the weights are

$$
\left(b(2-t+a),\quad t(4-2t+a+b),\quad a(2-t+b)\right).
$$

In both cases positive success increases with $p$. In the even case its probability is $a(2-t+b)/(2[(1+a)(1+b)-(1-t)^2])$, increasing in $a$ and decreasing in $b$. The other tail follows by reflection. Continuity or direct one-sign walks cover $p=0,1$. Independent elimination of the absorbing chain agrees with these formulas as fractions at seven biases for each of the three controllers.

## Without an auxiliary coin

**Four bits cannot suffice** for the three decisions at $R=3$ and $h=19$ with deterministic transitions and a fixed start. The general lower bound leaves only $m=12$ and $m=13$ to check.

Use the forest representation above. Now $C$ counts directional forests. Write $E$ for how many of the two extreme sign assignments are acyclic and give their own direction. An extreme assignment has all signs equal. There is only one possible forest per assignment, so $E\le2$. Each directional forest contributes at most $3^{m-1}$ to $A_+(3)+A_-^\leftarrow(3)$ unless it is one of those $E$ extremes. Consequently

$$
2\le C\le\lfloor 2^m/20\rfloor,\qquad
19^2 S_m C\le(C+2E)3^{m-1}.
$$

The upper count uses $A_0(1)\ge19C$. The remaining integer pairs $(C,E)$ are $(2,2)$ for twelve states and $(2,1),(2,2),(3,2),(4,2)$ for thirteen.

Any **acyclic** assignment within two sign changes of either extreme must give that extreme's verdict. Otherwise the wrong weight there would be at least $3^{m-2}$. The required correct weight $19\cdot3^{m-2}$ exceeds even $3^m+(C-1)3^{m-1}\le6\cdot3^{m-1}$.

Choose one edge going directly into each verdict. Such edges exist since all three verdicts occur. Forcing any one of these edges into a forest changes at most one sign and cannot introduce a cycle.

- If $E=2$, force each of the three chosen edges separately into the extreme with the opposite **input label** to that edge. Each change gives an extra directional forest by the preceding argument. These three assignments are distinct. Flips from opposite extremes cannot coincide for $m>2$, and a deterministic input at a site has just one destination. This would give $C\ge5$.
- If $E=1$, then $C=2$. The other directional forest must lie one flip from its own extreme, since $3^m+3^{m-2}<2\cdot19^2 S_m$. In either of the two forests, forcing a chosen terminal edge would then remain within two flips of that forest's extreme. Any actual change would give a third directional forest. Thus both forests already contain all three chosen edges. This would require them to agree at three distinct sites, although they agree at only one.

Both cases are impossible. This excludes every deterministic four-bit controller in the specified class, including rules with arbitrarily long running times.

**Five bits suffice.** Use two consecutive tests, each with local states 1 through 13 and start 5. Advance one step on a positive input. On a negative input the destination for each successive state is

$$
(0,1,2,3,4,4,5,6,7,7,8,8,8).
$$

Reaching 14 reports positive. Reaching 0 starts the second test at 5 on fresh inputs with the signs interchanged. There, 14 reports negative and 0 reports neutral. This uses 26 working states and 3 verdicts. If $B(p)$ is the chance of hitting 14 in the first test, the positive and negative verdict probabilities are $B(p)$ and $(1-B(p)) B(1-p)$. The local transitions preserve order in both state and input. Coupling runs with the same uniform draws makes $B$ increasing, so the endpoint checks cover both tails. At $p=1/4$ the negative verdict is correct with probability 97.9723%. At $1/2$ and $3/4$ the corresponding figures are 95.9271% and 97.9729%.

### What if the direction is proposed in advance?

For $p\le1/2$ versus $p\ge3/4$ the answer is yes or no. The ratio of yes to no odds must increase by at least $19^2$. Nonnegative forest coefficients allow a factor of at most $3^m$ between $x=1$ and $x=3$. This requires at least six working states.

A randomised line from 1 through 6 starts at 4. A negative input moves down, a positive input moves up with probability $1/2$ and otherwise holds. An attempt beyond an end instead reports that end with probability $1/32$ and otherwise holds. The lower end means no. The upper end means yes. Exact endpoint successes are 95.89% and 95.07%. This uses three bits.

For a deterministic line or any other deterministic controller, let $d\ge1$ count the yes forests. At least $19d$ no forests are needed at equal odds. Even granting the $d$ largest weights at $x=3$ to yes and the $19d$ smallest to no, the odds cannot exceed $729/127$ for $m=6$, or $2187/121$ for $m=7$. The script maximises this relaxed bound using $\binom{m}{j}$ copies of $3^j$. Both ratios fall short of 19. A four-bit witness uses states 1 through 11, start 4, upward steps of one and downward destinations

$$
(0,1,2,3,4,4,4,5,5,6,8).
$$

States 0 and 12 report no and yes. Exact endpoint successes are 96.30% and 96.21%. Both binary rules are monotone under a coupling using the same inputs and gate draws.

## Related work and scope of the proof

**The three-hypothesis problem predates this note.** The closest reference we found is B. Chandrasekaran and K. B. Lakshmanan, [*Finite memory multiple hypothesis testing: Close-to-optimal schemes for Bernoulli problems*](https://doi.org/10.1109/TIT.1978.1055968), *IEEE Transactions on Information Theory* **24**(6), 755–759 (November 1978).

The [IEEE abstract](https://ieeexplore.ieee.org/document/1055968) and the authors' [1976–77 Ohio State research report, pp. 21–22](https://files.eric.ed.gov/fulltext/ED154777.pdf#page=29) describe a lower bound on error and a construction that can match optimal performance using at most one extra bit. Ohio State also [lists their 1977 paper on multiple hypotheses](https://files.eric.ed.gov/fulltext/ED171275.pdf#page=61). The two one-bit comparisons answer different questions. The 1978 abstract compares a construction with an optimum. Here, at $p_*=3/4$ and 5% maximum error, the minimum rises from four to five bits when the controller loses its auxiliary random source.

### What changes when a decision must be final?

[Shubert (1974), equations (1.1)–(1.2) and §2](https://upload.wikimedia.org/wikipedia/commons/a/a5/Some_remarks_on_the_finite-memory_K-hypotheses_problems_%28IA_someremarksonfin00shub%29.pdf#page=5) studies the worst long-run frequency of errors and gives a bound for three hypotheses with three states. [Lakshmanan and Chandrasekaran (1979), equations (1)–(4)](https://doi.org/10.1016/S0019-9958(79)90402-9) use long-run error for a two-way test with separated intervals of biases. Once a controller stops and permanently displays its decision, the long-run fraction of mistakes is either zero or one on each run. Its expectation then equals the probability of a wrong verdict. A general rule that keeps revising its answer need never reach such a state. Bounds for these tasks require attention to the stopping rule and to which states count.

The advantage of randomisation also has precedents. [Hellman and Cover (1971)](https://isl.stanford.edu/~cover/papers/paper020.pdf) give binary examples with large memory savings. [Berg, Shayevitz and Ordentlich (2020)](https://arxiv.org/abs/2005.07445) bound the long-run Bayes error for deterministic binary tests.

### Which steps have precedents?

[Leighton and Rivest, §4](https://people.csail.mit.edu/rivest/pubs/LR83.pdf#page=8) use the Markov chain tree theorem to express state probabilities as ratios of polynomials with nonnegative coefficients. For absorption, [Pitman and Tang, equation (1.9)](https://doi.org/10.3150/16-BEJ916) give the forest identity used here. [Barritz (2026), Lemma 3](https://hexagonmath.org/pdf/2612.01252v1#page=3) also counts labelled forests for a deterministic two-output Bernoulli factory. The manuscript's [provenance statement](https://hexagonmath.org/2612.01252v1) identifies the text as primarily AI-generated. The derivation here relies on the published forest identity.

For the [randomised bound](#why-fewer-states-cannot-work), we reflect coefficients at reciprocal odds, rule out equality by replacing a terminal edge and [approach the bound with rare exits](#a-construction-approaching-the-bound). The [deterministic argument](#without-an-auxiliary-coin) counts forests for twelve and thirteen working states. It establishes a minimum in bits for a particular error and bias, leaving the exact deterministic state count open.

**Literature check, 16 December 2026.** We found no matching proof of this combination in the texts examined. We could verify the 1978 abstract and the authors' earlier summary, but could not inspect the full 1978 proof. Its exact assumptions, bound and possible overlap with these steps remain unresolved. We make no priority claim.

## Reproduction and limits

- [Exact rules and bounds](../experiments/round-13/heat_memory.py) · [Reference output](../experiments/round-13/heat-memory-output.txt). Solves $(I-T)[H\ D]=[B\ \mathbf 1]$ over rational numbers for the absorption matrix $H$ and mean time $D$, where $B$ contains the one-step verdict probabilities. The program checks the integer inequalities. The proof of the edge replacement argument is above.
- [Simulations and measured inputs](../experiments/round-13/memory_trials.py) · [Reference output](../experiments/round-13/memory-trials-output.txt) · [Commands and dependencies](../experiments/README.md#round-13). Includes 900,000 decisions on synthetic signs, 400,000 on simulated contacts, a separate million bounded transfers, every assignment of the eleven-state binary example and sensitivity to dependent readings. The reported duration quantiles come from matrix powers.

The experiment isolates one part of discovery. An observer can decide which of three proposed regularities fits a stream of heat measurements, retain its conclusion and reject a reversed labelling. It receives the relevant variables and family of alternatives in advance. Establishing that the same rule applies across new substances, temperatures and interactions requires further tests. No finite list of such tests proves the universal second law, and no part of this calculation fixes a memory threshold for intelligence itself.
