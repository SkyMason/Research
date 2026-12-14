"""Page 2 mass table of Zenodo 24616012: E(x) = E*(1 + 1/x).

Standard library only. Inputs are the printed x values. Energies near x = -1
are evaluated with decimal arithmetic before any rounding.
"""

import random
from decimal import Decimal, localcontext
from fractions import Fraction
from math import gcd, pi


PREC = 50
GLAISHER = Decimal("1.2824271291006226368753425688697917")
GAMMA2 = Decimal("21.022039638771554992628479593896902")
MEC2 = Decimal("0.51099895069")
INVERSE_ALPHA = Decimal("137.035999177")

# tag, parameters, printed E(x) in MeV, printed comparison mass in MeV.
# shift: -1 - (p/q) pi^k.  term: (p/q) pi^k.  nu: -1 - (pi^2/60)^m.
ROWS = [
    (1, "nu_e", ("nu", 15), "1.487180e-9", "1.500000e-9"),
    (2, "nu_mu", ("nu", 14), "9.040972e-9", "8.769000e-9"),
    (3, "nu_tau", ("nu", 13), "5.496252e-8", "5.011600e-8"),
    (4, "e-", ("shift", 4, 675, -2), "0.510895", "0.510999"),
    (5, "u", ("shift", 1, 125, -1), "2.162578", "2.160000"),
    (6, "d", ("rat", -181, 180), "4.703895", "4.700000"),
    (7, "s", ("shift", 5, 128, 1), "93.062609", "92.900000"),
    (8, "mu-", ("shift", 4, 9, -1), "105.520996", "105.658376"),
    (9, "pi+", ("shift_sqrt", 2, 25, 6), "139.503607", "139.570390"),
    (10, "K0", ("rat", -77, 32), "497.574332", "497.611000"),
    (11, "f0(500)", ("shift", 15, 2, -1), "600.054659", "600.000000"),
    (12, "rho(770)0", ("shift", 81, 25, 1), "775.242231", "775.260000"),
    (13, "rho(770)+", ("shift", 81, 25, 1), "775.242231", "775.110000"),
    (14, "omega(782)", ("shift", 225, 2, -2), "782.735707", "782.660000"),
    (15, "K0*(700)0", ("rat", -127, 2), "837.997015", "838.000000"),
    (16, "K(892)", ("gamma2",), "891.905556", "891.880000"),
    (17, "K*(892)0", ("rat", 96, 5), "895.748976", "895.560000"),
    (18, "p", ("term", 1, 1, 2), "937.670327", "938.272089"),
    (19, "n", ("neutron",), "939.565876", "939.565422"),
    (20, "eta'(958)", ("int", 8), "957.830588", "957.780000"),
    (21, "a0(980)0", ("term", 125, 6, -1), "979.793812", "980.000000"),
    (22, "phi(1020)", ("term", 50, 1, -2), "1019.465572", "1019.460000"),
    (23, "Lambda", ("term", 81, 8, -1), "1115.579544", "1115.683000"),
    (24, "a1(1260)0", ("rat", 9, 4), "1229.807175", "1230.000000"),
    (25, "Delta(1232)", ("sqrt", 1, 1, 5), "1232.164844", "1232.000000"),
    (26, "c", ("term", 20, 1, -2), "1271.556478", "1273.000000"),
    (27, "Xi", ("sqrt", 3, 4, 6), "1314.851131", "1314.860000"),
    (28, "a2(1320)0", ("term", 18, 1, -2), "1318.239979", "1318.200000"),
    (29, "Sigma(1385)0", ("rat", 8, 5), "1383.533072", "1383.800000"),
    (30, "K1(1400)", ("rat", 125, 81), "1403.115386", "1403.000000"),
    (31, "N(1520)0", ("glaisher",), "1515.306212", "1515.000000"),
    (32, "Delta(1600)", ("rat", 32, 27), "1569.777909", "1570.000000"),
    (33, "K1(1650)0", ("rat", 16, 15), "1649.597125", "1650.000000"),
    (34, "N(1650)0", ("rat", 16, 15), "1649.597125", "1650.000000"),
    (35, "omega(1650)", ("rat", 26, 25), "1670.063590", "1670.000000"),
    (36, "Omega-", ("zeta5",), "1672.489140", "1672.450000"),
    (37, "N(1675)", ("term", 1, 30, 3), "1675.178466", "1675.000000"),
    (38, "Sigma(1670)0", ("term", 1, 30, 3), "1675.178466", "1675.000000"),
    (39, "tau-", ("sqrt", 3, 8, 6), "1778.297294", "1776.930000"),
    (40, "eta2(1870)", ("term", 27, 10, -1), "1842.059631", "1842.000000"),
    (41, "phi3(1850)", ("term", 8, 3, -1), "1854.442814", "1854.000000"),
    (42, "Delta(1900)", ("term", 25, 3, -2), "1859.768593", "1860.000000"),
    (43, "Delta(1950)+", ("term", 2, 25, 2), "1929.721956", "1930.000000"),
    (44, "D*(2007)0", ("term", 125, 54, -1), "2006.904567", "2006.860000"),
    (45, "f4(2050)", ("term", 36, 5, -2), "2018.492497", "2018.000000"),
    (46, "Lambda(2110)0", ("term", 54, 25, -1), "2089.723297", "2090.000000"),
    (47, "Ds*+", ("term", 20, 3, -2), "2111.859500", "2112.200000"),
    (48, "Omega(2250)-", ("term", 6, 1, -2), "2251.910003", "2252.000000"),
    (49, "f2(2300)", ("term", 3, 16, 1), "2296.794932", "2297.000000"),
    (50, "Ds0*(2317)+", ("term", 18, 1, -3), "2318.010411", "2317.800000"),
    (51, "Xi_c(2790)+", ("term", 2, 45, 2), "2792.375546", "2792.000000"),
    (52, "h_c(1P)", ("term", 1, 1, -1), "3526.172559", "3525.370000"),
    (53, "eta_c(2S)", ("term", 24, 25, -1), "3637.621208", "3637.800000"),
    (54, "b", ("term", 81, 3125, 2), "4179.543820", "4186.000000"),
    (55, "Bs0", ("term", 3, 50, 1), "5368.248606", "5366.930000"),
    (56, "h_b(2P)", ("term", 18, 625, 1), "10261.495881", "10259.800000"),
    (57, "W+", ("rat", 4, 375), "80670.620671", "80362.000000"),
    (58, "Z0", ("term", 3, 1000, 1), "91188.277735", "91187.900000"),
    (59, "H", ("term", 1, 1440, 2), "125073.522023", "125130.000000"),
    (60, "t", ("term", 1, 2000, 2), "173382.123100", "172600.000000"),
]


