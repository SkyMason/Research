# Survival and the first accepted reading for a scalar focus

This continues [the spectator analysis](spectators.md), §§1–5. The source is [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), with fixed positive area and couplings and $0<\epsilon<1$. Write $\Delta=1-\epsilon$. The scalar reduction in §6 is a hypothesis on the actual self-adjoint realizations. It holds, for example, under the convergence and locality assumptions below. The threshold formula also applies directly to [bounded profiles followed by cap removal](cap_profiles.md). Use $F(r)$ here for the latter note's $F(\log(r/r_0))$. In §7 only the terminal focus is tested.

## 6. A one-dimensional integrability test for survival

Here is a conditional reduction of the existence problem which does not need any uniform bound on the exponential. Use the corner Gaussian widths with $\mathbb E\|h\|_{H^4}^2<\infty$ chosen just before (C.30). Assume positive variances for all nonconstant real harmonics, a centered reference and the coordinate convention (A.48a). Let $d\sigma=d\Omega/(4\pi)$ and write

$$
 r_0=A/(4\pi),\qquad r_h(y)=\rho(y)^2
   =\frac{r_0 e^{h(y)}}{\int e^h\,d\sigma}.
$$

Impose the extra **local dependence** that the scalar multiplier is $\lambda(r_h(y),v)$, with the same measurable function at each angle. Its other parameters, including the area and couplings, remain fixed. Define

$$
 F(r)=\int_\epsilon^1 e^{\lambda(r,v)}\,dv,\qquad
 b(h)=\frac{\int r_h F(r_h)\,d\sigma}{\int \sqrt{r_h}\,d\sigma}.
                                                               \tag{2}
$$

All integrals of nonnegative functions are extended integrals.

**When the extra premise follows.** One sufficient construction uses the full corner multiplier $r_h(y)$ at each radiation cutoff, equal angular widths with centered radiation, and a positive pointwise focusing operator acting only on the indicated collective combinations. Require its fiber prescription, including domains, to use only $(r_h(y),v)$ and the cutoff data, after the angular combination is rotated to a fixed direction. The length of that combination is independent of angle by the addition theorem. Suppose the pointwise resolvents converge weakly almost everywhere to the resolvents of the proposed operators. Then the limit resolvent commutes with all the tests of §2, since each finite spectator test commutes exactly for sufficiently large cutoffs. Hence it is a scalar multiplier. Its radiation vacuum matrix at each cutoff is a bounded function of $(r_h(y),v)$ alone. These functions converge weakly in the joint $L^2(d\mu\,d\sigma\,dv)$ by the pointwise weak operator convergence, boundedness and testing on simple tensors. Functions of $(r_h(y),v)$ form a closed subspace. Inverting the resulting strictly positive resolvent multiplier proves the stated dependence. This argument assumes an actual resolvent limit, which (C.14) only gives for the different operation of raising a focusing cap.

The same reasoning works if $h$ in the cutoff multiplier is replaced by the successive full harmonic truncations $h_n$. To justify this, fix $y$ and decompose $h=u t_y+h^\perp$, where $t_y(z)=y\cdot z$ is a real dipole. Condition on the remaining coordinates. The law of $u$ has a Gaussian density of strictly positive variance, also for unequal dipole widths. The map $u\mapsto r_h(y)$ is a smooth increasing bijection onto $(0,\infty)$. Indeed

$$
 \partial_u r_h(y)=r_h(y)\frac{\int (1-t_y)e^h\,d\sigma}{\int e^h\,d\sigma}>0.
                                                               \tag{3}
$$

At positive infinity use dominated convergence on the denominator divided by $e^u$, and at negative infinity use the hemisphere $t_y\le0$. For almost every residual field the truncated maps have the same properties for $n\ge1$ and converge in $C^1$ on compact $u$ intervals by uniform convergence of the residual harmonics. Pushing forward any integrable density in $u$ by the two maps therefore gives densities whose $L^1$ difference tends to zero. First use a continuous compactly supported density, the change of variables formula and convergence of inverses on compact subsets of $(0,\infty)$. Then approximate an arbitrary density in $L^1$. Against any fixed joint integrable test this allows replacement of $r_{h_n}(y)$ by $r_h(y)$ in the uniformly bounded cutoff functions, even if those functions vary with $n$. Condition first as above and integrate the resulting errors by dominated convergence.

### The survival and density criteria

Under (2), the following two statements are exact.

