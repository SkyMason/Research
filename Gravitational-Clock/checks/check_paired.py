"""Finite controls for the paired reading, radial determinants and angular measure.

Only standard-library arithmetic. Rational checks compare independent formulas
for the same probability. They do not test the physical closed gluing rule.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb, factorial as fac


def square(poly: list[Q]) -> list[Q]:
    out = [Q(0)] * (2 * len(poly) - 1)
    for i, a in enumerate(poly):
        for j, b in enumerate(poly):
            out[i+j] += a*b
    return out


def laguerre(k: int, alpha: int) -> list[Q]:
    return [Q((-1)**j * comb(k+alpha, k-j), fac(j)) for j in range(k+1)]


def gamma_integral(poly: list[Q], power: int, rate: Q) -> Q:
    return sum((v*fac(power+i)/rate**(1+power+i)
                for i, v in enumerate(poly)), Q(0))


def laplace_radial(d: int, k: int, rate: Q) -> Q:
    # X = 2S has density e^{-X} X^{d-1} L_k^d(X)^2 / ((d-1)! s_k).
    return gamma_integral(square(laguerre(k, d)), d-1, 1+rate) / (
        fac(d-1)*comb(k+d, d))


def displaced_transition(n: int, m: int, a: Q) -> Q:
    # Average the squared one-oscillator displacement element. The Poisson
    # parameter |z|^2 has exponential density of rate 2a.
    i, j = sorted((n, m))
    poly = square(laguerre(i, j-i))
    return Q(fac(i), fac(j))*2*a*gamma_integral(poly, j-i, 1+2*a)


def laplace_displaced(d: int, k: int, a: Q) -> Q:
    # Convolve on the input and output occupation numbers separately.
    trans = {(n, m): displaced_transition(n, m, a)
             for n in range(k+1) for m in range(k+1)}
    partial = {(0, 0): Q(1)}
    for _ in range(d):
        updated = defaultdict(Q)
        for (i, j), p in partial.items():
            for (n, m), t in trans.items():
                if i+n <= k and j+m <= k:
                    updated[i+n, j+m] += p*t
        partial = dict(updated)
    return sum(partial.values(), Q(0))/comb(k+d, d)


def check_radial() -> None:
    pairs = shell_checks = 0
    for d in (1, 2, 3, 5, 9):
        for k in range(7):
            assert laplace_radial(d, k, Q(0)) == 1
            for a in (Q(1, 7), Q(1), Q(5, 2), Q(19)):
                val = laplace_radial(d, k, 1/(2*a))
                assert val == laplace_displaced(d, k, a)
                assert 0 < val < 1
                pairs += 1
                for h in range(1, k+1):
                    shell = 1-Q(comb(k-h+d, d), comb(k+d, d))
                    variance = d*(d+1)/(4*a*a)+(2*k+d)/(2*a)
                    assert shell <= Q(d*h, k+1)
                    assert 1-val <= shell+variance/(h*h)
                    shell_checks += 1
    # Catch a factor-two change in the joint quadratures directly.
    for d in (1, 2, 5, 20):
        assert laplace_radial(d, 0, Q(1, 4)) == Q(4, 5)**d
    print(f"PASS  paired measurement, {pairs} exact radial/transition matches,"
          f" {shell_checks} shell inequalities")


def legendre(j: int) -> list[Q]:
    # Coefficients of P_j(1-2t) in ascending powers of t.
    return [Q((-1)**h * comb(j, h) * comb(j+h, h)) for h in range(j+1)]


def product_integral(first: list[Q], second: list[Q]) -> Q:
    return sum((a*b/(i+j+1) for i, a in enumerate(first)
                for j, b in enumerate(second)), Q(0))


def check_angular() -> None:
    for degree in range(13):
        m = (1+degree)**2
        kernel = [Q(0)]*(1+degree)
        for j in range(degree+1):
            for i, c in enumerate(legendre(j)):
                kernel[i] += (2*j+1)*c
        weights = square(kernel)
        spectrum = [product_integral(weights, legendre(j))/m
                    for j in range(2*degree+1)]
        assert spectrum[0] == 1
        assert sum((2*j+1)*v for j, v in enumerate(spectrum)) == m
        for j, v in enumerate(spectrum[1:degree+1], 1):
            assert 0 < v < 1
            assert 1-v >= Q(j*j, 100*m)
        if degree:
            # Direct l=1 computation from the three-term recurrence.
            assert spectrum[1] == Q(degree, degree+1)
    print("PASS  exact angular kernel eigenvalues through L = 12")


def determinant(mat: list[list[Q]]) -> Q:
    a = [row[:] for row in mat]
    value = Q(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return Q(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            value = -value
        value *= a[j][j]
        for i in range(j+1, len(a)):
            ratio = a[i][j]/a[j][j]
            a[i] = [x-ratio*y for x, y in zip(a[i], a[j])]
    return value


def check_sampling() -> None:
    # A discrete orthonormal frame with uniform projection diagonal, from
    # the Walsh characters. Verify the DPP normalization, marginals and
    # inverse determinant estimate on all unordered subsets.
    points = 8
    for dim in range(1, 8):
        total = Q(0)
        mass = [Q(0)]*points
        reciprocal = Q(0)
        for selected in combinations(range(points), dim):
            mat = [[Q((-1)**((i & j).bit_count())) for j in range(1, dim+1)]
                   for i in selected]
            det = determinant(mat)
            prob = det**2/points**dim
            total += prob
            for i in selected:
                mass[i] += prob
            if det:
                reciprocal += prob/abs(det)
        assert total == 1 and all(p == Q(dim, points) for p in mass)
        assert reciprocal**2*fac(dim) <= 1
    print("PASS  discrete determinant sampling and reciprocal estimate")


def check_blocks() -> None:
    copies = 0
    for size in range(1, 20):
        for block in range(1, size+1):
            for weights in combinations_with_replacement((1, 2, 3, 5), size):
                # Increasing order is equivalent after reversing the list.
                row = tuple(reversed(weights))
                norm2 = sum(t*t for t in row)
                flat = [row[j-j % block+block-1] if j < size//block*block else 0
                        for j in range(size)]
                err = sum((t-u)**2 for t, u in zip(row, flat))
                assert err <= (25+16)*block
                assert Q(err, norm2) <= Q(50*block, size)
                # PF2 for sqrt(c)=1/5.
                assert Q(sum(row)**2, size*norm2) >= Q(5, 9)
                copies += 1
    print(f"PASS  {copies} ordered Schmidt approximations and common-unitary bounds")


def check_pulses() -> None:
    # For a dyadic density 4a/t on each interval [2^{-j-1},2^{-j}],
    # the exact unweighted energy increases by 4a log 2. Geometric
    # quadratures realize WE2's summability after a square-root weight.
    # Work in blocks of two octaves so all energy ratios are rational.
    for count in (1, 5, 25, 100):
        weighted = sum((Q(1, 2)**j for j in range(count)), Q(0))
        assert weighted == 2*(1-Q(1, 2)**count)
    # Each positive-energy pulse can be delayed until a later block.
    # Exhaustively check a finite monotone-envelope maximization.
    for vec in ((1, 3, 0, 0), (5, 1, 2, 3), (0, 0, 1, 10)):
        optimum = max(sum(v*p for v, p in zip(vec, data))
                      for data in all_allocations(len(vec)))
        assert optimum == sum(max(vec[i:]) for i in range(len(vec)))
    print("PASS  weighted pulse series and nonmonotone envelope controls")


def all_allocations(steps: int, balance: int = 0):
    if not steps:
        yield ()
    else:
        for k in range(balance+2):
            for tail in all_allocations(steps-1, balance+1-k):
                yield (k,)+tail


if __name__ == "__main__":
    check_radial()
    check_angular()
    check_sampling()
    check_blocks()
    check_pulses()
