# A machine-checked implication for the incoming clock

[CornerSymmetry.lean](CornerSymmetry.lean) proves an equivalence. **Under the operator hypotheses below, every positive finite threshold gives a finite-dimensional incoming window if and only if the form domain contains no nonzero vector.** If the domain contains one such vector, every sufficiently high finite threshold gives an infinite-dimensional window. If its normalized cost is at most $L>0$, the closed window through $L$ already suffices.

This is a conditional result about $K_A$ at one fixed $A>0$. The paper's equations (4.27) and (5.6) would carry an infinite-rank result into $H_D$. Zero rank here would leave the rest of $H_\omega$ to analyze. No theorem in this file constructs the nonlinear fields, verifies their symmetry tests or proves existence of a finite-cost vector in [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4).

## Exactly what Lean checks

| Theorem in the namespace `GravitationalClock` | Implication |
|---|---|
| `commute_of_dense_imaginary_test` | For symmetric bounded $C,J$, vanishing of $\operatorname{Im}\langle CJv,v-Jv\rangle$ on a dense set implies $CJ=JC$. |
| `CosineRepresentation.noEigenvector` | If $C$ acts by multiplication by $\cos h$ for a real coordinate with no atoms, it has no nonzero eigenvector. |
| `infinite_window` | In a second, bounded formulation, weak limits of the tested operators and weak polynomial limits of the resulting operator commute with $C$. Any such nonzero window has infinite rank. |
| `Rows.Tests.transfer` | The tests almost everywhere imply invariance of the integrated domain and commutation of $C$ with its extended variational resolvent $T$. |
| `infinite_integrated_window` | Under the scalar moment and support laws, a nonzero integrated window must have infinite dimension. |
| `Rows.Resolves.trial_bound` and `infinite_of_trial` | A unit vector with row costs bounded by $L$ gives $\operatorname{Re}\langle Tv,v\rangle\ge 1/(1+L)$. The additional spectral identities below imply infinite dimension at $L$, including equality. |
| `infinite_above_some_threshold` and `finite_iff_trivial` | A nonzero form vector gives infinite dimension above some finite threshold. If the domain is trivial then all positive finite windows are zero. |

The proof never assumes that the finite-cost states are dense, or that one of the window dimensions is a natural number. It uses the fact that a linear map on a **hypothetical** nonzero finite-dimensional complex invariant subspace would have an eigenvector. This reasoning can be compared with the [prior formal claim](../PRIOR_CLAIMS.md).

## How the hypotheses would follow from a realization

The next paragraphs explain how to specialize the abstract data. The spectral theorem, convergence of the exponential approximation and identification with the operators of v4 in this step are **outside the Lean proof**. Lean takes their stated consequences as input.

**Coordinate and domains.** Write $s=(y,v)$, $d\nu=d\Omega\,dv$ on the sphere times $[\epsilon,1]$. Use $C=\cos h$ for one nonconstant log-area coordinate of positive Gaussian variance. Its level sets have measure zero, even after allowing a vector-valued radiation factor. Take the initial domain $D_0=D(a^{-1/2})$ and $Y_s=\rho_y a^{-1/2}$ with the multipliers of (5.1)–(5.5). Then $C$ is a symmetric contraction preserving $D_0$, and $Y_sCx=CY_sx$ almost everywhere for each $x\in D_0$. For these $x$, $\int\|Y_sx\|^2d\nu=(1-\epsilon)A\|a^{-1/2}x\|^2$. Maps on $H$ in the definition of `Rows` may take arbitrary values off the initial domain.

**Local test.** Suppose the ordered focusing field $X_s$ of (4.16) is a measurable family of positive self-adjoint operators, $J_s=(1+X_s)^{-1}$. For almost every $s$, require

$$
\operatorname{Im}\langle C J_s u,u-J_su\rangle=0
$$

