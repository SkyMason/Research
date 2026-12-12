# Testing the ordered squares through bounded-energy limits

The reference is V. Chandrasekaran, [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), especially (4.14)–(4.16), (5.4)–(5.5) and (C.10)–(C.14). This note studies the **ordered** velocities, including their spectral regularizations. The nonlinear one-dimensional input is Theorem 5 of [the uncertainty note](uncertainty.md), which uses [the Weyl analysis](weyl.md) and [the saddle reduction](saddle_reduction.md). We give the dual test and the cutoff arguments here.

**Result.** At any fixed sufficiently large finite angular cutoff of the homogeneous radial model, every bounded-cost sequence tends weakly to zero when the velocity and focusing cutoffs are removed. In particular all fixed bounded clock windows tend strongly to zero. No positive self-adjoint limit of the focusing operator or clock is assumed. The same result holds in finite radial spaces exactly constant near the outer cut under an explicit size condition. Section 4 gives such spaces close to the ordinary cosines and quantifies the approximation. The original nonconstant cosines require a further argument.

## 1. A necessary and sufficient test for a weak column

Write $\rho_y$ for the corner radius, $a=\int_S\rho_y\,d\Omega$, $A=\int_S\rho_y^2\,d\Omega>0$ and $\epsilon>0$ for the outer coordinate. Take fixed $A,G_N,\hbar>0$, $0<\epsilon<1$, fixed angular labels and a fixed coordinate representation of the corners with positive finite $\rho_y$ almost everywhere. Take the radiative Schrödinger representation of the finite canonical pairs at this cutoff. Additional inactive factors can be tensored with identity. All joint fields and spectral families in the integral are measurable. We use an inner product linear in the second variable.

Use $v$ for the endpoint of a focusing integral, $s$ for its internal variable, $w_s=\sqrt{s}/2$. The measure for endpoints is $d\Omega(y)\,dv$ on $S\times(\epsilon,1)$ and the internal measure is $ds$ on $\epsilon<s<v$. Set

$$
 D_s=\partial_s\widehat z^1,\qquad
 W_s=\partial_s\widehat z^2,\qquad
 E_s=\exp(\widehat z^1(s)).
$$

Dependence on $y$ is implicit. The weight follows from (3.26c) and (4.15b), which give $1/8$ times twice the target metric. In (4.16) the two velocity components are $w_s D_s$ and $w_s E_s W_s$. The exponential acts **after** the second derivative.

In the homogeneous case take the unique closures of the individual factors from §§3.1–3.6 of the Weyl analysis. At each $y$, express the first polarization by positions $\mathbf q$ and the second by momenta $\mathbf k$. The evaluation pair at $y$ has

$$
 q_y=H u_y\cdot\mathbf q,\quad k_y=H u_y\cdot\mathbf k,\quad
 H^2=\frac{(L+1)^2}{4\pi D},\quad D=(1-\epsilon)/2,
 \quad u_y=\frac{\sqrt{4\pi}}{L+1}(Y_{\ell m}(y))_{\ell\le L}.
$$

Here $u_y$ is a unit vector and $L$ is the angular degree. Appendix A.4 uses half the diagonal for a single cone, accounting for $D$. The first active coordinate is $x=q_y-\log|k_y|$ and the remaining first coordinates are orthogonal spectators. In that representation, for almost every fixed corner and $\mathbf k$,

