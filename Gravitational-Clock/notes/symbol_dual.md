# Exact transition scale for signed symbols and approximation inside a phase ball

Let $U$ be the classical nonlinear clock before ordering, with the genuine reflected cosine and angular harmonic cutoffs of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). Under the assumptions of [the half-weight theorem](symbol_mass.md) we give a sharpness result for signed Weyl symbols without a uniform variation bound. For **each** $\kappa>0$, even finite-rank positive contractions with vacuum probability one can have strictly less than half their positive vacuum symbol weight at readings $U>\exp(\kappa NM)$, in the sense of the precise inequality below. Both cutoffs may vary arbitrarily subject to $NM\to\infty$. The same construction works if one cutoff stays fixed.

A second result concerns approximation of the vacuum projector in operator norm by smooth real Weyl symbols supported inside $\sum_i(x_i^2+\xi_i^2)<\tau$. Its optimal error is exactly independent of the number of oscillators. It is $1/2-\Theta(\tau)$ as $\tau\downarrow0$ and $\Theta(e^{-\tau}/\sqrt\tau)$ as $\tau\to\infty$. Here $\Theta$ denotes upper and lower bounds by positive constant multiples for the indicated difference or error. This result uses a dual description by analytic functions and an explicit family of approximants.

The constructions test what follows from positivity of the **operators** and from the actual classical sublevels. They do not identify the ordered spectral filters of the paper.

## 1. A radial operator with a gap on all nonvacuum occupations

Use standardized coordinates $x_i=q_i/(\sqrt2\Delta q_i)$, $\xi_i=\sqrt2\Delta q_i\,p_i/\hbar$, $s_i=x_i^2+\xi_i^2$, so the centered vacuum Wigner probability is the product of $\pi^{-1}e^{-s_i}dx_i\,d\xi_i$. On $d\ge1$ oscillators put $S=\sum_i s_i$, and denote total occupation by $\mathcal N$. For $h$ real and smooth on $[0,\infty)$ of compact support, put

$$
          F_{h,d}(S)=(-1)^{d-1}e^S h^{(d-1)}(S).
$$

By (SR4)–(SR5) of [the rank estimate](symbol_rank.md), its Weyl operator is diagonal by occupation with value

$$
           a_n(h)=(-1)^n\int_0^\infty h(s)L_n(2s)\,ds
                                \qquad(n\ge0),
 \tag{SD1}
$$

where $L_n$ is the ordinary Laguerre polynomial. In particular the eigenvalues are independent of $d$.

**Lemma 1.** There is $x_0>0$ such that

$$
                  |L_n(x)|\le 1-x
               \qquad (0\le x\le x_0,\ n\ge1).
 \tag{SD2}
$$

For the proof let $T_k$ be the sum of $k$ independent exponential random variables of mean one. The circular average $J_0(r)=\int_0^{2\pi}e^{ir\cos\theta}d\theta/(2\pi)$ gives

$$
         e^{-x}L_n(x)=\mathbb E J_0(2\sqrt{x T_{n+1}}).
$$

Indeed integrating the series $\sum_{j\ge0}(-u)^j/(j!)^2$ for $J_0(2\sqrt u)$ termwise against the gamma density gives coefficients $(-1)^j\binom{n+j}{j}/j!$, the same as in the left side. Absolute convergence follows at fixed $n,x$ by the ratio test. For a sufficiently small fixed $a>0$,

$$
          |J_0(2\sqrt u)|\le 1-\tfrac34\min(u,a)\qquad(u\ge0).
$$

Use the Taylor series near zero. Away from zero the circular average has modulus strictly below one by the strict triangle inequality for a nonconstant phase, and tends to zero by Fourier decay of the integrable density of $\cos\theta$. If $n\ge2$ then $T_{n+1}\ge T_3$ in this coupling, so the upper bound on $|e^{-x}L_n(x)|$ is
$1-\tfrac34\mathbb E\min(xT_3,a)=1-\tfrac94 x+o(x)$ by dominated convergence. This is less than $e^{-x}(1-x)$ for small positive $x$. For $n=1$ use $L_1=1-x$ directly.