def machin_pi():
    def atan_small(x):
        total = Decimal(0)
        term = x
        square = x * x
        n = 1
        for _ in range(80):
            total += term / n
            term *= -square
            n += 2
        return total

    one = Decimal(1)
    return 4 * (4 * atan_small(one / 5) - atan_small(one / 239))


def zeta5():
    """zeta(5) by Euler-Maclaurin. A bare sum through n=79 misses the last printed digit."""
    from math import factorial

    order = 16
    column = [Fraction(0) for _ in range(order + 1)]
    bernoulli = [Fraction(0) for _ in range(order + 1)]
    for m in range(order + 1):
        column[m] = Fraction(1, m + 1)
        for j in range(m, 0, -1):
            column[j - 1] = j * (column[j - 1] - column[j])
        bernoulli[m] = column[0]
    s = 5
    terms = 30
    total = sum((Decimal(1) / Decimal(n) ** s) for n in range(1, terms))
    width = Decimal(terms)
    total += width ** (1 - s) / Decimal(s - 1) + Decimal(1) / 2 * width ** (-s)
    for k in range(1, 7):
        m = 2 * k
        rising = Decimal(1)
        for j in range(m - 1):
            rising *= Decimal(s + j)
        coef = Decimal(bernoulli[m].numerator) / Decimal(bernoulli[m].denominator)
        total += coef / Decimal(factorial(m)) * rising * width ** (-s - m + 1)
    return total


