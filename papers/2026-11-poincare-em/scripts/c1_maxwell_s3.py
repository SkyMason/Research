"""C1 check: the null source-free Maxwell field on S^3/I* (binary icosahedral quotient).

Derivation check, not a published result. Uses only sympy and numpy, no network.
Coordinates: Hopf coordinates on the round 3-sphere of radius R in R^4 = H (quaternions),
q = cos(chi) e^{i theta} + sin(chi) e^{i phi} j, the same chart the paper uses on its p.2.
Frame: X_a(q) = q e_a / R with (e1,e2,e3) = (i,j,k) (right multiplication, left invariant).
"""
import itertools
import numpy as np
import sympy as sp

chi, th, ph = sp.symbols('chi theta phi', real=True)
R, c, A, t = sp.symbols('R c A t', positive=True)
U = [chi, th, ph]

def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return [a0*b0 - a1*b1 - a2*b2 - a3*b3,
            a0*b1 + a1*b0 + a2*b3 - a3*b2,
            a0*b2 - a1*b3 + a2*b0 + a3*b1,
            a0*b3 + a1*b2 - a2*b1 + a3*b0]

Y = sp.Matrix([R*sp.cos(chi)*sp.cos(th), R*sp.cos(chi)*sp.sin(th),
               R*sp.sin(chi)*sp.cos(ph), R*sp.sin(chi)*sp.sin(ph)])
J = Y.jacobian(U)
g = sp.simplify(J.T*J)
ginv = g.inv()
sqrtg = R**3*sp.cos(chi)*sp.sin(chi)  # valid on 0 < chi < pi/2
assert sp.simplify(sqrtg**2 - g.det()) == 0
print("metric g =", g.tolist())

units = {1: [0, 1, 0, 0], 2: [0, 0, 1, 0], 3: [0, 0, 0, 1]}
X = {}
for a, e in units.items():
    v4 = sp.Matrix(qmul(list(Y), e))/R
    comp = sp.simplify(ginv*J.T*v4)
    assert sp.simplify(J*comp - v4) == sp.zeros(4, 1), "X_a not tangent"
    X[a] = comp

def lower(V):
    return g*V

def curl_coord(V):
    Vf = lower(V)
    out = []
    for i in range(3):
        s = 0
        for j, k in itertools.permutations(range(3), 2):
            if len({i, j, k}) < 3:
                continue
            s += sp.LeviCivita(i, j, k)*sp.diff(Vf[k], U[j])
        out.append(s/sqrtg)
    return sp.Matrix(out)

def div(V):
    return sp.simplify(sum(sp.diff(sqrtg*V[i], U[i]) for i in range(3))/sqrtg)

def dot(V, W):
    return sp.simplify((V.T*g*W)[0])

# orientation of the frame (X1,X2,X3) relative to (d_chi, d_theta, d_phi)
detF = sp.simplify(sp.Matrix.hstack(X[1], X[2], X[3]).det()*sqrtg)
o = sp.sign(sp.simplify(detF))
print("det of frame in coordinate orientation, times sqrt(g):", detF, "-> sign", o)

print("\nOrthonormality g(X_a,X_b):")
print([[dot(X[a], X[b]) for b in (1, 2, 3)] for a in (1, 2, 3)])

print("\nDivergence and curl of the frame (curl taken in the frame orientation X1,X2,X3):")
for a in (1, 2, 3):
    cu = sp.simplify(o*curl_coord(X[a]))
    lam = sp.simplify(dot(cu, X[a]))
    resid = sp.simplify(cu - lam*X[a])
    print(f" X{a}: div = {div(X[a])}, curl X{a} = ({lam}) X{a}, residual zero: {resid == sp.zeros(3,1)}")

print("\nLie brackets [X_a, X_b] expressed in the frame:")
def bracket(V, W):
    return sp.Matrix([sum(V[j]*sp.diff(W[i], U[j]) - W[j]*sp.diff(V[i], U[j]) for j in range(3)) for i in range(3)])
for a, b in [(1, 2), (2, 3), (3, 1)]:
    br = bracket(X[a], X[b])
    coeffs = [sp.simplify(dot(br, X[k])) for k in (1, 2, 3)]
    print(f" [X{a},X{b}] frame coefficients = {coeffs}")

print("\nMaxwell check with tau = omega t, omega = 2c/R:")
omega = 2*c/R
tau = omega*t
E = A*(sp.cos(tau)*X[1] + sp.sin(tau)*X[2])
cB = A*(sp.sin(tau)*X[1] - sp.cos(tau)*X[2])
B = cB/c
curl = lambda V: o*curl_coord(V)
checks = {
    "div E": div(E),
    "div B": div(B),
    "curl E + dB/dt": sp.simplify(curl(E) + sp.diff(B, t)),
    "curl B - c^-2 dE/dt": sp.simplify(curl(B) - sp.diff(E, t)/c**2),
}
for k, v in checks.items():
    print(f" {k}: {v if not isinstance(v, sp.MatrixBase) else v.T}")