In particular for $0<2\tau\le x_0$ take any smooth probability density $h$ supported inside $(\tau/2,\tau)$. With $B=\operatorname{Op}^W(F_{h,d})$ we get

$$
                  a_0=1,\qquad |a_n|\le1-\tau\quad(n\ge1).
 \tag{SD3}
$$

The symbol may be signed. Decrease $x_0$ so that $\tau<1$ throughout.

## 2. Concentrate one polarization at a time

Use the regular corner band and the two-polarization cutoff in [the direct clock estimates](clock-filter.md), with widths as in [the half-weight theorem](symbol_mass.md), §1. Put $M=(L+1)^2$, $N\ge1$ and $d=(N+1)M$ sites per polarization. Let $S_1,S_2$ denote the standardized radial sums over the respective polarizations, and $\mathcal N_1,\mathcal N_2$ the two number operators. Here radial sum means the sum of the phase radii $s_i$ over **all** sites of the polarization. For each fixed $\kappa>0$ there exist $\tau>0$ depending on the band and $\kappa$ only, and positive finite-rank contractions $A$ with real Schwartz Weyl symbols $f$, such that as $NM\to\infty$

$$
 \begin{split}
       &\langle\Omega,A\Omega\rangle=1,\qquad
       \limsup\int_{\{U>\exp(\kappa NM)\}} f_+\,d\mu
                        \ \le\ \frac{2-\tau}{4-\tau}
                                     \ <\ \frac12 .
 \end{split}
 \tag{SD4}
$$

Here $f_+=\max(f,0)$ and $\mu$ is the full vacuum Wigner probability. This violates even the version with just $p_0/2$ on the right of (SM2). The gap in (SD4) is at least a fixed positive multiple of $\min(\kappa,1)$ on the given band.

**Classical support bound.** For either polarization one has at each angle $y$

$$
 \int_0^D\!\left(|\partial_r Q^\alpha|^2+P_\alpha^2\right)dr
                 \le C NM S_\alpha,\qquad
 \|Q^1\|_\infty\le C\sqrt{M\log(eN)S_1}.
 \tag{SD5}
$$

These follow by the same Parseval and addition theorem estimates as (SR10). In detail, the squared norm of the harmonic evaluation vector at $y$ is $M/(4\pi)$, the squared position widths are at most $C/(1+n)$, and the squared momentum widths at most $C(1+n)$. Use radial orthogonality for the energy and sum the squared amplitude bounds of the cosines with the position widths for the supremum. By the upper energy comparison in (4) of [the direct clock estimates](clock-filter.md) and the bounded corner factors,

$$
       U\le C\exp\!\left(C NM
                \left[S_1+S_2\exp\big(C\sqrt{M\log(eN)S_1}\big)\right]\right).
 \tag{SD6}
$$

Choose $\tau=c\min(\kappa,1)$ with $c$ sufficiently small, satisfying (SD3). There is a $\delta_{N,M}>0$ at each sufficiently large cutoff such that the two regions

$$
 \{S_1\le\tau,\ S_2\le\delta_{N,M}\},\qquad
 \{S_1\le\delta_{N,M},\ S_2\le\tau\}
 \tag{SD7}
$$

both have $U\le\exp(\kappa NM)$. Indeed take $\delta_{N,M}\le\tau$ so small that
$\delta_{N,M}\exp(C\sqrt{M\log(eN)\tau})\le\tau$ and
$\exp(C\sqrt{M\log(eN)\delta_{N,M}})\le2$. The fixed prefactor in (SD6) is absorbed for all sufficiently large $NM$.

**A positive operator.** On each polarization use the operator $B$ of (SD3), denoted by $B_1,B_2$. For $0<r<1$ set

$$
        T_r=B_1\otimes(-r)^{\mathcal N_2}
                     +(-r)^{\mathcal N_1}\otimes B_2,\qquad
        A_r=\frac{(2-\tau)I+T_r}{4-\tau}.
 \tag{SD8}