* Some finite incoming window is nonzero if and only if $F$ is Lebesgue integrable on an open neighborhood of $r_0$.
* The full clock form domain is dense if and only if $F\in L^1_{\rm loc}(0,\infty)$.

Both concern the operator specified in (2). Neither asserts that this is the prescription in v4.

**Proof of necessity.** Almost surely $h$ is $C^2$ by Sobolev embedding and is nonconstant by its positive Gaussian widths. Its range of $r_h$ therefore contains $r_0$ in its interior. Let $[a,b]$ be any compact interval in that interior. The law $m_h=(r_h)_*\sigma$ dominates a positive multiple of Lebesgue measure on $[a,b]$. Indeed join two points having values below $a$ and above $b$ by a smooth embedded arc. Thicken it slightly to a smooth strip with uniformly positive area Jacobian in rectangle coordinates. Every parallel path in a sufficiently narrow strip still joins these two ranges. On each path the area function is uniformly Lipschitz with constant $K$, so the length of the preimage of a Borel subset $E\subset[a,b]$ is at least $|E|/K$. This follows from the intermediate value theorem and the Lipschitz bound on the measure of an image. Integrate across the strip. Consequently finite cost forces integrability of $F$ on every such compact interval.

For full density, one needs this on every positive compact interval. For any given one, $h(y)=T y_3$ for sufficiently large $T$ has area range with endpoints $r_0 T e^{\pm T}/\sinh T$, strictly bracketing the interval. This bracketing persists in a small $C^2$ neighborhood, which has positive Gaussian probability. Indeed a finite harmonic approximation to the center has positive probability of a small finite-coordinate error, and the independent tail is small with positive probability in $H^4$ by the summability of the second moments. Full density implies almost sure finite cost by §3, proving necessity.

**Proof of sufficiency.** On $\|h\|_\infty\le n$, the range of $r_h$ lies in $[r_0e^{-2n},r_0 e^{2n}]$ and (3) is at least $r_0 e^{-4n}$. The conditional density of $u$ is uniformly bounded in the residual coordinates and $y$ by positive definiteness of the three dipole variances. A change of variables and Tonelli thus imply for every nonnegative Borel $G$

$$
 \mathbb E\left[1_{\{\|h\|_\infty\le n\}}\int G(r_h(y))\,d\sigma(y)\right]
 \le C_n\int_{r_0e^{-2n}}^{r_0e^{2n}}G(r)\,dr .                \tag{4}
$$

Taking $G=rF$ and $n$ running through the positive integers proves almost sure finite cost under local integrability everywhere. Taking a single sufficiently small real $n>0$ proves finite cost on a set of positive probability under integrability near $r_0$. By countable exhaustion some finite threshold then has positive probability. $\square$

### Exact threshold at a fixed area

If survival is possible, let $I\subset(0,\infty)$ be the maximal open interval through $r_0$ on which $F$ is locally integrable. Then the essential infimum of $b(h)$ is

$$
 L_*=
 \mathop{\rm ess\,inf}_{r,s\in I,\ r<r_0<s}
 \frac{(s-r_0)rF(r)+(r_0-r)sF(s)}
      {(s-r_0)\sqrt r+(r_0-r)\sqrt s}.                       \tag{5}
$$

The essential infimum here uses two-dimensional Lebesgue measure. For $\ell>L_*$ the incoming window has infinite rank, for $\ell<L_*$ it is zero. At equality it has infinite rank precisely when there are an open interval through $r_0$ and a real constant $d$ with

$$
 rF(r)-L_*\sqrt r=d(r-r_0)
 \quad\text{almost everywhere on that interval}.               \tag{6}
$$

Otherwise the window is zero at equality.

**Lower bound and equality case.** Almost surely $m_h$ is absolutely continuous. At every angle the gradient of $h$ has a nondegenerate two-dimensional Gaussian density from the dipoles. Thus almost surely the set of critical points has zero area by Fubini. Local submersion coordinates away from critical points prove absolute continuity. By the strip argument the density is also positive almost everywhere in the interior of its range. If $b(h)<\infty$, this interior lies in $I$.

Write $g(r)=rF(r)-L_*\sqrt r$. For $r<r_0<s$ in $I$, equation (5) gives $(s-r_0)g(r)+(r_0-r)g(s)\ge0$ almost everywhere. Integrate against $m_h(dr)m_h(ds)$ on that region. Because $m_h$ has mean $r_0$, the two coefficients integrate on their respective sides to the same strictly positive constant. Thus $\int g\,dm_h\ge0$. Equality requires $g(r)/(r-r_0)=g(s)/(s-r_0)$ for almost every such pair in the interior of the range, proving (6) by Fubini. Conversely if (6) holds, a small neighborhood of $h=0$ gives $b(h)=L_*$ almost surely there, by absolute continuity and the mean constraint.

