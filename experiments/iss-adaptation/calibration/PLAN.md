# How much of the role assignment must survive until playback?

18 December 2026 · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · [Previous experiment](../coupling/README.md) · [Research note 26](https://github.com/Softici-cz/the-universe-knowing-itself/blob/aa8e7ef4f9015a5e97f8c1b102ede876d1d2bb80/research/26-arrow-of-time.md)

These are predictions before the new numerical checks. The experiment supplies a statistical model. The channel assignment is drawn uniformly before playback. An encoder sees the assignment alone and can retain one of $K=2^b$ messages. The decoder sees the message and the recorded film in a randomly chosen direction, with equal priors. The assignment is fixed during the film. There is no labeled starting state or clock reading. The losses for ties are one half. We count the retained calibration message. Sensor output per frame, computation, transient memory for processing the film and final verdict are separate resources.

## Finite versus long films

1. For a finite set of roles, relate the best attainable time accuracy to a partition of the roles. Relate the exact number of messages preserving the fully labeled Bayes decision risk to the graph of conflicting decisions. Include ties and nonuniform or overlapping supports.
2. Generalize the Gaussian cycle in the earlier experiment to $d\ge3$ vertices, equal positive edge weight, stationary identity covariance and uniformly permuted labels. Use unknown offsets removed per channel. Predict $(d-1)!$ messages for **exactly zero loss relative to full calibration** for films of at least five frames. Generate explicit conflict witnesses and compare the projected likelihood against direct covariances. Test 3, 4 and 5 channels, weight 0.6, lengths 5, 16, 64 and 256, at least 4,000 trials each. Compare fully calibrated, uncalibrated and a one-bit convention describing the two neighbors of a fixed observed channel. Report the information given to each decoder.
3. For any fixed finite group of hidden assignments and a known stationary ergodic forward process, test the prediction that at most one calibration bit is needed for asymptotically perfect time accuracy if the labeled process is irreversible. Include a stationary mixture where this fails.

## Worst-case guarantee for multiple possible roles

Write $v=2p_*-1$ for optimal advantage. Consider $2q$ equally likely assignments in opposite pairs, with forward and backward laws exchanged within each pair. A general bound is proposed for the smallest fraction of full advantage preserved by the best $K$ messages. Define $h(d)$ as the mean absolute value of a sum of $d$ independent fair signs. For $K\ge2$ predict the sharp fraction

$$
\frac1{2q}\max_{\sum d_j=2q,\ 0\le d_j\le q}\sum_{j=1}^K h(d_j).
$$

For one bit it becomes $h(q)/q$. Look for a stationary sharp example. Check by exhaustive enumeration of small encoders and discrete laws. Compare a dynamic program with a closed form. Include a check on the importance of pairing and state the interpretation of the guarantee.

## How long must a one-bit observer watch?

Choose one of $q$ independent modules uniformly to have a persistent drive and choose its orientation uniformly. Other modules are neutral. Keep that calibration fixed throughout a clip. With $b\ge1$ bits one can keep the drive sign and a group containing its index, leaving about $m=2q/K$ possibilities. Determine when more complicated encodings help.

- For the driven three-site walk of note 26 use probabilities 0.75 and 0.25 for the two directions and equal probabilities in neutral rings. Compare full records with a fixed and a rotating one-bit site sensor. Reverse the hidden path **before** reading the sensor. Use exact short path calculations and independent simulations. Test whether the rotating sensor preserves the relevant likelihood rate against a neutral ring.
- Predict a time versus calibration boundary at $\log(2q/K)\approx nD$, where $D$ is the divergence rate of the driven process from a **neutral** module. This is different from the divergence between the two playback directions. For the 0.75 walk this predicts about 5.3 steps per bit at leading order. Seek finite bounds valid for every encoder, including a converse, and the width of the transition. Compare the predicted second-order profile to actual probabilities or finite bounds.
- Check an intermittent three-site walk, with probability of a clockwise move 0.9 conditional on moving and otherwise possibly staying, and a stationary Gaussian input with a delayed noisy copy. Choose parameters to match $D$ across families. Use full channel values for these comparisons. Look for failure of an exact finite-sample collapse. Use at least 4,000 independent clips per main simulation setting, report Monte Carlo errors and separate exact from asymptotic conclusions.

Record material extensions prompted by the results separately. The experiment tests statistical direction under specified observation rules. It makes no claim of a universal physical constant or physiological mechanism.
