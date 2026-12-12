# What survives averaging over angle?

This guide covers the incoming representation $K_A$ of [arXiv:2611.34924v4, §§4.3–4.4](https://arxiv.org/pdf/2611.34924v4#page=29). Keep $A,G_N,\hbar,\epsilon$ fixed. Write $J=(L+1)^2$ for the number of retained spherical harmonics and $R$ for the focusing cap of (C.12). The number of radial cosine modes can grow at any rate.

**Result under a specified construction.** Suppose that at each resolution the bounded factor at $y$ acts on the corners and on the radiation evaluated at $y$, with identity on the other radiation modes. Suppose the fixed-cap clock resolvents are weak operator limits of the corresponding weighted angular integrals **after inversion**. Then every incoming clock window has the form $P_{\rm corner}\otimes I_{\rm radiation}$ and hence has rank zero or infinity. These premises allow arbitrary mixing of the corners and the active radiation, and arbitrary particle production in intermediate states.

This result removes a common-domain assumption from an earlier [operator test](notes/spectators.md). Applying it to (5.48c) requires a nonzero window and verification of the bounded factors and the limit prescription. A mode limit and the subsequent cap removal in (C.14) are distinct operations.

## Which result to use

| Information available | Result |
|---|---|
| The corner is fixed, or the bounded factors are decomposable in the corner data | [Angular average, §§1–2](notes/angular_average.md) gives a sector norm estimate for the resolvent and a scalar test in the vacuum. It holds uniformly on the moving sector of at most $K$ particles if $(K+1)e^R=o(J)$ at each fixed bounded density. |
| Arbitrary mixing of the corners, fixed cap | [Products and inverses](notes/angular_products.md) proves the result above by testing where a product can act on a creation operator. No common test domain for unbounded fields or pointwise convergence of the angular integrands is needed. |
| Arbitrary mixing, growing cap | [Quantitative estimate](notes/angular_rate.md) gives an error of order $(e^R\log^2 L/L)^{1/3}$ on fixed occupation matrix elements when this expression tends to zero. Optimality in this setting is open. |
| A common core for the capped forms with the bounds of (C.12) | [Angular average, §3](notes/angular_average.md) gives a shorter argument on matrix elements of the forms. Even norm resolvent convergence at every cap need not provide those matrix elements, as the [corner example](notes/form_gap.md) shows. |
| A lower bound is needed on the full, possibly unbounded, angular cost at fixed corners | [The one-angle variational test](notes/angular_domain.md) gives a sufficient condition for all incoming windows to vanish strongly. It includes a dual formula and an exact oscillatory integral for the weighted contribution of all Hermite levels. |

## Why focus on one angle?

At a fixed angle each channel uses the single unit vector $u_y=\sqrt{4\pi/J}(Y_i(y))_{i\le J}$. Its squared overlap with any one fixed angular label is $O(J^{-1})$. In an angular average this gives more control than the pointwise statement suggests. A vector with a large number $n$ of active particles and at most $m$ spectator particles incurs an angular averaging factor bounded by $C(m+1)/(Jn)$ for the exact active count. The gain of $1/n$ is proved by integrating tensor powers of the Legendre kernel. It compensates a first moment of the number operator even for an input with infinite global number expectation.

For a nonnegative local form $q_y$ in the normalization of (1)–(2) of the [variational test](notes/angular_domain.md), compute

$$
 V_J=\int\inf_{\langle\Omega,\psi\rangle=1}
       \big(q_y[\psi]+J\|\mathcal N^{1/2}\psi\|^2\big)
           \,\frac{d\Omega(y)}{4\pi}.
$$

Here $\Omega$ and $\mathcal N$ are the active vacuum and number operator. The vector in the infimum need not have unit norm. Divergence of $V_J$ suffices for strong loss of every fixed finite window under the stated angular decomposition. This reduces a question about entangled states over the whole sphere to estimates at individual angles. A lower bound using only a finite input matrix would need an error bound for the discarded levels. Equations (11), (13) and (16)–(18) in that note specify three ways to check this issue.

## Attempts to falsify the reduction

[Angular average, §4](notes/angular_average.md) gives a family with an identity limit at fixed cap, but a rank-one low window if $e^R$ grows on the scale of $J$. A second example breaks the scalar resolvent comparison even on the vacuum. Both use auxiliary positive squares. Neither satisfies the prescribed nonlinear reconstruction. Their purpose is to test any argument that exchanges the mode and cap limits.

[Exact controls](checks/check_angular.py) check the Fourier moments, finite noncommuting products with angular masks, inverse-number integral weights, Hermite normalization and the Schur error. These tests leave the existence, domain and limiting matrix elements of the actual (4.16) open.
