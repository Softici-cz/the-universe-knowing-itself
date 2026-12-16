"""Generate fixed accuracy offsets and standard-parameter proposal derivatives."""

from design import *
from scipy.special import ndtr, ndtri, logsumexp
from scipy.optimize import lsq_linear
import pandas as pd


def jseries(x, d, shift=0.68):
    h = inverse(x, d)
    ux = np.r_[[h], h[None, :] + np.r_[np.eye(12)[5:] * shift, -np.eye(12)[5:] * shift]]
    return np.array([vector(i) for i in ux])


def anchors():
    dr = np.load("der.npz")["o"][:, :646]
    J0 = (dr[1:8] - dr[8:15]) / 1.36
    J1 = (dr[16:23] - dr[23:30]) / 1.36
    return dr[0] + correction(0), J0, J1


def correction(F):
    A = np.load("fixed4.npz")["o"]
    m = A - np.load("fixed1.npz")["o"]
    return m[0, :646] + np.clip(np.asarray(F)[..., None] / A[1, 652], 0, 1.30) * (
        m[1, :646] - m[0, :646]
    )


def meanvar(r, J):
    V = np.linalg.inv(J @ J.T)
    return -V @ J @ r, V


def trunc(v, m, s, b=1.0):
    return m + s * ndtri(ndtr(-m / s) + v * (ndtr((b - m) / s) - ndtr(-m / s)))


def pdf(x, m, s, b=1.0):
    return (
        np.exp(-0.5 * ((x - m) / s) ** 2)
        / np.sqrt(2 * np.pi)
        / s
        / (ndtr((b - m) / s) - ndtr(-m / s))
    )


if __name__ == "__main__":
    X = np.array([points["baseR"], points["freeR"]])
    r = batch(X, 1, 2, "fixed1")
    batch(X, 4, 2, "fixed4")
    xi = np.concatenate([jseries(x, o[646:]) for x, o in zip(X, r)])
    batch(xi, 1, nw, "der")
    batch(xi[:15], 0.74, nw, "lowder")