on a dense set of $u$ which may depend on $s$. This is an actual operator identity in matrix elements. It amounts to commutation with the bounded resolvent, since $C$ and $J_s$ are symmetric. No application of $X_s$ to $CJ_su$ is needed. The [domain tests and failure example](../notes/spectators.md) explain what goes wrong if one only checks the classical symbol or form values on convenient vectors.

**Row approximation.** Use

$$
p_n(t)=\sum_{k=0}^n\frac1{k!}
\left[\frac12\sum_{j=1}^n(1-t)^j\right]^k,\qquad
R_{n,s}x=p_n(J_s)Y_sx .
$$

For $0<t\le1$ the polynomials increase from $1$ to $\exp((t^{-1}-1)/2)$. Each is bounded on $[0,1]$. The spectral projection of $J_s$ at zero vanishes. Monotone convergence twice gives precisely the extended value of (5.5),

$$
q[x]=\sup_n\int\|R_{n,s}x\|^2\,d\nu,\qquad x\in D_0 .
$$

For $x\in D(q)$ the rows converge in $L^2(d\nu;H)$ to $e^{X_s/2}Y_sx$ by dominated convergence of squared differences. Cauchy–Schwarz gives the corresponding convergence of mixed integrals. All finite row inner products used in the trial bound must be integrable.

**Variational identity.** For the closed form on $M=\overline{D(q)}$ with clock $U$, extend $T=(1+U)^{-1}P_M$ by zero as in (C.14). It maps every $y$ into $D(q)$. The second assumption of `Rows.Resolves` is

$$
\lim_n\left(\langle x,Ty\rangle+
\int\langle R_{n,s}x,R_{n,s}Ty\rangle\,d\nu\right)=\langle x,y\rangle,
\qquad x\in D(q).
$$

This follows from the representation of the form on $M$. The code derives symmetry of $T$ from the identity. The proof of commutation applies the identity twice, with form vectors $CTu$ and $CTv$.

**Window data.** Use the scalar spectral measure $\mu_x$ of $(1-T)^2$ in $x$ and $r=(L/(1+L))^2$. Assume the moment identities $\int t^n\,d\mu_x=\|(1-T)^n x\|^2$ for all $n\ge0$, for a finite measure supported on $[0,\infty)$. Membership in $W_L$ is equivalent to support in $[0,r]$. Indeed a finite clock value $u$ maps to $(u/(1+u))^2$, while $M^\perp$ maps to $1>r$. These are the `Window` data. Invariance under $C$ follows in Lean from the moment bounds, without a separate hypothesis on how $C$ acts on the window.

For the trial result also use $\int\sqrt t\,d\mu_v=1-\operatorname{Re}\langle Tv,v\rangle$ for a unit vector $v$ and $\|P_{W_L}v\|^2=\mu_v((-\infty,r])$. The former uses $1-T\ge0$. The projection identity permits both sides to be zero. Lean rules out zero by proving that a probability law with $\int\sqrt t\,d\mu_v\le\sqrt r$ must charge this closed interval. Finally the full family of such data is called `Windows`.

## Replay

The pinned versions are Lean 4.36.0 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) and [mathlib4 v4.36.0](https://github.com/leanprover-community/mathlib4/tree/fc4f59e577feb1a4956671bc04ac18aaaf8cd842). With Git, Python and an installed Lean toolchain, run from `Gravitational-Clock`. Preparing a fresh checkout fetches mathlib and the build cache.

```sh
project="$PWD"
work="$(mktemp -d)"
git clone --depth 1 --branch v4.36.0 https://github.com/leanprover-community/mathlib4.git "$work/mathlib4"
cd "$work/mathlib4"
lake exe cache get $(awk '/^import / {print $2}' "$project/formal/CornerSymmetry.lean")
cd "$project"
python3 -I checks/check_formal.py --mathlib "$work/mathlib4"
```

The last command checks revisions, invokes `lake env lean -DwarningAsError=true` and compares the [seven axiom reports](../results/lean-corner.txt). The reported axioms are propositional extensionality, classical choice and quotient soundness. The ordinary offline suite only verifies the source digest and the recorded report. It does not rerun the compiler.