$$

All these operators are diagonal by the two occupations. The vacuum eigenvalue of $T_r$ is two. In every other sector at least one of the two terms has absolute value at most $1-\tau$, and the other is at most one. This proves $0\le A_r\le I$ and $\langle\Omega,A_r\Omega\rangle=1$. Using both summands is important for the strict gain over one half.

The symbol of $(-r)^{\mathcal N_\alpha}$ is nonnegative and, after multiplication by the vacuum density, is a probability law with $\mathbb E S_\alpha=d(1-r)/2$ by formula (1) in [the detector analysis](detectors.md). In each term of $T_r$ the two symbol factors multiply exactly since they use different polarizations. Put $V=\int |F_{h,d}|d\mu_d$ on one polarization. This is finite at each cutoff and may grow rapidly. By (SD7) and Markov's inequality the integral of the **absolute value** of the symbol of either summand on $\{U>\exp(\kappa NM)\}$ is bounded by

$$
                      \frac{V d(1-r)}{2\delta_{N,M}} .
$$

Choose $r$ so close to one that this is at most $(NM)^{-1}$. The remaining term in (SD8) has constant symbol, giving the claimed bound for $A_r$.

**Finite rank.** At each fixed cutoff write $D_\gamma=\gamma^{\mathcal N_1+\mathcal N_2}$ with $0<\gamma<1$. Replace $A_r$ first by $D_\gamma A_rD_\gamma$. Positivity, contractivity and the exact vacuum eigenvalue are preserved. The symbol of $D_\gamma^2$ is nonnegative with vacuum integral one. The remainder $D_\gamma T_r D_\gamma$ approaches $T_r$ in Hilbert–Schmidt norm as $\gamma\uparrow1$, since both terms are tensor products of Hilbert–Schmidt operators. By Plancherel,

$$
           \|f_H\|_{L^1(\mu)}
             \le \|f_H\|_{L^2(\mu)}
             \le 2^d\|H\|_{\mathrm{HS}}
 \tag{SD9}
$$

for the Weyl symbol $f_H$ on these $2d$ sites, as in (SR1). Thus we can choose $\gamma$ after $r$ with arbitrarily small additional error on the tested set. Finally compress the positive operator $D_\gamma A_rD_\gamma$ to occupations $\mathcal N_1+\mathcal N_2\le K$. It is Hilbert–Schmidt, hence the compression error in (SD9) tends to zero as $K\to\infty$ at fixed $N,M,r,\gamma$. Make the two extra errors at most $(NM)^{-1}$ each. This gives the finite-rank version (SD4), since finite Hermite matrices have Schwartz symbols. No uniform rank bound follows from this argument. See [the rank estimates](symbol_rank.md) for the size of the ranks and sharper constructions along particular paths.

The cutoffs $r,\gamma,K$ can all be chosen termwise at each resolution using the bounds just given. The area dependence of the proof enters only through the fixed uniform constants in (SD6). In particular none of these choices require conditioning on a sampled value of the corner profile.

## 3. Exact dual formula for support in a phase ball

For $d\ge1$, $\tau>0$ define

$$
    \Delta_d(\tau)=\inf_{\substack{f\in C^\infty_c(\mathbb R^{2d};\mathbb R)\\
                                     \operatorname{supp}f\subset\{S<\tau\}}}
                    \|P_\Omega-\operatorname{Op}^W(f)\|.
 \tag{SD10}
$$

The approximating operators in this section need not be positive. A positivity correction is given below. Let $\mathbb D$ be the open unit disk. For an analytic power series $F=\sum_{n\ge0} b_n z^n$ put $\|F\|_{\mathcal A}=\sum_n|b_n|$ and

$$
                      I_\tau(z)=
                 \exp\!\left(-\tau\frac{1-z}{1+z}\right).
$$

**Theorem.** The numbers $\Delta_d(\tau)$ are independent of $d$. Their common value is

