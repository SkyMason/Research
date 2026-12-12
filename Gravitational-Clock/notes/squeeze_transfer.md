# Two ordinary angular cutoffs and a bounded test for survival

This note combines the exact finite squeeze in [the scalar analysis](scalar.md), §7, with the [dipole correlation argument](dipole_criterion.md) and [critical corner regularity](corner_regular.md), §§5–7. The reference is [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), in particular (4.14)–(4.16), (5.5)–(5.7) and (A.44)–(A.48). The tests below use **only scalar vacuum data at finite ordinary cosine and harmonic cutoffs**. They require no rate of convergence to a previously specified terminal operator. They do require a comparison across resolutions. No such estimate for the full ordered nonlinear reconstruction is assumed to have been proved in v4.

## 1. Exact choices of modes and hypotheses

Keep area $A$, $G_N$, $\hbar$ and $0<\epsilon<1$ fixed. Write $r_0=A/(4\pi)$ and $x=\log(\rho_y^2/r_0)$ for the log of the relative local area density in a fixed direction. Use the original zero and positive radial cosines of degrees $0,\ldots,N$ and spherical harmonics of degrees $0,\ldots,L$. Put $k=L+1$. The normalized angular evaluation vector has components $\sqrt{4\pi}\,Y_{\ell m}(y)/k$. At the chosen angle the active subsystem consists of $d=2(N+1)$ pairs, one per polarization and radial mode, with this angular direction. Assume a positive self-adjoint terminal focus $X_{N,k}(x)$ on the active space, acting as identity on spectators in the tensor-factor convention. Its dependence on $y$ and the corner is only through $x$, after the angular rotation. The centered active Gaussian $\Omega_N$ is the same at every $k$ by the equal angular widths. We use the finite terminal covariance

