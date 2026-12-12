# Prior work and what it settles

See also [the equation crosswalk and extended review](PRIOR_CLAIMS.md) for 20 Zenodo files, the Lean rerun, two corrected domain arguments and [the source manifest](results/sources.json).

## Source

V. Chandrasekaran, [arXiv:2611.34924v4](https://arxiv.org/abs/2611.34924v4), version stamp 9 December 2026. PDF SHA-256 at review time was `f2f0cc151d360c542f4792d46c79007e699aee1cbcea26e7e4cbb75a1757c919`. Page numbers below refer to this version. Earlier papers can use different equation numbers.

| Part of the source | What we can use | What still needs justification |
|---|---|---|
| [§4.3–4.4](https://arxiv.org/pdf/2611.34924v4#page=29), (4.9)–(4.18) | Product Gaussian, finite-mode Weyl relations, ordered positive squares, a limit for certain switched sources | Nonperturbative domains for nonlinear point fields and their squares |
| [Appendix A.4](https://arxiv.org/pdf/2611.34924v4#page=76) | Smooth reconstruction uses radiative data and corner positions. Corner momenta are unshifted after reconstruction. | Carry this independence into a closed operator's domain |
| [§5.1–5.2](https://arxiv.org/pdf/2611.34924v4#page=43), [C.2](https://arxiv.org/pdf/2611.34924v4#page=83) | (C.12)–(C.15) raise a focusing cap on specified forms and allow projection to a proper form-domain closure. | A nonzero domain after removal of mode cutoffs. Footnote 23 calls the quantum tail estimate heuristic. [§7.2](https://arxiv.org/pdf/2611.34924v4#page=68) explicitly leaves full density open. |
| [§4.8](https://arxiv.org/pdf/2611.34924v4#page=41), [§5.4](https://arxiv.org/pdf/2611.34924v4#page=48) | (4.52)–(4.54) control composition with fixed finite-norm external states. (5.39c) gives a strictly positive lower weight on the cut. | An independent convergence rule for the varying doubled vectors in (D.22). [E.17](https://arxiv.org/pdf/2611.34924v4#page=102) invokes (5.48c). |
| [D.2](https://arxiv.org/pdf/2611.34924v4#page=91), [F.2–F.3](https://arxiv.org/pdf/2611.34924v4#page=103) | (D.34c) is an oscillator estimate. (F.9b) concerns a linear insertion. | Control the same bounded insertion in (5.42) and justify a nonzero exact signal with the scale hierarchy of (5.35). (F.17e) is an estimate using a saddle expansion. |

## Checks of related claims

**C. J. Mogni, [arXiv:2611.40520v1](https://arxiv.org/abs/2611.40520v1), §§3–6.** Proposition 5.1 and Corollary 5.2 survive the version change. To verify, put $W=C_b^*C_b$ and use $mI\le W\le I$ from v4 (5.39c). For a rank-$n$ orthogonal projection $Q$,

$$
mn\le \mathrm{Tr}(QWQ)\le n,\qquad
\frac{\mathrm{Tr}(QWQF)}{\mathrm{Tr}(QWQ)}\le\frac{r}{mn}
$$

for any rank-$r$ projection $F$, since $0\le QWQ\le I$. The first pair of bounds makes a finite ordinary closed norm equivalent to finite dimension. The second bound rules out matching a fixed positive finite-rank probability along growing cuts. A normal state on the full operator algebra must assign positive probability to some rank-one projection. Normality of the closed limit needs its own proof. The positive linearized result (Corollary 3.2), the conditional nonlinear argument (Theorem 4.2 and Assumption 1) and the vacuum-subtracted quadratic result (Theorem 6.1) have different hypotheses. The quantum remainder estimate is the missing input to applying Theorem 4.2 here.

**A. M. Silva, [arXiv:2611.36695v1](https://arxiv.org/abs/2611.36695v1), §§5–6.** The construction changes the clock by sampling vertex times and subtracting the vacuum term for linearized gravity. For a projection in the stated local algebra, a separating vacuum implies $P\Omega=0\Rightarrow P=0$. This checks that implication. The exponential moment in (17) concerns the sampled model. An infinite mean is compatible with nonzero low spectral weight, e.g. the law $\Pr(T=2^k)=2^{-k}$ for integers $k\ge1$.

**D. S. Ageev, [arXiv:2612.15375v1](https://arxiv.org/abs/2612.15375v1), discussion around (366).** A physical scalar shift commuting with a nonzero finite-rank $P$ and a covariant normalized position POVM would give a translation-invariant probability by taking the normalized trace in $P$. The disjoint translates of $[0,1)$ would have equal probabilities with sum one, which is impossible. The vacuum corner variable in v4 requires a separate symmetry proof. The higher-dimensional treatment of gluing explicitly introduces additional assumptions.

**H.-M. Zhang and L.-H. Liu, [arXiv:2612.07567v1](https://arxiv.org/abs/2612.07567v1), §3.** For spectrum contained in $a+\delta\mathbb Z$ the unitary at rapidity $2\pi/\delta$ is scalar, so every conjugated observable returns exactly. This tests an area lattice. Even a three-point spectrum $\{0,1,\sqrt2\}$ need not have a common nonzero return time.

## Scope of the search

On 12 December 2026 UTC, [INSPIRE record 3233777](https://inspirehep.net/literature/3233777) returned seven citations in a [reverse-citation query](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A3233777). We screened the titles and abstracts, retrieved the four directly relevant texts above, and checked the indicated arguments. The other three records were 2607.10663, 2612.00124 and 2610.19149. A title search for “gravitational clock”, “null-cone description” and “algebraic quantization of gravity” gave no additional direct resolution. This is a bounded search, not a claim of novelty or an exhaustive review.

We also checked [unsolved-science at 158b582](https://github.com/Okidoki9903/unsolved-science/tree/158b582baf8524c489f8025c42cd0e3f1e61ef6f). We repeated the scan at [89d8aae](https://github.com/Okidoki9903/unsolved-science/tree/89d8aae1d0fee4a00bfa22814e604d664a863f77). The 13 changed files were in tools, tests, verifiers and the web interface. All submission blobs were unchanged. At both revisions searching the bytes of all 7,422 regular files for the paper ID and related terms found two references to “causal diamond”, both in PHYS-0003 artifacts about the cosmological measure problem. Neither identifies this clock or a proof of (5.48c). The repository is useful for tracking failed approaches. Its coverage and status labels cannot establish a mathematical result. The optional scan in [checks/scan_catalog.py](checks/scan_catalog.py) documents the search terms and checks the Git objects against the pinned tree. It reads data without executing external code.
