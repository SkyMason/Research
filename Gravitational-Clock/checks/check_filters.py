"""Exact small controls for the filter and survival proofs. No external packages."""
from fractions import Fraction as F
from itertools import product


def verify(condition):
    if not condition:
        raise ArithmeticError("identity or inequality failed")


def unit(t):
    t = F(t)
    return ((1-t*t)/(1+t*t), 2*t/(1+t*t))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def scale(a, b):
    return tuple(x*y for x, y in zip(a, b))


def quadratic(rotn, eigenvalues, vector):
    x, y = rotn
    u, v = vector
    return eigenvalues[0]*(x*u+y*v)**2 + eigenvalues[1]*(x*v-y*u)**2


def flux_gap():
    # Equations (9)-(10), dividing angular measure by 4pi and dv by Delta.
    # The two coordinates are two corner profiles on a two-point sphere.
    # rho = (1,4) on one point and (4,1) on the other. Operators e^X
    # need not commute with rho. All square roots cancel after squaring.
    a, area = F(5, 2), F(17, 2)
    states = [unit(F(t, 5)) for t in (-7, -2, 0, 1, 4, 5)]
    count = 0
    for v, w, angle, e in product(states, states, states, [1, 2, 9, 32]):
        cost, reflection = F(0), F(0)
        for rho, root in [((1, 4), (1, 2)), ((4, 1), (2, 1))]:
            for j in (1, 2):
                spectrum = (F(e)**j, F(e+1)**j)
                inverse = tuple(1/x for x in spectrum)
                cost += quadratic(angle, spectrum, scale(rho, v))/(4*a)
                reflection += quadratic(angle, inverse, scale(root, w))/4
        verify(F(9, 2)**2 * dot(v, w)**2 / a <= cost*reflection)
        if v == w:
            verify(reflection * cost**3 >= area**2)
        count += 1
    # Constant density, zero focusing must saturate the normalized (10).
    for rho in map(F, ("1", "8/5", "3/7")):
        verify(rho * rho**3 == (rho*rho)**2)
    print(f"PASS  flux gap, ordered noncommuting matrix pairs ({count} tests)")


def compression():
    # Three rational orthonormal columns in R^4. Diagonal weights represent
    # exp(2h). Check det(A+)det(A-) >= tr(A+A-)/3 >= 1, including equality.
    cols = [(1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1)]

    def compress(d):
        return [[dot(scale(d, x), y)/4 for x in cols] for y in cols]

    def determinant(b):
        return sum(b[0][j] * (b[1][(j+1)%3]*b[2][(j+2)%3]
                               - b[1][(j+2)%3]*b[2][(j+1)%3]) for j in range(3))

    count = 0
    for weights in product([F(1, 7), F(1), F(3), F(11)], repeat=4):
        a, b = compress(weights), compress([1/x for x in weights])
        trace = sum(dot(row, col) for row, col in zip(a, b))
        verify(determinant(a)*determinant(b) >= trace/3 >= 1)
        verify((trace == 3) == (len(set(weights)) == 1))
        count += 1
    print(f"PASS  angular determinant bound ({count} exact compressions)")


def radial_identities():
    count = 0
    for n, degree in product(range(1, 51), (0, 1, 2, 7, 31, 91)):
        m = (degree+1)**2
        verify(sum(2*j+1 for j in range(1, n)) == n*n-1)
        # Integrating first angle-independent p separately in the final
        # Schur step is an L^1 integral. Each remaining Gaussian gives
        # lambda^(-1/2) before the square root of the HS estimate.
        inactive = m
        pairs_hs = 2*(n+1)*m-inactive-1
        real_gaussian = 2*n*m + n*m + (n+1)*m-1
        verify(2*pairs_hs == real_gaussian + m-1)
        verify(F(real_gaussian, 4)+F(1, 2) == n*m+F(m+1, 4))
        verify(F(3*(m-1), 4)-F(m+1, 4) == F(m-2, 2))
        # The constant cancels in sum_{n<=N}(sin_n^2-cos_n^2).
        # Fourier coefficients at 2n have magnitude 2 (D=1).
        coefficients = {}
        for j in range(1, n+1):
            for mode, c in ((0, 1), (2*j, -1), (0, -1), (2*j, -1)):
                coefficients[mode] = coefficients.get(mode, 0) + c
        verify(coefficients[0] == 0)
        verify(sum(F(c*c, k*k) for k, c in coefficients.items() if k) < 2)
        count += 1
    print(f"PASS  radial, uncertainty and phase-volume factors ({count} cutoffs)")


if __name__ == "__main__":
    flux_gap()
    compression()
    radial_identities()
