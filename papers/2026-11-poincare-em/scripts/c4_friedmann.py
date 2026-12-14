"""C4 check: Friedmann equations for the paper's bounce model (p.3) and for p = w u.

Derivation check with sympy, no network. Units: u is energy density (J/m^3), rho = u/c^2.
Metric (paper p.3): ds^2 = -c^2 dt^2 + a(t)^2 h, h = unit-radius round metric on S^3/I* (k = +1).
"""
import sympy as sp

a, t, G, c, beta, w, m = sp.symbols('a t G c beta w m', positive=True)
C = sp.symbols('C', positive=True)

# 1) continuity: du/dt + 3 (adot/a)(u + p) = 0 with u = C a^-m  ->  w = m/3 - 1
wsol = sp.solve(sp.Eq(-m + 3*(1 + w), 0), w)[0]
print("continuity with u ~ a^-m gives w =", wsol)

# 2) paper: total energy E(t) = beta a^2 (p.3), Vol = pi^2 a^3/60 (unit S^3 volume 2 pi^2 / 120)
Vol = sp.pi**2*a**3/60
u = sp.simplify(beta*a**2/Vol)
print("u = E/Vol =", u, " -> exponent m =", -sp.simplify(sp.log(u/(60*beta/sp.pi**2))/sp.log(a)))
w_paper = wsol.subs(m, 1)
print("required w for E ~ a^2 in a 3-volume:", w_paper, "(the paper's p.3 states p = -2u/3)")

# 3) acceleration equation: addot/a = -(4 pi G / 3 c^2)(u + 3p) = -(4 pi G/(3c^2))(1+3w) u
for name, wv in [("w = +1/3 (radiation, isotropic Maxwell average)", sp.Rational(1, 3)),
                 ("w = 0 (dust)", 0),
                 ("w = -1/3", -sp.Rational(1, 3)),
                 ("w = -2/3 (paper)", -sp.Rational(2, 3)),
                 ("w = -1 (Lambda)", -1)]:
    sign = sp.sign(-(1 + 3*wv))
    print(f"  {name}: sign of addot = {sign}")

# 4) Friedmann with k=+1: adot^2 = (8 pi G/(3 c^2)) u a^2 - c^2
adot2 = sp.simplify(8*sp.pi*G/(3*c**2)*u*a**2 - c**2)
Acoef = sp.simplify((adot2 + c**2)/a)
print("adot^2 =", adot2, "; A coefficient =", Acoef, "; paper A = 160 G beta/(pi c^2):", sp.simplify(Acoef - 160*G*beta/(sp.pi*c**2)) == 0)

A_ = sp.symbols('A', positive=True)
a_t = c**2/A_ + A_*t**2/4
print("paper solution a(t) = c^2/A + A t^2/4 satisfies adot^2 = A a - c^2:",
      sp.simplify(sp.diff(a_t, t)**2 - (A_*a_t - c**2)) == 0)
print("addot =", sp.diff(a_t, t, 2), "; addot(0)/a(0) =", sp.simplify(sp.diff(a_t, t, 2)/a_t).subs(t, 0))
# acceleration equation consistency with w = -2/3: addot/a should equal (4 pi G/(3c^2)) u
ua = (60*beta/sp.pi**2)/a_t
lhs = sp.diff(a_t, t, 2)/a_t
rhs = 4*sp.pi*G/(3*c**2)*ua
print("acceleration equation with w=-2/3 consistent:", sp.simplify((lhs - rhs).subs(A_, 160*G*beta/(sp.pi*c**2))) == 0)
rhs13 = -(4*sp.pi*G/(3*c**2))*(1 + 3*(-sp.Rational(1, 3)))*ua
print("with w=-1/3 the acceleration equation would give addot =", sp.simplify(rhs13), "(not the paper's A/2)")

# 5) conformal time: integral of c dt / a over all t (paper p.4 says 2 pi)
I = sp.integrate(c/a_t, (t, -sp.oo, sp.oo))
print("integral c dt / a(t) over R =", sp.simplify(I))

# 6) the same model with w = +1/3 (if the fluid really were the Maxwell field)
u_rad = C/a**4
print("w=+1/3: u ~ a^-4, E = u Vol ~", sp.simplify(u_rad*Vol), "-> energy falls as 1/a, not beta a^2")
