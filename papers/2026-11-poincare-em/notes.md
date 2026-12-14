# Notes: referee problems for "The Intrinsic Geometry of Electromagnetism is the Poincaré Homology Sphere"

Paper: Anonymous, "The Intrinsic Geometry of Electromagnetism is the Poincaré Homology Sphere", Zenodo, version 1, published 2026-11-28, 29 pages, CC BY 4.0, https://doi.org/10.5281/zenodo.24616012. Short quotes below are from this paper under CC BY 4.0. Page numbers are the printed page numbers of the PDF.

Conventions in these notes:
- "Source" means a published paper or a page read on 2026-12-13 (see references.md).
- "Derivation" means our own algebra, checked by a script in scripts/. It is not peer reviewed.
- "Unverified" means we did not confirm it this session.
- "Off-repo draft" means a referee checklist that is not in this repository. It is not [the separate investigation](../../Poincare-Electromagnetism/README.md) of the same preprint.
- Likelihood words use these bands: very unlikely (under 5%), unlikely (5% to 30%), even chance (30% to 70%), likely (70% to 95%), very likely (over 95%).

Notation: S^3/I* is the quotient of the 3-sphere by the binary icosahedral group I* (order 120), also called the Poincaré homology sphere or Poincaré dodecahedral space. E* = 120 m_e c^2/(alpha pi^2). R = 2 hbar c / E*.

---

## Problem 1. C1: the null source-free Maxwell field on S^3/I*

**(a) Claim (p.1).** For each integer n >= 2, S^3/I* with metric g_n carries a smooth, everywhere nonzero, null field that solves the source-free Maxwell equations, with frequency omega = 2c/R and total energy E_n = E* n/(n-1). The field is E = A(cos tau X1 + sin tau X2), cB = A(sin tau X1 - cos tau X2), tau = omega t, where X_a(lambda) = lambda e_a / R is a left-invariant orthonormal frame (p.1).

**(b) Re-check.**
- Derivation (script c1_maxwell_s3.py): in Hopf coordinates on the round S^3 of radius R, the frame X1, X2, X3 is orthonormal, divergence free, and satisfies curl X_a = -(2/R) X_a in the orientation (X1, X2, X3). The brackets are [X_a, X_b] = (2/R) eps_abc X_c. All four Maxwell equations hold for omega = 2c/R and fail for any other omega. E.B = 0 and |E|^2 = c^2 |B|^2 = A^2, so the field is null. The Poynting vector points along -X3.
- Derivation: the script generates I* from two unit quaternions and gets 120 elements, with -1 in the group. Left multiplication by I* is free and maps X_a to X_a, so the field descends to the quotient.
- Derivation: the script reproduces the paper's p.2 numbers to the printed digits: E* = 851.404967499694 MeV, R = 0.46353260 fm, omega = 1.29351185e24 s^-1, Vol = 1.63828462e-47 m^3.
- The off-repo draft was right that the result is correct. The math in C1 holds.
- Novelty: Bär (J. Math. Phys. 60, 031501, 2019; arXiv 1702.02044) states in the abstract that curl eigenvalues on a closed 3-manifold are the vacuum electromagnetic frequencies, and that the paper computes the curl spectrum for round spheres and all 3-dimensional spherical space forms. S^3/I* is one of these. Kedia et al. (PRL 111, 150404, 2013; arXiv 1302.0342) build null Maxwell fields from spinors and polynomials on S^3. That is a related technique in flat space, not the same result.
- Derivation: X_a(hq) = h X_a(q) holds for every unit quaternion h, not only for h in I*. So the same field lives on S^3 and on S^3/Gamma for every finite Gamma in SU(2) acting on the left (cyclic, binary dihedral, binary tetrahedral, binary octahedral, binary icosahedral). Nothing in the construction selects I*.
- Unverified: we read only the abstract of Bär (2019). We did not confirm the exact table entry for the lowest eigenvalue on S^3/I*.

**(c) Fixable?** Nothing to fix in the math. The fix is to cite Bär (2019) and the left-invariant (Hopf) construction, and to drop the novelty claim. Cost: none.

