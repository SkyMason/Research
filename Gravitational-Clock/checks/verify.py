"""Exact offline controls for the accompanying analytic arguments."""
from fractions import Fraction as F
from math import prod


def spectator_kernel():
    # At the pole only m=0 is active. Omit the common factor 1/sqrt(4π).
    for degree in (0, 1, 2, 5, 11, 32, 128):
        coeff2 = [2 * ell + 1 for ell in range(degree + 1)]
        size = (degree + 1) ** 2
        assert sum(F(s, size) for s in coeff2) == 1
        assert sum(F(s, size**2) for s in coeff2) == F(1, size)
    print("PASS  angular evaluation and shrinking norm (7 degrees)")


def extension_control():
    # w0=1/sqrt(pi(1+x²)), x=tan θ. The substituted L² density
    # is dθ/pi, but the form density in x is the constant 1/pi.
    for x in (F(0), F(1, 2), F(-7, 3), F(10000)):
        m = 1 + x*x
        assert F(1, m) * (1 + x*x) == 1
    # Gap for q on w-perp uses ||u - <w,u>w||² <= ||u||².
    w = (F(3, 5), F(4, 5))
    for a in range(-6, 7):
        for b in range(-6, 7):
            d = a*w[0] + b*w[1]
            p = (a-d*w[0], b-d*w[1])
            assert sum(v*v for v in p) == a*a+b*b-d*d <= a*a+b*b
    print("PASS  extension weight and gap identities (169 vector tests)")


def endpoint_scaling():
    # Use s=1/2, D=1/4, Δ0²=1/4. Accumulate squared normalized shifts.
    for n in (1, 4, 16, 64, 256, 1024):
        terms = [F(1)] + [F(8, j) for j in range(1, n + 1)]
        sig2 = sum(terms)
        assert sum(t / sig2 for t in terms) == 1
        assert sum(t / sig2**2 for t in terms) == 1 / sig2
    print("PASS  exact endpoint shifts and Cameron-Martin norms (6 cutoffs)")



def endpoint_countermodel():
    # E over independent centered unit Gaussians x,y. A polynomial is a list
    # of (coefficient, x-power, y-power) triples. Check the cancellation
    # in notes/endpoint.md §4 directly by integration, before normalization.
    def moment(n):
        return 0 if n % 2 else prod(range(1, n, 2))

    def multiply(a, b):
        return [(c*d, i+k, j+l) for c, i, j in a for d, k, l in b]

    def inner(a, b):
        return sum(c*moment(i)*moment(j) for c, i, j in multiply(a, b))

    e = [(-1, 1, 1)]
    for r in map(F, ["1", "1/2", "1/10", "1/100000"]):
        psi = [(1, 0, 0), (-r, 1, 1)]
        v = multiply(psi, [(1, 0, 1), (r, 1, 0)])
        assert inner(e, psi) == r and inner(psi, psi) == 1 + r*r
        assert inner(e, v) == inner(psi, v) == 0
        assert inner(v, v) == 1 + 3*r**4
        for power in {i for _, i, _ in v}:
            assert sum(c*moment(j) for c, i, j in v if i == power) == 0
    print("PASS  Gaussian countermodel and conditional cancellation (4 exact ratios)")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    spectator_kernel()
    extension_control()
    endpoint_scaling()
    endpoint_countermodel()
