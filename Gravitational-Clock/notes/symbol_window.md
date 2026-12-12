# A necessary test for an actual finite-dimensional clock window

This note applies the classical Gaussian estimates to **fixed operators on the whole incoming space** of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). No assumption that the physical spectral projector has an ordinary symbol on infinite-dimensional phase space is needed. We also obtain a dimension test on two copies of the space. The new measurement is a function of commuting position and momentum combinations. The relation of its probabilities to the ordered single-copy clock is a separate question.

## 1. Two copies and one commuting family

Fix $A_{\rm area}>0$, $G_N,\hbar>0$, $0<\epsilon<1$. Use the incoming space $K_A=\mathcal H_{\rm c}\otimes\mathcal F$, where $\mathcal H_{\rm c}$ contains the corner and identification factors and $\mathcal F$ is the centered radiation Fock space of §4.4. Take the ordinary Gaussian widths used in [the angular calculation](symbol_extreme.md). At a finite cutoff there are $b=2(N+1)M$ retained radiation modes, $N\ge1$, $M=(L+1)^2$. Use $B=NM\to\infty$. For the measurement use the full **classical** reading $U_b$ from [the energy estimates](clock-filter.md), with a fixed continuous positive density $w$ of total area $A_{\rm area}$. A round reference profile suffices. This density is a parameter of the measurement. It does not condition an incoming vector on a point of the Gaussian corner law.

