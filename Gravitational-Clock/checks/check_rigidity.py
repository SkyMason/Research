"""Exact finite controls on the spectral estimates and angular comparisons.

No external inputs or third-party modules. Each scenario checks algebraic
relations from the proofs. None decides convergence of the nonlinear operators.
"""
from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import prod


def require(condition: bool, label: str) -> None:
    if not condition:
        raise ArithmeticError(label)


def split() -> int:
    tests = 0
    # Omit 1/sqrt(4 pi) in both the numerator and K.
    for d in range(2, 130, 2):
        for t in (F(d+1, d), F(d+2, d+1)):
            for k in (d*(d+1)*(d+2), 5*d*(d+1)*(d+2)):
                first, second = k*t, k/t
                require(first.denominator == second.denominator == 1, "integer angular counts")
                for count, scale in ((first, F(1)), (second, t**2)):
                    gram = (F(k*k, k*k), min(k, count)**2*scale/k**2,
                            (count*scale/k)**2)
                    require(gram == (1, 1, t**2), "Gram identity (3)")
                    require(scale/(7*scale) == F(1, 7), "momentum and density shift")
                    tests += 1
    return tests


def laws(t: F, c: F):
    variance_factor = t*(t+2)*(1-1/t)**2 + (t-1)**2 + (t**2-1)**2
    s = c/variance_factor
    w = (s*t*(t+2), 1-s*t*(t+2)-2*s, s, s)
    values = [t**n for n in (-1, 0, 1, 2)]
    # Low to high coefficients of (z-1)(z-t)(z-t^2)
    a = (-t**3, t+t**2+t**3, -1-t-t**2, F(1))
    theta = min(p/abs(q) for p, q in zip(w, a))/2
    sides = [[p+sign*theta*q for p, q in zip(w, a)] for sign in (-1, 1)]
    for side in sides:
        require(min(side) > 0, "positive probability")
        for order, answer in enumerate([1, 1, 1+c]):
            require(sum(p*x**order for p, x in zip(side, values)) == answer,
                    "preservation of three moments")
    for z in (F(1), t, t*t, F(-1, 3), F(5, 4)):
        difference = sum((p-q)*z**i for i, (p, q) in enumerate(zip(sides[1], sides[0])))
        require(difference == 2*theta*(z-1)*(z-t)*(z-t*t), "translated difference")
    for beta in (F(1, 10), F(2), F(127, 13)):
        vals = [sum(p*x/(x+beta) for p, x in zip(side, values)) for side in sides]
        exact = 2*theta*beta*prod(values[-1]-x for x in values[:-1])/prod(x+beta for x in values)
        require(0 < vals[1]-vals[0] == exact, "third divided difference")
        require(vals[1] < 1/(1+beta), "strict concavity")
    return values, sides


def mixed() -> int:
    tests = 0
    for d in range(10, 42, 2):
        c = F(1, 128*d*d)
        for ratio in (F(d+1, d), F(d+2, d+1)):
            values, sides = laws(ratio, c)
            # A two-point macro variable and four micro values per point.
            # E averages out the micro variable, F removes the macro constant.
            for p in sides:
                weights = [w/2 for w in p]*2
                micro = values*2
                sign = [F(1)]*4 + [F(-1)]*4

                def dot(x, y):
                    return sum(a*b*w for w, a, b in zip(weights, x, y))

                def projection(x, adjoint=False):
                    m = sum(w*a for w, a in zip(weights, x))
                    g = [a*b for a, b in zip(sign, micro)]
                    if adjoint:
                        k = dot(x, g)
                        return [m+k*a for a in sign]
                    k = dot(x, sign)
                    return [m+k*a for a in g]

                for index, shift in enumerate(micro):
                    point = [F(i == index)/weights[index] for i in range(8)]
                    q, r = projection(point), projection(point, True)
                    require(projection(q) == q and projection(r, True) == r, "dual idempotence")
                    require(dot(q, r) == 1+shift, "dual commutator")
                    require(dot(q, q) == 2+c, "mixed position variance")
                    require(dot(r, r) == 1+shift**2, "momentum variance")
                    for h in (1, 3, 15, 63):
                        # Add h independent high directions to one low direction.
                        delta = (1+h*shift)/(1+h)
                        a = 1+c*F(h, 1+h)
                        b = (1+h*shift**2)/((1+h)*delta**2)
                        require(a*b > 1, "nondegenerate mixed Gaussian")
                        require(b-1 == h*(1-shift)**2/(1+h*shift)**2, "normalized variance error")
                    tests += 1
    return tests


