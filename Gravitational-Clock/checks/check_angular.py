"""Exact finite controls for the angular limits and the one-angle variational test.

These are independent checks of identities in the proofs. They do not compute
a spectral limit for the nonlinear fields.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial as fac


def check(test, where):
    if not test:
        raise ArithmeticError(where)


def angular_frame():
    # Legendre generating series at x=cos(theta), with r^k coefficient
    # sum_{a+b=k} w_a w_b exp(i(a-b)theta).
    w = [Q(comb(2*k, k), 4**k) for k in range(129)]
    for k in range(129):
        coeff = [w[a]*w[k-a] for a in range(k+1)]
        check(sum(coeff) == 1, "Fourier weights")
        second = sum(c*(2*a-k)**2 for a, c in enumerate(coeff))
        check(second == Q(k*(k+1), 2), "Legendre second moment")

    # The same p-subsets estimate works from n=1 through high occupation.
    for n, m in product(range(1, 129), range(50)):
        p = max(1, n//(m+1))
        ratio = Q(comb(n+m, p), comb(n, p))
        check(ratio/p <= Q(6*(m+1), n), "frame to number bound")
        check(Q(n, max(1, n-m)) <= m+1, "complement number bound")

    # The two controls at the critical cap in angular_average.md, section 4.
    for l in range(1, 18):
        M = (l+1)**2
        lower = 1/(3-1/(4-Q(1, M)))
        check(lower >= Q(4, 11) > Q(1, 3), "vacuum resolvent gap")
        for k in range(1, M+1):
            mass = Q(M, k)*(1-Q(M-1, M)**k)
            check(Q(63, 100) < mass <= 1, "growing occupation gap")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def subtract(a, b):
    return tuple(x-y for x, y in zip(a, b, strict=True))


def project(x, v):
    return tuple(dot(x, v)*Q(z, dot(v, v)) for z in v)


def angular_words():
    # Check (G3) and angular_rate (8) in an exact polynomial evaluation
    # space. The corner projections and the active projections mix.
    # On Fock space use Gamma(I-p_y): the active vacuum projection.
    # A tuple acts by the ordered product J on each particle. Test
    # between one and two particles, retaining both bosonic contractions.
    points = (-2, -1, 0, 1, 2)
    corner = (1, 3)
    xout = (2, -1)
    b = (1, -1, 0, 1, 2)
    left = (1, 2, 0, -1, 0)
    right = (0, 1, 1, 0, 1)
    masks = [tuple(int(m == j)+int(m == j+1) for m in range(5))
             for j in range(4)]
    totals = [Q(0)]*4
    reverse = [Q(0)]*4
    for ys in product(points, repeat=3):
        x = xr = corner
        for y, yr in zip(ys, reversed(ys)):
            x = project(x, (1, y))
            xr = project(xr, (1, yr))

        def transform(v):
            for s in ys:
                v = subtract(v, project(v, tuple(s**a for a in range(5))))
            return v

        jb = transform(b)
        # Elementary symmetric polynomials in y1, y2, y3.
        i, j, k = ys
        coef = (1, i+j+k, i*j+i*k+j*k, i*j*k)
        terms = []
        for a, c in enumerate(coef):
            f = masks[3-a]  # f(x)=(1+x)x^(3-a)
            err = subtract(transform(f), f)
            d = dot(left, err)*dot(right, jb)+dot(right, err)*dot(left, jb)
            terms.append((-1)**a*c*d)
            totals[a] += terms[-1]*dot(xout, x)
            reverse[a] += terms[-1]*dot(xout, xr)
        check(sum(terms) == 0, "tuple spectator")
    check(sum(totals) == sum(reverse) == 0, "expanded masks")
    check(all(totals) and totals != reverse, "nontrivial ordered control")


def gram_weight():
    # In radial variables a degree-n monomial of the coherent kernel,
    # normalized to have Gaussian norm 1, must get precisely weight 1/n.
    for d, n in product(range(1, 18), range(1, 25)):
        value = sum(comb(d-1, j)*fac(j)*fac(n+d-j-2) for j in range(d))
        check(Q(value, fac(n+d-1)) == Q(1, n), "integrated Gram weight")

    # Weak Wigner generating function (17), one real oscillator in
    # standardized coordinates. Multiplication by (q+i p)/2 lowers n.
    # E[(q+i p)^k(q-i p)^j] = 1_{j=k} 2^k k!.
    for n, b in product(range(10), repeat=2):
        for power in range(4):
            val = Q(0)
            for s in range(min(b, n)+1):
                a = b-s+power
                if n-s == a:
                    val += Q((-1)**s*comb(b, s)*2**a*fac(a),
                             2**power*fac(n-s))
            check(val == (1 if n == b+power else 0), "Wigner lowering")


def variational():
    # q = |c0 + sum a_n c_n|^2, a_n real. Evaluate the Schur minimum
    # directly on its explicit minimizer, then check both sides of (11).
    coeff = [Q((-1)**n, n+1) for n in range(1, 22)]
    norm = 1+sum(v*v for v in coeff)
    for J in (1, 4, 25, 256):
        values = []
        for k in range(len(coeff)+1):
            weights = [Q(1, J*n) for n in range(1, k+1)]
            a = coeff[:k]
            minimum = 1/(1+dot([x*x for x in a], weights))
            minimizer = [-x*w*minimum for x, w in zip(a, weights)]
            val = (1+dot(a, minimizer))**2
            val += sum(c*c/w for c, w in zip(minimizer, weights))
            check(val == minimum, "weak row minimum")
            values.append(val)
        for k, v in enumerate(values):
            check(v/(1+norm/(J*(k+1))) <= values[-1] <= v, "Schur tail")


if __name__ == "__main__":
    angular_frame()
    angular_words()
    gram_weight()
    variational()
    print("PASS  angular weights, noncommuting products, Gram integral and variational bounds")
