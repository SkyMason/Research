# The exact scale for vanishing positive symbol weight at large classical readings

Consider the nonlinear classical clock $U$ before ordering, with the two reflected polarizations and all retained cosines and harmonics of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), §4.4 and (5.13), (A.44)–(A.47). For a **positive contraction** with signed Weyl symbol $f$, can the positive part $f_+=\max(f,0)$ have vanishing vacuum integral at classical readings $U>R$ while the vacuum probability stays nonzero?

The answer depends on the excess of $\log(1+R)$ over the mode count. In the notation

$$
      M=(L+1)^2,\qquad B=NM,\qquad b=2(N+1)M,\qquad
      \Lambda=\sqrt{M\log(eN)},\qquad
      d_R=\frac1\Lambda\log\!\left(1+\frac{\log(1+R)}{B}\right),
      \tag{SN1}
$$

it is possible **if and only if $d_R\to\infty$**. Here $N\ge1$ and $B\to\infty$, allowing either cutoff to stay fixed. The answer concerns arbitrary positive contractions under the symbol assumptions below. No restriction on their rank or uniform bound on $\int |f|\,d\mu$ is required. The existence proof even gives finite-rank positive contractions approaching the vacuum projector in operator norm.

The lower bound uses a pair of localized field amplitudes, including the exponential coupling $e^{2Q^1}|(Q^2)'|^2$. It retains the factor $N$ from concentrating the radial derivative on intervals of length comparable to $1/N$. This matters when $M$ grows slowly or stays fixed. The precise logic is about possible Weyl representations. The spectral exponentials and projections of (5.4)–(5.12) have not been identified with any of the comparison operators.

## 1. Setting and theorem

Fix $0<\epsilon<1$, $G_N,\hbar>0$, physical area $A_{\rm area}>0$ and $D=(1-\epsilon)/2$. At a fixed corner use $0<w_-\le w(y)=\rho_S(y)^2\le w_+$ with $\int w\,d\Omega=A_{\rm area}$ on the unit sphere of mass $4\pi$. All constants may be taken uniformly in this band. Use the orthonormal radial basis

$$
       e_0=D^{-1/2},\qquad e_j(r)=\sqrt{2/D}\cos(\pi j r/D),
           \quad 1\le j\le N ,
$$

and all real orthonormal spherical harmonics up to degree $L$. The position and momentum fields $Q^\gamma,P_\gamma$, $\gamma=1,2$, use the respective coefficients in this product basis. At each of the $b$ oscillator sites $i$ put

$$
    x_i=q_i/(\sqrt2\,\Delta q_i),\qquad
    \xi_i=\sqrt2\,\Delta q_i\,p_i/\hbar,\qquad s_i=x_i^2+\xi_i^2 .
$$

The centered vacuum $\Omega$ has Wigner probability $\mu$ equal to the product of $\pi^{-1}e^{-s_i}dx_i\,d\xi_i$. The position variances $(\Delta q_i)^2$ are bounded above and below by fixed positive multiples of $1/(1+j)$ at radial index $j$, including $j=0$. This includes the widths $1/(2s_A j)$ for $j\ge1$ with $s_A=A_{\rm area}/(4G_N\hbar)$.

Use the reconstructed metric coordinate $z_y(v)$ and the reading, in fixed units,

$$
    X_y(v)=\tfrac14\int_\epsilon^v s |z'_y(s)|_g^2\,ds,\qquad
    U=\frac{\int w(y)\int_\epsilon^1 e^{X_y(v)}dv\,d\Omega}
             {\int\sqrt w\,d\Omega}.
$$

For an operator $A$ on the retained radiation modes assume $0\le A\le I$, with a real function symbol $f$ implementing the Schwartz Weyl pairings by integration. In particular use the pairings with the vacuum and the smooth tests below, and require $\int |f|\,d\mu<\infty$ at each cutoff. Define $p_0=\langle\Omega,A\Omega\rangle=\int f\,d\mu$. All functions and operators may vary with the cutoff.

**Theorem.** For any fixed $0<p\le1$ and $\kappa\ge0$, along every sequence $B\to\infty$,

