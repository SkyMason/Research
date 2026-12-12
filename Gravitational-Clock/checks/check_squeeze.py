"""Rational checks for squeeze_transfer.md. Run python3 -I check_squeeze.py.

These finite controls test constants, graph elimination and the noncommuting
example. They do not assert estimates on the nonlinear gravitational fields.
Only the standard library is used. No files are written.
"""

from fractions import Fraction as F
from itertools import product
from math import factorial


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def shifts():
    """Use log(1+u) in [u/(1+u), u] and exact products of ratios."""
    count = 0
    for j in range(1, 65):
        n, k, kp = 4**j - 1, 4**j, 4**j + 2**j
        t = F(kp, k)
        z = F(1, 2**j)
        require(t == 1 + z and k == n + 1, "integer cutoffs")
        require(2 * z / (1 + z) >= z, "lower shift bound")
        require(1 + 2 * z <= t**2, "adjacent shift inequality")
        reciprocal = (1 + t**2) / (2 * t)
        require(reciprocal == 1 + z**2 / (2 * (1 + z)), "overlap")
        require((n + 1) * (reciprocal - 1) <= F(1, 2), "log overlap")
        count += 1
    for target in (F(1) + F(i, 100) for i in range(1, 100)):
        remainder = target
        chosen = F(1)
        for j in range(1, 41):
            t = 1 + F(1, 2**j)
            if remainder >= t:
                remainder /= t
                chosen *= t
            require(1 <= remainder < t, "greedy remainder")
            require(remainder * chosen == target, "greedy identity")
        count += 1
    # An upper bound on e by bounding the tail after degree 7 geometrically.
    e_upper = sum(F(1, factorial(k)) for k in range(8)) + F(9, 8 * factorial(8))
    sq_upper = F(99, 70)
    require(sq_upper**2 > 2, "sqrt two bound")
    b_upper = 2 + sq_upper
    denominator = 4 * e_upper**3 * b_upper**2 * (2 * b_upper + 1) ** 2
    require(denominator < 60000, "q=1 threshold")
    return count + 1


def sinc_bounds(v):
    """Alternating Taylor enclosure using the tail beginning after term 15."""
    require(0 <= v <= 8, "Taylor range")
    lo = sum((-1) ** j * v ** (2 * j) / factorial(2 * j + 1) for j in range(16))
    hi = lo + v**32 / factorial(33)
    return lo, hi


def phase():
    lo1, hi1 = sinc_bounds(F(1))
    count = 0
    for i in range(1, 129):
        v = F(i, 16)
        lo, hi = sinc_bounds(v)
        d2 = min(F(1), v**2)
        if v != 1:
            require(1 - hi >= (1 - lo1) * d2, "phase lower bound")
        require(1 - lo <= 2 * d2, "phase upper bound")
        count += 1
    require(1 - hi1 > F(3, 20), "phase comparison constant")
    return count


def law(weights):
    total = sum(weights)
    require(total > 0 and min(weights) >= 0, "positive law")
    return tuple(F(w, total) for w in weights)


LAWS = (
    law((1, 0, 0, 0, 0)), law((0, 0, 0, 0, 1)),
    law((1, 1, 1, 1, 1)), law((1, 3, 7, 13, 31)),
    law((127, 13, 3, 1, 0)), law((1, 0, 0, 0, 1999)),
)


def heat():
    # Use p = exp(-s) as the coordinate, parametrized by rational values.
    p = (F(1), F(7, 10), F(1, 3), F(1, 100), F(1, 1000000))
    count = 0
    for left, right in product(LAWS, repeat=2):
        weights = tuple((l + r) / 2 for l, r in zip(left, right))
        a = sum(w * u for w, u in zip(weights, p))
        b = sum(w * u**2 for w, u in zip(weights, p))
        c = a / b
        residual = 1 - a**2 / b
        require(0 <= residual <= 1, "relative heat range")
        value = sum(w * (1 - c * u) ** 2 for w, u in zip(weights, p))
        require(value == residual, "relative heat minimization")
        # 1-exp(-|s-t|) = 1-min(p,q)/max(p,q), exactly.
        distance = F(0)
        for (u, l), (v, r) in product(zip(p, left), zip(p, right)):
            d = 1 - min(u, v) / max(u, v)
            require(d <= abs(1 - c * u) + abs(1 - c * v), "heat pair bound")
            distance += l * r * d**2
        require(distance <= 4 * residual, "integrated heat pair bound")
        count += 1
    return count


