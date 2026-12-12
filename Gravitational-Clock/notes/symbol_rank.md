# A rank cost and a counterexample for signed Weyl symbols

We use the two-polarization nonlinear **classical** clock $U$ of [arXiv:2611.34924v4 (5.13), (A.44)–(A.47)](https://arxiv.org/pdf/2611.34924v4), with the actual cosine and harmonic cutoff and the ordinary Gaussian widths. How large must a positive operator be if its vacuum response comes from the small values of this clock in a Weyl integral?

The answer below is sharp in leading logarithmic order in the number of retained modes, at reading scales $\log R=N^{1+o(1)}$ along a specified joint cutoff. At the transition $\log R=\kappa NM$ we also match the leading rank for a strict violation of the half-weight bound whenever $M=o(\log N)$. An important effect is cancellation. We construct smooth signed symbols of finite-rank **positive contractions** converging in norm to the vacuum projection on the retained modes, with arbitrarily little absolute weight at $U>R$. Their ranks must grow extremely fast. Their symbols therefore also test the bounded-variation hypothesis in [the half-weight theorem](symbol_mass.md).

The approximants here are comparison operators. They are neither the spectral filters in (5.11)–(5.12) nor functions of $U$. The result concerns what can be inferred from positivity, rank, and classical support alone.

## 1. The bound

At a fixed regular corner use the positive density band of [the direct clock estimates](clock-filter.md), the notation of [the mass theorem](symbol_mass.md) and

$$
       b=2(N+1)M,\qquad M=(L+1)^2,\qquad
       T=\log(e(N+1)(1+R)).
$$

Thus $b$ counts all retained radiation oscillators and $N\ge1$. Let $\mu$ be their vacuum Wigner probability and $P_\Omega$ the vacuum projector. Write $A$ for a positive contraction with Weyl symbol $f$ and $p_0=\langle\Omega,A\Omega\rangle$. The following bounds hold, with constants independent of $N,L,R$ on the corner band.

$$
 \begin{aligned}
       \mu\{U\le R\}&\le
               \left(\frac{C T}{N^2M}\right)^{2NM},\\
       \operatorname{rank} A \ \ge\ \operatorname{Tr} A^2
          &\ge 2^{-b}\!
             \left(p_0-\int_{U>R} f_+\,d\mu\right)_+^2
                       \left(\frac{N^2M}{C T}\right)^{2NM}.
 \end{aligned}                                                      \tag{SR1}
$$

Only finite Hilbert–Schmidt norm is needed for a nontrivial assertion about the symbol in the second inequality. In particular if $N\to\infty$, $\log(1+R)=N^{1+o(1)}$ and the parenthesized deficit stays bounded below by a positive constant, then

$$
                \log\operatorname{Tr} A^2\ge(1-o(1)) b\log b .       \tag{SR2}
$$

### Proof of the volume estimate

By (4)–(5) of [the direct clock estimates](clock-filter.md), $U\le R$ implies $\mathcal E\le C T$, where

$$
  \mathcal E=\int_{S^2}\int_0^D
      \big(|\partial_r Q^1|^2+|P_1|^2+
            e^{2Q^1}|\partial_r Q^2|^2+e^{-2Q^1}|P_2|^2\big)\,dr\,d\Omega .
$$

These estimates use (C.25) and the derivative bound from the full characteristic problem. In particular no quadratic replacement is made in $U$.

Keep all radial zero variables fixed. The product of the ordinary probability densities of the other $2NM$ canonical pairs is bounded by $(\pi\hbar)^{-2NM}$ in the unscaled coordinates. For $\lambda>0$ use

$$
       1_{\{U\le R\}}\le e^{C\lambda T-\lambda\mathcal E}.
$$

Given $Q^1$, integrate the $NM$ nonconstant second-polarization positions and momenta each. Completing the momentum square and dropping the nonnegative minimum gives the upper bound

$$
     \left(\frac\pi\lambda\right)^{NM}
           \left(\frac{D^N}{\pi^N N!}\right)^M
               (\det R_+\det R_-)^{-1/2}.
$$

Here $R_+$ is the Gram matrix of normalized radial sines of frequencies $1,\ldots,N$ times the retained real harmonics, all multiplied by $e^{Q^1}$. For $R_-$ take cosines of the same positive frequencies and multiply by $e^{-Q^1}$.

For completeness the following overlap works before doing any angular integral separately. With $x=\pi r/D$, multiplication by $(\sin x+z\sin 2x)/2$ has norm at most one for $|z|=1$. Its matrix between the two weighted lists is $W\otimes I_M$, since the exponentials cancel. Direct sine products give

$$
      4 W=A_1+z(A_2+E_{11}),\qquad
           (A_j)_{nm}=1_{m=n-j}-1_{m=n+j}.
$$

The matrix unit $E_{11}$ occurs for the negative difference at $n=1$. For even $N$ the constant determinant coefficient of $4W$ is one by the tridiagonal recurrence. For odd $N$ the skew-symmetric part $A_1+z A_2$ has determinant zero and the coefficient of $z$ from $z E_{11}$ is one by the same recurrence. Thus $|\det W|\ge4^{-N}$ for some $z$. Orthonormalizing the weighted lists before applying the contraction gives $\det R_+\det R_-\ge16^{-NM}$ without any dependence on $Q^1$.

Integrate the nonconstant first-polarization pairs. This gives the same Gaussian factor and frequency product without the Gram matrices. The integrated upper bound is at most

$$
             e^{C\lambda T}
                  \left(\frac{C}{\lambda^{2N}(N!)^2}\right)^M C^{NM}.
$$

It is independent of the fixed zero variables, whose probability integrates to one. Use $\lambda=NM/T$ and $N!\ge(N/e)^N$ to obtain the first line of (SR1).

Finally Weyl Plancherel and the sup norm of the vacuum Wigner density give $\int |f|^2d\mu\le 2^b\operatorname{Tr}A^2$. Use Cauchy–Schwarz on $U\le R$ and the identity $p_0=\int f\,d\mu$. This proves (SR1). For (SR2) note that $2NM/b\to1$ and $\log(N^2M/(CT))=\log b+o(\log b)$ on that scale.

## 2. Why cancellation matters

For definiteness take

$$
 L=\lfloor(\log N)^{1/8}\rfloor,\qquad N\to\infty.
$$

There are $R_N$ with $\log R_N=N^{1+o(1)}$ and finite-rank positive contractions $A_b$ with Schwartz Weyl symbols $f_b$ such that

$$
 \begin{aligned}
       &\|A_b-P_\Omega\|\to0,\qquad
                   \int_{U>R_N}|f_b|\,d\mu\to0,\\
       &\log \operatorname{rank} A_b
            \sim\log\operatorname{Tr} A_b^2\sim b\log b .
 \end{aligned}                                                      \tag{SR3}
$$

With identities on omitted modes the operators converge strongly to the full radiation vacuum projection. The ranks in (SR3) are computed before this extension. The estimates hold uniformly on the corner band. Moreover $\log R_N=o(N^{1+\alpha})$ for every fixed $\alpha>0$, although $\log R_N$ grows faster than $N$ in this construction. This excludes dropping the variation condition from the longer scale in (SM2), even on a joint sequence with both cutoffs diverging.

### Radial inversion

Use the standardized coordinates of [the detector analysis](detectors.md) and write

$$
                 S_b=\sum_{i=1}^b s_i .
$$

This sum includes **all** modes of both polarizations. For a smooth real $h$ on the half-line, of compact support, set

$$
                F_{h,b}=e^{S_b}(-1)^{b-1} h^{(b-1)}(S_b).
                                                                    \tag{SR4}
$$

The factor $e^{S_b}$ cancels the Gaussian in $\mu$. Under $\mu$ each $s_i$ has density $e^{-s_i}ds_i$ and an independent uniform phase. Integration of $F_{h,b}\,d\mu$ over the last $b-1$ oscillators therefore leaves $h(s_1)ds_1$ and a uniform phase. This follows by integrating each derivative from its lower endpoint to infinity.

The Weyl operator of (SR4) is diagonal by total degree with eigenvalue

$$
            \lambda_n=(-1)^n\int_0^\infty h(s)L_n(2s)\,ds           \tag{SR5}
$$

on the entire $n$th degree, where $L_n$ is the ordinary Laguerre polynomial. Indeed rotations of individual coordinates give diagonality in the occupation basis. Unitary mixing of the standardized oscillators preserves $S_b$ and acts in the symmetric tensor representation in each degree. This can be seen directly from the coherent exponentials generated by the creation operators, whose Weyl displacements transform by that unitary. Finite Weyl covariance follows by Fourier inversion. A diagonal operator commuting with two-coordinate rotations has equal diagonal entries on occupations related by moving one quantum between those sites, by differentiating on each finite degree. Such moves connect the degree. It thus suffices to test $|n,0,\ldots,0\rangle$. Its Wigner ratio is $(-1)^n L_n(2s_1)$, as follows by expanding (1) of [the detector analysis](detectors.md) in the geometric parameter. This proves (SR5).

In the absence of a support restriction, $h_0(s)=2e^{-2s}$ in (SR4) gives the actual vacuum projector. We will cut $h_0$ off at a slowly increasing argument in the **one-dimensional** integral, then use (SR4) with its high derivative. Small errors in the bounded operator can therefore coexist with large errors in absolute symbol weight.

### A uniform Laguerre tail

Use a smooth decreasing cutoff $\chi$, one before zero and zero after one, with

$$
         \|\chi^{(j)}\|_\infty
                     \le(C j\log^2(e+j))^j,\qquad j\ge1 .
$$

For example convolve the unit downward step with the probability law of a sum of independent uniform variables on $[0,a_i]$, with $a_i=c/(i\log^2(e+i))$ and $\sum_{i\ge1}a_i=1$. Differentiating the first $j$ factors in distributions costs $\prod_{i\le j}2/a_i$ in total variation. One further uniform convolution gives continuity of each derivative, proving the assertion.

For $r\ge1$ put $h_r(s)=2e^{-2s}\chi(s-r)$. We claim that (SR5) obeys

$$
       |\lambda_n-1_{n=0}|\le C e^{-r}
       \exp\left[-\frac{c\sqrt n}{\sqrt{1+r}\log^2(e+n)}\right].
                                                                    \tag{SR6}
$$

To prove it let $\phi_n(s)=e^{-s}L_n(2s)$. Its absolute value is at most one. For example the Wigner function of the $n$th Hermite vector at standardized phase point $(x,\xi)$ is $(-1)^n\phi_n(s)/\pi$. In the Weyl kernel integral its absolute value is at most $1/\pi$ by Cauchy–Schwarz and the substitution of half the difference variable. Also

$$
              \mathcal L\phi_n=(2n+1)\phi_n,\qquad
              \mathcal L=-(s\partial_s)' +s ,
$$

where the first term means $v\mapsto-(s v')'$. This is the Laguerre equation. Pair $\phi_n$ with $g=e^s(h_r-h_0)$, using $h_0=2e^{-2s}$ here for the uncut reference, and integrate by parts $k$ times in $\mathcal L$. The two ends have no boundary terms since $g$ vanishes near zero and all tails decay exponentially. Thus the error in (SR5) is bounded by $(2n+1)^{-k}\|\mathcal L^k g\|_1$.

On $s>r+1$, $g=-2e^{-s}$ and $\mathcal L^kg=g$. On $[r,r+1]$ conjugate $\mathcal L$ by $e^{-s}$ to get $D=-s\partial_s^2+(2s-1)\partial_s+1$. For fixed $k\ge1$ take $H=C_0 k\log^2(e+k)$, $C_0$ large. The norm $\max_{0\le j\le m}H^{-j}\|v^{(j)}\|_\infty$ on that strip is bounded by two for $v=e^s g$ and $m=2k$. Applying $D$ reduces $m$ by two and costs at most $C(1+r)H^2$, by Leibniz and $m\le2k\le C H$. Consequently

$$
 |\lambda_n-1_{n=0}|
       \le C e^{-r}\left(\frac{C(1+r) k^2\log^4(e+k)}{2n+1}\right)^k
$$

for $k\ge1$, with the direct bound $2e^{-r}$ also available. Taking the integer part of $c'\sqrt{n/(1+r)}/\log^2(e+n)$ for small enough $c'$, and the direct bound when it is zero, proves (SR6).

### Ensuring positivity with finite rank

For large $b$ use

$$
 \begin{split}
         r&=\log\log b,\qquad
         K=\lceil b^2\log^{12} b\rceil,\qquad \delta=C e^{-r},\\
         t&=\frac{c}{\sqrt{K(1+r)}\log^2(e+K)} .
 \end{split}
$$

Choose the constants from (SR6). For $n\le K$ we have $|\lambda_n-1_{n=0}|\le\delta e^{-tn}$ since $tn\le c\sqrt{n/(1+r)}/\log^2(e+n)$. Define $A_b$ by its degree eigenvalues

$$
          a_n=1_{n\le K}\frac{\lambda_n+\delta e^{-tn}}{1+2\delta}.
                                                                    \tag{SR7}
$$

This gives a positive contraction, $\|A_b-P_\Omega\|\le 2\delta$ and

$$
            \operatorname{rank}A_b\le {K+b\choose b}
                                  \le (e(K+b)/b)^b .
                                                                    \tag{SR8}
$$

The last bound gives the desired upper exponent. The Weyl symbol of $\delta e^{-t\mathcal N_{\rm all}}$ is nonnegative with vacuum integral $\delta$ by the Gaussian formula (1) of [the detector analysis](detectors.md).

The discarded tail $n>K$ of the numerator in (SR7) has Hilbert–Schmidt norm at most $\exp(-\omega(b\log b))$, where the positive number in the exponent divided by $b\log b$ tends to infinity. To see this, the multiplicity is at most $(n+b)^b$. For $n\ge K$, each of

$$
             \frac{\sqrt n}{\sqrt{1+r}\log^2(e+n)},
                  \qquad tn
$$

divided by $b\log(n+b)$ tends uniformly to infinity. Indeed the ratios are eventually increasing in $n$ and already diverge at $K$. Thus part of the exponent absorbs the multiplicity and part supplies a bound of the claimed order at $K$. To sum the remainder use $\exp(-c'n^{1/3})$ in the first case, since $r=\log\log b$ and $n\ge K$, and a geometric sum of size $O(1+1/t)$ in the second. By Weyl Plancherel as in §1, the $L^1(\mu)$ norm of its symbol is $o(1)$ even after the factor $2^{b/2}$. In particular, outside $S_b\le r+1$ where (SR4) vanishes we have

$$
                     \int_{S_b>r+1}|f_b|d\mu\le\delta+o(1).
                                                                    \tag{SR9}
$$

### Keeping the original nonlinear clock

At fixed $y$, the addition theorem and Cauchy–Schwarz for the evaluated cosine series imply on $S_b\le r+1$

$$
 \begin{aligned}
      \sup_{s\in[0,D]}|Q^1(s,y)|&\le C \sqrt{(r+1)M\log(eN)},\\
      \int_0^D\big(|\partial_s Q^1|^2+|\partial_s Q^2|^2
                          +P_1^2+P_2^2\big)ds
                        &\le C (r+1)NM .
 \end{aligned}
$$

For the first inequality sum the squared position widths times the squared bounded radial harmonics and the angular sum $M/(4\pi)$. For the second, use Parseval in the radial coordinate before applying angular Cauchy–Schwarz and the width bounds. Consequently the initial energy at each angle in (4) of [the direct clock estimates](clock-filter.md) is bounded by $C(r+1)NM\exp(C\sqrt{(r+1)M\log(eN)})$. Its upper comparison with $X_y(1)$ follows also by a single flux identity. In the variables of (A.44), with $w_\triangle=1-r_{\rm tri}-l$ and $Z_r=\partial_{r_{\rm tri}} Z$, we have

$$
         \partial_l|Z_r|_g^2+\partial_{r_{\rm tri}}|Z_l|_g^2
                           =2|Z_r+Z_l|_g^2/w_\triangle\ge0 .
$$

The two axis integrals are thus at most the diagonal flux. The latter is controlled by the initial energy by (A.45b). The weights $v$ in the focus are bounded by one.

The clock therefore satisfies $U\le R_N$ on the entire support of (SR4) with

$$
                \log R_N=C(r+1)NM
                         \exp\big(C\sqrt{(r+1)M\log(eN)}\big).
                                                                    \tag{SR10}
$$

Here $C$ can be chosen independent of the corner in the fixed band. For the indicated $r$ and $L$, the square root is $o(\log N)$, and (SR10) is $N^{1+o(1)}$ on the logarithmic scale. Equations (SR9), (SR2) and (SR8) finish (SR3).

## 3. Optimal leading rank at the transition

By [the two-polarization example](symbol_dual.md), if $\kappa>0$ and

$$
                    R=\exp(\kappa NM),
$$

the half-weight bound can already fail for finite-rank positive contractions along **every** path with $NM\to\infty$. We now bound the rank on paths with $N\to\infty$ and $M=o(\log N)$, including paths with $L\to\infty$. For each $\kappa>0$ there are positive finite-rank contractions on the retained oscillators with

$$
 \begin{gathered}
          p_0=1,\qquad\limsup \int_{U>R} f_+\,d\mu<1/2,\qquad
          \log\operatorname{rank} A\sim\log\operatorname{Tr}A^2
                                      \sim b\log b .
 \end{gathered}                                                      \tag{SR11}
$$

The lower bounds on rank and squared Hilbert–Schmidt norm follow already from (SR2). Unlike (SR3), the upper construction here need not approximate the vacuum projection in norm.

Use the notation of (SD3)–(SD8), with $d=b/2$ oscillators in each polarization. Fix the small $\tau>0$ of (SD7), depending only on $\kappa$ and the corner band. Use the same $h$ in both $B_i$. It is a smooth probability density supported in $(\tau/2,\tau)$, with derivatives bounded by $C_\tau(C_\tau j\log^2(e+j))^j$ for $j\ge1$. One may multiply two shifted and rescaled cutoff functions from §2 and normalize. The eigenvalues $\lambda_n$ of each $B_i$ satisfy

$$
        \lambda_0=1,\qquad
        |\lambda_n|\le\min\left(1-\tau,\,
                C_\tau e^{-c_\tau\sqrt n/\log^2(e+n)}\right),
                                 \qquad n\ge1.                     \tag{SR12}
$$

The first estimate is (SD3). For the other, repeat the integrations by parts for (SR6) on the fixed compact interval with $g=e^s h$, without the subtracted reference. Conjugation uses $v=e^{2s}h(s)$, which has derivative bounds of the same form. Also the absolute integral of the symbol of $B_i$ against the vacuum probability is at most $\exp(C_\tau b\log b)$, directly from (SR4) on $S_i\le\tau$.

Put $H=\sqrt{M\log(eN)}$. We have $H=o(\log b)$ and $H\ge\sqrt{\log(eN)}$. For a sufficiently large fixed $D_*>0$ take

$$
 \begin{aligned}
       \eta &= e^{-D_*H},&
       \lambda &=\frac{\eta^2}{b\log^4 b},&
       r&=e^{-\lambda},\\
       t&=\frac{\eta^4}{b\log^8 b},&
       K&=\left\lceil b^2\eta^{-6}\log^{16} b\right\rceil .
 \end{aligned}
$$

Equation (SD7) holds with $\delta_{N,M}=\eta$ for sufficiently large $N$, since $\eta e^{C H\sqrt\tau}\to0$ and $H\sqrt{\eta}\to0$. Under the symbol of $(-r)^{\mathcal N_i}$ times vacuum probability, $S_i$ is gamma with shape $d$ and scale $(1-r)/2$. Its tail above $\eta$ is at most $2^d\exp(-\eta/(1-r))$ by testing the exponential moment at $1/(1-r)$. This tends to zero even after multiplication by $\exp(C_\tau b\log b)$. Thus the symbol of $T_r$ of (SD8) has integral of its **absolute value** on $U>R$ tending to zero.

Let $a=2-\tau/2$ and $\mathcal N=\mathcal N_1+\mathcal N_2$. Use

$$
        A=1_{\{\mathcal N\le K\}}\,
                   \frac{a e^{-t\mathcal N}+T_r}{a+2}.             \tag{SR13}
$$

All factors commute. We claim that for large $b$

$$
             \max_{1\le n\le K} e^{tn}|\lambda_n|\le1-\tau/2 .
$$

Indeed $t\sqrt K\log^2(e+K)\to0$, so uniformly for $n\le K$ the term $tn$ costs at most half the decay exponent in (SR12). This suffices for all $n$ beyond a fixed index. The finitely many remaining $n$ use $t\to0$ and the gap $\tau$. Also $r e^t\le1$. Thus at total degree $1\le n\le K$, either summand of $e^{tn}T_r$ is bounded in modulus by one and at least one by $1-\tau/2$. The contraction (SR13) is positive, with vacuum eigenvalue one.

For $n>K$, at least one polarization occupation is at least $n/2$. The absolute eigenvalues of the untruncated numerator there are bounded by

$$
             C_\tau\left(e^{-c'_\tau\sqrt n/\log^2(e+n)}
                          + e^{-\lambda n/2}+e^{-tn}\right).
$$

Each exponent in magnitude, divided by $b\log(n+b)$, tends uniformly to infinity on $n>K$, by evaluation at $K$ and eventual monotonicity. The summation argument of (SR9) gives an $o(1)$ absolute integral for the discarded symbol. The remaining thermal term before truncation has nonnegative symbol with integral $a$. Consequently the limsup in (SR11) is at most $a/(a+2)<1/2$. Finally $K=b^{2+o(1)}$, so (SR8) gives the claimed upper rank exponent.

## 4. Scope

These constructions require large sign cancellation. For a nonnegative symbol of a positive contraction, $\int |f|d\mu=p_0\le1$ and (SM2) already controls the longer scale. For arbitrary signed symbols, the clock thresholds in (SR11) meet the boundary of the shorter scale exactly, and the leading rank cost there agrees with (SR1) under the stated growth condition.

The v4 expression (C.11) includes ordered products. Nothing here identifies a classical sublevel set with a spectral projection. These comparisons do not settle (5.48c).
