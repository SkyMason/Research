"""C3 check: the paper's p.2 mass table, E(x) = E* (1 + 1/x), E* = 120 m_e c^2 / (alpha pi^2).

Data below are transcribed from the paper's p.2 table (row, particle label, chosen x, printed E(x) in MeV,
printed comparison mass in MeV). Offline: numpy and sympy only.
"""
import numpy as np
import sympy as sp

pi, A_G, g2 = sp.pi, sp.Symbol('A_Glaisher'), sp.Symbol('gamma_2')
CONST = {A_G: sp.Float('1.2824271291006226368753425688697917', 40),
         g2: sp.Float('21.022039638771554992628479593896902', 40)}
R = sp.Rational
s6, s5 = sp.sqrt(6), sp.sqrt(5)
q = (pi**2/60)
ROWS = [
 (1, "nu_e", -1 - q**15, 1.487180e-9, 1.500000e-9),
 (2, "nu_mu", -1 - q**14, 9.040972e-9, 8.769000e-9),
 (3, "nu_tau", -1 - q**13, 5.496252e-8, 5.011600e-8),
 (4, "e-", -1 - R(4, 675)/pi**2, 0.510895, 0.510999),
 (5, "u", -1 - R(1, 125)/pi, 2.162578, 2.160000),
 (6, "d", -R(181, 180), 4.703895, 4.700000),
 (7, "s", -1 - 5*pi/128, 93.062609, 92.900000),
 (8, "mu-", -1 - R(4, 9)/pi, 105.520996, 105.658376),
 (9, "pi+", -1 - 2*s6/25, 139.503607, 139.570390),
 (10, "K0", -R(77, 32), 497.574332, 497.611000),
 (11, "f0(500)", -1 - R(15, 2)/pi, 600.054659, 600.000000),
 (12, "rho(770)0", -1 - 81*pi/25, 775.242231, 775.260000),
 (13, "rho(770)+", -1 - 81*pi/25, 775.242231, 775.110000),
 (14, "omega(782)", -1 - R(225, 2)/pi**2, 782.735707, 782.660000),
 (15, "K0*(700)0", -R(127, 2), 837.997015, 838.000000),
 (16, "K(892)", g2, 891.905556, 891.880000),
 (17, "K*(892)0", R(96, 5), 895.748976, 895.560000),
 (18, "p", pi**2, 937.670327, 938.272089),
 (19, "n", pi**2 - R(2, 3)/pi, 939.565876, 939.565422),
 (20, "eta'(958)", sp.Integer(8), 957.830588, 957.780000),
 (21, "a0(980)0", R(125, 6)/pi, 979.793812, 980.000000),
 (22, "phi(1020)", 50/pi**2, 1019.465572, 1019.460000),
 (23, "Lambda", R(81, 8)/pi, 1115.579544, 1115.683000),
 (24, "a1(1260)0", R(9, 4), 1229.807175, 1230.000000),
 (25, "Delta(1232)", s5, 1232.164844, 1232.000000),
 (26, "c", 20/pi**2, 1271.556478, 1273.000000),
 (27, "Xi", 3*s6/4, 1314.851131, 1314.860000),
 (28, "a2(1320)0", 18/pi**2, 1318.239979, 1318.200000),
 (29, "Sigma(1385)0", R(8, 5), 1383.533072, 1383.800000),
 (30, "K1(1400)", R(125, 81), 1403.115386, 1403.000000),
 (31, "N(1520)0", A_G, 1515.306212, 1515.000000),
 (32, "Delta(1600)", R(32, 27), 1569.777909, 1570.000000),
 (33, "K1(1650)0", R(16, 15), 1649.597125, 1650.000000),
 (34, "N(1650)0", R(16, 15), 1649.597125, 1650.000000),
 (35, "omega(1650)", R(26, 25), 1670.063590, 1670.000000),
 (36, "Omega-", sp.zeta(5), 1672.489140, 1672.450000),
 (37, "N(1675)", pi**3/30, 1675.178466, 1675.000000),
 (38, "Sigma(1670)0", pi**3/30, 1675.178466, 1675.000000),
 (39, "tau-", 3*s6/8, 1778.297294, 1776.930000),
 (40, "eta2(1870)", R(27, 10)/pi, 1842.059631, 1842.000000),
 (41, "phi3(1850)", R(8, 3)/pi, 1854.442814, 1854.000000),
 (42, "Delta(1900)", R(25, 3)/pi**2, 1859.768593, 1860.000000),
 (43, "Delta(1950)+", 2*pi**2/25, 1929.721956, 1930.000000),
 (44, "D*(2007)0", R(125, 54)/pi, 2006.904567, 2006.860000),
 (45, "f4(2050)", R(36, 5)/pi**2, 2018.492497, 2018.000000),
 (46, "Lambda(2110)0", R(54, 25)/pi, 2089.723297, 2090.000000),
 (47, "Ds*+", R(20, 3)/pi**2, 2111.859500, 2112.200000),
 (48, "Omega(2250)-", 6/pi**2, 2251.910003, 2252.000000),
 (49, "f2(2300)", 3*pi/16, 2296.794932, 2297.000000),
 (50, "Ds0*(2317)+", 18/pi**3, 2318.010411, 2317.800000),
 (51, "Xi_c(2790)+", 2*pi**2/45, 2792.375546, 2792.000000),
 (52, "h_c(1P)", 1/pi, 3526.172559, 3525.370000),
 (53, "eta_c(2S)", R(24, 25)/pi, 3637.621208, 3637.800000),
 (54, "b", 81*pi**2/3125, 4179.543820, 4186.000000),
 (55, "Bs0", 3*pi/50, 5368.248606, 5366.930000),
 (56, "h_b(2P)", 18*pi/625, 10261.495881, 10259.800000),
 (57, "W+", R(4, 375), 80670.620671, 80362.000000),
 (58, "Z0", 3*pi/1000, 91188.277735, 91187.900000),
 (59, "H", pi**2/1440, 125073.522023, 125130.000000),
 (60, "t", pi**2/2000, 173382.123100, 172600.000000),
]
mec2 = 0.51099895069; alpha = 1/137.035999177
Estar = 120*mec2/(alpha*np.pi**2)
print(f"E* = {Estar:.9f} MeV; theorem levels E_n = E* n/(n-1) for integer n >= 2 lie in ({Estar:.1f}, {2*Estar:.1f}] MeV")

