"""Finite controls for the prior-claim audits and the two-cut domain tests."""
from fractions import Fraction as F
from math import cosh, exp, factorial, isclose, log, sinh, sqrt, tanh


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)


def parity_sum():
    # Exact identity (6) in hardy_review, including the omitted n=0 term.
    for k in range(1, 33):
        for m in range(1, 2*k+1):
            direct = sum(F(1, m*m-n*n) for n in range(1, 2*k+1) if (n+m) % 2)
            by_odd = sum(F(1, 2*m*r) for r in range(2*k-m+1, 2*k+m+1) if r % 2)
            by_odd -= F(m % 2, 2*m*m)
            check(direct == by_odd, "sine parity sum")


def thresholds():
    # Sign of lambda*tanh(lambda)-1 agrees with
    # (lambda-1)*exp(2*lambda) - (lambda+1).
    for x, below in [(F(11996786, 10**7), True), (F(11996787, 10**7), False)]:
        partial = sum((2*x)**n / factorial(n) for n in range(29))
        upper = partial + (2*x)**29/factorial(29)/(1-2*x/30)
        if below:
            check((x-1)*upper < x+1, "critical point upper exponential bound")
        else:
            check((x-1)*partial > x+1, "critical point lower exponential bound")
    # At a=lambda, verify the quadratic term of the first factor in (5).
    check(F(1, factorial(2))-F(1, factorial(3)) == F(1, 3), "small-cut coefficient")
    eps = 0.1
    r = sqrt(eps)
    kappa0 = 2*log(1/eps)/(r-r*r+r**3)
    check(abs(kappa0-18.5804) < 0.0001, "reference value in one-mode table")
    # Independent agreement of the binomial sum, Gaussian formula and (5).
    for a, lam in [(1, 1), (1.04, 0.7), (1.2, 1.1)]:
        for j in range(1, 10):
            s = j/10
            b, u = a*sqrt(s), lam*sqrt(s)
            rho = (1-b)/(1+b)
            ratio = exp(4*u)*rho**2
            term = exp(u)*sqrt(1-rho**2)
            acc = term
            for k in range(1, 1200):
                term *= ratio*(2*k-1)/(2*k)
                acc += term
            exact = ((cosh(u)-sinh(u)/b)*(cosh(u)-b*sinh(u)))**(-0.5)
            check(isclose(acc, exact, rel_tol=1e-12), "cell oscillator expansion")


def literature_controls():
    # Baraiya, Lemma 1. Coefficients in sin(k theta) and cos(k theta).
    u1, u2 = (F(1, 2), -F(1, 4)), (F(1, 4), -F(1, 4))
    check(sum(t*t for t in u1)/2 == F(5, 32), "u1 norm")
    check(sum(t*t for t in u2)/2 == F(1, 16), "u2 norm")
    check(sum(k*a*b for k, (a, b) in enumerate(zip(u1, u2), 1)) == F(1, 4),
          "coefficient of pi in derivative pairing")
    # EV424. Real phase via divisor sums, measured in units of pi^4.
    for d, weights, target in [(1, [(1, 1)], F(1, 12)),
                               (2, [(2, 2), (1, -1)], -F(1, 96)),
                               (4, [(4, 2), (2, -1)], -F(1, 1536))]:
        check(sum(F(w, 6*k*k) for k, w in weights)/(2*d*d) == target,
              "phase grouping")
    # Wang. q = sqrt(w1/w0); gamma = 1, w0 absorbed in normalization.
    for q in (F(1, 10), F(1, 2), F(4, 3), F(7, 2)):
        for r in range(1, 20):
            delta = 2*q/(1+q*q)
            value = 2*q-(r+q*q)*delta/2
            check((value < 0) == (r > 2+q*q), "Wang signed exhaustions")
    # (5) in quadrature, boundary of the elementary excess estimate.
    for omega in (16, 31, 100):
        for i in range(201):
            u = omega*i/100
            value = u/tanh(u/2) if u else 2
            bound = (u*u+omega**2)/(2*omega)+2*omega*exp(-omega/2)
            check(value <= bound + 1e-12, "thermal multiplier check")


if __name__ == "__main__":
    parity_sum()
    thresholds()
    literature_controls()
    print("PASS  parity sums, 1.1996786 < critical lambda < 1.1996787, oscillator expansions and review controls")
