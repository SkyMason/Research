"""Reproduction of isolated-pair tests for DOI 10.5281/zenodo.24653684.

Run python3 check_sine.py. Only the standard library is required.
The first test is a rational certificate. The pair table is floating point.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import comb, cos, factorial, pi, sin, sqrt, tanh


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


# Rational bounds for K=1, epsilon=1/5, v1=3/5 and v2=1.
EPS = F(1, 5)
D = 1 - EPS
PI0 = F(3141592653589793, 10**15)
GRID = 10**10


def check_pi():
    """Bracket pi by Machin's identity and alternating series."""
    def arc(n):
        terms = [F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(17)]
        return sum(terms[:16]), sum(terms)

    a, b = arc(5)
    c, d = arc(239)
    require(PI0 < 16*a-4*d <= 16*b-4*c < PI0+F(1, 10**15),
            "invalid pi bound")
    require(F(7**51, factorial(51)) < F(1, 10**20), "Taylor bound")


@lru_cache(maxsize=None)
def rounded_velocity(n, t):
    """Approximate (sin(n*pi*t/D)/(EPS+t))' by a rational grid value."""
    k = n*PI0/D
    x = k*t
    v = EPS+t
    require(n in (1, 2) and 0 <= x < 7, "Taylor range")
    # Common denominator 50! * denominator(x)^50 for both Taylor polynomials.
    a, b = x.numerator, x.denominator
    den = factorial(50)*b**50
    num_sin = num_cos = 0
    for j in range(51):
        coefficient = (-1)**(j//2)*(factorial(50)//factorial(j))
        term = coefficient*a**j*b**(50-j)
        if j % 2:
            num_sin += term
        else:
            num_cos += term
    velocity = (k*num_cos/v - num_sin/v**2)/den
    return F((velocity*GRID).__floor__(), GRID)


def derivative_bound(n, r):
    # Leibniz rule for the derivative of order r+1 of sin(k*t)/(EPS+t).
    return sum(comb(r+1, j)*(4*n)**j*factorial(r+1-j)*5**(r+2-j)
               for j in range(r+2))


def rational_gram(length, panels):
    require(panels % 2 == 0, "Simpson panels")
    step = length/panels
    rows = []
    for j in range(panels+1):
        t = step*j
        weight = 1 if j in (0, panels) else (4 if j % 2 else 2)
        rows.append([weight*(EPS+t)/D, rounded_velocity(1, t),
                     rounded_velocity(2, t)])

    def entry(m, n):
        def product_bound(r):
            return sum(comb(r, j)*derivative_bound(m, j)*derivative_bound(n, r-j)
                       for j in range(r+1))

        value = step*sum(row[0]*row[m]*row[n] for row in rows)/3
        fourth = (product_bound(4)+4*product_bound(3))/D
        # The exact velocity has magnitude <=65 and error <=2/GRID.
        # Integrated error <= length/D * (130 + 2/GRID) * 2/GRID.
        error = length*step**4*fourth/180 + F(1, 10**7)
        require(value > error, "entry positivity used below")
        return value-error, value+error

    return entry(1, 1), entry(1, 2), entry(2, 2)


def certify_first_pair():
    check_pi()
    x = rational_gram(F(2, 5), 128)
    y = rational_gram(F(4, 5), 256)

    def det_bounds(h):
        return (h[0][0]*h[2][0]-h[1][1]**2,
                h[0][1]*h[2][1]-h[1][0]**2)

    dx, dy = det_bounds(x), det_bounds(y)
    cross = x[0][0]*y[2][0] + x[2][0]*y[0][0] - 2*x[1][1]*y[1][1]
    # At s_cell <= 2 the magnitude of Omega_12 is <= 10/(3*pi) < 10/9.
    require(min(dx[0], dy[0]) > (4*F(10, 9))**2, "frequency > 4")
    aspect_min = F(7, 4)
    require(cross > 0 and
            cross**2 > (aspect_min + 1/aspect_min)**2*dx[1]*dy[1],
            "aspect bound")
    # exp(4) > 19 gives tanh(omega/2) > 9/10 for omega >= 4.
    require(sum(F(4**j, factorial(j)) for j in range(4)) > 19, "exp(4)")
    lower = aspect_min*F(9, 10)**2
    require(lower > 1, "Hardy threshold")
    print(f"Rational certificate for s_cell <= 2 and K = 1: Delta > {lower} > 1")


def gram(m, cut, panels):
    h = (cut-0.2)/panels
    k, l = m*pi/0.8, (m+1)*pi/0.8
    xx = xy = yy = 0.0
    for j in range(panels+1):
        t = h*j
        v = 0.2+t
        a = (k*cos(k*t)-sin(k*t)/v)/v
        b = (l*cos(l*t)-sin(l*t)/v)/v
        w = (1 if j in (0, panels) else (4 if j % 2 else 2))*v
        xx += w*a*a
        xy += w*a*b
        yy += w*b*b
    return tuple(entry*h/(3*0.8) for entry in (xx, xy, yy))


def pair(m, area, panels):
    x, y = gram(m, 0.6, panels), gram(m, 1.0, panels)
    omega = area/(4*pi)*8*m*(m+1)/(0.8*(2*m+1))
    dx, dy = (h[0]*h[2]-h[1]**2 for h in (x, y))
    w1, w2 = sqrt(dx)/omega, sqrt(dy)/omega
    trace = (x[0]*y[2]+x[2]*y[0]-2*x[1]*y[1])/sqrt(dx*dy)
    aspect = (trace+sqrt(trace**2-4))/2
    return w1, w2, aspect, aspect*tanh(w1/2)*tanh(w2/2)


def print_table():
    rows = [(1, 0.1812), (9, 1.6545), (39, 1.8044), (79, 1.8134),
            (159, 1.8180)]
    print("Floating point Table 2, s_cell = 50")
    print("  m      omega1       omega2       aspect        Delta")
    for m, target in rows:
        coarse = pair(m, 50, 32768)
        fine = pair(m, 50, 65536)
        require(max(abs(a-b) for a, b in zip(coarse, fine)) < 2e-7,
                "mesh refinement")
        require(abs(fine[-1]-target) < 5.1e-5, "printed Table 2 value")
        print(f"{m:3d}" + "".join(f"{v:13.7f}" for v in fine))
    for area in (0.5, 2, 25):
        print(f"K=1, s_cell={area}, Delta={pair(1, area, 8192)[-1]:.8f}")


if __name__ == "__main__":
    certify_first_pair()
    print_table()