$$
       \Delta(\tau)=\sup\left\{|F(0)|:\ \|F\|_{\mathcal A}\le1,\quad
                           F/I_\tau\in H^\infty(\mathbb D)\right\}.
 \tag{SD11}
$$

Here $H^\infty$ denotes bounded analytic functions. There are absolute constants $0<c<C<\infty$ such that

$$
 \begin{array}{ll}
      \displaystyle
      \frac12-C\tau\le \Delta(\tau)\le\frac12-c\tau
                                      &\text{for small }\tau>0,\\[3pt]
      \displaystyle
      c\frac{e^{-\tau}}{\sqrt{\tau}}\le\Delta(\tau)
                    \le C\frac{e^{-\tau}}{\sqrt{\tau}}
                                      &\text{for }\tau\ge1.
 \end{array}
 \tag{SD12}
$$

One also has $\Delta(\tau)\le\min(1/2,e^{-\tau})$ throughout.

**Reduction to a common sequence space.** Average over unitary mixing of the $d$ standardized oscillator labels. This preserves the ball, compact support inside it and the vacuum projector. By Weyl covariance and convexity of the norm, it cannot increase the error. The resulting symbol is radial, a smooth function of $S$ up to $S=0$. Indeed its restriction to the first real axis is a smooth even function of the real coordinate, so its Taylor expansion to arbitrarily high order with the differentiated remainders gives smoothness in the squared coordinate up to zero.

The radial symbols in (SD10) are exactly the $F_{h,d}$ with $h\in C^\infty_c([0,\tau))$, where functions may be nonzero at zero. For $d=1$ use $h=e^{-S}f(S)$. For $d>1$ take $d-1$ successive primitives of $e^{-S}f(S)$, each integrating from the argument to infinity. Conversely the indicated derivative formula is smooth and preserves the upper support bound. By (SD1) we are computing the distance in $c_0$ from $(1,0,\ldots)$ to the linear range $h\mapsto(a_n(h))_{n\ge0}$. The sequences vanish at infinity since the individual Weyl operators are Hilbert–Schmidt. The range is independent of $d$. Complexifying $h$ leaves the distance unchanged by taking real parts.

Duality with $\ell^1$ gives the supremum of $|b_0|$ over $\sum_n |b_n|\le1$ annihilating the range, equivalently

$$
            g(s)=\sum_{n\ge0} b_n(-1)^n e^{-s}L_n(2s)=0
                              \qquad(0\le s<\tau).
 \tag{SD13}
$$

The series is uniformly convergent, since $|e^{-s}L_n(2s)|\le1$ by the Hermite Wigner bound in [the rank estimate](symbol_rank.md). Thus testing against every allowed $h$ is equivalent to vanishing on the whole indicated interval. In particular $F(-1)=0$ gives $|b_0|\le1/2$.

**Laplace transform.** Put $\lambda=(1-z)/(1+z)$, mapping $\mathbb D$ onto the right half-plane. Integrating the Laguerre polynomials term by term at fixed $n$ gives

$$
    \int_0^\infty e^{-\lambda s} g(s)\,ds
               =\frac1{1+\lambda}F\left(\frac{1-\lambda}{1+\lambda}\right)
                                            \qquad(\Re\lambda>0).
 \tag{SD14}
$$

If (SD13) holds, the left side in modulus is at most $e^{-\tau\Re\lambda}/\Re\lambda$. Hence $H(\lambda)=e^{\tau\lambda}F((1-\lambda)/(1+\lambda))$ grows at most linearly on $\Re\lambda\ge1$. It is bounded by $e^\tau$ for $0\le\Re\lambda\le1$ and by one on the imaginary axis. Apply the maximum principle to $H(\lambda)/(1+\alpha\lambda)^2$ on right half-disks of growing radius at fixed $\alpha>0$. On the circular arcs it tends uniformly to zero. Sending $\alpha\downarrow0$ gives $|H|\le1$, hence $|F(0)|\le e^{-\tau}$.

