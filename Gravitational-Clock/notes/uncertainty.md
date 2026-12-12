# When the two ordered velocities have no common domain

The issue in this note is the existence of the focusing square in a specific finite truncation of (4.16) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). Both polarizations are retained. Keep just the homogeneous radial cosine and all real spherical harmonics through degree $L$. Keep $A,G_N,\hbar>0$ and $0<\epsilon<1$ fixed.

Theorem 1 is an independent Fourier uniqueness result. Sections 2–3 supply a source of the necessary exponential tails. Section 4 explains precisely how the analytic reduction and these results apply to the operator domains. References to the one-dimensional fields and the saddle reduction are to [the Weyl analysis](weyl.md) and [the time-averaged reduction](saddle_reduction.md).

An alternative [complex time argument](pointwise.md) removes the angular and first-velocity hypotheses for a stronger local conclusion. The two proofs share the kernel calculation and the interpolation idea in Theorem 1. They differ in the treatment of arbitrary input tails.

## 1. A Fourier uniqueness result with a moving multiplier

**Theorem 1.** Let $h\in L^2(\mathbb R)$ satisfy $e^{a|x|}h\in L^2$ for some $a>0$. Fix $\theta>0$ and $0<\lambda<a\theta/(8\pi)$. For all sufficiently large $s$ put

$$
 H(s)=e^{\theta s/\lambda}.
$$

Suppose for almost every such $s$ a holomorphic function $m_s$ on $|z|<2H(s)$ has $|m_s|\le C$ there and $|m_s(0)|\ge c>0$. If

$$
 E(s)=\int_{|x|\le H(s)} h(x)e^{-isx}m_s(x)\,dx,
 \qquad
 \int^\infty |E(s)|^2 e^{d H(s)}\,ds<\infty
 \quad(d>0),
 \tag{U1}
$$

then $h=0$ almost everywhere. Measurability of $E$ suffices. There are no smoothness estimates in $s$.

**Proof.** The Fourier transform $F(\zeta)=\int h(x)e^{-i\zeta x}\,dx$ is holomorphic on $|\operatorname{Im}\zeta|<a$. Cauchy–Schwarz bounds it uniformly for $|\operatorname{Im}\zeta|\le b=a/2$, as well as its first derivative there. Scale $h$ by a constant so $|F|\le1$ on this smaller strip. Write $M(s)=\sup_{v\ge s}|F(v)|$. We prove uniformly for all sufficiently large $s$ that

$$
 M(s)\le \tfrac12 M(s-H(s)^{-1/4})+C_1 e^{-c_1 H(s)^{1/4}}.
 \tag{U2}
$$

Take $H=H(s)$, $\delta=H^{-1/4}$ and $\eta=e^{-H^{1/4}}$. By (U1) there is some $u\in[s,s+\eta]$ satisfying the multiplier assumptions and $|E(u)|\le e^{-dH/4}$. Otherwise the integral over this short interval alone tends to infinity. The bound for $F'$ gives $|F(u)-F(s)|\le C_2\eta$.

Let $m=\max(M(s-\delta),\eta)$ and $D=\log(1/m)\in[0,H^{1/4}]$. Both open half-disks of radius $\delta$ centered at $u$ have $|F|\le m$ on their diameters and $|F|\le1$ on their circular arcs. The subharmonic maximum principle gives

$$
 |F(\zeta)|\le m \exp(C_3 D r/\delta)
 \quad (|\zeta-u|\le r\le\delta/2).
$$

Indeed in the upper half-disk, with $w=(\zeta-u)/\delta$, harmonic measure of the arc equals $(2/\pi)\arg((1+w)/(1-w))$, which is $O(|w|)$ for $|w|\le1/2$. Conjugating $w$ gives the same estimate below. Apply the two boundary bounds to $\log|F|$ or first to a lower truncation of this subharmonic function. Choosing $r=\delta/(2+2D)\ge H^{-1/2}/4$ gives the Cauchy estimate

$$
 |F^{(j)}(u)|\le C_4 m j!\,(4H^{1/2})^j .
 \tag{U3}
$$

