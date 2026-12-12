# An angular average of bounded clock factors acts almost as a scalar

This note concerns the order of the angular and focusing limits in (4.16), (5.5) and (C.12)–(C.14) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). The radial basis can be the original cosines. There is no radial size restriction, no perturbative expansion, and no hypothesis that a pointwise operator has a limit as the angular cutoff increases.

**Result.** At a fixed corner, if each positive capped integrand acts only on the oscillators evaluated at its angle, then its angular integral has a resolvent which approaches a scalar on the entire sector of at most $K$ particles whenever $(K+1)e^{\Xi_*}=o((L+1)^2)$. The scalar comes from the **mean of the quantum capped integrand in the vacuum**. It is not a classical phase-space mean. At fixed cap the angular dependence of the individual operators may be arbitrary. The result is uniform even for states whose occupied angular and radial labels vary with the cutoff. An example shows the cap scale is sharp under those premises.

The result separates three issues. It gives a scalar reduction of the capped limit. It yields a test for escape for arbitrarily fast removal of the cap. It does not evaluate the scalar for the unmodified reconstruction, or prove existence of the individual nonlinear operators.

## 1. Abstract estimate

Use the probability measure $d\mu=d\Omega/(4\pi)$ on the sphere. With degree cutoff $L$, write $M=(L+1)^2$ and $u_y=\sqrt{4\pi/M}\,(Y_{\ell m}(y))_{\ell\le L}$. The harmonics are orthonormal for $d\Omega$. The addition theorem and orthogonality give

$$
 \|u_y\|=1,\qquad \int |u_y\rangle\langle u_y|\,d\mu(y)=I_M/M.
 \tag{A1}
$$

On the one-particle space let $p_y$ project onto $u_y\otimes\mathcal R$, where $\mathcal R$ has one coordinate for each retained radial mode and polarization. Extend by zero on any omitted channels. In symmetric Fock space write

$$
 N_y=d\Gamma(p_y),\quad P_y=1_{\{0\}}(N_y),\quad
 \mathcal N=d\Gamma(I),\quad \Pi_K=1_{[0,K]}(\mathcal N).
$$

On each particle sector $\int N_y\,d\mu\le\mathcal N/M$ by (A1), with equality if there are no omitted channels. The projection $P_y$ puts the oscillators active at $y$ in their vacuum and is the identity on the other oscillators.

Consider a measurable family $0\le A_y\le B I$, for some $0<B<\infty$, acting only on $\Gamma_s(\operatorname{Ran}p_y)$ with the identity on the complementary Fock factor. The scalar and averaged operators of interest are

$$
 m_y=\langle\Omega,A_y\Omega\rangle,\qquad
 m=\int m_y\,d\mu,\qquad T=\int A_y\,d\mu .
$$

In particular $P_y A_y P_y=m_y P_y$. The active action also preserves the number of particles in the complementary factor.

**Theorem 1.** Put $r=B(K+1)/M$. For $a>0$ one has

$$
 \left\|\left(\frac{a}{a+T}-\frac{a}{a+m}I\right)\Pi_K\right\|
 \le \frac{\sqrt a}{a+m}\left(\sqrt{rm/a}+\sqrt{r}+r/\sqrt a\right)
 \le \frac32\sqrt{r/a}+r/a.
 \tag{A2}
$$

If $P=1_{[0,\ell]}(T)$ with $0\le\ell<m$ then also

$$
 \|P\Pi_K\|\le
 \frac{\sqrt{rm}+\sqrt{\ell r}+r}{m-\ell}.
 \tag{A3}
$$

These are norms of full images of the sector. They do not replace a function of $T$ by a function of a compression.

**Proof.** Decompose the input according to the active vacuum,

$$
 (T-m)\Pi_K=
  \int (1-P_y)A_y P_y\Pi_K\,d\mu
 +\int A_y(1-P_y)\Pi_K\,d\mu
 -\int m_y(1-P_y)\Pi_K\,d\mu .
 \tag{A4}
$$

The first integrand creates at least one active particle and leaves at most $K$ other particles. Its range lies in

$$
 Q_y=1_{\{N_y\ge1,\ \mathcal N-N_y\le K\}} .
