# A bounded dipole measurement and a single canonical shear

The clock in [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (5.5), uses a positive area density with fixed integral. We show that covariance of **one bounded area measurement** under a dipole change is enough to exclude eigenvectors of that change. A single canonical shear relates the change to a translation that leaves the nonlinear clock symbols invariant.

The argument works on the full represented space, or on a single positive **area eigenspace**, provided the operators and covariances stated below are realized there. It uses neither a radiation vacuum in this space nor regularity of any one-parameter displacement group. In the operator version the area densities need not commute with one another. The existence of these operators in the physical representation, the admissibility of the shear and the two required covariance statements must be checked separately.

## 1. A strict inequality without a uniform lower bound

Let $d\Omega$ be surface measure on $S^2$. Let $g(y)=e^{c y_3}$ with $c\ne0$ and $m=e^{-|c|},\,M=e^{|c|}$. The only features used are $0<m\le g\le M$ and

$$
             \Omega\{y:g(y)=s\}=0 \qquad\text{for every real }s.       \tag{D1}
$$

For an ordinary probability density $w$ on the sphere set

$$
 Z=\int g w\,d\Omega,\qquad Z_2=\int g^2 w\,d\Omega .
$$

Changing the log density $h$ to $h+c y_3$ changes $w=e^h/\int e^h$ to $g w/Z$. Therefore the new $g$ moment is

$$
             Z_2/Z=Z+\frac1Z\int (g-Z)^2 w\,d\Omega > Z.              \tag{D2}
$$

Strictness uses only (D1) and absolute continuity. A sequence of narrow densities can make the difference arbitrarily small. In particular strictness is **not** a gap uniform in the quantum state.

If all the normalized densities are ordinary commuting multipliers with this transformation law, (D2) immediately excludes an eigenvector of the unitary implementing the change. On an eigenvector the two $g$ expectations would be equal.

## 2. The operator statement

Let $\mathcal H$ be a Hilbert space. A normalized column consists of linear operators $B_y$ into Hilbert spaces $\mathcal L_y$ with the following properties.

* For each $v\in\mathcal H$, $B_y v$ is defined almost everywhere, measurable and $\int\|B_yv\|^2\,d\Omega=\|v\|^2$. Exceptional sets may depend on $v$. The resulting map $V:v\mapsto (B_yv)_y$ is a linear isometry into the corresponding $L^2$ space.
* For almost every $y$, $B_y$ is closable on its operator domain. In particular this is true of a positive self-adjoint density square root. No assumption of a common core is needed.

Set

$$
        Z=V^*M_g V,\qquad Z_2=V^*M_{g^2}V .                          \tag{D3}
$$

Here $M_g$ is scalar multiplication on the output. In particular $mI\le Z\le MI$. Suppose a unitary $S$ obeys just the one bounded identity

$$
                    S Z S^*=Z^{-1/2}Z_2 Z^{-1/2}.                   \tag{D4}
$$

This is the moment of the normalized column $\sqrt{g(y)}B_y Z^{-1/2}$. The order on the right is an explicit hypothesis in a noncommuting representation.

**Theorem 1.** Under (D1), (D3) and (D4) for such a column, $S$ has no eigenvector.

**Proof.** The difference is

$$
 \begin{aligned}
 D&=S Z S^*-Z=Z^{-1/2}(Z_2-Z^2)Z^{-1/2},\\
 Z_2-Z^2&=(M_g V-VZ)^*(M_g V-VZ)\ \ge 0 .
 \end{aligned}                                                       \tag{D5}
$$

Let $E$ be an eigenspace of $S$ at phase $\zeta$. For $v\in E$, $\langle v,Dv\rangle=0$, so $Dv=0$. Then $S Z v=\zeta Z v$, and $E$ reduces the bounded self-adjoint $Z$. For $v\in E$ we may apply (D5) to $Z^{1/2} v\in E$. This gives $M_g Vv=VZv$. Iterating,

$$
                 B_y Z^j v=g(y)^j B_y v,\qquad j\ge0,                \tag{D6}
$$

on a common conull set for this one vector. Iteration uses that $Z^j v\in E$, which need not hold for every vector in the kernel of $D$.

Fix $v\in E$ and let $\mu_v$ be its finite spectral measure for $Z$. By (D1), $g(y)$ is not an atom of $\mu_v$ at almost every $y$, since the atoms are countable. At such a point satisfying (D6) and closability, take

$$
       p_n(s)=\left(1-\frac{(s-g(y))^2}{(M-m)^2}\right)^n .
$$

Then $p_n(Z)v\to0$ by bounded convergence on $[m,M]$. Yet all $p_n(Z)v$ lie in the domain of $B_y$ and $B_y p_n(Z)v=B_y v$ by (D6). Closability gives $B_y v=0$. Integrate to obtain $v=0$. $\square$

**Alternative to the spectral-measure step.** Equation (D6), the column norm identity and the graph on the same conull set give

$$
             \|p(Z)v\|^2=\int |p(g(y))|^2\|B_y v\|^2\,d\Omega
$$

for every polynomial $p$. For each fixed $r\in[m,M]$ take $p_n(s)=(1-(s-r)^2/(M-m)^2)^n$. By (D1) and dominated convergence the right side tends to zero. This gives the norm convergence for **every** $r$, so one may then take $r=g(y)$ separately at each point in the graph argument. This route is convenient for formal verification.

This proof does not require a lower bound for (D5) on the unit sphere. If $B_y$ is injective almost everywhere, a shorter argument even proves $\ker D=0$. Indeed on $D v=0$, set $u=Z^{-1/2} v$. Then $B_y(Z-g(y))u=0$ almost everywhere, which would require $Zu=g(y)u$ at two different values of $g$. With general columns the kernel need not be trivial. The proof eliminates a whole invariant subspace in that kernel.

### Why the column condition matters

With $\mathcal H=L^2(S^2,d\Omega)$ and $V=I$ into scalar-valued sections, $Z=M_g$, $Z_2=Z^2$ and $S=I$ obey (D4). The probability measure of each fixed vector has an ordinary density. But $V$ cannot arise from closable point operators as above, by Theorem 1. Informal point evaluation of $L^2$ functions is not a closable operator. Even absolute continuity of **all** scalar laws, without the operator density or a genuine position realization, does not justify the noncommuting argument.

For another illustration take $\mathcal H$ to be the two-dimensional span of $1,g$ in this $L^2$ space, $V$ inclusion and $B_y$ ordinary evaluation on this finite span. These are bounded functionals. Now $(M_g V-VZ)1=0$ while $(M_g V-VZ)g\ne0$ because $g^2$ is not affine in $g$. Thus the positive right side of (D5) can have a kernel without vanishing, and (D4) cannot hold on this example because a strictly positive trace difference is impossible.

## 3. Where the area operator enters

On an eigenspace of area $A'>0$, the intended column is

$$
         B_y=(A')^{-1/2}\,\hat\varrho_S(y) ,                          \tag{D7}
$$

with domain and normalization as in (5.2)–(5.3). If these hold as operator densities on the space under consideration, the column has the required norm. The same applies on a reducing positive area band where normalized square roots are defined. Alternatively (D2) suffices in a position representation. For the actual incoming Gaussian (D2) holds directly by (A.48a). No change of total area is made.

Take $q$ to be the constant second-polarization mode in [the return test](area_returns.md), $p$ its conjugate, $h$ the coefficient of $y_3$ in the log density and $r$ its conjugate **after** the shift of Appendix A.4. Use dual normalizations so the kinetic terms are $p\dot q+r\dot h$. Other variables remain fixed. Let $T(a)$ translate $q$ in the conjugation convention $q\mapsto q+a$ and let $H(c)$ translate $h\mapsto h+c$. These are the kinetic linear pulses in $p,r$, respectively. Admissibility of the compact interior shifts, their pulses and the factorizations used below is understood. In particular translations have the group laws and commute with one another by (4.2d,e). As in (A1) of that test no continuity of these groups is required.

The need for (D4) here is concrete. The classical source for $Z$ is the normalized area moment

$$
         z(h_{\rm full})=
        \frac{\int e^{c y_3}e^{h_{\rm full}(y)}\,d\Omega}
             {\int e^{h_{\rm full}(y)}\,d\Omega}.                     \tag{D8}
$$

It ignores $q$ and all momenta. Its translate by $c$ in this dipole coefficient is exactly the ratio in (D2). Its range is $[m,M]$ in the sense of bounds. Both moment functions are smooth bounded position functions on smooth configurations. The variation of their ratios in any fixed smooth log direction is bounded by a constant times the sup norm of that direction, by differentiation of the normalized integral. On the classical chart, the flows of their time pulses preserve all positions, shift conjugate momenta by smooth functions and are complete.

A sufficient way to verify (D4) is to realize the kinetic pulses for $z$ and its single translate as the phases of $Z$ and $Z^{-1/2} Z_2 Z^{-1/2}$, with the same strength. For example it suffices to have this at **one** positive strength $\tau$ with $\tau M<\pi$, in units giving phases $e^{i\tau Z}$. The plateau identities (4.2d,e) give

$$
         S e^{i\tau Z} S^*=e^{i\tau Z^{-1/2}Z_2Z^{-1/2}},
         \qquad S=T(a)H(c).
$$

Both generators lie in $[mI,MI]$ since $mZ\le Z_2\le MZ$. Taking the principal argument gives (D4). The same conclusion follows from the position functional calculus and its usual translation covariance. This identifies only **two** bounded phase operators. Interpreting the formal translates as the represented phases is an extra requirement if the space is specified by an abstract positive functional.

## 4. Why this tilt tests clock rank

Use a single kinetic reference deformation

$$
             R=S_{I_0}\left(-\int j(t) q(t) r(t)\,dt\right),
                 \qquad \int j(t)\,dt=\lambda=c/a ,
                 \qquad a\ne0.                                     \tag{D9}
$$

All source profiles are smooth with compact time support. Classically $q,r$ stay constant, $h\mapsto h+\lambda q$ and $p\mapsto p-\lambda r$. This is complete on these real coordinates and preserves $A'$. For smooth data in (A.48) the area remains positive with fixed integral, the angular identification is unchanged, and the radiative data remain smooth. The momentum shift is inverted after reconstructing the new profiles. This is a finite shear, with no infinite uniform dilation of all oscillators.

In (4.2d) shift the two positions by

$$
        s_q(t)=a d(t),\qquad
        s_h(t)=a d(t)\int_{-\infty}^{t} j(u)\,du ,
$$

where $d$ rises from zero to one before the source and falls back afterwards. In $\Delta I_0+F^s-F$, the term $a d j r$ cancels. The early pulse is $T(a)$ and the late one is $T(-a)H(-c)$. Therefore

$$
           T(-a)H(-c)R T(a)=R,\qquad
                    R T(a) R^*=T(a)H(c)=S .                         \tag{D10}
$$

The calculation uses no nonlinear canonical reordering. It needs only the shifts of the original canonical positions. No momentum shift of a radiative mode is used. Both sides preserve total area if the admitted reference sources commute with the uniform boost as they do under its plateau shift.

**Theorem 2.** Suppose $P$ commutes with area and with $T(a)$, and (D4), (D7), (D10) hold on each proposed positive-area eigenblock. Then the positive-area part of $P$ has rank zero or infinite.

Indeed a finite nonzero positive-area part would give a common eigenvector of area and $T(a)$ in the range, since the latter commutes with area. Its image under $R$ is a nonzero eigenvector of $S$ at the same area. This contradicts Theorem 1. The vector after the shear need **not** lie in the clock window. The same proof uses (D2) instead of (D7) for commuting densities. With the hypotheses on the whole space, reduction by area is unnecessary.

For $P=P_D$, (A.44)–(A.45) imply the exact invariance under the $q$ translation of the symbols in the two squares of (4.16). The first component is unchanged, and only an additive constant changes in $z^2$. The $h$ and angular factors do not move. On the natural momentum-fiber construction $T(a)$ commutes with the bounded clock resolvents and the spectral windows. To infer the same symmetry on a general $H_\omega$ one must identify the domains and represented operations, for example through invariant kinetic sources that generate the actual bounded resolvents. No assumption of covariance of the **clock under the tilt or shear** is needed.

**A variant using just one corner oscillator.** If $P$ instead commutes with a phase $Y(b)$ of $h$, $b\ne0$, a quarter rotation of this canonical pair suffices. Use $F=-\frac12\int j(t)(h^2+r^2)\,dt$ in dimensionless canonical units, $\int j=\pi/2$. Write $\theta(t)=\int_{-\infty}^t j$, let $s_h=-b d\sin\theta$, $s_r=-b d\cos\theta$ and shift both variables. For the kinetic change integrate $s_r\dot h$ by parts. The linear coefficients in $h,r$ are $-\dot s_r-j s_h,\dot s_h-j s_r$, respectively, so the early pulse is $Y(b)$ and the late pulse is $H(b)$. The scalar contribution is zero since its time integral is

$$
 \frac12\int(s_r\dot s_h-s_h\dot s_r-j(s_h^2+s_r^2))\,dt=0.
$$

Thus the rotation sends $Y(b)$ to $H(-b)$ by conjugation. Use $c=-b$ in (D8) and (D4) for $S=H(c)$. The no-eigenvector conclusion follows again. The clock symbols omit $r$ in the canonical chart. Here one needs the corresponding quantum phase symmetry, and admissibility of the rotation, in place of (D9) and $T(a)$ symmetry.

## 5. Scope of the implication

This route has no small-strength regularity test and no need to identify $K_A$ with the whole area eigenspace. The real cost is the **area measurement on that larger space**, its covariance in one direction, and the shear or rotation. The bounded phase formulas of (C.7) concern $K_A$. The shear and rotation are unbounded quadratic generators outside that sufficient bounded class. The abstract relations (4.2) apply once the deformations in question are admitted. Positivity and the norm identity of (5.3) alone do not prove (D4). Finally, proving the rank alternative in Theorem 2 would not decide the inequality of (5.48c) without a survival or an extinction proof.

## 6. All spectral measures of the translation are absolutely continuous

Theorem 1 has a stronger conclusion. For each $x$ and $S$ as there, the spectral measure of $S$ in $x$ is absolutely continuous with respect to normalized circle length. Indeed for every $x$,

$$
    \sum_{n\in\mathbb Z}\|D^{1/2} S^n x\|^2
             \le (M-m)\|x\|^2 .                                    \tag{D11}
$$

For a finite consecutive interval the sum telescopes, since the first term of $D$ conjugates $Z$ by $S$. The bound follows from $mI\le Z\le MI$.

For $u=D^{1/2}v$ this implies that the sequence $\langle u,S^n u\rangle$ is square summable. By Fourier Plancherel and uniqueness of Fourier coefficients of finite measures, the spectral law of $u$ has an $L^2$ density. Let $E$ now be the singular spectral subspace of $S$. Explicitly this is the space of vectors supported on some Borel null set for normalized circle length. The set may depend on the vector. This space is closed by countable unions and reduces $S$. Its orthogonal complement consists of the absolutely continuous vectors by spectral projection onto any given null set. It follows that $D$ vanishes on $E$.

On $E$ we have $S Z x=Z S x$ since $D Sx=0$. This intertwining extends to spectral projections, by polynomial approximation in $S,S^*$ and uniqueness of finite spectral measures. In particular if $x$ is supported on a null set then so is $Zx$, on the same set. Thus $E$ reduces $Z$. Equation (D6) and the same closability proof now apply to any $v\in E$, giving $E=0$.

Consequently $S^n\to0$ weakly as $|n|\to\infty$ by Fourier decay of $L^1$ densities, and so does $T(a)^n$ if (D10) holds. For each vector $x$ and compact operator $K$, $\|K T(a)^n x\|\to0$. Even without exact clock symmetry, a positive upper limit for $\|P_D T(a)^n x\|$ therefore rules out finite rank.

### A raw area test with no normalization order issue

In a noncommuting realization of (5.2a), write $G_f=\int f(y)e^{\hat f_S(y)}d\Omega$. Even for bounded strictly positive invertible operators, conjugation $S G_f S^*=G_{gf}$ gives

$$
  S Z S^*=G_g^{-1/2}G_{g^2}G_g^{-1/2},\qquad Z=G_1^{-1/2}G_gG_1^{-1/2}.
$$

Here $Z_2=G_1^{-1/2}G_{g^2}G_1^{-1/2}$. In general the displayed right side is conjugate to the right side of (D4) by the polar unitary of $G_g^{-1/2}G_1^{1/2}$, not necessarily by the identity. To see this, the latter product $C$ has $C^*C=Z^{-1}$, and the displayed right side is $C Z_2 C^*$. Raw covariance should not be substituted for (D4).

It does give a different, short proof. Choose a patch $U$ where $g\ge d>1$. Suppose

$$
           B=G_{1_U}\ge0,\qquad \ker B=0,\qquad
                     S B S^*\ge dB                                 \tag{D12}
$$

in form order, for a genuine self-adjoint $B$. A dense domain for the raw integral form and translation covariance there give this test if the point exponentials are injective. In detail, a raw form built by integration of squared norms of closed point square roots is closed by the graph argument with an almost-everywhere convergent subsequence. A patch integral then has a domain containing that of the full integral and has trivial kernel by injectivity on a patch of positive area. Form order in (D12) follows from raw covariance on that patch with the corresponding domains.

With $Z=I-(I+B)^{-1}$ the resolvent order gives

$$
          S Z S^*-Z\ge (I+B)^{-1}-(I+dB)^{-1}.
$$

The right side has strictly positive expectation on every nonzero vector by spectral calculus. Equation (D11) holds with $M-m=1$ and the kernel of the difference is trivial. Thus all spectral measures are absolutely continuous also by this route. A single positive injective point exponential transforming by a constant factor larger than one works the same way. These statements require the raw measurement and one inequality. They avoid both division of noncommuting operators and an unbounded-domain assertion about the proposed eigenvector.

## 7. A quantitative bound on repeated overlap with a clock window

For this section assume the commuting representation of (D2), with $w$ an actual probability density almost surely in the spectral variables. Use the area eigenvalue $A'>0$, set

$$
 b=\frac{\hat a}{\sqrt{4\pi A'}}=\frac1{\sqrt{4\pi}}\int\sqrt w\,d\Omega,\qquad
  d_0=(1-\epsilon)\sqrt{A'/(4\pi)},\qquad
        \kappa_c=\frac{|c|^2e^{-3|c|}}{\pi^2}.
$$

The first equality uses the operator $\hat a$ of (5.4), distinct from the translation parameter $a$. Then $0<b\le1$. The following lower bound holds as a multiplication inequality,

$$
                         D\ge\kappa_c\,b^4.                         \tag{D13}
$$

Indeed in the uniform probability measure $\nu=d\Omega/(4\pi)$ the law of $g$ has density $1/(2|c|s)$ on $[m,M]$, bounded by $L=1/(2|c|m)$. At each configuration write $v=Z_2-Z^2>0$. Cauchy–Schwarz gives for $t>0$

$$
 b^2=\left(\int\sqrt{4\pi w}\,d\nu\right)^2
 \le(v+t^2)\int\frac{d\nu}{(g-Z)^2+t^2}
 \le(v+t^2)\frac{\pi L}t .
$$

Take $t=\sqrt v$ and use $D=v/Z\ge v/M$. This proves (D13).

Let $P$ be the actual projection through $\ell>0$, extended by zero off the closure of the form domain. The lower bound from (5.3)–(5.5) or (C.12) gives

$$
       d_0\|b^{-1/2}u\|^2\le q[u]\le\ell\|u\|^2
                    \qquad (u\in P\mathcal H).
$$

Thus $\|Px\|\le\sqrt{\ell/d_0}\|b^{1/2}x\|$ by duality. For any unit vector $x$, Jensen gives $\langle b\rangle_x^4\le\langle b^4\rangle_x$. Combining this estimate with (D11) and (D13), we find

$$
       \boxed{\displaystyle
       \sum_{n\in\mathbb Z}\|P S^n x\|^8
                 \le (\ell/d_0)^4(M-m)/\kappa_c .}                   \tag{D14}
$$

When $P$ commutes with $b$, on its range $b\ge d_0/\ell$ in spectral order. In that case the same right side bounds $\sum_n\|P S^n x\|^2$ by (D13). No commutation of the clock with $S$ is used.

**A direct test without a global shear identity.** If for some unitary $R$ the equality $S^n R x=R T(a)^n x$ holds on $P\mathcal H$ for positive integers $n$, the left side of (D14) on $Rx$ includes all the terms $\|P R T(a)^n x\|^8$. A nonzero finite-rank $P$ reducing $T(a)$ would have to satisfy $P R P=0$. Apply the bound to each eigenvector of the restriction, for which these terms are constant. In particular if $P R P$ is nonzero then $P$ is infinite-rank. This last test asks for less than (D10), and additionally uses the overlap after shearing.

**Scale of the estimate.** The powers in (D14) are sufficient. This note makes no optimality claim. The reason for the dependence on $\ell$ is that a narrowly concentrated area distribution gives a poor strictness margin in (D2), and (5.5) itself limits this concentration on the accepted state.
