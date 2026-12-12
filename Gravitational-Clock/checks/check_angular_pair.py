"""Finite controls for the angular pair, copies and gap.

Integer and rational arithmetic covers interval geometry, algebraic moments,
and the roundoff-sensitive constants in the numerical range estimates.
Complex floating point checks compare two evaluations of individual pulses.
No finite test is used to infer convergence of the nonlinear clock.
"""
from __future__ import annotations

import cmath
from fractions import Fraction as F
import itertools
import math


def require(predicate: bool, message: str) -> None:
    if not predicate:
        raise ArithmeticError(message)


def close(x: complex, y: complex) -> None:
    require(abs(x-y) < 4e-12, f"roundoff discrepancy {x} vs {y}")


R = F(1, 5)


def band(n: int, i: int, l: int, k: int) -> tuple[F, F, F, F]:
    s = k+F(l, 3)
    a = (8*n-1)*k+1+2*(3*i+l)+F(1, 2)
    t = 8*n*k+6*i+F(3, 2)+F(7*l, 3)
    require(s+a == t, "output center")
    return s, a, t, s+a/2


def geometry() -> None:
    total = crosses = 0
    for n in (2, 3):
        # Periodic output gaps and fixed-channel midpoint distances.
        b = [band(n, i, l, 0) for i in range(n) for l in range(3)]
        centers = sorted(t for _, _, t, _ in b)
        gaps = [v-u for u, v in zip(centers, centers[1:]+[centers[0]+8*n])]
        require(min(gaps) == F(4, 3) > 2*R, "output separation")
        require(all(a % 1 == F(1, 2) > 2*R for _, a, _, _ in b), "input/output")
        for i, l, k in itertools.product(range(n), range(3), range(-10, 11)):
            s, a, t, m = band(n, i, l, k)
            require(abs(m) >= F(3, 4) and abs(m)-R > F(1, 2), "midpoint strip")
            for p in (s-R, s, s+R):
                require(abs(p+a)-abs(p) >= F(11, 10), "strict outward shift")
            total += 1
            # (T11), with only the first output color used when n=2.
            if n == 2 and i != 0:
                continue
            for j, l2, k2 in itertools.product(
                    range(n if n == 3 else 1), range(3), range(k-1, k+2)):
                s2, a2, t2, _ = band(n, j, l2, k2)
                if abs(s-s2) > 2*R:
                    continue
                require(abs((t+t2)/2)-R > F(1, 2), "product midpoint strip")
                require(abs(a-a2) <= 40, "bounded product frequency")
                crosses += 1
    print(f"PASS  {total} rational intervals and {crosses} product midpoints")


def weights(p: float) -> list[tuple[int, int, float]]:
    # Evaluate the periodization in (B3) without wrapping the outgoing bands.
    rows = []
    for j in range(math.floor(3*p)-1, math.ceil(3*p)+2):
        x = p-j/3
        if abs(x) < .2:
            h = math.exp(-1/(.04-x*x))
            k, l = divmod(j, 3)
            rows.append((k, l, h))
    scale = math.hypot(*(h for _, _, h in rows))
    return [(k, l, h/scale) for k, l, h in rows]


def copies() -> None:
    count = 0
    for p in (j/60 for j in range(-255, 256)):
        rows = weights(p)
        close(sum(g*g for _, _, g in rows), 1)
        for k, l, g in rows:
            u = math.asin(g/2)
            # Exponentials of u*sigma_x and u*sigma_y on a complex packet.
            x = complex((k+2)/4, 1/4)
            y = complex((l-1)/3, -1/5)

            def mix(z: float) -> tuple[complex, complex, complex, complex]:
                c, s = math.cos(z), math.sin(z)
                return c*x+1j*s*y, c*y+1j*s*x, c*x-s*y, c*y+s*x

            d = [a-b for a, b in zip(mix(u), mix(-u))]
            close(d[0]/(2j)+d[2]/2, 0)
            close(d[1]/(2j)+d[3]/2, g*x)
            count += 1
    print(f"PASS  pulse reconstruction on {count} two-component inputs")


def return_walks(length: int) -> int:
    # Freely reduce letters. Positive and negative letters are inverses.
    f = {(): 1}
    for _ in range(length):
        out = {}
        for word, mass in f.items():
            for i in (1, 2, -1, -2):
                v = word[:-1] if word and word[-1] == -i else word+(i,)
                out[v] = out.get(v, 0)+mass
        f = out
    return f.get((), 0)


