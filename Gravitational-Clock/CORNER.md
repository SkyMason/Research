# Does even one incoming state survive?

A bounded test can settle this question **under explicit assumptions on the mode limit**. In the class below it needs a single angular direction and the active radiation vacuum. There is no estimate yet for that test in the nonlinear theory of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). This guide separates the quantities one could compute from the hypotheses needed to use them.

## One integral to estimate

Fix $A,G_N,\hbar>0$ and $0<\epsilon<1$. Write $\Delta=1-\epsilon$, $r_0=A/(4\pi)$, $r=\rho_y^2$, $x=\log(r/r_0)$. Use the independent centered corner Gaussian with positive widths and summable $H^4$ second moments. At each resolution $j$ suppose the capped exponential at $y$ acts only on the angular evaluation direction in each retained radiation channel. After rotating that direction to a fixed axis, assume its dependence on angle and corner is only through $x$. This includes the choice of domains. Let the angular cutoff tend to infinity. Denote the active radiation vacuum by $\Omega_j$ and the positive focus by $X_j(x,v)$. At focusing cap $R$, compute

$$
 I_{j,R}(\eta)=\int_{-\eta}^{\eta}\int_\epsilon^1
 \big\langle\Omega_j,e^{\min(X_j(x,v),R)}\Omega_j\big\rangle\,dv\,dx .
$$

Each integrand is between $1$ and $e^R$ and uses the spectral calculus of the **ordered** focus.

* **Survival.** Suppose at each fixed integer cap the clock resolvents at one positive parameter converge weakly to the actual capped clock resolvent. Then a fixed, finite incoming window is nonzero precisely when $\sup_R\lim_j I_{j,R}(\eta)<\infty$ for **some** $\eta>0$. The rank is then infinite. With (5.6), that disproves (5.48c) at such a threshold. The same bound for **all** $\eta>0$ is equivalent to a dense form domain.
* **Loss for every schedule.** Even without convergence at fixed cap, strong loss of every fixed window along every schedule $R_j\to\infty$ is equivalent to $\sup_R\liminf_j I_{j,R}(\eta)=\infty$ for **every** $\eta>0$. This alone does not establish finiteness on $H_\omega$.

[The proofs](notes/cap_profiles.md) also give convergence in the strong operator topology when the fixed-cap weak limits exist. The first equivalence uses the cap removal in (C.14). The last example gives three different limits from one sequence by changing how the cap grows. Even a smooth, cumulative, positive prescription allows this. Identification of the physical limit in mode count is a separate premise.

## Locating the first accepted reading

At each cap the profile is the inner integral in $I_{j,R}$. In the convergent case let $F(r)$ be the increasing limit over caps of the weak-* profile limits, evaluated at $x=\log(r/r_0)$. The scalar cost is $\int rF(r)\,d\Omega/\int\sqrt r\,d\Omega$ for the random corner field. The [two-value formula](notes/scalar.md), §6, gives its essential infimum. If survival is possible, take the maximal interval of local integrability of $F$ through $r_0$. For each pair $r<r_0<s$ there, assign the unique probabilities with mean $r_0$. The essential infimum of the corresponding ratios is the first possible reading $L_*$. At equality the window is nonzero precisely if $rF(r)-L_*\sqrt r=d(r-r_0)$ almost everywhere on a neighborhood of $r_0$ for one constant $d$.

The [dipole and quadrupole tests](notes/axial.md) use normalizable preparations concentrating at $h=t y_3+u(y_3^2-1/3)$. A small dipole alone tests local integrability. A countable family with $u=0,1/n$ identifies the entire bounded profile. Dipoles alone leave a nontrivial ambiguity. Section 4 gives a different test with a common prescription across an interval of total areas and a counterexample to replacing its category hypothesis by full measure.

## Other sufficient tests

| What can be controlled | What follows |
|---|---|
| A finite uniform bound on terminal focusing and cumulative order | [Scalar analysis, §7](notes/scalar.md) gives an infinite-rank trial space without requiring commutation of earlier focusing operators. |
| The terminal focus is a scalar function of $x$ and earlier operators act fiberwise in the corner and lie below it in form order | [Corner regularity, §§1–7](notes/corner_regular.md) gives sufficient conditions for survival. In particular half a derivative in a single dipole direction of $e^{iX_y}(1+X_y)^{-1/2}\Omega$ gives all local exponential moments. Both the derivative order and the decay exponent are sharp for these tests. |
| The same hypotheses and small dipole displacements of the terminal phases | [The phase correlation test](notes/dipole_criterion.md) uses a little-o bound on averaged squared displacements. It also identifies a restriction on approximation by incoming operations in operator norm. |
| Covariant finite terminal operators at two ordinary angular cutoffs for $N+1=4^j$ radial modes | [The squeeze test](notes/squeeze_transfer.md) gives a rate using only two heat expectations per operator. This implies a scalar terminal limit with all local exponential moments. Using the result for the clock still requires identification with the physical limit and control of earlier fields. Section 7 shows why the last step matters. |

The [angular guide](ANGULAR.md) covers more general corner mixing. The [prior claims review](PRIOR_CLAIMS.md) explains why existence of a finite-cost vector is still at issue in v4. The checks in [check_profile.py](checks/check_profile.py) and [check_squeeze.py](checks/check_squeeze.py) are finite controls on the calculations.
