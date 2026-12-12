# A one-angle variational test for survival of the full clock

This note studies the ordinary cosine and spherical harmonic cutoffs in §4.4 of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). See also [the angular average estimate](angular_average.md) for the bounded integrands. The new estimate controls a full first moment of the **local** occupation number without a single occupation bound on a global low-cost state. This leads to a test for the actual low spectral subspace. The cost in this test includes all particle sectors.

## 1. Setting and main result

For angular degree $L\ge1$ put $J=(L+1)^2$, $d\sigma=d\Omega/(4\pi)$, and use the unit vector of real harmonics

$$
 u_y=(\sqrt{4\pi/J}\,Y_i(y))_{i=1}^J .
$$

The retained one-particle space has an angular factor $\mathbb C^J$ and a channel factor $\mathcal K$ for the retained radial modes of both polarizations. Other modes may be included as spectators. At each angle the active one-particle subspace is $u_y\otimes\mathcal K$, with Fock space identified with $\mathcal F=\mathcal F_s(\mathcal K)$. Write $\Omega$ for vacuum and $\mathcal N$ for the active number operator. The full Fock space factors at $y$ as $\mathcal F\otimes\mathcal F^\perp_y$, where the second factor is Fock space over the orthogonal complement. Let $\mathcal N_y$ count active particles in the full space. The identification is number preserving by the equal angular widths of §4.4.

Fix corner data. Suppose the global nonnegative cost is the integral of closed nonnegative forms $q_y$ acting on $\mathcal F$ alone, with identity on $\mathcal F^\perp_y$,

$$
 q[\Psi]=\int (q_y\otimes I)[\Psi]\,d\sigma(y).
\tag{1}
$$

We include forms taking value $+\infty$ outside their domains. Assume the usual measurability of bounded increasing approximants, as in Section 4. For the clock the intended choice is

$$
 q_y[\psi]=W_y\int_\epsilon^1\|e^{\widehat\Xi_y(v)/2}\psi\|^2
                       \frac{dv}{1-\epsilon},\qquad
 W_y=\frac{4\pi(1-\epsilon)\rho_y^2}{a},\qquad
 a=\int\rho_y\,d\Omega .
\tag{2}
$$

Here $0<\rho_y<\infty$ almost everywhere and $\int\rho_y^2d\Omega=A$. The same argument applies with a spectral cap or any measurable lower form. Formula (1) is a condition on the closed operators or forms. It follows for finite angular quadratures using only the active variables, with closures and products preserving this tensor factor. A formula just for smooth initial data would not guarantee (1) for arbitrary extensions.

Write $P_\ell$ for the global spectral window through $\ell$ on the closure of the form domain, extended by zero. The integrated form in (1) is closed by monotone approximation, allowing zero domain. Define on the active space

$$
 \nu_J(y)=
   \inf_{\langle\Omega,\psi\rangle=1}
        \left\{q_y[\psi]+J\|\mathcal N^{1/2}\psi\|^2\right\},
 \qquad V_J=\int\nu_J(y)\,d\sigma(y).
\tag{3}
$$

If there is no feasible finite-cost vector the value is $+\infty$. The coefficient of vacuum is fixed. The norm is allowed to vary, and a finite occupation cutoff is **not** part of this infimum.

**Theorem 1.** For every fixed unit finite-label vector $\Phi$ of total degree $m$,

$$
 \boxed{\displaystyle
 \|P_\ell\Phi\|\ \le\
      C_\Phi J^{-1/2}
        +\left(\frac{\ell+C(m+1)}{V_J}\right)^{1/2}.}
\tag{4}
$$

The right side is interpreted with the usual extended-real conventions. $C$ is absolute and the first term vanishes for vacuum. The bound is independent of the number of radial channels, their widths and the size of the local output on high particle numbers. In particular $V_J\to\infty$ implies strong convergence of all fixed global windows to zero as $J\to\infty$. On a direct integral of corner fibers it suffices that this divergence hold for almost every fixed corner, or in probability under the fixed corner measure. This follows first for products with bounded corner factors by (4), boundedness of projections and subsequence extraction in the case of convergence in probability, then by density.

