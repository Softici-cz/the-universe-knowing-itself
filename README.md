# The Universe Knowing Itself

*An open research journal on mathematics, observation and intelligence · 18 December 2026*

> What if humanity already has the information needed to discover a fundamental law of nature, but has yet to build an intelligence capable of putting it together?

Could a civilization that has never seen a circle discover π? Give two observers the same sequence of independent readings from one continuous distribution. One [counts pairs that straddle a reference value](research/01-pi-without-circles.md), including the final pair that fails. The mean count, excluding the reference, is **π**. The other [counts through the first drop](research/02-e-at-the-first-descent.md). The mean is **e**.

[τ and σ](#two-constants-from-one-game) · [Questions over time](#can-every-question-have-its-day) · [Main results](#what-can-an-observer-discover) · [Experiments](#try-the-experiments) · [All 27 notes](#research-notes) · [Origins](#where-the-question-came-from)

## Two constants from one game

A machine draws a setting $u$ uniformly between 0 and 1. After each block it continues with probability $u^2(1-u^2)$. Almost every setting has a partner with exactly the same chance of continuing. After a success, the machine either keeps its setting or resamples from the two possibilities with their conditional weights. **The entire distribution of waiting times stays the same. One extra comparison can reveal the difference.**

### [τ · Mean Waiting Constant](research/constants/C.md)

$$
\tau=C=\frac{\pi}{4}+\frac{\ln(2+\sqrt{3})}{2\sqrt{3}}
=1.165571161547921\ldots
$$

Count all blocks, including the first failure. Their mean is $\tau$ under either rule. The same value occurs in a filter with quality factor $Q=1$ and in a light experiment at an angle of 60°.

[Waiting-time proof](research/03-two-universes-identical-observations.md) · [Light and filters](research/09-one-curve-in-three-worlds.md) · [How close is the root of tan x = 2x?](research/constants/C.md#the-tangent-near-miss)

### [σ · Branch Switching Constant](research/constants/D.md)

$$
\sigma=D=\frac{13}{8}-\frac{15\ln(1+\sqrt{2})}{8\sqrt{2}}
=0.456452674737067\ldots
$$

Keep only games that reach a second block. Under independent branch redraws, the first two settings differ in about **45.65%** of those games. With a fixed setting they never differ.

[Switching proof](research/13-what-survives-a-redraw.md) · [Why D₇ appears](research/17-why-seven.md) · [What connects τ and σ?](research/constants/D.md#the-shared-structure-of-c-and-d)

**About the names.** We use $\tau$ and $\sigma$ locally, alongside the original $C=I(1)$ and $D=D_7$. Both numbers are transcendental. The linked notes document earlier formulas. We make no claim of historical priority or of new constants of nature.

### [Four constants from one record](research/18-four-constants.md)

In the redraw game, keep the block count $K$ and one bit $Z$. Set $Z=1$ if the first two settings differ, and zero otherwise, including games that end immediately. Then

$$
\pi=6\tau-\frac{58}{15}+\frac{8\sigma}{15}-3\mathbb{E}[(K-1)Z].
$$

The last term measures how a switch and the duration occur together. The same records give [a limit for e](research/18-four-constants.md#where-e-enters), although the long games needed for a precise estimate are very rare.

## Can every question have its day?

Imagine opening one numbered envelope each day, forever. Each contains a hidden answer. **Every envelope has an opening day. There is no day by which they have all been opened.**

Let $A(q,t)$ mean that question $q$ has been answered by time $t$. The order of the quantifiers matters.

$$
\bigl(\forall q\ \exists t\ A(q,t)\bigr)
\quad\nRightarrow\quad
\bigl(\exists t\ \forall q\ A(q,t)\bigr).
$$

Let $O_t$ contain the open questions we recognize and $P_t$ the questions we have yet to recognize. Clearing our list of open questions cannot tell us whether we missed any.

$$
O_t=\varnothing\quad\nRightarrow\quad P_t=\varnothing.
$$

[The full model](research/22-questions-over-time.md) also accounts for concrete cases that arise later ($F_{t,T}$).

## What can an observer discover?

| Question | Result under the linked assumptions |
| --- | --- |
| [How independent are the constants?](research/18-four-constants.md#what-kind-of-relation-have-we-established) | The numbers 1, π, τ and σ are linearly independent over the algebraic numbers. In particular, τ/σ is transcendental. |
| [How much memory is enough?](research/21-one-counter.md) | In a different game a deterministic length counter with algebraic scores needs **24 states** to recover τ and σ as mean scores. The same states also give π. |
| [Can a single question generate infinitely many constants?](research/21-one-counter.md#one-question-for-each-prime) | Ask whether a prime $p$ divides the duration. The probabilities $A_p$ extend the linearly independent family $1,\pi,\tau,\sigma$. |
| [Can two histories look identical?](research/16-memory-or-a-common-source.md) | A transmitted memory and a shared origin can agree on every triple of readings. A fourth reading can separate the models. |
| [Can more worlds keep up with harder questions?](research/22-questions-over-time.md#when-many-searches-help) | In a model of rare powers, the probability of a hit among $8^m$ independent attempts tends to $1-e^{-4}$. Exact copies add no independent evidence. |
| [Can we tell whether a family of worlds will survive?](research/23-branching-worlds.md) | Two branching rules agree along any two specified lineages. Eventual extinction has probability **⅓** under one rule and **0** under the other. |
| [When does inherited advice help?](research/24-learning-from-descendants.md#what-to-pass-down) | After a failed guess, ignoring advice that was right only 25% of the time raised success from **22.44% to 32.62%**. Checking it against five prior cases gave **39.23%**. |
| [Can a normal decimal be predicted?](research/25-when-randomness-depends-on-the-observer.md) | Every fixed suffix rule scores 10% in the limit. A growing window gives 34 errors on the first million digits of $X_{3,7}$ and approaches 100% accuracy. |
| [Can a descendant help its creator?](research/24-learning-from-descendants.md) | In the nine-place model a useful hint cuts the verifier's mean cost from **5.35 to 3.89** readings. Even a bad hint can be checked. The sender's work is additional. |
| [Can one bit reveal the direction of a film?](research/26-arrow-of-time.md) | On a three-site ring, watching one site gives **50%** accuracy. Watching the sites in turn gives **96.08%** after twelve steps. Both observers save one bit per frame. |
| [How much geometry survives in three counts?](research/27-block-order.md) | Two short patterns give sharp volume bounds. A random source can have exactly the same limiting density as a deterministic one. |
| [How long must an observer watch a repeating signal?](research/quadratic-waiting/) | In a slowly switching binary chain, the best waiting time for one fixed finite-state test grows as the **square of the correlation time**. Knowing the refresh rate reduces the order to linear. [Read the proof (PDF)](research/quadratic-waiting/quadratic-waiting.pdf) |

**[Can a world identify its creator?](research/24-learning-from-descendants.md#could-a-response-identify-the-creator)** If two mechanisms give the same conditional responses to every available action, even a learner that adapts its questions cannot distinguish them. A new intervention can change the answer.

These are mathematical models and controlled experiments. Our [study of cosmic expansion](research/05-does-humanity-already-have-enough-data.md) leaves the nature of dark energy open.

## Try the experiments

**[One Bit and the Arrow of Time](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/round-13/arrow-of-time.html)** · [View source](experiments/round-13/arrow-of-time.html) · [Read note 26](research/26-arrow-of-time.md) · English / Česky

Open the downloaded file locally. Keep the same film and switch between watching one site and following a moving probe. Then let the coin reverse the saved bits instead of the film. The other two panels explore heat exchange and reversible mixing.

**[How Much Past Is Enough?](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/normal-digits/observer.html)** · [View source](experiments/normal-digits/observer.html) · [Reproduce the results](experiments/normal-digits/README.md) · English / Česky

Open the file locally. Give the same predictor 16, 28 and 44 digits of history. Which of the three decimal streams can it follow for the next thousand places?

**[Nine Places](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/round-12/tree/branches.html)** · [View source](experiments/round-12/tree/branches.html) · [Read the proof](experiments/round-12/tree/panels.md) · English / Česky

Open the downloaded file locally. Choose **A, B, C**, then **A, B, D**. The first group gives 75% accuracy. The second gives 50%. With five readings, letting early answers guide the next questions raises the best accuracy from 78.125% to 87.5%.

**[Four Constants](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/four-constants.html)** · [Česky](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/round-10/Ctyri-konstanty-10.html) · [View source](experiments/four-constants.html) · [Read the proof](research/18-four-constants.md)

Save either HTML file and open it locally. Try **One extra bit**. Changing the chance of copying never changes the first pair of readings. Switch to **First and third** to see a memory that the original archive missed.

**[Memory of Cycles](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/memory-of-cycles.html)** · [Česky](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/round-09/Pamet-cyklu-09.html) · [View source](experiments/memory-of-cycles.html) · [Read the proof](research/16-memory-or-a-common-source.md)

Two models predict exactly the same triples. Can a fourth reading tell them apart? Try intervening on the second state. Then see how selecting longer games changes a measured constant.

**[Two Universes](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/two-universes.html)** · [View source](experiments/two-universes.html) · [Read the proof](research/15-two-skies-and-the-limits-of-waiting.md) · English / Česky

The sky flashes four times every twelve ticks. Every pair of readings has exactly the same distribution in both worlds. Can you tell where you woke up in five looks? Save the HTML file and open it locally. Try the suggested ticks, then listen to the two rhythms.

**[Two Rides, One Bit](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/two-rides-one-bit.html)** · [View source](experiments/two-rides-one-bit.html) · English / Česky

Two sensors collect the same total energy. Can you tell which one accelerated steadily? Open the downloaded HTML file in a browser. Switch from **Power over time** to **Sorted values**, then compare **Energy share** halfway through the ride. Compare two timing rules on simulated photons. Add bit errors and see which rule holds up. All the interactive experiments work offline.

## Research notes

| Read | What you can check |
| --- | --- |
| [01 · Discovering π in a Universe Without Circles](research/01-pi-without-circles.md) | A proof linking a random walk to a waiting time |
| [02 · Finding e at the First Descent](research/02-e-at-the-first-descent.md) | Two observers reading the same sequence |
| [03 · Two Universes, Identical Observations](research/03-two-universes-identical-observations.md) | Identical waiting-time distributions and a near match with tan x = 2x |
| [04 · The Mathematics of the Missing Bit](research/04-the-mathematics-of-the-missing-bit.md) | One extra yes-or-no answer per trial distinguishes the two rules |
| [05 · Does Humanity Already Have Enough Data?](research/05-does-humanity-already-have-enough-data.md) | Synthetic experiments and an interim study of cosmic expansion |
| [06 · Choosing What to Record](research/06-choosing-what-to-record.md) | Can a program choose a useful bit without knowing the rules? |
| [07 · A Near Miss and Infinitely Many Transcendental Waiting Times](research/07-a-near-miss-and-transcendental-waiting-times.md) | Why is the mean so close to a root of tan x = 2x? |
| [08 · Which Measurement Would Separate the Models?](research/08-which-measurement-would-separate-the-models.md) | Which combination survives measurement noise? |
| [09 · One Curve in Three Worlds](research/09-one-curve-in-three-worlds.md) | When is a fraction of noise power rational? |
| [10 · Can the Noise Share Estimate Q?](research/10-can-the-noise-share-estimate-q.md) | Can four band powers replace a spectral fit? |
| [11 · Two Rides, One Bit](research/11-two-rides-one-bit.md) | What can we recover after discarding the original records? |
| [12 · What the Third Block Reveals](research/12-the-third-block.md) | Can one more duration category recover the missing signal? |
| [13 · What Survives a Redraw?](research/13-what-survives-a-redraw.md) | How can two machines remember different things for exactly the same length of time? |
| [14 · Can Agents Find the Threshold?](research/14-can-agents-find-the-threshold.md) | Does delegating a measurement problem help? |
| [15 · Two Skies and the Limits of Waiting](research/15-two-skies-and-the-limits-of-waiting.md) | When can three observations tell us more than every pair taken separately? |
| [16 · Memory or a Common Source?](research/16-memory-or-a-common-source.md) | How can two histories agree on every triple yet disagree after an intervention? |
| [17 · Why Seven?](research/17-why-seven.md) | Why do longer games select a sequence of higher dimensions? |
| [18 · Four Constants from One Game](research/18-four-constants.md) | What can a duration and one bit tell us about π, e, C and D? |
| [19 · Two Different Histories, One Snapshot](research/19-matching-snapshots.md) | When can a frequently redrawn property look perfectly preserved? |
| [20 · Counting Crossings in Filtered Noise](research/20-counting-crossings.md) | How many upward crossings disappear under a bandwidth cutoff? |
| [21 · One Counter, Three Constants and Infinitely Many Questions](research/21-one-counter.md) | Why do 24 states suffice, and what can prime divisors reveal? |
| [22 · Can We Ever Run Out of Questions?](research/22-questions-over-time.md) | What changes when the set of questions grows with time? |
| [23 · Two Branching Worlds, One View from Inside](research/23-branching-worlds.md) | Can every pair of lineages agree while survival differs? |
| [24 · What Can a World Learn from Its Descendants?](research/24-learning-from-descendants.md) | What can a creator learn from a source it cannot trust? |
| [25 · When Randomness Depends on the Observer](research/25-when-randomness-depends-on-the-observer.md) | How can a normal number yield a million correct predictions from 28 digits? |
| [26 · Can an Observer Discover the Arrow of Time with One Bit?](research/26-arrow-of-time.md) | Which comparisons, correlations and references make a direction visible? |
| [27 · Block Order and Hyperbolic Volume](research/27-block-order.md) | Which arrangements maximize the loss per switch, and where does the density of independent blocks reach its minimum? |

**Another experiment.** Download [Two Observers, One Stream](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/two-observers.html) as an HTML file and open it locally. You can also [run the Python checks](experiments/README.md) or [browse the evidence by type](research/README.md).

## Where the question came from

Looking at the branches of a tree, I can ask how the tree came to have that shape. I can also step back and ask why the world has regularities that I can understand at all. Our conversation began with a question about God. When I say “nature arranged it that way,” how much have I explained?

The tree, the person looking at it, and the person's idea of how a tree grows all arose in the same universe. In that modest sense, one part of the universe can already study another. Could building artificial intelligence be a continuation of that process?

The title leaves open whether the universe as a whole has any intention. Our experiments address a narrower question. **What can an observer learn by changing the way it examines the evidence it already has?**

## The mistake we want to remember

Imagine a universe that shares just one physical feature with ours. Time passes there as it does here.

For a while, we found ourselves discussing a universe in which *only time exists*.

We had quietly erased everything we could not name. The world we meant to imagine might be extraordinarily rich. Its inhabitants might take for granted properties for which we have no concepts. It was our description that was empty.

Could we be making the same mistake about our own universe?

## What mathematics would they discover?

Give an observer in that world the ability to distinguish events, remember their order, and compare two values of some unfamiliar property. Each ability is an extra assumption. The passage of time alone guarantees none of them.

Now the observer can ask how long a pattern lasts. Another observer might see the same events and choose a different stopping rule. Which regularities survive a change of observer? Which arise from the way we count?

Our working hypothesis is that **the mathematics an intelligence discovers depends in part on the relationship between the structure of its world and the operations it can perform**. Two intelligences might reach the same relationship through entirely different experiences. They might also struggle to translate one another's questions.

Three questions deserve separate treatment.

- Can an observer recognize a relationship that previously escaped it?
- Can an observer use that relationship to bring about an event that would otherwise never occur?
- Could a mathematical statement become true because an observer discovers it?

Evidence for either of the first two claims would still leave the third open.

## A small experiment you can check

A device records two readings per trial. An observer keeps only the total. We want to know whether the second reading was higher than the first.

| Trial | First reading | Second reading | Stored total | Did the reading rise? |
| --- | ---: | ---: | ---: | --- |
| A | 2 | 5 | 7 | Yes |
| B | 5 | 2 | 7 | No |

If both original readings are still in the archive, computing their difference answers the question. If the total is all that survives, every method receives the same input for these two trials. Any definite answer based on that input alone must be wrong in at least one case.

The distinction matters when we say “humanity already has the data.” Who has the original records? What was discarded? Which assumptions does the person or machine doing the analysis bring to the problem?

## How we test the idea

| Question | Test | What would change our view? |
| --- | --- | --- |
| Can a different representation help? | Give competing methods the same records, prior information, and computational budget. Compare predictions on unseen cases. | An apparent advantage disappears when both methods receive the same information. |
| Is the evidence sufficient? | Look for two admissible models that agree on every available observation and disagree on the target. | One such pair rules out a guaranteed unique answer under those assumptions. |
| Have we found a meaningful constant? | Derive the candidate, vary the units and counting rules, and ask what it predicts beyond the data used to find it. | A change of convention explains the number or the prediction fails on fresh data. |

Our [first application in physics](research/05-does-humanity-already-have-enough-data.md) studies the expansion history of the universe. Can a different combination of existing measurements help distinguish explanations of cosmic acceleration? If two explanations remain compatible with the evidence, which additional observation would best separate them?

A useful discovery might be a number, a symmetry, or a way of comparing quantities usually studied apart. **We have no new result about dark energy to report.**

## Why publish the questions now?

Once we know the outcome, it will be tempting to tell a story in which we knew where we were going all along. We want to preserve the moment when we mistook an unfamiliar world for an empty one. That mistake might save someone else a detour.

The [original entry](https://github.com/Softici-cz/the-universe-knowing-itself/blob/e47784086dfc27a477c43fe73cd9ba2368e3b0c3/README.md) records our questions before the fourth round was evaluated. The notes above include later proofs, failed approaches and follow-up calculations. The [constant guides](research/README.md#two-constants) document our naming choices and earlier mathematical work.

**When did you last understand something new without acquiring a single new observation?** If you have an example, [open an issue](https://github.com/Softici-cz/the-universe-knowing-itself/issues/new) describing what was already recorded, the question you wanted to answer, and the step that made the connection visible. Counterexamples are especially welcome.

## Further reading

- [Philosophy of Mathematics](https://plato.stanford.edu/entries/philosophy-mathematics/), Stanford Encyclopedia of Philosophy
- [Two new diagnostics of dark energy](https://arxiv.org/abs/0807.3548), Sahni, Shafieloo and Starobinsky (2008)
- [DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints](https://arxiv.org/abs/2503.14738), DESI Collaboration (2025)

## Credit and reuse

The original journal text and illustrations in this repository are licensed under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/) (CC BY-SA 4.0). External works retain their own terms.

You may share and adapt the material, including for commercial purposes. When sharing it, credit the contributors, link to the source and license, and indicate any changes. If you share an adaptation, license your contributions under the same or a compatible license. See the [full terms](https://creativecommons.org/licenses/by-sa/4.0/legalcode.en).

For a specific note, include its title and a link to the version you used. Here is a suggested citation for the journal.

> The Universe Knowing Itself contributors (2026). [*The Universe Knowing Itself*](https://github.com/Softici-cz/the-universe-knowing-itself). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

If our questions inspire independent research, we welcome a citation even where copyright does not require one. A link to the specific version you read will help others retrace your steps.

---

*This journal grew out of a conversation in Czech between a human and ChatGPT. AI agents have helped design and check model experiments. This is a working research journal and has not undergone peer review.*
