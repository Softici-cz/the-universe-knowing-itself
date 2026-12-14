import numpy as np


def volba(A, B):
    z = np.stack((A, B)).astype(int)
    n = z.shape[1]
    t = np.arange(1, 32)
    sides = z[..., None] >= t
    raw = (sides[:, :, 0] != sides[:, :, 1]).sum(axis=1)
    # Distance combines physical scale and empirical quantile scale.
    q = 32 * sides.mean(axis=(0, 1, 2))
    u = .52 * t - .48 * q
    d = u[:, None] - u
    kernel = np.exp(-.5 * (d / 2.45)**2)
    # Local linear regression, with weak slope regularization at boundaries.
    m1 = (kernel*d).sum(axis=1, keepdims=True)
    m2 = (kernel*d*d).sum(axis=1, keepdims=True)
    weights = kernel * (1 - d*m1/(m2+2))
    weights /= weights.sum(axis=1, keepdims=True)
    smooth = raw @ weights.T
    base = .35*raw.mean(axis=0) + .65*smooth.mean(axis=0)
    delta = .5*(raw[0]-raw[1])
    contrast = .14*delta + .86*(weights @ delta)
    contrast *= (base.clip(min=0)+.4)/(base.clip(min=0)+1.55)
    center = (base + .45)/(n+1)
    probs = (center + np.array([[1.], [-1.]])*.76*contrast/n).clip(.003,.997)

    # Beta-binomial PMF via successive ratios.
    j = np.arange(29)
    a = probs[..., None]*(n+10)
    b = (1-probs[..., None])*(n+10)
    ratio = (29-j)/(j+1) * (a+j)/(b+28-j)
    pmf = np.concatenate((np.ones((2,31,1)), ratio.cumprod(axis=-1)), axis=-1)
    cdf = pmf.cumsum(axis=-1) / pmf.sum(axis=-1, keepdims=True)
    gain = cdf[1]-cdf[0]
    i, r = np.unravel_index(abs(gain).argmax(), gain.shape)
    return int(i+1), int(r+1), 'A' if gain[i,r] >= 0 else 'B'
