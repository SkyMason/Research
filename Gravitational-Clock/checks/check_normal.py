"""Finite controls for the normality and simultaneous-cutoff notes.

The estimates checked exactly use fractions. Probability samples with sines
are regression checks only. These tests make no assumption on the actual
closed gravitational state or continuity of an infinite-dimensional limit.
"""

from fractions import Fraction as F
from itertools import product
from math import cos, factorial, pi, sin


def check(truth, label):
    if not truth:
        raise RuntimeError(label)


def constants():
    # (T4), (V2). Lower Taylor bounds on exp(3) and exp(2m) suffice.
    def exp_lower(x, n):
        total = term = F(1)
        for k in range(1, n+1):
            term *= F(x, k)
            total += term
        return total
    check(18 < exp_lower(3, 10), "level-three tag")
    m = 81
    fourth = F(256 * m**(2*m), factorial(m)**2) / exp_lower(2*m, 330)
    check(fourth < F(843, 1000)**4, "level-81 tag")
    for a in range(12):
        for k in range(1, 12):
            check(sum(2*(-1)**l for l in range(a+1, a+2*k+1)) == 0,
                  "balanced interval at omitted site")
    check(2+2*(-1)**m == 0, "support at omitted site")
    # (R7), geometric majorants, pi^2 < 10.
    for d in range(1, 25):
        prefix = sum(F(1, 2**(2*((d+1)**2-j*j))) for j in range(1, d+1))
        tail = F(1, 60*2**(4*d))
        check(10*(prefix+tail) < F(4, 2**(4*d)), "uniform decoding constant")
        for j in (2*d-1, 2*d):
            check(F(10, 3*2**(4*j+2)) < 1, "countable sample error")
    # (SC4), enlarged children lie in the flat part of the parent.
    for bit in (0, 1):
        check((2*bit-F(1, 4))/3 > -F(1, 10), "left bump boundary")
        check((2*bit+F(5, 4))/3 < F(11, 10), "right bump boundary")


def masked_exchange():
    # Three two-level-pair events, two on the same head site, then
    # two first-success blocks. Test every omission and every row mask.
    events = ((0, (1, 2)), (1, (1, 2)), (0, (3, 4)))
    blocks = ((2, 3), (4,))
    inputs = list(product(range(5), range(3), *[(0, 1, 81)]*3))
    for kept in product((False, True), repeat=5):
        for use in product((False, True), repeat=3):
            def act(word, direction):
                row = next((i for i, (site, levels) in enumerate(events)
                            if kept[site] and word[site] in levels), None)
                if row is not None and use[row]:
                    for block in blocks:
                        if all(kept[j] and word[j] in (0, 81) for j in block):
                            a = list(word)
                            for j in block:
                                a[j] = 81-a[j]
                            phase = (1j if word[block[0]] == 0 else -1j)
                            return tuple(a), (phase if direction else 1)
                return word, 0

            for word in inputs:
                u, hx = act(word, False)
                v, ky = act(word, True)
                w, hh = act(u, False)
                z, kk = act(v, True)
                check(u == v and w == z == word, "common exchange support")
                check(hx*hh == ky*kk == int(hx != 0), "same projection square")
                check(hx*kk + ky*hh == 0, "anticommutator")
            check(act((1,)*5, False)[1] == 0, "occupied-block failure")


def omitted_tomography():
    # (R12), a normalized entangled vector proportional to (1, i, 2i, 1).
    # Matrix units on a retained site are untouched. Take parity traces
    # on the second site and compare against signed column outer products.
    w = ((1, 1j), (2j, 1))
    norm2 = sum((z*z.conjugate()).real for row in w for z in row)
    check(norm2 == 7, "superposition normalization")
    raw = [[sum(2*(-1)**a*w[i][a]*w[j][a].conjugate() for a in range(2))
            for j in range(2)] for i in range(2)]
    check(raw == [[0, -6j], [6j, 6]], "partial parity trace")
    check(sum((z*z.conjugate()).real for row in raw for z in row)
          <= 4*norm2**2, "partial parity Hilbert-Schmidt bound")
    check(2*(raw[0][0]-raw[1][1]) == -12, "two omissions")


