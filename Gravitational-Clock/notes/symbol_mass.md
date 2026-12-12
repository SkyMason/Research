# How much of a positive clock measurement must come from large classical readings?

In this note an operator $A$ is positive when its quadratic form is nonnegative. Its real Weyl symbol $f$ can have either sign. Put $f_+=\max(f,0)$. Fix the incoming Gaussian Wigner probability $\mu$ and the nonlinear **classical** clock $U$ before ordering. We prove two necessary conditions for a positive measurement with nonvanishing vacuum probability. The symbol need not be a function of $U$.

* Let $N$ be the radial cutoff and $M=(L+1)^2$ the angular count. If $NM\to\infty$ and $\log(1+R)=o(NM)$, then the integral of $f_+$ on $U>R$ is at least half the vacuum probability up to an error tending to zero. No uniform bound on $\int|f|d\mu$ is required.
* With a uniform bound on this integral, the same conclusion holds as $N M\to\infty$ throughout $\log(1+R)=o(N^2 M)$. This includes nonnegative symbols. An oscillator classification explains the factor one half and sharpness.

The cutoff operators can vary arbitrarily subject to the conditions below. In particular the theorem does **not** assume finite rank. It constrains a proposed Weyl representation of the ordered spectral filters of [v4 (5.4)–(5.12)](https://arxiv.org/pdf/2611.34924v4). It does not derive such symbols or decide whether the actual windows are nonempty.

## 1. A high radial sector and the two estimates

Work at fixed regular corner within the positive density bounds of [the direct clock estimates](clock-filter.md). Use both polarizations with the ordinary reflected cosines $0\le n\le N$, $N\ge1$, and real spherical harmonics through degree $L$. The centered product vacuum $\Omega$ has positive fixed position widths at $n=0$ and position variance $1/(2s_A n)$ at $n>0$, where $s_A=A_{\rm area}/(4G_N\hbar)$ for total area $A_{\rm area}$. This note allows constant-factor changes of the variances preserving equal widths across angular labels within each polarization and radial index. Here $A$ denotes an operator. Write

$$
   x_i=q_i/(\sqrt2\,\Delta q_i),\qquad
   \xi_i=\sqrt2\,\Delta q_i\,p_i/\hbar,\qquad s_i=x_i^2+\xi_i^2 .
$$

The vacuum probability $\mu$ is the product of $\pi^{-1}e^{-s_i}dx_i\,d\xi_i$. The set $\mathcal I$ consists of all first-polarization labels with $\lceil N/2\rceil\le n\le N$, including **every** retained angle. Put

$$
       d=|\mathcal I|\ge NM/2,\qquad S=\sum_{i\in\mathcal I}s_i,\qquad Y=S/d .
$$

We use the following pointwise estimate from the actual classical reconstruction.

$$
            S\le \frac C N \log\!\big(e(N+1)(1+U)\big).
                                                                    \tag{SM1}
$$

Indeed $S\le C N^{-1}\sum_{\mathcal I}(n^2 q_i^2+p_i^2)$. By Parseval the sum is bounded by the integrated initial energy in (4)–(5) of [the direct clock estimates](clock-filter.md). In brief (C.25) controls that energy at each angle by $C X_y(1)$. The velocity estimate (C.26) leaves a terminal interval with $\int e^{X_y(v)}dv\ge c e^{X_y(1)/2}/(N+1)$. Integrate over the sphere and apply Jensen to obtain (SM1).

Let $A=\operatorname{Op}^W_\hbar(f)$ be a positive contraction on the retained oscillator space. Assume the pairing with Schwartz cross-Wigner tests agrees with integration against a real function $f$, including the Schwartz tests below, and $\int|f|d\mu<\infty$ separately at each cutoff. For example, a function defining the Weyl distribution by absolutely convergent Schwartz pairings suffices. Conditions on a projected system must be imposed on the operator before further compression. Define

$$
       p_0=\langle\Omega,A\Omega\rangle=\int f\,d\mu,\qquad
       p_1=\frac1d\sum_{i\in\mathcal I}
                  \langle 1_i,A1_i\rangle ,
$$

where the other modes are vacuum in each $1_i$. The one-excitation formula gives $\int fY\,d\mu=(p_0+p_1)/2$.

**Theorem 1.** Along any sequence of the above data,

$$
      \liminf\left(\int_{\{U>R\}} f_+\,d\mu - \frac{p_0+p_1}2\right)\ge0
                                                                    \tag{SM2}
$$

under either of the following conditions.

1. $NM\to\infty$ and $\log(1+R)=o(NM)$.
2. $NM\to\infty$, $\log(1+R)=o(N^2 M)$ and $\sup\int|f|\,d\mu<\infty$.

All bounds are uniform in the corner band. Multiplying an operator and symbol by a fixed positive constant allows any common operator-norm bound. The quantitative term $p_1/2$ can be retained even if the probability is to be estimated using only the vacuum.

The argument in 1 uses trace norms of auxiliary operators. It does not use an interchange of Weyl quantization and multiplication.

**Quantitative form.** For $NM\to\infty$ put $D_R=(p_0+p_1)/2-\int_{U>R} f_+\,d\mu$. With constants depending only on the fixed bands and parameters, one has both bounds

$$
  \begin{aligned}
     \limsup D_R&\le C\limsup\frac{\log(e NM(1+R))}{NM},\\
     \limsup D_R&\le C\limsup\frac{\log(e(N+1)(1+R))}{N^2 M}
                                                    \int f_+d\mu .
  \end{aligned}                                                    \tag{SM2a}
$$

The linear order in the first line for $\log R=\kappa NM$ and small fixed $\kappa>0$ is optimal by [the two-polarization construction](symbol_dual.md). See also [the rank cost](symbol_rank.md).

## 2. Bounded tests of the average oscillator radius

Use the vacuum Wigner density multiplied by a test $h(Y)$ as a Wigner function of a trace-class operator $B_h$, with vacuum projections on modes outside $\mathcal I$. Thus

$$
                           \int f h(Y)d\mu=\operatorname{Tr}(A B_h)
                                                                    \tag{SM3}
$$

for the Schwartz kernels used below. Equality follows from the Schwartz Weyl pairing, or expansion of the test kernel in the Hermite basis with rapid coefficients. For $h_t(Y)=e^{-tY}$ with $t\ge0$ the Gaussian formula (1)–(2) of [the detector analysis](detectors.md) gives

$$
       B_{h_t}=(1-r)^d(-r)^{\mathcal N},\qquad
       r=\frac{t}{2d+t},\qquad
       \mathcal N=\sum_{i\in\mathcal I}\hat n_i ,
                                                                    \tag{SM4}
$$

suppressing the exterior vacuum projections. This operator has trace norm one. If $b_n$ is the eigenvalue in degree $n$ multiplied by its multiplicity, its generating function is

$$
             \sum_{n\ge0} b_n z^n=
             \left(1+\frac{t(1+z)}{2d}\right)^{-d}.
                                                                    \tag{SM5}
$$

For $h(Y)=Y e^{-tY}$, differentiating negatively in $t$ gives the series for

$$
          \frac{1+z}{2}
                \left(1+\frac{t(1+z)}{2d}\right)^{-d-1}.
$$

For fixed $t$ these series converge as $d\to\infty$ absolutely in coefficient $\ell^1$ to the series of $h((1+z)/2)$. Indeed there is uniform convergence on any fixed larger disk once $d$ is large, then apply Cauchy estimates. The same holds at $t=0$, where $B_Y$ has normalized degree weights $1/2,1/2$ on degrees zero and one. This is a trace-norm estimate even for $A$ with no particle symmetry, since the test is scalar on each degree.

For every $\varepsilon>0$ there is a **finite** real combination

$$
                      g(Y)=Y\sum_{l=1}^K a_l e^{-t_lY},\quad t_l>0,
                                                                    \tag{SM6}
$$

with $0\le g(Y)\le1$ on the nonnegative real line and

$$
                        \limsup_{d\to\infty}\|B_g-B_Y\|_1
                                      \le\varepsilon .              \tag{SM7}
$$

Here are details of the approximation, needed for control of signed symbols. Choose $a>1$ as close to one as desired. Use a complex disk $|z|\le1+\delta$ with $|y|=|(1+z)/2|\le 1+\delta/2<a$. For $\tau>0$ sufficiently small,

$$
     \left|\frac{1-e^{-\tau y}}{1-e^{-\tau a}}\right|<\theta<1
$$

on that disk. Consider the function of $Y$

$$
        Y e^{-\tau Y}
           \exp\left[-\left(\frac{1-e^{-\tau Y}}{1-e^{-\tau a}}\right)^k\right].
$$

As $k$ grows it converges to $y e^{-\tau y}$ on the complex disk after substitution. On the real axis it is nonnegative and bounded by $a+\eta$ for any chosen $\eta>0$ once $k$ is large. Indeed for $Y\le a+\eta$ this is immediate. Above that interval the ratio exceeds one by a fixed amount, while $Y e^{-\tau Y}$ is bounded. Replace the last exponential by an even Taylor partial sum in its nonnegative real argument with negative sign. Such a polynomial is positive there by the remainder sign. For fixed $\tau,k,a$ the argument is bounded both on the real half-line and the complex disk. The replacement can therefore cost at most $\eta$ in the uniform bounds and arbitrarily little on the disk. This gives (SM6) after division by $a+2\eta$.

For precision in choosing parameters, first make $1-1/a$ small, then fix the disk, then take $\eta,\tau$ small. Before division, the coefficient $\ell^1$ errors in approximating $y$ on this now fixed disk are arbitrarily small, by Cauchy estimates. The scalar division costs at most $|1-1/(a+2\eta)|$ times the coefficient norm of $y$, namely one. Equations (SM4)–(SM5) now give (SM7). All coefficients in (SM6) can be very large. They are fixed **before** taking $d\to\infty$.

We will also use $q(Y)=\sum_l a_l e^{-t_lY}$. The same approximation without the prefactor $Y$ gives $\|q((1+z)/2)-1\|_{\ell^1}\le\varepsilon$ for the Taylor coefficients. There is no division by a function vanishing at $z=-1$ in that approximation. We can ensure $0\le q(Y)\le1$ on the whole nonnegative axis by requiring the even Taylor replacement of the exponential to have absolute error at most $\eta$ there before the final division.

## 3. Removing an actual interval of low readings

Write $B=NM$. Fix $n\in[\lceil N/2\rceil,N]$ and a point $y$. Use the **normalized** angular evaluation direction $u_y=(Y_{\ell m}(y))_{\ell\le L}/\sqrt{M/(4\pi)}$ in that radial channel of the first polarization. It is a unit vector by the addition theorem. Define $s_{n,y}$ as the squared standardized radius of that one oscillator. Since the widths are the same for all angular labels at this $n$, simultaneous orthogonal changes of angular coordinates in position and momentum preserve the Gaussian and the total $S$. Orthogonality of the harmonics gives

$$
    \frac1{|\mathcal I_N|}\sum_{n\in\mathcal I_N}\int s_{n,y}\,d\sigma(y)=Y,
       \qquad d\sigma=d\Omega/(4\pi),\qquad
       \mathcal I_N=\{\lceil N/2\rceil,\ldots,N\}.
                                                                    \tag{SM8a}
$$

Indeed $\int u_y u_y^\top d\sigma(y)=I_M/M$.

The key point is a bound **before** the angular average. Write

$$
            E_1(y)=\sum_{n=1}^N
                      (n^2 |Q^1_n(y)|^2+|P_{1n}(y)|^2).
$$

Equation (5) of [the direct clock estimates](clock-filter.md) gives $\int e^{cE_1(y)}d\sigma(y)\le C(N+1)(1+R)$ on $U\le R$.
This nonnegative $E_1$ is a spherical polynomial of degree at most $2L$. On each great circle every Fourier coefficient is bounded by its global maximum, so differentiating gives a gradient bound $C(L+1)^2\max E_1$. Thus the function stays at least half its maximum on a cap of relative area at least $c M^{-2}$. This also holds for $L=0$. Consequently $\sup_y E_1(y)\le C\log(eB(1+R))$. At each $y$ the physical coefficients are $\sqrt{M/(4\pi)}$ times the normalized evaluation pair. Using the widths again gives

$$
        U\le R\quad\Longrightarrow\quad
        s_{n,y}\le C E_1(y)/(NM)
                  \le C'\log(eB(1+R))/B=:\eta_B\longrightarrow0 .
                                                                    \tag{SM8b}
$$

Choose a smooth $\chi$ on $[0,\infty)$, one on $[0,1]$, zero on $[2,\infty)$ and between zero and one. In the first factor of (SM6) replace $Y$ by

$$
           \frac1{|\mathcal I_N|}\sum_{n\in\mathcal I_N}
              \int s_{n,y}(1-\chi(s_{n,y}/\eta_B))d\sigma(y).
                                                                    \tag{SM8}
$$

The resulting function $\tilde g$ still takes values in $[0,1]$ since the second factor of (SM6) is nonnegative. It vanishes identically on $U\le R$ by (SM8b). We claim

$$
                        \|B_g-B_{\tilde g}\|_1=o(1).                \tag{SM9}
$$

For each omitted term, rotate this one evaluation direction onto a coordinate axis $i$. No common rotation at different angles is needed. All factors other than site $i$ are independent Gaussian factors with trace norm one by (SM4), using $t_l/d$ as the coefficient of each $s_j$. At the remaining site the symbol of the test operator is

$$
                     2s e^{-(1+t_l/d)s}\chi(s/\eta_B).
$$

Its trace norm is $O(\eta_B)$ uniformly in $d$, for fixed $t_l$. To see this, use the following elementary rescaling. The Weyl operator with symbol $b(x,p)=c\,b_0((x,p)/\sqrt\eta)$ in one normalized pair satisfies

$$
           \|\operatorname{Op}_1^W(b)\|_1\le C|c|,\qquad 0<\eta\le1,
                                                                    \tag{SM10}
$$

for a bounded family of compactly supported smooth $b_0$. Indeed factor on the left by $(1+\eta\hat n)^{-1}$ and on the right by $(1+\eta\hat n)\operatorname{Op}(b)$. The first factor has Hilbert–Schmidt norm $O(\eta^{-1/2})$. The second has Hilbert–Schmidt norm $O(|c|\sqrt\eta)$ by Weyl Plancherel, since applying $\hat n$ on the left costs at most two phase derivatives and polynomial coefficients of degree at most two, compensated by $\eta$. Our symbol uses $c=\eta_B$ with uniformly bounded rescaled seminorms. This proves (SM9) after averaging over $n,y$ and summing the fixed finite coefficients. The averages at fixed cutoff preserve Schwartz kernels by compactness of the rotation group and smooth dependence of the tests on the direction.

It follows that

$$
       \int_{U>R} f_+d\mu\ \ge\ \int f\tilde g\,d\mu
                  \ \ge\ \tfrac12(p_0+p_1)-\varepsilon-o(1).
$$

Let $\varepsilon\downarrow0$. This proves the first version of (SM2). In particular fast growth of positive and negative symbol weights at the small readings cannot simulate a positive measurement of nonvanishing vacuum weight at that scale.

To see the first line of (SM2a), it suffices to consider $\eta_B\le1$ in (SM8b), without requiring convergence to zero. If the limsup of $\eta_B$ is at least one use $D_R\le1$. For each omitted direction, first replace $e^{-(1+t_l/d)s}$ at the selected site by $e^{-s}$. The trace-norm cost at that site is at most $C_l\eta_B^2/d$ by (SM10), factoring $1-e^{-t_ls/d}$ on $s\le 2\eta_B$ in the rescaled smooth symbol. Thus for the fixed combination we lose $o(1)$ uniformly in the direction. The one-site operator of norm at most $C\eta_B$ in trace class now factors out of the sum. On the remaining $d-1$ modes the combined trace norm tends to the coefficient $\ell^1$ norm of $q((1+z)/2)$, at most $1+\varepsilon$. Indeed in (SM5) just replace the outer power $-d$ by $-(d-1)$ and keep $2d$ in the denominator. Averaging, using (SM7) and sending $\varepsilon$ to zero gives the desired bound with a fixed constant.

## 4. The longer scale and its sharpness

For case 2 the proof is shorter. By (SM1),

$$
    U\le R \quad\Longrightarrow\quad Y\le
       \frac{C\log(e(N+1)(1+R))}{N^2 M}=:\delta_B\to0 .
$$

For fixed $\varepsilon$ use (SM6) as is. On $U\le R$ its value is at most $\delta_B$ since $q(Y)\le1$. Thus

$$
     \int_{U>R} f_+d\mu\ge \int f g(Y)d\mu -
                      \delta_B\int f_+d\mu .
$$

Use (SM7) and let $\varepsilon\downarrow0$. The calculation does not need $\delta_B\to0$ for the inequality itself, giving the second line of (SM2a). In fact case 2 only requires $\delta_B\int f_+d\mu\to0$.

**Sharpness at the actual classical clock.** Write $b=2(N+1)M$ for the number of *all* radiation oscillators. Take

$$
     A_b=\frac{I+(-r_b)^{\mathcal N_{\rm all}}}{2},
      \qquad 0<r_b<1,\qquad 1-r_b\le e^{-b} .
$$

These are positive contractions with $p_0=1$, $p_1=(1-r_b)/2$. Their ordinary symbols are nonnegative by (SM4). The symbol times $\mu$ is half the vacuum probability plus half the product Gaussian with every single-site mean of $s_i$ equal to $(1-r_b)/2$. Under the second probability all $|x_i|,|\xi_i|\le b^{-5}$ with probability tending to one, by Markov and a union bound. Then the positions, their first derivatives and the momenta converge uniformly to zero, since the retained harmonic suprema, widths, inverse widths and cosine derivatives have polynomial growth with respective bounds $C\sqrt M,C,C\sqrt N,C(N+1)$ and there are $b$ modes. Equations (A.45)–(A.47) give $U\to U_0=(1-\epsilon)\int w/\int\sqrt w$, with both integrals in $d\Omega$. Under the ordinary vacuum law $Y\to1$ by independence, so (SM1) forces $U$ above each fixed $R$ with probability tending to one. For every fixed $R>U_0$ the left integral of (SM2) thus tends to $1/2$. This example uses the same classical reconstruction to classify sample points. Its positive operator is a comparison operator, with no assertion that it is a spectral clock filter.

The same test with $I$ in place of $A_b$ gives the other endpoint $p_0=p_1=1$ with high-reading integral tending to one. Convex combinations and multiplication by constants in $[0,1]$ show sharpness for all $0\le p_1\le p_0\le1$ as limiting values.

## 5. Classification of the bounded total variation case

There is a precise connection between radial symbol distributions and quantum occupation tests. It uses just the chosen $d$ oscillators, the Gaussian vacuum on all other modes and $d\to\infty$. Suppose $\int|f|d\mu$ is uniformly bounded and $0\le A\le I$. For $n\ge0$ let $p_n$ denote the average diagonal of $A$ on total degree $n$ in these $d$ modes, with vacuum on all others. Push $f\,d\mu$ forward under $Y$ and take subsequential weak limits on $[0,\infty]$, extracting further so that each $p_n\to c_n$.

**Theorem 2.** Every such limit $\nu$ is a finite real signed measure supported on $[0,1]$, and

$$
                   \int_0^1(2y-1)^n\,d\nu(y)=c_n
                               \quad(n\ge0).                       \tag{SM11}
$$

Conversely every finite signed measure on $[0,1]$ whose displayed moments are in $[0,1]$ occurs for positive contractions with real smooth symbols. Positive measures can be obtained with nonnegative symbols.

**Proof.** Compactness and the extractions use the uniform variation bound and countability of the occupation indices. Equations (SM3)–(SM5) give, for any real $t>0$,

$$
        \int e^{-t y}d\nu(y)=e^{-t/2}
                    \sum_{n\ge0}c_n\frac{(-t/2)^n}{n!}.
                                                                    \tag{SM12}
$$

Taking $t\downarrow0$ shows that the finite part of $\nu$ has mass $c_0$, which is also the full signed mass. Thus there is no atom at infinity. To see that there is no support beyond one even in the signed case, put $x=2y-1$, so $x\ge -1$. For real $u>1$ integrate (SM12) at $t=2v$ against $e^{-(u-1)v}dv$ on $v>0$. Fubini and the series bound give

$$
               \int \frac{d\nu(y)}{u+2y-1}
                     =\sum_{n\ge0}(-1)^n c_n u^{-n-1}.             \tag{SM13}
$$

The right side is analytic for $|u|>1$ and real on either real ray there. The left side extends to the upper half-plane. By analytic continuation they agree on the upper half-plane outside that disk. In particular the negative imaginary part at $u=-v+i\eta$ tends to zero uniformly on each compact subinterval $1<v<\infty$. On the left this is the Poisson kernel $\eta/((2y-1-v)^2+\eta^2)$ integrated against $\nu$. Pair with a continuous test of compact support in $v>1$ and take $\eta\downarrow0$. The approximate identity, of mass $\pi$, gives zero integral of that test against the law of $x$. This proves the support claim. Expansion in $u^{-1}$ now yields (SM11).

Conversely let $0<\lambda_d<1$ tend to one. Use the diagonal operator with value $\lambda_d^n c_n$ on degree $n$ and identity on all spectators. It is a positive contraction. Its symbol on the active oscillators is

$$
         f_d=\int\prod_{i=1}^d
          \frac{2}{1+z}
                \exp\left[-\frac{1-z}{1+z}s_i\right]\,d\nu(y),
                            \qquad z=\lambda_d(2y-1).
$$

This is smooth and Schwartz on the active phase space for fixed $d$ by the strict bound $|z|\le\lambda_d$. The one-mode Gaussian formula gives exactly the stated operator. Under each product component times $\mu$, $Y$ has mean $(1+z)/2$ and variance $(1+z)^2/(4d)$. These means tend to $y$ uniformly and the variances to zero. Integration against the finite signed measure proves the asserted limit and bounds the variation by $\|\nu\|_{\rm TV}$. This finishes the classification.

If $\operatorname{rank}A$ is uniformly bounded, all $c_n$ for $n\ge1$ vanish since $\dim\operatorname{Sym}^n(\mathbb C^d)\to\infty$. The only possible limit is $c_0\delta_{1/2}$, by polynomial approximation. In this case even the bound in (SM2) improves to $p_0$ in case 2 with uniformly bounded variation. Indeed test a continuous function between zero and one supported away from zero and equal to one at $1/2$, and use (SM1). The same conclusion holds for $\operatorname{Tr}A=o(d)$. Compare [the symbol concentration bound](detectors.md), which instead constrains the full Gaussian $L^2$ norm.