**Approach to the infimum.** For $\ell>L_*$ choose two Lebesgue points of $rF(r)$ bracketing $r_0$ for which the ratio in (5) is below $\ell$. Choose a compact subinterval $[a,b]\subset I$ containing them in its interior. On this interval approximate the corresponding two-point law by two narrow even smooth bumps centered at these points and a small positive constant background. Choose the two positive weights so the sum has unit integral and mean $r_0$. They converge to the original weights. The integrals of $rF(r)$ and $\sqrt r$ converge to the two-point values by the Lebesgue point property. Thus a smooth strictly positive density $w$ on $[a,b]$ gives ratio below $\ell$.

Let $W$ be its cumulative distribution and $R(t)=W^{-1}((1+t)/2)$ on $[-1,1]$. The area profile $r_*(y)=R(y_3)$ has the required law and mean. Take $h_*=\log r_*-\int\log r_*\,d\sigma$. Its nearby $C^2$ profiles have ranges in a common compact subinterval of $I$ and pushforward densities bounded by a common constant. To see the latter, away from the poles use $\partial_tR>0$ and coordinates $(t,\varphi)$. In small convex coordinate disks around the two poles the Hessian is uniformly definite up to a sign, since $R'(1),R'(-1)>0$. Under sufficiently small perturbations each disk still contains an interior extremum by comparison with its boundary, unique by strict convexity or concavity. On every ray from that extremum the absolute radial derivative is bounded below by a fixed positive multiple of the radius. This cancels the polar area factor in a change of variables, giving the required density bound. Approximating $rF(r)$ by continuous functions in $L^1$ on the common compact interval now gives continuity of the ratio at $h_*$. The neighborhood with ratio below $\ell$ has positive Gaussian probability by the support argument above. This proves (5).

**Checks and limits.** The choice $\lambda=0$ has $F=1-\epsilon$, so Jensen and the limit of two-point laws shrinking to $r_0$ give $L_*=(1-\epsilon)\sqrt{r_0}$. Equation (6) fails, as expected for a strictly nonconstant random area density. Conversely, take a nonnegative smooth nondecreasing function $g(v)$ equal to zero initially and one on a final interval, and set $\lambda(r,v)=g(v)\log^+(1/|r/r_0-1|)$, assigning an arbitrary finite value zero at $r=r_0$. This is finite everywhere with finite polynomial moments locally in $r$, yet $F$ has a nonintegrable singularity at $r_0$. Every finite incoming window is then empty. This last control substitutes a scalar profile and does not solve the nonlinear field equations.

## 7. Terminal focusing alone and a finite two-particle test

A different route to survival needs information only about $X_y(1)$. It uses the exact dependence of (A.45b) on area per unit solid angle. The assertions about spectral limits and domains below are hypotheses. The paper does not prove them.

### If the final focusing is a bounded constant

Suppose $X_y(1)=M I$ almost everywhere with a common finite $M$, and assume the positive form order $0\le X_y(v)\le X_y(1)$ from a common cumulative sum of squares in (4.16). The latter means in particular that the terminal form domain is contained in every earlier form domain up to null sets. Then all earlier focusing operators are bounded by $M$. There is no need to commute them with one another or with corner operators. Applying the spectral theorem separately gives, for $\Delta=1-\epsilon$,

$$
 \Delta A\|a^{-1/2}\psi\|^2\le q[\psi]\le
 \Delta A e^M \|a^{-1/2}\psi\|^2.                            \tag{7}
$$

The clock form is dense on the natural domain. For every $\ell>\Delta e^M\sqrt{r_0}$ choose $a_*$ strictly between $\Delta A e^M/\ell$ and $\sqrt{4\pi A}$. The corner event $a\ge a_*$ has positive probability by continuity near $h=0$ and the Gaussian support argument in §6. Tensor its indicator with arbitrary radiation vectors. This infinite-dimensional subspace has Rayleigh quotients uniformly below $\ell$. If $P_\ell$ had finite rank, some nonzero vector of the subspace would be orthogonal to its range, contradicting (7) by the spectral theorem. Thus (5.6) would disprove (5.48c) at every such fixed threshold. The same conclusion follows from any uniform terminal upper bound.

### Covariance of the finite active subsystem