Expand $m_u$ through degree $K-1$ with $K=\lfloor H^{1/3}\rfloor$. Its coefficients $b_j$ have $|b_j|\le C(2H(u))^{-j}$. The integrated remainder on $|x|\le H(u)$ is bounded by $2C\|h\|_1\,2^{-K}$. Extend the polynomial integrals to the line. For $X=|x|\ge H(u)$, $(X/H(u))^j\le e^{j(X-H(u))/H(u)}$. Since $K/H(u)<a/2$ for large $s$, summing the coefficient-weighted tails and using Cauchy–Schwarz costs at most $C_5 e^{-aH(u)/2}$. Consequently

$$
 E(u)=b_0F(u)+\sum_{1\le j<K} i^j b_j F^{(j)}(u)
                   +O(e^{-c_2H^{1/3}}).
$$

By (U3) the absolute sum for $j\ge1$ is at most $C_6m\sum_{j\ge1}(2H^{-1/6})^j=o(m)$. Since $|b_0|\ge c$, the estimates for $E(u)$ and $F(u)-F(s)$ give $|F(s)|\le M(s-\delta)/2+C_7\eta$ once $s$ is large. Taking the supremum of this inequality for arguments at least $s$ proves (U2), since $H$ increases and $\delta$ decreases.

Iterate (U2) until the argument first crosses $s-1$. Every step has length at most $e^{\theta/(4\lambda)}H(s)^{-1/4}$ prior to the crossing. Thus at least $e^{-\theta/(4\lambda)}H(s)^{1/4}$ steps occur. The sum of the errors is bounded by twice their largest value along this interval. With constants depending on the fixed parameters we obtain

$$
 |F(s)|\le M(s)\le C_8 \exp(-c_3 e^{\theta s/(4\lambda)}).
 \tag{U4}
$$

If $F$ were nonzero, a bounded holomorphic function on $0<\operatorname{Im}\zeta<b$ with these continuous boundary values would satisfy

$$
 \int_0^\infty -\log |F(s)|\,e^{-\pi s/b}\,ds<\infty .
 \tag{U5}
$$

For completeness map the strip by $w=e^{\pi\zeta/b}$ to the upper half-plane, then to the disk sending a nonzero value of $F$ to the center of the parameterization. Jensen's inequality for the subharmonic logarithm bounds the circular means of $-\log|F|$ by the finite value at the center. Fatou's lemma gives integrability against boundary harmonic measure. On the positive half-line $w\ge1$ this measure has density comparable to $w^{-2}\,dw$, giving (U5). Since $\theta/(4\lambda)>\pi/b$, (U4) contradicts (U5). Thus $F=0$, and Fourier uniqueness proves the theorem. $\square$

Equivalently one can put $s=\lambda\log R$ and $H=R^\theta$. A weighted $L^2(dR)$ estimate then suffices for (U1), as $ds=\lambda\,dR/R$. A bound by a power of $1/R$ would be insufficient in this argument.


## 2. A one-sided graph estimate

Use $x=q-\log |k|$, $m=e^{-x}$, $s=\sqrt{p^2+m^2}$ and $w=ts-\operatorname{arsinh}(p/m)$ as in (7) of the Weyl analysis. In this section $s$ denotes speed. Let $T$ be the self-adjoint closure of the one-dimensional Weyl action of $A_t=s\tanh w$ with parameter $\gamma>0$, for any fixed $t>0$.

**Lemma 2.** For $0<\alpha<1$ one has

$$
 \|1_{\{x<0\}}e^{-\alpha x} f\|
   \le C_{t,\gamma,\alpha}(\|Tf\|+\|f\|),\qquad f\in D(T).
 \tag{U6}
$$

**Proof.** For $x$ sufficiently negative, $w\ge ts-\log(1+2s)$ implies $A_t(x,p)\ge e^{-x}/2$ uniformly in $p$. Also $|\partial_x^j A_t|\le C_j e^{-x}$ for each $j\ge1$ there. Indeed differentiating $s$ at least once in $x$ costs at most $C_j m^2/s$, and derivatives on $\tanh w$ have exponential decay in $s$ against polynomial factors.

Fix a bump $\chi$ supported on $[-1,1]$ equal to one on $[-1/2,1/2]$. Put $x_j=-j\delta$, $\chi_j(x)=\chi((x-x_j)/\delta)$ for a fixed sufficiently small $\delta>0$. On compact smooth inputs $u$ supported in $[x_j-\delta,x_j+\delta]$, for large $j$ one has