The estimate (4) applies to projections of a fixed state onto any low-energy states, without assuming that they have few particles. The outstanding task for the full unmodified nonlinear fields is to bound (3) itself. Sections 4–5 give finite and dual procedures for doing so.

## 2. The angular gain at high occupation number

Let $P_y(n)=1_{\{\mathcal N_y=n\}}$ in the full space and let $\mathcal H_{n+m}$ denote its total $(n+m)$-particle sector. For $n\ge1$ and $m\ge0$ we claim

$$
 \left\|\left.\int P_y(n)\,d\sigma(y)\right|_{\mathcal H_{n+m}}\right\|
     \le \frac{C(m+1)}{Jn}.
\tag{5}
$$

The elementary frame estimate using $P_y(n)\le\mathcal N_y/n$ gives $(n+m)/(Jn)$. The extra decay for $n\gg m$ is what permits a local number bound.

### Tensor powers of the angular frame

For all integers $p\ge1$,

$$
 \left\|\int |u_y^{\otimes p}\rangle\langle u_y^{\otimes p}|\,d\sigma(y)\right\|
       \le \frac{C}{Jp}.
\tag{6}
$$

For $p=1$ the integral equals $I/J$. For $p\ge2$ the norm is that of the Gram operator with kernel $c(\vartheta)^p$, where $\vartheta$ is angular separation and

$$
 c(\vartheta)=\frac1{(L+1)^2}\sum_{k=0}^L(2k+1)P_k(\cos\vartheta)
$$

uses ordinary Legendre polynomials. By the Schur bound it suffices to estimate the integral of $|c|^p$ against $\sin\vartheta\,d\vartheta/2$. Put $l=L+1\ge2$. We use

$$
 |c(\vartheta)|\le
 \begin{cases}
  1-c_0 l^2\vartheta^2,&0\le\vartheta\le4/l,\\
  \pi/4,&4/l\le\vartheta\le\pi
 \end{cases}
\tag{7}
$$

for a sufficiently small absolute $c_0>0$. For the second bound the Legendre summation identity gives
$c=(P_{l-1}(x)-P_l(x))/(l(1-x))$ with $x=\cos\vartheta$. The Laplace integral

$$
 P_k(\cos\vartheta)=\pi^{-1}\int_0^\pi
       (\cos\vartheta+i\sin\vartheta\cos u)^k\,du
$$

follows by expansion or by the generating function. The base has modulus at most one and differs from one by at most $2\sin(\vartheta/2)$. Thus $|c|\le1/(l\sin(\vartheta/2))\le\pi/(l\vartheta)$.

For the first bound take $1\le k\le\lfloor l/4\rfloor$, so $k\vartheta\le1$. The positive Fourier coefficients of $P_k(\cos\vartheta)$ sum to one with second moment $k(k+1)/2$, since the coefficients of $r^k$ in $(1-re^{i\vartheta})^{-1/2}(1-re^{-i\vartheta})^{-1/2}$ are the Legendre polynomials in $\cos\vartheta$. The binomial series gives positivity, evaluation at zero angle gives the sum, and $P_k^\prime(1)=k(k+1)/2$ gives the second moment. Therefore $1-P_k(\cos\vartheta)\ge c' k^2\vartheta^2$ and $P_k(\cos\vartheta)\ge\cos1$ in this range. Summing just these degrees with their positive weights gives $1-c\ge c'' l^2\vartheta^2$ and $1+c\ge c''$ for $l\ge4$, since every other polynomial has absolute value at most one. For $l=2,3$ the constant degree gives a positive lower bound on $1+c$, and degree one gives the first estimate using $1-\cos\vartheta\ge 2\vartheta^2/\pi^2$. Decrease $c_0$ to obtain (7).

