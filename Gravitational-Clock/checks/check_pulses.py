"""Finite controls for pulse detection, orbit bounds and spectral compression.

The only inputs are constants written in this program. Exact arithmetic is used
for discrete support counts and the cap inequalities. Floating point checks
are additional controls and are never used to decide a continuum limit.
"""
from __future__ import annotations

import cmath
from fractions import Fraction as F
import itertools
import math


def require(statement: bool, label: str) -> None:
    if not statement:
        raise ArithmeticError(label)


def close(x: complex, y: complex, eps: float = 3e-12) -> None:
    require(abs(x-y) <= eps, f"roundoff check {x} vs {y}")


def orbit() -> None:
    # The rational bilateral shift, with exact zeros beyond the test vector.
    # (P4) uses a norm bound on the entire vector, including every tail site.
    cases = 0
    for n in (2, 3, 5, 8, 13, 21):
        for period in (3, 4, 7):
            for width in range(1, period):
                v = {x: (3*x*x + 2*x + 7) % 23 - 11
                     for x in range(-30, 31) if x % period < width}
                p = sum(t*t for t in v.values())
                w = [sum(v.get(x-k, 0) for k in range(n))
                     for x in range(-30, 31+n)]
                count = max(sum((x-k) % period < width for k in range(n))
                            for x in range(period))
                require(sum(t*t for t in w) <= count*n*p, "shift support bound")
                # Two evaluations of (P9): triangular returns and the tensor.
                s = sum((n-abs(k))*sum(v[x]*v.get(x-k, 0) for x in v)**2
                        for k in range(-n+1, n))
                t = {}
                for k, x, y in itertools.product(range(n), v, v):
                    t[x+k, y+k] = t.get((x+k, y+k), 0) + v[x]*v[y]
                require(s == sum(u*u for u in t.values()), "tensor norm")
                cases += 1
    print(f"PASS  support and probability-only orbit identities in {cases} rational cases")


def finite_weyl() -> None:
    # A periodic model for the V, T phase and the second input of (T1).
    # The identity concerns the phase only. There is no translation of a
    # finite real position spectrum by a nonzero constant.
    for n in (4, 8, 16, 20, 48):
        phase = [1j**(x % 4) for x in range(n)]
        require(all(phase[(x+1) % n] == 1j*phase[x] for x in range(n)), "Weyl phase")
        c = [math.cos(2*math.pi*k/n) for k in range(n)]
        close(sum(c)/n, 0)
        close(sum(x*x for x in c)/n, 0.5)
        psi = [sum(cmath.exp(1j*(math.pi*x/4+2*math.pi*k*y/n))
                   for k, x in enumerate(c))/n for y in range(n)]
        close(sum(abs(v)**2 for v in psi), 1)
        phase_after = sum(abs(v)**2*phase[x]**2 for x, v in enumerate(psi))
        close(phase_after, sum(cmath.exp(-1j*math.pi*x/2) for x in c)/n)
        require(abs(phase_after)**2 <= 0.5+1e-13, "delocalization")
    print("PASS  finite Weyl phase and momentum-cosine pulse on five periodic grids")


