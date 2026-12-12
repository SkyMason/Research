"""Offline controls for the symbol bounds and the two reading scales.

The polynomial, occupation and determinant comparisons use rational arithmetic.
Trigonometric comparisons use a tolerance. No simulation is used as a proof.
"""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import product
from math import comb, cos, factorial, isclose, pi, prod, sin, sqrt


def verify(claim, context):
    if not claim:
        raise ArithmeticError(context)


def compositions(total, dim):
    if dim == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total - first, dim - 1):
            yield (first, *tail)


def laguerre_wigner(n):
    """Coefficients of (-1)^n L_n(2s), from low to high."""
    return [Q((-1)**n * (-2)**i * comb(n, i), factorial(i))
            for i in range(n + 1)]


def gamma_integral(n, power=0, rate=Q(2)):
    return sum(c * factorial(power + i) / rate**(power + i + 1)
               for i, c in enumerate(laguerre_wigner(n)))


def test_radial_inversion():
    """SR4–5 on exact simplex polynomials h(s)=(1-s)_+^m, including mixed degrees."""
    count = 0
    for dim in range(1, 6):
        for total in range(7):
            for ns in compositions(total, dim):
                polys = [laguerre_wigner(n) for n in ns]
                for m in (dim + 2, dim + 8):
                    # Integrate against the simplex beta integral after d-1 derivatives.
                    value = Q(0)
                    for powers in product(*(range(n + 1) for n in ns)):
                        moment = Q(factorial(m) * prod(map(factorial, powers)),
                                   factorial(m + 1 + sum(powers)))
                        value += moment * prod(p[i] for p, i in zip(polys, powers))
                    one_dim = sum(c * Q(factorial(j)*factorial(m), factorial(m+j+1))
                                  for j, c in enumerate(laguerre_wigner(total)))
                    verify(value == one_dim, ("SR5", ns, m))
                    count += 1
    return count


def test_occupation_weights():
    for n, k in product(range(15), repeat=2):
        b = 2 * gamma_integral(k, n) / factorial(n)
        verify(b == Q(comb(n, k), 2**n), ("SE3", n, k))
    for d, t, n in product((1, 2, 5, 41), (Q(0), Q(1, 4), Q(7)), range(13)):
        # Integrated factors from the single-site Laguerre integral.
        rate = 2 + t/d
        zero = 2 * gamma_integral(0, 0, rate)
        h = 2 * gamma_integral(n, 0, rate)
        s_h = 2 * gamma_integral(n, 1, rate)
        other_s_h = 2 * gamma_integral(0, 1, rate)
        mult = comb(n + d - 1, n)
        observed = mult * h * zero**(d-1)
        differentiated = mult * (s_h + (d-1)*h*other_s_h/zero)*zero**(d-1)/d
        r = t/(2*d+t)
        verify(observed == mult*(1-r)**d*(-r)**n, ("SM5", d, t, n))

        def shifted(i):
            if i < 0:
                return 0
            return comb(d+i, i)*(1-r)**(d+1)*(-r)**i

        verify(differentiated == (shifted(n)+shifted(n-1))/2,
               ("SM5 derivative", d, t, n))
    for z, n in product((Q(-3, 5), Q(0), Q(1, 8), Q(4, 5)), range(17)):
        lam = (1-z)/(1+z)
        verify(gamma_integral(n, 0, 1+lam) == z**n/(1+lam), ("SD14", z, n))
    # Vacuum symbol times the Wigner probability has rate 2 on each radius.
    # Its normalization is exactly the one in the Hilbert–Schmidt norm.
    for d in (1, 2, 7, 29):
        for degree in range(5):
            inner = 2**d * gamma_integral(degree) * gamma_integral(0)**(d-1)
            verify(inner == int(degree == 0), ("SX1", d, degree))
    # Test signs for finite two-polarization occupation blocks, allowing arbitrary signs.
    for tau, r in product((Q(1, 20), Q(1, 4)), (Q(2, 3), Q(99, 100))):
        for j, k in product(range(7), repeat=2):
            for u, v in product((-1, 1), repeat=2):
                first = 1 if j == 0 else u*(1-tau)
                second = 1 if k == 0 else v*(1-tau)
                pair = first*(-r)**k + second*(-r)**j
                eigenvalue = (2-tau+pair)/(4-tau)
                verify(0 <= eigenvalue <= 1, ("SD8", j, k, eigenvalue))
                if j+k == 0:
                    verify(eigenvalue == 1, "vacuum eigenvalue")


