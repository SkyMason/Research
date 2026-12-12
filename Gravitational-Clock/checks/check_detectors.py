"""Reproduce the finite controls in notes/detectors.md."""
if not __debug__:
    raise RuntimeError("Assertions must be enabled")

from fractions import Fraction as Q
from math import prod

def site(j):
    r = 1 - Q(1, (j+1)**2)
    d = 1 - r*r
    a = 1 - d/(4*r*r)
    b, c = d/8*(3/r+1/(r*r)), d/8*(-3/r+1/(r*r))
    terms = [(v*2/(1+z), (1-z)/(1+z))
             for v,z in [(a,Q(0)),(b,r),(c,-r)]]
    assert sum(v for v,z in terms) == 1
    assert sum(v/(1+z) for v,z in terms) == 1
    for n in range(1,13):
        expected = d*Q(3 if n%2 else 1,4)*r**(2*((n-1)//2))
        assert b*r**n + c*(-r)**n == expected
    assert (d*Q(3,4))**2/(1-r**4) + (d/4)**2/(1-r**4) == Q(5,8)*d/(1+r*r)
    return sum(v*w/(1+z+t) for v,z in terms for w,t in terms)

for j in (1,2,10,100,1000):
    print("site", j, "Gaussian second moment", format(float(site(j)), ".9f"))

# Positive diagonal test with a cancellation exactly at r=1/3.
# Entries 1/3 and 1 on the vacuum and the first one-quantum label.
for N in (1,3,9,27):
    vacuum_l2_sq = Q(4,3)**N
    for r in (Q(1,5), Q(1,4), Q(1,3)):
        test_l2_sq = (1/((1-r)*(1+3*r)))**N
        assert vacuum_l2_sq*test_l2_sq >= 1
        if r == Q(1,3):
            assert vacuum_l2_sq*test_l2_sq == 1
    print("pairs", N, "vacuum L2 squared", format(float(vacuum_l2_sq), ".9f"))

nodes = [Q(1,5), Q(1,4), Q(1,3)]
p = lambda z: Q(1,3)-z
assert p(nodes[-1]) == 0
weights = [(1-x*x)*prod(y*(1-x*y)/abs(x-y) for y in nodes if y!=x)
           for x in nodes]
assert abs(p(0)) <= prod(nodes)*Q(4,3) + sum(
    a*abs(p(x)) for a,x in zip(weights,nodes))
print("Exact site, vacuum, and cancellation checks passed.")
