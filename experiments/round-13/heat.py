"""Note 25. Two gases, blinded order, matched endpoints and consistency checks."""
from fractions import Fraction as F
from math import acosh, asinh, cosh, log, pi, sinh, sqrt

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import digamma


def check(actual, target, atol=3e-10, rtol=1e-10):
    np.testing.assert_allclose(actual, target, rtol=rtol, atol=atol)


def background(eps, t):
    """Dimensionless H_Lambda=1. The stable sum avoids subtracting two close numbers."""
    d = sqrt(1 + 4*eps)
    xb = 2*eps/(1+d)
    x = xb + d*sinh(1.5*t)**2
    return x, d*sinh(3*t)/(2*x)


def check_ages():
    print("\nAges in units of 1/H_Lambda")
    tau = pi/4 + log(2+sqrt(3))/(2*sqrt(3))
    sigma = 13/8 - 15*asinh(1)/(8*sqrt(2))
    for eps in (0., 0.0001, 0.001, 0.01, 0.02, 0.03):
        d = sqrt(1+4*eps)
        xb = 2*eps/(1+d)
        late = (1+sqrt(1-32*eps))/4
        def age(v):
            # x = xb + y^2, so the endpoint singularity disappears.
            number = quad(lambda y: 2/(3*sqrt(y*y+d)), 0, sqrt(v-xb),
                          epsabs=1e-13, epsrel=1e-13)[0]
            check(number, acosh((1+2*v)/d)/3)
            x, h = background(eps, number)
            check(x, v)
            check(h*h, 1 + 1/x - eps/x**2)
            check(background(eps, -number), (v, -h))
            return number
        a, b = age(late), age(1)
        check(1-0.5/late+2*eps/late**2, 0)
        if eps == 0:
            check(a, 2*sqrt(3)*(tau-pi/4)/3)
            check(b, 2*sqrt(2)*(13-8*sigma)/45)
        else:
            early = 8*eps/(1+sqrt(1-32*eps))
            assert xb < early < late
            check(early**2-early/2+2*eps, 0)
        print(f"  eps={eps:.5f}   acc={a:.9f}   equal={b:.9f}   R={a/b:.9f}")


def test_gases():
    """Integrate temperatures and the entropy source, then reconstruct from bits."""
    errors = []
    for eps in (0.0001, 0.001, 0.01, 0.03):
        xb = background(eps, 0)[0]
        for beta in (0., 0.25, 1., 3., None):
            def rates(t, state):
                t1, t2, _, _ = state
                h = background(eps, t)[1]
                g = beta*h if beta is not None else 0.8 + 0.2*cosh(t)
                flux = g*(t1-t2)
                q = (t1-t2)/(t1+t2)
                return (-h*t1-flux, -2*h*t2+flux, flux*(1/t2-1/t1), h*q)
            sol = solve_ivp(rates, (0, 0.85), (1., 1., 0., 0.), method="DOP853",
                            rtol=2e-13, atol=2e-15, t_eval=np.linspace(0, 0.85, 251))
            if not sol.success:
                raise RuntimeError(sol.message)
            t1, t2, S, integral = sol.y
            N = np.array([log(background(eps, t)[0]/xb)/3 for t in sol.t])
            q = (t1-t2)/(t1+t2)
            assert np.min(np.diff(S)) >= -1e-12
            assert np.min(t2)>0 and np.min(q)>-1e-12
            recon = integral + np.log1p(-q*q)
            check(S, recon)
            check(S, np.log(t1*t2)+3*N)
            errors.append(np.max(np.abs(S-recon)))
            if beta is not None:
                d = sqrt(1+4*beta**2)
                y = np.tanh(d*N/2)
                check(q, y/(d+2*beta*y))
                check(S, 2*np.log(np.cosh(d*N/2)+2*beta/d*np.sinh(d*N/2))
                      - 2*beta*N+np.log1p(-q*q))
    print(f"\nTwo gases, {len(errors)} models. Maximum error in bit integral {max(errors):.3g}")


