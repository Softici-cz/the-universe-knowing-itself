import numpy as np


def volba(A, B):
    n = len(A)
    t = np.arange(1, 32)
    def counts(x):
        return ((x[:, 0, None] >= t) != (x[:, 1, None] >= t)).sum(0)
    a, b = counts(A), counts(B)
    w = [1, 2, 3, 2, 1]
    d = a - b
    smooth = np.convolve(d, w, 'same') / np.convolve(np.ones(31), w, 'same')
    mid = (a + b) / 2
    delta = np.minimum(np.maximum((d + smooth) / 4, -mid), mid)
    delta = np.clip(delta, mid - n, n - mid)
    c = np.stack((mid + delta, mid - delta))[:, :, None]
    j = np.arange(29)
    ratios = (29 - j) / (j + 1) * (c + .5 + j) / (n - c + 28.5 - j)
    mass = np.concatenate((np.ones((2, 31, 1)), ratios.cumprod(2)), 2)
    cdf = mass.cumsum(2)
    fa, fb = cdf[:, :, :-1] / cdf[:, :, -1:]
    gain = fb - fa
    i, r = np.unravel_index(abs(gain).argmax(), gain.shape)
    return int(i + 1), int(r + 1), 'A' if gain[i, r] >= 0 else 'B'
