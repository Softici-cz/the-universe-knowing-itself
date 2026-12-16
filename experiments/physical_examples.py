"""Numerical checks for notes 05 and 09. Standard library only, no input data."""
from math import asinh, atan, atanh, cos, isclose, log, log10, pi, sin, sinh, sqrt, tan

from curve_and_rides import area, share


def check(actual, expected):
    # Relative error also tests small physical quantities such as 1e-20 m².
    if not isclose(actual, expected, rel_tol=1e-10):
        raise AssertionError((actual, expected))


def gain(q, x):
    return 1 / ((1 - x*x)**2 + (x/q)**2)


def full_band(q, constant=1, quadratic=0):
    """Integrate (constant + quadratic*x²) G_Q(x) with x = t/(1-t)."""
    def integrand(t):
        u = 1 - t
        return (constant*u*u + quadratic*t*t) / ((1 - 2*t)**2 + (t*u/q)**2)

    return area(integrand)


def check_shares_and_light():
    for q in (0.25, 0.4999, 0.5, 0.5001, 1/sqrt(2), 1, 10):
        total = full_band(q)
        check(total, pi*q/2)
        below = area(lambda x: gain(q, x))
        if q == 0.5:
            correction = 1/pi
        else:
            c = sqrt(abs(1 - 1/(4*q*q)))
            correction = (atanh(c) if q > 0.5 else atan(c)) / (2*pi*q*c)
        check(below / total, 0.5 + correction)
        check(below / total, share(q))
        print(f'Q={q:.7g}  I={below:.8f}  B={below/total:.8f}')

    check(area(lambda x: gain(1/sqrt(2), x)), (pi + 2*log(1 + sqrt(2)))/(4*sqrt(2)))
    peak_share = area(lambda x: gain(1, x), b=1/sqrt(2)) / full_band(1)
    print(f'Q=1 below peak {peak_share:.4%}, below f0 {share(1):.4%}')
    print(f'Q=10 large-Q estimate {0.5 + log(40)/(20*pi):.6f}')

    for degrees in (30, 60, 90, 150, 180):
        theta = degrees*pi/180
        light = area(lambda x: 1 / (1 - 2*cos(theta)*x*x + x**4))
        if degrees == 180:
            check(light, pi/8 + 1/4)
        else:
            c = cos(theta/2)
            check(atanh(c), log(1/tan(theta/4)))
            check(light, pi/(8*sin(theta/2)) + log(1/tan(theta/4))/(4*c))
        if degrees == 60:
            check(1/tan(theta/4), 2 + sqrt(3))
        print(f'Light at {degrees} degrees  I={light:.8f}')


def check_instruments():
    q, f0, density = 10, 120, 0.04
    miles = density*f0*pi*q/2
    exact = density*f0*full_band(q, quadratic=1/q**2)
    check(exact, miles*(1 + 1/q**2))
    print(f'Vibration  Miles {sqrt(miles):.3f} g RMS, full {sqrt(exact):.3f} g RMS')

    kbt, capacitance = 1.380649e-23*300, 1e-12
    for resistance, inductance in ((1000, 1e-6), (500, 1e-4)):
        q = sqrt(inductance/capacitance) / resistance
        f0 = 1/(2*pi*sqrt(inductance*capacitance))
        check(4*kbt*resistance*f0*full_band(q), kbt/capacitance)
    print(f'Capacitor  {kbt/capacitance:.5g} V², {1e6*sqrt(kbt/capacitance):.3f} µV RMS')

    low = 1000*full_band(1/sqrt(2))
    check(low, 1000*pi/(2*sqrt(2)))
    q, f0 = 20, 10000
    band = f0*full_band(q, constant=0, quadratic=1/q**2)
    check(band, pi*f0/(2*q))
    print(f'Low-pass  {low:.2f} Hz, {20*sqrt(low):.2f} nV RMS')
    print(f'Band-pass  {band:.2f} Hz, half-power width {f0/q:.0f} Hz')

    zeta = 1/sqrt(2)
    loop = 20*full_band(1/(2*zeta))
    check(loop, 2*pi*20/(8*zeta))
    print(f'Loop  {loop:.3f} Hz')

    omega, zeta, intensity = 10, 0.25, 0.01
    q = 1/(2*zeta)
    norm_squared = omega*full_band(q)/pi
    check(norm_squared, omega*q/2)
    variance = intensity*norm_squared
    peak = sqrt(1 - 2*zeta**2)
    amplitude = sqrt(gain(q, peak))
    check(amplitude, 1/(2*zeta*sqrt(1 - zeta**2)))
    print(f'Control  variance {variance:.3f}, SD {sqrt(variance):.4f}')
    print(f'Peak  f/f0={peak:.5f}, gain {amplitude:.5f} ({20*log10(amplitude):.3f} dB)')

    q, f0, plateau = sqrt(100), 2000, 1e-24
    check(gain(q, 1)/gain(q, 0), 100)
    variance = plateau*f0*full_band(q)
    check(variance, plateau*f0*pi*q/2)
    print(f'Cantilever  {variance:.5g} m², {1e9*sqrt(variance):.4f} nm RMS, {kbt/variance:.4f} N/m')


def check_cosmic_ages():
    # Times in units of 1/H_Lambda. Integrate dt = da/(a H) with a = a_event*x².
    acc, equal = log(2 + sqrt(3))/3, 2*log(1 + sqrt(2))/3
    for omega_m in (0.3, 0.5):
        ratio = omega_m/(1 - omega_m)
        for density_ratio, age in ((2, acc), (1, equal)):
            a_event = (ratio/density_ratio)**(1/3)
            check(area(lambda x: 2*x*x/sqrt(x**6 + ratio/a_event**3)), age)
            check((ratio*sinh(1.5*age)**2)**(1/3), a_event)
            check(2*asinh(1/sqrt(density_ratio))/3, age)

    # Independent integral definitions from the two games.
    tau = area(lambda x: gain(1, x))
    sigma = 15/8 * area(lambda y: (1 - y*y)**3/(2 - y*y))
    check(2*sqrt(3)*(tau - pi/4)/3, acc)
    check(2*sqrt(2)*(13 - 8*sigma)/45, equal)
    print(f'Flat model  H_Lambda*t_acc={acc:.10f}, H_Lambda*t_eq={equal:.10f}')
    print(f'Age ratio  t_acc/t_eq={acc/equal:.10f}')


if __name__ == '__main__':
    check_shares_and_light()
    check_instruments()
    check_cosmic_ages()
