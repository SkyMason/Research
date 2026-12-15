"""CMB ratio on page 16 of Zenodo 24616012, from the first ten zeta zeros.

Standard library only. Ordinates are zeros of zeta(1/2+it), located with the
Euler-Maclaurin formula. Fixsen, ApJ 707, 916 (2009).
"""

import cmath
from itertools import product
from math import factorial, log, pi

from fractions import Fraction as Q


def bernoulli(n):
    A = [Q(0) for _ in range(n + 1)]
    B = [Q(0) for _ in range(n + 1)]
    for m in range(n + 1):
        A[m] = Q(1, m + 1)
        for j in range(m, 0, -1):
            A[j - 1] = j * (A[j - 1] - A[j])
        B[m] = A[0]
    return [float(b) for b in B]


BERNOULLI = bernoulli(16)


def zeta(s, terms=40, order=7):
    """Euler-Maclaurin value of zeta(s) for Re(s) > 0, s != 1."""
    acc = 0j
    for n in range(1, terms):
        acc += n ** (-s)
    acc += terms ** (1 - s) / (s - 1) + 0.5 * terms ** (-s)
    for k in range(1, order + 1):
        m = 2 * k
        poch = 1 + 0j
        for j in range(m - 1):
            poch *= s + j
        acc += (BERNOULLI[m] / factorial(m)) * poch * terms ** (-s - m + 1)
    return acc


def log_gamma_complex(z):
    acc = (z - 0.5) * cmath.log(z) - z + 0.5 * cmath.log(2 * pi)
    for k in range(1, 8):
        m = 2 * k
        acc += (BERNOULLI[m] / (m * (m - 1))) * z ** (1 - m)
    return acc


def hardy_z(t):
    phase = cmath.exp(1j * (log_gamma_complex(0.25 + 0.5j * t).imag - 0.5 * t * log(pi)))
    return (phase * zeta(0.5 + 1j * t)).real


def first_zeros(count=10):
    found = []
    step = 0.2
    left, left_z = 10.0, hardy_z(10.0)
    t = left + step
    while len(found) < count and t < 80:
        right_z = hardy_z(t)
        if left_z * right_z < 0:
            a, b, za = left, t, left_z
            for _ in range(70):
                mid = 0.5 * (a + b)
                zm = hardy_z(mid)
                if za * zm <= 0:
                    b = mid
                else:
                    a, za = mid, zm
            found.append(0.5 * (a + b))
        left, left_z = t, right_z
        t += step
    if len(found) != count:
        raise ArithmeticError(f"found {len(found)} zeros, expected {count}")
    return found


def main():
    zeros = first_zeros(10)
    for index, ordinate in enumerate(zeros, start=1):
        gap = abs(zeta(0.5 + 1j * ordinate))
        if gap > 1e-8:
            raise ArithmeticError(f"zero {index} is not on the critical line")
    g1, g2, g3 = zeros[0], zeros[1], zeros[2]
    ratio = (g3 - g1) / (g3 - g2)
    print(f"first three ordinates: {g1:.12f} {g2:.12f} {g3:.12f}")
    print(f"T_CMB/K := (g3-g1)/(g3-g2) = {ratio:.12f}")
    h, s8 = g1 / g2, g2 / g3
    identity = (1 - h * s8) / (1 - s8)
    print(f"(1 - h S8)/(1 - S8) = {identity:.12f}")
    print(f"h = g1/g2 = {h:.8f}; S8 = g2/g3 = {s8:.8f}")

    combined, combined_sigma = 2.72548, 0.00057
    firas, firas_sigma = 2.7260, 0.0013
    for label, center, sigma in (
        ("Fixsen 2009 combined", combined, combined_sigma),
        ("FIRAS recalibration, Fixsen 2009", firas, firas_sigma),
    ):
        difference = ratio - center
        print(
            f"{label}: {center} +/- {sigma} K; "
            f"difference {difference:+.6f} K = {difference / sigma:+.2f} sigma"
        )

    # k and e are exact in the 2019 SI.
    k_over_e = 1.380649e-23 / 1.602176634e-19
    print(
        f"{combined} K = {combined * 1.8:.5f} degrees Rankine "
        f"= {combined * k_over_e * 1e6:.4f} micro-eV"
    )

    candidates = []
    for a, b, c, d in product(range(10), repeat=4):
        if c == d:
            continue
        value = (zeros[a] - zeros[b]) / (zeros[c] - zeros[d])
        if value > 0:
            candidates.append(((a + 1, b + 1, c + 1, d + 1), value))

    def canonical(key):
        a, b, c, d = key
        return min(key, (b, a, d, c))

    unique = {canonical(key) for key, _ in candidates}
    paper_distance = abs(ratio - combined)
    near = [(key, value) for key, value in candidates if abs(value - combined) <= paper_distance]
    near_ratios = {canonical(key) for key, _ in near}
    two_sigma = [
        key for key, value in candidates
        if abs(value - combined) <= 2 * combined_sigma
    ]
    paper_key = (3, 1, 3, 2)
    if abs(ratio - identity) >= 1e-12:
        raise ArithmeticError("the page 16 identity does not match the ratio")
    if abs(ratio - 2.726655515) >= 1e-9:
        raise ArithmeticError(ratio)
    if len(candidates) != 4050 or len(unique) != 2025 or len(two_sigma) != 0:
        raise ArithmeticError((len(candidates), len(unique), len(two_sigma)))
    if paper_key not in {key for key, _ in near}:
        raise ArithmeticError("the paper ratio is missing from the search")
    if len(near_ratios) != 1:
        raise ArithmeticError("another gap ratio is as close as the paper ratio")
    print(
        f"positive ordered tuples: {len(candidates)}; "
        f"algebraic ratios after (a,b,c,d) ~ (b,a,d,c): {len(unique)}"
    )
    print(f"within 2 sigma of {combined} K: {len(two_sigma)}")
    print(
        f"within the paper distance {paper_distance:.6f} K: "
        f"{len(near)} ordered tuples, {len(near_ratios)} algebraic ratio"
    )
    for key, value in near:
        print(f"  {key} {value:.10f}")
    print("CMB ratio check passed.")


if __name__ == "__main__":
    main()