def sample_probabilities():
    # Exact extreme tests for (CT5), (CT7), (T8), and (ST13).
    for i in range(65):
        r = F(i, 64)
        loss = 1-r
        worst = 2*loss - F(3, 2)*loss**2
        check(loss/2 <= worst <= 1-r*r, "CT5 bounds")
        for j in range(65-i):
            a, b, c = r, F(j, 64), F(64-i-j, 64)
            # Three eigenvalues 0, +1, -1 with weights a, b, c.
            defect = 1-(a*a+(b-c)**2)
            var = b+c-(b-c)**2
            check(var <= defect <= 2*var, "ternary variance")
            x, y = b, c
            check(min(r*r+x*x, r*r+y*y) <= 1-worst, "CT5 smaller return")
    for d in range(1, 6):
        for extra in (0, 1, 5, 16):
            rank = (2*d+1)**d+extra
            r = F((2*d+1)**d, rank)
            lower = 2*(1-r)-F(3, 2)*(1-r)**2
            check(rank*(1-2*lower) <= (2*d+1)**d, "rank lower denominator")
    for beta in (F(1), F(1, 3), F(1, 1024)):
        e = beta/1000
        check((1-beta+5*e)**2+16*e < 1-4*e,
              "T8 oscillation margin")
        check((beta-3*e)/2-e-9*e*e >= beta/2-3*e > 5*e+beta/5,
              "smoothed dilation margin")
    for j in range(1, 7):
        freq, nxt = 2**(j*j), 2**((j+1)**2)
        t = 1/nxt
        a = sin(freq*pi*t)/(freq*sin(pi*t))
        check(-1e-14 <= 1-a*a <= (pi*pi/3)*(freq/nxt)**2+1e-14, "CT4")
    # (R9) and (R13), rotations with a nonzero imaginary amplitude.
    for k, p in product((0, 1, 3, 6), (0.0, 0.45, 1.0)):
        a = pi/(2*2**k)
        real = 1-(1-cos(a))*p
        for d in (1, 4, 10):
            vals = [abs(complex(real, p*sin(a)*cos(2*pi*j/2**d + 0.38)))
                    for j in range(2**d)]
            check(-1e-14 <= min(vals)-real <= pi/2**d, "angle grid")


def smoothed_dilation():
    # (ST2) integrated against the vacuum. The same integral before
    # smoothing is an average with variances 1/2 + sigma^2.
    for u in (F(2), F(3), F(5), F(11)):  # u = exp(lambda / 2)
        k = 2*(u*u-1)/(u*u+1)
        c = 2*u/(u*u+1)
        v = 1/u**8  # sigma^2
        den = 1+k*k*v*v
        direct = c*c/den / ((1+k*k*v/(2*den))**2 + k*k/(4*den**2))
        averaged = c*c/(1+k*k*(F(1, 2)+v)**2)
        check(direct == averaged, "Weyl Gaussian integral")
        check(c*c/(1+k*k/4) == 2*u*u/(u**4+1), "vacuum dilation overlap")
        check(c*c/den <= 1, "omitted-site scalar")
    # ST10 on the failure example. A vacancy after the last retained
    # site is identity, not the zero obtained using P0+P81.
    for n in range(1, 8):
        for cutoff in range(9):
            word = (1,)*n+(0,)*(8-n)
            actual = (word[n-1] == 1 and word[n] == 0)
            omitted = (n <= cutoff and not (n+1 <= cutoff and word[n] == 1))
            if cutoff == n:
                check(omitted == actual, "simultaneous vacancy")
            check(omitted == (cutoff >= n), "prefix activation")


if __name__ == "__main__":
    constants()
    masked_exchange()
    omitted_tomography()
    sample_probabilities()
    smoothed_dilation()
    print("PASS  normality, exchanges, parity traces, sampling and simultaneous controls")