The integral over the small cap is now at most $C/(p l^2)$ by a Gaussian integral. On the complement use $(\pi/4)^{p-2}\int |c|^2d\sigma=(\pi/4)^{p-2}/J$ by the frame identity. This proves (6). The order $1/(Jp)$ is sharp uniformly in $J,p$ up to a constant. Indeed the matrix element on $u_{y_0}^{\otimes p}$ is the integral of $c^{2p}$. The same Fourier moment bound gives $1-c\le C l^2\vartheta^2$, so a cap of radius $c'/(l\sqrt p)$ already contributes at least $c''/(Jp)$.

### From several particles to the exact active count

For $1\le p\le n$ the spectral inequality

$$
 P_y(n)\le \binom{\mathcal N_y}{p}\big/\binom np
$$

holds on $\mathcal H_{n+m}$. In the unsymmetrized tensor product the numerator is the sum over all $p$-subsets of slots of the projection making those slots active. For each subset the angular integral has norm at most $C/(Jp)$ by (6). The retained channels only tensor this angular operator with channel projections and identities, and compression to the symmetric subspace cannot enlarge its norm. Consequently

$$
 \left\|\left.\int P_y(n)\,d\sigma\right|_{\mathcal H_{n+m}}\right\|
    \le \frac{C}{Jp}\,\frac{\binom{n+m}{p}}{\binom np}.
$$

When $m=0$ choose $p=n$. When $m\ge1$ and $n\ge m+1$ choose $p=\lfloor n/(m+1)\rfloor$. The ratio is at most $\exp(mp/(n-p+1))\le e$ and $p\ge n/(2(m+1))$. In the remaining case use $p=1$. These give (5).

## 3. Extracting a local low-cost vector

Let $\Psi$ be any unit vector of finite global cost. In the factorization at $y$ contract the test $\Phi$ against the active vacuum to obtain a spectator vector

$$
 \zeta_y=(\langle\Omega|\otimes I)\Phi,\qquad
 \psi_y=(I\otimes\langle\zeta_y|)\Psi .
$$

Here $\zeta_y$ has exactly $m$ particles and norm at most one. Positivity and (1) imply

$$
 \int q_y[\psi_y]\,d\sigma\le q[\Psi].
\tag{8}
$$

For bounded approximants this follows by passing the spectator contraction through the active square root. Monotone convergence gives the extended form assertion. Decompose $\Psi=\sum_{r\ge0}\Psi_r$ by total particle number. Only $\Psi_{n+m}$ contributes to degree $n$ in $\psi_y$. By (5),

$$
\begin{aligned}
 \int\|\mathcal N^{1/2}\psi_y\|^2d\sigma
 &\le \sum_{n\ge1}n\int\|P_y(n)\Psi_{n+m}\|^2d\sigma\\
 &\le C(m+1)/J .
\end{aligned}
\tag{9}
$$

This calculation has no factor of the global number expectation, which can be infinite. In particular the extracted vector lies in $D(\mathcal N^{1/2})$ almost everywhere.

Finally $\langle\Omega,\psi_y\rangle=\langle P_y(0)\Phi,\Psi\rangle$. For a fixed finite-label $\Phi$, $\|(I-P_y(0))\Phi\|\le C_\Phi/\sqrt J$ uniformly in $y$. Indeed the expected active number in such a vector is at most $C_\Phi^2/J$, since each fixed harmonic has uniformly bounded sup norm and coefficient $\sqrt{4\pi/J}\,Y_i(y)$ in $u_y$. Combining with (8)–(9) yields

$$
 (|\langle\Phi,\Psi\rangle|-C_\Phi/\sqrt J)_+^2\,V_J
       \le q[\Psi]+C(m+1)
\tag{10}
$$

whenever the first factor is positive. This follows by rescaling $\psi_y$ to have vacuum coefficient one. For $\Psi=P_\ell\Phi/\|P_\ell\Phi\|$ when the denominator is nonzero, $q[\Psi]\le\ell$ and $|\langle\Phi,\Psi\rangle|=\|P_\ell\Phi\|$. This proves (4). Equations (8)–(9) also identify a necessary condition for any bounded-cost sequence with nonzero weak limit. For a fixed finite-label test with nonzero limiting overlap, the extracted vectors can be normalized to vacuum coefficient one and have bounded integrated cost and integrated number expectation $O(J^{-1})$.