def determinant(matrix):
    """Fraction-free elimination with exact divisions."""
    n = len(matrix)
    if n == 0:
        return 1
    a = [row[:] for row in matrix]
    sign = prev = 1
    for k in range(n-1):
        slot = next((i for i in range(k, n) if a[i][k]), None)
        if slot is None:
            return 0
        if slot != k:
            a[slot], a[k] = a[k], a[slot]
            sign *= -1
        pivot = a[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                a[i][j], rem = divmod(pivot*a[i][j] - a[i][k]*a[k][j], prev)
                verify(rem == 0, "inexact elimination")
        prev = pivot
    return sign * a[-1][-1]


def test_overlap():
    # Compute 4 W from product-to-sum frequencies including n-j negative.
    for n in range(1, 31):
        first = [[int(abs(i-1) == j) - int(i+1 == j)
                  for j in range(1, n+1)] for i in range(1, n+1)]
        second = [[int(abs(i-2) == j) - int(i+2 == j)
                   for j in range(1, n+1)] for i in range(1, n+1)]
        first_det = determinant(first)
        # Multilinearity gives the next coefficient by changing one row.
        linear = sum(determinant(first[:i] + [second[i]] + first[i+1:])
                     for i in range(n))
        if n % 2:
            verify((first_det, linear) == (0, 1), ("odd overlap", n))
        else:
            verify(first_det == 1, ("even overlap", n))


def log_lower(x):
    verify(x > 1, "positive atanh series required")
    z = (x-1)/(x+1)
    return 2*sum(z**(2*i+1)/(2*i+1) for i in range(60))


def test_chebyshev():
    # Rigorous inequalities for the endpoints of the concave functions SE8 and SE9.
    a, y = Q("0.44774"), Q("3.3181")
    v, b = Q("2.447"), Q("2.23334")
    verify(b*b < v*v-1 and 4*b/(3*(v+b)) < Q(2, 3), "SE8 constants")
    for q, bound in [(Q(0), Q("0.00001")), (Q("0.55"), Q("0.03"))]:
        value = -a*(v+1)+(1-q)*log_lower(v+b*(1-4*q/3))
        value += q*(1+log_lower(a*(v+1)*(Q(8, 3)-16*q/9)))
        verify(value > bound, ("SE8", q))
    v = Q("1.6")
    for q in [Q("0.55"), Q("0.9")]:
        value = -a*(v+1)+(1-q)*log_lower(v)+q*(1+log_lower(a*(v+1)/q))
        verify(value > Q("0.009"), ("SE9", q))
    x, upper = 2*y/a-1, Q("27.6073")
    verify(upper > x and (upper-x)**2 > x*x-1, "SE10 inverse cosh")
    verify(sum(y**j/factorial(j) for j in range(30)) > upper, "SE10 exponential")
    verify(y/a < Q("7.411"), "SE2 constant")
    # Check SE7 independently by expanding the Chebyshev recurrence.
    prev, current = [Q(1)], [Q(0), Q(1)]
    for n in range(1, 14):
        for k in range(1, n+1):
            def derivative(v):
                return sum(current[j]*factorial(j)/factorial(j-k)*v**(j-k)
                           for j in range(k, n+1))
            for v in (Q(-1, 3), Q(0), Q(1), Q(3, 2)):
                z_moment = Q(1)
                expected = Q(0)
                for j in range((n-k)//2+1):
                    expected += comb(n-k, 2*j)*v**(n-k-2*j)*(v*v-1)**j*z_moment
                    z_moment *= Q(2*j+1, 2*k+2*j+1)
                verify(expected*derivative(1) == derivative(v), ("SE7", n, k, v))
        following = [Q(0)] + [2*c for c in current]
        for j, c in enumerate(prev):
            following[j] -= c
        prev, current = current, following


def test_reading_scales():
    # Maximize the layer variance times its angular and radial grid entropy (SX3).
    # Half-step grids include the exact maximizer for these integer n and m.
    for n, m in product(range(1, 40), range(100)):
        maximum = max((2*n+j)*(2*m+2*n-j) for j in range(2*n+1))
        twice_h_squared = (2*n+m)**2 if m <= 2*n else 8*n*m
        verify(maximum == twice_h_squared, ("SX3", n, m))
        layer = min(2*n, m)
        low = 2*sqrt(m*layer/2)
        high = sqrt(2)*(n-layer/2)
        verify(isclose((low+high)**2, maximum/2), "matched angular and radial maxima")
    # Variance normalizations of SX6/SF5 and the endpoint doubling.
    for n in (1, 4, 17, 89):
        for x in (0, pi/7, pi/2, pi):
            var = sum(2*cos(j*x)**2/j for j in range(1, n+1))
            alternative = sum((1+cos(2*j*x))/j for j in range(1, n+1))
            verify(isclose(var, alternative, abs_tol=1e-12), ("cosine variance", n, x))
        for j in range(1, n+1):
            verify(abs(sin(pi*j/2)*cos(pi*j/2)) < 1e-12, "midpoint directions")
    # Free energy bound from grid fractional moments vs branching entropy (SF10–13).
    for t in [0.05, 0.2, 0.75, 1, sqrt(2), 2, 5, 9]:
        a = min(1, sqrt(2)/t)
        gamma = (a*t)**2/2
        exponent = (1-a+gamma)/a
        branch = min(t, sqrt(2))
        lower = -branch**2/2 + t*branch
        verify(isclose(exponent, lower, abs_tol=1e-13), ("free energy", t))
    # A finite covariance check for SF16. Direct subinterval integration vs sinc law.
    for n, m in [(31, 4), (101, 5)]:
        x0, width = 1.1, pi/(2*n*m)
        for i, j in product(range(m), repeat=2):
            def mean(i, k):
                a = x0+i*width
                return (cos(k*a)-cos(k*(a+width)))/(k*width)
            direct = sum(k*mean(i, k)*mean(j, k) for k in range(1, n+1))/n**2
            by_sinc = sum(k*(sin(k*width/2)/(k*width/2))**2 *
                          sin(k*(x0+(i+0.5)*width))*sin(k*(x0+(j+0.5)*width))
                          for k in range(1, n+1))/n**2
            verify(isclose(direct, by_sinc, abs_tol=1e-12), ("SF16", n, m, i, j))


if __name__ == "__main__":
    cases = test_radial_inversion()
    test_occupation_weights()
    test_overlap()
    test_chebyshev()
    test_reading_scales()
    print(f"PASS  {cases} simplex inversions, spectral weights, Gram determinants, "
          "Chebyshev bounds and classical reading scales")
