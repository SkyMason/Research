# Research checkpoints

## 01 · Source and domain test · 12 December 2026 UTC

* The investigation uses [v4](https://arxiv.org/abs/2611.34924v4). [The source audit](LITERATURE.md) includes the equation map and catalog revision.
* [The spectator theorem](notes/spectators.md) gives a zero-or-infinite rank result if an invariant dense operator test is available. Its counterexample falsifies replacement of operator tests by form values. The proof concerns the unbounded focusing restriction before the cap limit.
* The verification script checks the angular evaluation kernel, the low-state extension control and the endpoint translation scaling. No continuum matrix element is inferred from a finite simulation.
* Still open are operator-domain identification, nonempty acceptance and independent closure of the physical trace.

## 02 · Nonlinear filters and survival · 12 December 2026 UTC

* The [direct filter estimate](notes/clock-filter.md) covers both polarizations, all retained harmonics and cosines, and states varying with the cutoff. Under strictly positive bounded corner bands, the Weyl quantization of a smooth low-reading filter of the classical clock vanishes in norm. The heat filter does too.
* The [survival tests](notes/survival.md) give a different lower bound for spectral focusing. The short-interval probability proof allows arbitrary centered, independent Gaussian widths. Its conclusion and the norm estimate concern the reconstructed classical fields. The tests based on quantum currents require a further identity on the clock domain.
* The two estimates cannot be combined by identifying the direct Weyl and spectral prescriptions. Equation (13) of the filter note shows how large the discrepancy must be if any incoming state survives.
* [Exact rational controls](checks/check_filters.py) test the flux bound on noncommuting matrices, the angular determinant estimate and phase-space exponents. These controls check finite identities. They cannot establish the limiting theorems.

## 03 · Boosts and the cost of finite rank · 12 December 2026 UTC

* The [boost test](notes/gluing.md) gives a dyadic inequality for the bounded sine probes, preserving the order of compression. A countermodel gives both limiting Gaussian laws at two settings but loses the moments needed to differentiate the limit. For reflected probes the raw increment criterion is equivalent to compactness of the boost commutator.
* [Sections 7–8](notes/gluing.md) show why positivity of (4.16) and the norm estimate (4.46) alone cannot supply the missing moment bound. The matrix paths and the finite Hilbert transform construction are operator controls. They do not obey the nonlinear reconstruction.
* The [detector note](notes/detectors.md) proves that a nonzero finite-rank incoming window needs singular concentration of its finite-mode Weyl symbols. For canonical compressions of such a projection the Gaussian $L^2$ norms have exponential base at least $2/\sqrt3$ per pair. The vacuum projector attains that base. No symbol bound for the actual filter follows from its operator norm.
* The [offline runner](checks/run_all.py) now replays the scripts and compares the gluing and detector examples with their reference output. The numerical comparisons allow one unit in the last printed decimal.

## 04 · The ordered second velocity · 12 December 2026 UTC

* The [proof guide](DOMAIN.md) maps the two derivations and their common dependencies. The stronger result excludes every nonzero input at a single angle in the homogeneous radiative model when $t(v_0)\gamma>3.54$. Only the weak second product is needed. This is a domain obstruction within an exact finite reduction.
* [Weak limits of the squared components](notes/dual_column.md) provide strong escape of bounded incoming windows under explicit clipping of the factors and removal of the focusing cap at fixed qualifying mode count. The argument does not exchange those limits with an arbitrary growth of mode count.
* [Nested modes](notes/nested_plateau.md) demonstrate the same obstruction for a fixed smooth orthonormal basis, implementably close to the original one and constant near the endpoint at every finite cutoff. Analyticity prevents literal use of this step for the ordinary nonconstant cosines.
* [Exact arithmetic checks](checks/check_saddle.py) cover the sign counterexample, grid and ray constants, Bernstein coefficients, Legendre recurrences and mode exponents. They verify arithmetic in the proofs. They cannot check the operator limits numerically.

## 05 · Angular integrals and spectral windows · 12 December 2026 UTC

* [The angular guide](ANGULAR.md) states the precise limit hypotheses. The [product theorem](notes/angular_products.md) controls fixed-cap resolvents even with noncommuting corners. The [rate estimate](notes/angular_rate.md) allows growing caps. These are conditional zero-or-infinite rank theorems.
* At fixed corner data, [the angular average estimate](notes/angular_average.md) reduces the resolvent to the capped quantum mean on moving particle sectors. The admissible cap scale there is sharp for this class. [A separate example](notes/form_gap.md) tests simultaneous convergence of every cap and distinguishes two proposed ways to identify the limit.
* [The one-angle variational test](notes/angular_domain.md) retains the entire occupation tail. In (18) the near-origin subtraction is exact and the remaining difficulty is the large-radius oscillatory integral. A finite-level minimum alone is an upper estimate on the corresponding lower test.
* [Rational controls](checks/check_angular.py) verify the finite identities. The existence of the nonlinear fields, identification with the prescribed capped family, survival at a finite reading and control of the full GNS space remain open.

## 06 · Prior claims and quadratic domains · 12 December 2026 UTC

* [The extended review](PRIOR_CLAIMS.md) maps the result in v1–v4 and records what is assumed in each relevant claim. The [source manifest](results/sources.json) has 28 versioned files. Lean 4.36.0 accepted the conditional tensor bound. Its two natural-number dimensions have finite bounds as hypotheses.
* The [directional Gaussian proof](notes/quadrature.md) includes equality in the two-cut uncertainty test and gives a uniform obstruction for a band of frequencies. The resulting zero-domain theorems treat the **entire coupled** [pinned sine model](notes/hardy_review.md) and the linearized reflected cosines including their constant modes. The comparison examples cover domination of increments and arbitrarily small bounded changes of ordered squares.
* [Two log cells](notes/two_cells.md) give separate thresholds for the vacuum and the entire integrated domain. The borderline of the latter has one squeezed line per irreducible pair. The last sections give a different result for anti-Wick ordering, including zero domain for the full classical two-polarization symbol at each positive cut. The [ultraviolet review](notes/uv_review.md) checks the obstruction to carrying over free-field estimates between representations.
* [Independent sine calculations](checks/check_sine.py) include a rational certificate for one parameter range and a numerical table for isolated pairs. [Other finite controls](checks/check_quadrature.py) test the parity sum, threshold, Gaussian formula and selected arithmetic. The [optional source checker](checks/sources.py) verifies file contents and can repeat the Lean check. The standard suite stays offline.
* A proof for the actual nonlinear, ordered exponential and the full GNS sector is still missing. An isolated divergence, a finite number of well-behaved cutoffs and an inference from open to closed amplitudes each require different additional arguments.

## 07 · Testing survival with bounded data · 12 December 2026 UTC

* [The corner guide](CORNER.md) states the construction and the remaining mathematical tests. For local density dependence, [the profile criterion](notes/cap_profiles.md) reduces survival to one integral of bounded spectral expectations. It distinguishes iterated and simultaneous limits. [Dipole and quadrupole probes](notes/axial.md) determine the bounded profile and [two-value laws](notes/scalar.md) locate the first possible reading, including its equality case.
* [One dipole derivative](notes/corner_regular.md), [averaged phase correlations](notes/dipole_criterion.md) and [finite comparisons between ordinary cutoffs](notes/squeeze_transfer.md) give independent sufficient conditions under stated hypotheses. The last note also gives a noncommuting example testing passage from terminal to earlier bounds.
* [Finite controls](checks/check_profile.py) test the axial identities by quadrature and the two-value and cap examples by rational arithmetic. The [squeeze controls](checks/check_squeeze.py) test shifts, spectral laws, graph elimination, projections and a heavy tail. The notation $T=1-\epsilon$ in §5 of the two-cell note is now explicit.
* None of these tests has yet been verified for the full spectral factors of the nonlinear theory. A strong limit of zero on the incoming representation would leave other GNS vectors to examine.

## 08 · Formal verification of the symmetry obstruction · 12 December 2026 UTC

* [The Lean source](formal/CornerSymmetry.lean) proves commutation from dense local tests, propagates it through the integrated variational identity and excludes positive finite incoming rank under the scalar spectral hypotheses. One unit vector of cost at most $L>0$ suffices even if equality holds. The last theorem allows the form domain to be nondense.
* [The guide](formal/README.md) separates the checked statements from the specialization using the spectral theorem and (C.14). A genuine realization of (4.16), the symmetry identity for that realization and a nonzero vector of finite cost are still needed for this route to a counterexample.
* Lean and mathlib 4.36.0 reproduced all [seven axiom reports](results/lean-corner.txt) with warnings treated as errors. The [replay script](checks/check_formal.py) has an offline digest check and an optional compiler run.

## 09 · Ordered spectral laws and the cutoff question · 12 December 2026 UTC

* [The guide](RIGIDITY.md) separates the abstract theorem, the single-path conclusion and two extra convergence tests. [The quantile theorem](notes/quantile.md) recovers a monotone operator path from a scalar time-averaged spectral law, even with continuous spectrum. The physical application uses [a local identification lemma](notes/width_concentration.md). The proof also isolates the time moment in the bounded energy (4.44) and explains how to test [binary choices of widths](notes/widths.md).
* [Split cutoffs](notes/split_cutoffs.md) and [one nearby dual basis](notes/angular_mixed.md) give two independent sufficient conditions for the loss of density dependence. With a common ordered physical realization and the stated terminal hypothesis this gives a sharp rank threshold, with infinite rank above it. Neither extra limit has been derived for v4.
* [An explicit comparison](notes/angular_intrinsic.md) gives ranks zero and infinity at one threshold in two limits of one basis. It obeys the finite canonical algebra, uses a different evolution from (A.44) and shows why smooth classical agreement alone cannot prove the extra limit. [Exact controls](checks/check_rigidity.py) include a rational enclosure of the example and tests of the Gram, flux, spectral and projection estimates.

## 10 · Testing probabilities in the full representation and at cap removal · 12 December 2026 UTC

* [The pulse guide](PULSES.md) separates the two measurements. Under translation invariance and sequential matching on a total set, [a single radiation mode](notes/one_pulse.md) excludes positive finite rank throughout the represented space. The extra pulse can have bounded analytic position dependence with all positive derivatives vanishing at infinity. [Testing both quadratures](notes/pulse_tightness.md) gives tightness on any fixed finite list of modes without assuming finite moments.
* [The spectral variation formula](notes/spectral_pulses.md) gives the exact loss in (C.14). It includes the case where the finite-mode test projection and clock fail to commute. [The order of observation](notes/countable_detector.md) gives one fixed test for commuting clocks, deterministic corner tests and two counterexamples to weaker observations along all real caps.
* [Finite checks](checks/check_pulses.py) cover orbit sums, periodic Weyls, Gaussian probabilities, compression and threshold estimates. The two-area example with rank one and the countable-probe comparisons change the fields. The symmetry and convergence of the full GNS realization and survival under the physical ordered clock remain open.

## 11 · A canonical angular pair and a uniform obstruction · 12 December 2026 UTC

* [The guide](ANGULAR_PAIR.md) identifies [the omitted pair](notes/identification_pair.md) and separates the incoming tensor calculation from the full GNS question. [Two copies](notes/angular_copies.md) obey exact orthogonality relations. A finite-dimensional space loses at least half its uniform weight under one of the copies. Each copy is a finite combination of bounded source unitaries.
* [Two individual unitaries](notes/angular_gap.md) give a dimension-independent bound via the free group and a test of the doubled state. [Scalar comparisons](notes/few_pulses.md) allow different ordinary states for different tested vectors. [One finite unitary word](notes/identification_commutator.md) gives an irrational phase with all canonical derivatives bounded. [The compactness test](notes/angular_compact.md) detects loss at infinity with a one-pair smooth pulse.
* [Reproducible checks](checks/check_angular_pair.py) include exact interval geometry and leakage margins, tree and chain moments, and numerical rotations. Applying the obstruction to a nonzero full window still requires the indicated amplitude comparisons and control of the actual clock or its domain under those operations.

## 12 · A bounded area measurement and the order of normalization · 12 December 2026 UTC

* [The guide](AREA_TILT.md) explains how [one shear and one bounded comparison](notes/area_tilt.md) would exclude positive finite dimension even on a nonseparable area eigenspace. The analytic proof gives absolute continuity and explicit overlap bounds. A [second estimate](notes/area_tilt_bounds.md) controls repeated visits for positive noncommuting area columns.
* [The raw moment example](notes/area_tilt_moments.md) satisfies any prescribed finite list of consecutive raw translations and still has a fixed vector. [A separate return test](notes/area_returns.md) uses open amplitudes and a boost to probe for missing states at the original area.
* [The Lean proof](formal/AreaTilt.lean) verifies the factorization, localization argument and finite-dimensional obstruction. The [replay](formal/README.md#replay) passed with all thirteen axiom reports across both files. [Arithmetic controls](checks/check_tilt.py) include tests of the Laurent correction and noncommuting variance identity.
* The shear, the ordered comparison or an independent patch test, and clock invariance need verification in the actual representation. Survival at a finite reading is still required for a counterexample to (5.48c).

## 13 · Normality, probability measurements and simultaneous cutoffs · 12 December 2026 UTC

* [The guide](NORMALITY.md) distinguishes the incoming theorem from a physical closing rule. [One Borel probability function](notes/normal_curve.md) characterizes normality on the stated Fock space. The enlarged curve also determines the density matrix. [Two samples](notes/normal_samples.md) bound a weighted rank under a small-deficit condition.
* [One fixed witness](notes/sequence_trace.md), [a vacuum reflection](notes/vacuum_pulse.md) and [smooth chart estimates](notes/tagged_chart.md) give the ingredients. [Dilation estimates](notes/simultaneous_tags.md) and [the simultaneous theorem](notes/simultaneous_curve.md) give one family testing trace-norm convergence even as both state and source are restricted.
* [Finite controls](checks/check_normal.py) include all row and occupation masks of a small exchange model, rational Taylor and decoding estimates, parity reductions, the Gaussian identity and a failure example for simultaneous restrictions. All seventeen offline programs passed.
* Neither the required convergence of normalized preparations nor the extension of these tests to all of $H_D$ has been derived from (4.52). These are criteria for a closure argument. The status of (5.48c) is open.

## 14 · Classical readings in positive Weyl measurements · 12 December 2026 UTC

* [The guide](SYMBOLS.md) gives the thresholds, the consequence for (5.14) and the distinction from the spectral clock. [The half-weight estimate](notes/symbol_mass.md) includes a classification under bounded absolute symbol weight. [The dual formula and two-polarization construction](notes/symbol_dual.md) disprove extending that estimate without a size bound. [The rank estimates](notes/symbol_rank.md) give matching leading costs on the stated joint paths.
* [One oscillator](notes/symbol_escape.md) suffices to prove that the weight above each fixed exponential scale cannot vanish. [The two-polarization test](notes/symbol_nonlinear.md) finds the exact growth condition for vanishing positive weight with a nonzero vacuum response, with sharp logarithmic order in an intermediate range.
* [The extreme-value analysis](notes/symbol_extreme.md) determines the leading double logarithm for all growing angular counts. [The fixed angular result](notes/symbol_fixed.md) includes an almost-sure law for the genuine nonlinear classical clock. Weyl Plancherel transfers the estimates at half Gaussian variance to all bounded-rank positive contractions. None is a proof that the physical clock has nonzero accepted states.
* [The new controls](checks/check_symbols.py) check 1,582 exact simplex inversions, occupation formulas, Gram determinants, Chebyshev endpoint estimates and the transition calculations. All eighteen offline programs passed.

## 15 · Joint measurements and the size of a finite cut · 12 December 2026 UTC

* [The guide](PAIRED.md) gives a dimension test on the full represented space, even if the incoming projection vanishes. [The two-copy transform](notes/symbol_window.md) gives necessary limits on every finite-rank incoming window. [The paired proof](notes/paired_rank.md) gives the sharp leading logarithmic rank needed for a small classical reading under this transform, allowing either cutoff to stay fixed.
* [Weighted energy](notes/weighted_energy.md) transfers an axis bound to the full diagonal, characterizes the radial weights that work and proves sharp growth of the unweighted cost. [The phase volume](notes/angular_volume.md) uses both the radial determinant and all nonconstant angular harmonics of the first radial-zero mode.
* [One fixed experiment](notes/paired_fixed.md) detects unbounded rank by nonconvergence, including on a net of complete cycles. Applying this result to (5.48c) requires a closing rule for those probes on changing normalized states. Strong generation and open composition alone do not supply it.
* [Finite controls](checks/check_paired.py) include 140 exact two-method comparisons of the radial Laplace transform and 134,596 weighted block and overlap checks. All nineteen offline programs passed.

## 16 · Which incoming histories can be represented? · 12 December 2026 UTC

* [The guide](HISTORIES.md) gives three tests of the source class. Under the finite rules and the indicated shifts a smooth bounded classical history cannot act within the chosen incoming Fock representation. The infinite history lies outside the norm hypothesis for the quantum evolution in (C.7). A single quadratic shear preserving the classical clock yields the same obstruction using only the linear relations.
* [The sector construction](notes/marker_extension.md) gives an irreducible representation of a specified collection of kinetic histories and the exact equivalence criterion for the phase sequences. [Gaussian preparations](notes/gaussian_sectors.md) and [transfer of measurement probabilities](notes/gaussian_transfer.md) give tests of whether a nonzero reading would be replicated. These tests require more than the incoming embedding of (4.27).
* Some window of a densely defined clock on the entire enlarged representation would be nonseparable. The allowance in (C.14) for a proper domain closure is essential. No nonzero window has been proved for the physical clock.
* [Finite checks](checks/check_histories.py) verify constants, finite blocks, phases and mixture calculations. The catalog was independently rescanned at [89d8aae](https://github.com/Okidoki9903/unsolved-science/tree/89d8aae1d0fee4a00bfa22814e604d664a863f77). The 13 changes left all submissions unchanged. The [reader](checks/scan_catalog.py) checks the revision on the tree and archive in local mode too.

## 17 · Midpoint reflection and small shifts · 12 December 2026 UTC

* [The midpoint identity](MIDPOINT.md) fixes the odd first-velocity amplitudes for both nonlinear polarizations at every ordinary cutoff. If these amplitudes are retained, even one nonzero angular harmonic rules out a finite column on the stated vacuum test. The [trace analysis](notes/parity_continuum.md) and [source test](notes/parity_source.md) specify which limits matter.
* The [angular argument](notes/parity_transfer.md) gives a necessary loss of local one-particle probability under survival. A [smooth dual basis](notes/angular_thermal.md) forces strong escape under a measured graph identity. This basis conclusion alone does not extend to orthogonal harmonic cutoffs.
* [Small shifts](notes/small_shifts.md) produce a source-algebra obstruction and a separate bounded cutoff evolution with a nonunitary weak limit. [Lean](formal/README.md) checked the separation and Hilbert-space implications. All 23 recorded axiom reports across four files matched on recompilation. [Finite controls](checks/check_midpoint.py) include an independent two-component geodesic solution.
* Open questions include whether the realized velocity retains either weak trace, whether the ordered focus has a nontrivial limiting domain and which additional preparations are detected by the clock.