## 4. An exact finite-matrix criterion

At fixed angle, let $A_R$ be bounded positive operators increasing in form order to $q_y$, with known bounds $0\le A_R\le T_R I$. For (2) take the spectral cap of (C.12), with $T_R=W_y e^R$. A positive form on a proper closed subspace can also be capped by assigning the cap to its orthogonal complement. One must specify such a convention if it is used. Let $\nu_{J,R}$ use $A_R$ in (3), and $\nu_{J,R,K}$ use $A_R$ with input restricted to total active occupation $\le K$. These finite matrices act on a space of dimension $\binom{K+\dim\mathcal K}{K}$.

**Proposition 2.** One has

$$
 \frac{\nu_{J,R,K}}{1+T_R/(J(K+1))}
       \le\nu_{J,R}\le\nu_{J,R,K},\qquad
 \nu_J=\lim_{R\to\infty}\nu_{J,R}.
\tag{11}
$$

The matrix minimum is explicit. Write $P_{1:K}$ for degrees one through $K$, $a=\langle\Omega,A_R\Omega\rangle$, $b=P_{1:K}A_R\Omega$ and $C=P_{1:K}(A_R+J\mathcal N)P_{1:K}$ on that finite subspace. Then $\nu_{J,R,K}=a-\langle b,C^{-1}b\rangle$ by completing the square, with the subtracted term zero at $K=0$. The inverse exists since $C\ge J I$. This also shows measurability in $y$ from measurable capped matrix entries.

For the comparison write $\psi=\psi_{\le K}+\psi_{>K}$ with the required vacuum coefficient. Then

$$
 \|A_R^{1/2}\psi_{\le K}\|^2
 \le (1+T_R/(J(K+1)))\left(
    \|A_R^{1/2}\psi\|^2+J\|\mathcal N^{1/2}\psi_{>K}\|^2\right)
$$

by the triangle inequality and scalar Cauchy–Schwarz. Adding the low-sector number cost and taking the infimum proves the two bounds. For the monotone assertion, if the increasing minima are bounded, choose near minimizers along a sequence of caps tending to infinity. Their norms are bounded since the vacuum coefficient is fixed and $\mathcal N\ge I-|\Omega\rangle\langle\Omega|$. A weak limit along a subsequence has the same vacuum coefficient. Lower semicontinuity applied at each fixed lower cap and then monotone convergence give cost at most the limiting infimum. The reverse inequality is immediate. This proves (11).

For example, a divergent angular average of the local capped vacuum mean with $T_R\le C J$ suffices already by taking $K=0$. More generally, a growing cutoff in the matrix minimum permits caps much larger than $J$ with controlled relative loss. The entries in this calculation are entries of the **bounded local cap**, not the result of truncating the rows of an unbounded derivative before forming that cap.

## 5. Testing weak derivative rows

Suppose at one angle that the available lower cost is $q_y[\psi]=\|D\psi\|_{\mathcal G}^2$ for a linear column $D$ with output space $\mathcal G$. This may for instance be the two ordered derivative components in (4.16) integrated over a short time interval, or just the first component. Use the intersection $\mathcal D=D(D)\cap D(\mathcal N^{1/2})$. No density assumption is needed. In the case of a lower cost, (3) computed from that cost bounds the corresponding clock criterion from below after including its positive weights. In (2), for any $v_0<1$, the first component through $v_0$ may be used with factor $4\pi\rho_y^2(1-v_0)/(4a)$ in front of $\int_\epsilon^{v_0} v\|\widehat D_v\psi\|^2dv$, by positivity and $e^X\ge X$.

Consider a test vector $g\in\mathcal G$ and a sequence $h_n$ in the active $n$-particle sectors, $n\ge1$, such that

$$
 \langle g,D\psi\rangle
       =\langle\Omega,\psi\rangle+\sum_{n\ge1}\langle h_n,\psi_n\rangle
       \quad(\psi\in\mathcal D),\qquad
       \sum_{n\ge1}\frac{\|h_n\|^2}{n}<\infty .