def test_unequal():
    """Different heat capacities, fixed total C1+C2=1. Use N as the clock."""
    for c in (0.13, 0.333, 0.5, 0.8):
        def rhs(N, state):
            t1, t2, _, _ = state
            flux = (0.07+0.12*N)*(t1-t2)
            r = c*t1/(c*t1+(1-c)*t2)
            return (-t1-flux/c, -2*t2+flux/(1-c), flux*(1/t2-1/t1), r-c)
        sol = solve_ivp(rhs, (0, 2.), (1., 1., 0., 0.), method="DOP853",
                        rtol=2e-13, atol=1e-15, t_eval=np.linspace(0, 2, 201))
        if not sol.success:
            raise RuntimeError(sol.message)
        t1,t2,S,A = sol.y
        prob = t1/(t1+t2)
        r = c*prob/(c*prob+(1-c)*(1-prob))
        divergence = c*np.log(c/r)+(1-c)*np.log((1-c)/(1-r))
        check(S, A-divergence)
        check(S, c*np.log(t1)+(1-c)*np.log(t2)+(2-c)*sol.t)
        if c==0.5:
            check(2*S,2*A+np.log(4*prob*(1-prob)))
    print("Unequal-capacity formula checked at four heat capacity shares.")


def test_feedback():
    """Illustration with backreaction. Choose units 8*pi*G/3=1 and a_b=1.
    The two thermal densities scale as c*T_i/a^3. Matter includes rest mass.
    """
    vacuum, matter, c, beta = 0.08, 0.8, 0.06, 0.4
    B = vacuum+matter+2*c
    def ode(t, state):
        a,h,r,m,s,i = state
        hd = -1.5*((matter + c*(4*r+5*m)/3)/a**3 - 2*B/a**6)
        flux = beta*h*(r-m)
        return a*h, hd, -h*r-flux, -2*h*m+flux, flux*(1/m-1/r), h*(r-m)/(r+m)
    sol = solve_ivp(ode, (0,2.), (1.,0.,1.,1.,0.,0.), method="DOP853",
                    rtol=1e-13, atol=1e-15, t_eval=np.linspace(0,2,501))
    if not sol.success:
        raise RuntimeError(sol.message)
    a,h,r,m,s,i = sol.y
    np.testing.assert_array_less(0, h[1:])
    err = h*h-(vacuum+(matter+c*(r+m))/a**3-B/a**6)
    check(err,0)
    check(s, i+np.log1p(-((r-m)/(r+m))**2))
    print(f"Feedback, max Friedmann constraint error {max(abs(err)):.3g}")


def compare_histories(n, seed):
    """Finite heat pulses in the ideal limit of negligible expansion during contact."""
    rng = np.random.default_rng(seed)
    L = log(4)
    print(f"\nTwo histories, {n:,} trials per history, seed {seed}")
    for label, jump, alpha, expected in (("A",2,F(3,5),F(27,25)),("B",4,F(5,6),F(75,64))):
        hot, cold = F(1,jump), F(1,jump**2)
        mean, diff = (hot+cold)/2, alpha*(hot-cold)/2
        hot2, cold2 = mean+diff, mean-diff
        factor = F(jump,4)
        u,v = hot2*factor, cold2*factor**2
        assert u/(u+v)==F(3,4) and 64*u*v==expected
        s = log(expected)
        def probability(a):
            ratio = np.where(a<jump, a, float(hot2/cold2)*a/jump)
            return ratio/(1+ratio)
        area = quad(lambda x: 2*probability(np.exp(x))-1,0,L,points=[log(2)])[0]
        check(area+log(3/4),s)
        p = probability(np.exp(rng.uniform(0,L,n)))
        # Two independent exponential thermometers. Only their comparison survives.
        Z = rng.exponential(p)>rng.exponential(1-p)
        # Exact run lengths, conditional on the first independent terminal bit.
        first = rng.random(n) < float(u/(u+v))
        K = rng.geometric(np.where(first, float(v/(u+v)), float(u/(u+v))))
        counts = K+2
        values = L*(2.*Z-1)+log(4)-(digamma(K+1)+np.euler_gamma)
        se = values.std(ddof=1)/sqrt(n)
        check(counts.mean(), 16/3, atol=0.025)
        check(values.mean(), s, atol=6*se)
        print(f"  {label}   dS/C_V={s:.9f}   P(random)={0.5+area/(2*L):.8f}"
              f"   estimate={values.mean():.7f}   SE={se:.7f}   readings={counts.mean():.5f}")
    # E of the harmonic number via its convergent tail sum, without random data.
    for p in (0.5, 0.6, 0.75, 0.9):
        j = np.arange(1.,1501.)
        tail = p**j+(1-p)**j
        check(np.sum(tail/j),-log(p*(1-p)))
        check(2+np.sum(tail),1/(p*(1-p)))
    check(log(75/64),log(0.75*cosh(L/2)**2))