Conversely if $H$ is bounded by $K$, Plancherel on $\Re\lambda=a>0$ in (SD14) gives

$$
             \int_0^\infty e^{-2as}|g(s)|^2\,ds
                         \le \frac{K^2 e^{-2a\tau}}{2(1+a)} .
$$

Letting $a\to\infty$ on each interval $[0,\tau']$ with $\tau'<\tau$ gives (SD13) by continuity. This proves (SD11).

## 4. Small radii

For $2\tau\le x_0$, (SD2) and (SD13) at $s\uparrow\tau$ imply

$$
           |b_0|\le(1-2\tau)(1-|b_0|),\qquad
           \Delta(\tau)\le\frac{1-2\tau}{2-2\tau}.
 \tag{SD15}
$$

For the converse use $F=(1+z)I_\tau$. We prove $\|F\|_{\mathcal A}\le2+C\tau$ for $0<\tau<1/4$. Then (SD11) gives $\Delta(\tau)\ge e^{-\tau}/(2+C\tau)$.

Use the norm $\|\cdot\|_{\mathcal A(\mathbb T)}$ of all absolutely summable Fourier coefficients. For a smooth circular function $u$,

$$
  \|u\|_{\mathcal A(\mathbb T)}
          \le C\sqrt{\|u\|_2(\|u\|_2+\|\partial_\theta u\|_2)} .
 \tag{SD16}
$$

Indeed split the Fourier sum at integer $k\ge1$ and apply Cauchy–Schwarz and Plancherel to bound it by $C(\sqrt k\|u\|_2+k^{-1/2}\|\partial_\theta u\|_2)$. Take $k$ comparable to $1+\|\partial_\theta u\|_2/\|u\|_2$ when $u\ne0$.

On $z=e^{i\theta}$ write $a$ for angular distance to $-1$, $\lambda=(1-z)/(1+z)$ and $D=F-(1+z)$. The boundary values have $|\lambda|\le C/a$, $|\partial_\theta\lambda|\le C/a^2$ and $\lambda$ purely imaginary. Let $\eta$ be a smooth cutoff equal to one at $a\le\tau$ and zero at $a\ge2\tau$ with derivative bounded by $C/\tau$. Decompose

$$
                D=\eta D+(1-\eta)(D+\tau(1-z))
                                      -\tau(1-\eta)(1-z).
$$

The last term costs $O(\tau)$ in (SD16) by applying it to $\eta$ first. For the other two terms use a smooth dyadic partition of the punctured circle with $a$ comparable to $l$ on each piece, $l$ ranging over dyadic scales up to a fixed constant. It can be built by differences of rescaled smooth cutoffs, with derivative bounded by $C/l$ and one fixed last piece away from the point.

* On $l\lesssim\tau$, the piece of $\eta D$ has size $O(l)$ and first derivative $O(\tau/l)$, including the cutoffs. Use $|I_\tau|=1$ and its differentiated formula. The $L^2$ bounds are $O(l^{3/2})$ and $O(\tau/\sqrt l)$, so (SD16) costs $O(\sqrt{\tau l})$.
* On $l\gtrsim\tau$, the piece of $(1-\eta)(D+\tau(1-z))$ has size $O(\tau^2/l)$ and derivative $O(\tau^2/l^2)$. This is the remainder $(1+z)(e^{-\tau\lambda}-1+\tau\lambda)$ and its derivative. Hence (SD16) costs $O(\tau^2/l)$.

Each sum is $O(\tau)$. The series converge in the absolute Fourier norm and represent the stated functions by equality away from $-1$ and continuity there. Since $F$ is analytic inside and continuous up to the boundary, its circular norm equals $\|F\|_{\mathcal A}$. This proves the first line of (SD12).

## 5. Large radii and explicit smooth approximants

The lower bound uses $F=(1+z)^2 I_\tau$. Its boundary values have norm in $L^2$ bounded by four and derivative in $L^2$ bounded by $C(1+\tau)$ since the double zero cancels the derivative denominator of $I_\tau$. These are genuine weak derivatives on the circle by continuity at $-1$ and the ordinary derivative bound off that point. Thus $\|F\|_{\mathcal A}\le C\sqrt{1+\tau}$ by (SD16) and approximation, giving the lower bound by (SD11).

For an explicit upper bound, choose a smooth real function $\chi$ equal to one on $(-\infty,0]$ and zero on $[1,\infty)$ such that

$$
                       \int_0^1 e^{-u}\chi'(u)\,du=0 .
$$

For example start with a smooth decreasing step and add a positive multiple of a nonnegative smooth bump in $(0,1)$, using integration by parts on the bump. This cutoff overshoots one. Take $\tau\ge3$, $r=\tau-2$ and

$$
                      h(s)=2e^{-2s}\chi(s-r).
$$

The resulting $F_{h,d}$ has support inside $S<\tau$. By (SD1) the errors have analytic generating function

$$
 \begin{aligned}
     \sum_{n\ge0}(1_{n=0}-a_n(h))z^n
       &= e^{-r} I_r(z)\,A\!\left(\frac{1-z}{1+z}\right),\\
      A(\lambda)&=\int_0^1 e^{-(1+\lambda)u}(-\chi'(u))\,du .
 \end{aligned}
 \tag{SD17}
$$

Indeed the uncut $2e^{-2s}$ gives the vacuum. Use $\sum_{n\ge0}(-z)^nL_n(2s)=(1+z)^{-1}\exp(2sz/(1+z))$, then integrate the $(1-\chi)$ term by parts. Interchange for $|z|<1$ is justified by the bound $|L_n(2s)|\le e^s$. The amplitude $A$ vanishes at zero. On the imaginary line it and its derivatives decay faster than any inverse power by integration by parts.

To bound each coefficient take boundary values $z=e^{i\theta}$, $-\pi<\theta<\pi$. The amplitude $a(\theta)=A(-i\tan(\theta/2))$ extends smoothly across the endpoints and has $a(0)=0$. The phase for the $n$th coefficient is

$$
       \varphi(\theta)=r\tan(\theta/2)-n\theta,\qquad
       \varphi''(\theta)=\tfrac r2\sec^2(\theta/2)\tan(\theta/2).
$$

On an interval where $\varphi''$ has fixed sign and magnitude at least $D>0$, the oscillatory integral of $a$ is bounded by
$C D^{-1/2}(\sup|a|+\int|a'|)$. Indeed the region $|\varphi'|\le\sqrt D$ has length at most $2/\sqrt D$, and on the two remaining intervals integrate by parts using monotonicity of $1/\varphi'$. On each side of zero split $0<|\theta|\le1$ into dyadic intervals $l/2\le|\theta|\le l$. The second derivative has magnitude at least $c r l$, and the amplitude and its variation there are $O(l)$. Summing costs $O(1/\sqrt r)$ since $\sum_l\sqrt l<\infty$. On $1\le|\theta|<\pi$ the second derivative has magnitude at least $c r$ and the same bound follows, first cutting away the endpoints and then taking the limit. Thus (SD17) gives

$$
            \sup_{n\ge0}|a_n(h)-1_{n=0}|
                             \le C e^{-r}/\sqrt r .
 \tag{SD18}
$$

This proves the remaining upper bound in (SD12), increasing the constant for $1\le\tau<3$. No dimension-dependent estimate on the high derivative in the actual symbol $F_{h,d}$ entered this approximation.

Finally any self-adjoint approximant $H$ in (SD10) of error $\epsilon$ gives a positive contraction $(H+\epsilon I)/(1+2\epsilon)$ with positive symbol integral at most $\epsilon/(1+2\epsilon)$ outside $S<\tau$. Here the identity term has constant symbol, and the top eigenvalue bound follows from $\|H-P_\Omega\|\le\epsilon$. The separate two-polarization construction of §2 allows one radius to shrink much faster than the other, which is useful for the exponential weights in the actual clock.
