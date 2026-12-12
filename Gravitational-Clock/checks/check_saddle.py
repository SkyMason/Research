"""Rational controls for Weyl (41), the angular certificate and the mode estimates.

The analytic contour deformations and operator domain statements are proofs
in notes/. These arithmetic checks cannot establish them on their own.
"""
from fractions import Fraction as F
from math import comb, factorial


def require(value, label):
    if not value:
        raise ArithmeticError(label)


# The elementary sign example and grid in notes/weyl.md.
lower = F(1, 81) - 162*F(3, 8)**18
diagonal_product = 324**2*F(3, 8)**25
require(lower > F(1, 100) and diagonal_product < F(1, 10000), 'lower > F(1, 100) and diagonal_product < F(1, 10000)')


class C:
    def __init__(self, x, y=0):
        self.x, self.y = F(x), F(y)
    def __add__(a, b):
        return C(a.x+b.x, a.y+b.y)
    def __sub__(a, b):
        return C(a.x-b.x, a.y-b.y)
    def __mul__(a, b):
        return C(a.x*b.x-a.y*b.y, a.x*b.y+a.y*b.x)
    def n2(a):
        return a.x**2+a.y**2
    def __truediv__(a, b):
        u = a*C(b.x, -b.y)
        return C(u.x/b.n2(), u.y/b.n2())

one, two = C(1), C(2)
def exp60(z):
    require(z.n2() < 121, 'z.n2() < 121')
    b = one
    for j in range(60, 0, -1):
        b = one+z*b/C(j)
    return C(round(b.x, 20), round(b.y, 20))

def sample(s):
    a = c+d*C(s)
    r = exp60(C(-2)*a)
    p = a*(one+r)/(one-r)
    pp = d*d*(one/(a*a)+(one-two*p)*C(4)*r/((one-r)*(one-r)))
    x = a.x/(-a.y)
    require(0 < x < F(2, 3) and r.n2() < F(1, 20)**2, '0 < x < F(2, 3) and r.n2() < F(1, 20)**2')
    angle = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(45))
    power, log_im = one, F(0)
    for j in range(1, 11):
        power = power*r
        log_im -= power.y/j
    X_im = a.y+F("3.14159265359")-angle+log_im
    return X_im, X_im-p.y, pp.y

c, d = C("2.25073", "-4.21239"), C("0.4", -1)
e, f = exp60(c), exp60(C(-1)*c)
require(((e-f)/two+c).n2() < F(2, 10**5)**2, '((e-f)/two+c).n2() < F(2, 10**5)**2')
require(((e+f)/two+one).n2() > 16, '((e+f)/two+one).n2() > 16')
require(sample(F(-8, 5))[0] > F("0.01"), 'sample(F(-8, 5))[0] > F("0.01")')
require(sample(F(-3, 2))[0] < F("-0.08"), 'sample(F(-3, 2))[0] < F("-0.08")')
require(F("2.549") < sample(0)[1] < F("2.550"), 'F("2.549") < sample(0)[1] < F("2.550")')
require(min(sample(F(k, 50))[1] for k in range(-80, -24)) > F("2.60"), 'min(sample(F(k, 50))[1] for k in range(-80, -24)) > F("2.60")')
require(min(sample(F(k, 50))[2] for k in range(-25, 26)) > F("0.12"), 'min(sample(F(k, 50))[2] for k in range(-25, 26)) > F("0.12")')


def atan_lower(x):
    """Last term is negative. The next term bounds the error."""
    require(0 <= x < 1, "arctan range")
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(50))


def atan_upper(x):
    return atan_lower(x) + x**101/101


def exp_lower(x):
    require(x > 0, "exponential range")
    return sum(x**j/factorial(j) for j in range(51))