def ratio(p, q):
    return Decimal(p) / Decimal(q)


def evaluate(kind, circle, glaisher, gamma2, zeta_five):
    tag = kind[0]
    if tag == "nu":
        return -1 - (circle ** 2 / 60) ** kind[1]
    if tag == "shift":
        return -1 - ratio(kind[1], kind[2]) * circle ** kind[3]
    if tag == "term":
        return ratio(kind[1], kind[2]) * circle ** kind[3]
    if tag == "rat":
        return ratio(kind[1], kind[2])
    if tag == "int":
        return Decimal(kind[1])
    if tag == "sqrt":
        return ratio(kind[1], kind[2]) * Decimal(kind[3]).sqrt()
    if tag == "shift_sqrt":
        return -1 - ratio(kind[1], kind[2]) * Decimal(kind[3]).sqrt()
    if tag == "glaisher":
        return glaisher
    if tag == "gamma2":
        return gamma2
    if tag == "zeta5":
        return zeta_five
    if tag == "neutron":
        return circle ** 2 - Decimal(2) / (3 * circle)
    raise ValueError(tag)


def pi_powers(kind):
    """Pi exponents in the monomial, after a constant shift is removed."""
    tag = kind[0]
    if tag == "nu":
        return (2 * kind[1],)
    if tag in ("shift", "term"):
        return (kind[3],)
    if tag == "neutron":
        return (2, -1)
    return ()


def classify(kind):
    tag = kind[0]
    if tag == "int":
        return "integer"
    if tag == "rat":
        return "rational"
    if tag in ("glaisher", "gamma2", "zeta5"):
        return "named constant"
    if tag in ("sqrt", "shift_sqrt"):
        return "square root"
    if tag == "nu":
        return "neutrino"
    if tag == "neutron":
        return "two-term"
    if tag in ("shift", "term"):
        return "single-term"
    raise ValueError(tag)


def rounds_to_printed(energy, printed):
    """True when energy rounds to the printed digits, scientific or fixed."""
    text = printed.lower()
    if "e" in text:
        mantissa, exponent = text.split("e")
        places = len(mantissa.split(".")[1]) if "." in mantissa else 0
        shifted = energy.scaleb(-int(exponent))
        quantum = Decimal(10) ** -places
        return shifted.quantize(quantum) == Decimal(mantissa)
    places = len(text.split(".")[1]) if "." in text else 0
    quantum = Decimal(10) ** -places
    return energy.quantize(quantum) == Decimal(printed)


def median(values):
    ordered = sorted(values)
    count = len(ordered)
    mid = count // 2
    if count % 2:
        return ordered[mid]
    return 0.5 * (ordered[mid - 1] + ordered[mid])


def menu(max_pq, estar):
    values = set()
    for p in range(1, max_pq + 1):
        for q in range(1, max_pq + 1):
            if gcd(p, q) != 1:
                continue
            for k in (-3, -2, -1, 0, 1, 2, 3):
                base = (p / q) * pi ** k
                values.add(base)
                values.add(-1 - base)
    energies = []
    for value in values:
        if value > 0 or value < -1:
            energy = estar * (1 + 1 / value)
            if energy > 0:
                energies.append(energy)
    energies.sort()
    return energies


def best_percent(energies, targets):
    from bisect import bisect_left

    out = []
    last = len(energies) - 1
    for target in targets:
        index = bisect_left(energies, target)
        left = energies[min(max(index - 1, 0), last)]
        right = energies[min(index, last)]
        gap = min(abs(left - target), abs(right - target))
        out.append(100 * gap / target)
    return out


