# Reading a bounded profile with two corner harmonics

The [bounded profile criterion](cap_profiles.md) reduces a clock with local density dependence to a scalar function at each cap. Here are two ways to detect the limit using corner states on the original sphere. One dipole suffices to test a neighborhood for survival. A dipole and arbitrarily small quadrupoles suffice to recover **all** the bounded profile, even when it is only measurable. A final result explains when varying the total area can help and why almost-everywhere regularity alone is insufficient.

## 1. Assumptions and preparations

Use the hypotheses and normalization of [the profile criterion](cap_profiles.md), §1. In particular, $r_0=A/(4\pi)>0$, $d\sigma=d\Omega/(4\pi)$, $x_h=h-\log\int e^h\,d\sigma$, $r_h=r_0 e^{x_h}$ and $a(h)=\int\sqrt{r_h}\,d\Omega$. At a fixed cap $R$ set $F_j=F_{j,R}$ as in (1) there. For any bounded measurable $F$ write

$$
 \mathcal D_F(h)=\int e^{x_h}F(x_h)\,d\sigma,\qquad
 b_F(h)=\frac A{a(h)}\,\mathcal D_F(h).                              \tag{1}
$$

For $F\ge0$ the normalized clock resolvent at $p>0$ is the scalar $p/(p+b_F(h))$ in the multiplier limit. A deterministic test profile below has no mass at critical values and is insensitive to the choice of representative in $L^\infty$.

Take $z=y_3$ on the unit sphere and

$$
             h_{t,u}(y)=t z+u(z^2-1/3),\qquad t>2|u| .
                                                                         \tag{2}
$$

These profiles have nonvanishing derivative with respect to $z$. For any such profile $h_*$, one may use a sequence of **normalizable** corner preparations in (4.10). At step $m\ge2$ replace the first $m$ complete nonconstant harmonic degrees of the reference wavefunction by independent Gaussian wavefunctions centered at the coefficients of $h_*$ with standard deviations $1/m$ times their original values. Leave the rest untouched, including the radiation vacuum. Denote the product state by $\psi_m(h_*)$. Only finitely many factors change at each step. Its corner law tends to $h_*$ in mean square in $H^4$, by the summability in the profile criterion. Thus it concentrates in $C^1$. No delta function state is needed.

On any subsequence with $F_j\stackrel{*}{\rightharpoonup} F$ the following iterated limit holds for the physical normalizations of the **approximating** clock $T_{j,R}$:

$$
 \lim_{m\to\infty}\lim_{j\to\infty}
  \left\langle\psi_m(h_*),\frac p{p+T_{j,R}}\psi_m(h_*)\right\rangle
       =\frac p{p+b_F(h_*)}.                                           \tag{3}
$$

First use the strong bounded resolvent limit from [§2 of the profile criterion](cap_profiles.md) for each fixed $m$. For the second limit use continuity of (1) at $h_*$ in $C^1$, by total variation convergence of the pushforward measures proved there. The limiting fraction is strictly positive at each finite cap and determines $\mathcal D_F(h_*)$ by inversion. The order of limits in (3) allows arbitrary relative growth of the radiation cutoffs with the corner cutoff under those hypotheses.

## 2. One dipole for survival

Take $u=0$. With $c(t)=\log(\sinh(t)/t)$, $\alpha=-t-c(t)$ and $\beta=t-c(t)$,

$$
        2t\,\mathcal D_F(h_{t,0})=\int_{\alpha(t)}^{\beta(t)} e^x F(x)\,dx .
                                                                         \tag{4}
$$

Indeed $z$ is uniform on $[-1,1]$. Since $0<c(t)<t$, this interval straddles zero. Its endpoints tend to zero as $t\downarrow0$, and exhaust the line as $t\to\infty$. With increasing weak-* profiles $F_R$ along a common sequence, the following are equivalent.

* Some fixed finite window of the iterated limit has nonzero incoming range.
* At some rational $t>0$, the right hand side of (3) for $h_{t,0}$ remains bounded away from zero as $R\to\infty$, for one fixed $p>0$.
* At some rational $t>0$ the left hand side of (4), evaluated at $F_R$, stays bounded as $R\to\infty$.

The proof uses positivity, monotone convergence and the local integrability criterion through zero. The rank is infinite in this case. Requiring the test for every positive rational $t$ instead characterizes density of the limiting form domain. The first accepted reading can be strictly below $b_F(h_{t,0})$ for the tested dipole. The infimum and its possible attainment are given by the two-value formula in [the scalar analysis](scalar.md).