\tag{12}
$$

Here $\psi_n$ denotes the active component. The functional on the right is continuous on the number form domain, even when $\sum\|h_n\|^2=\infty$. Cauchy–Schwarz gives the lower bound and, in fact, the exact dual identity

$$
 \boxed{\displaystyle
 \nu_J(y)^{-1}
   = \inf_{(g,h)\ {\rm satisfying}\ (12)}
      \left(\|g\|^2+J^{-1}\sum_{n\ge1}\frac{\|h_n\|^2}{n}\right).}
\tag{13}
$$

Indeed on the image of $\psi\mapsto (D\psi,\sqrt J\mathcal N^{1/2}\psi)$ the vacuum coefficient functional has squared norm $1/\nu_J$ by homogeneity. When bounded it extends to the closed image span and has a Riesz representative there. Writing the second component of that representative as $-h_n/\sqrt{Jn}$ yields exactly (12) and (13). If the coefficient is zero throughout the domain, take the zero representative and $\nu_J=\infty$. If the functional is unbounded or fails to be well-defined on the image, $\nu_J=0$ and no such pair exists.

Consequently a normalized weak derivative row of vanishing test norm and with $\sum_n\|h_n\|^2/n=o(J)$ suffices for spectral loss on an angular set of fixed positive measure, provided its bounds are uniform there. No Hilbert-space adjoint output of finite ordinary norm is required. However (12) must hold on the actual intersection domain, or extend to it by a verified core for the combined graph norm. A calculation only on finite Hermite inputs does not by itself establish this equality.

## 6. A finite system of weak rows and its real phase-space integral

Here we give a second calculation which uses just the **bare first derivative symbol** on the original nonconstant cosines. It works for every finite radial and angular cutoff. It computes a lower test for (3), and the exact minimum when the weak realization specified below is used as the cost. It needs no entries of the capped exponential. The main unresolved estimate becomes an exterior integral of a Gaussian average of the classical solution with an oscillatory factor.

Take an orthonormal sequence of tests $g_r$ in the output space $\mathcal G$ of the column $D$, with the positive square-root weight included in $D$. At first take the first $R$ tests. Suppose one has candidate weak entries $C_n:\mathcal F_n\to\mathbb C^R$ on all input degrees $n$, where $\mathcal F_n$ denotes the active $n$-particle sector. In coordinates these entries are $\langle g_r,D e_\alpha\rangle$ for normalized Hermite vectors $e_\alpha$ of degree $n$, interpreted by weak Weyl integrals. This notation does not require the full columns $D e_\alpha$ to be Hilbert vectors. Define

$$
 b=C_0\Omega,\quad
 G_K=\sum_{n=1}^{K}C_n C_n^*/n,\quad
 \mathcal W_R=\{w\in\mathbb C^R:\ \sup_K w^*G_Kw<\infty\}.
\tag{14}
$$

This last space is linear. Write $G_\infty$ for the limiting quadratic form, finite on $\mathcal W_R$. A combination of rows can be in $\mathcal W_R$ even if its separate terms are not.

**Proposition 3.** Suppose for every $w\in\mathcal W_R$ the row identity

$$
 \left\langle\sum_{r=1}^R w_r g_r,D\psi\right\rangle
       =\sum_{n\ge0}w^*C_n\psi_n
\tag{15}
$$

holds throughout $\mathcal D$. The sum converges absolutely there by the definition of $\mathcal W_R$. Then the minimum for this column in (3) satisfies

$$
 \begin{aligned}
 \nu_J(y)\ge\lambda_R
   &=\sup_{w\in\mathcal W_R,\ w\ne0}
        \frac{|w^*b|^2}{\|w\|^2+w^*G_\infty w/J}\\
   &=\lim_{K\to\infty} b^*(I+G_K/J)^{-1}b .
 \end{aligned}
\tag{16}
$$

