# The gravitational clock and the dimension of a causal diamond

**Status: open in this investigation.** The target is [equation (5.48c), page 53, arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4#page=53). For a fixed diamond, fixed $G_N,\hbar>0$ and $0<\epsilon<1$, is the Hilbert space selected by the clock finite-dimensional?

A nonzero finite-dimensional sector must meet two different tests. A clock that rejects every vector has dimension zero. A symmetry that replicates one accepted vector into infinitely many only gives a counterexample once that vector exists.

## Where to start

* [Reflection at the midpoint](MIDPOINT.md) determines a whole family of nonlinear velocity amplitudes at ordinary cutoffs. No Hilbert-space vector retains them all. A boundary concentration explains why this alone does not settle the continuum limit.
* [Histories at fixed area](HISTORIES.md) gives a smooth classical preparation that cannot act within the chosen incoming Fock space under the source relations. A larger representation admitting these histories must accommodate uncountably many orthogonal states at the same area. The clock need not accept them.
* [Two copies and the dimension test](PAIRED.md) gives a sharp leading rank cost for a small reading of the commuting two-copy probe. It constructs a fixed experiment with nonconvergent normalized probabilities on an infinite cut. A new weighted energy estimate holds without a mode cutoff.
* [The weight of large classical readings](SYMBOLS.md) determines when a positive measurement can get its vacuum response from a low-reading region in a signed Weyl integral. It gives different thresholds for arbitrary rank and for bounded rank and identifies the Gaussian law relevant to finite-rank windows.
* [When normalized probabilities force finite dimension](NORMALITY.md) gives one real family of bounded sources that tests convergence of incoming density matrices. One version handles simultaneous cut and mode limits. A separate two-sample bound requires additional control near zero.
* [A bounded area test](AREA_TILT.md) uses a change of the angular distribution of area to exclude positive finite dimension under explicit operator hypotheses. The argument also works for noncommuting densities. Finitely many raw moment identities can all pass while the required normalized identity fails.
* [Two angular pulses and the rank question](ANGULAR_PAIR.md) give a uniform test on the full represented space. Every nonzero finite-dimensional space in the ordinary oscillator loses more than 8.25% of its uniform mixture under at least one pulse. The required transfers to the gravitational state are stated separately.
* [Prior work and source audit](LITERATURE.md) maps the relevant equations and identifies arguments that have already been made. The [extended review](PRIOR_CLAIMS.md) compares all four versions and examines twenty Zenodo files, including a rerun of the advertised Lean proof.
* [Four Lean files](formal/README.md) check the incoming equivalence, the area test, separation by shifts and an obstruction to velocity vectors. Under a local operator test and standard variational and spectral data, all finite incoming windows have finite dimension precisely when the form domain is trivial.
* [Two probability tests](PULSES.md) give a criterion on the whole GNS space using a single radiation mode and an exact formula for the probability lost as the focusing cap rises. A two-area example tests the scope of source matching.
* [What integrated readings determine](RIGIDITY.md) proves rigidity of ordered operator paths and gives two further tests for an infinite window. A comparison symbol has ranks zero and infinity at one threshold in two different limits of the same angular basis.
* [The angular limit](ANGULAR.md) proves zero or infinite incoming rank for a specified class of limits, even with corner mixing. It also reduces one test of spectral escape to a calculation at a single angle.
* [Testing survival with bounded data](CORNER.md) gives an exact integral test when the angular factors depend locally on the corner density. It also locates the first possible reading and gives sufficient conditions involving only terminal focusing.
* [The ordered second velocity](DOMAIN.md) gives a single-angle zero-domain theorem for the two-polarization homogeneous radial model. A nested change of basis extends it to growing mode counts on a shrinking constant interval. The original nonconstant cosines still require a separate estimate.
* [Direct Weyl filters of the classical clock](notes/clock-filter.md) proves operator-norm decay of smooth detectors and heat filters. Section 6 quantifies the correction needed for a nonempty quantum window.
* [What a surviving state requires](notes/survival.md) proves a nonlinear classical probability bound, an exact quantum flux bound and two conditional quantum tests using the transported sources.
* [Spectator modes and the operator domain](notes/spectators.md) gives a conditional proof of the weak Weyl identity. Under explicit hypotheses, one Gaussian tests the whole incoming domain. A positive extension with a single low state demonstrates why testing a dense family of form values can fail.
* [The bare endpoint](notes/endpoint.md) gives a contradiction from one weak boundary identity. It includes an explicit model where the smeared interior fields converge on every fixed finite-label test but a rank-one clock window survives.
* [Boost and gluing tests](notes/gluing.md) shows how to test the missing moment and closure hypotheses. One counterexample reproduces both limiting Gaussian measurement laws while rare outcomes carry divergent moments.
* [What finite rank would cost in Weyl symbols](notes/detectors.md) quantifies the concentration a nonzero compact limit would require. It also gives a candidate compact source for testing normalized closure.
* [Checkpoints](CHECKPOINTS.md) identify the assumptions still open and how to reproduce the checks.

## The two routes

For a fixed positive area, write $K_A$ for the incoming Fock space, $q$ for the uncapped form (5.5) and $M=\overline{D(q)}$. The spectral projections of its clock on $M$ extend by zero on $M^\perp$ as in (C.14).

**To disprove finiteness**, it suffices to produce infinitely many accepted incoming states at one fixed area that remain orthogonal via (5.6). For example, multiplication by $C=\cos h$ for one nonconstant real log-area mode has no eigenvectors. If $P_\ell$ commutes with $C$, a finite-dimensional nonzero range would have an eigenvector. The hard parts are commutation for the realized domain and survival at a finite threshold. A classical symbol omitting a momentum does not alone identify the self-adjoint extension.

**To prove finiteness**, one must control the full $H_D=P_D H_\omega$. The area bound $0\le\widehat A\le 4\pi\ell^2/(1-\epsilon)^2$ implies the closed weight is bounded below. A proof that the identity closure has finite trace would suffice. Deriving it from composition of amplitudes with fixed external vectors is the disputed step. Proving an incoming window empty would still require analyzing the rest of $H_\omega$.

## Reproduce

Python 3.10 or newer suffices. From this directory, run

```sh
python3 checks/run_all.py
```

The checks include finite controls on identities and counterexamples. For the [Lean replay](formal/README.md#replay) use the additional compiler command there. Analytic proofs are given in the notes. To recheck the optional public catalog search against its pinned revision, run

```sh
python3 checks/scan_catalog.py --fetch > /tmp/gravitational-clock-catalog.json
diff -u results/catalog.json /tmp/gravitational-clock-catalog.json
```

## Open tasks for researchers

1. Construct the positive self-adjoint focusing family of (4.16) on the modes in §4.4. Verify the mixed matrix elements in the spectator test or identify the first failed identity, including its domain.
2. At fixed coupling, give a finite-cost trial vector for (5.5) or show the domain is trivial. State how the continuum limit is taken and whether the same cutoff is used in the source amplitudes.
3. Derive a convergence law for the closed amplitude in (5.47) with the same bounded probes, without invoking (E.17) or assuming a finite identity closure.

[Contributions and disproof attempts](../CONTRIBUTING.md) are welcome.