def graph_cost(s, c):
    a = 1 + c
    beta = a * (s - c) ** 2 / (s + a)
    return beta / (1 + beta)


def graph():
    roots = tuple(map(F, (0, 1, 2, 5, 100))) + (F(1, 5), F(5, 4))
    centers = tuple(map(F, (0, 1, 9, 26, 10001))) + (F(1, 7), F(1, 2), F(13, 8))
    trials = (F(-3), F(-1, 4), F(0), F(1, 3), F(1), F(11))
    count = 0
    for t, c in product(roots, centers):
        s = t**2
        a = 1 + c
        beta = a * (s - c) ** 2 / (s + a)
        q = graph_cost(s, c)
        d2 = min(F(1), (s - c) ** 2)
        require(d2 / 4 <= q <= d2, "graph scalar bounds")
        for psi, z in product(trials, repeat=2):
            original = (psi - 1)**2 + a * (t * psi - z)**2 + (t * z - c * psi)**2
            z_star = (a + c) * t * psi / (a + s)
            split = q + (1 + beta) * (psi - 1 / (1 + beta))**2 + (a + s) * (z - z_star)**2
            require(original == split, "graph square completion")
            count += 1
    points = (F(0), F(1, 3), F(1), F(3, 2), F(21))
    for left, right in product(LAWS, repeat=2):
        distance = sum(
            l * r * min(F(1), (x - y) ** 2)
            for (x, l), (y, r) in product(zip(points, left), zip(points, right))
        )
        costs = [
            sum((l + r) * graph_cost(x, c) for x, l, r in zip(points, left, right))
            for c in points + centers
        ]
        require(min(costs) >= distance / 8, "paired graph lower constant")
        require(sum(l * q for l, q in zip(left, costs)) <= 5 * distance,
                "paired graph upper constant")
        count += 1
    return count


def projections():
    """T=diag(1/2,10), Y=(11/10) uu*, threshold 1, alpha=1/2."""
    count = 0
    for i in range(1, 50):
        t = F(i, 25)
        x, y = (1 - t**2) / (1 + t**2), 2 * t / (1 + t**2)
        if not x * y or F(11, 10) * (2 * x**2 + y**2 / 10) > 1:
            continue
        # The preceding inequality is the rank-one form check Y <= T.
        require(x**2 + y**2 == 1 and x**2 <= F(1, 2), "projection norm")
        for a, b in product((F(-1), F(0), F(1, 2), F(2)), repeat=2):
            p2 = (a * x + b * y) ** 2
            leakage = (a * x * y) ** 2
            require(p2 / 2 <= y**2 * p2, "range overlap")
            require(p2 <= 4 * (b**2 + leakage), "spectral leakage")
            count += 1
    require(count > 0, "nonempty noncommuting family")
    return count


def heavy_tail():
    p, mean, second = F(0), F(0), F(0)
    for n in range(1, 121):
        w = F(1, 2 ** (n + 2))
        p += w
        mean += n * w
        second += n * n * w
        require(p < F(1, 4) and mean < F(1, 2) and second < F(3, 2),
                "geometric moments")
        variance = second - mean**2
        require(0 < variance / (1 - mean) < 3, "Schur correction")
        # e > 5/2, so even the last weighted exponential grows without bound.
        require(w * F(5, 2)**n == F(5, 4)**n / 4, "tail lower bound")
    return 120


if __name__ == "__main__":
    print(f"PASS. {shifts()} integer shifts, greedy products and threshold checks.")
    print(f"PASS. {phase()} rational phase comparisons by sine enclosure.")
    print(f"PASS. {heat()} relative heat comparisons.")
    print(f"PASS. {graph()} graph elimination and paired-law comparisons.")
    print(f"PASS. {projections()} noncommuting projection checks.")
    print(f"PASS. {heavy_tail()} geometric laws and Schur bounds.")