$$
   \begin{gathered}
      p_0\ge p,\qquad \log(1+R)\le B\exp(\kappa\Lambda)
         \quad\Longrightarrow\quad
      \liminf\int_{U>R} f_+\,d\mu
                         \ \ge\ c p^\nu e^{-C(1+\kappa)^2}>0 .
   \end{gathered}
   \tag{SN2}
$$

Here $c,C,\nu>0$ depend only on the fixed data and comparison bounds on the widths. Conversely for any sequence $R\ge0$ with $d_R\to\infty$, there are finite-rank positive contractions $A$ with real Schwartz symbols and

$$
 p_0=1,\qquad
 \|A-P_\Omega\|\to0,\qquad
 \int_{U>R}|f|\,d\mu\to0,\qquad
 \log\operatorname{rank} A\le(1+o(1))\,b\log b .
 \tag{SN3}
$$

Here $P_\Omega$ projects onto the retained vacuum. If $d_R$ does not tend to infinity, some subsequence satisfies the hypothesis on $R$ in (SN2) with a finite $\kappa$. Thus (SN2) and (SN3) give the asserted necessary and sufficient criterion for existence with $\liminf p_0>0$ and vanishing positive weight. The statement with vanishing absolute weight has the same criterion.

### Classical energy comparisons

Write $E(y)$ for the initial energy

