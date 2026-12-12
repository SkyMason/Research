# Which claims address the dimension question?

**Status on 12 December 2026 UTC.** In the checked arguments we found no proof or counterexample for the full [equation (5.48c)](https://arxiv.org/pdf/2611.34924v4#page=53). Several nearby questions can be set aside. A proof of the open gluing rule is already available, and by itself it cannot justify the closed trace. The zero-point obstruction for a free pinned field has several proofs. A positive answer for a filtered Wick kernel would not identify the spectrum of the original ordered operator.

The [arXiv review](LITERATURE.md) covers the source, INSPIRE records and the unsolved-science catalog. This supplement covers DataCite and Zenodo, including an executable check of a formal proof. The links below use specific versions. Only the identified statements were checked. The incoming window may be empty. This would give dimension zero there, leaving the rest of the GNS space to be treated.

## Read the equation number in its own version

| arXiv version | Weyl relations / focusing | Clock form / cap limit | Open composition | Lower weight | Signed cut | Dimension |
|---|---|---|---|---|---|---|
| [v1, 25 Nov](https://arxiv.org/pdf/2611.34924v1) | 4.20 / 4.22 | 4.27 / C.13 | 4.29 | 5.30c | 5.38 | 5.39c |
| [v2, 30 Nov](https://arxiv.org/pdf/2611.34924v2) | 4.14 / 4.16 | 5.5 / C.14 | 4.41 | 5.35c | 5.43 | 5.44c |
| [v3, 3 Dec](https://arxiv.org/pdf/2611.34924v3) | 4.14 / 4.16 | 5.5 / C.14 | 4.52 | 5.35c | 5.43 | 5.44c |
| [v4, 9 Dec](https://arxiv.org/pdf/2611.34924v4) | 4.14 / 4.16 | 5.5 / C.14 | 4.52 | 5.39c | 5.47 | 5.48c |

All dates above are in 2026. The table maps the function of each equation. For instance the old **conclusion** (5.39c) has the same number as the new **weight bound**. The definitions of canonical variables and the discussion of limits must also be checked. In v4 §4.4 the radiative variables are cosines on half the diagonal of the characteristic problem. Sines of a pinned metric variation in Appendix D enter a comparison in a one-loop count.

## The formal proof

[Zenodo 24957502](https://doi.org/10.5281/zenodo.24957502) advertises formalization of finite-dimensionality. We checked the source of the theorem inside the versioned ZIP and ran Lean 4.36.0 directly on that one file. The [compiler output](results/lean-24957502.txt) includes the definition, signature and axiom report. The theorem `causal_diamond_tensor_bound` takes **natural numbers** $d_1,d_2,B_1,B_2$ and assumes

$$
 d_i\le2^{B_i},\qquad 4l_P^2 B_i\le k_B A_i,\qquad A_1+A_2\le A.
$$

Multiplication and addition give $d_1d_2\le2^{B_1+B_2}$ and $4l_P^2(B_1+B_2)\le k_B A$. Lean accepts this implication and reports the standard propositional extensionality axiom. There is no infinite cardinal, clock, Hilbert space, or proof of either input bound in the statement. It cannot be applied to the dimension of an arbitrary spectral projection without first supplying the missing finite bound.

## Closing the cut

* [Wang, 24571102](https://doi.org/10.5281/zenodo.24571102), Theorem 2. In the two-area control model with multiplicities $rn,n$, exactly $n$ pairs contribute to the boost response. Put $\gamma=1-\cos(\eta(s_1-s_0)/(2\pi))>0$, $w_i>0$, and $\delta=2\sqrt{w_0 w_1}\gamma/(w_0+w_1)$. The raw signed value is $n(2\sqrt{w_0w_1}\gamma-(rw_0+w_1)\delta/2)$. This goes to positive infinity for $r=1$ and negative infinity for $r>2+w_1/w_0$. Both projections increase to identity, and every fixed open overlap converges. This is a counterexample to the **inference** used after v4 (5.47). The model does not realize (4.16).
* [Sherwood, 24572346](https://doi.org/10.5281/zenodo.24572346) and [Candler, 24618332](https://doi.org/10.5281/zenodo.24618332), v1.6 of the latter. The lower bound $W\ge mI$ turns a finite identity amplitude into a bound on the number of states. A stronger useful observation concerns the subtracted probe in (5.46). If the raw signed sums on the special cycles are **bounded below** and the normalized response is uniformly less than the subtraction by a fixed positive margin $\delta'$, then $Z_P[X]\le-\delta'm\,\mathrm{rank}(P)$ rules out unbounded ranks. The margin can be obtained by refining the cycles under the nonzero-gap hypothesis of the argument. Open composition alone supplies no such lower bound. Candler's [bibliography clarification](https://github.com/nousentllc/chandrasekaran-section-5-2-review/tree/d6027fde66c60fcdf4cabf3518311fa5563d220a/reviews/v1.5-clarification) was checked separately from the PDF link. Sherwood's [24588378](https://doi.org/10.5281/zenodo.24588378) supplied metadata only in the checked record.

## Clock operators and their domains

| Work | What survives checking | Remaining limitation for v4 |
|---|---|---|
| [Anonymous, 24563185](https://doi.org/10.5281/zenodo.24563185) | Local smeared commutators force infinite positive focusing in a pinned linear field. The Weyl, normal and Wick prescriptions differ. | The nonlinear extension in Proposition 8.1 needs the shrinking-scale estimate (H). See the [detailed checks](notes/uv_review.md). |
| [Baraiya, 24577549](https://doi.org/10.5281/zenodo.24577549) | In Lemma 1, the two Fourier coefficient lists are $(1/2,-1/4)$ on sines and $(1/4,-1/4)$ on cosines. Orthogonality gives the squared norms $5/32,1/16$ and derivative pairing $\pi/4$. The uncertainty lower bounds add over disjoint intervals. | Theorem 1 requires a clock dominating the integrated linearized square with round corners. The numerical normal-ordering examples are not used. |
| [Zhuk, 24653684](https://doi.org/10.5281/zenodo.24653684) | The strict two-quadratic obstruction is valid with a corrected kernel calculation. We reproduced Table 2, certified a low-mode inequality and proved the high-resolution result for **all coupled modes** in the sine model. | Isolated pairs alone do not give that limit. Our [sine proof](notes/hardy_review.md) and [reflected cosine proof](notes/quadrature.md) are for quadratic clocks. Even a small bounded perturbation can restore a nonzero domain. |
| [Romero, 24733337](https://doi.org/10.5281/zenodo.24733337), Theorem 1 | Given (10) and the stated positive gap and compact resolvent of the one-particle comparator, a bounded total cost allows finitely many particles in finitely many modes. Min–max yields finite rank. | Theorem 1 explicitly filters the pair block of a Wick kernel, retains one chiral polarization and fixes a filtering scale. We checked the implication and the change in prescription, without certifying the full counting asymptotic. |
| [Perreault, 24882013](https://doi.org/10.5281/zenodo.24882013), v1.2.3 | The affine exponential tangent and weighted Schwarz inequality hold for finite coefficients. We obtained the entire domain classification for the first pair. At the reported vacuum threshold the integrated expectation is still finite for $N=1$. | Integrable endpoint singularities invalidate the strict integrated threshold following Lemma F. The [calculation](notes/two_cells.md) keeps the sign bracket, free polarization and log grid of that model. |
| [Perreault, 24962199](https://doi.org/10.5281/zenodo.24962199) | For the anti-Wick prescription the classical inequality integrates against a positive probability. Coherent analysis is an isometry, hence compression gives the Schwarz inequality. We verified the one-mode threshold and extended the obstruction to every input. | Quantizing the classical exponential this way changes the operator. For the two-polarization classical symbol even an individual cut gives [zero anti-Wick domain](notes/two_cells.md) at any finite resolution. |
| [Hamam, 24737872](https://doi.org/10.5281/zenodo.24737872) and [Ghadi et al., 24734093](https://doi.org/10.5281/zenodo.24734093) | The attached READMEs specify the comparison quantities. The former concerns a linearized zero point on a round cone. The latter counts modes of a quadratic shear and twist budget. | Scope checks on the data releases. We do not infer the interacting clock spectrum from the code or certify the numerical tables here. |

## Different observables and controls

* [abelest, 24890886](https://doi.org/10.5281/zenodo.24890886) considers cap variations and [24905601](https://doi.org/10.5281/zenodo.24905601) studies implementation of a symplectic diagonalization. [Iizumi, 24706813](https://doi.org/10.5281/zenodo.24706813) studies coding under a cost constraint. The [four-paper audit](notes/uv_review.md) includes a sequence of pinned Weyl displacements converging differently when the reflected zero modes are retained.
* [Perreault, 24865881](https://doi.org/10.5281/zenodo.24865881), section on the shear-energy gap. A terminal layer of width $\eta=e^{-K/4}/K$ and speed squared $K/\eta$ costs at most $\eta e^{K/4}=1/K$ in classical excess clock and has unweighted shear energy $K$. This suffices for the comparison failure. The clock estimate by itself cannot bound the unweighted energy. Separate expansion or perturbative hypotheses still matter.
* [Eriksson, 24644570](https://doi.org/10.5281/zenodo.24644570), Theorem 2(a). The moment identity follows by integrating $\ell^p-u^p$ over the finite weighted count. If $\mu_1(\ell)\to q\in(0,1)$, $F(\ell)=\ell^{-1}\int_0^\ell Z(t)dt$ satisfies $\ell F'/F=\mu_1/(1-\mu_1)$ almost everywhere and $F/Z\to1-q$. Integrating over fixed multiplicative intervals gives $Z(x\ell)/Z(\ell)\to x^{q/(1-q)}$ for $0<x<1$. This uses finite nonzero normalization as input.
* [Lee, 24623682](https://doi.org/10.5281/zenodo.24623682) checks selected formulas. Divisor grouping in the Gaussian series gives real coefficients $1/12,-1/96,-1/1536$ for $d=1,2,4$ in the report's units. The $d=4$ imaginary sign is negative from the phase on odd indices. These are useful arithmetic controls.
* [Takahashi, 24864794](https://doi.org/10.5281/zenodo.24864794), Theorem 3.2. Cauchy–Schwarz gives $\langle e^X\rangle\langle e^{-X}\rangle\ge1$ on one classical generator. Applying the identity to two noncommuting operator exponentials requires new hypotheses. [Beckingham et al., 24572327](https://doi.org/10.5281/zenodo.24572327), §8, distinguishes a type I algebra from finite dimension. $B(\ell^2)$ already witnesses that distinction.

## Rechecking these results

The [source manifest](results/sources.json) has SHA-256 values for 8 arXiv PDFs and 20 Zenodo files, including the exact member used in each ZIP. The search included DataCite queries for [the paper identifier](https://api.datacite.org/dois?query=%222611.34924%22&page%5Bsize%5D=100), [the title phrase](https://api.datacite.org/dois?query=%22quantization%20of%20gravity%20from%20the%20null%20cone%22&page%5Bsize%5D=100), [null cone](https://api.datacite.org/dois?query=titles.title%3A%22null%20cone%22&page%5Bsize%5D=100&sort=-created), [causal diamond](https://api.datacite.org/dois?query=titles.title%3A%22causal%20diamond%22&page%5Bsize%5D=100&sort=-created), gravitational clock, gluing and clock-restricted gravity. Results can change. We screened for direct relevance and did not attempt a census of every lattice construction, derivative publication or article that cites the source.

From this directory, run the following for an offline manifest check, an optional byte-for-byte comparison of selected public files, and an optional compiler rerun. Supply an installed Lean 4.36.0 executable for the last command.

```sh
python3 -I checks/sources.py
python3 -I checks/sources.py --fetch 2611.34924v4 24653684 24882013
python3 -I checks/sources.py --fetch --lean "$(command -v lean)"
```

Omit the identifiers after `--fetch` to verify all 28 files, or use `--local PATH` with the paths in the manifest. The compiler option checks just the pinned declaration file with three inspection commands. It loads no project build script. The [standard checks](checks/run_all.py) run offline and include the isolated sine certificate, arithmetic examples and the two-cell threshold tests.
