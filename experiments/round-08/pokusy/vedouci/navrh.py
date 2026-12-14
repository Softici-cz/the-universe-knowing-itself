import numpy as np
from math import comb


def volba(A, B):
    t = np.arange(1, 32)
    x, y = np.vstack((A, B)).T
    bits = ((x[:, None] >= t) != (y[:, None] >= t)).reshape(2, 48, 31)
    p = bits.mean(axis=1)
    residual = (bits - p[:, None, :]).reshape(96, 31)
    noise = residual.T @ residual / (47 * 48) + 0.0004 * np.eye(31)
    mid = (bits.sum(axis=(0, 1)) + 0.5) / 97
    scale = np.minimum(1., mid / .22)
    r = np.abs(t[:, None] - t) / 4.
    prior = .004 * np.outer(scale, scale) * (1 + .85*r) * np.exp(-r)
    delta = prior @ np.linalg.solve(prior + noise, p[0] - p[1])
    center = .25 * mid + .75 * (np.convolve(
        np.pad(mid, 2, mode="edge"), [1, 4, 6, 4, 1], "valid") / 16)
    q = np.clip(center[:, None] + delta[:, None] * np.array([.5, -.5]), .003, .997)
    j = np.arange(30)
    mass = np.array([comb(29, i) for i in range(30)]) * (
        q[..., None] ** j * (1 - q[..., None]) ** (29 - j))
    advantage = np.cumsum(mass[:, 1] - mass[:, 0], axis=1)[:, :-1]
    i, h = np.unravel_index(np.abs(advantage).argmax(), advantage.shape)
    return int(i + 1), int(h + 1), "A" if advantage[i, h] >= 0 else "B"