$$

The two number operators commute. On the total $n$-particle sector for $n\ge1$, $Q_y\le N_y/\max(1,n-K)$. By (A1), $\int Q_y\,d\mu\le (K+1)I/M$ on **every** sector. Pair the first integral of (A4) against an arbitrary unit vector $g$ and use Cauchy–Schwarz in $y$. For a unit input $f$ the result is bounded by

$$
 \left(\int\|Q_y g\|^2d\mu\right)^{1/2}
 \left(\int\|A_y P_y\Pi_K f\|^2d\mu\right)^{1/2}
 \le \sqrt{(K+1)B m/M}.
 \tag{A5}
$$

Here $A_y^2\le B A_y$ and $P_y A_y P_y=m_yP_y$ give the second factor. This proof requires no bound on the number of particles the integrand can create.

For the second integral and arbitrary $g$, two positive-form Schwarz inequalities give

$$
 \left|\int\langle g,A_y(1-P_y)\Pi_K f\rangle\,d\mu\right|
 \le \|T^{1/2}g\| \sqrt{BK/M},
 \tag{A6}
$$

since $1-P_y\le N_y$. Finally $m_y(1-P_y)$ is positive and preserves total number. The third integral restricted to the sector has norm at most $BK/M$ by (A1).

Multiply (A4) on the left by $(a+T)^{-1/2}$. The resulting norm is at most $\sqrt{rm/a}+\sqrt r+r/\sqrt a$ by (A5)–(A6) and $\|T^{1/2}(a+T)^{-1/2}\|\le1$. The resolvent identity gives the first inequality in (A2), and $\sqrt m/(a+m)\le1/(2\sqrt a)$ the second. Instead multiply (A4) on the left by $P$, using $\|T^{1/2}P\|\le\sqrt\ell$. Since $(m-T)P\ge(m-\ell)P$, this gives (A3). $\square$

A useful refinement for $K=0$ is exact cancellation of the last two integrals in (A4), leaving the vacuum variance bound $\|(T-m)\Omega\|^2\le B m/M$.


## 2. A clock resolvent without a pointwise limit

First condition on the retained corner coordinates. Let $\Delta=1-\epsilon$, $\rho_y>0$, $a_c=\int \rho_y\,d\Omega$ and $\int\rho_y^2\,d\Omega=A$. Use the actual weight in (5.5). Let $X_{N,L;y}(v)$ denote a positive focusing realization in the retained radiative coordinates at these corners. The only angular hypothesis here is that its **bounded spectral factors** act on the active oscillators alone with identity on all the others. The same Gaussian widths across angular labels at fixed radial frequency and polarization in §4.4 ensure that the same angular rotation applies to the position, momentum and Fock coordinates. For the bare reconstruction the symbols use that combination of variables by (A.44)–(A.45b). The domain of the operator must respect the separation as well. The statement is valid for any measurable positive operators so realized, including a measurable family of spectral regularizations. Set

$$
 A_{N,L;y,R}=\frac{4\pi\rho_y^2}{a_c}
           \int_\epsilon^1 e^{\min(X_{N,L;y}(v),R)}\,dv,\quad
 T_{N,L;R}=\int A_{N,L;y,R}\,d\mu,\quad
 m_{N,L;R}=\langle\Omega,T_{N,L;R}\Omega\rangle .
 \tag{A7}
$$

Here $R$ is the focusing cap. For a fixed corner with bounded density we may take

$$
 B=\frac{4\pi\Delta\|\rho^2\|_\infty}{a_c}e^R .
$$

If angular truncations of the corners are also used, the same estimate works on any band where these prefactors are bounded uniformly. Uniform convergence of the truncated $h$ to a continuous function at almost every corner suffices for a finite bound depending on that corner.

**Corollary 2.** If $L\to\infty$ and $e^R(K+1)=o(M)$, the norm on the left of (A2) tends to zero for each such corner and fixed $a>0$, regardless of radial mode count. For $K$ fixed this gives strong convergence of the difference on the entire Fock space by density. At almost every corner the resolvent difference is bounded in norm by two. Thus dominated convergence gives strong convergence on each fixed vector in the corner direct integral, as well as convergence of the sector error norms in every finite $L^p$ over the corner probability measure. Essential-supremum control needs additional uniformity. More generally the uniform bound on growing sectors applies on each uniform corner band.

