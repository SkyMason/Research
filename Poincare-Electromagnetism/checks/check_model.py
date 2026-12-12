"""Offline algebra and numerical controls for Zenodo 24616012, pp. 1–3, 26."""

import math
import unittest
from fractions import Fraction as Q


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def scale(s, v):
    return tuple(s * x for x in v)


CYCLIC = ((0, 1, 2), (1, 2, 0), (2, 0, 1))
BASIS = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def cross(a, b):
    return tuple(a[j] * b[k] - a[k] * b[j] for _, j, k in CYCLIC)


def multiply(q, r):
    """Hamilton product in (real, i, j, k) coordinates."""
    a, x, y, z = q
    b, u, v, w = r
    return (a*b - x*u - y*v - z*w, a*u + x*b + y*w - z*v,
            a*v + y*b + z*u - x*w, a*w + z*b + x*v - y*u)


def bracket(j, k, radius):
    """Imaginary part of [e_j, e_k]/R in the orthonormal frame."""
    a, b = (0, *BASIS[j]), (0, *BASIS[k])
    ab, ba = multiply(a, b), multiply(b, a)
    return tuple((ab[i] - ba[i]) / radius for i in (1, 2, 3))


def curl(v, radius):
    # d(v-flat)(X_j, X_k) for spatially constant frame components.
    return tuple(-dot(v, bracket(j, k, radius)) for _, j, k in CYCLIC)


class ModelChecks(unittest.TestCase):
    def test_frame_and_divergence(self):
        radius = Q(7, 3)
        for i, axis in enumerate(BASIS):
            self.assertEqual(curl(axis, radius), scale(-2 / radius, axis))
            # div X_i = -trace(ad X_i) for the invariant volume.
            self.assertEqual(-sum(bracket(i, j, radius)[j] for j in range(3)), 0)
        # A sample left action commutes with the frame's right multiplications.
        h = (Q(1, 2),) * 4
        q = (Q(3, 5), Q(4, 5), 0, 0)
        for axis in BASIS:
            e = (0, *axis)
            self.assertEqual(multiply(multiply(h, q), e), multiply(h, multiply(q, e)))

    def test_curl_equations_and_reversed_frequency(self):
        radius, c, amplitude = Q(13, 5), Q(7, 4), Q(9, 2)
        omega = 2 * c / radius
        # Rational unit-circle points, with independent time derivatives.
        for t in (Q(0), Q(1, 2), Q(-3, 7), Q(2)):
            x, y = (1 - t*t) / (1 + t*t), 2*t / (1 + t*t)
            electric = scale(amplitude, (x, y, 0))
            magnetic = scale(amplitude / c, (y, -x, 0))
            de = scale(amplitude * omega, (-y, x, 0))
            db = scale(amplitude * omega / c, (x, y, 0))
            self.assertEqual(curl(electric, radius), scale(-1, db))
            self.assertEqual(curl(magnetic, radius), scale(1 / c**2, de))
            self.assertNotEqual(curl(electric, radius), db)

    def test_null_field_flux_stress_and_scaling(self):
        # Use epsilon_0 = c = 1. The expected spatial stress is diag(0,0,u).
        for amplitude in (Q(1), Q(11, 7)):
            e = scale(amplitude, (Q(3, 5), Q(4, 5), 0))
            b = scale(amplitude, (Q(4, 5), Q(-3, 5), 0))
            u = (dot(e, e) + dot(b, b)) / 2
            self.assertEqual(dot(e, b), 0)
            self.assertEqual(dot(e, e), dot(b, b))
            self.assertEqual(u, amplitude**2)
            self.assertEqual(cross(e, b), (0, 0, -u))
            stress = [[u * (i == j) - e[i]*e[j] - b[i]*b[j]
                       for j in range(3)] for i in range(3)]
            self.assertEqual(stress, [[0, 0, 0], [0, 0, 0], [0, 0, u]])
            self.assertEqual(sum(stress[i][i] for i in range(3)) - u, 0)

    def test_period_and_antipode(self):
        radius, c = 2.3, 7.1
        period = 2 * math.pi / (2 * c / radius)
        angle = -c * period / radius
        self.assertAlmostEqual(math.cos(angle), -1)
        self.assertAlmostEqual(math.sin(angle), 0)
        self.assertAlmostEqual(math.cos(angle / 2), 0)

    def test_fluid_and_bounce(self):
        # E = beta*a^2, V = volume_factor*a^3. Their constants cancel in p/u.
        c, k, beta, volume_factor = Q(3), Q(5, 2), Q(7), Q(2, 5)
        for t in (Q(-2), Q(0), Q(3, 2)):
            a, da = c**2 / k + k*t*t / 4, k*t / 2
            self.assertEqual(da**2 + c**2, k*a)
            u = beta * a**2 / (volume_factor * a**3)
            p = -(2 * beta * a) / (3 * volume_factor * a**2)
            self.assertEqual(p / u, Q(-2, 3))
            self.assertEqual(-u + 3*p, -3*u)
            self.assertNotEqual(p, u / 3)

    def test_page_two_scales(self):
        # Compare at the precision printed in the table. These are input values.
        mec2_mev, inverse_alpha = 0.51099895069, 137.035999177
        h, c, ev_joule = 6.62607015e-34, 299792458, 1.602176634e-19
        energy_mev = 120 * mec2_mev * inverse_alpha / math.pi**2
        radius_m = h * c / (math.pi * energy_mev * 1e6 * ev_joule)
        self.assertAlmostEqual(energy_mev, 851.404967499694, delta=1e-12)
        self.assertAlmostEqual(radius_m * 1e15, 0.46353260, delta=5e-9)
        self.assertAlmostEqual((2*c / radius_m) / 1e24, 1.29351185, delta=5e-9)
        self.assertAlmostEqual((math.pi**2 * radius_m**3 / 60) / 1e-47,
                               1.63828462, delta=5e-9)


if __name__ == "__main__":
    unittest.main(verbosity=2)