def pressure_test():
    """Exploratory checks. The simulated controller and the estimator have separate seeds."""
    design = np.random.default_rng(413)
    sampling = np.random.default_rng(414)
    L, n = log(4), 50_000
    rows = []
    for _ in range(32):
        strength = design.uniform(0, 0.08)
        k = design.integers(1, 5)
        phase = design.uniform(0, 2*pi)

        def rhs(N, state):
            t1, t2, _, _ = state
            beta = strength*(1+0.8*np.sin(2*pi*k*N/L+phase))
            flux = beta*(t1-t2)
            return (-t1-flux, -2*t2+flux, flux*(1/t2-1/t1), (t1-t2)/(t1+t2))

        res = solve_ivp(rhs, (0, L), (1., 1., 0., 0.), method="DOP853",
                        rtol=2e-12, atol=1e-14, dense_output=True)
        if not res.success:
            raise RuntimeError(res.message)
        t1, t2, prod, area = res.y[:, -1]
        q = (t1-t2)/(t1+t2)
        if q <= 0.5:
            raise AssertionError("Terminal contact would have to move heat uphill")
        # A terminal pulse conserves total energy and leaves P=3/4 in every history.
        a, b = 0.75*(t1+t2), 0.25*(t1+t2)
        truth = prod + log(a*b/(t1*t2))
        check(truth, log(a*b) + 3*L)
        check(truth, area + log(0.75))
        x, y = res.sol(sampling.uniform(0, L, n))[:2]
        bit = sampling.exponential(x) > sampling.exponential(y)
        first = sampling.exponential(a, n) > sampling.exponential(b, n)
        K = sampling.geometric(np.where(first, 0.25, 0.75))
        estimate = L*(2*bit.mean()-1) + log(4) - np.mean(digamma(K+1)+np.euler_gamma)
        # Exact infinite-data limit if every bit is independently flipped at rate 0.1.
        wrong = 0.8*area + log(1-0.4**2)
        rows.append((truth, estimate, wrong))
    truth, estimate, wrong = np.array(rows).T

    def rmse(x):
        return np.sqrt(np.mean((x-truth)**2))

    print("\n32 matched endpoints. Design seed 413, sampling seed 414. 50000 trials per history.")
    print(f"  range={truth.min():.7f}..{truth.max():.7f}  endpoint oracle RMSE={rmse(truth.mean()):.7f}")
    print(f"  bit and run RMSE={rmse(estimate):.7f}  10% flips ignored, asymptotic RMSE={rmse(wrong):.7f}")
    # A hidden common factor A^0.2 is invisible to all comparisons.
    scale = np.exp(0.2*L)
    check((a*scale)/(a*scale+b*scale), 0.75)
    check(log((a*scale)*(b*scale))-log(a*b), 0.4*L)
    print(f"  common heating shifts the gas entropy change by {0.4*L:.7f} with the same bits")


def order_test():
    """Before contact P=3/4, after full equilibration P=1/2. Uniform order prior."""
    from math import comb

    def accuracy(n):
        weight = 0
        for i in range(n+1):
            for j in range(i+1):
                weight += (1 if i == j else 2)*comb(n, i)*3**i*comb(n, j)
        return F(weight, 2*8**n)

    n = next(i for i in range(1, 100) if accuracy(i) >= F(19, 20))
    assert n == 20
    print(f"\nBlind order, comparisons per snapshot: {n-1} -> {float(accuracy(n-1)):.8f},"
          f" {n} -> {float(accuracy(n)):.8f}")


if __name__ == "__main__":
    check_ages()
    test_gases()
    test_unequal()
    test_feedback()
    compare_histories(1_000_000, 20261216)
    pressure_test()
    order_test()
