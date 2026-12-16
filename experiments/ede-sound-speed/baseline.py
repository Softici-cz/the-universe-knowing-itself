"""Small constrained LCDM profiles. Reuse the zero-fraction derivative before refreshing it."""

from optim import *


def baseline():
    names = ["l_pair_a", "l_high_a", "l_box_warm"]
    cases = ["pair", "high", "box"]
    idx = np.arange(5, 12)
    start = old(0, False)
    y, x, v = job(start)
    # Share the fiducial derivative only for the first step.
    J = deriv()[0]
    with ProcessPoolExecutor(min(nw, 5)) as pool:
        first = [predict(y, v, J, mode, 0.01, idx) for mode in cases]
        trials = list(pool.map(job, first))
        jobs = [row[0] + np.eye(12)[i] * dy[i] for row in trials for i in idx]
        probes = list(pool.map(job, jobs))
        derivs = [
            np.array([(probes[7 * j + i][2] - t[2]) / dy[5 + i] for i in range(7)])
            for j, t in enumerate(trials)
        ]
        for j, t in enumerate(trials):
            record(names[j], 0, t)
        for it in range(5):
            nsteps = [
                predict(t[0], t[2], a, m, 0.02, idx)
                for t, a, m in zip(trials, derivs, cases)
            ]
            for j, t in enumerate(pool.map(job, nsteps)):
                u, _, w = trials[j]
                step = (t[0] - u)[idx]
                if penalty(t[2], cases[j]) < penalty(w, cases[j]):
                    if step @ step > 1.0e-12:
                        derivs[j] += np.outer(
                            step / (step @ step), t[2] - w - step @ derivs[j]
                        )
                    trials[j] = t
                    record(names[j], it + 1, t)
        for name, t in zip(names, trials):
            print("final approximate", name, t[2][-2:], flush=True)
            np.save("done_" + name, t[0])


if __name__ == "__main__":
    baseline()
