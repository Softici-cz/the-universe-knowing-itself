"""Small-sample forecast comparison. Only three early scores enter a fit.

Run test_model.py to check the estimators without downloading any data.
"""
import numpy as np

DAYS = (5., 30., 60.)
BETAS = np.linspace(.50, 2., 31)
TAUS = np.geomspace(2., 240., 121)
METHODS = ("last", "exp", "shared", "separate", "pulse", "mean30_60")


def step(t, tau, beta):
    return -np.expm1(-(np.asarray(t) / tau) ** beta)


def pulse(t):
    x = np.asarray(t) / 30.
    return x * np.exp(1 - x)


def fit(early, days=DAYS):
    """Fit one or many (3 panels, 3 early dates) arrays. No test argument."""
    y = np.asarray(early, dtype=float)
    t = np.asarray(days, dtype=float)
    if y.ndim == 2:
        y = y[None]
    if y.ndim != 3 or y.shape[1:] != (3, 3) or not np.isfinite(y).all():
        raise ValueError("Expected three panels by three finite training scores")
    if t.shape != (3,) or not np.isfinite(t).all() or not (0 < t[0] < t[1] < t[2]):
        raise ValueError("Expected three increasing positive times")

    # Profile signed amplitudes analytically, then optimize time scale per panel.
    x = step(t, TAUS[None, :, None], BETAS[:, None, None])
    den = (x*x).sum(axis=2)
    dot = np.einsum("ifr,bkr->ifbk", y, x)
    gain = dot**2 / den
    best_k = gain.argmax(axis=-1)
    peak = np.take_along_axis(gain, best_k[..., None], axis=-1)[..., 0]
    best_b = peak.sum(axis=1).argmax(axis=-1)
    i = np.arange(len(y))[:, None]
    j = np.arange(3)[None, :]

    def parameters(b):
        k = best_k[i, j, b]
        return dot[i, j, b, k] / den[b, k], TAUS[k], BETAS[b]

    basis = pulse(t)
    return {
        "last_day": t[-1],
        "last": y[:, :, -1].copy(),
        "mean30_60": y[:, :, 1:].mean(axis=2),  # additional, post hoc control
        "exp": parameters(int(np.argmin(abs(BETAS - 1.)))),
        "shared": parameters(best_b[:, None]),
        "separate": parameters(peak.argmax(axis=-1)),
        "pulse": y @ basis / (basis @ basis),
        "profile": np.maximum(0, (y*y).sum(axis=(1, 2))[:, None] - peak.sum(axis=1)),
    }


def predict(fitted, late=120.):
    """Return one forecast per (run, method, panel), in METHODS order."""
    if not np.isfinite(late) or late <= fitted["last_day"]:
        raise ValueError("Forecast date must be after all training dates")
    values = [fitted["last"]]
    for name in METHODS[1:4]:
        amplitude, tau, beta = fitted[name]
        values.append(amplitude * step(late, tau, beta))
    values.append(fitted["pulse"] * pulse(late))
    values.append(fitted["mean30_60"])
    return np.stack(values, axis=1)


def evaluate(pred, truth):
    """Primary rule requires both average improvements and two panel wins."""
    y = np.atleast_2d(np.asarray(truth, dtype=float))
    pred = np.asarray(pred, dtype=float)
    if (pred.ndim != 3 or pred.shape[1:] != (len(METHODS), 3)
            or y.shape != (len(pred), 3) or not np.isfinite(y).all()
            or not np.isfinite(pred).all()):
        raise ValueError("Need one finite late score per run and panel")
    errors = abs(pred - y[:, None, :])
    mae = errors.mean(axis=-1)
    wins = (errors[:, 2] < errors[:, 0]).sum(axis=1)
    passed = (wins >= 2) & (mae[:, 2] < np.minimum(mae[:, 0], mae[:, 1]))
    return errors, mae, wins, passed