$$
 \langle u,Tu\rangle\ge c e^{-x_j}\|u\|^2 .
 \tag{U7}
$$

To check this freeze $A_t$ at $x_j$, obtaining a multiplier bounded below by $e^{-x_j}/2$. Multiply the symbol difference by a fixed smooth cutoff in the rescaled midpoint $(x-x_j)/\delta$ equal to one on $[-1,1]$. This does not affect the form on the indicated support. The first two derivatives and the value of the difference with cutoff, in that rescaled coordinate, are $O(\delta e^{-x_j})$ uniformly in $p$. Its Fourier transform in the rescaled coordinate is bounded by $C\delta e^{-x_j}(1+|\xi|^2)^{-1}$. Each frequency of the midpoint is just a multiplier between two unitary modulations. The integrated error is $O(\delta e^{-x_j})\|u\|^2$, proving (U7) after the fixed choice of $\delta$.

The commutators $[T,\chi_j]$ are bounded uniformly in $j$. For nearby unit intervals of $x,y$ use the divided difference of the cutoff times $\partial_p A_t$ as in §3.2 of the Weyl analysis. Its fixed $x,y$ derivatives are bounded by constants depending on $\delta$, since the midpoints on all nonzero nearby blocks are negative for large $j$. Expanding this localized amplitude in Fourier series in both positions bounds each such block by a sum of modulated multiplier norms. The number of nearby offsets is fixed. For separated intervals at distance at least one, (9) there gives an integrable $C|x-y|^{-2}$ bound because one of $x,y$ lies in the negative support whenever the difference is nonzero.

Apply (U7) to $\chi_j f$. Cauchy–Schwarz and this commutator bound give

$$
 \|\chi_j f\|\le C_\delta e^{x_j}(\|Tf\|+\|f\|).
$$

Pass from compact smooth tests to $D(T)$ by graph approximation using §3.2. Squaring and summing over the half-width plateau intervals costs the finite series $\sum_j e^{-2(1-\alpha)j\delta}$ after weighting. The remaining bounded interval is immediate. $\square$

## 3. Angular evaluation transfers the other tail

Use orthonormal real harmonics $Y_i$ on the unit sphere including the constant, through degree $L$, and write $n=L+1$. The unit evaluation vector is $u_y=(\sqrt{4\pi}/n)(Y_i(y))_i$ by the addition formula.

**Lemma 3.** If $L\ge1$, for every $y$ there is a nonempty open set of $y'$ with $u_y\cdot u_{y'}<-1/10$.

**Proof.** The overlap at separation $\vartheta$ is

$$
 \frac1{n^2}\sum_{\ell=0}^{n-1}(2\ell+1)P_\ell(\cos\vartheta)
 = \sum_{r=0}^{n-1}
    \frac{(-n^2\sin^2(\vartheta/2))^r}{r!(r+1)!}
    \prod_{j=1}^r\left(1-\frac{j^2}{n^2}\right).
 \tag{U8}
$$

For instance insert the binomial expansion of $P_\ell(1-2x)$ with coefficient $(-1)^r\binom{\ell}{r}\binom{\ell+r}{r}$ at $x^r$. The weighted sum over $\ell$, with the factor $(-1)^r/(r!)^2$ removed, follows by taking the difference at $n+1,n$ of $(n/(r+1))(n+r)!/(n-1-r)!$ for $n\ge r+1$, extended by zero at $n=r$. For $n=2$ the antipodal value is $-1/2$. For $n\ge3$ choose $\sin(\vartheta/2)=5/(2n)$. An upper bound on (U8) is the sum through $r=10$, since subsequent terms alternate with decreasing magnitude until termination. When $n\le10$ the added terms vanish.

Here is a rational certificate for the bound, using only a degree-ten polynomial. Write

$$
 p(t)=\sum_{r=0}^{10}\frac{(-25/4)^r}{r!(r+1)!}
            \prod_{j=1}^r(1-j^2 t/9)=\sum_{j=0}^{10}p_j t^j .
$$

For $k=0,\ldots,10$ put $b_k=\sum_{j\le k}p_j\binom{k}{j}/\binom{10}{j}$. Direct substitution bounds $1000 b_k$ from above respectively by

