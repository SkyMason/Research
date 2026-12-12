# A single smooth pulse detects a translation eigenvector

This note treats the entire space in [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (4.22)–(4.28), (5.5)–(5.7), (5.48c), (F.8). The central test is at finite resolution. The limiting representation need not be separable, regular, or equipped with a position observable. The test works when only a *modulus* is available for a reflected amplitude. It does require a common sequence of resolutions.

**Main result.** Suppose one translation of the radially and angularly constant second polarization preserves a nonzero finite-dimensional clock window. Suppose the return amplitudes for integer powers of this translation on a total set of preparations are sequential limits of the corresponding ordinary finite-resolution amplitudes. Then **one fixed** preparation in the set and **one fixed bounded real analytic function of just the conjugate position** give return probabilities with distinct subsequential limits. The function can have arbitrarily small bandwidth. Every sufficiently small nonzero pulse strength works with that same function.

Consequently, agreement on the indicated fixed pulses and the translation symmetry imply that each such window is either zero or infinite dimensional on the space being tested. Existence of an accepted state, even at some threshold, remains a separate question. Section 5 distinguishes this test from convergence assertions or requirements in the paper.

## 1. What must be matched

Let $T$ be a unitary on a Hilbert space $\mathcal H$. Let $\mathcal S$ be a set of unit vectors. The set need only be total, meaning its linear span is dense. For each $\psi\in\mathcal S$ suppose there is a **sequence**, indexed by $j$, of unit vectors $\psi_j$, self-adjoint position observables $Q_j$ and unitaries $T_j$ acting on possibly varying spaces. For one fixed $a>0$ let

$$
 T_j^* Q_j T_j=Q_j+a,\qquad
 \langle\psi_j,T_j^k\psi_j\rangle
       \longrightarrow\langle\psi,T^k\psi\rangle
       \quad(k=1,2,\ldots).
 \tag{P1}
$$

The first equality means equality of spectral measures with the indicated shift. A negative displacement is handled by using inverses. The sequences need not be the same for different $\psi$. They are fixed **before** selecting the pulse below. No compatibility between representations of operators other than the ones displayed is used.

For any preassigned bandwidth $b>0$, use tests with a real function $f$, $|f|\le1$, whose distributional Fourier transform is supported in $[-b,b]$ in the convention $e^{i\omega x}$. Our functions extend to entire functions and have bounded derivatives of all orders on the real line. The additional datum is just convergence of the numbers

$$
 \mathcal P_j(f,\tau)
       =\big|\langle\psi_j,e^{i\tau f(Q_j)}\psi_j\rangle\big|^2 .
 \tag{P2}
$$

**Theorem 1.** If $T$ has an eigenvector, some $\psi\in\mathcal S$ and some such $f$ give

$$
 \limsup_j\mathcal P_j(f,\tau)-\liminf_j\mathcal P_j(f,\tau)
                \ \ge\ c\tau^2 \qquad (0<|\tau|\le\pi/2)
 \tag{P3}
$$

with $c>0$ independent of $\tau$. In particular, merely requiring convergence for each $f$ at one fixed strength in this range on all $\psi\in\mathcal S$ excludes every eigenvector. Neither convergence uniform in the probe nor exchange of limits and source derivatives is needed.

## 2. The escaping part cannot settle at one phase

Use the spectral projection of $T$ for an eigenvalue $\lambda$ to choose $\psi\in\mathcal S$ with

$$
       \alpha=\|1_{\{\lambda\}}(T)\psi\|^2>0 .
$$

This is possible by totality. In the output spaces define

$$
       B_{j,n}=\frac1n\sum_{k=0}^{n-1}\bar\lambda^k T_j^k,\qquad
       \mu_j(A)=\|1_A(Q_j)\psi_j\|^2.
$$

For each **fixed** $n$ the norm squared $\|B_{j,n}\psi_j\|^2$ converges by (P1), including negative powers by conjugation. The limit is at least $\alpha$, by evaluating the corresponding polynomial of $T$ on its eigenspace.

For a Borel set $A$ in the position line, let $m_n(A)$ be the maximum over $x$ of the fraction of $k=0,\ldots,n-1$ for which $x-ka\in A$. Then

$$
               \|B_{j,n}1_A(Q_j)\|\le\sqrt{m_n(A)} .
 \tag{P4}
$$

Indeed $T_j^k1_A(Q_j)=1_{A+ka}(Q_j)T_j^k$. For a unit bra $u$ and ket $v$ the absolute matrix element is bounded by
$n^{-1}\sum_k\|1_{A+ka}(Q_j)u\|\,\|1_A(Q_j)v\|$.
Cauchy–Schwarz and the spectral theorem prove (P4), without a kernel formula or a multiplicity assumption.

Choose an integer $M$ so large that $2/M<\alpha/16$ and $\omega=2\pi/(Ma)<b/2$. Put $r(x)=\cos(\omega x)$ and $d=1/(4M^2)$. In each $M$ successive translates at most two can satisfy $|r(x-ka)-z|<d$, for any real $z$. Indeed fold the equally spaced phases around the origin onto $[0,\pi]$. Two folded phases in the same half circle before folding are separated by at least $2\pi/M$ and their cosine values differ by at least $1-\cos(2\pi/M)\ge8/M^2$. Use half-open semicircles for the partition. For

$$
        A_{R,z}=[-R,R]\ \cup\ \{x: |r(x)-z|<d\}
$$

take $n$ a multiple of $M$ large enough that $(1+2R/a)/n\le\alpha/16$. Thus $m_n(A_{R,z})<\alpha/8$ uniformly in $z$. Splitting $\psi_j$ at this set and using (P4) on the first part and $\|B_{j,n}\|\le1$ on the other gives

$$
 \boxed{\displaystyle
  \liminf_j\inf_{z\in\mathbb R}
       \mu_j\big\{|x|>R,\ |r(x)-z|\ge d\big\}
                   \ \ge\ \alpha/4 \qquad(R<\infty).}
 \tag{P5}
$$

The estimate holds on every subsequence. In particular a countable orbit test detects a part escaping every compact region. It also excludes concentration of that entire part at any one value of the carrier $r$.

## 3. Choosing the one probe

Pass to a subsequence along which $\mu_j$ converges on the one-point compactification of $\mathbb R$. This uses only sequential compactness of probability measures on a compact metric space. Let $\mu$ be the restriction of its limit to the real line, of mass at most one. Choose

$$
      0<\eta<\alpha d^2/(10^4\pi^2) .
$$

Choose $R_*>0$ a continuity radius with $\mu\{|x|>R_*\}<\eta$. A continuity radius has no limiting mass at either finite endpoint.

Let $K\ge0$ be a real even Schwartz function of integral one and Fourier support in $[-b/2,b/2]$. For instance normalize the square of the inverse Fourier transform of a nonzero smooth real even bump in $[-b/4,b/4]$. Choose $H>0$ with $\int_{|x|>H}K(x)\,dx<\eta$.

We select strictly increasing $j_s$ and finite shells $A_s=\{l_s<|x|\le u_s\}$, in order of increasing radii. Start at $u_0=R_*$. Take a continuity radius $l_s>u_{s-1}+4H$. By (P5) and convergence on the finite annulus, one can choose $j_s$ large enough that

$$
 \begin{aligned}
  \mu_{j_s}\{R_*<|x|\le l_s\}&<2\eta ,\\
  \inf_z\mu_{j_s}\{|x|>l_s,\ |r(x)-z|\ge d\}&>\alpha/5 .
 \end{aligned}
$$

Next choose $u_s>l_s$ so large that $\mu_{j_s}\{|x|>u_s\}<\eta$. This induction uses the orbit data only at a finite number of powers at each step. Set

$$
    E=\bigcup_{s\ {\rm even}}\{l_s-H\le |x|\le u_s+H\},
    \qquad g=K*1_E,\qquad f(x)=g(x)r(x).
 \tag{P6}
$$

On the even shells $1-\eta\le g\le1$. On all odd shells and the central interval $|x|\le R_*$, $0\le g\le\eta$. The function has the required Fourier support by multiplication by $r$. All real derivatives are bounded by the $L^1$ norms of derivatives of $K$ and the powers of $\omega$. To see the entire extension, the compactly supported smooth Fourier transform gives $K(x+iy)$ and all derivatives rapid decay in $x$, uniformly on bounded $y$ intervals by integration by parts. Thus convolution with the bounded function $1_E$ converges locally uniformly on the complex plane and is holomorphic. In particular these are bounded smooth sources even if the prescribed bandwidth is very small.

For even $s$, for every $z$ at least $\alpha/5-\eta>\alpha/6$ of the mass lies on $A_s$ with $|r-z|\ge d$. There $|f-z|\ge d/2$. For odd $s$, except for mass at most $3\eta$, $|f|\le\eta$. Hence

$$
 \operatorname{Var}_{\mu_{j_s}} f\ge\alpha d^2/24
       \text{ on even indices},\qquad
 \operatorname{Var}_{\mu_{j_s}} f\le4\eta
       \text{ on odd indices}.
 \tag{P7}
$$

Finally $1-\mathcal P_j$ is the expectation of $1-\cos(\tau(f(x)-f(x')))$ on two independent draws. For $|\tau|\le\pi/2$ the cosine argument has modulus at most $\pi$, so

$$
 \frac4{\pi^2}\tau^2\operatorname{Var}_{\mu_j}f
       \ \le\ 1-\mathcal P_j(f,\tau)
       \ \le\ \tau^2\operatorname{Var}_{\mu_j}f .
 \tag{P8}
$$

This proves (P3), for instance with $c=\alpha d^2/(8\pi^2)$. The gap is in a probability and survives unknown scalar phases of the pulses. The choices of shell radii can depend on the sequence. Once made they give a single function with no resolution-dependent parameter. $\square$


## 4. Return probabilities alone suffice

Replace the second condition of (P1) by convergence just of the **squared moduli**. Theorem 1 is unchanged. Select the same $\psi$ first. On the Hilbert tensor product with the conjugate space put

$$
 \widetilde\psi_j=\psi_j\otimes\overline{\psi_j},\qquad
 \widetilde T_j=T_j\otimes\overline{T_j},\qquad
 \widetilde Q_j=Q_j\otimes I .
$$

These satisfy the ordinary (P1) with limiting pair $\psi\otimes\bar\psi$, $T\otimes\overline T$. The eigenvalue $1$ has mass at least $\alpha^2$. The position law and the probabilities (P2) are unchanged. Totality of diagonal tensors is unnecessary.

More generally for one specified preparation let

$$
 \mathcal A_{j,n}=
  \frac{1}{n^2}\sum_{k,l=0}^{n-1}
       \big|\langle\psi_j,T_j^{k-l}\psi_j\rangle\big|^2 .
 \tag{P9}
$$

The condition $\limsup_{n\to\infty}\limsup_{j\to\infty}\mathcal A_{j,n}>0$ suffices for the gap. Choose strictly increasing $n_s,j_s$ with $\mathcal A_{j_s,n_s}\ge\beta>0$. This is the squared norm of the tensor average at $\lambda=1$. Use $\beta$ for $\alpha$ in §§2–3. The bound on $m_{n_s}(A_{R,z})$ becomes $2/M+(3+2R/a)/n_s$, sufficient for (P5) on the selected subsequence. In particular no limiting Hilbert space is needed for this version of the result.

## 5. How to apply it to a clock

Denote the position of polarization two at radial frequency zero and angular harmonic $Y_{00}$ by $q$. Its conjugate momentum is $p$. In the stated normalization the translation may be written $T=e^{-iap/\hbar}$ on the incoming wavefunctions. The action on the physical second configuration is addition of an angular and radial constant. For (A.44)–(A.45), adding this constant to $Z^2$ changes neither the target metric nor any derivative, and preserves the momentum data. By uniqueness the three symbols

$$
          z^1,\qquad \partial_v z^1,\qquad \partial_v z^2
$$

are invariant. The area and corner factors in (5.5) are invariant as well. This is a symmetry of the **unmodified nonlinear symbols**, at every harmonic and radial cutoff including the constant modes.

Use the following two assumptions on the actual realization, at just one nonzero displacement.

1. The chosen clock window $P_\ell$ is invariant under $T$ on the represented space being tested.
2. On a total set of unit preparations, (P1), or its probability version in §4, holds with the regular finite-resolution $q,p$ pair. On the same sequences the probabilities (P2) converge for each of the functions (P6) at a fixed $0<|\tau|\le\pi/2$.

Then $\operatorname{rank}P_\ell\in\{0,\infty\}$. Indeed a nonzero finite-dimensional invariant subspace of a unitary contains an eigenvector, contradicting Theorem 1. By (4.27)–(4.28) the unit vectors prepared by products of source unitaries and their adjoints suffice as a total set if the test holds on those words. It is enough to use these assumptions in a reducing band meeting a proposed finite-dimensional window. On the original $K_A$, the translation already has no eigenvectors by (4.10), so only the first assumption is needed there.

A useful weaker test for the first assumption, for a nonnegative clock on the closure of its form domain with the convention of (C.14), uses one vector. If the window is nonzero finite dimensional there is a bottom eigenvalue with finite-dimensional eigenspace. Pick a unit ground vector $\psi$ with value $\lambda_0$. It is enough that every $T^k\psi$, $k=1,2,\ldots$, have cost at most $\lambda_0$. By the spectral lower bound and equality, all belong to that eigenspace and the forward orbit spans a nonzero finite-dimensional invariant space. Therefore under the second assumption at least one such shift must strictly increase the cost, possibly to infinity, on *every* ground vector if the window has finite positive rank.

### Identifying the symmetry

A sufficient form of the first assumption is that the three individual fields, the area factors and the corner weights commute spectrally with $T$. Indeed all product and intersection domains in (4.16) are then carried to themselves by $T$ and $T^*$, including the exponential product. Equivariance passes through closure of the integrated column, the natural squared operator, the capped forms and their increasing limit. This also works if one knows the symmetry of the focusing operators directly.

There is another way to check the first assumption under sequential matching. Suppose the finite-resolution clock filters $F_j$ commute with $T_j$. They may act on different Hilbert spaces. Suppose there is a bounded self-adjoint physical filter $F$ and the same preparation comparison has

$$
 \begin{split}
    \langle T_j\phi_j,F_j T_j\psi_j\rangle
       &\longrightarrow\langle T\phi,F T\psi\rangle,\\
    \langle\phi_j,F_j\psi_j\rangle
       &\longrightarrow\langle\phi,F\psi\rangle
 \end{split}
 \tag{P10}
$$

for a total set of $\phi,\psi$ with common realizations of each pair. Subtraction gives $T^*FT=F$. For $F=(1+\widehat{\bar u}_*)^{-1}P_\mathcal M$, the projection for $[(1+\ell)^{-1},1]$ is $P_\ell$. It suffices to have (P10) for capped filters first at every integer cap. The resulting equalities pass to the physical filter in the increasing form limit of (C.14). A diagonal version of (P10) on a dense **linear span** also suffices by polarization. A total set of diagonals alone cannot in general recover an operator. Finite-resolvent symmetry is natural, for example, when ordinary Weyl quantization, closures and operator products all preserve the direct integral in $p$. Invariance of a formal symbol alone does not select an extension.

### Identifying the tests

At reference action $I_0$ use a smooth bump $h(t)$ of integral one and source $\hbar\tau h(t)f(q)$. It has a complete classical flow, leaving all other canonical modes unchanged and shifting $p$ by an integral of the bounded function $\hbar\tau h(t)f'(q)$. It involves no singular angular point evaluation. In any regular cutoff the Weyl action on this function of position alone is the bounded multiplier $f(Q_j)$. In (C.7) the factors at different times commute, giving $e^{i\tau f(Q_j)}$. The pulse strength and the source including all its shells are held fixed as $j$ in (P2) tends to infinity.

These facts make (P2) a test using bounded ordinary deformations. The symbol $f(q)$ need not decay at large $|q|$ and is independent of the conjugate variable. It is outside the explicit Schwartz class on phase space of (C.19). The assertion about ordered products after (F.8d) concerns dressed sources, an incoming packet and the stated area resolution. A proof using that assertion would need its applicability to these particular sandwiches on a total set in the chosen GNS representation, and the same limiting comparison for the translation. Neither the purity assertion (4.28) nor the finite-area calculation on $K_A$ supplies that conclusion.

**Which question is answered.** Subject to these two assumptions on the full space, finiteness of every bounded window is equivalent to absence of any nonzero vector of finite clock form on that space. This follows by taking the increasing union of integer windows on $\mathcal M$. A nonzero window rules out (5.48c) at its threshold. A zero window has finite rank but $Z_{D,1}=0$, so (5.48a) cannot define a normalized state there. Existence of the physical positive normalized state in (5.48a) should not be assumed to settle the survival question.


## 6. Why even a pure limiting representation can fail the pulse test

Here is a separation of assumptions which keeps a regular incoming sector, an additional insertion, integer and arbitrary real displacements, all compact oscillator operators, a positive cumulative focus and a commuting area. The example changes both the preparation dynamics and the focusing symbols. Its purpose is to test the inference from convergence on a smaller collection of sources.

Set $\hbar=1$. At every resolution take two copies of $L^2(\mathbb R)$ at distinct positive areas $A,A'$. Write $P=-i\,d/dx$, $Q=x$, $T(a)=e^{-iaP}$, $Y(t)=e^{itQ}$ on both. Use a fixed normalized Gaussian $\Omega$ in the first summand and a second-summand packet

$$
             b_j(x)=j^{-1/2}\Omega(x/j).
$$

Admit area spectral projections, the Weyls, each compact operator in a summand, and a unitary $U_j$ interchanging $\Omega$ and $b_j$ and equal to the identity on their joint orthogonal complement. Phases generated by one-pair Schwartz symbols are included since by Weyl Plancherel those operators are compact and their phases differ from the identity by a compact operator.

### All fixed words have a pure limit

The limiting space and action are

$$
 \mathcal H=L^2(\mathbb R)_A\oplus\ell^2(\mathbb R_{\rm discrete})_{A'},
 \quad T(a)e_t=e^{-iat}e_t,\quad Y(s)e_t=e_{t+s}.
 \tag{P11}
$$

Use the ordinary first-summand action there, zero for compact operators from the second summand and the swap of $\Omega,e_0$ for $U$. To verify the limit on finite sums, represent $e_t$ by $Y(t)b_j$. Distinct representatives are asymptotically orthogonal by Fourier decay of $|\Omega|^2$. Each tends weakly to zero, first testing on compact supports using the spreading of the Gaussian and then using density. Compact operators take them to zero in norm. Also
$\|(T(a)-1)b_j\|=\|(T(a/j)-1)\Omega\|\to0$ in the copies of $L^2$. This proves convergence of the indicated action of the displacements in norm on representatives. The swap has the same property because $\langle b_j,Y(t)b_j\rangle\to0$ for $t\ne0$. With the fixed operator norm bounds, induction gives convergence on each fixed word, including adjoints and all matrix elements of finite sums of words. Starting at $\Omega$ generates a dense subspace of (P11). The commutant is scalar. Indeed the area projections leave two blocks, the first block must be scalar by the compacts, and the second must be diagonal by the separating $T(a)$ and constant by the $Y(s)$. The swap equates the scalars. This proves purity of the limiting vector state.

### A finite-rank window despite exact translation symmetry

In the second summand use $E_j=1_{[-j^{-1/2},j^{-1/2}]}(P)$, and in the first set $E_j=0$. Then $E_j$ commutes with every $T(a)$ and takes $Y(t)b_j$ to within $o(1)$ in norm of $1_{\{t=0\}}Y(t)b_j$. This follows by rescaling momentum, whose law is that of $t+P_\Omega/j$ with $P_\Omega$ the vacuum momentum variable. Thus the limit on the represented vectors is $E=|e_0\rangle\langle e_0|$.

Use constant corner density per summand, write $b(B)=\sqrt{B/(4\pi)}$ at area $B$, and use $u=(1+y_3)/2$, uniform on $[0,1]$ for normalized surface measure. For $s=(v-\epsilon)/\Delta$ and $\Delta=1-\epsilon$ take

$$
 \begin{split}
 h_j(u)&=1-3\log\big[(u+j^{-1})/(1+j^{-1})\big],\\
 X_j(y,v)&=s h_j(u)(I-E_j),\qquad
 X(y,v)=s(1-3\log u)(I-E).
 \end{split}
 \tag{P12}
$$

Give the null pole any finite nonnegative value in the limit. These are positive cumulative squares of first velocities $2\sqrt{h_j(u)/(\Delta v)}(I-E_j)$ and their limits, with zero second velocity. They are bounded at every fixed angle and have finite terminal value there. The scalar densities give the factor $b(B)$ outside the integral in normalized surface measure in (5.5). In each summand the clock is $\Delta b(B)$ on the accepted part $E_j$ and on its complement it is

$$
       \Delta b(B)\int_0^1\int_0^1 e^{s h_j(u)}\,du\,ds
                          \longrightarrow+\infty
$$

by monotone convergence, since $u^{-3s}$ has infinite integral for $s\ge1/3$. At each positive fixed cap, the bounded coefficients of $I-E_j$ converge by dominated convergence. Hence (P10) holds for all capped filters as well as the final filters, including on the dense span of representatives of the displayed words. The limiting clock is defined on precisely the line $E\mathcal H$ by (C.14), and its window at $\ell=\Delta b(A')$ has rank one. At every finite resolution the corresponding range contains the infinite-dimensional band $E_j$.

The state produced by $U_j$ violates (P2) for a pulse from Theorem 1. Yet all word limits just verified hold, including those with the compact insertions from (C.19). Thus those insertions and Weyls alone cannot replace the larger test family, even with exact symmetry and a matched clock filter. The construction makes no claim to satisfy the gravitational field equations, the source dynamics for all deformations, or the existence assertion (5.24).


### One explicit test in this model

Write $Z$ for a draw from the centered position law $|\Omega|^2$ on one line and take $m>0$ the median of $|Z|$. Put $j_s=2^{3^s}$ and

$$
    G=\bigcup_{s\ {\rm even},\ s\ge2}
           \{ x: m j_s\le |x|\le j_s^2\},\qquad f=K*1_G
$$

with the kernel from §3. For fixed $0<|z|\ne m$, on even indices $f(j_s z)\to1_{\{|z|>m\}}$, and on odd indices $f(j_s z)\to0$. Indeed $j_{s+1}=j_s^3$ and all earlier upper endpoints divided by $j_s$ are at most $j_s^{-1/3}$, while the distance from $j_s z$ to the nearest transition tends to infinity. For $b_j$ the position is distributed as $jZ$. Thus at every real strength the two return probability limits are

$$
     \lim_{s\ {\rm even}}\mathcal P_{j_s}(f,\tau)=\cos^2(\tau/2),
       \qquad
     \lim_{s\ {\rm odd}}\mathcal P_{j_s}(f,\tau)=1.
$$

This follows by bounded convergence, since the median separates the Gaussian into two equal parts. At strength $\pi$ the two limits are zero and one.

## 7. The obstruction can use only very slow transitions

There is a second proof of Theorem 1 giving a pulse for which every positive-order derivative tends to zero at infinity. We can make the first derivative belong to every $L^p$ for $1<p\le\infty$ and all higher derivatives integrable. In particular there is no need to multiply the envelope by a trigonometric carrier. The transition widths below all tend to infinity.

Use (P4) with

$$
   A=[-R,R]\cup\{x:\ ||x|-z|\le H\}.
$$

For arbitrary fixed $R,H>0$, $m_n(A)\le(3+2R/a+4H/a)/n$, by counting translates in three intervals. Hence for all sufficiently large $j$ uniformly in $z$

$$
   \mu_j\{|x|>R,\ ||x|-z|>H\}\ge\alpha/4 .                         \tag{P13}
$$

The same conclusion holds on the selected subsequence under the assumption on (P9), with $\beta$ replacing $\alpha$. Use the vague limit and central interval of §3 with a new tolerance $0<\eta<\alpha^2/10^6$.

Let $H_s=2^s H_0$ with $H_0$ large. In step $s$ choose $l_s$ beyond all preceding transitions, with $l_s>R_*$ a continuity radius. Choose $j_s$ with mass below $2\eta$ on $R_*<|x|\le l_s$ and with (P13) at $R=l_s,H=H_s$. Let $z_s$ be the first radius above $l_s$ at which the cumulative mass of $l_s<|x|\le z_s$ reaches $\alpha/8$. Right continuity and (P13) ensure it exists. The mass strictly before this radius in the outer set is at most $\alpha/8$. Hence at least $\alpha/8$ of the total mass has $|x|>z_s+H_s$ by (P13). Take $u_s>z_s+H_s$ with tail below $\eta$.

For even $s$ let $F$ rise smoothly from zero to one between $z_s$ and $z_s+H_s$ in the radial variable $|x|$, stay one through $u_s$, then fall over another interval of length $H_s$. Use a rescaled fixed step flat at both ends. Otherwise set $F$ to zero. All the transitions have disjoint interiors. Thus the $m$th derivative has $p$th power integral bounded by $C_{m,p}\sum_s H_s^{1-mp}$ whenever $mp>1$. All positive derivatives vanish at infinity. Use $f=K*F$ with $K$ as in §3. The derivative bounds pass through convolution by Young's inequality. Moreover

$$
       \|f-F\|_\infty\le\|F'\|_\infty\int |x|K(x)dx<\eta
$$

by the initial choice of $H_0$. On even indices at least $\alpha/8$ of the mass has $F=0$ and at least $\alpha/8-\eta$ has $F=1$. On odd indices $F=0$ except for mass below $3\eta$. Using two independent copies of $f$ to evaluate the variance, it is at least $(\alpha/8)(\alpha/8-\eta)(1-2\eta)^2$ on the even indices and at most $4\eta$ on the odd ones. This proves a positive gap by (P8).

**Fourier boundary.** The distributional Fourier support condition cannot be silently replaced by representation as the Fourier transform of a finite measure. The example in §6 matches even the latter tests. Indeed for $f(x)=\int e^{itx}\,d\nu(t)$ with finite complex measure $\nu$, expand $e^{i\tau f(x)}$ using the absolutely convergent convolution series of the measures, of total variation at most $e^{|\tau|\|\nu\|}$. For any fixed finite products of such pulses the convergence of Weyl word amplitudes and dominated convergence imply convergence of the amplitudes, hence of their moduli. This statement concerns convergence of the scalar amplitudes. A strong vector integral of all $Y(t)$ in the nonseparable limiting space is not being assumed.
