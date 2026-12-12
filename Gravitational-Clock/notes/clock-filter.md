# Direct Weyl filters of the nonlinear classical clock vanish in operator norm

This note concerns [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (4.14), (4.16), (4.37), (5.4)–(5.5), (5.12)–(5.14), (A.43)–(A.47) and (C.25)–(C.30).

**What is proved here.** For the actual smooth nonlinear reconstruction, both polarizations and all the cosines and spherical harmonics of §4.4, a smooth filter of the **classical** clock, Weyl ordered as a whole, goes to zero in operator norm. This includes a heat filter and smooth low-reading detectors whose upper reading can grow exponentially in the square of the radial cutoff. The estimate holds uniformly on fixed bands of strictly positive bounded area density. It allows the state to change with the cutoff. No Gaussian hypothesis on that state is needed.

**What this tests.** The clock in (5.5) uses spectral exponentials of ordered squares. Its heat filter and the direct Weyl filter have different definitions. If a nonzero state survives in the former, the difference is bounded away from zero even on one fixed finite-occupation test. A proof of uniform small ordering corrections in this comparison would instead exclude all surviving incoming states. Neither implication counts the rest of the GNS space.

## 1. Statement

Fix $0<\epsilon<1$ and $A,G_N,\hbar>0$, and set $\Delta=1-\epsilon,\ D=\Delta/2$. Work on the unit sphere with $d\Omega$ of mass $4\pi$. Condition on corner coordinates for which

$$
 0<\rho_-\le \rho_y\le\rho_+<\infty,\qquad
 \int\rho_y^2d\Omega=A,\qquad a=\int\rho_y\,d\Omega .
$$

All constants are uniform on this band. No angular derivative of $\rho$ is needed. The same bounds apply to the direct integral of these fibers. When the corner law has continuous positive densities, increasing bands exhaust it. Such an exhaustion alone gives no uniform bound on the complement of a fixed band.

Use the orthonormal radial constant $e_0=D^{-1/2}$, cosines $e_n=\sqrt{2/D}\cos(\pi n r/D)$ for $1\le n\le N$, and real orthonormal harmonics through degree $L$. Put $M=(L+1)^2$, take $N\ge1$, and use all canonical $q,p$ coefficients of both polarizations. Let $z_y(v)$ be reconstructed by (A.44) with the single-cone reflection of p. 77. Define

$$
 X_y(v)=\tfrac14\int_\epsilon^v s|z'_y(s)|_g^2\,ds,\qquad X_y=X_y(1),\qquad
 U=\frac1a\int\rho_y^2\int_\epsilon^1 e^{X_y(v)}dv\,d\Omega.
$$

In this note $U,X_y$ are real classical functions. Use a fixed unit for clock readings. Write $\operatorname{Op}$ for finite-dimensional Weyl quantization with parameter $\hbar$, as an operator between wavefunctions in all retained coordinates. Inactive modes can be tensored with the identity.

**Theorem 1.** Let $f$ be $C^2$ on the nonnegative axis, supported in $[0,2]$. Put $R\ge1$,

$$
 T=1+\log((N+1)(1+R)),\qquad \lambda=MN/T .
$$

With constants independent of $f,N,M,R$,

$$
 \left\|\operatorname{Op}(f(U/R))\right\|
 \le C\|f\|_{C^2}\, e^{C M(N+\sqrt T)}
 M^{3(M-1)/4}\lambda^{-(M+1)/4}
 \left(\frac{T}{M N^2}\right)^{MN}.
 \tag{1}
$$

In particular the norm tends to zero as $MN\to\infty$ if

$$
 \log R\le\delta N^2(1+\log M)^2
 \tag{2}
$$

for a sufficiently small fixed $\delta>0$. The same norm limit holds for $\operatorname{Op}(e^{-tU})$ at every fixed $t>0$. The proof of (1) gives a bounded extension of the Weyl kernel, even though a bounded symbol by itself need not have a bounded Weyl operator.

For comparison, a single-angle version of the argument gives

$$
 \left\|\operatorname{Op}(e^{-X_y})\right\|
 \le C\frac{C_1^N}{N!\,B^{4N}},\qquad B=(L+1)/\sqrt{4\pi}.
 \tag{3}
$$

Thus even the direct area-derivative operator $\operatorname{Op}(J_N)$ of (4.37), evaluated with these mode cutoffs on the band, tends to zero in norm. This says nothing about exchanging the continuum limit with differentiation of the null translation group.

## 2. Classical estimates

Write $Q^\alpha,P_\alpha$ for the diagonal data and set

$$
 E(y)=\int_0^D \left(|(Q^1)'|^2+P_1^2+
                  e^{2Q^1}|(Q^2)'|^2+e^{-2Q^1}P_2^2\right)dr,\qquad
 \mathcal E=\int E(y)d\Omega .
$$

Primes here denote radial derivatives. We will use

$$
 c E(y)\le X_y\le C E(y),\qquad
 \sup_v X_y'(v)\le C(N+1)X_y e^{C\sqrt{X_y}}.
 \tag{4}
$$

The first lower bound is (C.25). Indeed the divergence of the pair $w^4|Z_r|_g^2,w^4|Z_l|_g^2$ in the $l,r$ directions is $-2w^3|Z_r-Z_l|_g^2$, by (A.46) with $w=1-r-l$. The diagonal flux is $\epsilon^4\int_0^D(|Q'|_g^2+c_y^2|P|_{g^{-1}}^2)dr$ with $c_y=16\pi G_N/(\epsilon^2\rho_y^2)$. The sum of the two axis fluxes dominates it and is at most $8X_y$.

For the upper bound fix $y$, and let $F(r)=\sup_l|Z_r(r,l)|_g,\ G(l)=\sup_r|Z_l(r,l)|_g$ on the triangle. The two weighted derivative norms on the diagonal have $L^2$ norms bounded by $C\sqrt{E(y)}$. Integrating (A.46) gives the same diagonal term plus the integral of the other derivative along each characteristic. To see the uniform bound, subtract the corresponding diagonal term from each weighted norm, and take the largest positive remainder $b(s)$ over $w-\epsilon\le s$. Then

$$
 b(s)\le C\sqrt{E(y)}+\int_0^s b(u)\frac{du}{\epsilon+u}.
$$

The first term bounds the integrated diagonal contributions by Cauchy–Schwarz. Grönwall gives $\|F\|_2+\|G\|_2\le C\sqrt{E(y)}$. Restricting the relevant tangential derivative to an axis proves the upper bound.

For the second inequality in (4), the fluctuation of $Q^1$ about its radial mean is at most $C\sqrt{X_y}$. For each unweighted trigonometric sum the sup norm is at most $C\sqrt{N+1}$ times its $L^2$ norm. Removing and restoring either exponential weight costs at most $e^{C\sqrt{X_y}}$, since the radial mean cancels. Thus the diagonal derivatives have the claimed sup bound after taking the square root. Equation (A.47) carries that bound to the axes.

On $U\le 2R$, (4) implies

$$
  \int e^{c E(y)}d\Omega\le C(N+1)(1+R),\qquad
  \mathcal E\le C T .
 \tag{5}
$$

In fact the terminal interval has a subinterval of length at least $\min(\Delta,1/(1+\sup_v X'_y(v)))$ on which $X_y(v)\ge X_y-1$. It follows that $\int e^{X_y(v)}dv\ge c\,e^{X_y/2}/(N+1)$. Integrate over $y$, then apply Jensen. These bounds hold for the unmodified classical solution at every finite cutoff.

### First and second momentum derivatives

Let $p$ be the single first-polarization momentum multiplying $e_0Y_{00}$. At one angle, variation in the coefficient of $e_0$ alone is also allowed. Denote this variation by $\delta$. Uniformly in $v$, for $j=1,2$,

$$
 |\delta^j X_y(v)|\le C e^{C\sqrt{E(y)}}.
 \tag{6}
$$

We give details since a constant growing with the number of modes could invalidate a norm estimate.

Use $V=\delta Z,\ Y=wV$, the Levi-Civita connection, and $[\nabla_\delta,\nabla_r]H=\mathcal R(V,Z_r)H$. Differentiating (A.44) cancels the first derivatives in the weighted variable, giving

$$
 \nabla_r\nabla_l Y=-\mathcal R(Y,Z_r)Z_l .
$$

On the diagonal $Y=0$ and $\nabla_lY$ is bounded uniformly by (A.45b), as $Q$ is fixed and the change of $P_1$ is constant. The curvature of (4.15c) has bounded norm and is parallel. Integrate first in $r$ back from the diagonal and then in $l$ back from the diagonal. Parallel transport preserves norms. The resulting integral operator in the estimate for $Y$ has kernel bounded by $C F(x)G(u)$ on $r\le x,\ l\le u,\ x+u\le\Delta$. In its $k$th iterate the $x$'s and the $u$'s are each ordered separately. Its sup norm is at most

$$
 \frac{(C\|F\|_1\|G\|_1)^k}{(k!)^2}.
$$

Summation gives $\|Y\|_\infty\le C e^{C\sqrt{E(y)}}$. One integration then gives

$$
 |\nabla_lY|\le C e^{C\sqrt{E(y)}}(1+G(l)),\qquad
 |\nabla_rY|\le C e^{C\sqrt{E(y)}}(1+F(r)).
$$

For the second inequality use the equation with $r,l$ exchanged.

Put $W=\nabla_\delta Y$. Its mixed equation has the same principal right side $-\mathcal R(W,Z_r)Z_l$ and the additional terms

$$
 \begin{aligned}
 &-\mathcal R(Y,\nabla_r V)Z_l-\mathcal R(Y,Z_r)\nabla_l V\\
 &-\mathcal R(V,Z_r)\nabla_lY-\nabla_r(\mathcal R(V,Z_l)Y).
 \end{aligned}
$$

Each is bounded by $C e^{C\sqrt{E(y)}}(1+F(r))(1+G(l))$, by (A.44) and parallel curvature. Both $W$ and its first derivatives vanish initially since the diagonal velocities are affine in $p$. The same iteration and one-derivative estimates work for $W$. On the axis the variations of $z'$ are $\nabla_v V$ and $\nabla_v(W/w)+\mathcal R(V,z')V$. Their $L^2$ norms are at most $C e^{C\sqrt{E(y)}}$. Differentiating the squared norm integral proves (6).

### A uniform angular estimate on the support of the filter

Decompose

$$
 Q^1(r,y)=c_0+h(y)+b(r,y)
$$

into the global average, the mean-free angular part of the radial average, and the remainder of radial average zero. Here $h$ is a radiative coordinate, unrelated to the log-area variable of (A.48a). Set $H=\|h\|_\infty$ and $d=\|\partial_r Q^1\|_{L^2(dr\,d\Omega)}$. In (5) we have $d\le C\sqrt T$. The addition theorem and the one-dimensional fundamental theorem of calculus give $\|b\|_\infty\le C\sqrt M\,d$.

On $U\le2R$ we have

$$
 \sup_y E(y)\le C\big(T+\log(2M)+H+\sqrt M\,d\big).
 \tag{7}
$$

To see this, put $J=H+C\sqrt M\,d$. In the four terms defining $E$, first replace the factors $e^{\pm Q^1}$ before squaring by the constants $e^{\pm c_0}$. The resulting four unweighted fields have total squared $L^2$ norm at most $e^{2J}\mathcal E$. For a harmonic sum of degree at most $L$, the sup over $y$ of its radial $L^2$ norm and that of its angular gradient are bounded by $CM$ times its joint $L^2$ norm. This follows by Cauchy–Schwarz and $\sum_{\ell,m}|\nabla Y_{\ell m}|^2=\sum_{\ell\le L}\ell(\ell+1)(2\ell+1)/(4\pi)$. Applied to $h$ and the radial primitive of $\partial_r Q^1$, it also gives $\|\nabla_\Omega Q^1\|_\infty\le CM(H+d)$. Restoring the weights and differentiating the energy thus gives

$$
 \|\nabla E\|_\infty\le C M^3 (1+H+d)e^{4J}\mathcal E .
$$

On a cap about a maximizer of radius $1/(1+\|\nabla E\|_\infty)$ the energy loses at most one unit. Use the cap area lower bound and (5), then take logarithms to obtain (7).

Put $a_f=f(U/R)$. Equations (6)–(7) and the chain rule bound the symbol and its second $p$-derivative by

$$
 |\partial_p^j a_f|
 \le C\|f\|_{C^2}\,{\bf1}_{U\le2R}
 \exp\!\left(C\sqrt{T+\log(2M)+H+\sqrt M\,d}\right),\quad j=0,2.
 \tag{8}
$$

In each derivative of $U$ the $e^{X_y(v)}$ factor remains inside the positive integral, hence contributes at most $U$ times the uniform variation bound. The $1/R$ from differentiating the filter compensates for $U\le2R$.

## 3. Integrating the mean-free angular coordinates

Let $s_n=\sqrt{2/D}\sin(\omega_n r)$, $\omega_n=\pi n/D$. Let $G_+$ be the Gram matrix of $s_nY_i$ in weight $e^{2Q^1}$ and $G_-$ that of $e_nY_i$ in weight $e^{-2Q^1}$, for $1\le n\le N,\ 1\le i\le M$. The index $i$ here includes the angular constant. We claim

$$
 \log(\det G_+\det G_-)\ge c H/M-C M d-C .
 \tag{9}
$$

First, diagonalize each Gram matrix and apply Jensen to the square of each normalized eigenfunction. The sum of the squares is basis independent. This gives

$$
 \log(\det G_+\det G_-)
 \ge \frac{2M}{4\pi}\int Q^1\sum_{n=1}^N(s_n^2-e_n^2)\,dr\,d\Omega
 \ge -CMd .
 \tag{10}
$$

The only radial coefficients that contribute are those at $2n$. Their absolute sum after angular averaging is bounded by $Cd$ using $\sum n^{-2}<\infty$. This is the cancellation in (C.29).

For a second bound let $P$ project onto the angular harmonics through degree $L$, and $A_\pm=P e^{\pm2h}P$ on its range. By the weighted Cauchy–Schwarz inequality $A_-\ge A_+^{-1}$. Indeed for $u,v$ in the range, $|\langle u,v\rangle|^2\le\langle u,A_+u\rangle\langle v,A_-v\rangle$, and one can optimize over $u$. Thus the eigenvalues of $A_+^{1/2}A_- A_+^{1/2}$ are at least one. In particular

$$
 \det A_+\det A_-\ge\frac1M\operatorname{Tr}(A_+ A_-)
 =\frac1M\int e^{2(h(y)-h(y'))}|P(y,y')|^2d\Omega(y)d\Omega(y').
$$

For $h\ne0$, join a maximum to a minimum by a shortest geodesic. Subdivide it into at most $C\sqrt M$ pieces of length at most $c_0'/\sqrt M$ for a sufficiently small numerical $c_0'$. Some pair of consecutive ends has a drop at least $cH/\sqrt M$, since $h$ is mean-free. On caps of radius $c_1 M^{-3/2}$ about those ends at least half the drop persists by $\|\nabla h\|_\infty\le CMH$. The angular projection kernel has diagonal $M/(4\pi)$ and gradient at most $CM^{3/2}$ by the same addition bounds. Consequently $|P(y,y')|\ge cM$ on the product of these caps. Integrating gives

$$
 \log(\det A_+\det A_-)\ge cH/\sqrt M-C\log(2M).
$$

For $h=0$ this also holds. If the radial remainder $b$ is removed, the Gram matrices are $N$ copies of $e^{\pm2c_0}A_\pm$. Restoring it costs at most $4NM\|b\|_\infty$ in the log determinant lower bound, by form order. We get

$$
 \log(\det G_+\det G_-)\ge
 c NH/\sqrt M-CN\log(2M)-C NM^{3/2}d .
$$

Combine this with (10), assigning the last bound weight $1/(N\sqrt M)$. This proves (9). The positive term in (9) is important because the radial gradient has no control at all on $h$.

## 4. Kernel and dimension count

The $M$ radial-zero coordinates of $Q^2$ are absent from $U$. At every angle a constant shift of that target coordinate is an isometry and leaves the derivative lengths unchanged. Fourier transformation in these coordinates gives a direct integral over the corresponding momenta $k\in\mathbb R^M$. All estimates below are uniform in $k$.

Keep the single coordinate $q$ conjugate to $p$ separate, and write $(x,\xi)$ for the remaining pairs. There are $d_* = 2NM+M-1$ such pairs. At fixed $q,p,k$ Weyl quantization in $x,\xi$ gives an operator $B_f(q,p,k)$. In the following bound the constant in the exponent can increase from line to line. For $j=0,2$,

$$
 \|\partial_p^j B_f(q,p,k)\|_{\mathrm{HS}}^2
 \le C\|f\|_{C^2}^2 e^{C M(N+\sqrt T)}
 M^{3(M-1)/2}
 \lambda^{-2NM-(M-1)/2}\,(N!)^{-2M} e^{-\lambda p^2}.
 \tag{11}
$$

We give the dimension count explicitly.

**First integration.** Plancherel for the Weyl kernel gives the squared Hilbert–Schmidt norm as $(2\pi\hbar)^{-d_*}\int |\partial_p^j a_f|^2dx\,d\xi$. By (5), the support condition can be majorized by $e^{CMN}e^{-\lambda\mathcal E}$. In (8) keep the separate bound $d\le C\sqrt T$ on that support. The extra factor apart from the filter norm is at most $e^{CM(N+\sqrt T)}e^{C\sqrt H}$. This leaves a positive Gaussian integral at each $Q^1$.

**Second polarization.** Integrate the $NM$ nonconstant radial coordinates of $Q^2$ and their $NM$ momenta. Their contribution is at most

$$
 (\pi/\lambda)^{NM}\prod_{n=1}^N\omega_n^{-M}
 (\det G_+\det G_-)^{-1/2}.
$$

The fixed $k$ produces a linear term and a constant in the second momentum quadratic. Its completed-square minimum is nonnegative. Dropping it gives an upper bound uniform in $k$. By (9), the determinant factor is at most $e^{-c H/M+C M\sqrt T+C}$.

**First polarization.** Integrate the $NM$ nonconstant radial coordinates of $Q^1$. This contributes $(\pi/\lambda)^{NM/2}\prod\omega_n^{-M}$, since $d^2$ is the sum of their squares weighted by $\omega_n^2$. Integrate the $NM+M-1$ remaining momenta of $P_1$ to get $(\pi/\lambda)^{(NM+M-1)/2}$, retaining $e^{-\lambda p^2}$.

**Remaining zero modes.** Absorb $C\sqrt H\le cH/(2M)+C'M$. In the remaining $M-1$ first-polarization radial-zero coordinates $u_i$, the estimate $\sum|u_i|\le C\sqrt M H$ follows from angular orthonormality. The integral of $e^{-cH/(2M)}$ is at most $(C M^{3/2})^{M-1}$, by comparison with independent two-sided exponentials. It equals one as a zero-dimensional integral for $M=1$.

All fixed-base exponential factors, including the powers of $\hbar^{-1}$, fit inside $e^{CMN}$. The two frequency products give $(N!)^{-2M}$ up to such factors. This proves (11).

Let $D_f$ be the square root of the right side of (11) without $e^{-\lambda p^2}$. The final operator-valued kernel is

$$
 K(q,q')=\frac1{2\pi\hbar}\int e^{i(q-q')p/\hbar}
 B_f((q+q')/2,p,k)\,dp .
$$

Its operator norm is at most

$$
 \frac{C D_f}{\hbar\sqrt\lambda}
 \min\left(1,\frac{\hbar^2}{(q-q')^2}\right).
$$

For the second bound integrate twice by parts in $p$. This is valid weakly by (11), first against compact tests and then by the integrable Hilbert–Schmidt bounds on the function and its distributional second derivative. Equivalently use the distributional Fourier derivative identity and the continuity of both transforms. Thus no uniform pointwise kernel estimate in all the other momenta is needed. Integration in either $q$ or $q'$ gives $C D_f/\sqrt\lambda$, so Schur's inequality applies. The resulting operator agrees with the Weyl pairing against Schwartz tests by partial Fourier inversion. Using $N!\ge(N/e)^N$ gives (1).

### Removing the cutoffs

To check (2), put $s=1+\log M$ and $t=T/N^2$. The bound in (1), apart from $C\|f\|_{C^2}$, becomes

$$
 e^{CMN(1+\sqrt t)} M^{(M-2)/2}
 (Nt)^{(M+1)/4}\,(t/M)^{MN}.
 \tag{12}
$$

Under (2), $t\le 2\delta s^2$ eventually, since $\log(N+1)/(N^2s^2)\to0$ as $MN\to\infty$. For any fixed $\eta>0$, $s^2\le C_\eta M^\eta$. Take $\eta=1/8$, bound $N^{(M+1)/4}\le e^{CMN}$, and use $(M+1)/4\le MN/2$. The net power of $M$ is at most $(-1+1/2+3\eta/2+C\sqrt{2\delta})MN$, which is strictly negative for small $\delta$. The remaining base of the exponential in $MN$ is at most $C'\delta$. Choose $\delta$ smaller if necessary. This proves convergence even if only one cutoff grows.

### The heat filter

Let $\chi$ be a smooth nonincreasing function equal to one on $[0,1]$ and zero above 2. Decompose $e^{-tU}$ into its product with $\chi(U)$ and the products with $\chi(U/2^j)-\chi(U/2^{j-1})$ for $j\ge1$. At scale $R=2^j$ the rescaled filter has $C^2$ norm at most $C_t e^{-c_t 2^j}$. For indices satisfying (2), (12) is uniformly small as $MN\to\infty$ and the filter norms are summable. For the remaining indices, $N\le C\sqrt j$ and $M\le e^{C\sqrt j}$. The logarithm of the factor in (1) apart from the filter norm is bounded above by $e^{C'\sqrt j}$. This is $o(2^j)$. These tails are therefore summable and start at an index tending to infinity. At each fixed cutoff the sum agrees with the heat symbol in Schwartz pairings by bounded convergence. This proves the heat assertion. It also applies to fixed positive powers of the heat filter at the symbol level.

## 5. A single angle and the area derivative

For (3) rotate the angular coordinates separately in each frequency and polarization so their first direction is $(Y_i(y)/B)_{i=1}^M$. The remaining directions are spectators. Both physical coefficients in the retained canonical pair are $B$ times the rotated ones. Using the physical position coordinate by unitary rescaling, the Weyl kernel therefore has parameter $\gamma=\hbar B^2$. Fourier transform the single radial-zero second coordinate, keep the first zero pair $q,p$ for the last Schur test, and take the Hilbert–Schmidt estimate in the $2N$ remaining pairs.

For $j=0,2$, (4), (6) give $|\partial_p^j e^{-X_y}|\le C e^{-c E(y)}$. There is no angular mean-free mode left. The univariate version of (10) bounds the inverse square root of the Gram determinant product by $e^{C\|(Q^1)'\|_2}$, absorbed by reducing the constant $c$. The same frequency integrations give the squared Hilbert–Schmidt estimate $C C_1^N(2\pi\gamma)^{-2N}(N!)^{-2} e^{-c p^2}$, uniformly in $q,k$. The final one-pair Schur bound cancels its own $\gamma^{-1}$ by the change of variables $(q-q')/\gamma$. This proves (3). Integration over angles costs at most $\sqrt{4\pi A}/(4\pi G_N)$ for (4.37). Here the harmonics implement the two-polarization prescription of §4.4. Substituting a different number or choice of modes would require a new estimate.

## 6. A falsifiable consequence for the ordered quantum clock

Let $H$ be the clock of (5.5) acting on the closure of its form domain and extend every filter by zero on the orthogonal complement as in (C.14). Let $P_\ell$ be its finite-reading projection. Suppose $P_\ell\ne0$ at fixed area. Fix $R\ge\max(1,\ell)$ and $0\le f\le1$ smooth with $f=1$ on $[0,1]$ and $f=0$ above 2. For each $\alpha>0$ there is a **single fixed** normalized test $\phi$ in one corner band, a finite sum of radiative occupation states with square-integrable corner coefficients, such that

$$
 \lim_{MN\to\infty}
 \langle\phi,( f(H/R)-\operatorname{Op}(f(U/R)))\phi\rangle
 \ge 1-\alpha .
 \tag{13}
$$

For paths with fixed cutoff in one direction the direct operator acts by the identity on inactive modes. The claim assumes the corner representation is held fixed as above and the increasing bands exhaust it.

Indeed approximate a unit vector in the range of $P_\ell$ by such tests, using the product Fock basis and band exhaustion. The spectral theorem gives the expectation at least $1-\alpha$ in a sufficiently good fixed approximation. Equation (1) kills the direct term. No commutation of the quantum clock with the band projections is needed. With $e^{-tH}$ the same proof gives $e^{-t\ell}-\alpha$.

The discrepancy (13) concerns a complete operator comparison. It gives no termwise lower bound for any finite order of (C.11). In particular (1) cannot be used to set the quantum clock to infinity. A proof of survival must allow a large correction to the direct prescription. A proof of vanishing based on direct filters must control that correction on the actual realizations. Even a proof of vanishing on the incoming space would need a separate argument for (5.48c).