$$
 -131,\ -136,\ -142,\ -148,\ -153,\ -159,\ -165,\ -169,\ -173,\ -174,\ -170 .
$$

Since $p(t)=\sum_k b_k\binom{10}{k}t^k(1-t)^{10-k}$, this bounds $p(9/n^2)$ by $-131/1000$ on the required range. Continuity gives the open set. $\square$

Now represent the first polarization by positions $\mathbf q$ and the second by momenta $\mathbf k$. At each angle the physical evaluation pair is

$$
 q_y=H u_y\cdot\mathbf q,\qquad
 k_y=H u_y\cdot\mathbf k,\qquad
 H^2=\frac{(L+1)^2}{4\pi D},\qquad D=\frac{1-\epsilon}{2}.
 \tag{U9}
$$

The one-dimensional Weyl parameter is $\gamma=\hbar H^2$. The change to $x_y=q_y-\log|k_y|$ is a translation and a fixed dilation on each line, with constant Jacobian accommodated by unitary normalization. The set $k_y=0$ has measure zero for each fixed $y$.

**Lemma 4.** Fix the corner coordinates and $\mathbf k$. Suppose $F(\mathbf q)\in L^2$ has, for almost every angle $y$, a first velocity in $L^2(d\mathbf q)$ at some positive time $t_y$, acting by the self-adjoint $T$ of Lemma 2 in $x_y$. Suppose also $k_y\ne0$ almost everywhere. Then for almost every $y$ and almost every orthogonal spectator coordinate $\mathbf q_\perp$ along that direction, the corresponding line function $f$ satisfies

$$
 e^{a_0|x_y|}f(x_y)\in L^2(dx_y),\qquad a_0=1/25.
 \tag{U10}
$$

**Proof.** For any good $y$ integrate (U6) with $\alpha=1/2$ over the orthogonal coordinates. Its constant is independent of them. This gives $\int e^{-x_y}|F|^2\,d\mathbf q<\infty$ using also $F\in L^2$. Choose another good angle $y'$ in the open set of Lemma 3. The same integral is finite with $x_{y'}$ in place of $x_y$. On each line for $y$,

$$
 x_{y'}=(u_{y'}\cdot u_y)x_y+c(\mathbf q_\perp,\mathbf k)
$$

with the additive constant finite and independent of $x_y$. Disintegrate the two finite integrals on the same family of lines. Their weights dominate $e^{2a_0|x_y|}$ on the respective half-lines up to finite line-dependent factors. This proves (U10). The use of the full $L^2(d\mathbf q)$ bound before changing the direction of the lines is essential. $\square$


## 4. The operator conclusion and its scope

We make the hypothesis about the column explicit. For each angle $y$ take an upper endpoint $v_0\in(\epsilon,1)$, and use $v$ for the integration variable within (4.16). At fixed coordinates of the retained corners put

$$
 t_y(v)=\frac{8\pi G_N}{\rho_y^2}\left(\frac1\epsilon-\frac1v\right).
 \tag{U11}
$$

The density $\rho_y^2$ is positive and finite almost everywhere, with integral $A$ on the sphere. The first component at time $v$ is $t_y'(v)\widehat A_{t_y(v)}$ on each line (U9), with the closure of §3.2 of the Weyl analysis. After removing the factor $-t_y'(v)\operatorname{sgn}(k_y)$, the second component $Y_t f$ obeys the weak product identity

$$
 \langle e^{-\widehat Z_t}b,Y_t f\rangle
       =\langle\widehat B_t b,f\rangle,\qquad b\in C_c^\infty(\mathbb R).
 \tag{U12}
$$

Here $Z_t=\log\cosh w-\log s$, $B_t=s^2\operatorname{sech}^2 w$ as in (7). In particular the factor $|k_y|$ from $e^{\widehat z^1}$ cancels the modulus of the denominator in the second derivative. Equation (U12) follows for the natural product $e^{\widehat Z_t}\widehat B_t$ and its graph closure by (12) and (20) of the Weyl analysis. The conclusions below need it only almost everywhere on the fibers for a measurable output locally square integrable in time. For the graph closure of the whole column one obtains the same condition by passing to a subsequence with convergence almost everywhere in the fiber norms. Each fixed time and angle has a countable dense system of compact smooth tests in the smooth test topology on compact supports. Thus the weak identities may be used simultaneously in $b$.