Work on $K_A\otimes\overline{K_A}$. In position representation a simple tensor on the retained factors has wavefunction $u(x)\overline{v(x')}$. On these two coordinates use the ordinary canonical momenta $-i\hbar\partial_x,-i\hbar\partial_{x'}$, respectively. In particular the momentum on the second coordinate is the **negative** of the conjugate of the original momentum. For a sign $\sigma\in\{1,-1\}$ form all the pairs

$$
     q=(x+\sigma x')/2,\qquad
     p=(-i\hbar\partial_x+\sigma i\hbar\partial_{x'})/2 .
                                                                    \tag{SW1}
$$

All $2b$ observables commute strongly. Indeed use the coordinate $a=x-\sigma x'$ together with $q$. The Jacobian has absolute value one, and Fourier transforming in $a$ diagonalizes every $p$. The transform is

$$
   (\mathcal W_{b,\sigma}\Psi)(q,p)
      =(2\pi\hbar)^{-b/2}\int e^{-ip\cdot a/\hbar}
                       \Psi(q+a/2,\sigma(q-a/2))\,da .              \tag{SW2}
$$

Use the identity on all omitted factors. The formula holds first on Schwartz vectors and then by unitarity. In the plus case it gives the unitary normalization of the Weyl symbol of the Hilbert–Schmidt operator corresponding to $\Psi$. The minus case measures position differences and momentum sums, each divided by two. It corresponds to reflecting the second position before the transform.

Define the orthogonal projection

$$
     D_{b,\sigma}(R)=\mathcal W_{b,\sigma}^{*}
                   1_{\{U_b(q,p)\le R\}}\mathcal W_{b,\sigma}.
                                                                    \tag{SW3}
$$

In either sign convention the two-copy vacuum law of these variables is exactly $\mu_{1/2}$ of (SX1), the original Wigner probability with all variances halved. This follows by transforming the two identical Gaussian wavefunctions, since $\sigma$ does not change either of them.

## 2. Strong limits for every input

Let $S_b^*$ be the leading scale of $\log\log(1+U_b)$ under $\mu_{1/2}$ from [SX3–4](symbol_extreme.md) when $M\to\infty$, or [SF2](symbol_fixed.md) for fixed $M$, as summarized in [the guide](../SYMBOLS.md). For every fixed $0<\delta<1$ and either sign,

$$
 \begin{array}{ll}
     \log\log(1+R_b)\le(1-\delta)S_b^*
                 &\Longrightarrow D_{b,\sigma}(R_b)\longrightarrow 0
                                  \quad\text{strongly},\\[2pt]
     \log\log(1+R_b)\ge(1+\delta)S_b^*
                 &\Longrightarrow D_{b,\sigma}(R_b)\longrightarrow I
                                  \quad\text{strongly}.
 \end{array}                                                       \tag{SW4}
$$

Here $R_b>0$. In particular the first conclusion holds for every fixed finite reading as $B\to\infty$, without any restriction on the two cutoff rates. For a general path this last claim follows by considering subsequences with fixed or growing $M$.

To prove (SW4), test first on a finite sum of pairs of occupation vectors with finitely many labels, allowing arbitrary fixed spectator vectors. Split the occupied labels into those retained and those omitted at the current cutoff, joining the latter to the spectators. In each split the squared density in (SW2), after integrating the spectators, is a fixed nonnegative polynomial in the finitely many occupied standardized coordinates times $\mu_{1/2}$. This follows by differentiating the Fourier transform of a Gaussian. Only finitely many splits occur, so the polynomial has uniformly bounded $L^2$ norm even along paths that omit some labels permanently. On whichever event has probability tending to zero, the restricted squared norm thus tends to zero by Cauchy–Schwarz. Such vectors are dense. Both operators and their complements are contractions. This proves the assertion and also uniform convergence on norm compact sets of vectors. In trace expectations the conclusion holds in every fixed normal state.

There is a version with varying corner positions. In a Gaussian coordinate model use any measurable choice of $w$ from the two sets of corner coordinates with a continuous strictly positive profile almost everywhere. For instance normalize the exponential of the mean log-area profile of the two copies. Keep it fixed in the radiation transform. The fiber argument and dominated convergence give (SW4) again. Almost sure uniform convergence of such reference profiles to positive continuous ones also suffices, because the estimates are uniform on each fixed positive band.

## 3. Application to a spectral projector and to Weyl integrals

Let $P_D$ be the **physical** spectral projection in (5.6)–(5.7), if defined as there. In the case of a proper form-domain closure extend by zero as in (C.14). Write $P$ for its incoming restriction, an orthogonal projection by (5.6). If (5.48c) holds, $P$ is necessarily finite-rank. Two consequences of (SW4) at the low thresholds are

$$
 \begin{split}
        &\|D_{b,\sigma}(R_b)(P\otimes\bar P)\|\to0,\\
        &\left\|1_{\{U_b\le R_b\}}\mathcal W_{b,+}
                                      \operatorname{vec}(P)\right\|\to0 .
 \end{split}                                                       \tag{SW5}
$$

For the first assertion the unit ball of the range of $P\otimes\bar P$ is compact. For the second use the isometry from Hilbert–Schmidt operators to the doubled space, given on rank one by $\operatorname{vec}(|u\rangle\langle v|)=u\otimes\bar v$. If $P$ has finite rank $r>0$, this is the usual sum $\sum_{i=1}^r e_i\otimes\bar e_i$ in an orthonormal basis of the range and has squared norm $r$. Thus the fraction of its squared Weyl norm at low classical readings must tend to zero. The same conclusion with low and high interchanged holds at the high thresholds in (SW4).

Here is a finite-coordinate way to use the second assertion. For a unit corner vector $c$ let $J_b$ embed the retained oscillators into $K_A$ by tensoring with $c$ and a fixed unit vector on the omitted modes. This can be the omitted vacuum, or the omitted part of a fixed occupation string. Define $A_b=J_b^*P J_b$. Under finite rank these are positive contractions with $\operatorname{Tr} A_b^2\le r$, so ordinary finite-dimensional Weyl Plancherel supplies an $L^2$ function symbol $f_b$. For $u,v$ given by the retained parts of any two fixed finite-label occupation strings, define $W_{v,u}$ by the usual cross-Wigner pairing $\int f_b W_{v,u}=\langle u,A_b v\rangle$. Then at the low thresholds

$$
                   \int_{U_b\le R_b} |f_b W_{v,u}|\,dq\,dp\to0 .
                                                                    \tag{SW6}
$$

Indeed the Hilbert–Schmidt bound and Cauchy–Schwarz reduce this to the norm of (SW2) applied to $v\otimes\bar u$ on the low region. The same holds for the retained parts of coherent vectors displaced in finitely many labels, by (SW4) with the same finite splitting. In particular a nonzero $P$ of finite rank must have a nonzero response on some such product of a corner vector and a radiation vector, by density and positivity. Use its omitted part in $J_b$ and take $u=v$ equal to its retained part. For that response the entire signed integral must come asymptotically from the high classical readings.

Thus a sequence of unit vectors in the incoming window on both legs with **nonvanishing** probabilities in the first line of (SW5) would directly disprove (5.48c). Conversely the strong limit alone cannot imply a rank bound. For example an infinite-dimensional corner space tensored with only the radiation vacuum also gives the first norm limit for a fixed reference density. This comparison subspace is not a gravitational clock window. The [finite-section test](paired_rank.md) allows additional local operations to handle the full represented space.

There is no step here that replaces the spectral calculus in (5.5) with a Weyl symbol of a classical exponential. In particular a finite low reading of the ordered one-copy clock gives no stated upper bound on the two-copy variable in (SW3). Establishing such a comparison, or evaluating the relevant two-copy probabilities by independent means, remains necessary for a dimension conclusion.
