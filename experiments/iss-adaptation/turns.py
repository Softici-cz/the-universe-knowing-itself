"""Descriptive shape diagnostic. No forecast or scale selection happens here."""
import numpy as np


def min_turns(low, high):
    """Minimum sign changes among nonzero successive differences in intervals.

    An order-preserving map down to the nearest interval endpoint keeps all
    values feasible. Collapsing ties can only discard signs, never add turns.
    Hence dynamic programming over the union of endpoints is exact.
    """
    lo, hi = np.asarray(low), np.asarray(high)
    if (lo.ndim != 1 or len(lo) < 1 or lo.shape != hi.shape
            or not np.isfinite([lo, hi]).all() or (lo > hi).any()):
        raise ValueError("Check bounds")
    grid = np.unique(np.concatenate([lo, hi]))
    states = {(v, 0): 0 for v in grid if lo[0] <= v <= hi[0]}
    for left, right in zip(lo[1:], hi[1:]):
        new = {}
        for v in grid[(grid >= left) & (grid <= right)]:
            for (prev, last), cost in states.items():
                direction = 1 if v > prev else -1 if v < prev else last
                key = v, direction
                new[key] = min(new.get(key, len(lo)), cost + int(direction*last < 0))
        states = new
    return min(states.values())


def summarize_turns(means, sem, width):
    """Use hundredths of the source units to avoid spurious ties or reversals."""
    mu, sigma = np.rint(100*means), np.rint(100*sem)
    turns = []
    for m, se in zip(mu, sigma):
        reported = np.isfinite(m)
        lower = np.maximum(0., m-width*se)
        upper = m+width*se
        turns.append(min_turns(lower[reported], upper[reported]))
    return {"minimum_turns_in_table_order": turns,
            "incompatible_with_k_terms": {str(k): sum(i >= k for i in turns)
                                          for k in range(1, 5)}}