Without any convergence assumption the same single family tests **all** simultaneous cap schedules. Replace $F_R$ in the third item by $F_{j,R}$ and take $\liminf_j$ at each fixed $R$. Failure of the resulting boundedness test at every $t>0$ rational is equivalent to strong escape on every schedule, by comparison of (4) with the two-sided intervals in (4) of [the profile criterion](cap_profiles.md). The numbers $\mathcal D_{F_{j,R}}(h_{t,0})$ here are evaluated directly by (4). This last assertion does not interchange limits in the wavefunctions of (3).

## 3. Recovering the profile from dipoles and a small quadrupole

**Theorem.** Suppose $F,G\in L^\infty(\mathbb R)$. If $\mathcal D_F(h_{t,u})=\mathcal D_G(h_{t,u})$ for all positive rational $t$ and $u=0$ and for $u=1/n$ with $2/n<t$, then $F=G$ almost everywhere. Any sequence of nonzero $u$ tending to zero in place of $1/n$ also works.

**Proof.** Write $H(x)=e^x(F(x)-G(x))$. Continuity of the test integrals in $t$ extends the hypotheses to all admissible real $t$ for each $u$ in the list. Put

$$
 P(t)=\int_{\alpha}^{\beta} H(x)\,dx,\qquad
 K(t)=\int_{\alpha}^{\beta}(x+c(t))H(x)\,dx,
 \qquad m_i(t)=\frac{\int_{-1}^1 z^i e^{tz}dz}{\int_{-1}^1 e^{tz}dz}.
$$

By (4), $P=0$. Both functions are locally absolutely continuous on $(0,\infty)$. Since $c'=m_1$ and $|m_1|<1$, the two endpoints are smooth monotone maps with nonzero derivatives. Thus almost every $t$ has Lebesgue points of $H$ at both endpoints. Differentiating $P$ and $K$ there gives

$$
 (1-m_1)H(\beta)+(1+m_1)H(\alpha)=0,\qquad
 K'=t(1-m_1^2)\big(H(\beta)-H(\alpha)\big).                       \tag{5}
$$

For the second equality, the term $c'P$ vanishes. The boundary contribution is $t((1-m_1)H(\beta)-(1+m_1)H(\alpha))$, yielding (5) by the first equality.

Differentiate in $u$ at zero. The normalized argument $x$ in (2) varies by $z^2-m_2$ to first order. Both endpoints move with velocity $1-m_2$. In the change of variables from $z$ to $x$, the Jacobian is $1/(t+2uz)$ and its derivative at fixed $x$ is $-2(x+c(t))/t^3$ at zero. Thus the vanishing first variation gives

$$
              (1-m_2)\big(H(\beta)-H(\alpha)\big)=2K/t^2 .           \tag{6}
$$

For measurable $H$ this differentiation uses only the endpoint Lebesgue points and a smooth inverse in the interior. More explicitly, extend the inverse to a fixed neighborhood of the original interval for small $|u|$. Differentiate its bounded Jacobian under the integral on the fixed interval. The extra and missing end segments have the stated first variations by the Lebesgue point property. The derivative must be zero since the integral vanishes on a sequence approaching zero.

Consequently $K'=2(1-m_1^2)K/[t(1-m_2)]$. The coefficient is continuous on every compact subinterval of $(0,\infty)$. One solution is produced by $H_*(x)=e^x-1$, since its integral against the unweighted $z$ law under any normalized profile vanishes. Its $K_*$ is strictly positive for every $t>0$, by integrating $w e^{w-c(t)}$ on $-t<w<t$. Thus $K=d K_*$ for a single constant $d$. The two linear equations (5)–(6) determine the two endpoint values of $H$ almost everywhere. They equal $d H_*$ at those endpoints, which parameterize $(-\infty,0)$ and $(0,\infty)$. It follows that $F-G=d(1-e^{-x})$ almost everywhere. The original functions are bounded, so $d=0$. $\square$

**Consequence.** At a fixed cap it suffices that the diagonal expectations on the left of (3) converge as $j\to\infty$ for each of this countable list of states and every fixed $m$, at **one** $p>0$. All weak-* cluster profiles then give the same data by (3), so they agree by the theorem. Weak-* compactness and metrizability on a bounded ball give full weak-* convergence and hence strong convergence of the capped clock resolvents. This is an identification result within the active, local-density class. Equality of these diagonals alone would not identify a completely different operator with unspecified corner action.

