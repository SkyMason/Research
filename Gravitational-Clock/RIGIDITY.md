# What integrated clock readings can determine

Suppose two experiments agree on the bounded clocks obtained by stopping the increase in the exponential at every positive rational cap. Could their underlying focusing operators still differ? The answer depends on **what is ordered, what is averaged and how the angular resolution is increased**.

The argument below gives a conditional route to an infinite-dimensional window in [arXiv:2611.34924v4, (5.48c)](https://arxiv.org/pdf/2611.34924v4#page=53). The first theorem is independent of the gravitational model. The application uses explicit assumptions on the physical operators and the ultraviolet limits. A comparison example shows why the extra assumptions matter.

## 1. A rigidity theorem without a trace

Let $0\le T_t\le I$ be a measurable increasing path of self-adjoint operators on a complex Hilbert space for $0<t<1$. Suppose every unit vector gives the same spectral distribution $\mu$ after averaging over time. Equivalently, for every continuous $f$,

$$
        \int_0^1 f(T_t)\,dt = \left(\int f\,d\mu\right)I .
$$

Then **$T_t$ is the scalar quantile of $\mu$ almost everywhere**. In an everywhere-ordered path at most countably many cuts can be nonscalar. The theorem permits noncommuting operators and continuous spectrum.

The [proof](notes/quantile.md) fixes a cut and separates the fraction of each spectral bin occurring before it from the fraction occurring after it. Monotonicity controls two operator inequalities for the conditional fractions. Approximate spectral edge vectors then show that a nonscalar cut would have to fall in a gap of the common distribution. Each such cut can be indexed by a rational number in the gap.

## 2. Application with just the original harmonic cutoffs

Fix $A,G_N,\hbar>0$ and $0<\epsilon<1$. Write $r_0=A/(4\pi)$, $r_h(y)=\rho_y^2$, $x=\log(r_h(y)/r_0)$, $a(h)=\int\sqrt{r_h}\,d\Omega$ and $\Delta=1-\epsilon$. Use the centered Gaussian with equal radiation widths across angular labels and positive nonconstant log-area widths with summable $H^4$ second moments. The following are the main assumptions. The notes give the measurability and domain details.

* At finite resolution each bounded spectral factor acts only on the radiation oscillators in the angular evaluation directions. With these directions fixed by rotation, the dependence on the angle and corner is only through $x$.
* For each positive rational $R$, the resolvents of the clocks using $e^{\min(X,R)}$ converge weakly at one positive parameter to the physical capped clock for a common family of positive self-adjoint focusing operators $X_y(v)$.
* The physical bounded factors act within the incoming space. They are measurable operator functions of $(y,x,v)$ in the corner representation. This permits arbitrary action on radiation. The family increases in form order in time in each fiber.

The [bounded profile theorem](notes/cap_profiles.md) identifies the averaged cap as a scalar on radiation. The [local identification lemma](notes/width_concentration.md), §2, recovers the time integral at individual angles by varying the log-area field. All rational caps determine the time-averaged spectral law. Apply §1 above to $T=I-(I+X)^{-1}$, which increases in operator order. Thus at almost every angle the earlier physical focus is a scalar $q_x(t)$, where $t=(v-\epsilon)/\Delta$.

At this point $q_x$ can still vary with density. The precise test for survival is local integrability of

$$
                F(x)=\Delta\int_0^1 e^{q_x(t)}dt
$$

on a neighborhood of $x=0$. The [survival guide](CORNER.md) explains the equivalence. Even a finite terminal value almost everywhere allows a logarithmic spike making the integral of $F$ infinite in every such neighborhood. Section 4 of [the rigidity proof](notes/quantile.md) gives an example.

## 3. Two additional tests that force survival

Either test below suffices under the stated covariances and identifications. For this step require order through the terminal cut and at least one nonzero vector of finite terminal form on a positive-measure set of angles. The vector may depend on the angle. A genuine self-adjoint terminal focus at almost every angle suffices. The terminal form is for **$X_y(1)$ itself**. No trial vector for its exponential is assumed.

| Test | Extra condition on the limits | Reason |
|---|---|---|
| [Split harmonic cutoffs](notes/split_cutoffs.md) | Hold the position count $k=L+1$ fixed within each comparison. Use momentum counts $2k,k/2,3k,k/3$, choosing $6\mid k$. At each rational cap, all four clock resolvent paths approach the physical capped clock. | The normalized pair in the two experiments for each ratio has exactly the same Gaussian law. Only the argument $x$ changes. Each cap profile acquires two incommensurable periods. |
| [One nearby dual basis](notes/angular_mixed.md) | At each rational cap, a single explicit sequence of matched angular counts in one smooth dual basis approaches the physical capped clock. It contains ordinary harmonic sections. Keep the original Gaussian in harmonic coordinates. | Four regions of the sphere sample distinct mixtures of translates of one profile. Equal first and second moments give the same active state. Taking differences forces the two periods. |

Both tests require covariance of the finite realizations, including domains, under the indicated canonical substitutions. The limits in these tests are **additional to the common-cutoff prescription** of §4.4. Each forces the capped profiles to be constant in $x$. Hence there is one nondecreasing scalar trajectory $\lambda(v)$ almost everywhere, independent of angle and density. If it were essentially unbounded, order at a good terminal angle would rule out any nonzero vector of finite terminal form there.

It follows that $c=\int_\epsilon^1 e^{\lambda(v)}dv$ is finite. The clock is multiplication by $cA/a(h)$ with the exact incoming ranks

$$
 \operatorname{rank} P_\ell|_{K_A} =
 \begin{cases}
 0 & \ell\le c\sqrt{r_0},\\
 \infty & \ell>c\sqrt{r_0}.
 \end{cases}
$$

The first line includes equality since the maximizing constant corner has probability zero. The second uses a corner neighborhood of positive probability and arbitrary orthogonal radiation vectors. Equations (4.27) and (5.6) would then disprove the claimed finiteness for such a fixed finite threshold. Neither test has been established for the nonlinear reconstruction.

## 4. An attempted falsification

[One smooth comparison symbol](notes/angular_intrinsic.md) uses the same dual basis as in the second test. It preserves the endpoint positions and the ordering of the positive square while changing the interior evolution. All its exponential factors are bounded by two. Both subsequences converge on every smooth classical input. For the example in §4 the limiting **quantum** windows at a single threshold near $0.62499691236947$ have ranks zero and infinity. The proof gives exact inequalities on either side of the threshold. There is also a discrepancy on finite Schwartz sources of (C.19). Thus even the finite Weyl relations and smooth classical agreement cannot establish the needed convergence.

## 5. An alternative using only the ordinary cutoffs over several Gaussian states

The [binary test](notes/widths.md) varies the position widths by a bounded factor at each radial frequency. It gives a precise lack-of-convergence alternative if the terminal profile is nonconstant. The [integrated version](notes/width_concentration.md) uses only bounded cap increments. To obtain its concentration condition, one can test a **single time moment** from the bounded energy of (4.44) in addition to the full capped clocks. The identity and inequality to verify are (Q15)–(Q17) in [the rigidity proof](notes/quantile.md). The finite estimates (Q18)–(Q21) quantify the required accuracy.

[The offline controls](checks/check_rigidity.py) use rational arithmetic for the paired angular directions, the four laws and a finite dual projection, the two limiting thresholds, the flux cancellation, threshold errors and edge inequalities. They test algebra used in these proofs. They cannot identify the physical domains and limits.
