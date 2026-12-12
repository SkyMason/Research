"""Finite controls for MIDPOINT.md. No inference about continuum operator domains."""
from __future__ import annotations

from fractions import Fraction as Q
from math import comb, cos, cosh, exp, expm1, factorial, floor, fsum, log, pi, sin, sqrt, tanh


def require(ok: bool) -> None:
    if not ok:
        raise AssertionError("midpoint test failed")


def close(a: float, b: float, tol: float = 1e-11) -> None:
    if abs(a - b) > tol * max(1., abs(b)):
        raise AssertionError((a, b))


def geometry() -> None:
    for eps in (Q(1, 5), Q(3, 7), Q(99, 100)):
        half = (1 - eps)/2
        star = 1 - half
        for i in range(13):
            for j in range(13 - i):
                r, l = half*i/12, half*(1 + Q(j, 12))
                x, y = l-half, r+half
                require(x+y == r+l and 0 <= x <= half <= y)
                require((y-half, x+half) == (r, l))
                rp, lp = r/star, (l-half)/star
                require(1-r-l == star*(1-rp-lp) and half/star == 1-eps/star)
                if i+j == 12:
                    require(x == half-r)
                    for n in range(33):
                        close(cos(pi*n*float(x/half)), (-1)**n*cos(pi*n*float(r/half)))


def geodesic() -> None:
    # Independent two-component solution of A.44, z=(log cosh u, tanh u).
    # With w=1-r-l, (w*u)_rl=0. Parametrize the diagonal by u=h(r)
    # and u_r+u_l=k(r). These data need no mode truncation in z.
    eps = 0.31
    half = (1-eps)/2
    h, k = (0.6, -0.24, 0.11, 0.07), (-0.1, 1.2, -0.4, 0.75)

    def integral(c: tuple[float, ...], s: float, reflection: int) -> float:
        return c[0]*s + fsum(a*reflection**n*half*sin(pi*n*s/half)/(pi*n)
                              for n, a in enumerate(c) if n)

    def val(c: tuple[float, ...], s: float, reflection: int) -> float:
        return fsum(a*reflection**n*cos(pi*n*s/half) for n, a in enumerate(c))

    def data(s: float, r: int) -> tuple[float, float, float, float]:
        v = eps+s
        u = (eps*(val(h, 0., r)+val(h, s, r))/2
             + integral(h, s, r)-eps*integral(k, s, r)/2)/v
        dh = -fsum(a*r**n*(pi*n/half)*sin(pi*n*s/half) for n, a in enumerate(h))
        du = (eps*dh/2 + val(h, s, r)-eps*val(k, s, r)/2 - u)/v
        dz1, dz2 = tanh(u)*du, du/cosh(u)**2
        close(dz1**2 + cosh(u)**2*dz2**2, du**2)
        return log(cosh(u)), tanh(u), dz1, dz2

    steps = 1024
    for j in (0, 1):
        close(data(half, 1)[j], data(half, -1)[j])
        close(data(0., -1)[j], [log(cosh(val(h, half, 1))), tanh(val(h, half, 1))][j])
        change = {}
        for r in (1, -1):
            change[r] = half/(3*steps)*fsum(
                (1 if i in (0, steps) else 4 if i % 2 else 2)*data(i*half/steps, r)[j+2]
                for i in range(steps+1))
            close(change[r], data(half, r)[j]-data(0., r)[j], 2e-10)
        close(change[1]-change[-1], data(0., -1)[j]-data(0., 1)[j], 2e-10)
        require(abs(change[1]-change[-1]) > 0.01)


def amplitudes() -> None:
    half, s, beta = 0.275, 1.1, -0.8
    for m in (1, 3, 7, 31, 127, 511):
        odd = range(1, 2*m, 2)
        hm = fsum(1/n for n in odd)
        width = {n: sqrt(1/(2*s*n)) for n in odd}
        amp = {n: sqrt(2/half)*((-1)**n-1)*width[n]*beta/2 for n in odd}
        close(fsum(x*x for x in amp.values()), beta**2*hm/(half*s))
        # PC10. Cat difference in normalized oscillator variables.
        u = {n: 1/(sqrt(n)*hm) for n in odd}
        r2 = fsum(t*t for t in u.values())
        close(r2, 1/hm)
        close(fsum(2*exp(-r2/2)*t*amp[n] for n, t in u.items()),
              -2*beta*exp(-1/(2*hm))/sqrt(half*s))
        norm_sq = 4*exp(-r2)*fsum(r2**j/factorial(j) for j in range(1, 51, 2))
        close(norm_sq, -2*expm1(-2/hm))
        # PSr5-7. The displacement uses physical positions, not amplitudes.
        a = 0.47
        shift = {n: -a*sqrt(half)/(2*sqrt(2)*beta*hm*n) for n in odd}
        close(-2*sqrt(2/half)*beta*fsum(shift.values()), a)
        close(fsum(shift[n]**2/(8*width[n]**2) for n in odd), a*a*half*s/(32*beta**2*hm))
        for size in (1, 9, 100):
            H = sqrt(size/(4*pi))
            close(fsum((2*H*sqrt(2/half)*width[n])**2 for n in odd),
                  size*hm/(pi*half*s))
    for m in range(1, 50):
        require(sum((Q(1, 2*n+1) for n in range(m, 2*m)), Q(0)) >= Q(1, 4))


def shifts_and_slices() -> None:
    # An explicit smooth step flat outside (1/4,3/4).
    def phi(x: float) -> float:
        q = floor(x)
        t = 2*(x-q)-0.5
        if t <= 0 or t >= 1:
            return q + float(t >= 1)
        return q + exp(-1/t)/(exp(-1/t)+exp(-1/(1-t)))

    for m in range(-300, 301):
        x = m/37
        close(phi(x+1), phi(x)+1)
        close(cos(pi*phi(x+1)), -cos(pi*phi(x)))
        close(sin(pi*phi(x+1)), -sin(pi*phi(x)))
        if abs(x) <= 0.25:
            require(phi(x) == 0)
    # Uniform angle limit of the return and squared sine norm in SS7-8.
    for t in (0.2, 1.7, 2.4, 5.5):
        p = [t*cos(2*pi*k/1024) for k in range(1024)]
        j0 = fsum((-t*t/4)**j/factorial(j)**2 for j in range(50))
        close(fsum(cos(z) for z in p)/len(p), j0)
        close(fsum(sin(z)**2 for z in p)/len(p),
              (1-fsum(cos(2*z) for z in p)/len(p))/2)
        require(abs(j0) < 1)
    # Parity transfer (3). Exact fraction of samples with no spectator.
    for k in range(15):
        for n in range(4*(k+1)+1, 200):
            p = n//(2*(k+1))
            require(Q(comb(n-k, p), comb(n, p)) >= 1-Q(p*k, n) >= Q(1, 2))


if __name__ == "__main__":
    geometry()
    geodesic()
    amplitudes()
    shifts_and_slices()
    print("PASS  Midpoint geometry, exact geodesic control, amplitudes, shifts and slices")