def free_bound() -> None:
    # Independent radial recurrence on the rooted degree-four tree.
    row = {0: 1}
    for n in range(11):
        require(row.get(0, 0) == return_walks(n), "tree moments")
        nxt = {}
        for k, v in row.items():
            if k:
                nxt[k-1] = nxt.get(k-1, 0)+v
            nxt[k+1] = nxt.get(k+1, 0)+(3 if k else 4)*v
        row = nxt
    # The one-letter chain has the central binomial differences as moments.
    row = {0: 1}
    for n in range(41):
        m = n//2
        expected = 0 if n % 2 else math.comb(2*m, m)//(m+1)
        require(row.get(0, 0) == expected, "semicircle moments")
        nxt = {}
        for k, v in row.items():
            for l in (k-1, k+1):
                if l >= 0:
                    nxt[l] = nxt.get(l, 0)+v
        row = nxt
    # Machin formula, alternating lower and upper bounds for arctan.
    def atan(q: int, m: int) -> F:
        return sum((F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(m)), F(0))

    pi_lo = 16*atan(5, 6)-4*atan(239, 3)
    root_hi = F(1732051, 10**6)
    require(root_hi**2 > 3, "sqrt(3) enclosure")
    kappa_lo = (pi_lo/4)**2*(4-2*root_hi)
    require(kappa_lo/4 > F(825, 10000), "uniform leakage bound")
    print("PASS  11 tree moments, 41 chain moments, exact leakage lower bound")


def comparisons() -> None:
    # (T6), followed by the margins of (T15)-(T21), all rounded outwards.
    delta = F(1, 144)
    require((1-delta)**2 > 128*delta, "three-pulse gap")
    delta = F(1, 10**16)
    a = F(14143, 10**12)
    b = F(843, 10**6)
    eps = F(1, 10**8)
    require(a*a >= 2*delta and b*b >= 50*a, "upper square roots")
    require(F(2, 3)*(a+delta) < eps, "rounding")
    r, eta = F(1, 100), F(1, 5000)
    require(50*a+b/5+eps < eta, "diagonal errors")
    require(((1-2*r)/2-F(1, 5))/4-F(1, 48) >= F(1, 20), "sine error")
    require((1-eps)/20-eps-F(2, 10000)-delta > F(1, 25), "state cutoff")
    require(2*(r-eta)/25 > 2*eta, "incompatible traces")
    # Case split and variance bounds in (AC2).
    require(F(4, 10)/9-F(1, 10000) > F(1, 25), "momentum escape")
    require(F(4, 10)/2-F(3, 10000) > F(1, 25), "position escape")
    print("PASS  scalar comparison, rounding and escape margins")


def product(a: tuple, b: tuple) -> tuple:
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))
                 for i in range(2) for j in range(2))


def adjoint(a: tuple) -> tuple:
    return tuple(a[k].conjugate() for k in (0, 2, 1, 3))


def commutator() -> None:
    # Correct each two-band overlap fiber by the second commutator in (H7).
    # For H in SU(2) near I, exp(-log(H)/2)=(I+H*)/sqrt(2+tr(H)).
    alpha = 2*math.pi*math.sqrt(2)/32
    j0 = (0, 1, -1, 0)
    for n in range(301):
        x = math.cos(math.pi*n/600)
        y = math.sin(math.pi*n/600)
        w = cmath.exp(1j*alpha)-1
        u = (1+w*x*x, w*x*y, w*x*y, 1+w*y*y)
        l = (cmath.exp(.5j*alpha*x*x), 0, 0, cmath.exp(.5j*alpha*y*y))
        h = product(l, product(adjoint(u), l))
        z = math.sqrt(2+(h[0]+h[3]).real)
        r = tuple((e+t)/z for e, t in zip((1, 0, 0, 1), adjoint(h)))
        a, b = (product(l, product(t, adjoint(l))) for t in (j0, r))
        c = product(product(a, b), product(adjoint(a), adjoint(b)))
        for f, g in zip(product(c, u), product(l, l)):
            close(f, g)
    # The bilateral translations in (H6) are tested without cyclic wrapping.
    for n in range(-64, 65):
        for s in (-1, 1):
            z = cmath.exp(1j*s*alpha*n)
            z1 = cmath.exp(1j*s*alpha*(n+s))
            close(z1*z.conjugate(), cmath.exp(1j*alpha))
    for j in map(F, ("1/2", "3/2", "5/2", "7/2")):
        require(any(abs((j-r+2) % 4-2) >= F(3, 2) and
                    abs(((r+j)/2+2) % 4-2) >= 1 for r in (1, 3)), "transfer")
    print("PASS  301 overlap fibers, 258 bilateral shifts, four chart transfers")


if __name__ == "__main__":
    geometry()
    copies()
    free_bound()
    comparisons()
    commutator()