Three consequences explain which data are needed.

1. **Fixed cap first.** If the bounded filters $a/(a+T_{N,L;R})$ have weak limits for fixed $R$, these limits belong to the weakly closed algebra of scalar corner multipliers tensored with radiation identity. This conclusion does not require convergence of the individual operators at each angular label. If these limits are the capped clock resolvents required by (C.12)–(C.14), all the subsequent filters and windows of the limit clock belong to that same algebra. A nonzero incoming window then has infinite rank. The same conclusion holds for any family of caps obeying $e^R=o(M)$ whose resolvents have limits identified with the physical ones.
2. **A scalar recovery test.** If $m_{N,L;R}$ tends to $m_R$ in corner probability for each fixed positive integer $R$, then the resolvents converge strongly to multiplication by $a/(a+m_R)$. Indeed the scalar functions are bounded and convergence in probability on the corner probability space implies strong multiplier convergence by truncation of test vectors. If the caps are nested, $m_R$ increases after adjustment on null sets. Taking this order of limits, (C.14) gives multiplication by $a/(a+m_\infty)$, zero on $\{m_\infty=\infty\}$, where $m_\infty=\sup_R m_R$. For this prescription the incoming window survives exactly if $\{m_\infty\le\ell\}$ has positive corner probability. The numerical object to compute at each resolution is the vacuum expectation **after** spectral capping in (A7). The divergence of an uncapped vacuum expectation is a different test.
3. **Escape with no rate for the cap.** In the situation of item 2, if $m_\infty=\infty$ almost surely, all windows at fixed finite thresholds tend strongly to zero for arbitrary caps $R_{N,L}\to\infty$, including the uncapped form on its domain closure. For any fixed $R$ the increasing form inequality $T_{N,L;R_{N,L}}\ge T_{N,L;R}$ eventually holds. By the variational formula for a positive resolvent it reverses for the filters, also for the filter extended by zero off a form-domain closure. Use $1_{[0,\ell]}(T)\le(1+\ell/a)a/(a+T)$, test on a fixed vector and then take $R\to\infty$. The same proof works when a slower growing cap $S_{N,L}\le R_{N,L}$ has $m_{N,L;S}\to\infty$ in probability and $e^S=o(M)$. More generally for testing escape one can use (A3) if $(K+1)e^S=o(M m_{N,L;S})$ and $m_{N,L;S}\to\infty$ on the bands. Convergence in corner probability suffices for claims about fixed vectors. To transfer (A3) to higher caps, first deduce strong zero for the smaller-cap resolvent by splitting its spectrum at an arbitrarily large fixed threshold. Projection order need not follow from a form inequality.

**A quantitative obstruction to a bounded-cost sequence.** If $m>\ell$ and $f$ is a unit vector in the window at $\ell$, (A3) implies

$$
 \|\Pi_K f\|\le\frac{\sqrt{rm}+\sqrt{\ell r}+r}{m-\ell}.
 \tag{A8}
$$

For example if $m\to\infty$ at the same scale as $B$ with $B/m$ bounded, the low-particle mass vanishes for $K=o(M)$, even when the cap is much larger than $\log M$. This estimate does not assume that the window is spanned by finite occupation vectors. It requires no estimate of cross terms in the **uncapped** velocity norm.

## 3. Form limits with arbitrary corner action

We next allow the bounded positive factors to act on the corner space in any way and drop any uniform bound on the density over corners. For definiteness use the same input multiplier $Y_y=\rho_y a_c^{-1/2}$ at every radiation cutoff. Assume the positive bounded factor $C_{N,L;y,v}$ has norm at most $e^R$ and is the identity on the inactive radiative factor in the sense of tensor extension. It can mix the corners and the active radiation arbitrarily. The cap $R$ is fixed in this section.

Suppose that the capped form (5.5) is a limit of the matrix elements