def contour_constants():
    # Machin's identity constrains the value used by the grid evaluation.
    lo = 16*atan_lower(F(1, 5)) - 4*atan_upper(F(1, 239))
    hi = 16*atan_upper(F(1, 5)) - 4*atan_lower(F(1, 239))
    pi0 = F("3.14159265359")
    require(pi0-F(1, 10**12) < lo < hi < pi0+F(1, 10**12), "pi")
    require(F(11**61, factorial(61))/(1-F(11, 62)) < F(1, 10**20), "exp60")
    require(F(2, 3)**91/91 < F(1, 10**15), "arctan remainder")
    require(F(1, 20)**11/(11*(1-F(1, 20))) < F(1, 10**15), "log remainder")

    # sup |coth a| <= coth(Re a), |sinh a| >= sinh(Re a).
    eps = F(1, 10**5)
    d_abs = F("1.08")
    require(d.n2() < d_abs**2, "ray direction")
    ev = exp_lower(F("2.05"))
    inv2 = 4/(ev-1/ev)**2
    coth = (ev**2+1)/(ev**2-1)
    a_upper = F("5.5")
    p_upper = a_upper*coth
    dp_upper = coth+a_upper*inv2
    h3 = F(2, 4**3)+2*dp_upper*inv2+2*(1+2*p_upper)*coth*inv2
    require(d_abs**3*h3 < 4, "third derivative at the saddle")
    require(F(".12")-4*(F(1, 100)+eps) > F(".07"), "second derivative margin")
    ev = exp_lower(F("1.61"))
    h1 = F(1, 3)+F("4.3")*4/(ev-1/ev)**2
    require(d_abs*h1 < 2, "entry ray derivative")
    require(F("2.60")-2*(F(1, 100)+eps) > F("2.57"), "entry ray margin")

    # Far side of (41). The arctangent there is pi/2 - atan(u/v).
    umin, umax = F("2.45072"), F("2.45074")
    vmin, vmax = F("4.71238"), F("4.71240")
    require(umax**2+vmax**2 < F("5.32")**2, "half ray modulus")
    lower_h = lo - atan_upper(umax/vmin) - (1+2*F("5.32"))/(exp_lower(2*umin)-1)
    require(lower_h > F("2.57"), "outgoing ray margin")
    require(F("1.92")*F("2.8")+F(".918")*lo/2 > F("6.8"), "early root bound")
    require(F("2.612")*(exp60(C("3.302")).x+1+eps) /
            (exp60(C("3.302")).x-1+eps) > F("2.80"), "first lower root")
    require(5*lo/2-2*atan_upper(F(2, 5)) > F("7.09"), "large ray")
    require(exp_lower(F(2, 5)*lo+F(".87")) > F(100, 13), "ray minimum q > .87")
    require(F("7.09")-F(".13")/F(".4") > F("6.75"), "large ray damping")
    require(lo/2+2*F("2.548") > F("6.66"), "kappa lower")
    require(hi/2+2*F("2.551") < F("6.68"), "kappa upper")
    require(F("6.68")-lo < F("3.54"), "pointwise threshold")
    print("PASS  sign test and saddle bounds, including the grid, ray and kappa")


def angular_certificate():
    # Polynomial p(t) and its Bernstein coefficients from Lemma 3.
    term = [F(1)]
    coeff = [F(1)]+[F(0)]*10
    for j in range(1, 11):
        term = [-F(25, 4*j*(j+1))*(a-F(j*j, 9)*b)
                for a, b in zip(term+[0], [0]+term)]
        for k, value in enumerate(term):
            coeff[k] += value
    bounds = (-131, -136, -142, -148, -153, -159, -165, -169, -173, -174, -170)
    for k, bound in enumerate(bounds):
        beta = sum(coeff[j]*F(comb(k, j), comb(10, j)) for j in range(k+1))
        require(1000*beta <= bound, f"Bernstein coefficient {k}")
    # Verify the finite sum independently with a three-term recurrence.
    for n in range(3, 41):
        x = 1-F(25, 2*n*n)
        leg = [F(1), x]
        for j in range(1, n-1):
            leg.append(((2*j+1)*x*leg[-1]-j*leg[-2])/(j+1))
        total = sum((2*j+1)*p for j, p in enumerate(leg))/n**2
        upper = sum(p*F(9, n*n)**j for j, p in enumerate(coeff))
        require(total <= upper <= -F(131, 1000), f"harmonic degree {n-1}")
    require(-F(131, 1000)+F(2, 199) < -F(1, 10), "mode perturbation")
    sigma, power = F(25, 16), F(11, 4)
    require(sigma > F(3, 2) and power*(5-2*sigma) > 5, "block convergence")
    require(power*3 > 7 and power < 3, "Shale sum and initial time")
    print("PASS  11 Bernstein coefficients, 38 harmonic sums and nested-mode exponents")


if __name__ == "__main__":
    contour_constants()
    angular_certificate()