At angular cutoff $L=k-1$ and radial cutoff $N$, there are $d=2(N+1)$ active pairs at a specified $y$. Put $H=k/\sqrt{4\pi}$ and $x=\log(r/r_0)$. In the collective coordinates of §1 the classical input of (A.44)–(A.45b) uses

$$
 Hq,\qquad Hp/r.
$$

The constants depending on $G_N$, $\epsilon$ and the radial basis remain fixed. If $k'=tk$ is another positive integer and $r'=t^2r$, the new symbol is the old one evaluated at $(tq,p/t)$. The unitary

$$
 (U_t f)(q)=t^{-d/2}f(q/t)
$$

implements the substitution by conjugation $U_t^*(\cdot)U_t$, as follows directly by changing variables in the Weyl kernel. Assume the finite domain choices and any additional regulators preserve this covariance, including for the ordered operators, their squares and closure. Let $J_{N,k}(x)$ denote the terminal resolvent $(I+X_{N,k;y}(1))^{-1}$ on the active subsystem after rotation to a fixed direction. As in §6 assume no extra angle or corner dependence. Then

$$
 J_{N,k'}(x+2\log t)=U_t^* J_{N,k}(x)U_t .                    \tag{8}
$$

Write $\Omega_N$ for the centered product Gaussian on the active pairs, independent of $k,x$ at fixed $A$. Its widths need not be the same at different radial frequencies. Let

$$
 m_{N,k}(x)=\langle\Omega_N,J_{N,k}(x)\Omega_N\rangle,
 \qquad \sigma_{N,k}(x)=\|(J_{N,k}(x)-m_{N,k}(x))\Omega_N\|.
$$

The squared second expression is the spectral variance of a positive contraction. The overlap of the two Gaussians is $a_N(t)=(2t/(1+t^2))^{N+1}$ by one-dimensional Gaussian integration. Taking the matrix element of the same self-adjoint resolvent between the two Gaussians, using each in turn as an approximate eigenvector, gives

$$
 a_N(t)|m_{N,k}(x)-m_{N,k'}(x+2\log t)|
 \le \sigma_{N,k}(x)+\sigma_{N,k'}(x+2\log t).               \tag{9}
$$

### Angular cutoff removed first

At each fixed $N$, suppose that as $k\to\infty$, $m_{N,k}\to c_N$ and $\sigma_{N,k}\to0$ locally in $L^1(dx)$. In particular this holds under strong angular resolvent convergence to a scalar multiplier in the fixed-density fibers for almost every positive $r$, by boundedness. Fix any positive rational $t$, and take the subsequence of multiples of its denominator for $k$. By (9), $c_N(x)=c_N(x+2\log t)$ almost everywhere. These translations are dense, so continuity of translations in local $L^1$ gives equality for every shift. A measurable function with this property is constant almost everywhere, as is seen by convolving with a smooth approximate identity.

Consequently if the resulting terminal resolvents converge as $N\to\infty$ to the resolvent of an ordinary positive self-adjoint terminal operator, that limit is a **strictly positive constant** $c I$. Indeed each inner limit is $c_N I$. One can verify the latter directly on all fixed finite occupation tests by the estimate below. A limit zero would not be a resolvent. The terminal focusing is therefore $M I$ with $M=c^{-1}-1$. Under the cumulative form hypothesis, (7) applies. Neither (4.18) for a source nor (C.14) for the focusing cap supplies this order of limits for the terminal operator.

**Why vacuum concentration is enough.** At a fixed angle, a unit vector with finitely many labels and bounded particle count has vanishing norm outside the active vacuum as $k\to\infty$, uniformly in $N$. In each channel the active direction has overlap $Y_{\ell m}(y)/H=O(k^{-1})$ with a fixed angular label. The probability of any active particle is bounded by its expected number, a finite sum of terms $O(k^{-2})$ on a fixed finite occupation string. On the active-vacuum part the norm of the discrepancy from scalar $c(x)$ is at most $\sigma_{N,k}(x)+|m_{N,k}(x)-c(x)|$. Thus local $L^1(dx)$ convergence of these bounded functions to zero gives strong convergence on the joint corner and radiation space. For the full corner multiplier this follows by absolute continuity of the law of $x$ in (3), localization to compact intervals and approximation of the density by bounded functions. For truncated corners the change-of-variables argument in §6 applies. Boundedness then gives convergence on every vector. This proof works for joint limits as well.

### Joint limits and a specific matrix element

When $t\ne1$ is fixed, $a_N(t)\to0$. A small squeeze at many adjacent angular cutoffs gives a test with a different premise. Assume a joint limit of $m_{N,k}\to c(x)$ and $\sigma_{N,k}\to0$ locally in $L^1(dx)$, with $c>0$ almost everywhere and the resulting resolvent representing terminal focusing. Define

$$
 D_{N,k}(x)=\sqrt2\sum_{j=1}^{2(N+1)}
          \operatorname{Re}\langle 2_j,J_{N,k}(x)\Omega_N\rangle ,
                                                               \tag{10}
$$

where $|2_j\rangle$ is the normalized two-particle excitation of just the $j$-th collective oscillator. This is one real matrix element against an **unnormalized** sum, with no sum over the other $k^2-1$ angular directions.

For $\delta=\log(1+1/k)$, (8) yields the uniform estimate

$$
 m_{N,k+1}(x+2\delta)-m_{N,k}(x)
       =\delta D_{N,k}(x)+O((N+1)\delta^2).                  \tag{11}
$$

Indeed $\partial_\delta U_{e^\delta}\Omega_N|_0=
 (1/\sqrt2)\sum_j |2_j\rangle$, by differentiating each Gaussian. The squared norm of this derivative is $N+1$. The squared norm of the second derivative is the fourth derivative at zero of the overlap $(\operatorname{sech}\delta)^{N+1}$, namely $3(N+1)^2+2(N+1)$. Unitarity gives the same norms at any $\delta$. Twice differentiating the expectation of a contraction gives the claimed remainder.

Fix $s>0$, put $K=N^2$, $K'=\lfloor K e^s\rfloor$ and telescope (11). The result is the following identity in local $L^1(dx)$.

$$
 c(x+2s)-c(x)=
 \lim_{N\to\infty}\sum_{k=K}^{K'-1}\log(1+1/k)\,
     D_{N,k}(x+2\log(k/K)).                                  \tag{12}
$$

The total Taylor error is $O((N+1)/K)$ and the final translation converges by local $L^1$ continuity. Thus if the sums on the right vanish for a dense set of positive $s$, terminal focusing is constant and (7) applies. A sufficient condition is $D_{N,k}\to0$ locally in $L^1$ uniformly on each range $N^2\le k\le C N^2$. A stronger sufficient condition is $\|\sigma_{N,k}\|_{L^1(B)}=o(N^{-1/2})$ for every compact interval $B$ on the same ranges, because $|D_{N,k}|\le 2\sqrt{N+1}\,\sigma_{N,k}$. The probe here is the terminal resolvent. Equation (4.38) tests a different insertion and different two-particle coefficients.

### A sharpness test and a failed shortcut

Consider a toy multiplier on the same active oscillators,

$$
 V_N=\frac{1}{N+1}\sum_{n=0}^N\frac{q_{1,n}^2}{(\Delta q_{1,n})^2},
 \quad X_{N,k}(v)=(v-\epsilon)e^x V_N.
$$

This satisfies (8), is cumulative and has vacuum mean and variance of $V_N$ equal to one and $2/(N+1)$. At the terminal cut the joint resolvent limit is $c(x)=(1+\Delta e^x)^{-1}$, with $\sigma_{N,k}=O(N^{-1/2})$ locally uniformly by Lipschitz continuity. The limit is nonconstant. Hence the weaker big-O condition does not force a constant.

Even existence of everywhere finite scalar limits can fail to give survival. Let $\chi_N$ be a smooth function of $s>0$, between zero and one, zero for $|s-1|\le(N+1)^{-1/4}$, one for $|s-1|\ge2(N+1)^{-1/4}$. Replace $e^x V_N$ above by

$$
 f_N(e^x V_N),\qquad
 f_N(s)=\frac{2}{\Delta}\chi_N(s)\log^+\frac1{|s-1|},
 \quad f_N(1)=0.
$$

Covariance is unchanged. At $x=0$, Chebyshev's inequality gives $f_N(V_N)=0$ with probability tending to one. At each $x\ne0$, the random variable converges in probability to $2\Delta^{-1}\log^+(1/|e^x-1|)$. The bounded resolvents therefore converge strongly on fixed test vectors as above. In the resulting scalar clock the exponential over the last half of the radial interval dominates $1/|r/r_0-1|$ near the mean, away from equality. The test of §6 proves that every finite incoming window is empty. Both models can be written using the toy first square in §4. They alter (A.44) and test the operator reasoning only. The last conclusion concerns the clock constructed *after* taking the pointwise focusing limits.
