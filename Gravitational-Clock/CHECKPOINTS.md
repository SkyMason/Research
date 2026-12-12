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
