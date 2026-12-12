"""Independent controls for axial.md, scalar.md and cap_profiles.md.

The moving-endpoint check uses floating point quadrature. The finite laws and
cap schedules use rational arithmetic. No numerical limits stand in for proofs.
"""
from fractions import Fraction as Q
from itertools import product
from math import cos, exp, fsum, isclose, log, sinh


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def integrate(f, a=-1.0, b=1.0, n=1024):
    """Simpson quadrature, including both endpoints."""
    h = (b - a) / n
    weights = (4 if k % 2 else 2 for k in range(1, n))
    return h / 3 * (f(a) + f(b) + fsum(
        w * f(a + k * h) for k, w in enumerate(weights, 1)))


def compare(u, v):
    require(isclose(u, v, rel_tol=2e-7, abs_tol=3e-8), (u, v))


def axial():
    checks = 0
    for t in (0.125, 0.75, 1.5, 2.375, 4.0):
        c = log(sinh(t) / t)
        a, b = -t - c, t - c
        m1, m2 = (integrate(lambda z: z**k * exp(t*z - c)) / 2 for k in (1, 2))
        compare(m2, 1 - 2 * m1 / t)
        for h in (lambda x: exp(x) - 1,
                  lambda x: exp(x / 2) * cos(2*x) - x,
                  lambda x: 1 + 2*x - 4*x**2):
            def data(u):
                def tilt(z):
                    return t * z + u * (z*z - 1/3)
                norm = log(integrate(lambda z: exp(tilt(z))) / 2)
                return integrate(lambda z: h(tilt(z) - norm)) / 2

            p = integrate(h, a, b)
            k = integrate(lambda x: (x + c)*h(x), a, b)
            compare(data(0)*2*t, p)
            # The formula for the u derivative applies to any smooth h.
            step = 1e-5
            direct = (data(step) - data(-step)) / (2 * step)
            predicted = ((1 - m2) * (h(b) - h(a)) - 2*k / t**2) / (2*t)
            compare(direct, predicted)
            checks += 2

        # The unbounded null direction for F has H=exp(x)-1.
        k_star = integrate(lambda x: (x + c)*(exp(x) - 1), a, b)
        compare(k_star, 2*t*t*m1)
        compare(4*t*m1 + 2*t*t*(m2 - m1*m1),
                2*(1 - m1*m1)*k_star / (t*(1 - m2)))
        compare((1 - m1)*(exp(b) - 1) + (1 + m1)*(exp(a) - 1), 0)
        compare((1 - m2)*(exp(b) - exp(a)), 2*k_star / t**2)
        checks += 5
    return checks


def threshold():
    """Finite mixtures with mean r0=1 and exact square-root densities."""
    roots = list(map(Q, (2, 3, 4))) + [Q(j, 6) for j in range(1, 6)]
    laws = []
    for a, b in product(roots, repeat=2):
        if a < 1 < b:
            w = (b*b - 1) / (b*b - a*a)
            laws.append(((a, w), (b, 1 - w)))

    def reading(law, cost):
        return sum(p * cost(u) for u, p in law) / sum(p*u for u, p in law)

    # cost(u) = r F(r), r = u**2. The second choice attains equality
    # in (6) of scalar.md with d=1/3, L=3 on this range.
    costs = [lambda u: u*u, lambda u: 3*u + (u*u-1)/3,
             lambda u: u*u + (u*u-2)**2]
    checks = 0
    for left, right in product(laws, repeat=2):
        mixed = [(u, p/3) for u, p in left] + [(u, 2*p/3) for u, p in right]
        require(sum(p*u*u for u, p in mixed) == 1, "area constraint")
        require(reading(mixed, costs[0]) > 1, "strict Jensen")
        require(reading(mixed, costs[1]) == 3, "equality test")
        for cost in costs:
            low, high = sorted((reading(left, cost), reading(right, cost)))
            require(low <= reading(mixed, cost) <= high, "two-value bound")
        checks += 6
    return checks


def schedule():
    """Probability 2^-j at 2j log 2, otherwise at zero, caps k log 2."""
    checks = 0
    for j in range(2, 129):
        def profile(k):
            return 1 + Q(2**min(2*j, k) - 1, 2**j)
        require(profile(1) == 1 + Q(1, 2**j), "fixed cap tends to 1")
        require(profile(j // 2) <= 1 + Q(1, 2**(j // 2)), "slow cap")
        require(profile(j) == 2 - Q(1, 2**j), "intermediate cap tends to 2")
        require(profile(2*j) > 2**j, "fast cap diverges")
        checks += 4
    return checks


if __name__ == "__main__":
    print(f"PASS. {axial()} quadrature and derivative checks for axial tests.")
    print(f"PASS. {threshold()} exact two-value threshold and mixture checks.")
    print(f"PASS. {schedule()} exact cap schedule comparisons.")
