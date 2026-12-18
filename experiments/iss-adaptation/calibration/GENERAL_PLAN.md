# Can we dispense with opposite pairs?

18 December 2026 · [First plan](PLAN.md) · [Initial partition calculations](codes.json)

This follow-up was prompted by the six-role counterexample. With a balanced vector of six signs a hidden role can erase all time information even though no other single role implements reversal. Exhaustive search gave a retained fraction 2/5 for one bit. The bound for three opposite pairs would have been 1/2. Keep the two classes separate.

## Proposed extension

For any finite number of possible assignments, consider the smallest fraction of the fully calibrated **advantage** that the best $K$ messages can guarantee. Fix the fraction already available with hidden roles. At each record normalize the vector of signed likelihood differences by its total absolute mass. Its sum in absolute value has mean equal to the hidden fraction under the corresponding mass weighting. Average the encoder over permutations within a partition shape. Convexity should reduce the worst-case record to a vector constant on its positive and negative coordinates separately. This suggests a finite game between partition sizes and two-level signed vectors. Check that the bound is sharp using stationary mixtures of pulse trains with individual time symmetry.

## Checks

- Compute the finite game for 2 through 10 roles and powers of two up to full calibration. Evaluate the hidden fractions 0, 1/2 and 1. Check 1/4 and 3/4 at six roles. Marginalize over all allowed sizes, including unused messages.
- Use rational arithmetic to verify matching lower and upper certificates after numerical optimization. For small examples compare against direct enumeration of named assignments, films and encoders. Check that outcomes of a single channel remain reversible in the construction.
- Check whether 2/5 is the sharp value at six roles with no hidden advantage and one bit. Test whether a single signed-vector shape suffices in general. Keep all counterexamples.
- Separately tighten the rotating probe check in the first plan. Enumeration up to twelve steps found at most two moves of uncertainty in the counterclockwise count. Explain this using the two unfinished ends of the film. Use that result for the comparison with research note 26.
