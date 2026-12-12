"""Finite controls for HISTORIES.md. These do not take a continuum limit."""
from __future__ import annotations

from cmath import exp as cexp
from fractions import Fraction as Q
from itertools import product
from math import cos, exp, factorial, fsum, pi, sin, sqrt


def check(value: complex, reference: complex, tol: float = 3e-11) -> None:
    if abs(value - reference) > tol * max(1.0, abs(reference)):
        raise AssertionError((value, reference))


def require(flag: bool) -> None:
    if not flag:
        raise AssertionError("finite history test failed")


def check_exchange_and_blocks() -> None:
    # IA3 and GS §1. A rational strict lower bound for e suffices in both.
    e_lower = sum(Q(1, factorial(k)) for k in range(13))
    c2 = Q(16 * 81**81, factorial(81)) / e_lower**81
    require(c2 < Q(843, 1000)**2 and 18 < e_lower**3)
    # The vacuum and the level-81 diagonal entries of cos(t q) follow
    # from the normal ordering expansion with vacuum variance 1/2.
    t = 0.05
    d0 = exp(-t*t/4)
    d1 = d0 * fsum((-t*t/2)**k * factorial(81)
                   / (factorial(81-k) * factorial(k)**2) for k in range(82))
    require(-1 < d1 < d0 < 1)
    for theta in (0, 0.25, pi/4, 1.3, pi/2):
        p = sin(theta)**2
        pred = d0 * cos(theta)**2 + d1 * p
        for n in (2, 5, 8):
            # A string describes the distinguished-mode measurement
            # after the other block sites have been traced out.
            outcomes = []
            for bits in product((0, 1), repeat=n):
                k = sum(bits)
                weight = p**k * (1-p)**(n-k)
                mean = (k*d1 + (n-k)*d0)/n
                outcomes.append((weight, mean))
            check(fsum(w for w, _ in outcomes), 1)
            check(fsum(w*m for w, m in outcomes), pred)
            check(fsum(w*(m-pred)**2 for w, m in outcomes),
                  p*(1-p)*(d0-d1)**2/n)


def integrate(function, bound: float = 10.0, count: int = 16384) -> complex:
    dx = 2*bound/count
    values = [function((j+0.5)*dx-bound) for j in range(count)]
    return dx * complex(fsum(z.real for z in values), fsum(z.imag for z in values))


def vacuum(p: float, tau: float = 1.0) -> float:
    return pi**(-0.25) * exp(-0.5*(p/tau)**2)/sqrt(tau)


def check_phases() -> None:
    # ME11. T(a) multiplies by exp(ia p / hbar), W(b) sends p to p-b.
    for p, b, lam, hbar in product((-2.0, -0.2, 0.7, 2.5), (-0.4, 1.8),
                                   (-1.4, 0.0, 0.8), (0.25, 1.7)):
        check(cexp(1j*lam*p*p)*cexp(-1j*lam*(p-b)**2),
              cexp(-1j*lam*b*b)*cexp(1j*2*hbar*lam*b*p/hbar))
    # GS3 and the one-site product overlap of Gaussian shears.
    for lam in (0.1, 0.5, 1, 4):
        def w(p):
            return cexp(1j*lam*p*p) * vacuum(p)
        check(integrate(lambda p: vacuum(p)*w(p)), (1-1j*lam)**(-0.5))
        for t in (0.1, 0.7, 2.3):
            check(integrate(lambda p: w(p).conjugate()*w(p-t)),
                  exp(-t*t/4-lam*lam*t*t))
    # IA11. A smooth marker supported strictly inside (1,2).
    def g(p):
        s = (p-1.5)/0.36
        return exp(1-1/(1-s*s)) if abs(s) < 1 else 0.0
    a = 2.125
    previous = 1.0
    for j in range(9):
        theta = j*pi/16
        def marked(p):
            return cexp(1j*theta*g(p))*vacuum(p)
        d = integrate(lambda p: marked(p).conjugate()*marked(p-a)).real
        if j == 0:
            check(d, exp(-a*a/4))
        check(d, integrate(lambda p: vacuum(p)*vacuum(p-a)
                          * cos(theta*(g(p)-g(p-a)))))
        require(0 < d < previous)
        previous = d


def check_two_pulses() -> None:
    # Exponential of -i*pi*K/2 for an orthonormal x,y in a product of
    # one two-level site with a two-state auxiliary flag.
    def dot(x, y):
        return sum(a.conjugate()*b for a, b in zip(x, y, strict=True))
    def turn(z, x, y):
        xx, yy = dot(x, z), dot(y, z)
        return [u+(xx-yy)*b-(xx+yy)*a for u, a, b
                in zip(z, x, y, strict=True)]
    a, b = [1, 0, 0, 0], [0, 1, 0, 0]
    for amplitude in (1, 0, -1, 0.6j, 0.3-0.5j):
        c = [amplitude, 0, sqrt(1-abs(amplitude)**2), 0]
        z = turn(turn(a, a, b), b, c)
        for u, v in zip(z, c, strict=True):
            check(u, v)
        check(dot(z, z), 1)
        check(abs(z[1])**2+abs(z[3])**2, 0)


def check_mixtures() -> None:
    # Gaussian density identities and sparse finite product martingales.
    for tau in (0.25, 0.7, 0.9):
        def h(p):
            return exp(-(tau**-2-1)*p*p)/tau
        def expect(k):
            return integrate(lambda p: h(p)**k*vacuum(p)**2).real
        check(expect(1), 1)
        second = 1/(tau*sqrt(2-tau*tau))
        check(expect(2), second)
        n = 5
        probability = {}
        for S in product((0, 1), repeat=n):
            w = Q(1)
            for i, bit in enumerate(S, 1):
                w *= Q(1 if bit else i, i+1)
            probability[S] = w
        require(sum(probability.values()) == 1)
        brute = fsum(float(w*v)*second**sum(i*j for i, j in zip(S, T, strict=True))
                     for S, w in probability.items() for T, v in probability.items())
        analytic = 1.0
        for i in range(1, n+1):
            analytic *= 1+(second-1)/(i+1)**2
        check(brute, analytic)
        require(analytic < exp(second-1))
    # Symmetric fluctuations of the squared width on a full multiplet.
    for ell in range(14):
        a = 0.4/(ell+1)
        m = 2*ell+1
        total = 0
        for s, t in product((-a, a), repeat=2):
            def mixed(p):
                def ratio(u):
                    return exp(p*p*u/(1+u))/sqrt(1+u)
                return vacuum(p)**2*ratio(s)*ratio(t)
            integral = integrate(mixed).real
            check(integral, (1-s*t)**(-0.5))
            total += integral**m/4
        check(total, ((1-a*a)**(-m/2)+(1+a*a)**(-m/2))/2)
        require(0 < total-1 <= (m*a*a)**2)


if __name__ == "__main__":
    check_exchange_and_blocks()
    check_phases()
    check_two_pulses()
    check_mixtures()
    print("PASS  finite exchange bounds, sector markers, shear phases, restored auxiliaries and Gaussian mixtures")
