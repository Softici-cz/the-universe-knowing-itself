# Can a descendant help a creator who does not trust it?

This extension was designed after the [fixed-budget study](panels.md). Use the same [noiseless tree](../../../research/23-branching-worlds.md#the-rules), with equal prior probabilities. An investigator has access to a complete generation of leaves at depth $d\ge1$. It can send a suggested group of siblings to an observer who pays for every leaf inspected. The message need not be trustworthy. Each observed leaf must match the same fixed generation. The observer knows the two possible laws and wants a zero-error answer.

**Example.** A message says “Look at DEF.” The observer finds 101. Their parent exists because at least one of the slots is active. Exactly two siblings are active. Only the even rule can have produced this triple. The observer can now answer without knowing who sent the message or why. A report of 000 leaves both laws possible at depth two because that parent may be absent.

## The shortest check

A certificate here is a partial record compatible with only one law. Every nonempty generation has a certificate of length three. Point to a group containing an active leaf and check all three positions. A nonzero group certifies its own parent and its parity identifies the law. No two observations suffice, since each pair has the same distribution in both models. For an empty generation the observer must inspect all $3^d$ leaves. Every omitted slot might be the only active leaf in the odd regime.

Checking a fully specified group always works when the suggestion is useful. On receiving an unhelpful suggestion whose group is empty, the observer may inspect every remaining leaf and take parity. False messages cannot produce a wrong answer under this protocol. A helpful writer can use one of $3^{d-1}$ addresses, defaulting to the first if no group is occupied. No separate symbol for emptiness is necessary. A nonempty generation therefore admits a short verifiable answer, but locating such an answer may be expensive.

Let $q_d$ denote the even model's probability of an empty generation at depth $d$. Under equal priors the expected number of checks with a helpful pointer is

$$
3+(3^d-3)q_d/2.
$$

At depth two the message takes at most two binary digits. Of the 512 equally weighted assignments, 436 admit a three-leaf check and 76 require nine. The mean is $249/64=3.890625$ reads. The worst case is still nine. As $d$ increases, $q_d\to1/3$, so the average still grows exponentially. An observer selected from the surviving worlds would face a different distribution.

## What if there is no message?

A fair comparison allows the unaided observer to choose the next leaf adaptively and stop whenever the available record certifies the answer. Let $n_E(s),n_O(s)$ count assignments still possible after record $s$. Define $W(s)$ to be the minimum total number of further reads summed over those assignments. If either count is zero the cost is zero. Otherwise the next read costs one on each compatible assignment and partitions those assignments by the observed value. Hence

$$
W(s)=n_E(s)+n_O(s)+\min_{i\text{ unread}}\left[W(s_{i,0})+W(s_{i,1})\right].
$$

Randomizing the choice cannot beat the minimum. The [exact program](verify-hint.py) gives $W(\text{empty record})=2738$ at depth two. This yields $1369/256=5.34765625$ reads on average, compared with $3.890625$ using good advice. It also checks every suggested group on every supported data vector and enumerates all certificates.

The two computations account only for the verifier's observations. The sender already has the full record, and its search and message have their own cost. No global saving in computation has been established. The experiment asks how a reliable method of verification can coexist with uncertainty about a source. The sender can influence a decision without revealing its identity. The hypothesis that there is such a sender in our universe is a separate matter.