$$
 \int d\Omega\,dv\,\langle Y_y g,C_{N,L;y,v}Y_y f\rangle
 \tag{A9}
$$

on a dense form test of finite particles and corner vectors in $D(a_c^{-1/2})$. More precisely it suffices that convergence holds on a tensor product of the finite particle tests with a core of $a_c^{-1/2}$, and that the limiting form is closed with the bounds and domain of (C.12). Then the capped operator acts by the identity on radiation. No strong limit or pointwise convergence is required.

To prove this, on the tensor tests replace both radiation factors by $P_y$ applied to them. For a product vector $f=\alpha\otimes f_K$,

$$
 \int d\Omega\, \|(1-P_y)Y_y f\|^2
  =\int d\Omega\,\|Y_y\alpha\|^2\,\|(1-P_y)f_K\|^2\longrightarrow0 .
$$

Indeed for fixed finite labels the second factor tends to zero at every $y$ by (A1)'s explicit $u_y$ and the number bound. Equivalently first prove it for bounded angular weights by (A1) and then approximate the $L^1$ weight. The dominating function is integrable since $\int\|Y_y\alpha\|^2d\Omega=A\|a_c^{-1/2}\alpha\|^2$. The same holds for $g$, so the change in (A9) tends to zero by Cauchy–Schwarz. Between active vacua the integrand reduces to the corner operator $\langle\Omega,C_{N,L;y,v}\Omega\rangle_{\rm rad}$ times the overlap of projected radiation vectors. Replace that overlap by the unprojected one by the same bound. Thus the limit is the product of the radiation inner product and the limiting corner form tested on the radiation vacuum. The common form bounds extend this equality from the core to the full domain. Uniqueness of the operator associated with a positive closed form proves the assertion.

Consequently if each capped form is such a matrix-element limit, the unbounded cap limit and all its windows preserve this radiation identity by (C.14). This yields zero or infinite incoming rank even when a corner symmetry is lost. A **resolvent** limit alone is a different premise from (A9) in this noncommuting setting. In particular, form values on tests cannot generally identify a larger extension in the absence of the (C.12) domain and bounds.


## 4. Why the cap scale matters

The next two examples use positive operators with the same angular dependence property. Neither uses the hyperbolic Weyl reconstruction. Take a fixed round corner and divide the clock by its constant no-focusing value $\Delta A/a_c$. Use increasing, exhaustive angular and radial channel cutoffs on a common radiation Fock space, with at least one channel always retained.

### A rank-one limit with a growing cap

Put $g(v)=(v-\epsilon)/\Delta$ and define

$$
 X_y(v)=\log(1+2Mg(v))(1-P_y) .
$$

This has a positive-square realization with first component