$$
      E(y)=\int_0^D
        \left(|(Q^1)'|^2+P_1^2+
                  e^{2Q^1}|(Q^2)'|^2+e^{-2Q^1}P_2^2\right)dr ,
$$

with primes denoting radial derivatives. We use

$$
      \int E(y)\,d\Omega\le C\log(e(N+1)(1+U)),\qquad
      \log(1+U)\le C(1+\sup_y E(y)).
      \tag{SN4}
$$

For details see (4)–(5) of [the direct clock estimates](clock-filter.md). Here is the derivation. In the reflected triangle the lower bound $X_y(1)\ge c E(y)$ is (C.25), with $16\pi G_N/(\epsilon^2 w(y))$ bounded above and below. Equation (C.26) gives $\sup_v\partial_v X_y\le C(N+1)X_y(1)e^{C\sqrt{X_y(1)}}$. To recover this estimate, the oscillation of $Q^1$ about its radial mean is bounded by $C\sqrt{X_y(1)}$. The normalized sine and cosine lists bound the sup norm of each unweighted derivative or momentum by $C\sqrt{N+1}$ times its radial $L^2$ norm. Removing and restoring $e^{\pm Q^1}$ costs at most $e^{C\sqrt{X_y(1)}}$ since the mean cancels. Equations (A.45b) and (A.47) carry that bound to the metric speeds on the axes. A terminal interval with $X_y(v)\ge X_y(1)-1$ now yields $\int_\epsilon^1 e^{X_y(v)}dv\ge c\,e^{X_y(1)/2}/(N+1)$. Integrate over angle and use Jensen to obtain the first estimate.

For the upper bound let $w_\triangle=1-r-l$ and $Z$ be the triangle solution of (A.44). From (A.46) one obtains

$$
       \partial_l|Z_r|_g^2+\partial_r|Z_l|_g^2
                  =2|Z_r+Z_l|_g^2/w_\triangle\ge0 .
$$

Thus the sum of the two axis integrals of the squared speeds is bounded by the diagonal flux. The sum and difference of $Z_r,Z_l$ there are fixed by (A.45b) and the radial derivative of $Q$. Reflection gives two copies of the same initial energy up to bounded factors, so $X_y(1)\le C E(y)$ and the second bound follows.

## 2. Two large amplitudes on a small region

Write $u=\pi r/D$, and take a point $\zeta=(u_0,y_0)$ with $\pi/4\le u_0\le3\pi/4$. Use the two linear functionals of the standardized **position** vector

$$
       F_1=Q^1,\qquad F_2=(Q^2)',\qquad
       V_1=\Lambda,\qquad V_2=N\sqrt M .
$$

At $\zeta$ the Euclidean norms of their coefficient vectors are bounded above and below by fixed positive multiples of $V_i$. Indeed the angular sum of squares is $M/(4\pi)$ and the remaining squared norms are comparable to

$$
       1+\sum_{j=1}^N\frac{\cos^2(j u_0)}j\asymp\log(eN),
       \qquad
       \sum_{j=1}^N j\sin^2(j u_0)\asymp N^2 .
$$

Use the double-angle formulas and summation by parts with uniformly bounded geometric sums at $2u_0$. For the second estimate this gives an $O(N)$ error in the sum, and the first radial term supplies the lower bound for bounded $N$. The two vectors are orthogonal since the polarizations differ. Denote the unit vectors by $v_1(\zeta),v_2(\zeta)$.

### A bound on derivatives in a basis adapted to the point

Rotate longitude and latitude so $y_0$ lies at the center of a chart with latitude zero. Use coordinates $(u,\theta,\varphi)$, with angular coordinates centered at this point. Spherical polynomials of degree $L$ are trigonometric polynomials of degree at most $L$ separately in these two coordinates. For a multi-index $\alpha=(j,k,l)$ of sum $m$, the coefficient vector of $\partial^\alpha F_i$ at $\zeta$ has Euclidean norm at most

$$
                   C^{m+1} V_i N^j (L+1)^{k+l}.
                   \tag{SN5}
$$

In fact the upper bounds on the two undifferentiated coefficient norms hold on the whole product of radial and angular circles. For each scalar contraction with a unit vector use the trigonometric derivative bound $C d$ times the sup norm for degree $d\ge1$, and iterate. For this bound multiply the trigonometric polynomial by $e^{idu}$ to obtain an ordinary polynomial of degree at most $2d$ on the unit circle. Outside it use the reversed polynomial to bound the growth by the radius to power $2d$, then use Cauchy's derivative estimate at radius $1/d$ about each point of the unit circle. Constant angular functions have zero derivative, as required.

Construct a real orthonormal basis of the position labels, first $v_1,v_2$, then by Gram–Schmidt on the derivative vectors of both fields at $\zeta$ in increasing total order, skipping dependent vectors. Complete arbitrarily if needed. Use the same orthogonal rotation on momenta, a canonical change preserving the vacuum. Write $x_i,\xi_i,s_i$ in this rotated basis for the next estimates. A derivative of order $m$ uses only the first $\min(b,2\binom{m+3}{3})$ coordinates.

For a parameter $d\ge1$, impose

$$
     x_1,x_2\ge (1-1/\sqrt2)d,\qquad
     \sqrt{s_i}\le 4 d i\quad(1\le i\le b).
     \tag{SN6}
$$

The Euclidean length of the position vector on the first $2\binom{m+3}{3}$ available coordinates is then at most $C d (m+1)^5$. This and (SN5) bound every derivative at the center on the data in (SN6). On the rectangle

$$
           |u-u_0|\le\delta/N,\qquad
                |\theta|,|\varphi|\le\delta/(L+1),
$$

the Taylor series of each $F_i$ therefore differs from its central value by at most

$$
          C d V_i\sum_{m\ge1}(m+1)^5(3C\delta)^m/m!
                          \le C' \delta\,d V_i
$$

for $0<\delta\le1$. The Taylor series are exact, since the trigonometric polynomials are entire in all three variables. Choose a small fixed $\delta>0$. Both $F_i$ are then at least $c d V_i$ throughout the rectangle by (SN6) and the lower bounds at its center. In particular the term $e^{2Q^1}|(Q^2)'|^2$ gives

$$
            \int E\,d\Omega
                \ \ge\ \frac{c}{NM}(d^2 N^2 M)e^{c d\Lambda}
                \ =\ c d^2 N e^{c d\Lambda}.
                \tag{SN7}
$$

The measure factor follows from the radial width and the angular area density bounded below in the chosen chart.

It follows from (SN4) that (SN6) implies $U>R$ whenever $\log(1+R)\le B\exp(\kappa\Lambda)$ and $d\ge C_*(1+\kappa)$, with a fixed sufficiently large $C_*$. Indeed $\log M\le C\Lambda$ and $1+\log(N+1)\le C N$. This conclusion uses no upper bounds on the other energy terms. The derivative-adapted choice of basis lets the restrictions on later positions become progressively weaker while retaining a region of volume comparable to $1/(NM)$.

## 3. Testing signed symbols on those regions

The classical region alone cannot be used as an event of a joint quantum measurement. Instead we use an explicit Wigner test and bound its trace-norm error before pairing with $A$.

In each of the first two rotated modes use the unit vector

$$
   \psi_d(x)=(\pi h)^{-1/4}e^{-(x-d)^2/(2h)},
       \qquad h=1/4,\qquad
   W_d(x,\xi)=\pi^{-1}e^{-T_d},\qquad
   T_d=4(x-d)^2+\xi^2/4 .
$$

Here $W_d$ is its Wigner density by a Gaussian integral. On all other modes use the vacuum. Denote the resulting unit vector by $\Psi_\zeta$ in the original space. Its vacuum overlap is independent of $\zeta$ and equals

$$
        a_d=\langle\Omega,\Psi_\zeta\rangle
             =\frac{2\sqrt h}{1+h}e^{-d^2/(1+h)}
             =\tfrac45 e^{-4d^2/5}.
             \tag{SN8}
$$

Both active modes enter this amplitude. The vector is determined by $v_1,v_2$ alone.

### Smooth cutoffs with summable trace error

Use one smooth nonincreasing function with values in $[0,1]$, equal to one up to $-1$ and zero from zero onwards. Multiply each active Wigner density by this function of $T_d-2d^2$. At each spectator $i\ge3$ multiply the vacuum Wigner density by the same function of $s_i-2d^2i^2$. Take the product and call the resulting operator $H'_\zeta$. It need not be positive. Its Wigner density divided by the vacuum density is a smooth function $g_\zeta$ supported in (SN6). Indeed $T_d\le 2d^2$ gives $x\ge(1-1/\sqrt2)d$ and $s\le11 d^2$. On each active mode the density ratio is at most $e^{11d^2}$, and on each spectator at most one. Thus for the choices of $d,R$ after (SN7),

$$
         0\le g_\zeta\le e^{22d^2}1_{\{U>R\}}.
         \tag{SN9}
$$

The test is compactly supported and smooth at each finite cutoff.

Uniformly in resolution and point,

$$
        \left\|H'_\zeta-|\Psi_\zeta\rangle\langle\Psi_\zeta|\right\|_1
                       \le C(1+d)^C e^{-2d^2}.
                       \tag{SN10}
$$

Here is a verification. In one mode the operator of Wigner density $W$ has Weyl symbol $2\pi W$. Its trace norm is bounded by a constant times the sum of $L^2(dx\,d\xi)$ norms of $(1+s)\partial^\beta W$ for $|\beta|\le2$. Factor out $(1+\hat n)^{-1}$, which is Hilbert–Schmidt in one mode, then apply Weyl Plancherel to the remaining factor. Left multiplication by $1+\hat n$ uses only a quadratic polynomial and derivatives through order two, by the linear position and momentum kernel rules. For the omitted part of an active mode the differentiated expressions are bounded by a fixed polynomial in $1+d+\sqrt{T_d}$ times $e^{-T_d}$ on $T_d\ge2d^2-1$. Integrating in $(2(x-d),\xi/2)$ gives the right side of (SN10). For spectator $i$ the same proof gives error $C(1+di)^C e^{-2d^2i^2}$. Summing costs at most $C'(1+d)^{C'}e^{-2d^2}$. For a product of trace-norm-one operators with individual errors $e_i$, the trace-norm difference is at most $\prod_i(1+e_i)-1\le e^{\sum_i e_i}-1$ by expansion. This proves (SN10).

