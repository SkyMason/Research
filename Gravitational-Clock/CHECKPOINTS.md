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