$$
 D_y(v)=2\sqrt{\frac{2M g'(v)}{v(1+2Mg(v))}}\,(1-P_y)
$$

and vanishing second component, since $(1-P_y)^2=1-P_y$. At cap $R=\log(1+2M)$ or above the normalized clock is exactly

$$
 T_M=I+M\int(1-P_y)\,d\mu .
$$

Its vacuum value is one. At fixed cap the strong limit is $I$ by Theorem 1. At the displayed growing cap the limit in strong resolvent sense is instead $I+\mathcal N$.

To prove this, on each fixed total $n$-particle sector let $B_M=M\int(1-P_y)d\mu$. Then $0\le B_M\le M\int N_y d\mu\le nI$ there. The middle term converges strongly to $nI$ by exhaustion. The difference of the middle and first terms is positive and bounded by

$$
 \frac{M}{2}\int N_y(N_y-1)\,d\mu .
$$

Its expectation on any fixed finite-label vector is $O(1/M)$ because two fixed slots each project onto the active direction with amplitude $O(M^{-1/2})$ uniformly in $y$. Indeed on the $n$-particle sector the factorial moment sums the ordered projections in distinct slots. Positivity and the norm bound by $n$ turn this expectation estimate into norm convergence of the difference on fixed finite-label vectors. Density gives strong convergence on the sector. Boundedness of the resolvents and density of the finite particle span give the assertion on Fock space. In fact on every sector with at least one retained particle, $1-P_y\ge N_y/n_{\rm ret}$ for the fixed number $n_{\rm ret}>0$ of retained particles. Therefore $B_M\ge1$ there. The window at any threshold in $[1,2)$ consists exactly of the vacuum in the retained factors, with identity on the omitted ones. These projections converge strongly to the rank-one vacuum projection. At any fixed cap, removing modes first and only then raising the cap gives identity at thresholds strictly above one.

### Failure even on the vacuum at the critical scale

Let $v_y$ denote the normalized one-particle vector of one chosen active channel and $\Omega_y$ its active vacuum, with all other active channels also in vacuum. In the active factor take

$$
 \xi_y=(\Omega_y+\sqrt M\,v_y)/\sqrt{M+1},\qquad
 A_y=I+(M+1)|\xi_y\rangle\langle\xi_y|
$$

and extend by identity on the inactive factor. Use $T=\int A_y\,d\mu$, so $B=M+2$ and $m=2$. Write $e$ for the one-particle vector of the chosen channel in the constant spherical harmonic. Then $\langle u_y,e_{\rm ang}\rangle=1/\sqrt M$ and $\int u_y\,d\mu=e_{\rm ang}/\sqrt M$. Directly,

$$
 T\Omega=2\Omega+e,\qquad \langle e,Te\rangle=3-1/M .
$$

Indeed the second identity follows by decomposing $e$ into active and inactive particles of squared lengths $1/M$ and $1-1/M$. The variational formula for $(1+T)^{-1}$ restricted to the two-dimensional test space yields

$$
 \langle\Omega,(1+T)^{-1}\Omega\rangle
 \ge\left(3-\frac1{4-1/M}\right)^{-1}
 \ge \frac4{11}>\frac13=\frac1{1+m}.
$$

These factors can also be realized as the normalized time averages of $\exp(X_y(v))$ by replacing $2M$ above by $2(M+1)$ and $1-P_y$ by the indicated rank-one active projection. Thus the cap may grow fast enough to break the vacuum resolvent comparison itself. These controls explain why the limit order in (C.14) needs explicit attention. They give no identification of the physical second velocity.


### Sharpness for a growing particle sector

For $1\le K\le M$ take $A_y=I+(M/K)(1-P_y)$. Now $m=1$ and $B=1+M/K$. On total number $K$, $0\le T-I\le I$ by (A1). Take all $K$ particles in the constant harmonic in one retained channel. Each has active probability $1/M$ at every angle, so the expectation of $T-I$ is

$$
 \frac{M}{K}\left(1-(1-1/M)^K\right)\ge 1-e^{-1}.
$$

Here $(1-e^{-x})/x$ is decreasing on $(0,1]$. On $1\le t\le2$, $1/2-1/(1+t)\ge(t-1)/6$. Thus the norm in (A2) stays bounded below at $a=1$ when $B(K+1)/M$ is merely bounded. The cap condition is a sufficient uniform condition with the correct scale for this class of integrands.

### Why the corner-band qualifier is needed

Fix $0<\delta<1$. Let $\rho^2 d\Omega/A=(1-\delta)d\mu+\delta\,d\nu_L$ with $\nu_L$ smooth probability bumps chosen so small around a pole $y_0$ that $\|\int u_y\,d\nu_L-u_{y_0}\|\to0$. The mean radius $a_c$ stays bounded below. Use the fixed bounded factor $I+\lambda|\phi_y\rangle\langle\phi_y|$ in the normalized time average, $\phi_y=(\Omega_y+v_y)/\sqrt2$ and $\lambda>0$. In (A7) the norm of $(T-m)\Omega$ is then asymptotic to $\Delta A\lambda\delta/(2 a_c)$ because $\|\int u_y\,d\mu\|=1/\sqrt M$. Both $T$ and $m$ stay uniformly bounded. The resolvent identity thus gives a strictly positive lower bound also for the vacuum resolvent error. All these smooth log densities have neighborhoods preserving half the bound for the respective cutoffs. A Gaussian of full continuous-profile support gives positive probability to each such neighborhood. Thus the full direct-integral essential supremum need not shrink, though fixed-vector convergence still holds.