# Neutrino x is within about 1e-12 of -1, so 1 + 1/x must be formed before
# the conversion to float. A float x cancels and invents a relative error near 1e-4.
mec2_hp = sp.Float('0.51099895069', 40)
inv_alpha_hp = sp.Float('137.035999177', 40)
Estar_hp = 120*mec2_hp*inv_alpha_hp/sp.pi**2

def Ex(x):
    xs = x.subs(CONST)
    E = sp.N(Estar_hp*(1 + 1/xs), 50)
    return float(E), float(sp.N(xs, 30))

def fmt_mev(v, width):
    # Rows 1-3 are 1e-9 to 5e-8 MeV. Fixed-point .6f prints them as 0.
    text = f"{v:.6e}" if abs(v) < 1e-3 else f"{v:.6f}"
    return f"{text:>{width}}"

maxrel = 0.0; max_at = None; xs = []; deltas = []
print("\nrow particle            x                      E(x) repro       printed      rel.diff    delta% vs comparison mass")
for row, name, x, Ep, M in ROWS:
    E, xv = Ex(x)
    rel = abs(E - Ep)/Ep
    if rel >= maxrel:
        maxrel = rel
        max_at = (row, name, Ep)
    d = 100*(Ep - M)/M
    xs.append((row, name, x, xv)); deltas.append((row, name, d))
    print(f"{row:3d} {name:16s} {str(x):24s} {fmt_mev(E, 16)} {fmt_mev(Ep, 14)}  {rel:.1e}  {d:+.4f}")
digit_note = ""
if max_at is not None and max_at[0] == 4:
    digit_note = " (largest on row 4, printed 0.510895, which has 6 significant digits; the difference is inside that last digit)"
print(f"\nmax relative difference, reproduced vs printed E(x): {maxrel:.2e}{digit_note}")

n_int = sum(1 for _, _, x, xv in xs if x.is_Integer)
n_neg = sum(1 for _, _, x, xv in xs if xv < 0)
distinct = len({str(x) for _, _, x, _ in xs})
print(f"\nrows: {len(xs)}; distinct x values: {distinct}; integer x (theorem levels): {n_int} (row {[r for r,_,x,_ in xs if x.is_Integer]})")
print(f"rows with x < 0 (outside the paper's stated domain 'every real x > 0'): {n_neg} (rows {min(r for r,_,_,xv in xs if xv<0)}-{max(r for r,_,_,xv in xs if xv<0)})")

def pi_powers(x):
    """Exponents of pi in the expanded terms that contain pi.

    degree(numer) - degree(denom) on together(x) cancels pi^k in -1 - r/pi^k
    and reports 0. Expanding and reading each term's exponent keeps that power.
    """
    expr = sp.expand(x)
    parts = expr.args if expr.is_Add else (expr,)
    powers = []
    for term in parts:
        if not term.has(pi):
            continue
        _, k = term.as_coeff_exponent(pi)
        if not k.is_integer:
            raise ValueError(f"non-integer pi power in {x}")
        powers.append(int(k))
    return tuple(powers)