$$
 \begin{aligned}
 \gamma&=\hbar H^2,\qquad
 t=t_y(s)=\frac{8\pi G_N}{\rho_y^2}\left(\frac1\epsilon-\frac1s\right),\\
 D_s&=t'_y(s)\widehat A_t,\qquad
 W_s=-\frac{t'_y(s)}{k_y}\widehat B_t,\qquad
 E_s=|k_y|e^{\widehat Z_t}.
 \end{aligned}                                                     \tag{1}
$$

Indeed $(\partial_r+\partial_l)Z=-2\partial_{1-r-l}Z$ for homogeneous data in (A.45b). The hats on the right denote Weyl quantization of (7) in the Weyl analysis with parameter $\gamma$. The null set $k_y=0$ can be omitted in this disintegration.

Let $F(y,v)$ be a square integrable Hilbert vector field, independent of $s$. Define

$$
 \begin{aligned}
 \mathcal L_F(b)&=\int w_s\,\langle D_s b_1+W_s b_2,F(y,v)\rangle,\\
 \mathcal N(b)^2&=\int\big(\|b_1\|^2+\|E_s^{-1}b_2\|^2\big),\\
 \mathcal D(F)&=\sup_b\big(2\operatorname{Re}\mathcal L_F(b)-\mathcal N(b)^2\big).
 \end{aligned}                                                     \tag{2}
$$

Integrals cover endpoints and internal times. In the line representation the inner product also integrates all spectator and corner parameters. Test pairs are finite sums of fixed compact smooth functions of $x$ times bounded measurable coefficients in the other parameters, including $y,v,s$. Localize those coefficients on sets of finite measure where $s-\epsilon,\rho_y,|k_y|$ are bounded above and away from zero. Such bands exhaust almost all parameters. Orthogonal coordinates can be chosen measurably, for example by a Householder reflection with the identity at the exceptional aligned vector. Where there is a further separable spectator factor take also finite linear combinations of a fixed orthonormal basis. The compact-test estimates of §§3.2–3.6 of the Weyl analysis make all terms finite on these tests.

**Dual criterion.** The value $\mathcal D(F)$ is finite precisely when there is a square integrable pair $(U_1,U_2)$ satisfying almost everywhere on the lines

$$
 \langle b_1,U_1\rangle=w_s\langle D_s b_1,F\rangle,\qquad
 \langle E_s^{-1}b_2,U_2\rangle=w_s\langle W_s b_2,F\rangle           \tag{3}
$$

for all compact smooth tests. Its integrated squared norm is then $\mathcal D(F)$.

**Proof.** Scaling and rotating a test in (2) gives $|\mathcal L_F(b)|\le\sqrt{\mathcal D(F)}\,\mathcal N(b)$ if the supremum is finite. The pairs $(b_1,E_s^{-1}b_2)$ span densely in the direct integral. Indeed orthogonality localizes by the arbitrary bounded coefficients. One can take a countable set of compact tests dense in the smooth topology on each of a countable exhaustion of compact supports. Outside a common null set, orthogonality extends to all such tests by continuity. They are a core for $E_s^{-1}$ by (12) of the Weyl analysis and its range is dense since the operator is injective and self-adjoint. This proves the required density. Riesz representation and the same localization give (3). Conversely (3) gives the bound by completing the square, with equality of the supremum by density. $\square$

The first identity is the ordinary closed first velocity by essential self-adjointness on the tests. Dividing the second output in (3) by $-w_s t'_y(s)\operatorname{sgn}(k_y)$ gives precisely (U12) of the uncertainty note. On compact time and parameter bands the division preserves the required local square integrability. There is no assumption here that $F$ is in the operator domain of $W_s$. A natural product, its graph closure or an integral form obtained by closing the two squared norms necessarily satisfies the test, by moving the two individual factors to the test as in (3) before taking the limit.

## 2. Weak limits and the focusing cap

Consider approximations indexed by $j$ on the **same** Hilbert space at the **same** fixed mode cutoff. It is enough to have test maps $D_{j,s},W_{j,s},R_{j,s}$ for which, on each fixed pair from (2),

$$
 D_{j,s}b_1\to D_s b_1,\qquad W_{j,s}b_2\to W_s b_2,\qquad
 R_{j,s} b_2\to E_s^{-1}b_2                                         \tag{4}
$$

strongly in the integrated $L^2$ norm. Let $X_j(y,v)$ be positive self-adjoint focusing operators. Write $\mathcal L_{j,F}$ and $\mathcal N_j$ for (2) with these three test maps. Require, for fields $F$ in the integrated focusing form domain,

$$
 2\operatorname{Re}\mathcal L_{j,F}(b)-\mathcal N_j(b)^2
 \ \le\ \int_{S\times(\epsilon,1)}
          \|X_j(y,v)^{1/2}F(y,v)\|^2\,d\Omega\,dv .                 \tag{5}
$$

This is just a family of lower bounds. If $F_j\rightharpoonup F$ and the right side is bounded along a subsequence, (4) implies

$$
 \mathcal D(F)\le\liminf_j \int\|X_j(y,v)^{1/2}F_j(y,v)\|^2\,d\Omega\,dv .
                                                                    \tag{6}
$$

Indeed lifting $F_j$ to be constant in $s$ is bounded in $L^2$ since $v-\epsilon\le1$. Pass to the limit inferior for each fixed test, then take the supremum. There is no exchange of a supremum and an operator limit.

**An explicit regularization.** Put $c_m(r)=\max(-m,\min(r,m))$. In the first and second derivatives use the spectral functions $D_{j,s}=c_{m_j}(D_s)$, $W_{j,s}=c_{n_j}(W_s)$. Use $E_{j,s}=\exp(c_{p_j}(\widehat z^1(s)))$ and $R_{j,s}=E_{j,s}^{-1}$, with all three scales tending to infinity. At finite scales take $X_j$ from the squared components $w_s D_{j,s}$ and $w_s E_{j,s} W_{j,s}$ integrated in $s$. The factors are bounded and (5) follows by completing the square. Equation (4) follows by spectral dominated convergence using $|c_m(r)|\le|r|$ and $\exp(-c_p(r))\le1+\exp(-r)$. This clips the derivative operators themselves. Differentiating a clipped coordinate would require a different verification. The test also permits exact factors wherever (4) and (5) hold.

**Weak escape.** Set $Y_y=\rho_y a^{-1/2}$. Suppose $\psi_j$ is norm bounded with

$$
 \int_{S\times(\epsilon,1)}
  \big\|\exp\!\big(\tfrac12\min(X_j(y,v),M_j)\big)Y_y\psi_j\big\|^2
       \,d\Omega\,dv\le C,\qquad M_j\longrightarrow\infty .          \tag{7}
$$

The value $M_j=+\infty$ is allowed. If the focusing forms live on proper closed subspaces, work on those subspaces and either charge the cap value on their complements or require the input to lie in them. In the uncapped case require membership. Define $r_j=\min(M_j,j)$ and

$$
 F_j(y,v)=1_{[0,r_j]}(X_j(y,v))Y_y\psi_j .
$$

Since the exponential cost is at least $e^{r_j}$ on the discarded part, $\|F_j-Y_y\psi_j\|_{L^2}^2\le C e^{-r_j}$. The focusing energy on the right of (6) for $F_j$ is at most $C$ by $x\le e^x$ on the retained spectrum. This argument uses no commutation of the area multipliers with the focus.

Along a weakly convergent subsequence $\psi_j\rightharpoonup\psi$ the weak limit of $F_j$ is $Y_y\psi$. Indeed $\|Y_y\psi_j\|_{L^2}^2=(1-\epsilon)\|\sqrt{A/a}\,\psi_j\|^2\le C$ by (7), and the graph of this multiplication into the endpoint space is closed, hence weakly closed. Taking weak subsequences identifies every cluster point. Thus $\mathcal D(Y_y\psi)<\infty$.

Take $L\ge1$, $v_0\in(\epsilon,1)$ and suppose

$$
 \frac{8\pi G_N\hbar H^2}{2A/(4\pi)}
 \left(\frac1\epsilon-\frac1{v_0}\right)>\frac{10^5}{a_0},
 \qquad a_0=\frac1{25}.                                           \tag{8}
$$

Choose one endpoint $v>v_0$ for which (3) has finite integral and the line identities hold almost everywhere. This is possible by Fubini. The input is $Y_y\psi$, independent of $v$. The weights $Y_y$ are finite and strictly positive almost everywhere and independent of the **entire** first-polarization configuration. The column from (3) therefore meets Theorem 5 of the uncertainty note. It gives $\psi=0$. Since every weakly convergent subsequence has zero limit and the sequence is norm bounded, $\psi_j\rightharpoonup0$.

In particular let $T_j$ be the positive clock given by the forms in (7) on the closure of their finite-cost domains, with spectral projections extended by zero on the orthogonal complements. For the explicit bounded regularization these forms are closed and dense, by comparison above and below with $(1-\epsilon)A/a$ times finite positive constants at each $j$. For any fixed $\ell<\infty$,

$$
 P_{j,\ell}=1_{[0,\ell]}(T_j)\longrightarrow0
       \quad\text{strongly}.                                      \tag{9}
$$

Indeed for fixed $f$ apply weak escape to $P_{j,\ell}f$ and use $\|P_{j,\ell}f\|^2=\langle f,P_{j,\ell}f\rangle$. Bounded spectral functions that tend to zero at positive infinity, including resolvents and heat filters, also converge strongly to zero by splitting at $\ell$ and then increasing it. A nonzero projection always has norm one. This proves strong convergence, with no assertion of an eventual rank or a norm limit. The clocks have no ordinary self-adjoint strong resolvent limit on the whole nonzero space along these approximations.

At fixed mode count all inner cutoff scales in the explicit regularization and the outer cap can increase together at **arbitrary relative rates**. The argument using Theorem 5 tests both components at almost every angle. The stronger [single-angle result](pointwise.md) permits the alternative in the next paragraph.

**Using only the second component.** In (2)–(6) set $b_1=0$, retaining the dual argument for $U_2$ alone. In (8) replace $10^5/a_0$ by $4$. At each corner configuration at least half the sphere then meets the strict inequality $t_y(v_0)\gamma>4$. By the single-angle result, $Y_y\psi$ vanishes there on almost every line for almost every such angle. Strict positivity of $Y_y$ and Fubini give the same conclusion (9). This version needs no angular overlap estimate and includes $L=0$ if the size condition holds.

## 3. More radial modes on a constant segment

Let $g_0,\ldots,g_N$ be any smooth orthonormal real radial basis for its finite span in $L^2([0,D],dr)$, used for both members of each canonical pair. Suppose every $g_i$ is constant on $[0,\delta]$, with $0<\delta<D$ and $K^2=\sum_i g_i(0)^2>0$. Use the actual hyperbolic reconstruction (A.44) for these data. For $\epsilon<s<\epsilon+\delta$ the characteristic triangle from the right axis meets the diagonal only at $0\le r\le s-\epsilon$. Uniqueness there gives the exact homogeneous formulas (1) at those times, as in §3.7 of the Weyl analysis. In the larger space replace

$$
 H^2=\frac{(L+1)^2 K^2}{4\pi},\qquad
 u_y\ \text{by}\ \frac{(g_i(0))_{i=0}^N}{K}\otimes u_y .           \tag{10}
$$

The overlaps of evaluation directions at different angles are unchanged. One can equivalently rotate the radial factor to its first coordinate, leaving all other radial coordinates inactive on this segment. In particular the negative angular overlaps and the tail transfer in Lemmas 3–4 of the uncertainty note apply without altering $a_0$.

Use (2)–(5) only on $\epsilon<s<v_0$ and endpoints $v_0<v<1$, with $\epsilon<v_0<\epsilon+\delta$. In (5) one still uses the full positive focusing energy. Omitting the other times from the lower bound needs only positivity of the other squares. No domain assumptions about the other velocities enter the argument if the focus satisfies this bound. The same proof now gives (9) at every such **fixed** finite radial and angular resolution meeting (8) with (10). One may even use only this early interval for the focusing integral at later endpoints. The proof applies to any additional positive form contributions there if (5) is preserved. It does not use operator monotonicity of the exponential.

## 4. Orthonormal approximations of the original cosine spaces

Take $h_0=D^{-1/2}$ and $h_i=(2/D)^{1/2}\cos(\pi i r/D)$ for $i\ge1$. Let $C_N$ synthesize these functions from coefficients in $\ell^2(\{0,\ldots,N\})$. Fix a smooth real cutoff $\chi$ equal to one on $[0,1]$, vanishing on $[2,\infty)$, and $0\le\chi\le1$. First synthesize with the columns

$$
 b_i(r)=h_i(r)+\chi(r/\delta)(h_i(0)-h_i(r)),
 \qquad 2\delta<D,\qquad N\delta\le1 .
$$

Denote this map by $B_N$ and put $G_N^{\rm rad}=B_N^*B_N$ using the $L^2$ inner product. The superscript distinguishes the Gram matrix from Newton's constant. Let $\widetilde C_N=B_N(G_N^{\rm rad})^{-1/2}$ when the matrix is positive definite. Its columns are orthonormal and constant on $[0,\delta]$.

Here are operator norms on the **entire coefficient unit ball**. Constants may depend on $\chi,D$. The estimates $|h_i(r)-h_i(0)|\le C i^2 r^2$, $|h_i'(r)|\le C i^2 r$ and Cauchy–Schwarz over $i$ give

$$
 \begin{aligned}
 \|B_N-C_N\|_{\ell^2\to L^2}&\le C N^{5/2}\delta^{5/2}=:\eta_0,\\
 \|\partial_r(B_N-C_N)\|_{\ell^2\to L^2}&\le C N^{5/2}\delta^{3/2}=:\eta_1 .
 \end{aligned}                                                     \tag{11}
$$

Indeed for a unit coefficient vector the pointwise errors are bounded by $C N^{5/2}\delta^2$ and $C N^{5/2}\delta$ on the interval of length $2\delta$ and zero outside. For $\eta_0$ sufficiently small, $\|G_N^{\rm rad}-I\|\le 2\eta_0+\eta_0^2$ and $\|(G_N^{\rm rad})^{-1/2}-I\|=O(\eta_0)$ by the scalar mean value theorem on its spectrum. Since $\|\partial_r C_N\|_{\ell^2\to L^2}\le C N$,

$$
 \|\widetilde C_N-C_N\|_{\ell^2\to L^2}=O(\eta_0),\qquad
 \|\partial_r(\widetilde C_N-C_N)\|_{\ell^2\to L^2}
       =O(\eta_1+N\eta_0).
                                                                    \tag{12}
$$

The squared length of the endpoint evaluation is
$K^2=(1+O(\eta_0))(2N+1)/D$ by the Gram estimate. Reflection about $D$ is smooth since the columns agree with linear combinations of cosines near $D$.

For definiteness set $L=N$ and $\delta=N^{-11/4}$ for sufficiently large integers $N$. Tensor both synthesis maps with ordinary spherical-harmonic synthesis through degree $L$. By orthonormality and the eigenvalues $\ell(\ell+1)$ of the negative spherical Laplacian, the full coefficient $\ell^2$ to $H^1([0,D]\times S^2)$ difference is

$$
 O\big(\eta_1+(N+L+1)\eta_0\big)=O(N^{-13/8}).
$$

Even the supremum over angles of the radial $H^1$ error on the coefficient unit ball is $O(N^{-5/8})$, by the evaluation norm $(L+1)/\sqrt{4\pi}$. These statements concern classical input profiles. They are not estimates in operator norm for the quantized velocities.

With $v_0=\epsilon+\delta/2$, the left side of (8) grows at least as a positive constant times $(L+1)^2 N\delta$, hence as $N^{1/4}$. For each sufficiently large fixed $N$ the exact weak-column condition excludes every nonzero common finite-cost input. At that same $N$, (9) holds as the inner spectral cutoffs and outer cap are removed.

One can also obtain a **diagonal sequence**. Use a common separable ambient Hilbert space, identifying corresponding coefficient labels and letting unused pairs be spectators. Enumerate a dense set of tests $f_i$. For each large $N$, choose all regularization scales so large that $\|P_{j,N}f_i\|\le 1/N$ for $i\le N$ and integer thresholds $1\le j\le N$, where $P_{j,N}$ denotes the clock projection at threshold $j$ for these scales. This is possible by (9), independently at each $N$. Projection monotonicity in the threshold, followed by density, then gives strong escape at every fixed finite threshold along this sequence. The same holds for any larger scales if one chooses the per-$N$ bounds using convergence as the minimum of all scales tends to infinity. This argument gives no rate uniform in $N$.

## 5. Where a comparison with the unmodified fields must enter

Every finite nonconstant cosine is analytic. A finite cosine combination constant on any open segment is constant everywhere. Thus the reduction in §3 cannot simply use the original cosine basis of §4.4. The fact that each cosine has zero first derivative at the endpoint does not make the geodesic evolution exact at positive times.

The missing comparison is quantitative. Inequality (6) uses strong convergence of the **images of adjoint tests**, including their momentum tails and the inverse exponential on the tests. For changing mode counts it is not enough that the inputs agree as classical functions on bounded coefficient balls. For example, already in the scalar target metric, a position error $\eta>0$ changes $e^x$ by $(e^\eta-1)e^x$, unbounded on the full line. The finite Weyl kernels also integrate over all momenta.

More explicitly, on the common Hilbert space a useful sufficient comparison would be the following. For each vector $\phi$ in a dense set take tests $b_N$ for the actual truncated velocities such that $\mathcal N_N(b_N)\to0$ and

$$
 \Gamma_N(y,v)=\int_\epsilon^v w_s(D_{N,s}b_{1,N}+W_{N,s}b_{2,N})\,ds
$$

is bounded in the endpoint $L^2$ space, with the adjoint image $\int Y_y^* \Gamma_N(y,v)\,d\Omega\,dv$ converging in norm to $\phi$. Here the latter integral means the Hilbert adjoint of the lift $\psi\mapsto Y_y\psi$, on its domain. Then (5) and scaling give $|\langle \Gamma_N,F_N\rangle|\le\sqrt C\,\mathcal N_N(b_N)$ on the retained part of (7). The discarded part costs at most $\sqrt C\,e^{-r_N/2}\|\Gamma_N\|$. Thus $\langle\phi,\psi_N\rangle\to0$ for every bounded-cost sequence. The bound on $\|\Gamma_N\|$ may be relaxed to $e^{-r_N/2}\|\Gamma_N\|\to0$. This criterion does not require pointwise spectral convergence or bounded action of a point field on any fixed particle vector.

For the full nonconstant cosines, such test estimates or a substitute for them remain open here. Formal multiplication in (C.10)–(C.11) does not specify (5) for all finite-energy inputs, or (4) for a sequence of regulators. A different positive extension on a larger form domain requires its own verification. The results above concern the indicated incoming model and do not decide (5.48c) for the full physical space.
