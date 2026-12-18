# Can an imperfect clue about roles restore the arrow?

18 December 2026 · [Initial plan](PLAN.md) · [Sampling follow-up](STRIDE_PLAN.md)

An exploratory prediction prompted by the exact tie of the hidden-role likelihood at $a=0.6$, $b=0.3$, $D=1$. The Gaussian, binary and flight runs from the preceding two plans have already been scored. The clue experiments below are new.

## Hypothesis

Let a fair hidden bit exchange the channels for a whole recording. Playback is a separate fair bit. Give the observer a clue drawn using only the exchange bit, independently of the recording and playback conditional on the exchange. Its quality is its own optimal probability of identifying the exchange. Use the same observation map for all film comparisons. Assume the optimal observer knows the forward law, the operation that switches roles and the clue channel.

Write $v=2p_{\rm best}-1$ for an advantage normalized to range from zero to one. Let $v_L$ be the value with labels known, $v_H$ the value with labels hidden, $v_C$ the value of the clue for roles, and $v_A$ the value of the film plus the clue for time direction. We predict

$$
\max(v_H,v_C v_L)\le v_A\le (1-v_C)v_H+v_C v_L .
$$

When the film with hidden roles gives no time information, this forces $v_A=v_C v_L$. The proposed result concerns one independent binary ambiguity. It assumes no particular dynamics, Gaussianity or memory length. It describes Bayes accuracies, not the output of an arbitrary learned classifier.

## Checks fixed for this extension

- Use two ways to get the same role accuracy, a binary report with independent flips and an occasional perfectly revealed label with all other reports erased. Predict the latter attains the upper bound. Vary role accuracy over 0.5, 0.6, 0.75, 0.9 and 1.
- Use the Gaussian pair on and off the exact ambiguity condition ($a=0.6$ and $0.5$ respectively, $b=0.3$, $D=1$), short and longer clips and fresh seeds. Estimate probabilities by evaluating both playback likelihoods. Compare to the factorization and bounds. Check an equivalent two-channel example on a finite alphabet, with exact enumeration, and include a nonzero hidden advantage.
- Verify with a grid of randomly generated finite laws and clues, using direct enumeration. Look for an example in which equal role accuracies give different time accuracies. Show a failure when the clue is allowed to depend on playback. Distinguish an independently supplied reference from assigning roles using the test clip itself.