print(" E.B =", dot(E, B), "; |E|^2 - c^2|B|^2 =", sp.simplify(dot(E, E) - c**2*dot(B, B)), "; |E|^2 =", sp.simplify(dot(E, E)))

w = sp.symbols('w', positive=True)
E2 = A*(sp.cos(w*t)*X[1] + sp.sin(w*t)*X[2])
B2 = A*(sp.sin(w*t)*X[1] - sp.cos(w*t)*X[2])/c
r = sp.simplify(curl(E2) + sp.diff(B2, t))
print(" Faraday residual for general omega w (component along X1 at t=0):", sp.simplify(dot(r.subs(t, 0), X[1])), "-> zero only for w = 2c/R")

print("\nPoynting direction: E x B along X3 (frame cross product, orientation X1,X2,X3):")
Ef = sp.Matrix([sp.cos(tau), sp.sin(tau), 0])*A
Bf = sp.Matrix([sp.sin(tau), -sp.cos(tau), 0])*A/c
print(" E x B =", sp.simplify(Ef.cross(Bf)).T, "(so S = eps0 c^2 E x B = -c u X3 with u = eps0 A^2)")

print("\nStress tensor of this field in the orthonormal frame (pressure tensor P_ij = -sigma_ij):")
eps0, tt = sp.symbols('epsilon_0 tau_')
Ev = sp.Matrix([sp.cos(tt), sp.sin(tt), 0])*A
cBv = sp.Matrix([sp.sin(tt), -sp.cos(tt), 0])*A
u = sp.Rational(1, 2)*eps0*(Ev.dot(Ev) + cBv.dot(cBv))
sigma = eps0*(Ev*Ev.T + cBv*cBv.T) - u*sp.eye(3)
P = sp.simplify(-sigma)
print(" u =", sp.simplify(u), "; P_ij =", P.tolist(), "; mean pressure / u =", sp.simplify(P.trace()/3/u))

# ---------- numeric part: the binary icosahedral group I* ----------
print("\nBinary icosahedral group I*:")
phi_g = (1 + 5**0.5)/2
def nq(a, b):
    return np.array(qmul(list(a), list(b)), dtype=float)
gens = [np.array([0.5, 0.5, 0.5, 0.5]), np.array([phi_g, 1/phi_g, 0, 1])/2]
assert all(abs(np.linalg.norm(x) - 1) < 1e-12 for x in gens)
group = [np.array([1.0, 0, 0, 0])]
key = lambda x: tuple(np.round(x, 9) + 0.0)
seen = {key(group[0])}
frontier = list(group)
while frontier and len(group) < 1000:
    new = []
    for x in frontier:
        for s in gens:
            y = nq(x, s)
            if key(y) not in seen:
                seen.add(key(y)); group.append(y); new.append(y)
    frontier = new
print(" order of generated group:", len(group))
print(" -1 in group:", key(np.array([-1.0, 0, 0, 0])) in seen)
rng = np.random.default_rng(0)
q = rng.normal(size=4); q /= np.linalg.norm(q)
fixed = sum(1 for h in group if np.allclose(nq(h, q), q))
print(" elements fixing a random point under left multiplication (free action needs 1):", fixed)
err = 0.0
for h in group:
    for e in units.values():
        lhs = nq(nq(h, q), e)          # X_a(hq) * R
        rhs = nq(h, nq(q, e))          # (L_h)_* X_a(q) * R
        err = max(err, np.abs(lhs - rhs).max())
print(" max |X_a(hq) - h X_a(q)| over I* and a=1,2,3:", err)

# ---------- constants (CODATA 2022 inputs as the paper states them on p.2) ----------
print("\nNumbers on the paper's p.2 recomputed:")
h_SI = 6.62607015e-34; c_SI = 299792458.0; e_SI = 1.602176634e-19
hbar = h_SI/(2*np.pi)
mec2 = 0.51099895069            # MeV
alpha = 1/137.035999177
Estar = 120*mec2/(alpha*np.pi**2)
hbarc_MeVfm = hbar*c_SI/e_SI/1e6*1e15
Rfm = 2*hbarc_MeVfm/Estar
Rm = Rfm*1e-15
om = 2*c_SI/Rm
Vol = 2*np.pi**2*Rm**3/120
print(f" E* = {Estar:.12f} MeV   (paper: 851.404967499694 MeV)")
print(f" R  = {Rfm:.8f} fm       (paper: 0.46353260 fm)")
print(f" omega = {om:.8e} s^-1 (paper: 1.29351185e24 s^-1)")
print(f" Vol = {Vol:.8e} m^3   (paper: 1.63828462e-47 m^3)")
print(f" hbar*omega / E* = {hbar*om/(Estar*1e6*e_SI):.12f}")
print(" E_n / (hbar omega) = n/(n-1):", {n: str(sp.Rational(n, n-1)) for n in range(2, 7)})