Set the supremum to zero for the zero subspace. The values under the limit decrease. They are the **exact** joint minima on degrees through $K$ for the $R$ measured outputs and the number penalty. Indeed, put $z_n=\sqrt{Jn}\,\psi_n$, $n\ge1$, and $B=(C_1/\sqrt J,\ldots,C_K/\sqrt{JK})$. One minimizes $\|b+Bz\|^2+\|z\|^2$, which gives $b^*(I+BB^*)^{-1}b$ by completing the square. This is also the supremum in (16) with $G_K$ on all of $\mathbb C^R$. To exchange the decreasing limit and supremum, take maximizers normalized by $\|w_K\|^2+w_K^*G_Kw_K/J=1$. A subsequence converges in the Euclidean unit ball. Its limit satisfies the analogous inequality with right hand side one at every fixed lower cutoff, hence for $G_\infty$. This proves the second equality. The lower bound follows from (13) or Cauchy–Schwarz in (15).

The finite $K$ values are upper estimates on $\lambda_R$. Inferring a lower estimate requires tail control. For instance if $w^*\sum_{n\ge1}C_n C_n^*w\le B_w$ is separately known, one can replace $w^*G_\infty w$ in (16) by $w^*G_Kw+B_w/(K+1)$ to get a certified lower bound. No such unweighted norm bound is required in the next integral formula.

There is also an exact interpretation using **all** $R$. On $D(\mathcal N^{1/2})$ define the weak cost to be the least squared norm of an output $U\in\mathcal G$ satisfying (15) with $U$ in place of $D\psi$ for all $R,w$, and infinity if there is none. This is a relaxation when the physical column imposes further conditions. Its minimum with the number penalty and vacuum coefficient one is exactly $\sup_R\lambda_R$. Indeed for fixed $R$ the output of least norm is the representative in $\mathcal W_R$ of $w\mapsto\sum_n w^* C_n\psi_n$, identified with the corresponding subspace of $\mathcal G$. This is a bounded operator of $\psi$ in the number form norm. Its minimum with the penalty is (16), by completing the square on $\bigoplus_{n\ge1}\mathcal F_n$ after projecting the $C_n$ onto $\mathcal W_R$. The projected row operator in the $z_n$ variables is bounded by (14). The test subspaces increase with $R$, by padding a coefficient vector with zeros. The supremum of the squared norms of these representatives is precisely the weak cost by Riesz representation on their closed test span. For the supremum of minima use weak compactness of bounded near minimizers in the number form domain as in (11). This proves the assertion and exhibits the order of the two limits.

### Evaluating the limiting Gram form without summing input levels

Use $d=2(N+1)$ active oscillators for both polarizations. In standardized real Wigner coordinates $(q,p)\in\mathbb R^{2d}$ the vacuum law is a standard Gaussian in each coordinate. Write $a_t(q,p)$ for the classical first derivative at time $t$ times the scalar weight of $D$. We may use a bounded time interval and a bounded weight with the Lebesgue measure $dt$. For each $r$ take a test
$g_r(t)=\sum_\beta g_{r\beta}(t)e_\beta$ with finitely many nonzero $\beta$ and square integrable time coefficients. For $z=x+i\xi\in\mathbb C^d$ form the vector $F(z)\in\mathbb C^R$ by the following real integrals, with $U=(U_q,U_p)$ standard Gaussian in $2d$ dimensions,

$$
 F_r(z)=\sum_\beta\int\overline{g_{r\beta}(t)}\
    \mathbb E\left[
     a_t(x+U_q,\xi+U_p)
     \frac{(U_q+iU_p)^\beta}{\sqrt{\beta!}}
     e^{\,i(\xi\cdot U_q-x\cdot U_p)}
       \right]dt.
\tag{17}
$$

At every finite cutoff (A.45b)–(A.47) imply
$|a_t(q,p)|\le C(1+|q|+|p|)\exp(C|q|)$ for a constant depending on the cutoff and corner band. Thus (17) is absolutely convergent and locally bounded. Define