$$
 X_{N,k'}(x+2\log t)=U_t^*X_{N,k}(x)U_t,\qquad
 (U_tf)(q)=t^{-d/2}f(q/t),\qquad t=k'/k .
 \tag{1}
$$

Only the two angular cutoffs below need to satisfy (1). In (A.44)–(A.45b) the initial values and normal data depend on $kq$ and $kp/\rho_y^2$, apart from fixed factors. The new values at $k',t^2\rho_y^2$ are the old ones at $(tq,p/t)$. This is the exact Weyl substitution by a change of variables. For (1) we require the domains, products and closure defining the focus to preserve that covariance. It suffices that (1) hold for bounded spectral functions, with equality for almost every $x$. No infinite-dimensional squeeze is used.

For each integer $j\ge1$ set

$$
 N_j=4^j-1,\quad k_j=4^j,\quad k'_j=4^j+2^j,\qquad
 h_j=2\log(1+2^{-j}).
 \tag{2}
$$

Thus one path has $L=N$ exactly, and the other has $L=N+\sqrt{N+1}$. Let $\pi_j(x)$ and $\widetilde\pi_j(x)$ be the active-vacuum probability laws of $X_{N_j,k_j}(x)$ and $X_{N_j,k'_j}(x)$. All spectral laws are assumed measurable. For a bounded metric $\delta$ on the possible readings put

$$
 \begin{aligned}
 D_\delta^2(\pi,\nu)&=\iint\delta(s,t)^2\,d\pi(s)d\nu(t),\\
 A_j^\delta(I)&=\int_I\Big[
    D_\delta^2(\pi_j(x),\pi_{j+1}(x))+
    D_\delta^2(\pi_j(x),\widetilde\pi_j(x))\Big]dx .
 \end{aligned}
 \tag{3}
$$

The two readings in $D_\delta^2$ are **independent**. This is important even when their laws are identical. Concentration of each law and agreement between laws are both tested. Neither joint spectral calculus for distinct cutoffs nor a common domain for their unbounded operators is needed.

The spectral conclusions below describe the terminal limits on these two paths. To infer a result about (5.48c), require that the finite terminal limits on the indicated density band give the physical terminal focusing field, that earlier operators decompose over corners and are bounded above by the terminal field in form order, and that the corners have the centered positive-width Gaussian and $H^4$ control of [the corner regularity note](corner_regular.md), (R1)–(R2). For a result restricted to an open density band we need the terminal identification and bounds only there. Equation (C.14) alone does not identify a limit in mode count.

## 2. A phase criterion at the little-o rate

Take $\delta(s,t)=\min(1,|s-t|)$ and write $A_j=A_j^\delta$. This is equivalent up to explicit constants to a comparison using just the characteristic functions of the spectral laws. Indeed if $\phi_\pi(u)=\int e^{ius}d\pi(s)$, then

$$
 (1-\sin1)\,D_\delta^2(\pi,\nu)
 \le 1-\frac12\int_{-1}^1\operatorname{Re}
             \big(\overline{\phi_\pi(u)}\,\phi_\nu(u)\big)\,du
 \le 2D_\delta^2(\pi,\nu).
 \tag{4}
$$

For the pairwise difference $v=s-t$ the middle integrand after averaging over $u$ is $1-\sin(v)/v$. For $|v|\le1$ use $1-\cos(uv)\ge v^2(1-\cos u)$ by monotonicity of $\sin z/z$ on $[0,1]$. For $|v|\ge1$ use $\sin v/v\le\sin1$ by monotonicity up to $\pi$ and the bound $1/\pi$ beyond. The upper bound is immediate. Thus the following little-o hypothesis can be checked with a positive integral of bounded phase comparisons only.

**Theorem 1.** Let $I$ be a bounded interval of positive length. If

$$
 A_j(I)=o(2^{-j})=o\big((N_j+1)^{-1/2}\big),
 \tag{5}
$$

then on $I$ the two sequences of terminal resolvents converge on the active vacuum in local mean square to the same scalar function $(1+\lambda(x))^{-1}$, with $\lambda\ge0$ finite almost everywhere. They converge strongly to this multiplier on the corresponding corner and radiation space. For every $q>0$,

$$
 e^{q\lambda}\in L^1_{\rm loc}(\operatorname{int} I).
 \tag{6}
$$

In particular an **unsummed** little-o estimate at order $(N+1)^{-1/4}$ for the square root of (3) suffices. If $0$ is interior to $I$, the stated physical identification and cumulative order imply an infinite-rank incoming window at some fixed finite threshold. If (5) holds on every compact interval, the finite-cost domain of the clock is also dense under the global identification and order.

There is an explicit positive threshold for a fixed $q$. With

$$
 B=(1-2^{-1/2})^{-1},\qquad C=\sqrt e\,B(2B+1),
 \tag{7}
$$

the conclusion (6) at this $q$ and the convergence assertions hold if

$$
 \limsup_j 2^j A_j(I)<\frac{e^{-2q}}{4C^2}.
 \tag{8}
$$

Consequently, if the physical hypotheses hold and **every** finite incoming window vanishes, the limsup must be at least $e^{-2}/(4C^2)$ on each such interval about zero. This is a necessary quantitative discrepancy in the finite measurements on the specified paths. The numerical constant is sufficient and no optimality is claimed.

### Convergence and concentration

We give the argument for a bounded complete separable metric space, including the metric just chosen. Write $e_j=(A_j^\delta(I))^{1/2}$. Suppose first $\sum_j e_j<\infty$. On the product of $I$ and independent uniform variables sample $S_j$ with law $\pi_j(x)$, independently at fixed $x$. One can use quantiles for the laws on the half-line. Then

$$
 \|\delta(S_j,S_{j+1})\|_{L^2(dx\,d\mathbb P)}\le e_j.
$$

The triangle inequality and summability give convergence almost everywhere in the complete metric, with $L^2$ distance at most $\sum_{i\ge j}e_i$ from $S_j$ to the limit. That limit is a function $\lambda(x)$ alone. Indeed use an independent copy at fixed $x$. The distance between the two copies at index $j$ has $L^2$ norm at most $2e_j$ by comparison with an independent sample of law $\pi_{j+1}(x)$. The limiting copies therefore agree almost surely at almost every $x$, and their common conditional law is a point mass. The center is measurable, for example by taking the conditional mean of its bounded injective coordinate $s\mapsto(1+s)^{-1}$ and inverting. This also works if the chosen metric compactifies the half-line by one point.

In particular, with $\mathfrak d_a$ denoting the probability mass at $a$,

$$
 \begin{aligned}
 \|D_\delta(\pi_j,\mathfrak d_\lambda)\|_{L^2(I)}
       &\le \sum_{i\ge j}e_i,\\
 \|D_\delta(\widetilde\pi_j,\mathfrak d_\lambda)\|_{L^2(I)}
       &\le e_j+\sum_{i\ge j}e_i.
 \end{aligned}
 \tag{9}
$$

The second bound uses the other term of (3) and an independent sample from the second law. For the present metric the only possible limits are finite. The resolvent multiplier $(1+s)^{-1}$ is Lipschitz with constant one in this metric. By the spectral theorem (9) bounds the $L^2(dx)$ norm of the difference from the scalar resolvent applied to the active vacuum.

To obtain strong convergence in the full space, use absolute continuity of the corner law of $x$ from (R4) and boundedness of the discrepancies. This passes convergence in $L^2(I,dx)$ to vectors with bounded corner factors supported on the chosen event. On any fixed finite occupation vector the norm outside the active vacuum is $O(k^{-1})$, uniformly in the retained radial labels and angle. Indeed the probability of nonvacuum is at most the expected active particle count, and each fixed harmonic contributes squared overlap $4\pi |Y_{\ell m}(y)|^2/k^2$. On the active vacuum the estimate already proved applies, with the spectator factor unchanged. Density and the uniform operator bound finish the proof. The same estimates on larger compact intervals give consistent limits by uniqueness.

### The integer shifts transfer the error to the limit

The overlap of the two active Gaussians in (1) is

$$
 a_j=\langle\Omega_{N_j},U_{1+2^{-j}}\Omega_{N_j}\rangle
      =\left(\operatorname{sech}(\log(1+2^{-j}))\right)^{4^j}
      \ge e^{-1/2}.
 \tag{10}
$$

The one-dimensional integral is $(2t/(1+t^2))^{1/2}$ regardless of the width. Use $\log\cosh z\le z^2/2$ and $\log(1+2^{-j})\le2^{-j}$. By (1) the two laws $\pi_j(x)$ and $\widetilde\pi_j(x+h_j)$ are those of the **same** operator in the two vectors of overlap $a_j$.

For any metric used here, any target values $a,b$ and such a pair of laws $\pi,\nu$ one has

$$
 a_j\,\delta(a,b)\le D_\delta(\pi,\mathfrak d_a)
                        +D_\delta(\nu,\mathfrak d_b).
 \tag{11}
$$

For $a\ne b$, represent the constant $\delta(a,b)$ as
$w(s)\delta(a,s)+w(s)\delta(s,b)$ with
$w(s)=\delta(a,b)/(\delta(a,s)+\delta(s,b))\le1$. Take its spectral matrix element between the two vectors. In the first term move the distance multiplier onto the first vector, and in the second onto the second. Cauchy–Schwarz gives (11). The equal-target case is immediate.

Write $I_t=\{x\in I:x+t\in I\}$ and
$M(t)=\|\delta(\lambda(\cdot),\lambda(\cdot+t))\|_{L^2(I_t)}$.
By (9)–(11),

$$
 M(h_j)\le\sqrt e\,\Big(e_j+2\sum_{i\ge j}e_i\Big).
 \tag{12}
$$

For the present metric, translations are continuous at zero in this distance. This follows by truncating $\lambda$ at a large finite value, using ordinary local $L^2$ translation continuity, and bounding the discarded portion by its small measure. The triangle inequality on subintervals gives $M(t+s)\le M(t)+M(s)$ for $t,s\ge0$.

There is no rounding hypothesis on a continuously varied angular resolution. The exact shifts satisfy

$$
 2^{-j}\le h_j\le2^{1-j},\qquad h_{j-1}\le2h_j .
$$

The last bound uses $1+2z\le(1+z)^2$. Every $t\in[h_j,h_{j-1})$ is a sum of distinct $h_i$ for $i\ge j$ by greedily subtracting $h_i$ when possible. The remainder after step $i$ is less than $h_i$, proving convergence. Thus

$$
 M(t)\le \sum_{i\ge j}M(h_i)\qquad (h_j\le t<h_{j-1}).
 \tag{13}
$$

If $e_j\le c\,2^{-j/2}$ for all sufficiently large $j$, (12)–(13) give $M(t)\le Cc\sqrt t$ for all sufficiently small positive $t$, with (7). This establishes $M(t)=o(\sqrt t)$ under (5).

### Local exponential bounds

For any sufficiently short subinterval $J\subset I$ of length $l$ one obtains

$$
 \int_{J^2}\delta(\lambda(x),\lambda(y))^2\,dx\,dy
 \le 2\int_0^l M(t)^2dt\le C^2 c^2 l^2.
 \tag{14}
$$

Choose $c^2$ strictly between the limsup in (8) and its right side. Then take
$C^2c^2<\eta<e^{-2q}/4$.
To ensure the overlap used below one can also impose $\eta<1/4$. On each such $J$ some finite center $b_J$ has
$|\{x\in J:|\lambda(x)-b_J|>1\}|\le\eta|J|$ by (14).

For completeness, stop at the first dyadic subintervals where this bad set occupies more than $1/4$ of a subinterval, as in [the dipole test](dipole_criterion.md), (D5). Their total length is at most $4\eta|J|$ and they cover the bad set up to null sets. On each stopped interval the previous bad proportion is at most $1/2$ by its parent. Hence its own good portion intersects the previous good portion, and the two centers differ by at most two. Repeat inside the stopped intervals with their own centers. The set continuing through generation $n$ has length at most $(4\eta)^n|J|$, while values leaving there have distance at most $2n+1$ from the original center. Therefore

$$
 \int_J e^{q|\lambda-b_J|}dx
      \le |J|e^q\sum_{n\ge0}(4\eta e^{2q})^n<\infty .
$$

This proves (6). For $q=1$ near zero the angular clock conclusion follows by (R3)–(R5). Explicitly, on a positive-probability uniform corner band about $h=0$ the $x_y$ lie in a compact subinterval and their restricted laws have uniformly bounded densities. The terminal scalar bounds all earlier spectra fiberwise, so the scalar upper bound on (5.5) is integrable on the band. On a smaller positive-probability event it is bounded by some $\ell_0$. Its tensor product with the whole radiation space supplies an infinite-dimensional subspace with cost at most $\ell_0$ times the squared norm. Every projection through $\ell>\ell_0$ must have infinite rank by spectral order, including the convention of extending by zero off the closure of the form domain. Exhausting all bounded corner bands gives density under the global hypotheses. This completes Theorem 1.

### Two positive scalar expectations suffice

One can avoid the family of phases by using a relative error. For each probability law $\pi$ write $m_l(\pi)=\int e^{-ls}\,d\pi(s)$ for $l=1,2$. At finite cutoff these are the vacuum expectations of the two positive contractions $e^{-X}$ and $e^{-2X}$. For a pair of laws set $\rho=(\pi+\nu)/2$ and

$$
 R(\pi,\nu)=1-\frac{m_1(\rho)^2}{m_2(\rho)}
          =\min_{c>0}\int |1-c e^{-s}|^2d\rho(s).
$$

The denominator is strictly positive at each finite cutoff. This number is in $[0,1]$ even if both heat expectations are extremely small. There is a one-sided comparison

$$
 D_\delta^2(\pi,\nu)\le \frac{4R(\pi,\nu)}{(1-e^{-1})^2}.
$$

Indeed for $p\ge q>0$ the minimum of $|1-cp|+|1-cq|$ over $c>0$ is $1-q/p$. With $p,q$ the ordered values of $e^{-s},e^{-t}$ this is $1-e^{-|s-t|}\ge(1-e^{-1})\delta(s,t)$. Square, use $(u+v)^2\le2(u^2+v^2)$, integrate and minimize. Consequently all conclusions of Theorem 1 follow if

$$
 \int_I\big[R(\pi_j(x),\pi_{j+1}(x))+
                 R(\pi_j(x),\widetilde\pi_j(x))\big]\,dx=o(2^{-j}).
$$

This test uses just two bounded real spectral functions for each finite focus and has no separate nonescape premise. A comparison of absolute heat expectation differences by themselves would not give this relative error.

## 3. A single decaying function and a terminal dichotomy

The family of phases can be replaced by the single filter from [the critical corner argument](corner_regular.md), (R18), at the cost of a summability requirement. Define

$$
 \Gamma(s)=\frac{e^{is}}{\sqrt{1+s}},\quad \Gamma(\infty)=0,\qquad
 \delta_\Gamma(s,t)=|\Gamma(s)-\Gamma(t)|.
$$

This metric makes $[0,\infty]$ a compact space. The image is the closed spiral and the modulus determines $s$. Put $A_j^\Gamma=A_j^{\delta_\Gamma}$. Exactly two scalar expectations per law suffice to compute it. With $u_\pi=\int\Gamma\,d\pi$ and $r_\pi=\int (1+s)^{-1}d\pi$ one has

$$
 D_{\delta_\Gamma}^2(\pi,\nu)
      =r_\pi+r_\nu-2\operatorname{Re}(\overline{u_\pi}u_\nu).
 \tag{15}
$$

**Theorem 2.** Suppose on every bounded interval $I$,

$$
                   \sum_{j\ge1}2^j A_j^\Gamma(I)<\infty .
 \tag{16}
$$

Then exactly one of the following holds on the two paths (2).

* The terminal resolvents tend strongly to zero.
* They converge strongly to the same positive scalar multiplier $(1+\lambda(x))^{-1}$ with $\lambda$ finite almost everywhere and satisfying (6) for every $q>0$ on the whole line.

The second case holds exactly when there exists one bounded interval $I_0$ such that

$$
       \limsup_j\int_{I_0} r_{\pi_j(x)}\,dx>0 .
 \tag{17}
$$

Under the physical hypotheses of §1 the second case gives survival and density as in Theorem 1. The first case precludes a genuine terminal self-adjoint resolvent on the full space. It does not itself prove escape for the clock, which integrates over earlier endpoints.

**Proof.** Equations (9)–(13) apply to $\delta_\Gamma$. Indeed $\sum e_j<\infty$ by (16) and Cauchy–Schwarz, the compactified limit may take the value $\infty$, and $|(1+s)^{-1}-(1+t)^{-1}|\le2\delta_\Gamma(s,t)$. Translation continuity follows from ordinary $L^2$ continuity for the bounded complex function $f=\Gamma(\lambda)$. Thus the terminal resolvents converge strongly to the multiplier $|f|^2$ as in §2, using compact exhaustion for the full space.

We also have $f\in H^{1/2}_{\rm loc}(\mathbb R)$. To see this, for a nonnegative sequence $(b_i)$ consider the tail transform $(\mathcal T b)_j=\sum_{i\ge j}b_i$. Then

$$
 \left(\sum_j2^j|(\mathcal T b)_j|^2\right)^{1/2}
   \le B\left(\sum_j2^j |b_j|^2\right)^{1/2},
$$

by the triangle inequality in $\ell^2$ applied to the shifts of $2^{j/2}b_j$ with weights $2^{-l/2}$, $l\ge0$. Bounds (12)–(13) therefore imply

$$
 \sum_{j\ge2}2^j\sup_{h_j\le t<h_{j-1}} M(t)^2
       \le C^2\sum_{j\ge1}2^j A_j^\Gamma(I)<\infty .
$$

Consequently $\int_0^{h_1} M(t)^2 dt/t^2<\infty$ by $h_j\ge2^{-j}$. This is the small-scale difference quotient estimate for $H^{1/2}$ on $I$.

If (17) fails for every interval then $f=0$ almost everywhere. Otherwise $\lambda$ is finite on a subset of positive measure and is bounded on a further subset $E$ of positive measure within $I_0$. The proof of (R18) extends to this situation, including the possible value $\lambda=\infty$ away from $E$. Here are the details of this extension.

Choose any bounded open interval $J$ containing $\overline I_0$ and any desired compact set. Use a smooth cutoff on $f$ equal to one on a neighborhood of $\overline J$. For the one-forms and primitives of (R18), extend $L_m(\infty)$ by its constant tail value. The smooth extension $F_m$ from (R12) is constant near the origin with $F_m(0)=L_m(\infty)$, and both $dF_m$ and $\alpha_m$ vanish there. Thus the boundary identity (R13) holds on $J$ even where $f=0$. Its first integral converges in $H^{-1/2}$ by domination of the pulled-back one-forms by the square-integrable Poisson gradient. Its second integral gives measures of total variation $o(m)$ since $m^{-1}d\alpha_m$ is bounded and tends to zero pointwise, including at zero. Taking primitives as in (R11)–(R13) gives

$$
 L_m(\lambda)=h_m+b_m\quad\text{on }J,\qquad
 h_m\text{ convergent in }H^{1/2}(\mathbb R),\quad
 \|b_m\|_{L^\infty(J)}=o(m).
$$

The integration constants are included in $b_m$. They have size $o(m)$ by averaging over the same set $E$ at each $m$, where $L_m(\lambda)$ is uniformly bounded. As $L_m(s)\ge m-2$ for $s\ge m^2$, also at $\infty$, the set $\{\lambda\ge m^2\}\cap J$ is contained up to null sets in $\{|h_m|\ge m/2\}\cap J$ for all large $m$. The uniform endpoint estimate of (R18) bounds the latter measure by $C_{p,J}e^{-p m^2/4}$ for every $p>0$. This estimate follows by splitting the convergent $H^{1/2}$ sequence uniformly into a bounded low-frequency part and a tail of arbitrarily small $H^{1/2}$ norm, and applying the Fourier tail calculation of §4 of that note. It follows that $\lambda<\infty$ almost everywhere on $J$ and that (6) holds there for every $q>0$, by summing on $m^2\le\lambda<(m+1)^2$ with $p>4q$. Exhaust the line by such $J$. This proves the dichotomy and (17). $\square$

One may instead impose (16) only on a bounded interval $I$ about zero, together with (17) on a subinterval compactly inside $I$. The proof gives (6) throughout its interior, which suffices for survival under the corresponding local identification and cumulative order.

## 4. Why the two rates differ

The logarithmic profile used in (R14) yields a sharpness check respecting the **exact finite covariance** (1). It tests the inference from finite data. It does not solve (A.44). With $M=N+1$ and active first-polarization position widths $\Delta q_{1,n}$, take the commuting model

$$
 V_N=\frac1M\sum_{n=0}^N\frac{q_{1,n}^2}{(\Delta q_{1,n})^2},
 \qquad
 X_{N,k}(x)=\Lambda(x+\log V_N),\qquad
 \Lambda(x)=\log^+\frac1{|x|}\quad (x\ne0),\quad \Lambda(0)=0.
 \tag{18}
$$

Set arbitrary values on the null set $V_N=0$. Since $U_t^* V_N U_t=t^2V_N$, (1) holds at every pair of integers. In the vacuum $MV_N$ has a chi-squared law with $M$ degrees of freedom. For $M>2$,

$$
 \mathbb E|\log V_N|^2\le \mathbb E(V_N+V_N^{-1}-2)=\frac{2}{M-2},
 \tag{19}
$$

using $z+z^{-1}-2\ge(\log z)^2$ and the elementary gamma integral for the inverse moment. Hence the terminal limits are the nonzero multiplier $(1+\Lambda(x))^{-1}$ almost everywhere, by concentration and the fixed-label argument of §2. For the earlier operators multiply the model terminal operator by the smooth nondecreasing $g(v)$ of (R14), equal to one on a final interval. Every finite incoming window in the resulting limiting clock vanishes by §6 of [the corner regularity note](corner_regular.md). Indeed the continuous nonconstant density crosses the spherical mean, and on a strip of arcs through that level the Lipschitz change of variables dominates Lebesgue measure from below on an interval through zero. There the exponential is nonintegrable.

Nevertheless on every bounded $I$ this model has

$$
 A_j(I)=O(2^{-j}),\qquad
 A_j^\Gamma(I)=O(2^{-j}/j).
 \tag{20}
$$

To prove this, for $0<h<1/16$ bound the integral over the line of $\delta(\Lambda(x+h),\Lambda(x))^2$ by $C h$. On $|x|\le2h$ use the unit bound. Outside use $|\Lambda(x+h)-\Lambda(x)|\le2h/|x|$ by the derivative estimate. For $\delta_\Gamma$ the integral is at most $C h/\log(1/h)$. On $|x|\le2h$ the two complex values have modulus at most $C/\sqrt{\log(1/h)}$ almost everywhere. On $2h<|x|\le\sqrt h$ the difference is at most $Ch/(|x|\sqrt{\log(1/h)})$ by differentiating the composite on the segment. Beyond $\sqrt h$ the bound $Ch/|x|$ contributes $O(h^{3/2})$. For larger shifts both integrals are bounded by an absolute constant by the compact support of $\Lambda$.

In (3) the two arguments are translates by independent log variables from (19). Write $H$ for the absolute difference of those translates, so $\mathbb EH^2=O(4^{-j})$. The first integral bound gives $O(2^{-j})$ by Cauchy–Schwarz. For the second bound use $H\le2^{-j/2}$ to gain the additional $1/j$. On its complement use $C\mathbb E[H\,1_{\{H>2^{-j/2}\}}]\le C2^{j/2}\mathbb EH^2=O(2^{-3j/2})$. This proves (20).

The same model gives an integrated relative heat error $O(2^{-j})$ for both comparisons. Indeed $e^{-\Lambda(x)}=\min(1,|x|)$ almost everywhere. In the minimum defining $R$, take $c=1/\min(1,|x|)$ for $x\ne0$. By the Lipschitz bound on the clipped absolute value and (19), each $R$ is at most $\min(1,C4^{-j}/\min(1,|x|)^2)$. This integrates to $O_I(2^{-j})$ by splitting at $|x|=2^{-j}$. Thus a big-O in place of the little-o is insufficient for this two-expectation criterion too.

Thus replacing the phase little-o in (5) by an arbitrary big-O would be invalid. Replacing (16) by the unsummed $A_j^\Gamma=o(2^{-j})$ would likewise be invalid, even with (17) and a genuine terminal multiplier. The comparison tests apply to the actual nonlinear finite spectra if those spectra satisfy the listed estimates. Establishing or refuting the estimates for the ordered nonconstant cosine fields remains an independent question.

## 5. Finite matrix upper tests using the two velocity graphs

There is also a variational calculation of the little-o criterion (5). It uses no matrix elements of an exponential and no product domain for trial vectors. At any one of the cutoffs suppose $X=A^*A$ for a closed densely defined column $A:\mathcal H\to\mathcal G$, where $\mathcal H$ is the active space. Here $A$ denotes the operator only within this section. For (4.16) the intended column is

$$
 (A\psi)(v)=\frac{\sqrt v}{2}
   \begin{pmatrix}
    D_v\psi\\
    E_v W_v\psi
   \end{pmatrix},
\quad
 D_v=\partial_v\widehat z^1,\quad W_v=\partial_v\widehat z^2,\quad
 E_v=e^{\widehat z^1(v)},\qquad \epsilon<v<1 .
$$

Take a specified closed realization with the stated square. For its normalized vacuum $\Omega$ and law $\pi$ of $X$, define, at a trial scalar $c\ge0$,

$$
 Q_\pi(c)=
 \inf_{\psi\in D(A),\,z\in D(A^*)}
       \left(\|\psi-\Omega\|^2+
          (1+c)\|A\psi-z\|^2+\|A^*z-c\psi\|^2\right).
 \tag{21}
$$

**Proposition 3.** For the metric $\delta(s,t)=\min(1,|s-t|)$ one has

$$
 \begin{aligned}
 Q_\pi(c)
    &=\int\frac{(s-c)^2}{1+s/(1+c)+(s-c)^2}\,d\pi(s),\\
 \frac18 D_\delta^2(\pi,\nu)
    &\le \inf_{c\ge0}\big(Q_\pi(c)+Q_\nu(c)\big)
      \le 5 D_\delta^2(\pi,\nu).
 \end{aligned}
 \tag{22}
$$

In particular one can replace each independent-law comparison in (3) by the corresponding pair minimum in checking (5). The two trials for a pair have the same scalar $c$ and can use different Hilbert spaces.

**Proof.** Use the polar decomposition $A=U\sqrt X$. The component of $z$ perpendicular to the closed range span of $A$ is optimally zero. Write $z=Uh$ with $h\in D(\sqrt X)$ orthogonal to $\ker X$. In the spectral representation set $\alpha=1+c$. At spectral value $s$, minimize

$$
 \alpha|\sqrt s\,\psi-h|^2+|\sqrt s\, h-c\psi|^2 .
$$

The minimizer is $h=(\alpha+c)\sqrt s\,\psi/(s+\alpha)$ and the minimum equals $(s-c)^2|\psi|^2/(1+s/\alpha)$. The remaining minimum after adding $|\psi-\Omega|^2$ is the first formula in (22). These calculations hold with norms in a multiplicity fiber. The optimal $\psi$ is the vacuum multiplied by
$(1+(s-c)^2/(1+s/\alpha))^{-1}$. Both it and the optimal $h$ belong to $D(\sqrt X)$ by the boundedness of their multipliers after multiplication by $\sqrt s$ at fixed $c$, and $h$ vanishes at zero.

Put $d=|s-c|$. For $d\le1$ the denominator of the first integrand in (22) is at most three. For $d\ge1$ it is at most $2+d+d^2\le4d^2$. Thus the integrand lies between $\delta(s,c)^2/4$ and $\delta(s,c)^2$. The triangle inequality via the common center proves the lower bound in the second formula. For the upper bound average over an independent choice of $c$ with law $\pi$. The expectation is at most $D_\delta^2(\pi,\pi)+D_\delta^2(\pi,\nu)$. The first term is at most $4D_\delta^2(\pi,\nu)$ by inserting an independent sample from $\nu$ into the triangle inequality. $\square$

### How to use finite matrices

For fixed $c$ take finite trial spaces in the two **individual** graph domains. In $\mathcal H\oplus\mathcal G\oplus\mathcal H$ form the list of columns

$$
 (\psi_i,\sqrt{1+c}\,A\psi_i,-c\psi_i),\qquad
 (0,-\sqrt{1+c}\,z_l,A^* z_l).
$$

If $G$ is their Gram matrix and $b$ the column of inner products with $(\Omega,0,0)$, the restricted minimum is $1-b^*G^+b$, where $G^+$ is the Moore–Penrose inverse. Equivalently evaluate the squared residual at any coefficients. Every such residual is an **upper** bound on (21), the useful direction for (5). Search a finite list of nonnegative rational $c$, adding the two restricted minima before choosing the best scalar. This gives an upper test for the pair minimum in (22). In particular rigorous residual bounds need no inversion of an ill-conditioned matrix if trial coefficients are already known.

The approximation does not require truncating the range of $A$ or $A^*$. To account for errors in the trial pair $(\psi,z)$, the change in the square root of the objective in (21) is at most

$$
 (1+c)\|\Delta\psi\|+
 \sqrt{1+c}\big(\|A\Delta\psi\|+\|\Delta z\|\big)+\|A^*\Delta z\|.
$$

Uncontrolled deletion of output rows need not respect this bound. If the growing trial spaces are dense in their respective graph norms and the scalar search exhausts the nonnegative rationals, the upper tests decrease to the pair minimum. This follows first at fixed $c$ by graph convergence, then by continuity of (22) in $c$. Under measurability of the graph data the convergence also holds after integration on each bounded $I$ by domination by two, using the zero trials. No fixed growth law for the trial dimension follows without graph error estimates.

For the ordered velocity, an adjoint trial may take the form $z=(b_1,E_v^{-1}b_2)$ with

$$
 A^*z=\int_\epsilon^1\frac{\sqrt v}{2}
                   (D_v^*b_1+W_v^* b_2)\,dv
$$

whenever both test components are square integrable, the right side exists, and the displayed pairing holds on a core for the chosen column. This follows by moving the exponential onto its inverse on the tests before closing the graph, as in [the dual column argument](dual_column.md). The availability of such trials and rigorous bounds on both graph images in the unmodified multi-mode model remain separate issues. Equations (21)–(22) show precisely which upper estimates would suffice to deduce survival from finite data.

## 6. Passing to the capped clock without a limit for earlier fields

The preceding tests identify a terminal multiplier. One can instead pass directly to **clock resolvents** under a bounded-operator condition at earlier times. This argument permits arbitrary variation of the earlier spectral laws with the cutoff. The additional condition is necessary to the argument because order on the focusing operators need not give order after exponentiation. Section 7 gives an example at the same ordinary angular cutoffs.

At a finite resolution write $T=X(1)$ and $Y=X(v)$ on the active space, assuming $0\le Y\le T$ in form order for almost all $v$. Use a fixed $0<\alpha<1$ and the spectral projections

$$
 P_t=1_{(t,\infty)}(Y),\qquad Q_t=1_{(\alpha t,\infty)}(T),\quad t>0.
$$

At the given $x,v$ define the quantity

$$
 H_R=\int_0^R e^t\|Q_tP_t(I-Q_t)\Omega\|^2dt.
 \tag{23}
$$

Here and below all quantities at finite resolution use its own active vacuum. Products in (23) are of bounded projections only.

**Lemma 4.** For every $R>0$ one has

$$
 \langle\Omega,e^{\min(Y,R)}\Omega\rangle
 \le 1+\frac{2}{1-\alpha}\left(
       \langle\Omega,e^{\min(T/\alpha,R)}\Omega\rangle-1+H_R
                                    \right).
 \tag{24}
$$

Indeed $(I-Q_t)$ has range in the form domain of $T$ and there the $Y$ form is at most $\alpha t$ times the squared norm. Thus $\|P_t(I-Q_t)\|\le\sqrt\alpha$. Taking its adjoint shows that every $\zeta$ in the range of $P_t$ satisfies $\|Q_t\zeta\|\ge\sqrt{1-\alpha}\|\zeta\|$. Consequently

$$
 \sqrt{1-\alpha}\,\|P_t\Omega\|
   \le\|Q_tP_t\Omega\|
   \le\|Q_t\Omega\|+\|Q_tP_t(I-Q_t)\Omega\|.
$$

Square and integrate with weight $e^t$ over $0<t<R$. The identity
$e^{\min(s,R)}=1+\int_0^R e^t1_{\{s>t\}}dt$
gives (24).

**Theorem 5.** Use one sequence of finite angularly active fields with $k\to\infty$ and an interval $I$ about zero. Require the following three conditions.

1. The terminal vacuum resolvents approach $(1+\lambda(x))^{-1}$ in mean square on $I$ as in §2, with $\int_I e^{\lambda(x)/\alpha}dx<\infty$. Theorems 1 and 2 give this on a smaller interval in their finite-limit cases.
2. For the earlier fields require

$$
 \sup_{R>0}\ \limsup_{j\to\infty}
       \int_I dx\int_\epsilon^1 H_{j,R}(x,v)\,dv <\infty .
 \tag{25}
$$

3. Use the actual corner multiplier $x=x_y(h)$, the corner hypotheses of §1, the finite clock forms (5.5) with focusing cap $R$, and no extra dependence of the active fields on angle or corners. For the inference to a physical clock assume that its bounded resolvent $p(p+\bar u_*)^{-1}$ at **one** $p>0$, extended by zero as appropriate, is an iterated weak limit or iterated weak cluster point of these clock resolvents, first in the mode count and then as $R\to\infty$.

Then the physical clock has an infinite-rank incoming window at some fixed finite threshold. Condition 3 does not require a limiting field at any separate $v$, or agreement of the limiting forms on a core.

**Proof.** At fixed $R$ the function $e^{\min(s/\alpha,R)}$ is a continuous function of $(1+s)^{-1}$ on the compactified half-line. Hence the first condition yields convergence of its mean in $L^1(I)$ to $e^{\min(\lambda(x)/\alpha,R)}$, by uniform continuity and boundedness. Integrate (24). Conditions 1–2 give

$$
 \sup_R\limsup_{j\to\infty}\int_I dx\int_\epsilon^1
     \langle\Omega_{N_j},e^{\min(X_j(x,v),R)}\Omega_{N_j}\rangle\,dv
 <\infty .
 \tag{26}
$$

Choose the corner event $E=\{\|h\|_\infty\le b\}$ of positive probability with $[-2b,2b]\subset I$. On $E$ the density weights $\rho_y^2/a(h)$ are uniformly bounded and the restricted corner laws of $x_y$ have a common bounded density by (R4). Take the normalized indicator of $E$ times any fixed normalized finite-label radiation vector $\Phi$. Call this unit product vector $\Psi$. At fixed $R$ replacing the local capped expectation by the active vacuum mean costs $o(1)$ after integration, since the norm of the nonvacuum active part of $\Phi$ is $O_\Phi(1/k)$ and the cap bounds the operator by $e^R$. Therefore (26) gives

$$
 \sup_R\limsup_{j\to\infty} q_{j,R}[\Psi]\le \ell_0<\infty
$$

with the same $\ell_0$ for every such $\Phi$. The estimate holds for finite linear combinations with arbitrary fixed labels after normalization. The scalar Jensen inequality in the spectral measure gives

$$
 \langle\Psi,p(p+\bar u_{j,R})^{-1}\Psi\rangle
       \ge \frac{p}{p+q_{j,R}[\Psi]} .
$$

By condition 3 its physical counterpart is at least $p/(p+\ell_0)$. This bound extends by continuity to the entire unit sphere of the infinite-dimensional radiation subspace with that corner indicator. A finite-rank projection through any $\ell>\ell_0$ would miss a unit vector there. The latter vector's resolvent mean would be at most $p/(p+\ell)$ by spectral order, even with the extension by zero. This proves the claim.

### Sufficient commutator tests for (25)

If the finite fields commute spectrally with their terminal operators then $H_R=0$. A weaker sufficient condition uses only the bounded transforms

$$
 B_j=\frac{T_j}{1+T_j},\qquad D_j=\frac{Y_j}{1+Y_j}.
$$

For every fixed integer $m\ge1$ suppose

$$
 \int_I dx\int_\epsilon^1
       \|[B_j,D_j^m]\Omega_{N_j}\|^2dv\longrightarrow0 .
 \tag{27}
$$

Then the inner limsup in (25) is zero for every fixed $R$. In particular, integrated squared **operator norm** convergence of $[B_j,D_j]$ to zero suffices, by the telescoping commutator formula and contractivity. Neither test requires convergence of $D_j$.

Here is the proof, including why no spectral continuity assumption at a fixed threshold is needed. Put $d(t)=t/(1+t)$ and $b(x)=d(\lambda(x))$. We have $\|(B_j-b)\Omega_{N_j}\|\to0$ in $L^2(I)$. Omit subscripts in the estimates. First, (27) implies

$$
 \int_I dx\int_\epsilon^1dv\int_0^R
                   \|[B,P_t]\Omega\|^2dt\longrightarrow0 .
 \tag{28}
$$

For a fixed $\delta>0$ replace $1_{\{s>d(t)\}}$ on $[0,1]$ by a continuous ramp $F_{t,\delta}(s)$ between zero and one, differing only for $|s-d(t)|\le\delta$. On each vector $\xi$ the integrated squared error of this replacement in the functional calculus of $D$ is at most $2\delta(1+R)^2\|\xi\|^2$ by the spectral theorem and the lower bound on $d'(t)$. Apply this to $\Omega$ and $B\Omega$. For the ramp (27) gives the desired convergence at each $t$ by uniform polynomial approximation, and integration in $t$ follows by domination. Let $\delta$ tend to zero to get (28).

If $d(\alpha t)\le b-\delta$, the vector in (23) has norm at most $\|(I-Q_t)\Omega\|\le\delta^{-1}\|(B-b)\Omega\|$. If $d(\alpha t)\ge b+\delta$, its norm is at most

$$
 \|Q_tP_t\Omega\|+\|Q_t\Omega\|
 \le\delta^{-1}\big(\|[B,P_t]\Omega\|+2\|(B-b)\Omega\|\big).
$$

The exceptional range $|d(\alpha t)-b|<\delta$ has length at most $2\delta(1+\alpha R)^2/\alpha$ uniformly in $x$. On that range use the unit bound. Integrating at fixed $R$, applying (28) and then sending $\delta$ to zero proves (25).

A uniform bound in (25) is more permissive than requiring its inner limit to vanish. In fact the integrated left side of (26) dominates the corresponding integrated $H_R$ up to an absolute factor and the terminal term in (24), by
$\|Q_tP_t(I-Q_t)\Omega\|\le\|P_t\Omega\|+\|Q_t\Omega\|$.
Thus under condition 1 the finiteness in (25) is equivalent to (26). The diagnostic isolates the part arising from applying the earlier spectral projection between separated terminal spectral bands.

## 7. A noncommuting example with exact terminal concentration

We test why form order and even **zero** terminal comparison errors do not alone justify (26). This is an auxiliary cumulative square. It preserves the finite squeeze (1), angular separation and the original positions at the initial cut, but changes the interior reconstruction (A.44). It does not give a counterexample to the paper's conjecture.

Take $N\ge2$ and all angular cutoffs as in §1. In the active Schrödinger space, standardize the first-polarization **nonconstant** radial position coordinates by their vacuum widths. In polar coordinates on these $N$ variables the space has an angular factor $L^2(S^{N-1})$ with normalized measure. This auxiliary sphere is distinct from the physical sphere of generator directions. The vacuum in this factor is $e_0=1$. The squeeze $U_t$ acts on the radius and on the other variables, leaving this factor unchanged.

Choose $N$ orthonormal vectors $e_1,\ldots,e_N$ in this factor perpendicular to $e_0$. Write $P$ for their joint projection and set

$$
 T_N=I+(N+3)P .
$$

On the span of $e_0,\ldots,e_N$ choose $U_N'\ge0$ with eigenvalues $0,\ldots,N$ and spectral law on $e_0$ given by

$$
 \mu_N\{m\}=2^{-m-2}\quad(1\le m\le N),\qquad
 \mu_N\{0\}=1-\sum_{m=1}^N2^{-m-2}.
 \tag{29}
$$

For example choose the first row of the eigenvector matrix to have entries $\sqrt{\mu_N\{m\}}$ and complete it orthogonally. Extend $U_N'$ by zero outside this span. The operators act by identity on the other factors in tensor products. They satisfy (1) for all integer angular cutoffs because they commute with every squeeze and are independent of $k,x$.

In blocks about $e_0$ write

$$
 U_N'=\begin{pmatrix}m_N&b_N^*\\b_N&C_N\end{pmatrix}
$$

on the displayed finite span. The geometric sums give $m_N\le1/2$, $\|b_N\|^2\le\int s^2d\mu_N(s)\le3/2$, and $0\le C_N\le N I$. Thus

$$
 C_N+\frac{b_Nb_N^*}{1-m_N}\le(N+3)I,\qquad
                  0\le U_N'\le T_N
$$

by the Schur complement since $T_N$ has lower-right block $(N+4)I$. The operators do not commute, because the law in (29) has positive variance and $b_N\ne0$.

Choose smooth nondecreasing $f,g$ from $[\epsilon,1]$ into $[0,1]$, both zero near $\epsilon$ and one near $1$. Require $f$ to have reached one before $g$ starts increasing, leaving an interval of positive length $l$ with $f=1,g=0$. Set

$$
 X_N(v)=f(v) U_N'+g(v)(T_N-U_N').
 \tag{30}
$$

This increases in form order to $T_N$. It is a cumulative first square as in (4.16), with velocity
$2v^{-1/2}(f'(v)U_N'+g'(v)(T_N-U_N'))^{1/2}$ and vanishing second velocity. One may add its time integral to the original first position at $\epsilon$ and keep the second position constant. These are bounded perturbations of the initial fields at each finite cutoff. The active vacuum is an exact eigenvector of $T_N$ of eigenvalue one. Hence every terminal comparison in §§2–3 is zero and the full terminal resolvents tend strongly to $(1+1)^{-1}I$ as $k\to\infty$ by the active-vacuum estimate, uniformly in $N$. At fixed $v$ on the interval of length $l$, in contrast, the earlier law tends to the infinite version $\mu$ of (29), which has finite first moment and infinite exponential moment. In particular (26) fails.

