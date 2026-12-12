"""Finite arithmetic for the tilt, the column argument and the raw moment example.

Run with Python 3.10+. These checks do not assume a cutoff realizes the source
algebra, test an infinite-dimensional domain or certify passage to a limit.
"""

from fractions import Fraction as Q
from math import comb, exp, isclose, pi, prod, sinh


def require(condition, label):
    if not condition:
        raise SystemExit("Failure in " + label)


def shear():
    # (D9)-(D10), acting on position columns.
    for lam in (Q(-3, 7), Q(2), Q(1, 13)):
        for a in (Q(-2), Q(5, 7)):
            for q, h in ((Q(1), Q(4)), (Q(-1, 3), Q(-2, 3))):
                def change(x, y, k):
                    return x, y + k * x

                first, second = change(q, h, -lam)
                require(change(first+a, second, lam) == (q+a, h+lam*a),
                        "sign of the dipole translation")


def localization():
    # L^2 norms for a diffuse uniform law, by direct polynomial integration.
    for r in (Q(0), Q(1, 7), Q(1, 2), Q(6, 7), Q(1)):
        prev = 2
        for n in (0, 1, 2, 5, 12, 20, 50, 100):
            value = sum((-1)**k * comb(2*n, k) * ((1-r)**(2*k+1) + r**(2*k+1))
                        / (2*k+1) for k in range(2*n+1))
            require(0 < value < prev, "decreasing localization integral")
            if r in (0, 1):
                expect = prod(Q(2*k, 2*k+1) for k in range(1, 2*n+1))
                require(value == expect, "endpoint integration recurrence")
            prev = value
        require(value < Q(13, 100), "size of localization integral")


# Real two-by-two matrices in row-major order, all entries rational.
def add(*args):
    return tuple(map(sum, zip(*args)))


def mul(a, b):
    x, y, z, w = a
    X, Y, Z, W = b
    return x*X+y*Z, x*Y+y*W, z*X+w*Z, z*Y+w*W


def scale(k, a):
    return tuple(k*v for v in a)


def det(a):
    return a[0]*a[3] - a[1]*a[2]


def trace(a):
    return a[0]+a[3]


def column():
    ident = (Q(1), Q(0), Q(0), Q(1))
    e = (Q(1, 3), 0, 0, 0)
    f = (Q(1, 6),)*4
    effects = (e, f, add(ident, scale(-1, e), scale(-1, f)))
    for a in effects:
        require(a[1] == a[2] and det(a) >= 0 and trace(a) > 0, "positive effect")
    require(mul(e, f) != mul(f, e), "noncommutation")
    for weights in ((Q(1, 2), 1, 2), (Q(2, 3), Q(8, 9), Q(3, 2))):
        def moment(k):
            return add(*(scale(t**k, a) for t, a in zip(weights, effects)))
        require(moment(0) == ident, "normalization")
        z, z2 = moment(1), moment(2)
        parts = []
        for t, a in zip(weights, effects):
            delta = add(scale(t, ident), scale(-1, z))
            parts.append(mul(mul(delta, a), delta))
        d = add(z2, scale(-1, mul(z, z)))
        require(d == add(*parts) and det(d) >= 0 and trace(d) > 0, "column defect")
        x, y, v, w = z
        inv = scale(1/det(z), (w, -y, -v, x))
        require(mul(inv, z) == ident, "inverse")
        require(trace(mul(inv, z2)) > trace(z), "trace obstruction")


def raw_moments():
    # Discrete version of (M4)-(M5) using Laurent interpolation at 2J+1 nodes
    # in each cap. No assertion of diffuseness for this finite sample.
    d = Q(3, 2)
    for jmax in (2, 3, 5):
        nodes = tuple(Q(2)**(i*s) for s in (1, -1) for i in range(1, 2*jmax+2))
        powers = range(-jmax, jmax+1)

        def moment(j):
            return sum(t**j for t in nodes)

        for sign in (1, -1):
            cap = tuple(t for t in nodes if t**sign > d)
            require(len(cap) == 2*jmax+1, "nodes in cap")
            correction = {}
            for t in cap:
                correction[t] = t**jmax * sum(
                    x**(-jmax)*prod((x-u)/(t-u) for u in cap if u != t)
                    for x in nodes)
            eps = 1/(2*max(abs(x) for x in correction.values()))
            for j in powers:
                require(sum(t**j * v for t, v in correction.items()) == moment(j),
                        "Laurent interpolation")
            for k in (sign*n for n in range(13)):
                a = {t: t**k + eps*d**abs(k)*(1-correction.get(t, 0)) for t in nodes}
                require(all(x >= t**k/2 + eps*d**abs(k) for t, x in a.items()),
                        "raw lower bound")
                for j in powers:
                    require(sum(t**j * v for t, v in a.items()) == moment(k+j),
                            "translated raw moment")
                require(moment(k+1)**2 < moment(k+2)*moment(k), "strict ratio increase")


def angular_bounds():
    # (D13)-(D14) for w_n proportional to exp(n c y_3) and d_0/ell=0.4.
    for c in (0.2, -0.75, 1.25):
        def moment(n):
            return sinh(n*c)/(n*c) if n else 1.0

        def z(n):
            return moment(n+1)/moment(n)

        kappa = c**2 * exp(-3*abs(c)) / pi**2
        lower = 0.4
        defects, hits = [], 0
        for n in range(-80, 81):
            b = moment(0.5*n)/moment(n)**0.5
            hits += b >= lower
            diff = z(n+1)-z(n)
            require(diff >= kappa*b**4, "strict quantitative tilt")
            defects.append(diff)
        require(isclose(sum(defects), z(81)-z(-80), abs_tol=1e-13), "orbit telescoping")
        require(hits*lower**4*kappa <= sum(defects) <= 2*sinh(abs(c)), "orbit count")


if __name__ == "__main__":
    shear()
    localization()
    column()
    raw_moments()
    angular_bounds()
    print("PASS  Shear, localization, noncommuting column, Laurent corrections and dipole bounds")