**(d) Falsifiable version.** The field is a classical vacuum solution, so it makes no claim about the physical world by itself. A physical prediction needs a claim that space is S^3/I* (Problem 2).

**(e) Verdict: not a problem (correct, not new).**

---

## Problem 2. C2: "the space is physical space"

**(a) Claim (p.1).** The proof ends: "Therefore, the Poincare' homology sphere is structurally native to a complete, globally defined, source-free electromagnetic dynamics and is consequently a physically existing, closed three-dimensional electromagnetic space." On p.3 the paper says a microscopic and a cosmological Poincaré sphere differ "merely" in metric.

**(b) Re-check.**
- Logic: Problem 1 shows the same field exists on S^3 and on every left quotient S^3/Gamma. So "a field exists on M" cannot single out M as physical space. The step does not follow.
- Scale: the paper's radius at the field level is R = 0.4635 fm (p.2, reproduced by our script). Physical space is not 1 fm across. The cosmological reading needs the separate bounce model of p.3 (Problem 5).
- Data: Planck 2013 XXVI (arXiv 1303.5086) states for a positively curved universe the limit R_i > 1.0 chi_r for the dodecahedron, where R_i is the radius of the largest sphere inside the fundamental domain and chi_r is the distance to the last scattering surface. So the dodecahedral space is ruled out at any size small enough to leave a trace in the CMB.
- Correction to the off-repo draft: the Planck 2015 XVIII abstract (arXiv 1502.01593) reports searches only for flat toroidal and slab spaces. It does not report a dodecahedral limit. The dodecahedral limit comes from Planck 2013. Planck 2015 should be cited only for "no compact topology detected" in the cases it tested.
- Planck 2018 VI (arXiv 1807.06209) reports "good consistency with the standard spatially-flat 6-parameter LambdaCDM cosmology". We did not read the Omega_K value, so we do not quote one.
- Cornish et al. (PRL 92, 201302, 2004; arXiv astro-ph/0310233) found no matched circles with radius above 25 degrees in WMAP data.

**(c) Fixable?** Only by a separate assumption: "spatial sections of our universe are S^3/I* with curvature radius r_c". That turns the claim into the model of Luminet et al. (Nature 425, 593, 2003; arXiv astro-ph/0310253), which predicted Omega_0 about 1.013. Cost: the electromagnetic theorem then plays no role, because the Maxwell field gives no value for r_c. If r_c is large enough to pass Planck 2013 (R_i > 1.0 chi_r), the topology has no CMB signature, so the claim becomes very hard to test.

**(d) Falsifiable version.**
- Matched circles: a fundamental domain smaller than the last scattering sphere gives pairs of circles with matching temperature patterns. Derivation from geometry: the dodecahedral domain has 12 faces, so 6 pairs of back-to-back circles. Unverified here: the exact twist angle; we did not re-read a source for it.
- Low multipoles: Luminet et al. (2003) proposed this space to explain the weak CMB correlations above 60 degrees. A repaired model must predict the quadrupole and octopole power for a stated r_c before fitting.
- Curvature: a stated Omega_K < 0 (closed universe) that future data can exclude.

**(e) Verdict: fatal as stated.** The claim does not follow from the theorem, and the cosmological version is constrained by Planck 2013.

---

## Problem 3. The energy levels E_n are set by hand

**(a) Claim (p.1).** E_n = E* n/(n-1) for n >= 2, with amplitude A_n^2 = E_n/(eps0 V) and metric g_n = R^2 g_shell /(2 E_n). The p.2 table says "Integer x >= 1 gives N = x and the theorem's occupation levels".

**(b) Re-check.**
- Derivation: Maxwell's equations are linear. The script shows the field solves them for any constant A. The paper picks A_n so that the energy equals E_n. So E_n is an input, not an output.
- Derivation: g_n rescales the shell back to radius R for every n. So every level has the same space, the same volume V, and the same frequency omega = 2c/R. Only A changes.
- Derivation: hbar omega = E* exactly (script output: ratio 1.000000000000). In quantum terms a single mode of frequency omega has energies N hbar omega (above the vacuum). E_n/(hbar omega) = n/(n-1) is 2 for n = 2 and is not an integer for n >= 3 (3/2, 4/3, 5/4, ...). So E_n for n >= 3 is not a photon-number level of this mode.
- The off-repo draft was right on this point.