Dipole data alone have a kernel. For example pick a nonconstant smooth $B(t)$ supported in $1<t<2$. Define $H(\alpha(t))=B'(t)/\alpha'(t)$ and $H(\beta(t))=B'(t)/\beta'(t)$, zero at $x=0$. Then $H$ is bounded and compactly supported away from zero. Its integral in (4) in place of $e^xF$ has zero derivative and vanishes for small $t$. Even a sufficiently small perturbation of a positive constant by $e^{-x}H$ stays positive and gives identical dipole data. The quadrupole test separates them.


## 4. A category test when several areas are available

Here is a different condition that uses the absolute density $r$. It is conditional on using the **same local prescription and the same radiation Gaussian** over a range of total areas. No coupling is varied. It may not apply if the widths are chosen separately in each area sector, as in an area-dependent perturbative expansion.

Let $J\subset(0,\infty)$ be an open interval. For each $r_0\in J$ suppose that the area $4\pi r_0$ is available with the corner support above. Suppose the terminal pointwise resolvent is the radiation scalar $m(r)I$, $0<m\le1$ almost everywhere, acting by multiplication at the local density $r=r_h(y)$ with the **same** $m$ for these areas. Assume the earlier fields decompose over corners and are bounded by the terminal operator in form order in those fibers. Let $m_j:J\to[0,1]$ be continuous functions converging weak-* to $m$ on compact intervals, for example a convergent sequence of finite terminal vacuum resolvent means with these properties. If

$$
            \{r\in J:\liminf_j m_j(r)>0\}
                    \quad\text{is nonmeager in }J,                  \tag{7}
$$

then there is a nonempty open subinterval $U\subset J$ for which every $r_0\in U$ has an infinite-rank incoming window at a finite threshold.

Indeed the set in (7) is a countable union over positive integers $M,k$ of relatively closed sets $\bigcap_{j\ge k}\{m_j\ge1/M\}$. One contains a nonempty open interval $U$. On it the limit satisfies $m\ge1/M$ almost everywhere by testing with nonnegative functions. For $r_0\in U$ choose a positive-probability corner ball about $h=0$ so small that the entire range of $r_h$ lies in $U$. The angular pushforwards are absolutely continuous almost surely. On this ball $X_y(1)=(m(r_h(y))^{-1}-1)I\le(M-1)I$ almost everywhere. The earlier operators there are themselves bounded by $(M-1)I$, so the spectral exponential is bounded by $e^{M-1}I$. The corner scalar $a(h)$ is bounded away from zero. Equation (5.5) is therefore bounded on the infinite-dimensional subspace with this corner support. The min–max test supplies a fixed finite threshold. This proof uses a bound on the realized terminal operator and its form order. The noncommuting example in [the finite squeeze analysis](squeeze_transfer.md), §7, shows why terminal convergence before taking the clock limit needs care.

At a **prescribed** $r_0$ only the corresponding open-interval conclusion around that $r_0$ suffices in this argument. An interval elsewhere would disprove a universal assertion over all areas under the same hypotheses, while leaving that particular sector unresolved.

### Full Lebesgue measure does not imply (7)

Take an enumeration $r_n$ of the positive rationals and

$$
  g(r)=\sum_{n\ge1}\frac{2^{-n}}{|r-r_n|},\qquad
  g_j(r)=\sum_{n=1}^j\frac{2^{-n}}{\sqrt{(r-r_n)^2+j^{-2}}}.
$$

For every compact interval and $0<d<1$ the integral of $g^d$ is finite, by subadditivity and a uniform translated integral for $|r|^{-d}$. Thus $g$ is finite almost everywhere, and $\lambda=2\log(1+g)$ has all finite polynomial moments locally. But $\int_I g=\infty$ for every nonempty open interval $I$. The continuous positive functions $m_j=(1+2\log(1+g_j))^{-1}$ decrease to the bounded function $m=(1+\lambda)^{-1}$, which is positive almost everywhere. The set of points with positive limit is meager, because each closed sublevel set of $g$ has empty interior. Values on the exceptional null set can be redefined in $m,\lambda$ when using them as multipliers.

In the auxiliary scalar prescription $X_y(v)=\frac{v-\epsilon}{1-\epsilon}\lambda(r_h(y))I$, the final half of the time interval contributes at least $(1-\epsilon)(1+g(r_h(y)))/2$ almost everywhere. All finite windows vanish at **every** fixed area despite the almost-everywhere positive resolvent limit. The functions $m_j$ even converge by monotone scalar approximation. This example changes the reconstruction. It shows why the Baire argument requires a genuine hypothesis such as positive pointwise convergence for every density on an interval.