def kind(x):
    s = str(x)
    if x.is_Integer: return "integer"
    if x.is_Rational: return "rational"
    if 'Glaisher' in s or 'gamma_2' in s or 'zeta' in s: return "named constant (Glaisher A, zeta zero gamma_2, zeta(5))"
    if 'sqrt' in s: return "algebraic (sqrt 5, sqrt 6)"
    powers = pi_powers(x)
    if powers in ((26,), (28,), (30,)):
        return "neutrino -1 - (pi^2/60)^m, m = 13, 14, 15"
    if len(powers) == 1:
        return "single-term rational times pi^k"
    if len(powers) > 1:
        return "two-term in pi (neutron: pi^2 - 2/(3 pi))"
    return "unclassified"

kinds = {}
for _, _, x, _ in xs:
    k = kind(x); kinds[k] = kinds.get(k, 0) + 1
if sum(kinds.values()) != len(xs) or "unclassified" in kinds:
    raise SystemExit(f"row classes do not partition the table: {kinds}")
single_pows = sorted({pi_powers(x)[0] for _, _, x, _ in xs if kind(x) == "single-term rational times pi^k"})
if 0 in single_pows or not set(single_pows) <= {-3, -2, -1, 1, 2, 3}:
    raise SystemExit(f"unexpected single-term pi powers: {single_pows}")
order = [
    "rational",
    "single-term rational times pi^k",
    "neutrino -1 - (pi^2/60)^m, m = 13, 14, 15",
    "two-term in pi (neutron: pi^2 - 2/(3 pi))",
    "algebraic (sqrt 5, sqrt 6)",
    "named constant (Glaisher A, zeta zero gamma_2, zeta(5))",
    "integer",
]
print("menu classes used:")
for k in order:
    extra = f" (k in {single_pows})" if k.startswith("single-term") else ""
    print(f"  {k}{extra}: {kinds.get(k, 0)}")
print(f"class counts sum to {sum(kinds[k] for k in order)}")
print("forms: single-term x = r pi^k or -1 - r pi^k (k in", single_pows, "), neutrinos x = -1 - (pi^2/60)^m with m = 13, 14, 15, one two-term row x = pi^2 - 2/(3 pi), plus sqrt and named constants")
print(f"free picks: one x per row -> {distinct} chosen numbers for {len(xs)} masses (the formula itself has no free parameter)")

absd = np.array([abs(d) for r, n, d in deltas if r > 3])
print(f"\npaper's |delta| over rows 4-60 (neutrino rows excluded, they have no measured central mass): median {np.median(absd):.4f}%, max {absd.max():.4f}%")

# ---------- look-elsewhere test ----------
def menu(maxpq, kset=(-3, -2, -1, 0, 1, 2, 3)):
    vals = set()
    for p in range(1, maxpq + 1):
        for qq in range(1, maxpq + 1):
            if np.gcd(p, qq) != 1: continue
            for k in kset:
                r = p/qq*np.pi**k
                vals.add(r); vals.add(-1 - r)
    xv = np.array(sorted(vals))
    xv = xv[(xv > 0) | (xv < -1)]
    E = Estar*(1 + 1/xv)
    return np.sort(E[E > 0])

def best_delta(Emenu, targets):
    i = np.searchsorted(Emenu, targets)
    i0 = np.clip(i - 1, 0, len(Emenu) - 1); i1 = np.clip(i, 0, len(Emenu) - 1)
    d = np.minimum(np.abs(Emenu[i0] - targets), np.abs(Emenu[i1] - targets))
    return 100*d/targets

rng = np.random.default_rng(1)
targets_real = np.array([M for r, n, x, Ep, M in ROWS if r > 3])
# fake masses drawn near the real ones (each real mass times a random factor in [0.95, 1.05]),
# so the fake set has the same spread over the energy axis as the real set
targets_fake = np.concatenate([targets_real*rng.uniform(0.95, 1.05, targets_real.size) for _ in range(40)])
print("\nLook-elsewhere test: menu x = (p/q) pi^k or -1 - (p/q) pi^k, k = -3..3, p,q coprime <= N")
for N in (10, 30, 100):
    Em = menu(N)
    dr = best_delta(Em, targets_real); df = best_delta(Em, targets_fake)
    print(f"  N = {N:3d}: menu size {len(Em):6d}; best |delta| for the paper's 57 comparison masses: median {np.median(dr):.5f}%;"
          f" for {targets_fake.size} fake masses near the real ones: median {np.median(df):.5f}%, share within the paper's median ({np.median(absd):.4f}%) = {100*np.mean(df <= np.median(absd)):.1f}%")
print("Reading: if a small menu fits random numbers as well as real masses, a fit of this quality is not evidence.")
