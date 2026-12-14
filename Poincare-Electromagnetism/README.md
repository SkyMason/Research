# Electromagnetism on the Poincaré homology sphere

**First checkpoint · 12 December 2026 · paused for later review**

Can light circulate indefinitely without charges or mirrors? **Yes, in the specified static spacetime.** On a round Poincaré homology sphere, the field in [the preprint](https://doi.org/10.5281/zenodo.24616012) solves Maxwell's equations and its energy follows closed curves. The geometry is an input. The same construction also works on other spaces, so this observation alone cannot select the topology of our universe.

This project examines Anonymous, *The Intrinsic Geometry of Electromagnetism Is the Poincaré Homology Sphere*, and the interpretation in [the 12 December post by @WhatMathMeans](https://x.com/WhatMathMeans/status/2131797854528188898). It is independent of the gravitational clock investigation.

## What we checked

| Question | Finding | Evidence |
|---|---|---|
| Does the field solve the source-free equations globally? | Yes. Both fields descend to the quotient and satisfy the curl and divergence equations. | [Frame and field calculation](DERIVATION.md#1-the-field-on-the-quotient) |
| Does its energy return? | Yes. Every flow line closes by time $\pi R/c$. Some return sooner. | [Energy and paths](DERIVATION.md#2-energy-and-closed-paths) |
| Does this select a unique space or discrete energies? | The same local construction works on $S^3$ and $\mathbb{RP}^3$. Rescaling the amplitude continuously changes the energy. | [Two controls](DERIVATION.md#3-what-the-construction-selects) |
| Can this classical field alone supply the paper's cosmological fluid? | No, under ordinary Einstein–Maxwell theory. The required fluid has $p=-2u/3$. A classical Maxwell stress tensor is traceless. | [Stress and expansion](DERIVATION.md#4-the-gravitational-source-test) |
| Do the results establish that light creates spacetime, that information itself has gravitational mass, or that the pictured structure represents hydrogen? | We found no derivation establishing these interpretations in the material reviewed. | [Evidence needed](CHECKPOINTS.md#where-to-resume) |
| Do the mass table, the CMB ratio, and the Riemann-hypothesis remarks follow from the field? | No. Each mass uses its own input. Page 16 assigns the kelvin number by definition. The Riemann-hypothesis statements are classical. | [Review](REVIEW.md). `python3 -I Poincare-Electromagnetism/checks/check_masses.py` and `python3 -I Poincare-Electromagnetism/checks/check_cmb.py` |

The two models on pages 1 and 3 can be studied independently. Page 3 explicitly assumes a perfect fluid. The obstruction applies when the Maxwell field is proposed as its only source.

## Reproduce

From the repository root, run the offline checks with Python 3.10 or newer. They use only the standard library.

```sh
python3 -I Poincare-Electromagnetism/checks/check_model.py
python3 -I Poincare-Electromagnetism/checks/check_masses.py
python3 -I Poincare-Electromagnetism/checks/check_cmb.py
```

The [derivation](DERIVATION.md) gives the argument for all points and times. The [checks](checks/check_model.py) test its algebra, signs and numerical scales. The [checkpoint](CHECKPOINTS.md) records the PDF fingerprint, review scope and the next tests to run.
