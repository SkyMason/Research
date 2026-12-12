# Where must a positive clock measurement get its weight?

The target is [arXiv:2611.34924v4, (5.48c)](https://arxiv.org/pdf/2611.34924v4#page=53). A proposed proof might try to keep just the small classical readings when computing a quantum window. The following results quantify what would be lost in that step. They use the nonlinear classical evolution, including both polarizations, and the ordinary radial cosines and angular harmonics.

**A consequence for a fixed reading.** Suppose a proposed sequence of quantum measurements has vacuum probability tending to $p>0$. In its Weyl integral, at least $p/2$ of positive weight must come from above any fixed classical reading. With bounded rank the lower bound rises to $p$. This also holds for signed symbols. Thus even a single surviving vacuum probability needs a contribution from outside the region that the classical detector would select.

The full ordered clock is defined using positive squares, spectral exponentials and an unbounded form. The estimates here constrain possible Weyl symbols of measurements. They do not assert that the spectral projections of (5.5) have function symbols, that a vacuum probability survives, or that classical readings are outcomes of a quantum measurement.

## 1. Three questions with different answers

Fix a regular corner with $0<w_-\le \rho_S^2\le w_+$, fixed positive area and couplings, and $0<\epsilon<1$. At each cutoff retain radial indices $0,\ldots,N$ and real harmonics through degree $L$ in both polarizations. Put

$$
    M=(L+1)^2,\quad B=NM,\quad b=2(N+1)M,\quad
                       \Lambda=\sqrt{M\log(eN)} .
$$

Take $N\ge1$ and $B\to\infty$. Use the centered incoming widths and the corresponding vacuum Wigner probability $\mu$. Let $U$ be the [classical reading](notes/clock-filter.md) before quantization, with fixed units. Consider any positive contraction $A$ on these $b$ oscillators with a real Weyl symbol $f$ implementing the indicated Schwartz pairings by integration. Assume $\int |f|d\mu<\infty$ at each resolution. Define

$$
       p_0=\langle\Omega,A\Omega\rangle=\int f\,d\mu,\qquad
       W_R=\int_{U>R}\max(f,0)\,d\mu .
$$

A positive operator need not have a positive symbol. With sign changes $W_R$ can exceed one. The statements below are uniform on the fixed corner band.

| Question | Answer | Proof |
|---|---|---|
| When is at least half guaranteed? | For $\log(1+R)=o(B)$, $W_R\ge(p_0+p_1)/2-o(1)$, where $p_1$ is the average one-excitation probability on the high first-polarization modes. At $\log R=\kappa B$ each fixed $\kappa>0$ allows $p_0=1$ and $\limsup W_R<1/2$. For small $\kappa$ the worst deficit is linear in $\kappa$. | [Half-weight theorem](notes/symbol_mass.md) and [two-polarization example](notes/symbol_dual.md) |
| When can $W_R$ vanish with $\liminf p_0>0$? | Exactly when $\Lambda^{-1}\log(1+\log(1+R)/B)\to\infty$. In this case even the absolute weight above $R$ can tend to zero for finite-rank positive contractions converging in norm to the retained vacuum projector. | [Nonlinear threshold](notes/symbol_nonlinear.md) and [one-oscillator tests](notes/symbol_escape.md) |
| What if the ranks stay bounded? | The contribution from one side of the transition in §2 vanishes in absolute value. The opposite side supplies at least $p_0-o(1)$. The same holds if $\operatorname{Tr} A^2\le B^{o(1)}$. | [Angular and radial extremes](notes/symbol_extreme.md) and [fixed angular cutoff](notes/symbol_fixed.md) |

With $\sup\int |f|\,d\mu<\infty$, the half-weight guarantee extends to $\log(1+R)=o(N^2 M)$. This includes every nonnegative symbol in the class. [The classification](notes/symbol_mass.md) describes all possible limiting signed distributions of a normalized high-mode radius through their occupation probabilities. A positive symbol made from a mixture with parity attains the factor $1/2$ at any fixed reading above the shear-free value.

**Cost of cancellation.** For $\log(1+R)=N^{1+o(1)}$ as $N\to\infty$, a fixed positive deficit $p_0-W_R$ forces $\log\operatorname{rank} A\ge(1-o(1)) b\log b$. At $\log R=\kappa B$ and $M=o(\log N)$, the [matching construction](notes/symbol_rank.md) attains this leading rank with a strict deficit even below $p_0/2$. These ranks concern retained radiation modes. Tensoring with identities on omitted modes changes the rank.

## 2. The small-rank transition

The reason the vacuum projector is a sharp comparison is an exact change of Gaussian law. Let $\mu_{1/2}$ denote the vacuum Wigner probability with **every variance halved**. For any measurable $E$, Weyl Plancherel and Cauchy–Schwarz give

$$
  \int_E |f|\,d\mu\le\sqrt{\operatorname{Tr} A^2}\,
                                     \sqrt{\mu_{1/2}(E)} .
$$

For the vacuum projector itself, $f\,d\mu=\mu_{1/2}$ exactly. The half-variance measure is a weight in the integral. In particular there is no assumption of a physical state with both quantum uncertainties reduced.

Write $D=(1-\epsilon)/2$, $k^2=M/(4\pi)$, $s_A=A_{\rm area}/(4G_N\hbar)$ and $\tau^2=k^2/(4Ds_A)$. The ordinary positive radial position variances in $\mu$ are $1/(2s_A j)$ for $j>0$. Use $\sigma_0^2>0$ for the first polarization's radial constant variance. Compare $\log\log(1+R)$ to the following leading scale $S_*$. The conclusions hold below $(1-\delta)S_*$ and above $(1+\delta)S_*$ at each fixed $\delta>0$.

**When $M\to\infty$**, including fixed $N$, put $m=\log M$, $n=\sum_{j=1}^N1/j+s_A\sigma_0^2$. Then

$$
     S_*=
      \begin{cases}
        2\sqrt2\,\tau(n+m/2), & m\le2n,\\
        4\tau\sqrt{nm}, & m\ge2n .
      \end{cases}
$$

The cosine field has larger variance near the endpoints of the radial interval. There are fewer radial samples there. The [maximum calculation](notes/symbol_extreme.md) optimizes these two effects and proves the lower bound by choosing an angle with the low frequencies, then testing independent high frequencies there. A conditional Gaussian square estimate passes the negative field peak to the integrated term $e^{-2Q^1}P_2^2$.

**When $M$ is fixed and $N\to\infty$**, the width of the set carrying a large field matters at leading order. In this case

$$
      S_*=(2+F_\tau(2))\log N,\qquad
      F_\tau(2)=
         \begin{cases}
            2\tau^2, & \tau\le1/\sqrt2,\\
            2\sqrt2\,\tau-1, & \tau\ge1/\sqrt2 .
         \end{cases}
$$

The [fixed-resolution proof](notes/symbol_fixed.md) estimates the logarithm of an exponential integral of the Gaussian cosine field and restores the second polarization on the same intervals. At either resolution the original Gaussian $\mu$ has a different leading scale, obtained by replacing $\tau$ by $\sqrt2\,\tau$.

## 3. The order of limits in (5.14)

Let $s>0$ denote the parameter called $L$ in (5.11)–(5.14), to distinguish it from the harmonic degree. Put $D_B(s)=\int U/(s+U)\,d\mu$, the zeroth-order depleted fraction in (5.14). The results give opposite answers in the two orders,

$$
     \lim_{s\to\infty}\lim_{B\to\infty} D_B(s)=1,\qquad
     \lim_{B\to\infty}\lim_{s\to\infty} D_B(s)=0 .
$$

At any finite resolution the classical reading is finite, proving the second limit by dominated convergence. For the first, $U$ escapes every bounded interval in probability by the preceding estimates under $\mu$. Every cutoff sequence has a subsequence with fixed $M$ or with $M\to\infty$, so the assertion holds along the full limit. The bounded integrand then gives the claim. Conditioning and dominated convergence also allow the independent corner law of almost surely continuous positive profiles. The argument covers uniformly converging corner approximations by using a fixed band along the tail at each sampled profile.

More precisely, replace $\tau$ by $\sqrt2\,\tau$ in $S_*$ above. Along either regime with $\log\log(1+s)$ below $(1-\delta)S_*$, the fraction tends to one. Above $(1+\delta)S_*$ it tends to zero. Indeed with probability tending to one $\log\log(1+U)$ differs from $S_*$ by at most $\delta S_*/2$. The resulting gap makes $s/U$ and $U/s$ respectively tend to zero on the two sides. This does not determine the exact ordered expression in (5.12), which is why a uniform estimate on the corrections matters.

## 4. How to challenge the argument

* The direct Weyl operator of a classical low-reading detector goes to zero in norm at the scales in [the filter theorem](notes/clock-filter.md). To apply the present bounds to a quantum measurement, work with the actual ordered symbol or an error estimate in its matrix elements.
* The [support approximation problem](notes/symbol_dual.md) explains why operator-norm proximity to the vacuum projector alone does not control the contribution from a set of classical readings. An exact dual formula for smooth symbols supported in a phase ball is independent of dimension.
* In [the nonlinear lower bound](notes/symbol_nonlinear.md), the test restricts two field values and increasingly weak conditions on the remaining phase coordinates. Dropping the latter requires an independent control on derivatives in a neighborhood of the chosen point.
* Run `python3 -I checks/check_symbols.py` from this directory for [finite controls](checks/check_symbols.py) on the radial inversion, occupation and determinant formulas, rational endpoint bounds and the two leading-scale calculations. The analytic estimates, including all mode limits, are in the linked proofs.