**Scalar step.** Let $f$ satisfy (U10). Suppose (U12) holds with $\int_I\|Y_{1/(\gamma\lambda)}f\|^2\,d\lambda<\infty$ on a closed interval of positive $\lambda$ containing an interior point

$$
 0<\lambda_0<10^{-5} a_0 .
 \tag{U13}
$$

The [time-averaged reduction](saddle_reduction.md) gives (U1) with $s=\lambda_0\log R$, $\theta=1/12$ and

$$
 h(z)= e^{-i\lambda_0 z^2/2+i\lambda_0(1-\log(\gamma\lambda_0))z+\pi\lambda_0 z/2}\, f(z).
$$

Since $e^{(a_0/2)|z|}h\in L^2$ and $\lambda_0<(a_0/2)\theta/(8\pi)$, Theorem 1 applies. Thus $f=0$. This step depends on the full uniform integral estimate in that reduction. In particular an asymptotic with additive error $O(R^{-1/2}\log^2 R)$ for each fixed input coordinate would not prove the assertion.

**Theorem 5 (homogeneous radial truncation).** Use the two components just specified with $L\ge1$. If

$$
 \frac{8\pi G_N\hbar H^2}{2A/(4\pi)}
 \left(\frac1\epsilon-\frac1{v_0}\right)>\frac{10^5}{a_0},
 \tag{U14}
$$

the only input with finite time-integrated squared components up to $v_0$ for almost every angle is zero. It suffices to assume finiteness on every compact subinterval of $(\epsilon,v_0)$, with the same input. The input may be multiplied by a finite, strictly positive factor depending measurably on angle, corner coordinates and $\mathbf k$, independent of the entire first configuration $\mathbf q$ and of integration time. No uniform angular bound on the squared components is required.

**Proof.** Fubini first fixes the corner parameters and the whole vector of second momenta $\mathbf k$. For almost every such choice the first velocity belongs to $L^2(d\mathbf q)$ at almost every time for almost every angle, and $k_y\ne0$ almost everywhere. Any nonzero scalar weights depending on the angle and corners can be divided out at this point. Countably many compact subintervals suffice. By Lemma 4 the line bound (U10) then holds at almost every angle, for almost every choice of the other first coordinates. This step uses the first velocity at angles beyond the set chosen next.

By the integral of $\rho_y^2$, at least half the sphere has $\rho_y^2\le2A/(4\pi)$. On this set (U14) implies $\gamma t_y(v_0)>10^5/a_0$. Choose any good angle there. The change $\lambda=1/(\gamma t_y(v))$ admits an interval as in (U13) strictly inside the allowed time range. Its Jacobian and the removed factors are bounded above and away from zero on that compact interval for the fixed parameters. Fubini in the orthogonal first coordinates gives the hypothesis of the scalar step on almost every line. Hence $F=0$ in $L^2(d\mathbf q)$ for almost every initial parameter choice. Unitarity of the representation proves the claim. $\square$

For any fixed positive couplings, area and $v_0$ the inequality holds for all sufficiently large finite $L$. The numerical threshold is only sufficient.

**Consequences for the clock.** Suppose the square-root domain of the chosen positive focusing operator at almost every $(y,v)$ requires exactly these components or at least their local square integrability up to $v$. A finite-cost vector for (5.5) would give that property after multiplication by $\rho_y a^{-1/2}$ at almost every $(y,v)$, since $e^X\ge X$ for its positive spectral calculus. Restrict to $v>v_0$, drop the positive scalar as in the theorem and use that $s/4$ in the original integral (4.16) is bounded below by $\epsilon/4$. Thus the finite-cost domain is $\{0\}$ under these assumptions.

This is an obstruction to assuming a common domain. The theorem concerns simultaneous almost-everywhere integrability in angle. It does not by itself assert triviality of the domain at a single fixed angle. If the clock is defined on the closure of the finite-cost domain and the spectral projection is extended by zero as in §7.2, the resulting incoming window in this truncation is zero. If a densely defined self-adjoint clock on the entire incoming space is required, these hypotheses prevent that construction. Neither conclusion settles the full (5.48c). The homogeneous truncation need not be an invariant subspace of any model with additional radial modes. The full GNS space can also contain states outside the incoming space.
