# Referee notes: "The Intrinsic Geometry of Electromagnetism is the Poincaré Homology Sphere"

Paper: Anonymous, Zenodo, version 1, 2026-11-28, CC BY 4.0, https://doi.org/10.5281/zenodo.24616012.

These notes take seven problems raised in a referee-style review of the preprint, re-check each one against the paper text and primary sources, and test the math with scripts. Full detail is in [notes.md](notes.md). Sources are in [references.md](references.md). Scripts and their recorded outputs are in [scripts/](scripts/).

These notes are separate from [Can light circulate on the Poincaré homology sphere?](../../Poincare-Electromagnetism/README.md). That investigation checks the Maxwell field, the closed energy paths, and why a classical Maxwell stress tensor cannot be the paper's cosmological fluid. It already uses p = -(2/3) u. The column "Off-repo draft" compares these notes with a referee checklist that is not in this repository. It does not refer to that investigation. These notes add the mass table, the CMB ratio, the Riemann-hypothesis section, and a verdict on each of the seven problems.

## Summary

- The central theorem (C1) is correct. A null, source-free Maxwell field with omega = 2c/R exists on S^3/I*. Our script confirms all four Maxwell equations, the null condition, and the paper's printed numbers. The result is not new: the curl spectrum of spherical space forms, which gives these frequencies, is in Bär (2019). The same field exists on S^3 and on every left quotient S^3/Gamma, so it does not select I*.
- The physical claims need extra assumptions that the theorem does not supply: the energy levels are set by hand, the particle-mass inputs x are chosen per particle, the cosmological fluid is assumed, and the CMB value is matched in kelvin by definition.
- The cosmology section is internally consistent. An off-repo draft checklist said otherwise; that was wrong.

## Per-problem verdicts

| # | Problem | Paper page | Verdict | Off-repo draft |
|---|---------|-----------|---------|--------------------|
| 1 | C1 null Maxwell field on S^3/I*, omega = 2c/R | p.1 | Not a problem (correct, not new) | Right |
| 2 | C2 "physically existing" space | p.1, p.3 | Fatal as stated | Right, but the dodecahedral limit is from Planck 2013, not Planck 2015 |
| 3 | Energy levels E_n set by hand | p.1, p.2 | Fatal for "E_n is derived" | Right; added: E_n/(hbar omega) = n/(n-1) is not an integer for n >= 3 |
| 4 | C3 particle masses | p.2 | Fatal | Right; corrected: neutrino values do not conflict with KATRIN, they have no measured target; added: 15 rows use x < -1, outside the paper's own "x > 0" |
| 5 | C4 bounce cosmology | pp.3-4 | Internal: not a problem. Link to EM: unsupported | **Wrong**: the paper uses p = -(2/3)u, not -u/3 |
| 6 | C6 CMB temperature from zeta zeros | p.16 | Fatal | Right (2.06 sigma vs Fixsen combined); added: 0.50 sigma vs FIRAS alone; kelvin enters by the definition "T_CMB/K :=" |
| 7 | C7 Riemann Hypothesis | p.22, p.25 | Not a problem (correct, not new) | Right; added: the paper itself calls it "the classical criterion" and does not claim a proof |

## Script results (recorded in scripts/outputs/)

- c1_maxwell_s3.py: frame orthonormal, div X_a = 0, curl X_a = -(2/R) X_a; all four Maxwell equations hold only for omega = 2c/R; E.B = 0, |E| = c|B|; I* has order 120 and contains -1; the field is I*-invariant; E* = 851.404967499694 MeV, R = 0.46353260 fm, omega = 1.29351185e24 s^-1, Vol = 1.63828462e-47 m^3 match the paper; field stress tensor diag(0, 0, u), mean pressure u/3.
- c4_friedmann.py: E ~ a^2 needs w = -2/3 (as the paper states); the paper's a(t) solves the Friedmann and acceleration equations; conformal time total = 2 pi.
- c6_cmb_zeta.py: ratio = 2.72665551506; +2.06 sigma vs 2.72548 +/- 0.00057 K; +0.50 sigma vs 2.7260 +/- 0.0013 K; no other zero-gap ratio from the first 10 zeros, shared indices included, is closer.
- c3_mass_table.py: all 60 printed E(x) reproduced (max relative difference 7.3e-7); 57 distinct chosen x for 60 masses; 1 integer x; 15 rows with x < -1; a simple menu fits fake masses as well as real ones (median 0.0027% against 0.0028%).

## Overall conclusion

Correct but known mathematics, wrapped in physical claims that do not follow from it. It is very unlikely (under 5%) that the paper as written contains new physics. Evidence strength for the physics claims: weak. See notes.md for other explanations, assumptions, and the strongest cases for and against.

## License and attribution

Short quotes from the paper are used under its CC BY 4.0 license, with attribution to the author ("Anonymous") and the Zenodo record above.