def main():
    with localcontext() as ctx:
        ctx.prec = PREC
        circle = machin_pi()
        zeta_five = zeta5()
        estar = 120 * MEC2 * INVERSE_ALPHA / circle ** 2
        print(f"E* = {estar:.12f} MeV")
        levels = []
        worst = None
        classes = {}
        single_powers = set()
        below = []
        chosen = set()
        for row, name, kind, printed, comparison in ROWS:
            value = evaluate(kind, circle, GLAISHER, GAMMA2, zeta_five)
            energy = estar * (value + 1) / value
            rel = abs(energy - Decimal(printed)) / Decimal(printed)
            label = classify(kind)
            classes[label] = classes.get(label, 0) + 1
            powers = pi_powers(kind)
            if label == "single-term":
                single_powers.update(powers)
            if value < -1:
                below.append(row)
            elif value < 0:
                raise ArithmeticError(f"row {row} has -1 <= x < 0")
            chosen.add(str(kind))
            if not rounds_to_printed(energy, printed):
                raise ArithmeticError(f"row {row} {name} rounds to {energy}, printed {printed}")
            if worst is None or rel > worst[0]:
                worst = (rel, row, name, printed)
            levels.append((row, name, energy, Decimal(printed), rel, Decimal(comparison)))
        if sum(classes.values()) != 60:
            raise ArithmeticError(classes)
        if single_powers != {-3, -2, -1, 1, 2, 3}:
            raise ArithmeticError(sorted(single_powers))
        if classes != {
            "rational": 12,
            "single-term": 36,
            "neutrino": 3,
            "two-term": 1,
            "square root": 4,
            "named constant": 3,
            "integer": 1,
        }:
            raise ArithmeticError(classes)
        if below != list(range(1, 16)):
            raise ArithmeticError(below)
        if len(chosen) != 57:
            raise ArithmeticError(len(chosen))
        if worst[1] != 4 or worst[0] >= Decimal("1e-6"):
            raise ArithmeticError(worst)
        print(
            f"max relative difference {float(worst[0]):.2e} "
            f"on row {worst[1]} ({worst[2]}), printed {worst[3]}"
        )
        print("0.510895 has 6 significant digits; the difference is inside that digit")
        print("classes: " + ", ".join(f"{name} {classes[name]}" for name in (
            "rational", "single-term", "neutrino", "two-term",
            "square root", "named constant", "integer",
        )))
        print(f"single-term powers: {sorted(single_powers)}")
        print(f"distinct inputs: {len(chosen)}; rows with x < 0: {len(below)} (rows 1-15)")
        print("E_n/(E*) = n/(n-1): " + ", ".join(
            f"{n}:{Fraction(n, n - 1)}" for n in range(2, 7)
        ))
        for row, name, energy, printed, rel, _comparison in levels[:3]:
            print(f"row {row} {name}: {energy:.12e} printed {printed:.12e} rel {float(rel):.1e}")

    estar_float = 120 * 0.51099895069 * 137.035999177 / pi ** 2
    real_targets = [float(comparison) for _r, _n, _k, _e, comparison in ROWS if _r > 3]
    paper_delta = []
    for row, _name, _kind, printed, comparison in ROWS:
        if row > 3:
            paper_delta.append(abs(100 * (float(printed) - float(comparison)) / float(comparison)))
    paper_median = median(paper_delta)
    print(f"printed |delta| rows 4-60: median {paper_median:.4f}% max {max(paper_delta):.4f}%")

    generator = random.Random(1)
    fake_targets = []
    for _copy in range(40):
        for mass in real_targets:
            fake_targets.append(mass * generator.uniform(0.95, 1.05))
    print("menu x = (p/q) pi^k or -1-(p/q) pi^k, k = -3..3, coprime p,q <= N")
    for limit in (10, 30, 100):
        energies = menu(limit, estar_float)
        real_gap = best_percent(energies, real_targets)
        fake_gap = best_percent(energies, fake_targets)
        inside = sum(1 for gap in fake_gap if gap <= paper_median) / len(fake_gap)
        print(
            f"N = {limit:3d}: menu {len(energies)}; "
            f"median |delta| real {median(real_gap):.5f}%; "
            f"fake {median(fake_gap):.5f}%; "
            f"fake share within paper median {100 * inside:.1f}%"
        )
    print("Mass table check passed.")


if __name__ == "__main__":
    main()
