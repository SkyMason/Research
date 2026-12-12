# Research checkpoints

## 01 · 12 December 2026 · Paused

**Question.** What does the existence of the proposed electromagnetic field imply about the space on which it propagates?

**Result.** We verified the field on the prescribed round quotient. The same return time occurs on another topology. The energy normalization allows a continuum of amplitudes. The proposed expanding universe is a separate model whose assumed fluid has a nonzero stress tensor trace. See the [derivation](DERIVATION.md).

### Source record

* Anonymous, [*The Intrinsic Geometry of Electromagnetism Is the Poincaré Homology Sphere*](https://zenodo.org/records/24616012), Zenodo preprint, 28 November 2026, DOI [10.5281/zenodo.24616012](https://doi.org/10.5281/zenodo.24616012). We checked the 29-page PDF against the [record metadata](https://zenodo.org/api/records/24616012).
* [The 12 December post by @WhatMathMeans](https://x.com/WhatMathMeans/status/2131797854528188898) claims authorship and includes the hydrogen image. The [quoted 9 December post](https://x.com/App0zai/status/2130796015620083983) links to the record above. The account's identity has not been independently verified.
* Pages 1–2 give the metric, electromagnetic solution, chosen energies and numerical table. Pages 3–4 introduce the fluid and discuss the physical interpretation. Page 26 gives the flow periods. Pages 16–20 are the starting point for reviewing the atomic table and image construction. This checkpoint covers selected claims only.

The reviewed file has 982,831 bytes. Zenodo's MD5 is `9b7ac2487a8479c75f3402b2a2a11cb3`. To verify a downloaded copy saved as `paper.pdf` on Linux, run

```sh
printf '%s  %s\n' 042e4de4cad525a66dbae6692657ff031c99121856b6e044081e44c0bf2388a8 paper.pdf | sha256sum --check -
```

### Reproduction record

From the repository root, `python3 -I Poincare-Electromagnetism/checks/check_model.py` passed all six tests on Python 3.12.14. Expect `Ran 6 tests` followed by `OK`. No download is needed.

* Four algebraic checks cover the quaternion frame, Maxwell signs, null field stress and fluid law. They use exact rational arithmetic, including a reversed-frequency control that must fail Faraday's law.
* The period and page 2 checks use floating point. From the printed inputs we get $E_* = 851.404967499694$ MeV, $R = 0.46353260$ fm, $\omega = 1.29351185\times10^{24}$ per second and $V = 1.63828462\times10^{-47}$ cubic metres, to the displayed precision. The code records the tolerances. Reproducing these numbers checks arithmetic only.
* The tests sample inputs. The argument for all times, all points and all positive amplitudes is in the derivation.

## Where to resume

1. **Identify the source of gravity.** Start on page 3. Look for an explicit source in addition to the classical field. If one is proposed, compute its energy, momentum flux, spatial stresses and trace. Test whether the total tensor is conserved and gives the proposed expansion. If the fluid is simply postulated, keep the result conditional.
2. **Test the hydrogen claim.** Page 16 lists the hydrogen ground configuration and an ionization energy of 13.6 eV. Trace which atomic data enter as inputs. Recover a reproducible mapping from the number and zeta formulas to the sixteen displayed views, including the represented quantity, spatial coordinates, units and color scale. Specify an independent observable, such as a transition energy, before comparing with measured data. A picture alone cannot establish an atomic structure.
3. **Separate space from the field.** Identify any equation that derives the spacetime metric or selects $I^*$ from physical data. Check it against the $\mathbb{RP}^3$ example in [§3](DERIVATION.md#3-what-the-construction-selects).
4. **Make the information claim testable.** Define the information measure and the gravitational observable. Separate the energy already carried by a physical signal or storage medium from any proposed extra gravitational contribution. Record a quantitative prediction and a control with the same ordinary stress tensor.

For each new finding, give the source pages, the assumptions, a falsification test and the result. Keep changes to the source version explicit.
