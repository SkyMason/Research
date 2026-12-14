"""C6 check: the paper's CMB temperature from Riemann zeta zeros (p.16) against Fixsen (2009).

Uses mpmath (offline). Input data: Fixsen 2009, ApJ 707, 916: T0 = 2.72548 +/- 0.00057 K (combined),
FIRAS recalibrated with WMAP: 2.7260 +/- 0.0013 K.
"""
import itertools
import mpmath as mp

mp.mp.dps = 30
g = [mp.zetazero(k).imag for k in range(1, 11)]
print("first three zeta zero ordinates:", [mp.nstr(x, 12) for x in g[:3]])
ratio = (g[2] - g[0])/(g[2] - g[1])
print("paper p.16: T_CMB/K := (g3 - g1)/(g3 - g2) =", mp.nstr(ratio, 12), "(paper: 2.726655515...)")
h = g[0]/g[1]; s8 = g[1]/g[2]
print("check of the paper's identity (1 - h S8)/(1 - S8) =", mp.nstr((1 - h*s8)/(1 - s8), 12))
print("h(xi) = g1/g2 =", mp.nstr(h, 8), "; S8(xi) = g2/g3 =", mp.nstr(s8, 8))

for label, T0, sig in [("Fixsen 2009 combined", 2.72548, 0.00057), ("FIRAS recalibrated (Fixsen 2009)", 2.7260, 0.0013)]:
    d = float(ratio) - T0
    print(f"{label}: T0 = {T0} +/- {sig} K; difference = {d:+.6f} K = {d/sig:+.2f} sigma")

# unit dependence: the same temperature in other units
T0 = 2.72548
kB_eV = 8.617333262e-5  # eV/K, exact from SI 2019 definitions (k and e exact)
print("\nThe same measured temperature in other units:")
print(f"  {T0} K = {T0*1.8:.5f} degrees Rankine = {T0*kB_eV*1e6:.4f} micro-eV (k_B T)")
print("  A dimensionless ratio can match only one of these numbers; the paper matches the kelvin value by definition.")

# look-elsewhere: ratios of zero gaps, including a shared index between
# numerator and denominator (the paper's (g3-g1)/(g3-g2) reuses g3).
# Skip c == d, which makes the denominator zero.
cands = []
for a, b, cc, d in itertools.product(range(10), repeat=4):
    if cc == d:
        continue
    val = (g[a] - g[b])/(g[cc] - g[d])
    if val > 0:
        cands.append(((a + 1, b + 1, cc + 1, d + 1), val))
lo, hi = T0 - 2*0.00057, T0 + 2*0.00057
hits = [(k, v) for k, v in cands if lo <= v <= hi]
def canonical(k):
    # (b, a, d, c) is the same algebraic ratio: both differences change sign.
    a, b, c, d = k
    return min(k, (b, a, d, c))

unique = {canonical(k) for k, _ in cands}
print(f"\nLook-elsewhere test: ratios (g_a - g_b)/(g_c - g_d) with a,b,c,d in 1..10 and c != d (a shared index is allowed): {len(cands)} positive ordered tuples, {len(unique)} after identifying (a,b,c,d) with (b,a,d,c)")
print(f"  within 2 sigma of {T0} K: {len(hits)}")
for k, v in hits[:10]:
    print("   ", k, mp.nstr(v, 10))

dpaper = abs(float(ratio) - T0)
near = [(k, v) for k, v in cands if abs(float(v) - T0) <= dpaper]
paper_in = any(k == (3, 1, 3, 2) for k, _ in near)
tag = "includes the paper's ratio (3,1,3,2)" if paper_in else "does not include the paper's ratio (3,1,3,2)"
print(f"  within the paper's own distance (|v - T0| <= {dpaper:.6f} K): {len(near)} of {len(cands)} ordered tuples, {len({canonical(k) for k, _ in near})} algebraic ratio ({tag})")
for k, v in near[:10]:
    print("   ", k, mp.nstr(v, 10))