def two_limits():
    """Example in section 4 of angular_intrinsic, using both signs per ratio."""
    u = F(20001, 20000)
    means = []
    for t in F(17, 16), F(18, 17):
        values, sides = laws(t, u*u-1)
        for p in sides:
            means.append(sum(w*x/(x+u) for w, x in zip(p, values)))
    low = F(1, 2) + sum(means)/16
    high = F(5, 8)
    threshold = (high+low)/2
    require(low < threshold < high, "distinct limiting thresholds")
    require(F(62499382473893, 10**14) < low < F(62499382473894, 10**14), "threshold enclosure")
    print(f"PASS  two limits at one threshold    {float(low):.14f} < "
          f"{float(threshold):.14f} < {float(high):.14f}")


def integral_abs(lo, hi, center):
    def primitive(t):
        return (t-center)*abs(t-center)/2
    return primitive(hi)-primitive(lo)


def flux_and_thresholds() -> int:
    """Time is divided into four equal cells and integrals are exact."""
    states = [(F(1), F(0)), (F(0), F(1)), (F(3, 5), F(4, 5)),
              (F(5, 13), F(-12, 13))]
    thresholds = [F(i, 4) for i in range(5)]
    times = list(zip(thresholds[:-1], thresholds[1:]))
    ops = [(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)),
           (F(1), F(0)), (F(8, 17), F(-15, 17))]

    def expectation(state, row):
        return sum(x*y for x, y in zip(state, row))**2

    # A rotating binary projection for (Q18)-(Q21), which do not need order.
    defects = {}
    for state, threshold in product(states, thresholds):
        deficit, dual = F(0), F(0)
        for (lo, hi), row in zip(times, ops):
            goal = int(lo >= threshold)
            p = expectation(state, row)
            deficit += integral_abs(lo, hi, threshold)*abs(goal-p)
            dual += (hi-lo)*((lo+hi)/2-threshold)*(goal-p)
        require(deficit == dual, "Q19")
        defects[state, threshold] = deficit
    count = 0
    for (u, a), (v, b) in product(defects, repeat=2):
        require(expectation(u, v)*(a-b)**2 <= 8*(defects[u, a]+defects[v, b]), "Q21")
        count += 1

    for epsilon in (F(1, 12), F(1, 2), F(13, 17)):
        delta = 1-epsilon
        for h in product([F(0), F(1, 3), F(1)], repeat=4):
            for end in (F(0), F(3, 5)):
                total, first = F(0), F(0)
                for (lo, hi), value in zip(times, h):
                    left, right = epsilon+lo*delta, epsilon+hi*delta
                    total += (right-left)*value
                    first += (right**2-left**2)*value/2
                # h(epsilon) = 1, h(1) = end.
                integral_g = 2*first-epsilon*total-delta*end
                g_epsilon = epsilon+total-end
                require(integral_g-delta*g_epsilon+delta*epsilon == 2*first-total, "Q15")
                count += 1
    return count


def edge_bounds() -> int:
    # Rank-one F in a two-dimensional spectral plane with normalized edges 0,1.
    count = 0
    for bottom, gap in ((F(0), F(1)), (F(1, 3), F(2, 5)), (F(2, 7), F(1, 23))):
        for i in range(65):
            r = F(i, 64)
            for j in range(1, 64):
                value = bottom+gap*F(j, 64)
                # The two signs in Q4 expressed on the complementary lines.
                if bottom+r*gap < value or bottom+(1-r)*gap > value:
                    continue
                score = (bottom+gap-value)/gap
                require(r >= max(score, F(1, 2)) and 1-r <= min(score, F(1, 2)), "Q6 and Q7")
                require(2*r-1 >= abs(score-F(1, 2)), "strict interior bias")
                count += 1
    return count


if __name__ == "__main__":
    print(f"PASS  {split()} split angular Gram checks")
    print(f"PASS  {mixed()} dual projections and mixed Gaussian controls")
    two_limits()
    print(f"PASS  {flux_and_thresholds()} flux identities and spectral threshold comparisons")
    print(f"PASS  {edge_bounds()} spectral edge checks")