def model() -> None:
    # Variance of the first position is 1. Rescale P by j in (P11).
    log2 = math.log(2)
    cdf = lambda x: math.erf(x / math.sqrt(2))
    m_lo, m_hi = .67448974, .67448976
    require(cdf(m_lo) < .5 < cdf(m_hi), "median bracket")
    m = (m_lo+m_hi)/2
    # Before the fixed convolution, x/j is normal. Use ratios in log units.
    for s in range(2, 10):
        prob = 0.
        for k in range(2, 12, 2):
            lower = math.log(m)+log2*(3**k-3**s)
            upper = log2*(2*3**k-3**s)
            radial = lambda z: cdf(math.exp(min(6., z)))
            prob += radial(upper)-radial(lower)
        expected = .5 if s % 2 == 0 else 0.
        # Earlier shells reach at most j_s^(-1/3) after rescaling.
        # This is still 1/512 at s=3, so retain the finite correction.
        tolerance = 2**(-(3**(s-1)))+1e-8
        require(abs(prob-expected) < tolerance, "shell coverage")
        for tau in (0.1, math.pi/2, math.pi):
            amp = 1-prob+prob*cmath.exp(1j*tau)
            target = math.cos(tau/2)**2 if s % 2 == 0 else 1.
            close(abs(amp)**2, target, 4*tolerance)
    for j in (10, 100, 10000):
        # On the broad packet the standardized momentum is 2j P.
        low = math.erf(math.sqrt(2*j))
        require(low > 1-2e-9, "centered momentum band")
        shifted = .5*(math.erf(math.sqrt(2)*(math.sqrt(j)-j))
                      -math.erf(math.sqrt(2)*(-math.sqrt(j)-j)))
        require(shifted < 1e-9, "translated momentum band")
        require(math.exp(-1/(8*j*j)) > 1-1/(8*j*j)-1e-15, "translation overlap")
    print("PASS  Gaussian median shells before smoothing and the shrinking momentum band")


def compressed() -> None:
    # A general spectral measure supported on two points, including endpoints.
    n = 0
    for a, b, p in itertools.product(range(17), range(17), range(13)):
        x, y, w = a/16, b/16, p/12
        mean = w*x+(1-w)*y
        z = lambda t: w*cmath.exp(1j*t*x)+(1-w)*cmath.exp(1j*t*y)
        pr = abs((1+z(math.pi))/2)**2
        require((1-mean)**2/(1+4/math.pi**2)-2e-14 <= pr
                <= math.cos(math.pi*mean/2)**2 + 2e-14, "S8")
        for t in (0.01, .5, math.pi/2):
            prob = abs(1+1j*z(t))**2/4
            require(abs(prob-(.5-t*mean/2)) <= t*t/16+t**3/12+1e-14, "S10")
            var = w*(1-w)*(x-y)**2
            require(4*t*t/math.pi**2*var-2e-14 <= 1-abs(z(t))**2
                    <= t*t*var+2e-14, "P8")
        pair = lambda v: complex(math.sqrt(1-v*v), v)
        amp = w*pair(x)+(1-w)*pair(y)
        close((abs(amp+1j)**2-abs(amp-1j)**2)/4, mean)
        n += 1
    # Matrix (S6) in the mixing example has eigenvalues 0 and 3/4.
    require(F(1, 2)*F(1, 4) == F(1, 8), "determinant B(0)")
    z0 = (1+2*cmath.exp(3j*math.pi/4))/3
    z1 = -z0.conjugate()
    close((abs(1+z0)**2-abs(1+z1)**2)/4, (1-math.sqrt(2))/3)
    print(f"PASS  {n} two-point probability laws, two-port readout and mixing example")


def weights() -> None:
    count = 0
    # A finite law on healthy readings and a single lost mass. S4 and S9.
    for a, b, c in itertools.product(range(6), repeat=3):
        if a+b+c > 5:
            continue
        weights = [F(a, 5), F(b, 5), F(c, 5)]
        delta = 1-sum(weights)
        for readings in itertools.product((1, 3, 5, 7), repeat=3):
            visible = sum(w for w, x in zip(weights, readings) if x <= 3)
            for p in (1, 2, 10):
                mass = sum(w*F(p, p+x) for w, x in zip(weights, readings))
                require(visible >= mass-F(p, 3)*(1-delta-mass), "S9")
                count += 1
            fixed = sum(w*F(x, 8) for w, x in zip(weights, readings))
            require((fixed+delta)-fixed == delta, "S4")
    print(f"PASS  {count} exact lost-mass and finite-threshold comparisons")


if __name__ == "__main__":
    orbit()
    finite_weyl()
    model()
    compressed()
    weights()