### The capped clocks and their limits

We can follow this example through the angular integral and cap removal. Put

$$
 c_{N,R}=\int_\epsilon^1
      \langle e_0,e^{\min(X_N(v),R)}e_0\rangle\,dv .
$$

At each fixed $R$, $c_{N,R}\to c_R$ as $N\to\infty$. When $g=0$ this follows directly from the law of $f(v)s$ for $s\sim\mu_N$. When $g>0$, $f=1$ and the upper-left block is
$a_N=(1-g)m_N+g\to(1+g)/2$.
The off-diagonal norm is bounded and the lower-right block is at least $g(N+4)I$. Therefore

$$
 \big\| (I+X_N(v))^{-1}e_0-(1+a_N)^{-1}e_0\big\|\longrightarrow0 .
$$

Indeed inversion by the lower-right block gives a Schur correction of order $O(1/(gN))$ at fixed $g>0$ and a complementary output of the same order. Continuous functional calculus in the resolvent coordinate gives convergence of the capped expectation. Use domination by $e^R$ to integrate in $v$. In particular

$$
        c_R\ge l\int e^{\min(s,R)}d\mu(s)\longrightarrow\infty .
 \tag{31}
$$

For each fixed continuous positive corner density and each fixed $R$ the **angularly integrated** capped clock converges strongly to $c_R A/a(h)$ times radiation identity as $N,k\to\infty$. We give the details to distinguish this conclusion from a divergent vacuum mean alone. At angle $y$ let $B_y$ be the time integral of the capped exponential, with norm at most $(1-\epsilon)e^R$. For a fixed finite-label radiation vector $\Phi$ of degree $m$, discard its active nonvacuum component at cost $O_{\Phi,R}(1/k)$ in the angular integral. On the remaining part the output of $B_y-c_{N,R}I$ is
$\sum_{n\ge1}v_{y,n}\otimes\zeta_y$
in the factorization at $y$. Here $v_{y,n}$ is the degree-$n$ part of the vacuum output and $\zeta_y$ is the spectator contraction of $\Phi$ of degree $m$. The sum of the $\|v_{y,n}\|^2$ is uniformly bounded at fixed $R$. Write $w(y)=4\pi\rho_y^2/a(h)$ and $d\sigma=d\Omega/(4\pi)$. For a unit test of degree $m+n$, project it to active number $n$ in the integrand. The squared norm of that projection integrated over $y$ is at most $(m+n)/(nk^2)$ by the one-particle frame identity and the estimate by active count divided by $n$. Therefore Cauchy–Schwarz gives