By the Schwartz pairing, positivity of the function $g_\zeta$, and contractivity of $A$,

$$
    e^{22d^2}\int_{U>R} f_+\,d\mu
     \ \ge\ \operatorname{Tr}(A H'_\zeta)
     \ \ge\ \langle\Psi_\zeta,A\Psi_\zeta\rangle
                       -C(1+d)^C e^{-2d^2}.
     \tag{SN11}
$$

### Controlling the mixed vacuum matrix elements

Let $\nu$ be the product of uniform probabilities on $[\pi/4,3\pi/4]$ and the sphere. Let $P_\zeta$ be the one-particle projection onto the complex span of $v_1(\zeta),v_2(\zeta)$. We have

$$
                   \int P_\zeta\,d\nu(\zeta)
                               \le C\Lambda^{-2}I .
                   \tag{SN12}
$$

To see this evaluate the quadratic form on any one-particle vector. For each $F_i$, remove the normalization using the lower coefficient norm $c V_i$, then enlarge the radial integral from the interior interval to the full $[0,\pi]$. Orthogonality of the angular and radial basis functions bounds the resulting squared norm by $C$ times the input norm squared for $F_1$, since the largest squared position width is bounded. For $F_2$ the differentiated cosines are sines, and the largest squared derivative coefficient is at most $C N$. After division by $V_i^2$, the sum costs $C/\Lambda^2+C/(NM)\le C'/\Lambda^2$. This works even if the comparable widths depend on the angular label.

Write $\Psi_\zeta=a_d\Omega+b_\zeta$. Each $b_\zeta$ has norm at most one and lies in the positive-degree Fock subspace of the two active modes, since all other modes are in the vacuum. In particular

$$
                        \left\|\int b_\zeta\,d\nu(\zeta)\right\|
                                    \le C/\Lambda .
                        \tag{SN13}
$$

Indeed in each degree $j\ge1$ the projection onto the active tensor space is the restriction of $P_\zeta^{\otimes j}$, bounded as a quadratic form by $P_\zeta\otimes I^{\otimes(j-1)}$ on the full tensor space. Integrate and use (SN12) on the first factor. The bound is uniform in $j$ and hence holds on the whole positive-degree direct sum. For a unit test vector $v$, bound $|\langle v,b_\zeta\rangle|$ by the norm of the active positive-degree projection of $v$ and apply Cauchy–Schwarz in $\nu$. This proves (SN13). All these vectors depend continuously on the two unit directions, by first restricting to finitely many degrees and then using the unchanged norm of the remaining tail. The arbitrary derivative-basis completion is absent from (SN13). We average only the rightmost expression in (SN11), which does not require measurable choices of that completion.

Because $A\ge0$, the $b_\zeta$ diagonal term is nonnegative. The mixed terms cost at most $C a_d\sqrt{p_0}/\Lambda$ after averaging, by (SN13) and $\|A\Omega\|^2\le p_0$. Thus

$$
    e^{22d^2}\int_{U>R} f_+\,d\mu
        \ \ge\ p_0 a_d^2-C a_d\sqrt{p_0}/\Lambda
                              -C(1+d)^C e^{-2d^2}.
        \tag{SN14}
$$

Choose $d=C_0(1+\kappa+\sqrt{\log(1/p)})$ with $C_0$ sufficiently large. This ensures the support conclusion of §2 and makes the last error at most $p a_d^2/4$, since $2-8/5>0$. At fixed $p,\kappa$ the middle error tends to zero as $B\to\infty$. Dividing by $e^{22d^2}$ gives (SN2). Neither the comparison nor the test bound uses a variation assumption on the sequence of symbols.

## 4. Construction once $d_R$ diverges

We give the matching construction, adapting the radial inversion and spectral truncation of [the rank estimate](symbol_rank.md), §§1–2. The bounds below allow the radial support of the test to grow arbitrarily slowly and do not restrict the relation of $M$ and $N$.

Put $S_b=\sum_{i=1}^b s_i$ in the original coordinates. On $S_b\le r+1$ with $r\ge1$ the angular addition theorem and the width bounds give

$$
 \begin{aligned}
      \sup |Q^1|&\le C\sqrt{r+1}\,\Lambda,\\
      \sup_y\int_0^D\sum_{\gamma=1}^2
          \left(|(Q^\gamma)'|^2+P_\gamma^2\right)dr_{\rm rad}
               &\le C(r+1)B .
 \end{aligned}
 \tag{SN15}
$$

Here $r$ is a support parameter and $r_{\rm rad}$ denotes the radial coordinate. For the first bound use the coefficient norm in §2 and Cauchy–Schwarz. For the second use radial Parseval first, then the squared angular evaluation norm $M/(4\pi)$ at each frequency, with maximum squared derivative and momentum coefficients $O(N)$. Thus (SN4) gives

$$
            \log(1+U)\le C(r+1)B e^{C\sqrt{r+1}\Lambda}.
            \tag{SN16}
$$

Take $r=\min(d_R,\log\log b)$ on the eventual tail where $r\ge1$. Then $r\to\infty$, and $\log(C(r+1))+C\sqrt{r+1}\Lambda=o(d_R\Lambda)$. Since $\log(1+R)=B(e^{d_R\Lambda}-1)$, the whole ball $S_b\le r+1$ is contained in $U\le R$ for all large cutoffs.

### A compactly supported symbol with a small operator error

Choose a smooth nonincreasing step $\chi$, equal to one up to zero and zero from one onwards, with derivatives bounded by

$$
                    \|\chi^{(j)}\|_\infty
                          \le (Cj\log^2(e+j))^j \quad (j\ge1).
$$

For instance convolve the downward step with the law of a sum of independent uniforms on $[0,a_i]$, $a_i=c/(i\log^2(e+i))$, $\sum_{i\ge1}a_i=1$. Differentiating each of the first $j$ factors once costs at most $\prod_{i\le j}2/a_i$ in total variation, and a further uniform convolution makes each derivative continuous. Define

$$
    h_r(s)=2e^{-2s}\chi(s-r),\qquad
    F=e^{S_b}(-1)^{b-1} h_r^{(b-1)}(S_b).
    \tag{SN17}
$$

The real symbol $F$ is supported in the indicated ball. Its operator $T$ is scalar on each total-occupation degree $n$, with eigenvalue

$$
              \lambda_n=(-1)^n\int_0^\infty h_r(s)L_n(2s)\,ds ,
              \tag{SN18}
$$

where $L_n$ is the ordinary Laguerre polynomial. Indeed the symbol is invariant under unitary mixing of the standardized oscillators. Individual phase rotations first give diagonality, then two-site rotations give equal entries on occupations differing by a one-quantum move, by differentiating on each finite degree. These moves connect the degree. This uses finite Weyl covariance, equivalently the covariance of displacements under unitary mixing of the creation operators. To test occupation $(n,0,\ldots,0)$, integrate $F\,d\mu$ on the other $b-1$ sites. The exponentials cancel, and each radial integral from zero to infinity removes one derivative with a minus sign. The remaining one-mode Hermite Wigner ratio is $(-1)^n L_n(2s)$ by the Gaussian generating function

$$
       \sum_{n\ge0} z^n\,\operatorname{symb}(|n\rangle\langle n|)
             = \frac{2}{1+z}\exp\!\left(-\frac{1-z}{1+z}s\right)
                         \qquad(|z|<1).
                         \tag{SN19}
$$

This formula follows by the one-dimensional Gaussian Weyl kernel, as in (1) of [the detector analysis](detectors.md). With $h_\infty=2e^{-2s}$ in (SN17) one gets the vacuum symbol $2^b e^{-S_b}$ exactly.

For use in the finite-rank correction we use the decay in (SR6).

$$
     |\lambda_n-1_{\{n=0\}}|\le C e^{-r}
          \exp\!\left(-\frac{c\sqrt n}{\sqrt{1+r}\log^2(e+n)}\right).
          \tag{SN20}
$$

Here are the details. The functions $\phi_n=e^{-s}L_n(2s)$ are bounded in absolute value by one by Cauchy–Schwarz in the Hermite Wigner integral. They satisfy $\mathcal L\phi_n=(2n+1)\phi_n$, where $\mathcal L v=-(s v')'+s v$. Test against $g=e^s(h_r-h_\infty)$ and integrate by parts $k$ times with $\mathcal L$. Boundary terms vanish since $g$ is zero near zero and decays exponentially at infinity. The resulting bound on the error is $(2n+1)^{-k}\|\mathcal L^k g\|_1$. On $s>r+1$ one has $\mathcal L^k g=g=-2e^{-s}$. On $[r,r+1]$ conjugating by $e^{-s}$ gives the differential operator $-s\partial_s^2+(2s-1)\partial_s+1$ on $e^s g$. For fixed $k\ge1$ set $H=C_0 k\log^2(e+k)$, with $C_0$ large. The norm $\max_{j\le 2k}H^{-j}\|\partial_s^j(e^s g)\|_\infty$ on this strip is at most two. Each application of the conjugated operator costs at most $C(1+r)H^2$ in this norm, reducing the number of derivatives by two, by Leibniz and $2k\le C H$. This gives the error bound

$$
        C e^{-r}\left(\frac{C(1+r)k^2\log^4(e+k)}{2n+1}\right)^k.
$$

Take $k=\lfloor c'\sqrt{n/(1+r)}/\log^2(e+n)\rfloor$ for a small fixed $c'$, using the direct $2e^{-r}$ bound when $k=0$. This proves (SN20).

### Positivity, exact vacuum probability and rank

With the constants of (SN20) choose

$$
         K=\lceil b^2\log^{12} b\rceil,\qquad
         t=\frac{c}{2\sqrt{K(1+r)}\log^2(e+K)},\qquad
         \delta=C e^{-r}.
$$

For $1\le n\le K$ one has $|\lambda_n|\le\delta e^{-tn}$. Also $\lambda_0\to1$. With $\mathcal N$ the total occupation, put

$$
          A=1_{\{\mathcal N\le K\}}\,
                   \frac{T+\delta e^{-t\mathcal N}}{\lambda_0+\delta}.
          \tag{SN21}
$$

For large $b$ the eigenvalues on degrees $1,\ldots,K$ lie between zero and $2\delta/(\lambda_0+\delta)<1$. The vacuum eigenvalue is exactly one, and $\|A-P_\Omega\|\to0$. The rank is at most $\binom{K+b}{b}\le(e(K+b)/b)^b$, as asserted in (SN3).

The discarded part of the numerator has Hilbert–Schmidt norm tending to zero. Indeed its squared norm is a sum over $n>K$ with multiplicity at most $(n+b)^b$. Both $tn$ and $\sqrt n/(\sqrt{1+r}\log^2(e+n))$, divided by $b\log(n+b)$, tend uniformly to infinity there. The ratios are eventually increasing and already diverge at $K$ because $r\le\log\log b$. Thus (SN20) and the thermal term absorb the multiplicity using just part of the exponential decay. The remaining bounds sum to zero in the limit, by comparison with the tail of $e^{-c' n^{1/3}}$ in (SN20) and a geometric sum $O((1+1/t)e^{-tK})$ for the thermal term.

For any Hilbert–Schmidt operator $J$ with symbol $f_J$, Weyl Plancherel and Cauchy–Schwarz give $\int |f_J|\,d\mu\le\|J\|_{\rm HS}$, because $(2\pi)^b\int(\pi^{-b}e^{-S_b})^2\,dx\,d\xi=1$. This transfers the discarded-tail estimate to the absolute symbol integral. Before truncation the thermal term has nonnegative symbol by (SN19) with integral $\delta$ against $\mu$. The other symbol $F$ vanishes on $U>R$ by (SN16). Hence

$$
                \int_{U>R}|f|\,d\mu\le
                        \frac{\delta+o(1)}{\lambda_0+\delta}\to0.
$$

The finite occupation matrices in (SN21) have Schwartz symbols. This finishes (SN3). Finitely many initial cutoffs can use the vacuum projector itself.

## 5. Sharp logarithmic order of the smallest possible weight

For fixed $0<p\le1$ let $\mathcal I_p(R)$ be the infimum of the integral in (SN2) on this finite regulator, subject to the same assumptions on the operator and symbol with $p_0\ge p$. The following bounds also hold for the infimum with absolute value in place of positive part. There are constants $c_*,c,C>0$ and $\kappa_0<\infty$ such that, for all sufficiently large $B$,

$$
 \begin{gathered}
       \log(1+R)=B e^{\kappa\Lambda},\qquad
              \kappa_0\le\kappa\le c_* \sqrt{\log B}
       \quad\Longrightarrow\quad
       e^{-C\kappa^2}\le\mathcal I_p(R)\le e^{-c\kappa^2}.
 \end{gathered}
 \tag{SN22}
$$

Thus the cost on the negative logarithmic scale is of order $\kappa^2$. The upper bound is realized as an inequality by finite-rank examples with the same rank estimate as in (SN3).

### A stronger estimate for the average of the mixed terms

To obtain the lower bound uniformly over this range, keep only the high radial frequencies of $F_1$ in the **first active direction**. Fix a small $\theta\in(0,1)$ and, for $N\ge N_0(\theta)$, omit $0\le j<N^\theta$. For smaller $N$ keep the original vector. The norm of the omitted position functional at any point is at most

$$
          C\sqrt{M(1+\theta\log N)}\le C'\sqrt\theta\,\Lambda
$$

by taking $N_0(\theta)\ge e^{1/\theta}$. The retained vector thus still has norm at least $c\Lambda$. Use its normalized direction first, then the unchanged normalized $F_2$ direction. Include the omitted position vector, when nonzero, as the third basis direction before proceeding to the derivative vectors of the **full** two fields. Orthogonality of the omitted vector to the two retained ones follows from their disjoint labels. The support in (SN6) controls its normalized coordinate by $12d$. Choose $\theta$ small enough to retain a lower bound $c' d\Lambda$ on the full $F_1$ at the center. This adds at most one direction to each derivative count. The rectangle proof, support and trace errors therefore hold with fixed constants, with the same Gaussian tests on the first two basis directions.

For large $N$ the largest squared position width retained in the first active vector is at most $C N^{-\theta}$. By the proof of (SN12), the improved frame bound is

$$
       \int P_\zeta\,d\nu
          \le C\left(\frac1{M N^\theta\log(eN)}+\frac1{MN}\right) I
          \le C B^{-\theta} I .
$$

Increasing the fixed constant gives the last estimate also for $N<N_0(\theta)$. It follows that (SN14) holds with $C B^{-\theta/2}$ in place of $C/\Lambda$. At $d=C_0(1+\kappa+\sqrt{\log(1/p)})$ the trace error is still at most $p a_d^2/4$. Choose $c_*$ small enough that $B^{-\theta/2}/a_d\to0$ uniformly when $\kappa\le c_*\sqrt{\log B}$, by (SN8). This proves the first bound of (SN22) for $\kappa\ge1$, adjusting $C$ for the fixed $p$.

### The matching examples

Use (SN17)–(SN21) with $r=\alpha\kappa^2$, where $\alpha>0$ is sufficiently small and $\kappa_0$ sufficiently large. In fact $\log(C(r+1))+C\sqrt{r+1}\Lambda<\kappa\Lambda$ uniformly for $\kappa\ge\kappa_0$ with these choices. Thus (SN16) puts the entire symbol support in the low region as needed. Take $\kappa_0$ large enough for positivity and a denominator at least $1/2$ in (SN21). Although $r$ may now grow as $O(\log b)$, the ratio estimates below (SN21) still hold. At $K$, the two decay exponents are at least $c b\log^{7/2} b$, and the discarded Hilbert–Schmidt norm is $o(e^{-r})$ uniformly, by the same summation argument. The absolute symbol weight above $R$ is at most $C' e^{-r}\le e^{-c\kappa^2}$ after increasing $\kappa_0$. This gives the second bound.

## 6. Scope of the threshold

At $\log(1+R)=\kappa NM$ with fixed positive $\kappa$, the exact half-weight inequality can fail, as in [the two-polarization example](symbol_dual.md). Strict positivity in (SN2) persists on a larger scale. With bounded rank the true leading reading scale can be much larger still, as in [the variable-angular calculation](symbol_extreme.md) and [the fixed-angular calculation](symbol_fixed.md). The upper rank in (SN3) is attained in leading order on paths with $N\to\infty$ and $\log(1+R)=N^{1+o(1)}$ satisfying $d_R\to\infty$, by (SR2) of [the rank estimate](symbol_rank.md). Such paths include any fixed $M$ with $\log(1+R)=N\exp((\log N)^{3/4})$.

No sequence in the existence proof is prescribed by the gravitational dynamics. Conversely, applying (SN2) to actual ordered measurements would require the symbol realization and a positive vacuum probability in the stated representation. The physical dimension question in (5.48c) is separate from this sharp criterion on comparison symbols.
