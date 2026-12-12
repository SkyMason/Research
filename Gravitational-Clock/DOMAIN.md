# Why the domain of the ordered second velocity matters

This is a guide to a result for a finite reduction of (4.16) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4#page=31). The result addresses the existence of the operator used in the proposed state count. The full state count in (5.48c) remains open in this investigation.

## The result at one angle

Keep both polarizations and only the constant radial cosine. Keep all spherical harmonics through degree $L$. At fixed corner data and angle $y$ the effective parameters are

$$
 D=(1-\epsilon)/2,\qquad
 \gamma=\hbar\frac{(L+1)^2}{4\pi D},\qquad
 t(v)=\frac{8\pi G_N}{\rho_y^2}\left(\frac1\epsilon-\frac1v\right).
$$

The positive form in (4.16) uses the squared norm of the second velocity $e^{\widehat z^1}\partial_v\widehat z^2$. In the natural ordering, **if $t(v_0)\gamma>3.54$, the only input with a square-integrable second velocity up to $v_0$ is zero**, in this conditioned finite model. Even a weak product test suffices. The number is a sufficient bound, with no claim of optimality. [Theorem 1 and §6.1](notes/pointwise.md) give a slightly sharper constant and cover positive-measure sets of times.

At large enough finite angular degree the inequality holds on a set of angles of positive measure for every corner, by $\int\rho_y^2\,d\Omega=A$. No nonzero input has a common finite column almost everywhere. With just one fluctuating nonconstant log-area coefficient, even the fixed-angle direct integral fails density at any angular resolution. A positive self-adjoint focusing operator on the whole space cannot have this natural square-root domain there. Assigning zero projection to states outside a domain closure and establishing a self-adjoint operator on the whole space are different claims.

## How to check the proof

1. [Weyl analysis, §§3.1–3.6](notes/weyl.md) derives the geodesic reduction from (A.44) and (A.45b) and proves essential self-adjointness of the three individual factors. It establishes a core for the inverse exponential. The ordered product satisfies a weak identity, equation (20), even after graph closure.
2. [Weyl analysis, §§3.10–3.14](notes/weyl.md) proves a necessary weighted output estimate. At a large negative output coordinate the composite kernel includes a contribution through a large positive intermediate coordinate. Equations (36)–(43) compute its phase and decay using the first complex roots. The numerical inequalities in that calculation have [rational controls](checks/check_saddle.py).
3. [The time-averaged reduction](notes/saddle_reduction.md) controls the saddle uniformly on growing disks in the input coordinate. [The Fourier argument](notes/uncertainty.md) first treats inputs with two-sided exponential tails and shows how angular evaluation supplies them from the first velocity. This gives a proof under a larger sufficient parameter bound.
4. [The single-angle proof](notes/pointwise.md) handles general inputs. It continues the reciprocal time into a complex rectangle. The contour for the remote part of the kernel is chosen to preserve the coefficient of the quadratic phase. Inside the rectangle this part decays rapidly, while the central integral gains a Gaussian weight. Equations (19)–(22) give a Fourier uniqueness argument with a multiplier that varies with frequency. An additive error in a leading asymptotic would be too large for this inference.
5. [The dual argument](notes/dual_column.md) tests weakly convergent inputs without assuming convergence of a common domain. With the indicated spectral truncations of the individual fields and the focusing cap, every bounded incoming window tends strongly to zero as those truncations are removed at fixed mode count in this regime. Strong convergence alone gives no rank at any finite regularization.

## What survives a change of radial basis

[A nested construction](notes/nested_plateau.md) keeps arbitrarily many radial modes in a single complete smooth orthonormal basis. The change of canonical variables is unitarily implementable. Its projections approach the cosine projections in (P1), which controls first radial derivatives. Every finite span is constant on a shrinking initial interval, so for an initial part of the time integral its classical symbols agree exactly with the geodesic ones. The effective parameter grows fast enough to preserve the obstruction.

No nonconstant finite cosine series can be constant on such an interval. The argument still needs a kernel or adjoint estimate for the genuine two-variable reconstruction in the original modes. Even a vanishing incoming projection would leave the rest of $P_D H_\omega$ to analyze.

## Review targets

The main places to try to falsify the result are the contour deformation and damping margins in (41)–(43), the uniform complex bound (10) of the single-angle proof, the weak spectral truncation in (4) there and the difference between the natural weak product and any alternative proposed domain for (4.16). A useful counterexample should specify its input, domain, cutoff order and the first displayed estimate that fails.