$$
 \left\|\int w(y)\,v_{y,n}\otimes\zeta_y\,d\sigma(y)\right\|^2
 \le \frac{m+1}{k^2}\|\Phi\|^2\int |w(y)|^2\|v_{y,n}\|^2\,d\sigma(y).
$$

Sum in orthogonal total degrees and use $\int w\,d\sigma=A/a(h)$. This proves the asserted convergence on a dense set and hence on the fiber by the uniform fixed-cap bound there. Bounded resolvents then converge strongly on the full corner and radiation space by dominated convergence.

By (31) this iterated clock resolvent limit is zero when the cap is removed. The conclusion also holds for simultaneous cap growth $R_{N,k}\to\infty$ and for the uncapped finite clocks. Indeed each sufficiently large cap dominates any fixed lower cap in form order, so the bounded positive resolvents are bounded above by those at the fixed cap. Take matrix elements and then send the fixed cap to infinity. The resulting strong convergence to zero follows from contractivity of $p(p+\bar u)^{-1}$, and all fixed bounded windows tend strongly to zero by spectral order.

Thus the finite terminal data can converge to a bounded constant even as the fixed-cap angular clocks, followed by cap removal, lose every finite window. This does not contradict Theorems 1–2. The example fails the identification of earlier operators with a family ordered below that limiting constant in a prescription reproducing the cap limits. It also fails the off-diagonal control (25), as forced by (24) and (31).

## 8. Reproducible exact checks

Run either or both commands from the directory containing [the checker](../checks/check_squeeze.py).

~~~sh
python3 -I check_squeeze.py
python3 -I -O check_squeeze.py
~~~

The standard-library program uses rational arithmetic, including an alternating Taylor enclosure for the phase comparison. It checks 164 integer shift, greedy product and threshold cases, 128 phase comparisons, 36 pairs of heat laws, 2,052 graph and paired-law identities or inequalities, 592 noncommuting projection tests and 120 truncated geometric laws with Schur bounds. In particular (8) at $q=1$ holds whenever the limsup is less than $1/60000$. For this simplification use $\sqrt2<99/70$ and bound the exponential series for $e$ after degree seven by the first omitted term times $9/8$. The finite checks do not verify a domain or convergence premise of the gravitational model.
