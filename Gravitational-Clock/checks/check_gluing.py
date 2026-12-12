"""Reproduce the finite controls in notes/gluing.md."""
if not __debug__:
    raise RuntimeError("Assertions must be enabled")

from math import exp, fsum, sin, sinh, sqrt
from statistics import NormalDist

kappa, r, j = 0.25, 0.75, 0.8
a, b = sqrt((1+r)/2), sqrt((1-r)/2)
target = exp(-j*j)*(sinh(kappa*j*j)-sinh(kappa*r*j*j))
print("target", format(target, ".9f"))
print("d  response   second_moment  dyadic_sum_15")
for d in [4, 16, 64, 256]:
    u = [NormalDist().inv_cdf((p+0.5)/d) for p in range(d)]
    e = 1/d
    means = [sqrt(kappa)*(a*x+b*y) for x in u for y in u]
    assert all(abs((1-e)*t - e*(d-1)*t) < 1e-12 for t in means)
    def response(jj):
        damp = (1-e)*exp(-(1-kappa)*jj*jj/2)
        v = [damp*sin(jj*t) - e*sin(jj*(d-1)*t) for t in means]
        return fsum(x*(x-v[i//d*d+d-1-i%d]) for i,x in enumerate(v))/len(v)
    second = (1-e)*(1-kappa)+(d-1)*fsum(t*t for t in means)/len(means)
    total = fsum(abs(response(j/2**i))/(j/2**i)**2 for i in range(15))
    assert total <= 4*second + 1e-12
    print(d, format(response(j), ".9f"), format(second, ".6f"), format(total, ".6f"))
for b in [2, 10, 100, 1000]:
    l = b**3
    t = (2*b/l)/(1+sqrt(1-2*b/l))
    assert abs(b/4 + l*(-2*t+t*t)/8) < 1e-10
    print("b", b, "HS_squared/gap_squared", format(l*t*t/2, ".7f"),
          "trace_norm/gap", format(l*t, ".7f"))
from fractions import Fraction
from math import exp, pi, log
from cmath import cosh, tanh
gap = Fraction(351-2*4*93-16,640*17)
assert gap == Fraction(-409,10880) and gap < Fraction(-1,100)
lo, hi = 1.0, 2.0
for _ in range(60):
    a = (lo+hi)/2
    if exp(a) < 1+a+a*a:
        lo = a
    else:
        hi = a
critical = (1/(1+a)-exp(-a))/(1-exp(-a))
assert 0.22983 < critical < 0.22984
print("flux gap", gap, "threshold", format(critical, ".9f"))
# alpha=1, tagged formula (K) uses the preceding strip argument.
for d in [0.1, 0.01, 0.001]:
    z = pi*(-d+1j*(1-d))/2
    log_scaled = log(d*pi/(sqrt(2)*abs(cosh(z)))) - (1+tanh(z).real)/2
    print("d", d, "log(d*abs(transform))", format(log_scaled, ".5f"))