**(c) Fixable?** It needs a quantization rule that gives E_n. Standard field quantization of this mode gives N E* (plus zero-point energy), not E* n/(n-1). A repair needs a new rule plus a reason for it. Cost: the "1 + 1/x" form in the mass table (Problem 4) then has no basis.

**(d) Falsifiable version.** The physical frequencies of vacuum Maxwell fields on S^3/I* are the curl eigenvalues, which Bär (2019) computed. A repaired claim could predict that a cavity or space with this geometry supports exactly that spectrum with those multiplicities. That is standard spectral geometry, so it would test the math, not the paper's new claims. Unverified here: the multiplicities on S^3/I*.

**(e) Verdict: fatal for the claim that E_n is derived.**

---

## Problem 4. C3: particle masses are numerology

**(a) Claim (p.2).** E(x) = E*(1 + 1/x) gives 60 entries from the electron neutrino to the top quark. The table notes say "Each input is fixed before matching" and that the field formulas "extend to every real x > 0".

**(b) Re-check (script c3_mass_table.py; x values transcribed from p.2).**
- The script reproduces all 60 printed E(x) values to the printed digits. Largest relative difference: 7.3e-7 (electron, row 4), inside the last printed digit. The neutrino inputs sit extremely close to x = -1, so the script evaluates 1 + 1/x before converting to float.
- 60 rows use 57 distinct x values. Each value is chosen per particle. So there are 57 chosen numbers for 60 masses. The formula has no other parameter, so the choice of x carries all the fit.
- Menu of x seen in the table, in seven classes that add to 60 rows: rational numbers (12); single-term rational times pi^k or -1 - r pi^k with k in {-3, -2, -1, 1, 2, 3} (36); neutrino rows -1 - (pi^2/60)^m for m = 13, 14, 15 (3); one two-term row, pi^2 - 2/(3 pi) (the neutron); sqrt(5) and sqrt(6) forms (4); Glaisher's constant, the second zeta zero, and zeta(5) (3); and one integer (x = 8, eta'(958)). Denominators go up to 3125.
- Only 1 of 60 rows uses an integer x, which is the only case the theorem covers. The theorem's levels E* n/(n-1) all lie between 851.4 MeV and 1702.8 MeV (derivation).
- New finding: rows 1 to 15 use x < -1 (electron, quarks u, d, s, muon, pion, and others). The paper's own text says the formulas extend to "every real x > 0". So 15 rows are outside the paper's stated domain.
- Look-elsewhere test (derivation): a menu x = (p/q) pi^k or -1 - (p/q) pi^k, with k from -3 to 3 and coprime p, q up to 100 (smaller than the paper's own denominators), fits the 57 comparison masses (rows 4 to 60) with median error 0.0028%. It fits 2280 fake masses (each real mass times a random factor from 0.95 to 1.05) with median error 0.0027%. 88% of fake masses fit within the paper's own median error of 0.0141%. So a fit of this quality is not evidence for the formula.
- With p, q up to 30 the real masses fit somewhat better than fakes (median 0.016% against 0.029%). Many comparison masses are round PDG estimates (for example 1650.000, 1230.000, 600.000 MeV), and small rationals hit round numbers easily. This is an observation; we did not test it further.
- Neutrinos: the table compares to 1.5, 8.769, and 50.116 meV and calls these "PDG central mass" values. KATRIN (Science 388, 180, 2025; arXiv 2406.13516) reports a best-fit m^2 = -0.14 (+0.13, -0.15) eV^2 and an upper limit m < 0.45 eV (90% CL). Planck 2018 gives sum of masses < 0.12 eV. The paper's values are below both limits, so they do not conflict with data. Correction to how the off-repo draft could be read: the problem is not a conflict with KATRIN. The problem is that no direct measurement gives a central value to compare against. Unverified: we did not read the PDG 2026 tables, and we do not know where the three comparison values come from.

**(c) Fixable?** It needs one rule that fixes x for each particle from its quantum numbers before looking at the mass, with the rule written down and applied to all particles, including ones the table leaves out. Cost: it is unlikely (5% to 30%) that any simple rule survives, because the chosen x values show no visible pattern in the table's quantum-number columns. This is our judgment, not a measured number.

**(d) Falsifiable version.** A rule stated in advance that predicts (1) a mass not used in building the rule, with an error bar, or (2) a new state at a stated energy. Example test: apply the rule to all PDG states with well-measured masses and report the error distribution against a null menu like the one in our script.

**(e) Verdict: fatal.** The fit has about one free choice per mass.

---

## Problem 5. C4: the bounce cosmology

**(a) Claim (pp.3-4).** Metric ds^2 = -c^2 dt^2 + a(t)^2 h with h the unit-radius metric on S^3/I*. The paper sets a = kappa r, so the shell energy becomes E(t) = beta a^2. It assumes a perfect fluid with total energy E(t), and writes u = 60 beta/(pi^2 a) and p = -(2/3) u (p.3). It solves a(t) = c^2/A + A t^2/4 with A = 160 G beta/(pi c^2), and states that the universe "expands and accelerates without requiring a cosmological constant" (p.4).

**(b) Re-check (script c4_friedmann.py).**
- **The off-repo draft was wrong here.** That draft said the paper uses p = -u/3. The paper's p.3 states p = -(2/3) u. That is the value the continuity equation needs for u proportional to 1/a (derivation: u ~ a^-m gives w = m/3 - 1, so m = 1 gives w = -2/3).
- Derivation: with k = +1 and Vol = pi^2 a^3/60, the Friedmann equation gives adot^2 = A a - c^2 with exactly the paper's A. The paper's a(t) solves it. The acceleration equation with w = -2/3 gives addot = A/2 > 0, consistent with the paper. With w = -1/3 it would give zero. The integral of c dt / a over all t is 2 pi, as the paper states on p.4.
- So the cosmology section is internally consistent for the fluid it assumes.
- The remaining problem, which that draft also raised, holds: the fluid is not the Maxwell field. Derivation (script c1): the stress tensor of the C1 field in the frame is P = diag(0, 0, u). Its mean pressure is +u/3, it has an energy flux of magnitude c u along X3, and it is not isotropic. A w = +1/3 fluid gives u ~ a^-4, total energy falling as 1/a, and deceleration. The paper does not derive w = -2/3 from electromagnetism; it gets it from the assumption E(t) = beta a^2, which comes from setting a = kappa r with a free constant kappa.
- The model has no matter and no radiation. It is a closed universe with one w = -2/3 component.

**(c) Fixable?** As a toy model, yes: it is a consistent closed FLRW solution with a w = -2/3 fluid. To be physical it needs (1) a physical source with w = -2/3 (the Maxwell field is not one), (2) a reason for E = beta a^2 and a value for kappa, and (3) matter and radiation. Cost: with those added it becomes a closed wCDM model with constant w = -2/3, and the electromagnetic theorem plays no role.

**(d) Falsifiable version.** Derivation: for the paper's model, H(z)^2 = H0^2 [Omega_x (1+z) + Omega_K (1+z)^2] with Omega_K < 0 and Omega_x = 1 - Omega_K > 1, and deceleration parameter q0 = -Omega_x/2. A repaired version with matter would predict a distance-redshift relation that supernova and BAO data can test, and a negative Omega_K that CMB data can test. Unverified: we did not read a current constraint on constant w, so we do not claim the model is excluded by number.

**(e) Verdict: the internal error is not a problem (the off-repo draft was wrong). The physical link to electromagnetism is unsupported.**

---

## Problem 6. C6: the CMB temperature

**(a) Claim (p.16).** "T_CMB/K := (gamma3 - gamma1)/(gamma3 - gamma2) = 2.726655...", where gamma_k are the ordinates of the Riemann zeta zeros. p.19 then uses T_CMB := 2.726655515... K as an input.

**(b) Re-check (script c6_cmb_zeta.py).**
- Derivation: with gamma1 = 14.1347251417, gamma2 = 21.0220396388, gamma3 = 25.0108575801 (mpmath), the ratio is 2.72665551506, as printed.
- Fixsen (ApJ 707, 916, 2009; arXiv 0911.1955) gives 2.72548 +/- 0.00057 K from all measurements. The difference is +0.001176 K = +2.06 sigma. Against the FIRAS-only recalibration in the same paper (2.7260 +/- 0.0013 K) the difference is +0.50 sigma. The off-repo draft's "about 2 sigma" is right for the combined value. It should also state the 0.5 sigma figure for FIRAS alone.
- How the paper gets kelvin: it writes "T_CMB/K :=", which defines the dimensionless ratio to be the temperature in kelvin. Nothing in the step produces a unit. So the match is to the number in one human unit. The same temperature is 4.90586 degrees Rankine and k_B T = 234.86 micro-eV (script). The off-repo draft's point holds.
- Derivation (standard physics): the CMB temperature falls as 1/a as the universe expands, so the present value is not a constant of nature. A fixed number cannot be "the" CMB temperature at all epochs.
- Look-elsewhere test (derivation): 4050 positive ordered tuples (gamma_a - gamma_b)/(gamma_c - gamma_d) from the first 10 zeros, allowing a shared index and excluding a zero denominator. Reversing both differences, (a, b, c, d) to (b, a, d, c), leaves 2025 algebraic ratios, which is why the paper's ratio is counted twice. None of the 4050 is within 2 sigma of 2.72548 K. The only tuples within the paper's own distance are that ratio and its reversal. None is closer. So the paper's pick is not drawn from a crowd of near hits. It is still a single number with no rule that picks this ratio over others, and it misses the combined value by 2.06 sigma.
- The paper also names gamma1/gamma2 = 0.672376 "h(xi)" and gamma2/gamma3 = 0.840516 "S8(xi)" (p.16). These names match standard cosmological parameter names. We did not find a stated comparison on p.16, so we draw no conclusion.

**(c) Fixable?** Not without a physical mechanism that sets both a temperature scale (an energy in units of k_B) and the epoch. A dimensionless repair could predict a ratio of two temperatures or energies. Cost: the current number would have to be dropped.

**(d) Falsifiable version.** A dimensionless prediction, for example the ratio of the CMB temperature to another physical temperature at the same epoch, fixed before comparison.

**(e) Verdict: fatal.**

---

## Problem 7. C7: the Riemann Hypothesis section

**(a) Claim (p.22).** A theorem: log D_N - N = O(N^(1/2) (log N)^2) if and only if RH, if and only if 2^Z(Xi) is a subset of the unit circle T, where D_N = lcm{d : d | 0, d <= N} and Xi(z) = xi(1/2 + z). The proof cites "the von Koch criterion [55]", which is H. von Koch, Acta Math. 24 (1901), 159-182.

**(b) Re-check.**
- Every positive integer divides 0, so D_N = lcm(1, ..., N). The paper says this itself on p.22.
- log lcm(1, ..., N) = psi(N), Chebyshev's second function. Source: Wikipedia "Chebyshev function", read 2026-12-13.
- RH is equivalent to psi(x) = x + O(sqrt(x) log^2 x). Source: von Koch (1901) as cited by Wikipedia "Riemann hypothesis" (read 2026-12-13), which also gives Schoenfeld's (1976) explicit form |psi(x) - x| < sqrt(x) log^2(x)/(8 pi) for x >= 73.2 under RH. The converse direction is the standard argument that such a bound makes -zeta'/zeta(s) - zeta(s) analytic for Re s > 1/2 (derivation sketch, not re-checked against a text).
- The second equivalence: |2^z| = 2^(Re z), so 2^z is on T exactly when Re z = 0. So 2^Z(Xi) in T is the same statement as "all zeros of Xi are on the imaginary axis", which is RH by definition. It adds no content. The base 2 is arbitrary, as the paper itself notes.
- The paper calls the first equivalence "the classical criterion for the Riemann hypothesis [55, 47]" on p.25. So the paper does not claim to prove RH. The off-repo draft's "proves nothing" is accurate. It should add that the paper does not claim a proof, and that its statements are correct.
- Unverified: we did not read von Koch (1901) itself.

**(c) Fixable?** No error to fix. Nothing new to keep.

**(d) Falsifiable version.** Not applicable. It is a correct restatement.

**(e) Verdict: not a problem (correct, not new).**

---

## Corrections to the off-repo draft

1. Problem 5: the paper uses p = -(2/3) u, not p = -u/3. Its bounce solution is internally consistent. Only the link to the Maxwell field fails.
2. Problem 2: Planck 2015 XVIII does not report a dodecahedral limit in its abstract. The dodecahedral limit (R_i > 1.0 chi_r) is from Planck 2013 XXVI.
3. Problem 4: the paper's neutrino values do not conflict with KATRIN. The issue is that there is no measured central value to match.
4. Problem 6: the 2 sigma figure holds for Fixsen's combined value; against FIRAS alone the gap is 0.5 sigma.
5. Problem 7: the paper itself calls the criterion classical and does not claim to prove RH.

## Not verified

- Full text of Bär (2019): only the abstract was read. The lowest eigenvalue and multiplicities on S^3/I* were not checked in its tables.
- PDG 2026 tables: not read. The source of the three neutrino comparison values is unknown.
- von Koch (1901): not read directly; the criterion is taken from Wikipedia's account and the paper's own reference list.
- The matched-circle twist angle for the dodecahedral space.
- Planck 2018 Omega_K and any constraint on constant w.
- The x values for rows 1 to 60 were transcribed from a text extraction of the PDF. They reproduce every printed E(x), which confirms the transcription, but they were not checked against the rendered page by eye.

## Evidence strength

Weak for the paper's physics claims. One preprint, no peer review, no data analysis, no prediction fixed in advance. Strong for the C1 math: it is confirmed by our script and consistent with published spectral results.

## Other explanations

1. A sincere synthesis by a non-specialist. For: the C1 math is correct and the references are real. Against: the mass fits use per-particle choices that the text calls "fixed before matching".
2. Pattern fitting presented as derivation. For: 57 chosen x values for 60 masses, 15 of them outside the stated domain; a small menu fits fake masses as well. Against: none found.
3. An exploratory mathematical essay not meant as physics. For: large parts (pp.8-27) are number theory and logic. Against: the text makes direct physical claims ("physically existing", "accelerates without requiring a cosmological constant").

## Assumptions

1. Version 1 on Zenodo is the complete work.
2. Our transcription of the p.2 table is correct (supported: all 60 printed E(x) values are reproduced).
3. Our symbolic checks are correct (they are scripted and reproducible, but not peer reviewed).
4. Planck 2013 topology limits apply to the cosmological reading of the paper.

## Strongest case for the paper

The central theorem is correct and clearly stated, and its numbers reproduce exactly. The cosmology section is internally consistent for its assumed fluid. The Poincaré dodecahedral space was a serious published candidate for the shape of the universe (Luminet et al., 2003). The RH section states correct equivalences.

## Strongest case against

The only correct new-looking result (C1) is known, and holds on every left quotient of S^3, so it cannot select S^3/I*. Every physical claim needs an extra assumption the theorem does not supply: E_n by hand, x by hand for each particle, w = -2/3 by hand, kelvin by definition. The topology is constrained by Planck 2013.

## Conclusion

Correct but known mathematics, plus physical claims that do not follow from it. Two of seven problems are not problems (C1 and C7 are correct, not new). One is an error in our own review (C4 internal consistency). The core physical claims (C2, E_n, C3, C6) are fatal as stated. It is very unlikely (under 5%) that the paper as written contains new physics. This is a judgment from the checks above, not a measured probability.