$$
 F_+(z)=F(z)-b\,e^{-|z|^2/2},\qquad
 H_d(s)=\sum_{j=0}^{d-1}\binom{d-1}{j}\frac{j!}{s^{j+1}}.
$$

**Proposition 4.** The exact extended quadratic form of (14) is

$$
 \boxed{\displaystyle
 w^*G_\infty w=\frac1{\pi^d}
       \int_{\mathbb C^d} |w^* F_+(z)|^2 H_d(|z|^2)\,d^{2d}z .}
\tag{18}
$$

To prove this, write $c_\alpha=C_{|\alpha|}e_\alpha$. By the Wigner generating identity below, the entire series $\sum_\alpha c_\alpha z^\alpha/\sqrt{\alpha!}$ is obtained by replacing the expectation integrand of (17) by

$$
 a_t(U_q,U_p)
   \frac{(U_q+iU_p-z)^\beta}{\sqrt{\beta!}}\,
        \exp(z\cdot(U_q-iU_p)).
$$

Indeed, in units with $[q,p]=2i$ the oscillator generating vectors in position coordinates are the vacuum Gaussian $e^{-q^2/4}$ times $e^{zq-z^2/2}$, with the same normalization as vacuum. Insert the generating vector on the right with variable $z$ and on the left with conjugate variable $w$ in the Weyl integral. The relative-coordinate Gaussian transform divides by the vacuum kernel to give

$$
 \exp\big(z\cdot(q-ip)+w\cdot(q+ip)-w\cdot z\big).
$$

For example the position arguments $q\pm a/2$ for the left and right give the relative Gaussian $\exp(-|a|^2/8+(w-z+ip)\cdot a/2)$, with integral proportional to $\exp((w-z+ip)^2/2)$ using the bilinear square. Extract the coefficient of $w^\beta/\sqrt{\beta!}$ to get the displayed integrand.

The Gaussian times the growth bound dominates the generating integrals on all compact sets of complex parameters, justifying coefficient extraction. Completing the square in the **real part** of the exponent translates the Gaussian by $(x,\xi)$. The polynomial becomes the one in (17), and the leftover constant is $e^{|z|^2/2}$. Thus $F(z)=e^{-|z|^2/2}\sum_\alpha c_\alpha z^\alpha/\sqrt{\alpha!}$ and $F(0)=b$.

Integrate the nonconstant series against the circular complex Gaussian after replacing $z$ by $\sqrt r z$, $0<r<1$. Angular orthogonality in each coordinate and radial integration give
$\sum_{n\ge1}r^n\|C_n^*w\|^2$. This is finite for each such $r$ by the bound on $a_t$ in (17). Integrating with $dr/r$ and changing variables back to the original argument of $F_+$ gives (18) by nonnegative integration, since

$$
 \int_0^1 r^{-d-1}e^{-(1/r-1)s}\,dr
   =\int_0^\infty (1+u)^{d-1}e^{-us}\,du=H_d(s).
$$

Near zero, $F_+(z)=O(|z|)$ and the apparent singularity is integrable. At infinity the weight is asymptotic to $|z|^{-2}$ at fixed $d$. All possible divergence therefore lies in the exterior of (17)–(18). A ball integral increases to the exact Gram form. On compact $z$ sets the inner Gaussian integral in (17) can be truncated with a Gaussian tail bound using (A.47). Near zero the same applies to the first derivatives of the **generating** integrand, allowing the vacuum subtraction to be made before estimating the error. For the exterior one must exploit the oscillation or prove a separate tail bound. The absolute exponential growth estimate from (A.47) alone is insufficient.

Equations (16)–(18) apply directly to finite Hermite output tests on the original two-polarization cosine solution. They separate three issues. The classical solution fixes every term in the Gram integral. A useful lower estimate requires a combination of tests with a sufficiently small **whole** integral relative to $|w^*b|^2$. Finally the actual domain must satisfy (15) for the chosen combination. The paper's ordering rule after (4.14) does not specify this extension for arbitrary graph vectors. Controlling a finite list of initial entries would still leave these last two requirements open.
