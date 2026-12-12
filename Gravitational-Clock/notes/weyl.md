# Does the choice of operator domain break a corner symmetry?

V. Chandrasekaran, *An algebraic quantization of gravity from the null cone*, [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). Equation numbers refer to that version. The coupling, area, $\hbar$ and $0<\epsilon<1$ are fixed.

**Result.** A nonzero finite incoming window would force an unusual sign failure on the actual domains of the focusing operators. For one smooth nonnegative function of a corner mode, the localized real energy divided by the localized norm squared would be unbounded below on a set of focusing points of positive measure. Section 1 gives an exact test for this. Section 2 locates the freedom in an extension and shows exactly which domain information would suffice. Section 3 proves essential self-adjointness of all three separate field factors of (4.16) on a two-polarization radial truncation, without modifying their Weyl symbols. Sections 3.8 and 3.9 show that two classical geodesic laws fail for those Weyl fields, including an obstruction to norm-preserving transport of the ordered velocity. These results leave the full nonlinear window undecided.

**Reading path.** Sections 3.1–3.6 establish the one-dimensional closures and domains. Sections 3.10, 3.12 and 3.14 give the weighted output, complex saddle and local continuation used in the [single-angle theorem](pointwise.md). The complete argument there applies to arbitrary square-integrable inputs and needs no Gaussian ansatz. Sections 3.8–3.9 give independent tests of the classical substitutions.

## 1. A real lower bound is enough

Use the canonical chart of (4.9)–(4.12) and (A.43)–(A.48). Write $h$ for one real, nonconstant harmonic coefficient of the mean-free logarithm of the area density. The incoming space is
$\mathcal H=L^2(\mathbb R,dh;\mathcal K)$, with $\mathcal K$ separable. In (A.45b) the two profile derivatives on the diagonal are recovered from the radiative pair, the density and the angular identification. The paragraph following (A.48) inverts the shift of corner momenta **after** this recovery. Thus the incoming profile symbols in this chart omit $p_h$. This is a classical statement.

Put $C=\cos h$. For each open bounded interval $I$ with rational endpoints choose a smooth function $\chi_I$ of compact support positive exactly on $I$ and zero elsewhere. Write $G_I=\chi_I(C)$ and $P_I=1_I(C)$. One could instead apply the test functions to $h$ itself to test the whole multiplication algebra. The use of $C$ tests precisely the proposed symmetry.

**Proposition 1.** Let $X\ge0$ be self-adjoint and $G\ge0$ a bounded multiplier with support projection $P=1_{(0,\infty)}(G)$. If for some finite $b$,

$$
 \operatorname{Re}\langle Gu,Xu\rangle\ \ge\ -b\,\|\sqrt G\,u\|^2
 \qquad (u\in D(X)),
 \tag{1}
$$

then $P$ reduces $X$. No assumption that $Gu$ belongs to $D(X)$ enters the test. For the countable family $G_I$, the collection of bounds (1), with separate constants, is equivalent to strong commutation of $X$ with $C$. The constants can all be taken to be zero if commutation holds.

*Proof.* Write $J_\lambda=(\lambda+X)^{-1}$ for $\lambda>0$. Take $u=J_\lambda v$ with $Pv=0$. Then

$$
 \langle Gu,Xu\rangle=-\lambda\|\sqrt G\,u\|^2.
 \tag{2}
$$

Choosing $\lambda>b$ forces $P J_\lambda(1-P)=0$. Taking adjoints and applying the spectral calculus proves the claim. Projections onto the rational intervals generate the spectral projections of $C$. In the converse direction strong commutation with $C$ gives $\langle G_Iu,Xu\rangle=\|\sqrt{G_I}\sqrt X\,u\|^2$. For a single $G$ we have claimed the implication to reduction of its support only. $\square$

**One witness for all integer scales.** Assume a measurable family $X_\theta$ of positive self-adjoint operators, with $\theta=(y,v)$ measured as in (5.5). If $C$ fails to commute on a positive measure set, a fixed $I$ witnesses failure of reduction on a positive measure subset $E$. On $E$ every

$$
 B_{n,\theta}=\sqrt{G_I}(n+X_\theta)^{-1}(1-P_I),\qquad n=1,2,\ldots,
$$

is nonzero by the same resolvent argument. Fix a dense sequence $v_j$ in the unit ball of $(1-P_I)\mathcal H$ and let $v(z)=\sum_{j\ge1}2^{-j}z^j v_j$. For every $(n,\theta)\in\mathbb N\times E$ the analytic vector function $B_{n,\theta}v(z)$ is nontrivial. Its zeros in $(0,1)$ have measure zero, as seen by a nontrivial scalar component. By Fubini and countability there is a **single** $z$ and hence one normalized vector $v_0$ with $P_Iv_0=0$ and $B_{n,\theta}v_0\ne0$ simultaneously for all $n$ at almost every $\theta\in E$. For $u_{n,\theta}=(n+X_\theta)^{-1}v_0$ the ratio in (1) equals $-n$. Its denominator may be extremely small. This statement does not give a uniform absolute defect.

The imaginary-part test is equivalent to the same symmetry. With the inner product linear in its second argument and $J=J_1$,

$$
 2i\,\operatorname{Im}\langle CJv,XJv\rangle
 =\langle v,[J,C]v\rangle .
 \tag{3}
$$

Continuity and complex polarization suffice on a dense set of $v$.

### Consequence for the actual clock form

Suppose (5.1)–(5.3) act as coordinate multipliers, the $X_\theta$ are the positive self-adjoint focusing operators of (4.16), and the clock form is the natural integral (5.5) as in (C.12)–(C.14). If (1) holds almost everywhere for all $G_I$, every $U_t=\exp(itC)$ preserves each capped form and its domain $D(\hat a^{-1/2})$. Indeed the area weights and the bounded spectral factors $\exp(\min(X_\theta,R)/2)$ commute with $U_t$. The increasing form limit has invariant finite-cost domain and values. Equivalently, the capped minimizers of (5.10) commute with $U_t$ by uniqueness, and the bounded limit in (C.14) does too. For the resulting clock $T$ on $M=\overline{D(q)}$, with $q$ the limiting form,

$$
 F_L=L(L+T)^{-1}P_M,\qquad
 P_\ell=1_{[L/(L+\ell),1]}(F_L)
$$

therefore commute with $C$ for $L>0$, $0\le\ell<\infty$. The positive lower endpoint removes $M^\perp$. A nonzero finite invariant subspace would supply an eigenvector of $C$, which is impossible since every level of the cosine has measure zero. By (5.6) any surviving incoming states count in the full cut. Thus a nonzero finite incoming window requires the sign failure above if these premises hold. Existence at a specified $\ell$ remains separate. If the finite-cost domain contains a nonzero vector then some finite window survives, by spectral exhaustion on $M$.

## 2. What a Weyl prescription needs to determine

### One-sided products and extensions

In (C.10) a real focusing symbol $x$ that omits $p_h$ obeys $(\cos h)\star x=(\cos h)x$. All Moyal contractions with the left factor require a $p_h$ derivative of the right factor. This identity is exact for ordinary admissible Fourier integrals and holds formally coefficient by coefficient. A sufficient operator version of (C.10) is just

$$
 C X\ \subseteq\ Q\big((\cos h)x\big),
 \quad Q\big((\cos h)x\big)\text{ symmetric on }D(X).
 \tag{4}
$$

It implies (3) by taking a diagonal matrix element. There is no need to form $XC$ on an arbitrary vector. The distinction is the domain on the left. The text after (4.14), p. 31, uses Weyl ordering “wherever the smeared products are defined”. The line before (C.11), p. 83, writes $\widehat\Xi_y(v)=Q(x)$ and introduces the exponential “Order by order”. Neither a specified core nor a product inclusion on $J\mathcal H$ for the singular pointwise family follows from these statements at the level of formal products. Equation (C.7) treats bounded generators under explicit continuity conditions. The estimates in (C.12) start after taking the spectral cap of an already realized $X$.

The following reduction states exactly what is left if one knows the action on invariant tests. Let $S$ be a densely defined symmetric restriction of $X$ with $CD(S)\subset D(S)$ and $SC=CS$ there. Define

$$
 \mathcal N=\ker(1+S^*)=\overline{\operatorname{Ran}(1+S)}^\perp .
$$

The range closure reduces $C$, because $(1+S)C=C(1+S)$ on the tests and $C=C^*$. On that range $JC=CJ$ follows from $J(1+S)f=f$ and extends by continuity. Since $[J,C]$ is skew-adjoint it has range in $\mathcal N$. With $P_{\mathcal N}$ its projection, the only possibly nonzero block is

$$
 [J,C]\big|_{\mathcal N}=
 [P_{\mathcal N}J|_{\mathcal N},\, C|_{\mathcal N}] .
 \tag{5}
$$

In particular, finite-dimensional $\mathcal N$ would force $\mathcal N=0$. An extension that breaks this symmetry needs an infinite-dimensional defect space. The commutator itself can have finite rank.

### A graph criterion for the actual squared fields

For fixed $(y,v)$ group the derivatives in (4.16) into a column

$$
 A\psi:s\mapsto\frac{\sqrt s}{2}
  \left(\partial_s\hat z^1\,\psi,\ e^{\hat z^1}\partial_s\hat z^2\,\psi\right)
 \in\mathcal L=L^2([\epsilon,v],ds;\mathcal H\oplus\mathcal H).
$$

The order in the second component is important. Let $\widetilde C$ act as $C$ on the two output components and suppose $A$ is closed and densely defined with $X=A^*A$. Suppose two closed operators $A_-\subset A\subset A_+$ have graphs invariant under $C\oplus\widetilde C$. Write $\Gamma(B)$ for the graph of $B$. Then

$$
 [J,C]=0
 \quad\Longleftrightarrow\quad
 (\Gamma(A)\ominus\Gamma(A_-))
 \text{ is invariant under } C\oplus\widetilde C .
 \tag{6}
$$

Indeed, if $J$ commutes with $C$, the domain $D(A)=D(\sqrt X)$ is invariant. Covariance of $A_+$ then gives $AC=\widetilde C A$ on that domain. Conversely, graph invariance gives commutation of the graph projection with $C\oplus\widetilde C$. Its upper left block is $J$ by minimizing $\|u-v\|^2+\|Au\|^2$. Since $\Gamma(A_-)$ reduces the same self-adjoint operator, this proves (6).

A closable column defined on an invariant test domain and then closed gives an invariant lower graph. A maximal weak realization also works. For example, if $B:\mathcal L\to\mathcal H$ is a densely defined formal adjoint on invariant tests with $B\widetilde C=CB$, the condition for $(u,w)\in\Gamma(B^*)$ is $\langle Bf,u\rangle=\langle f,w\rangle$ for every such $f$. Testing with $\widetilde C f$ proves invariance directly. Every intermediate extension must specify the missing subspace in (6). A finite nonzero choice of that subspace necessarily breaks symmetry since $C\oplus\widetilde C$ has no eigenvectors.

If the individual self-adjoint fields already commute strongly with $C$, taking spectral functions, composing on the natural product domain, forming the column on its full square-integrable domain and taking its closure when closable preserve this symmetry. This argument does not itself prove density or closability of the weighted product.

### A sharp control on formal products

On $L^2((0,\pi)_r)\otimes L^2(\mathbb R_h)$ choose a normalized Gaussian $g(h)$, $P_g=|g\rangle\langle g|$ and $E=2P_g-1$. Give $D_E=-i\partial_r$ the boundary condition $f(\pi)=Ef(0)$ on vector-valued $H^1$. The sum of periodic and antiperiodic momentum operators in the two sectors is self-adjoint. Put $X_E=D_E^2\ge0$. For $E=1$ every phase in $h$ acts as a symmetry. For $E=2P_g-1$ the projection $1_{[0,\ell]}(X_E)$ has rank one for $0\le\ell<1$, spanned by $\pi^{-1/2}g$. Both choices act identically to **every power** on smooth tests compactly supported inside the interval. Under $r=\arctan s+\pi/2$ with the unitary $f(s)\mapsto\sqrt{1+s^2}f(s)$, the momentum becomes $-i((1+s^2)\partial_s+s)$, the ordinary Weyl quantization of $(1+s^2)p_s$ at $\hbar=1$. Every Schwartz function in $(s,h)$ vanishes to all orders at the compactified ends after this change of representation. The formal Weyl rules on these tests agree.

The resolvent is $J_-\otimes 1+(J_+-J_-)\otimes P_g$, where $J_\pm$ are the periodic $(+)$ and antiperiodic $(-)$ resolvents at $-1$. The nonzero difference maps into the two-dimensional solution space of $f''=f$. Thus the symmetry failure is finite rank, despite the infinite defect space. For a smooth corner probe $G$ as in Section 1 with $0<P<1$, take a source proportional to $1_r\otimes(1-P)g$. For every $\lambda>0$ the periodic resolvent applied to $1_r$ is constant $1/\lambda$, whereas the antiperiodic output cannot be this nonzero constant. Consequently the ratio (2) equals $-\lambda$ for the same source at every scale. It uses a substitute differential expression. The next section uses the actual homogeneous symbols.

## 3. Bare Weyl fields for the homogeneous radial mode

**Scope.** Retain only the constant radial cosine and both polarizations, allowing an arbitrary finite angular harmonic cutoff. Keep a finite set of continuous corner position modes including $h$ and the density of (A.48a). Use fixed angular labels for the incoming profile as in (A.43). Fix $y$ and $\epsilon<v\le1$. There is no damping, Wick subtraction or replacement of the Weyl symbols. The result concerns the finite truncation of the **classical** map before quantization. It is not a claim that the other quantum modes have an invariant vacuum sector.

**Proposition 2.** In this model the ordinary Weyl actions of $z^1$, $\partial_v z^1$ and $\partial_v z^2$ have unique self-adjoint closures on the dense tests below. The closures commute strongly with multiplication by every bounded function of the retained corner coordinates. This includes any self-adjoint realization extending those tests. The undifferentiated second coordinate has a different domain question, resolved on these tests in Section 3.5. The weighted product and the integral column of Section 2 are closable on their natural domains by Section 3.6. If the resulting column has dense domain and defines (4.16) through the closed squares, the dichotomy in Section 1 applies.

### 3.1 Reduction to three one-dimensional symbols

At $y$ denote the two physical position coefficients by $q,u$ and the corresponding momentum coefficients by $p,k$, in the normalization of (A.45b). They are two collective pairs since only one linear combination of angular harmonics is evaluated at this angle. In an orthonormal real harmonic basis the squared length of the evaluation vector including the radial factor is $H^2=(L+1)^2/(4\pi D)$, where $D=(1-\epsilon)/2$ and $L$ is the angular degree. The two commutators equal $i\gamma$ with $\gamma=\hbar H^2>0$. Orthogonal angular modes are spectators. The proof works for every fixed $\gamma>0$.

For data constant along the diagonal, $Z$ depends only on $w_0=1-r-l$ in (A.44). The equation becomes $\nabla_{w_0}Z_{w_0}=-2Z_{w_0}/w_0$. At $w_0=v$ the affine target-geodesic parameter and initial velocity are

$$
 t=\frac{8\pi G_N}{\rho_S(y)^2}\left(\frac1\epsilon-\frac1v\right),
 \qquad (Z_t^1,Z_t^2)\big|_{t=0}=(-p,-e^{-2q}k).
$$

Indeed $(\partial_r+\partial_l)Z=-2Z_{w_0}$, giving the stated normalization by (A.45b). The geodesic speed is $s=\sqrt{p^2+k^2e^{-2q}}$. For the metric (4.15c), $(e^{Z^1})_{tt}=s^2 e^{Z^1}$ and $e^{2Z^1}Z_t^2=-k$. Thus

$$
 Z^1=q+\log F,\qquad
 F=\cosh(ts)-\frac p s\sinh(ts).
$$

Take the Fourier representation of $u$ with variable $k$. The three symbols are independent of $u$ and act fiberwise in $k$ on the indicated tests. Discard the Lebesgue null point $k=0$, set $x=q-\log|k|$, $m=e^{-x}$, and define

$$
 s=(p^2+m^2)^{1/2},\qquad w=ts-\operatorname{arsinh}(p/m).
$$

Since $F=(m/s)\cosh w$ we obtain

$$
 Z^1=\log|k|+Z,\quad Z=\log\cosh w-\log s,\qquad
 Z_t^1=A=s\tanh w,\qquad
 Z_t^2=-B/k,\quad B=s^2\operatorname{sech}^2 w.
 \tag{7}
$$

Multiplication by $dt/dv>0$ recovers the two $v$ derivatives. These formulas determine the three Weyl **symbols**. In particular the nonlinear functions in (7) are evaluated before quantizing. There is no substitution of a function of a quantized symbol for the quantization of its function.

Use $C_c^\infty(\mathbb R_x)$ in each fiber. Before closing across fibers take finite sums of these tests times smooth compactly supported functions of $k$ away from zero and of the finite corner coordinates, times spectator tests from a dense set. The changes from $q$ to $x$ are translations on each fiber. These are admissible bare Weyl tests. In particular, even in a mixed Wigner integral with $k$ passing through zero, for physical $q$ in a compact set and $|k|\le K$ one has

$$
 \int_{-K}^{K} |B/k|\,dk\le C(1+p^2).
$$

To check this, change variables to $m=|k|e^{-q}$, bounded here. For large positive $p$, $\partial_{\log m}w=t m^2/s+p/s$ is bounded below by a positive constant. Integrate $\operatorname{sech}^2 w$ in $w$. For large negative $p$, $w\ge ts+\operatorname{arsinh}(|p|/m)$ gives $\operatorname{sech}^2 w\le C e^{-2ts}m^2/p^2$. On the remaining compact range $B=m^2/F^2$ with $F\ge e^{-ts}$. The same tests for $Z^1,Z_t^1$ are simpler since $|\log F|\le ts$ and $|A|\le s$. The mixed test symbols decay rapidly in $p$ and in the position $u$ dual to $k$. Integrating over $u$ gives the stated multiplication in $k$. All estimates below are locally uniform for $t$ in compact subsets of $(0,\infty)$.

Write $\operatorname{Op}(f)$ for the symmetric Weyl kernel

$$
 \frac1{2\pi\gamma}\int e^{i(x-y)p/\gamma} f((x+y)/2,p)\,dp.
$$

Integrals are distributional on compact tests when necessary. We give proofs of the needed domain estimates because $Z$ and $A$ can grow exponentially as $x\to-\infty$.

### 3.2 The first polarization and its derivative

For $f=A$ or $Z$ the following bounds hold, with $x_+=\max(x,0)$ and $\langle p\rangle=(1+p^2)^{1/2}$.

$$
\begin{aligned}
 |\partial_x^j\partial_p^{k+1} f(x,p)|&\le C_{jk}(1+x_+),\\
 \int_{\mathbb R}|\partial_p^3 f(x,p)|\,dp&\le C(1+x_+),\\
 |\partial_x^j(f(x,p)-c_f\langle p\rangle)|&\le C_{j,K}\langle p\rangle^{1/2}
 \quad(x\in K),
 \qquad c_A=1,\quad c_Z=t ,
\end{aligned}
\tag{8}
$$

for every $j,k\ge0$ and compact $K$.

*Verification.* If $s\le1$, use $F$ above. It is smooth in $(p,m)$ through the origin by the even power series in $s$, and is bounded away from zero. Then $Z=x+\log F$, $A=\partial_t\log F$ give the required derivative bounds. For $s\ge1$ use

$$
 w_p=(tp-1)/s,\quad w_x=-tm^2/s-p/s,\qquad
 A_p=(p/s)\tanh w+(tp-1)\operatorname{sech}^2 w,\quad
 Z_p=w_p\tanh w-p/s^2 .
$$

For $m\ge1$, $w\ge ts-\log(1+2s)$, so derivatives falling on $\tanh w$ and on $\operatorname{sech}^2 w$ decay faster than any power of $s$. The remaining factors $p/s,1/s,p/s^2$ and their $x$ derivatives are bounded, and each $p$ derivative on these factors gains $1/s$. For $m\le1$, $s\ge1$, all positive-order derivatives of $w$ are bounded. The inequality $ts\le |w|+x+\log(1+2s)$ gives $s\le C(1+x+|w|)$. This controls the factor $p$ beside $\operatorname{sech}^2 w$.

For the second estimate the bulk terms in $f_{ppp}$ are bounded by $C/s^2$ on $s\ge1$. The extra terms for $m\le1$ are bounded by $C(1+s)\operatorname{sech}^2w$. For large positive $p$, $w_p\ge c_t>0$ and the preceding bound on $s$ makes their integral at most $C(1+x)$. For large negative $p$ they decay exponentially since $w\ge ts$. Bounded $p$ contributes a uniform constant. Finally, on compact $x$ and large $|p|$, $w=ts+O_K(\log(2+|p|))$ with positive-order $x$ derivatives bounded, $\tanh w$ approaches one exponentially, and $\log\cosh w=w-\log2+O(e^{-2w})$. This gives the last estimate including its derivatives.

**Local regularity of a compact adjoint vector.** Let $T=\operatorname{Op}(f)$ on $C_c^\infty$. Off the diagonal the kernel has absolute value at most

$$
 C(1+((x+y)/2)_+)|x-y|^{-3}
 \tag{9}
$$

by the second bound of (8) and three integrations by parts in distributions. On compact input and output sets subtract $c_f\langle D\rangle$ with $D=-i\gamma\partial_x$, and multiply the remaining symbol by a smooth compact cutoff equal to one at all intervening midpoints. The resulting operator $R$ maps $H^r$ to $H^{r-1/2}$ for $r=0,1/2,1$. Indeed its momentum kernel is bounded by
$C_N\langle\xi-\eta\rangle^{-N}\langle(\xi+\eta)/2\rangle^{1/2}$
by integration by parts in the midpoint using (8). Inserting the Sobolev weights leaves an integrable convolution majorant. With (9) on separated tails this proves $T\phi\in L^2$ on compact smooth tests and graph convergence under $H^1$ approximation with support in a fixed compact set. The real symbol gives symmetry.

For compactly supported $g\in D(T^*)$, choose a smooth compact output cutoff $\zeta=1$ on a neighborhood of its support. Distributionally

$$
 c_f\zeta\langle D\rangle g=\zeta T^*g-\zeta Rg .
$$

The complementary part $(1-\zeta)\langle D\rangle g$ is in $L^2$ by a separated-kernel bound as in (9). Starting with $g\in L^2$ gives $g\in H^{1/2}$, then $g\in H^1$ by the same identity. Since $c_f>0$, the earlier approximation proves $g\in D(\overline T)$.

**Uniform commutators.** Let $\chi_R(x)=\chi(x/R)$ for a real smooth cutoff supported in $[-2,2]$ and equal to one on $[-1,1]$, $R\ge1$. The operators $[T,\chi_R]$ are uniformly bounded. Here are details. Put

$$
 d_R(x,y)=\frac{\chi_R(y)-\chi_R(x)}{x-y}.
$$

All its fixed derivatives times $1+|(x+y)/2|$ are uniformly bounded. For $|x-y|\le R$ use an integral of $\chi_R'$ along the segment, whose midpoint has size $O(R)$ when that integral or its derivatives can be nonzero. For $|x-y|>R$ differentiate the quotient and use that at least one endpoint lies in $[-2R,2R]$ whenever a term is nonzero. By (9) the commutator kernel for $|x-y|\ge1$ is bounded by $C|x-y|^{-2}$.

For nearby unit intervals in $x,y$, integration by parts once in $p$ writes the commutator with amplitude $i\gamma\, d_R(x,y) f_p((x+y)/2,p)$. It and all its fixed $x,y$ derivatives are uniformly bounded by (8). Multiply by smooth cutoffs equal to one on each of the intervals and expand in a Fourier series in $x,y$ on translated boxes of fixed size. Repeated integration by parts gives absolutely summable bounds for the coefficients uniformly in $p,R$ and the interval locations. Each term is a bounded Fourier multiplier between two modulations, restricted to the two intervals. This bounds each nearby block uniformly. There are only finitely many offsets of nearby unit intervals, while the separated blocks obey the integrable kernel estimate. This proves the global bound. On compact smooth tests $[T,\chi_R]$ tends to zero strongly, hence on $L^2$ by uniform boundedness.

For $g\in\ker(T^*\mp i)$ the commutator identity tested against compact smooth functions gives $\chi_R g\in D(T^*)$ and
$T^*\chi_Rg=\pm i\chi_R g+[T,\chi_R]g$.
By the compact-support argument $\chi_Rg\in D(\overline T)$. Taking the imaginary part against $\chi_Rg$ yields $\|\chi_Rg\|\le\|[T,\chi_R]g\|\to0$. Thus both deficiency spaces vanish. This proves essential self-adjointness for $Z$ and $A$.


### 3.3 The second derivative factor $\partial_v z^2$

The transition of $B$ for positive momentum lies near $x=tp-\log(2p)$. Straighten its linear part by the shear $x=X+tp$. For the rest of this proof $X$ in a symbol denotes the new position variable. Conjugating by the free Fourier multiplier $U=\exp(-itD^2/(2\gamma))$ gives

$$
 U^*\operatorname{Op}(B)U=\operatorname{Op}(B(X+tp,p)).
$$

This follows directly in the momentum kernel from the phase $\exp(it(\xi-\eta)(\xi+\eta)/(2\gamma))$. Here $B$ is tempered, as also seen from the estimates below.

Let $\alpha(p)$ be a smooth cutoff zero for $p\le1$ and one for $p\ge2$. Put

$$
 r(X,p)=\alpha(p)p\,\operatorname{sech}(X+\log(2p))\quad(p>1),
 \qquad r=0\quad(p\le1).
$$

For all $j,k,N$,

$$
 \left|\partial_X^j\partial_p^k\big[B(X+tp,p)-r(X,p)^2\big]\right|
 \le C_{jkN}\langle p\rangle^{-N}
 \quad\text{uniformly in } X.
 \tag{10}
$$

For large positive $p$ and $x\ge tp/2$, $m\le e^{-tp/2}$, $s=p+O(e^{-tp}/p)$ and
$\operatorname{arsinh}(p/m)=x+\log(2p)+O(e^{-tp}/p^2)$.
The errors and all fixed derivatives in $X,p$ decay exponentially by the convergent expansions in $(m/p)^2$ in this region. Thus $w=-X-\log(2p)$ up to these errors. On $x<tp/2$ one has $w\ge c_t s-C_t$ by the $m\ge1$ or $m\le1$ estimates of Section 3.2, and $X<-tp/2$. Both terms and their derivatives decay rapidly. For large negative $p$ use $w\ge ts$. With bounded $p$, use $B=m^2/F^2$ for $m\le1$ and rapid decay as $m\to\infty$. This proves (10). The Weyl operator of the remainder is bounded and symmetric by integrating twice in $p$ off the diagonal and estimating the kernel directly near it.

We give a Fourier proof for $T=\operatorname{Op}(r^2)$ on Schwartz space. Write

$$
 a(u,p)=\frac1{2\pi\gamma}\int e^{-iuX/\gamma}r(X,p)\,dX.
$$

For $p>1$ this is $\alpha(p)p\exp(iu\log(2p)/\gamma)$ times the scaled Fourier transform of $\operatorname{sech}$. Thus $|\partial_p^j a(u,p)|\le C_{jN}\langle u\rangle^{-N}\langle p\rangle^{1-j}$. The analogous transform $b$ for $r^2$ obeys the estimate with $2-j$. These smooth symbols and kernels map Schwartz tests into Schwartz space. The momentum kernel of $T$ is $b(\xi-\eta,(\xi+\eta)/2)$, so $T:H^2\to L^2$ is bounded by the integrable convolution estimate. In particular $H^2\subset D(\overline T)$.

**Lower bound.** Put $R=\operatorname{Op}(r)$. At output $\xi$, input $\eta$, write $p_0=(\xi+\eta)/2$ and $u+v=\xi-\eta$. The kernel of $R^2-T$ equals

$$
 \int_{\mathbb R}
 [a(u,p_0+v/2)a(v,p_0-u/2)-a(u,p_0)a(v,p_0)]\,du .
$$

Scale the two shifts by $\theta\in[0,1]$ and expand at $\theta=0$. The linear term integrates to zero by $u\leftrightarrow v$. For the quadratic remainder the second derivative is bounded by $C_N\langle u\rangle^{-N}\langle v\rangle^{-N}$ for arbitrary $N$ uniformly in $p_0,\theta$. Indeed the two first derivatives have order zero in momentum. A term with two derivatives on one factor has a ratio of the two shifted momentum brackets, bounded by $1+(|u|+|v|)/2$. Arbitrary rapid decay absorbs this and the shifts. Thus $R^2-T$ is bounded on $L^2$, giving $T\ge-c$ by symmetry of $R$.

**Closing the domain.** Let $H_R$ be the real Fourier cutoff $\chi(D/R)$, here with $R\ge1$ denoting the cutoff scale. The double commutator $[H_R,[H_R,T]]$ has kernel

$$
 (\chi(\xi/R)-\chi(\eta/R))^2 b(\xi-\eta,(\xi+\eta)/2).
$$

Since $\langle(\xi+\eta)/2\rangle |\chi(\xi/R)-\chi(\eta/R)|\le C|\xi-\eta|$ by the same difference quotient bound as in Section 3.2, the kernels admit an integrable convolution majorant independent of $R$ and converge pointwise to zero. Their quadratic forms converge to zero on every $L^2$ vector by dominated convergence and Cauchy–Schwarz.

Choose $\lambda>c+1$ and suppose $(T^*+\lambda)g=0$. Since $H_Rg,H_R^2g\in H^2$, the identity on Schwartz tests extends by boundedness for fixed $R$.

$$
 0=\operatorname{Re}\langle g,(\overline T+\lambda)H_R^2g\rangle
  =\langle H_Rg,(\overline T+\lambda)H_Rg\rangle
   +\tfrac12\langle g,[H_R,[H_R,T]]g\rangle .
$$

It implies $H_Rg\to0$, hence $g=0$. The range of $\overline T+\lambda$ is closed by the strict lower bound and dense by this calculation, so the symmetric closure is self-adjoint. Adding the bounded symmetric remainder from (10) preserves essential self-adjointness. The shear preserves Schwartz space and $H^2$. Approximating Schwartz functions in $H^2$ by compact smooth functions now shows that $C_c^\infty$ is an operator core for the original $\operatorname{Op}(B)$ as well. The scalar $-1/k$ in (7) is real and finite on each tested fiber.

### 3.4 Restoring the corner coordinates

On compact subsets of the retained corners and $k\ne0$, $t$ lies in a compact subinterval of $(0,\infty)$ and the scalar factors $\log|k|$, $1/k$, $dt/dv$ are bounded. The estimates above give local uniform bounds for the actions on fixed compact tests and measurability by the kernel formulas. For any of the three fields, a deficiency vector on the total space, paired with arbitrary compact smooth functions in the parameter variables and a countable dense spectator set, would be a fiber deficiency vector almost everywhere. To see that the exceptional set can be fixed, use a countable set of compact smooth $x$ tests dense on each of a countable exhaustion of compact supports in the smooth test topology. The estimates in Sections 3.2 and 3.3 make this set a core on every fiber. All the fiber deficiencies vanish, so the total operator is essentially self-adjoint on the stated tensor tests. On these tests multiplication by a smooth bounded corner phase, in particular $\exp(i\lambda C)$, commutes with the action. Passing to the closed graph and using both phase signs proves strong commutation. Bounded Borel corner multipliers follow by spectral calculus.

### 3.5 A genuine matching freedom that drops out after differentiation

Let $\mathcal E$ contain $x$, the retained corners and spectators, leaving $k$ as the one external variable. Write $\widehat A$ for the self-adjoint operator of the symbol $A$ of (7) on $\mathcal E$, including the $t$ dependence on corner coordinates. Since $\partial_t A=B$ and $A|_{t=0}=-p$, the undifferentiated coordinate is

$$
 Z^2=u-\frac{A+p}{k}.
$$

This is an identity of symbols. The Weyl action of $u$ after the Fourier transform and the change $x=q-\log|k|$ is $i\gamma\partial_k+D/k$ by the chain rule, and the $D/k$ term cancels. Consequently the second coordinate on the indicated compact tests is

$$
 T_2=i\gamma\partial_k-\widehat A/k,\qquad
 T_2\,\mathcal U g=\mathcal U\,i\gamma\partial_k g,\qquad
 \mathcal U(k)=\exp(-i\log|k|\,\widehat A/\gamma).
 \tag{11}
$$

The identity holds on each half-line by the spectral theorem. The Weyl calculation for $(A+p)/k$ across mixed tests is justified by integrating the bound for $B/k$ from Section 3.1 in $t$. For the large positive $p$ case the lower bound on $\partial_{\log m} w$ is uniform down to $t=0$.

The minimal closed operator in this gauge is the derivative with domain $H^1_0(\mathbb R\setminus\{0\};\mathcal E)$. Indeed the gauge-transformed tests $\mathcal U^* f$ belong there. To approximate in that space it suffices to approximate $g(k)=g_0(k)b$ for a smooth compact $g_0$ supported away from zero and $b\in D(\widehat A^2)$, dense in $\mathcal E$. The function $\mathcal U g$ is compactly supported and continuously differentiable into $D(\widehat A)$ with its graph norm. Approximate it and its derivative uniformly in that norm by finite sums with smooth compact scalar coefficients and vectors in the core of $\widehat A$ from Section 3.4. One can first project onto increasing finite spans dense in the graph norm, using compactness of the two images, then mollify the scalar coefficients within the half-lines. Applying $\mathcal U^*$ yields $H^1$ convergence by (11).

The adjoint of this derivative is the derivative on the sum of the two $H^1$ half-line spaces. Integration by parts gives the difference of the two boundary inner products times $i\gamma$. Thus self-adjoint extensions are given in the gauge by

$$
 g(0+)=E\,g(0-)
$$

with $E$ unitary on $\mathcal E$. Indeed a self-orthogonal subspace for this difference pairing is the graph of a surjective isometry, since the two trace norms coincide there and any missing orthogonal direction would enlarge the orthogonal complement. The traces can be prescribed independently before extension. Because $\mathcal U$ commutes with $C$, choosing $E$ that mixes $h$ can break commutation of the **undifferentiated** coordinate. This classification concerns extensions of the compact tests away from $k=0$. A larger prescribed test space could constrain $E$.

Every extension contains these same tests at all $v>\epsilon$. Their strong derivative is the operator of $-(dt/dv)B/k$. To verify this, on fixed compact tests $\operatorname{Op}(B_t)$ is strongly continuous for $t>0$. In Section 3.3 the unitaries $U_t$ are strongly continuous on $H^2$ and $L^2$, the main operator is bounded from $H^2$ to $L^2$, and the remainder is norm continuous before undoing the shear. For the last assertion the bounds of (10) also hold for one $t$ derivative of the remainder, by the same estimates with additional polynomial factors. The weak integral identity $\widehat A_{t'}-\widehat A_t=\int_t^{t'}\operatorname{Op}(B_\sigma)d\sigma$ on compact tests therefore holds in norm on each such input. The parameter estimates are uniform on its compact corner and $k$ support. Any strong derivative taken on a common domain containing the tests is symmetric by differentiating the pairings there, and its closure must be the unique one proved in Section 3.3. Choosing a matching unitary for $Z^2$ alone cannot change that closure.

### 3.6 Closability of the weighted derivative

We show a domain fact used to test $e^{\widehat Z}\widehat B$, where $\widehat Z=\operatorname{Op}(Z)$ and $\widehat B=\operatorname{Op}(B)$ at one fixed fiber. In (7) the additional $\log|k|$ in $Z^1$ gives only a positive scalar factor in its exponential. Write $M(x)=\langle x\rangle$. We claim that

$$
 \|e^{-\widehat Z}f\|\le C\|Mf\|\quad(f\in D(M)),
 \qquad C_c^\infty(\mathbb R)\text{ is a core for } e^{-\widehat Z}.
 \tag{12}
$$

**A lower bound in position.** The proof of (8) gives two stronger estimates for $Z$. All mixed derivatives of $Z_p$ are uniformly bounded. Also $\int |\partial_p^j Z|\,dp\le C_j$ uniformly in $x$ for every $j\ge2$. For $j=2$ the only bulk terms are bounded by $C(m^2/s^3+1/s^2)$ on $s\ge1$, from differentiating $w_p$ and $p/s^2$. Both are uniformly integrable there. Higher derivatives obey the same bound with further inverse powers of $s$. Terms containing $\operatorname{sech}^2 w$ are integrable as in (8), now without the factor $1+s$. In particular the off-diagonal kernel of $\widehat Z$ obeys $C_j|x-y|^{-j}$ for every $j\ge2$.

There exist constants $c>0,C$ with

$$
 Z(x,p)\ge c e^{-x}-C-\log M(x),\qquad
 |\partial_x^j Z(x,p)|\le C_j(1+e^{-x})\quad (j\ge1).
$$

For $m\ge1$ use $w\ge ts-\log(1+2s)$, hence $Z\ge ts/2-C$, and differentiate $w_x,\log s$ as in (8). For $m\le1$, $s\ge1$ use $s\le C(1+x+|w|)$ and $\log\cosh w\ge|w|-\log2$. The small $s$ case follows from $Z=x+\log F$.

To transfer this to a form estimate, take a smooth real quadratic partition of unity $\sum_j\chi_j(x)^2=1$ subordinate to intervals of radius $\delta\le1$ about $x_j=j\delta$ with uniformly bounded overlap and derivatives of order $k$ bounded by $C_k\delta^{-k}$. Such a partition follows by normalizing translates of a bump positive on $(-1,1)$. The error in replacing $\widehat Z$ by $\sum_j\chi_j\widehat Z\chi_j$ is bounded for fixed $\delta$. Its kernel is multiplied by $\frac12\sum_j(\chi_j(x)-\chi_j(y))^2\le C\min(1,|x-y|^2/\delta^2)$. To justify this at the diagonal, factor out $(x-y)^2$ near it and use the absolutely convergent momentum transform of $Z_{pp}$.

On the $j$th localized test replace $Z(x,p)$ by the Fourier multiplier $Z(x_j,p)$. The form error is at most $C\delta(1+e^{-x_j})\|\chi_j f\|^2$ with $C$ independent of $\delta$. Indeed multiply the symbol difference by a fixed smooth cutoff in the rescaled midpoint $(x-x_j)/\delta$ that is one for absolute values at most one. Its derivatives of all fixed orders in the rescaled variable satisfy the same $C_j'\delta(1+e^{-x_j})$ bound with constants depending only on derivative order. Fourier expansion in that variable now gives an absolutely summable bound for the associated modulated multipliers, as in Section 3.2. Take $\delta$ sufficiently small to absorb the exponential error into $c e^{-x_j}$, and use $|\log M(x)-\log M(x_j)|\le\delta$ on each support. This proves on compact tests

$$
 -\widehat Z\le C+\log M .
 \tag{13}
$$

**Exponentiating the estimate.** A form bound alone cannot be exponentiated by operator monotonicity. Set $H=-\widehat Z$, $M_R=RM/(R+M)$, $R\ge1$. For $0\le a\le1$ one has

$$
 \|[M_R^a,H]M_R^{-a}\|\le C
 \tag{14}
$$

uniformly. Near the kernel diagonal use the amplitude proof in Section 3.2 with the divided difference of $M_R(x)^a/M_R(y)^a-1$. More explicitly the quotient $(M_R(x)^a/M_R(y)^a-1)/(x-y)$ and its fixed derivatives are bounded on $|x-y|\le4$, since the positive-order derivatives of $\log M_R$ are uniformly bounded. Away from the diagonal the ratio is bounded by $1+|x-y|$, since $M_R$ is increasing in $M$ and $M_R/M$ is decreasing. The kernel bound with $j=4$ gives the required integrable tail.

Define $H_R=H-\log(M/M_R)$ first on compact smooth tests. It is essentially self-adjoint by Section 3.2, since the added potential is smooth and bounded on compact sets and does not affect the cutoff commutator. Denote its closure by the same symbol. Equation (13) implies $H_R\le C+\log M_R$, which is bounded above for fixed $R$. Also $H_R\to H$ in strong resolvent sense by convergence on the common core. This follows by applying $(H_R-i)^{-1}$ to $(H-i)f$ on that core and using the uniform resolvent bound.

For $f$ in the core differentiate $g(s)=M_R^{1-s}e^{s H_R}f$ on $0\le s\le1$. The bounded weights preserve $D(H_R)$ by (14) and graph approximation. The derivative is

$$
 g'(s)=(H_R-\log M_R)g(s)+[M_R^{1-s},H_R]M_R^{s-1}g(s).
$$

Consequently $(\|g\|^2)'\le C'\|g\|^2$ independently of $R$. This gives $\|e^{H_R}f\|\le C''\|Mf\|$. Apply strong resolvent convergence to continuous compactly supported functions bounded in absolute value by $e^x$, then exhaust the spectral axis. The result is $\|e^H f\|\le C''\|Mf\|$, first on compact tests and then throughout $D(M)$ by closure.

For the core claim apply (14) to $M_R e^{iuH} f$ on the same tests. Differentiating its squared norm removes the $iH$ term, yielding $\|M_R e^{iuH}f\|\le e^{C|u|}\|M_R f\|$. Extend at fixed $R$ by continuity and let $R$ increase to infinity. Thus $D(M)$ is invariant under $e^{iuH}$ for all real $u$. If a vector is orthogonal to $(e^H+i)D(M)$, it is orthogonal to $e^{iuH}(e^H+i)f$ for all $u$ and $f\in D(M)$. Uniqueness of Fourier transforms of finite measures permits replacing $e^{iux}$ by any bounded Borel function of the spectral variable, in particular $(e^x+i)^{-1}$. The vector is therefore zero. This proves that $D(M)$ is a core of $e^H$. The norm estimate and approximation in $D(M)$ give (12).

**The product and the column.** If $f_j\to0$ and $e^{\widehat Z}\widehat B f_j\to g$ on the natural product domain, for compact smooth $b$ one has

$$
 \langle e^{-\widehat Z}b,g\rangle
   =\lim_j\langle b,\widehat B f_j\rangle
   =\lim_j\langle\widehat B b,f_j\rangle=0 .
$$

By (12) the vectors $e^{-\widehat Z}b$ have dense span because $e^{-\widehat Z}$ is injective and self-adjoint. Hence $g=0$. This proves closability even without an assertion of density of the product domain. The discarded scalar factors at each $k\ne0$ are finite. Closability passes to the natural direct integral by taking subsequences with almost everywhere norm convergence in each fiber. Likewise, if inputs tend to zero and the integral column in Section 2 converges in $L^2(ds;\mathcal H\oplus\mathcal H)$, pass to a subsequence converging almost everywhere in $s$. The first component is closed at each $s>\epsilon$ and the second is closable by the preceding proof. The limit is zero. This proves the remaining assertion of Proposition 2.

### 3.7 Application to an exactly constant initial interval

This proof also applies to the individual field factors on an interval where the retained radial basis functions are **exactly constant** next to $r=0$. If that interval has length $\delta$, the past characteristic triangle of each right-axis point $\epsilon<v<\epsilon+\delta$ only samples these constant data. Local uniqueness in (A.44) gives (7) with the endpoint values of the four coefficients. For an orthonormal radial basis $h_n$ used for both members of each pair, the collective normalization becomes

$$
 H^2=\frac{(L+1)^2}{4\pi}\sum_n h_n(0)^2 .
$$

An orthogonal change of configuration variables with the same change of momenta isolates the two pairs. No assumption that the Gaussian factors still separate in those directions is required.

See [the nested mode construction](nested_plateau.md) for a complete orthonormal basis with this property at every finite cutoff.

### 3.8 A positive classical field with an indefinite Weyl operator

There is a limitation on transferring nonlinear geodesic identities to these unique derivatives. Classically (7) implies

$$
 -k Z_t^2=\partial_t A=B=k^2e^{-2Z^1}=e^{-2Z}>0.
 \tag{15}
$$

**Proposition 3.** For every fixed $t,\gamma>0$, the quadratic form of $\widehat B=\operatorname{Op}(B)$ takes **both signs** on $C_c^\infty(\mathbb R_x)$. In particular, even as a form on these tests,

$$
 -k\,\widehat{Z_t^2}\ne k^2\exp(-2\widehat Z^1)
 \qquad (k\ne0).
 \tag{16}
$$

The left side is $\widehat B$. The right side has form $\|e^{-\widehat Z}f\|^2$, finite on the tests by (12).

**Proof.** Let $K(x,y)$ be the Weyl kernel of $B$ and $d(x)=K(x,x)$. For real momentum, with $s,m,F$ from Section 3.1,

$$
 F\ge \tfrac12 (1-p/s)e^{ts}\ge \frac{m^2}{4s^2}e^{ts},
 \qquad 0<B=\frac{m^2}{F^2}\le16m^{-2}s^4e^{-2ts}.
$$

Use $\sup_{s\ge0}s^4e^{-ts}=(4/(et))^4$ and $s\ge(m+|p|)/2$. It follows that $K$ is continuous, with

$$
 0<2\pi\gamma\,d(x)\le C_t\,m^{-2}e^{-tm/2},\qquad m=e^{-x}.
 \tag{17}
$$

Smooth test bumps of integral one concentrating at a point therefore give a strictly positive form. If the form were nonnegative on all tests, approximating two point masses in this manner would give

$$
 |K(X+a/2,X-a/2)|^2\le d(X+a/2)d(X-a/2).
 \tag{18}
$$

For each fixed real midpoint $X$, the right side is bounded by a constant depending on $X,t,\gamma$ times $\exp(-t e^{-X}\cosh(a/2))$ by (17). Thus

$$
 \widetilde B(p)=\int_{\mathbb R}e^{-iap/\gamma}K(X+a/2,X-a/2)\,da
$$

is entire in $p$ and equals $B(X,p)$ on the real axis by Fourier inversion.

Fix $m=e^{-X}>0$. The function $F(p)$ is entire by the power series in $p^2+m^2$. Also

$$
 |F(p)|\le(1+t|p|)e^{t(|p|+m)}
$$

by writing $\sinh(ts)/s=\int_0^t\cosh(us)du$. If $F$ had no zeros, it would have an entire logarithm $g$. On $|p|=R$, $\operatorname{Re}g$ is bounded above by $O(1+R)$ and has mean $\operatorname{Re}g(0)$. Hence its mean absolute value is also $O(1+R)$. Its second Fourier coefficient $g''(0)R^2/4$ then forces $g''(0)=0$. But direct differentiation gives

$$
 (\log F)''(0)=\frac{\sinh(tm)\,[tm\cosh(tm)-\sinh(tm)]}{m^2\cosh^2(tm)}>0 .
$$

Thus $F$ has a complex zero. The entire identity $\widetilde B F^2=m^2$, forced by agreement on the real axis, is impossible. This proves the proposition. In fact for every fixed midpoint, (18) fails for arbitrarily large separations, since a bound on the tails alone would suffice for the same contradiction. $\square$

**An elementary check with finite constants.** Take $t=1$, $\gamma=100$, $X=0$, $a=8$. Use $8/3<e<3$ to get $B\le81m^{-2}e^{-s}$ from the estimate preceding (17). Therefore

$$
 (2\pi\gamma)^2d(4)d(-4)
 \le324^2 e^{-(e^4+e^{-4})/2}<324^2(3/8)^{25}.
$$

At the midpoint $m=1$, $B\ge e^{-4}$ on $|p|\le1$ by $F\le e^s$. The cosine of $8p/100$ is at least $1/2$ there and nonnegative up to $|p|=18$. The absolute integral of the remaining tail is at most $162e^{-18}$. Hence

$$
 2\pi\gamma\operatorname{Re}K(4,-4)\ge e^{-4}-162e^{-18}>
 \frac1{81}-162(3/8)^{18}.
$$

These rational bounds already force a negative determinant. A reproducible check in standard Python follows.

~~~python
from fractions import Fraction as F
lower = F(1, 81) - 162*F(3, 8)**18
diagonal_product = 324**2*F(3, 8)**25
assert lower > F(1, 100) and diagonal_product < F(1, 10000)
~~~

**Consequence.** By continuity in the parameters, a negative test persists on a neighborhood of the chosen fiber and gives a compact wave packet in the total space. Section 3.5 also gives $\frac{d}{dt}\langle f,\widehat A_t f\rangle=\langle f,\widehat B_t f\rangle$ on these tests. At each positive $t$ there is a test on which this derivative is strictly negative. Changing the domain of the second coordinate cannot restore the undressed geodesic law (16). Equation (4.16) of the paper uses separate ordered squares, which remain positive wherever defined. The counterexample concerns an additional classical substitution and leaves those squares intact.

### 3.9 The ordered velocity cannot preserve the classical speed norm

The preceding sign test concerned an extra substitution. There is also a direct obstruction for the **sum of the two ordered squares** in (4.16). We work at fixed $t,\gamma>0$ in one fiber of Section 3.1. Changing from $v$ to $t$ removes the common scalar $dt/dv$. In the orthonormal target frame the initial squared speed is

$$
 E_0(f)=\|Df\|^2+\|mf\|^2,\qquad
 D=-i\gamma\partial_x,\quad m=e^{-x}.
$$

At $t>0$ the two factors are $\widehat A$ and $-\operatorname{sgn}(k)e^{\widehat Z}\widehat B$. Classically $A^2+e^{2Z} B^2=A^2+B=p^2+m^2$.

**Proposition 4.** There exist unit vectors $f_R\in C_c^\infty(\mathbb R)$ such that for all sufficiently large $R$,

$$
 \|\widehat A f_R\|^2+2\langle f_R,\widehat B f_R\rangle
       -\|e^{-\widehat Z}f_R\|^2
 \ \ge\ E_0(f_R)+\gamma^2/4 .
 \tag{19}
$$

All terms are defined, regardless of the domain of the second weighted derivative. The left side is a lower bound for the sum of the two squared norms whenever the latter exists as the natural product or its closure.

In particular, one cannot realize the velocity by a norm-preserving or contractive transport on **any core of the initial speed form**. More precisely, suppose the second component with its constant sign removed is a linear operator $Y$ satisfying the weak product test

$$
 \langle e^{-\widehat Z}g,Yf\rangle=\langle\widehat B g,f\rangle
 \qquad(g\in C_c^\infty).
 \tag{20}
$$

This follows on the natural product domain and on its closure by Section 3.6. If $\|\widehat A f\|^2+\|Yf\|^2\le E_0(f)$ holds on a subspace dense in $D(D)\cap D(m)$ in the norm $(\|f\|^2+E_0(f))^{1/2}$, both actions extend continuously in that norm. Closedness identifies the first action with $\widehat A$ and (20) passes to the limit. Taking $g=f=f_R$ in (20) and expanding $\|Yf_R-e^{-\widehat Z}f_R\|^2\ge0$ contradicts (19).

#### Proof of (19)

**A family of compact tests at fixed coupling.** Let $R\to\infty$ be momentum, $x_R=tR-\log(2R)$, $\sigma=\gamma/R$. On an auxiliary position line $X$ write $U_t=\exp(-itD_X^2/(2\gamma))$ with $D_X=-i\gamma\partial_X$. Define

$$
 (W_R u)(x)=e^{iRx/\gamma}(U_tu)(x-x_R),\qquad
 J_Ru=\eta((x-x_R)/R)\,W_Ru .
$$

Here $0\le\eta\le1$ is smooth, equal to one near zero and supported in $(-\delta,\delta)$ with $0<\delta<t/5$. For any bounded family of smooth $u$ supported in a fixed compact interval, $W_Ru$ with the phase removed is uniformly Schwartz relative to $x_R$. Thus $J_R$ preserves norms on those tests up to $O(R^{-\infty})$, denoting decay faster than every inverse power. The cutoff makes the tests compact in $x$ even in the presence of the exponentially growing potential at the left end.

Conjugation by $W_R$ sends the symbols

$$
 X=x-tp+\log(2R),\qquad P=p/R-1
$$

to the position $X$ and momentum $-i\sigma\partial_X$. This covariance of Weyl quantization follows from translations, modulations and the shear calculation in Section 3.3. For $|P|<1/2$ put

$$
 u_0=1+P,\qquad l=X+\log u_0,\qquad
 a=-u_0\tanh l,\quad z=\log\cosh l-\log u_0,\quad
 b=u_0^2\operatorname{sech}^2 l=e^{-2z}.
$$

Let $K$ be a small fixed closed interval centered at zero. Use smooth cutoffs $\zeta(X)$ equal to one on a neighborhood of $K$ and $\beta(P)$ equal to one for $|P|\le1/4$, of compact support in $\mathbb R$ and $(-1/2,1/2)$ respectively. Write $F_c=\zeta\beta F$ and $Q_\sigma$ for ordinary Weyl quantization in $(X,P)$ with parameter $\sigma$.

**Local comparison of the actual operators.** For compact smooth $u$ supported in $K$ we have

$$
 \left\|(1+\langle x\rangle/R)
  \big[\operatorname{Op}(G_R)J_Ru-J_R Q_\sigma(F_c)u\big]\right\|
   = O(R^{-\infty})
 \tag{21}
$$

for $(G_R,F)=(A/R,a),(Z+\log R,z)$. For $(B/R^2,b),(A^2/R^2,a^2)$ we only need the same comparison in a pairing against $J_R u$. All these estimates are uniform on bounded smooth test families with this support.

Here are the details of localization. First compare $G_R$ to the symbol $\beta(P)F(X,P)$ expressed in $(x,p)$. On $|x-x_R|\le2\delta R$ the kernel of the actual action on $J_Ru$ only uses midpoints $x'$ of size at least $c_t R$ for large $R$. When $|p/R-1|\le1/4$, we have

$$
 s=p+O(e^{-cR}),\qquad
 \operatorname{arsinh}(p/e^{-x'})=x'+\log(2p)+O(e^{-cR}).
$$

These errors and every fixed number of midpoint derivatives are exponentially small, so the same holds for the symbol difference. Outside this momentum interval all midpoint derivatives of both symbols are bounded by $C_j(1+R+|p|)^2$. This follows from Section 3.2 for positive midpoints, using $B=s^2-A^2$ for the last two comparisons. Integrate by parts arbitrarily many times in the input variable against the phase of frequency $(R-p)/\gamma$. The derivatives of the input after removing the modulation have uniformly bounded $L^1$ norms. The resulting bound integrates in $p$ to $O(R^{-\infty})$, uniformly on the indicated output interval.

For $|x-x_R|>2\delta R$ the input and output are separated by at least $|x-x_R|/2$. The off-diagonal bound (9) holds with $|x-y|^{-j}$ in place of $|x-y|^{-3}$ for every $j\ge3$, by the same derivative estimates in (8). Additional momentum derivatives only improve the bulk powers and preserve the bound by $C_j(1+s)\operatorname{sech}^2 w$ for the transition terms when $m\le1$. The offset $\log R$ has zero kernel there. The comparison symbol has momentum support of length $O(R)$ and every momentum derivative is bounded by $C_j(1+R+|x|+|y|)$ at the midpoint. Hence its entire kernel is bounded by

$$
 C_j R(1+R+|x|+|y|)\langle x-y\rangle^{-j}
$$

for any $j$. These bounds give the weighted tail in (21) and allow replacing $J_Ru$ by $W_Ru$ on input to the comparison symbol.

Conjugate the comparison symbol by $W_R$. In $Q_\sigma(\beta F)u$ inserting $\zeta$ changes the result by $O(R^{-\infty})$ in every Schwartz seminorm. Indeed the omitted midpoints are separated from $K$, and integration by parts in $P$ gives arbitrary powers of $\sigma/|X-Y|$ against at most linear growth in the midpoint. The same argument works after taking fixed derivatives of the output. The family $Q_\sigma(F_c)u$ is uniformly Schwartz, as follows by expanding the smooth compact symbol into its Fourier integral of modulations and translations by $\sigma$ times the Fourier variable. Therefore the output cutoff in $J_R$ can be restored with the stated error, proving (21).

**Comparison of the spectral exponential.** On the same tests,

$$
 \|e^{-\widehat Z}J_R u/R\|^2
    =\langle u,\exp(-2 Q_\sigma(z_c))u\rangle+O(\sigma^3).
 \tag{22}
$$

An operator norm bound for a positive exponential of the original field is unnecessary. In fact, writing $H_R=\widehat Z+\log R$, equation (12) and Hölder in the spectral measure give

$$
 \|e^{-\tau H_R}v\|\le C\|(1+\langle x\rangle/R)v\|
 \quad (0\le\tau\le1).
$$

To compare the evolutions, first construct a smooth compact family $u_\tau=u_{\tau,0}+\sigma u_{\tau,1}+\sigma^2 u_{\tau,2}$ supported in $K$, with $u_{\tau=0}=u$ and

$$
 (\partial_\tau+Q_\sigma(z_c))u_\tau=O(\sigma^3)\quad\text{in }L^2.
$$

For a compact smooth symbol $d$, its action on a fixed smooth test $v$ has expansion through order two with terms

$$
 \frac{(-i\sigma)^j}{j!}\,
 \partial_Y^j\!\left[(\partial_P^j d)((X+Y)/2,0)v(Y)\right]_{Y=X},
 \qquad j=0,1,2 .
$$

Indeed substitute $P=\sigma\xi$ in the kernel, use Taylor expansion, and integrate by parts in $Y$ for the remainder. Compact support and bounded derivatives give a bound $C_N\sigma^3|\xi|^3\langle\xi\rangle^{-N}$ after the $Y$ integral. The leading term is multiplication by $d(X,0)$. Equate coefficients in the evolution equation successively, solving the scalar equation with this multiplication term at each order and with zero initial condition above order zero. This gives the desired smooth family.

For the bounded operator $Q_\sigma(z_c)$, whose uniform bound follows by its Fourier integral, integration of the residual gives $u_1=\exp(-Q_\sigma(z_c))u+O(\sigma^3)$. For $J_Ru_\tau$ the residual under $\partial_\tau+H_R$ has the same order in the weighted norm by (21) and the support cutoff in $J_R$. Apply a bounded spectral interval projection of $H_R$, differentiate $e^{-(1-\tau)H_R}J_Ru_\tau$ with this projection and integrate. The preceding weighted estimate bounds the integrated error by $O(\sigma^3)$ independently of the interval. Exhausting the real line yields
$\|e^{-H_R}J_Ru-J_Ru_1\|=O(\sigma^3)$.
Norm preservation on the compact family $u_1$ proves (22).

**The sign at the transition.** For a real smooth compact symbol $d$, write

$$
 L_d=\det d'',\qquad
 S_d=(\nabla d)^T\operatorname{adj}(d'')\nabla d
$$

with derivatives in $(X,P)$. In operator norm,

$$
 \begin{aligned}
 Q_\sigma(d)^2&=Q_\sigma(d^2-\sigma^2 L_d/4)+O(\sigma^3),\\
 e^{-2Q_\sigma(d)}&=Q_\sigma\!\left(e^{-2d}
       [1+\sigma^2(-L_d/2+S_d/3)]\right)+O(\sigma^3).
 \end{aligned}
 \tag{23}
$$

To verify these expressions, multiply Fourier modes in the Weyl formula. The extra phase for frequencies $\xi,\eta$ is $\exp(-i\sigma(\xi_1\eta_2-\xi_2\eta_1)/2)$. Taylor expansion to second order under the Fourier integrals gives an operator norm remainder $O(\sigma^3)$ by rapid decay and unitarity. Constants can be included separately. The second order term in the product of $d$ and $g$ is
$-\sigma^2(d_{XX}g_{PP}-2d_{XP}g_{XP}+d_{PP}g_{XX})/8$.
Taking $g=d$ gives the first formula. For the exponential, the symbol
$e^{-\tau d}[1+\sigma^2(-\tau^2 L_d/8+\tau^3 S_d/24)]$
solves the equation for $\partial_\tau+Q_\sigma(d)$ to this order. The first-order bracket of $d$ and $e^{-\tau d}$ vanishes and the second-order differential combination is $e^{-\tau d}(-2\tau L_d+\tau^2 S_d)$. Integrate the uniformly bounded remainder from zero to two to get (23).

Take $u$ smooth of norm one supported in $K$. For $J_Ru$, subtract $E_0$ from the left side of (19) and divide by $R^2$. Since $p^2+m^2=A^2+B$, equations (21) and (22) give

$$
 \left\langle u,\left[Q_\sigma(a_c)^2-Q_\sigma((a^2)_c)
 +Q_\sigma(b_c)-e^{-2Q_\sigma(z_c)}\right]u\right\rangle+O(\sigma^3).
$$

The zeroth-order symbol cancels in a neighborhood of $K\times\{0\}$ by $b=e^{-2z}$. The test expansion used in (22) shows that such terms give $O(\sigma^3)$, including the constant term from the exponential. By (23) what remains is

$$
 \sigma^2\int |u(X)|^2
  \left[-L_a/4+b(L_z/2-S_z/3)\right](X,0)\,dX + O(\sigma^3).
 \tag{24}
$$

At $(0,0)$,

$$
 a''=\begin{pmatrix}0&-1\\-1&-1\end{pmatrix},
 \quad z''=\begin{pmatrix}1&1\\1&2\end{pmatrix},
 \quad \nabla z=(0,-1),\quad b=1 .
$$

Thus the coefficient is $1/4+1/2-1/3=5/12$. Take $K$ sufficiently small that the coefficient is greater than $1/3$ throughout it. Multiplying by $R^2$ and normalizing $f_R=J_Ru/\|J_Ru\|$ proves (19) since $R^2\sigma^2=\gamma^2$. $\square$

**Size and rank of the discrepancy.** The same calculation works with $K$ centered at any fixed $X$. Write $T=\tanh X$. At $P=0$ the respective order-$\gamma^2$ coefficients of
$\langle f,\widehat B f\rangle-\|e^{-\widehat Z}f\|^2$ and of the left side of (19) minus $E_0(f)$ are

$$
 c_B(X)=\frac{(1-T^2)(1-T)(1-2T-5T^2)}{6},
 \qquad
 c_E(X)=\frac{(1-T^2)(1-T)(5-7T-16T^2)}{12}.
$$

Indeed $L_z=(1-T^2)(1-T)$, $S_z=1-T^2+(1-T)T^2$, $L_a=(1-T^2)^2(2T-1)$. The first coefficient follows by omitting both $a$ terms in (24). Both coefficients are positive at $T=0$ and equal to $-5/64$ at $T=1/2$. On small fixed intervals about either point, choose an arbitrary finite-dimensional subspace of compact smooth amplitudes. The estimates are uniform on its unit sphere. For sufficiently large $R$, the corresponding packets span a subspace of the same dimension with both discrepancies bounded away from zero in the indicated direction. Also $J_Ru$ tends weakly to zero for fixed $u$, since its support escapes to the right. Thus even adding a bounded compact form correction cannot restore speed contraction on the stated core. A negative value of the lower bound alone does not prove a negative excess for the actual squared speed.

This result holds at every fixed positive $t$ and effective Planck parameter $\gamma$, with the original two-polarization symbols. The discrepancy is of order one in a lower bound on a squared speed of order $R^2$. It gives no contradiction to (4.16) by itself and does not test every possible weak pairing of the type in [the survival note](survival.md), Section 3.

### 3.10 A necessary tail condition for the weighted derivative

There is a stronger domain obstruction. At any fixed positive $t$ the second weighted derivative fails to act on a large class of smooth, rapidly decreasing vectors. This persists under integration over a positive-length interval of $t$. The next two propositions state precisely how large that class is. The argument takes account of propagation between the far left and far right of the $x$ line.

**Proposition 5.** For $0<\beta<1+\pi/(t\gamma)$ there is a constant with

$$
 \|1_{x<0}\,e^{-\beta x}w\|\le C_\beta\|e^{\widehat Z_t}w\|
 \qquad (w\in D(e^{\widehat Z_t})).
 \tag{25}
$$

The constant can be chosen uniformly on each compact positive $t$ interval with a strict common inequality for $\beta$.

#### Off-diagonal decay of the field

Suppress $t$ as a subscript unless needed. As a function of momentum, $F$ of Section 3.1 admits a positive Laplace representation

$$
 F(p)=\int_{-t}^t e^{rp}\,d\mu_{t,m}(r).
$$

Indeed $\partial_t^2 F=(p^2+m^2)F$, $F|_{t=0}=1$, $(\partial_tF)|_{t=0}=-p$. Iterate the integral equation

$$
 F_t(p)=e^{-tp}+m^2\int_0^t \frac{\sinh((t-u)p)}p\,F_u(p)\,du
$$

where here $F_t$ denotes the value at time $t$. The kernel is half the integral of $e^{rp}$ over $|r|\le t-u$. All iterated measures are positive and supported in $[-t,t]$, and their total masses sum to $\cosh(tm)$ by the equation at $p=0$. This proves the representation, also for complex $p$.

For real $p$, the second derivative $Z_{pp}=(\log F)''$ is the variance of $r$ under the tilt $e^{rp}d\mu/F(p)$. In particular $Z_{pp}\ge0$ and $\int Z_{pp}\,dp=2t$ since $Z_p\to\pm t$ at the two infinities by (8)'s formulas. For $|v|\le V<\pi/(2t)$,

$$
 |F(p+iv)|\ge\cos(tV)F(p),\qquad
 |Z_{pp}(p+iv)|\le \cos(tV)^{-2}\, Z_{pp}(p).
$$

The first inequality uses the real part. For the second, express $F''F-(F')^2$ as the double Laplace integral with weight $(r-r')^2/2$. For any fixed $V$ the same estimates hold with $1/2$ in place of $\cos(tV)$ if $m$ is sufficiently large. Indeed $Z_{pp}\le C/m$ uniformly for $m\ge1$ by differentiating $Z_p$ in Section 3.2. The bulk terms are $O(1/s)$ and terms containing $\operatorname{sech}^2w$ decay rapidly. Center the tilt at its mean and use $\cos(v(r-\mathbb E r))\ge1-v^2(r-\mathbb E r)^2/2$.

Consequently the off-diagonal Weyl kernel of $\widehat Z$ satisfies

$$
 |K_Z(x,y)|\le C_b |x-y|^{-2}e^{-b|x-y|},\qquad 0<b<\pi/(2t\gamma).
 \tag{26}
$$

For any prescribed $b>0$ the same bound holds when $(x+y)/2$ is sufficiently negative. To see this, use two momentum derivatives as in Section 3.6 and shift the integration contour for $Z_{pp}$ by $\pm i\gamma b$ with the sign of $x-y$. The variance bound is integrable uniformly over the intervening horizontal lines and controls the vertical edges by taking the real endpoints to infinity.

#### Iteration of a localized graph estimate

Take $M$ smooth and positive, equal to one for $x\le0$ and comparable to $1+x$ on $x>0$, with bounded derivatives of positive orders. In this paragraph we can take $M\ge1$. The proof of (12) gives

$$
 \|e^{-2\widehat Z}f\|\le C\|M^2 f\|.
 \tag{27}
$$

In detail, (13) holds for this $M$ since the estimate for $m\ge1$ did not need any logarithmic loss. In (14) allow powers through two. The ratio on the separated part is at most $C(1+|x-y|)^2$, so the kernel estimate with $j=4$ still gives an integrable bound. With $H_R$ as in Section 3.6 use $g(s)=M_R^{2-s}e^{sH_R}f$ for $0\le s\le2$. The same differentiation and spectral exhaustion give (27).

For $w\in D(e^{\widehat Z})$ set $w_{j,n}=\widehat Z^j 1_{[-n,n]}(\widehat Z)w$, $j=0,1,\ldots$. Uniformly in $n$,

$$
 \|M^{-2}w_{j,n}\|\le C_j\|e^{\widehat Z}w\|.
 \tag{28}
$$

Indeed pair with a test vector, moving $e^{-\widehat Z}\widehat Z^j 1_{[-n,n]}(\widehat Z)$ onto $M^{-2}$ times the test. Use $|\lambda|^j e^{-\lambda}\le C_j(1+e^{-2\lambda})$ and (27).

Define $W_\eta(x)=e^{-\eta x}$ for $x<0$ and $M^{-2}(x)$ for $x\ge0$. Suppose (28) holds for every $j$ with $M^{-2}$ replaced by $W_\eta$ for some $0\le\eta<\pi/(t\gamma)$. It then holds with $W_{\eta+1}$.

To prove the step, let $\chi_k(x)=\chi(x+k)$ with a smooth real cutoff supported in $[-1,1]$ and equal to one on $[-1/2,1/2]$, for integers $k$ sufficiently large. The lower bound retained in the proof of (13) is $\widehat Z\ge c e^{-x}-C-\log M$. Thus for $u=w_{j,n}$,

$$
 e^k\|\chi_k u\|\le C\left(\|\chi_k\widehat Z u\|
                                 +\|[\widehat Z,\chi_k]u\|\right).
 \tag{29}
$$

The commutators are bounded uniformly in $k$, by the near-diagonal argument for (14) and the separated-kernel bound for $Z$. Hence multiplication preserves the domain by core approximation. The lower bound used here holds on compactly supported domain vectors by localization of that approximation with a second cutoff identically one on their support.

Further,

$$
 \sum_{k\ge k_0} e^{2\eta k}\|[\widehat Z,\chi_k]u\|^2
       \le C_\eta\|W_\eta u\|^2.
 \tag{30}
$$

For input on $|y+k|\le4$ use the uniform commutator bound and sum with finite overlap. For the remaining input only the kernel $-\chi_k(x)K_Z(x,y)$ contributes, with $|x-y|\ge1$. It suffices by finite overlap on output to majorize the kernel

$$
 1_{\{x<-k_0+1,\ |x-y|\ge1\}}e^{-\eta x}|K_Z(x,y)|\,W_\eta(y)^{-1}
$$

by an integrable function of $x-y$. For midpoints sufficiently negative use (26) with $b>\eta+1$. The weight ratio grows at most as $C(1+|x-y|)^2e^{\eta |x-y|}$. For the other midpoints $-x\le |x-y|/2+C$, so the ratio is at most $C'(1+|x-y|)^2 e^{\eta |x-y|/2}$. Choose $\eta/2<b<\pi/(2t\gamma)$ in (26). This proves (30).

Multiply (29) by $e^{\eta k}$ and sum squares. The first term is controlled by the induction hypothesis at $j+1$ and the second by (30) at $j$. This proves the step. Starting at $\eta=0$ by (28), iterate in integer increments and decrease the exponent when needed for a final fractional step. This gives every exponent in (25). At $j=0$ the spectral truncations converge in norm, so lower semicontinuity gives (25) for $w$. All estimates are uniform on the indicated intervals by the strict margins in the contour shifts. $\square$

### 3.11 An obstruction even on one-sided Schwartz tests

Write $\mathcal S_+$ for the closed subspace of Schwartz functions supported in $[0,\infty)$, with its usual Fréchet topology. For $0\le\lambda<1$ let

$$
 \mathcal T_\lambda=\{f=e^{-\lambda x}g:\ g\in\mathcal S_+\},
$$

with topology transported from $\mathcal S_+$. All these tests have finite initial speed and lie in $D(\widehat B_t)$ by the $H^2$ estimate. They need not be compactly supported.

**Proposition 6.** The domain of $e^{\widehat Z_t}\widehat B_t$ is meagre in $\mathcal T_\lambda$ for every fixed $t>0$. Likewise for any nondegenerate compact interval $I\subset(0,\infty)$ the set of $f\in\mathcal T_\lambda$ with a measurable square-integrable second component on $I$ is meagre there. Both claims include the closure of the product and any realization obeying (20).

Here meagre means contained in a countable union of closed sets with empty interior. It does not exclude a dense linear domain. In particular, this statement alone cannot decide the status of every compact test or the existence of a nonzero vector of finite clock cost.

**Proof.** If (20) holds and $f\in D(\widehat B_t)$, then $Yf\in D(e^{-\widehat Z_t})$ and $e^{-\widehat Z_t}Yf=\widehat B_t f$, since the tests are a core of $e^{-\widehat Z_t}$ by (12). Thus $\widehat B_t f\in D(e^{\widehat Z_t})$ with output $Yf$. By (25) a necessary condition in the integrated case is

$$
 \int_J\int_{x<0}e^{-2\beta x}|(\widehat B_t f)(x)|^2 dx\,dt <\infty ,
 \tag{31}
$$

on every closed subinterval $J\subset I$ with $\beta<1+\min_{t\in J}\pi/(t\gamma)$. For the fixed-time version delete $dt$ and its integration. Choose $t_0$ in the interior of $I$ and $J$ sufficiently small around $t_0$, or use just the fixed $t_0$. Choose $\beta$ so that

$$
 \lambda+\frac{\pi}{t_0\gamma}<\beta<1+\min_{t\in J}\frac{\pi}{t\gamma}.
 \tag{32}
$$

We show that (31) defines a meagre subspace. The sets where its square root is at most an integer are closed in $\mathcal T_\lambda$ by local $H^2$-to-$L^2$ boundedness of $\widehat B_t$ uniform on $J$, truncating the output weight first. If one such set had interior, subtraction and rescaling would give an estimate of the square root of (31) by

$$
 C\sum_{j\le N}\sup_y(1+|y|)^N|\partial_y^j(e^{\lambda y}f(y))|
 \tag{33}
$$

for some finite $N$ and all $f\in\mathcal T_\lambda$.

Fix a real midpoint $X$. The putative bound (33) implies, for every $c<\beta-\lambda$,

$$
 |K_{B,t_0}(-R,R+2X)|\le C_{c,X}e^{-cR}\qquad(R\to\infty).
 \tag{34}
$$

Here is a localization proof which avoids loss of a fixed fraction of the exponent. Use input and output bumps of integral one and width $\delta=e^{-\nu R}$ centered at $R+2X$ and $-R$, respectively, and in the integrated case also a time bump at $t_0$. Take each fixed bump smooth and supported in $[-1,1]$ before scaling, with all moments of positive order less than $k$ zero. They exist by multiplying a positive interior bump by a polynomial using the invertible moment Gram matrix. The input belongs to $\mathcal T_\lambda$ for large $R$. Its bound (33) is at most $C_{k,X}(1+R)^N e^{\lambda R}\delta^{-N-1}$. Cauchy–Schwarz against the other bumps costs at most $C_k e^{-\beta R}\delta^{-1}$, including time.

The smeared kernel differs from the point value by $O_{k,X}(\delta^k)$. Indeed all its fixed derivatives in both endpoints and in $t$ are uniformly bounded for midpoints near $X$ and $t$ near $t_0$, independently of the separation. This follows from the momentum integral of $B$ since on compact midpoints its differentiated integrands decay exponentially at large $|p|$ up to polynomial factors, by (7). Apply Taylor's theorem and the moment conditions. First take $\nu>0$ so small that $\beta-\lambda-(N+2)\nu>c$, then $k$ so large that $k\nu>c$. This proves (34).

By Hermitian symmetry (34) controls both signs of the separation at fixed midpoint. The Fourier inversion argument of Section 3.8 now gives an analytic continuation of $B(X,p)$ to

$$
 |\operatorname{Im}p|< \gamma(\beta-\lambda)/2 .
$$

This is impossible for large fixed $X$. In fact let $p_X$ be the large positive solution of $t_0p_X=X+\log(2p_X)$. For $p=p_X+\zeta$, uniformly on compact complex $\zeta$ sets, choose the positive-real branch of $s$ near $p_X$. As $X\to+\infty$,

$$
 t_0s-\operatorname{arsinh}(p/e^{-X})=t_0\zeta+o(1).
$$

Hence $F=(e^{-X}/s)\cosh w$ has a zero with $\operatorname{Im}p\to\pi/(2t_0)$ by the simple zero of $\cosh(t_0\zeta)$ and Rouché's theorem. By (32) this zero is strictly inside the asserted strip for large $X$. The identity $F^2 B=e^{-2X}$ cannot hold there. This proves the claim. $\square$

The same obstruction applies to the integral in $v$ for the homogeneous fiber. On compact subintervals of $\epsilon<v\le1$ the change of parameter to $t$ and the remaining smooth positive factors are bounded above and below. One can also tensor the tests with a fixed nonzero smooth function of $k$ away from zero, corner variables on a small compact band and spectator variables in the coordinates of Section 3.4. Choose a common positive $t$ interval reached on that band below the specified upper $v$. The necessary integral (31) is then the same scalar test up to bounded positive factors. These results obstruct the assumption that a full Schwartz test space lies in the focusing domain even at finite mode count. They concern the homogeneous truncation and do not supply a continuum survival theorem.

### 3.12 Exclusion of every nonzero compact test at large effective commutator

The argument in Section 3.11 leaves compactly supported inputs undecided. We now resolve this question in a parameter range of the same homogeneous model. This is a statement about the actual ordering of the two field factors in the second square.

**Proposition 7.** If $t\gamma>4$, no nonzero $L^2$ vector with compact support in $x$ belongs to the domain of $e^{\widehat Z_t}\widehat B_t$, its closure or any operator satisfying (20). Thus on a time interval containing a set of positive measure with $t\gamma>4$, the weighted derivative column excludes every such input. No regularity assumption on a compactly supported input is needed.

One can achieve this regime at fixed physical parameters and fixed positive $t$ by increasing the angular cutoff of Section 3.1. The conclusion is a restriction on possible domains even at individual finite resolutions. A linear domain avoiding every nonzero compact test can still be dense. No statement about its density follows from Proposition 7.

#### Reduction and strategy

Shift the position by $\log t$ and scale momentum by $t$. More precisely, use $x_{\rm new}=x_{\rm old}-\log t$, $p_{\rm new}=tp_{\rm old}$. The new Weyl parameter is $g=t\gamma$, and the symbols become those at time one, with $\log t$ added to $Z$ and $B$ multiplied by $t^{-2}$. Drop the new labels and these harmless scalar factors in the rest of the proof. Suppose $f\in L^2$ is supported in a fixed compact interval and satisfies (20). Such $f$ belongs to $D(\widehat B)$ by the kernel bounds below and the essential self-adjointness in Section 3.3. Therefore $w=\widehat B f$ is in $D(e^{\widehat Z})$ by the argument of Proposition 6.

The $j=1$ estimate established in proving (25) yields

$$
 \int_{R_0}^\infty e^{2\beta R}|(\widehat Z w)(-R)|^2\,dR<\infty
 \qquad \left(\beta<1+\frac\pi g,\quad 0<\beta\right).
 \tag{35}
$$

Here $\widehat Z w$ can be interpreted by testing $w$ against $\widehat Z$ on compact smooth functions. The spectral truncations of $w$ converge in $L^2$ and their $\widehat Z$ images converge as distributions, so the uniform weighted estimate passes to the limit on the left half-line.

We compute the kernel $L(-R,z)$ of $\widehat Z\widehat B$ for $z$ in any fixed compact set. The essential contribution comes from intermediate positions near $R$. The required asymptotic is

$$
 L(-R,z)=C_g R^{3/2+\pi/g}e^{-\kappa R/g}e^{i\phi_g(R)}
 \left[e^{-iz\log R/g}\,e^{i(z-z^2/2)/g+\pi z/(2g)}
     +O_g((1+\log R)^2/\sqrt R)\right],
 \tag{36}
$$

where $C_g\ne0$, $\phi_g(R)$ is real and $6.66<\kappa<6.68$. The error is uniform on each such compact set.

**How (36) implies the claim.** Since $g>4$, choose $\kappa/g<\beta<1+\pi/g$. Set $h(z)=f(z)\exp(i(z-z^2/2)/g+\pi z/(2g))$ and let $\mathcal F h(s)=\int e^{-isz}h(z)dz$. Equations (35) and (36), followed by $s=\log R/g$, imply

$$
 \int_0^\infty e^{c s}|\mathcal F h(s)|ds<\infty
 \quad\text{for every }0<c<g/2.
$$

Indeed the error in brackets times $\|f\|_1$ has this property, while (35) gives exponential damping in $R$ in the weighted $L^2$ estimate of the full bracket integrated against $f$. Cauchy–Schwarz bounds its weighted $L^1$ integral.

For $\operatorname{Im}\xi>0$ the Cauchy transform $\int h(z)/(\xi-z)\,dz$ equals $-i\int_0^\infty e^{i\xi s}\mathcal F h(s)ds$. It therefore extends analytically through the entire real line into a strip below. This extension agrees with the lower-half-plane Cauchy transform by continuing first outside the compact support. The resulting entire function vanishes at infinity and hence is zero. Expanding at infinity shows that all moments of $h$ vanish. Polynomial density on the compact support implies $h=f=0$.

We prove (36) in four steps below. All variables in the complex contour calculations have time normalized to one.

#### Step 1. Zeros and the two kernels

Use $X$ for a real midpoint and let $m=e^{-X}$. Every zero of $F(p)=\cosh s-p\sinh(s)/s$ has $s\ne0$, and

$$
 p=a\coth a,\qquad \sinh a/a=\pm i e^X,\qquad a^2=p^2+m^2.
$$

Choose $\operatorname{Re}a>0$, since purely imaginary $a$ is impossible. For a lower-half-plane zero write $a=u-i v$. Separating real and imaginary parts gives

$$
 u\tanh u=-v\tan v,\qquad
 p=u\tanh u-i v\coth u,\qquad
 m^2=\frac{u^2}{\cosh^2u}+\frac{v^2}{\sinh^2u}.
 \tag{37}
$$

Thus $v>0$. For each $j\ge0$ there is one solution with $(j+1/2)\pi<v<(j+1)\pi$. On this interval $-v\tan v$ decreases strictly from infinity to zero, so $v=v_j(u)$ is decreasing. The last expression in (37) decreases strictly from infinity to zero as $u$ increases. Indeed the first term is decreasing for $u\tanh u\ge1$. Otherwise its derivative is at most $2u/\cosh^2u$, smaller than $2v^2\coth u/\sinh^2u$ since then $u<2<v^2$. This proves existence and uniqueness on every branch. The roots are simple by differentiation at a zero,
$F'(p)=(p-1)m^2\sinh(a)/a^3$.
The upper roots are the conjugates. Denote the first lower root by $p_-(X)$ and the first upper one by $p_+(X)$.

For $x<y$ the off-diagonal kernel of $\widehat Z$ is

$$
 K_Z(x,y)=-\frac1{|x-y|}\sum_{\operatorname{Im}p_j<0}
                 e^{i(x-y)p_j/g},\qquad X=(x+y)/2 ,
 \tag{38}
$$

using all lower roots at that midpoint. Indeed $F$ is entire of exponential type by Section 3.8. The Hadamard factorization theorem for entire functions of order at most one gives $(\log F)''=-\sum_j(p-p_j)^{-2}$ over both sets of roots. The series is uniformly absolutely convergent on the real axis by (37), so it can be transformed in distributions. Fourier transformation of each double pole by residues and division by $-(x-y)^2/g^2$ gives (38). The resulting series converges absolutely away from the diagonal. For $|x-y|\ge1$ all terms beyond the first contribute at most $C_g |x-y|^{-1}\exp[-3\pi |x-y|/(2g)]$.

For $\widehat B$ at $y>z$ and $Y=(y+z)/2$ large, write $P=p_+(Y)$. The principal part of $B(Y,p)$ there is $d_2(Y)/(p-P)^2+d_1(Y)/(p-P)$. Uniformly for these real midpoints,

$$
 K_B(y,z)=\frac{i}{g}e^{i(y-z)P/g}
       [d_1+i(y-z)d_2/g]+O_g((1+Y)^3e^{-4(y-z)/g}).
 \tag{39}
$$

Indeed the contour $\operatorname{Im}p=4$ lies between the first and second upper roots for large $Y$, by (37). On this line $|F(p)|\ge c F(\operatorname{Re}p)$ uniformly for large $Y$. For large positive $\operatorname{Re}p$, take $s\sim p$ in the exponential representation of $F$. Its two terms are $e^{-p}(1+o(1))$ and $m^2 e^p(1+o(1))/(4p^2)$ with $m=e^{-Y}$. Their limiting relative phase is $8$ modulo $2\pi$, separated from $\pi$. For large negative $\operatorname{Re}p$, the $e^{-p}$ term dominates. On bounded real parts use $F\to e^{-p}$. Finally $\int B(Y,p)dp\le C(1+Y)^3$ on the real line by $B\le s^2$ up to $|p|\le C'(1+Y)$ and the exponential tail bound of Section 3.8 beyond, with $C'$ large. Contour displacement and the double pole residue give (39).

For later deformation, $P(Y)$ and $d_j(Y)$ continue analytically for large $\operatorname{Re}Y$ with $|\operatorname{Im}Y|\le C\operatorname{Re}Y$, for any fixed $C$. With $l_Y=\log(2Y)+i\pi/2$ the uniform expansions are

$$
 P(Y)=Y+l_Y+l_Y/Y+O((1+\log|Y|)^2/|Y|^2),
 \qquad d_2=-P^2(1+O(1/P)),\quad d_1=O(P).
 \tag{40}
$$

For the first, use $p$ near $Y+l_Y$ and solve
$s-Y-\log(p+s)=i\pi/2$ with $s=p+O(e^{-2\operatorname{Re}Y}/|p|)$. The branches are chosen near the positive real half-plane. The equation is a contraction in $p$ on the unit disk about $Y+l_Y$ after subtracting the term $p$ from $s$ and moving the remainder to the right. Expansion of the logarithm gives (40), and (37) identifies the branch on the real axis. For the Laurent coefficients use $B=s^2\operatorname{sech}^2 w$ with $w=s-Y-\log(p+s)$, $w_p=(p-1)/s$. Thus $d_2=-s^4/(P-1)^2$ at $P$, and $d_1$ has the stated order by one differentiation of the regular terms.

For completeness $K_B(y,z)$ with $z$ compact decays superexponentially as $y\to-\infty$, also after any fixed number of endpoint derivatives. This follows directly by integrating the differentiated symbols at $m=e^{-(y+z)/2}\to\infty$. For $m\ge1$ and $s$ large they are bounded by polynomial factors times $e^{-c s}$ by Section 3.2. The corresponding right tail is exponentially small by (39), and the kernel is continuous on compact sets. Consequently it sends $L^2$ inputs of compact support to $L^2$ and computes the adjoint action on those inputs, proving the claimed domain inclusion for $\widehat B$.

#### Step 2. A contour through a simple saddle

Parameterize the first lower root by

$$
 X(a)=a-\log(2a)+i\pi/2+\log(1-e^{-2a}),\qquad
 p(a)=a\coth a,\qquad H(a)=X(a)-p(a).
$$

These are analytic in $\operatorname{Re}a>0$ with principal logarithms in this formula. On $a=u-i v_0(u)$ of (37), $X(a)$ is the real midpoint, increasing from $-\infty$ to $\infty$, and $p(a)=p_-(X(a))$. This follows from $e^{X(a)}=i\sinh(a)/a$ and the branch with $\pi/2<v_0<\pi$.

There is a solution $a_*$ of $\sinh a_*=-a_*$ within $10^{-5}$ of $c=2.25073-4.21239i$. At this point

$$
 X_*:=X(a_*)=-i\pi/2,\quad H'(a_*)=0,\quad
 h_*:=\operatorname{Im}H(a_*)\in(2.548,2.551),
 \qquad \kappa=\pi/2+2h_* .
$$

The value of $X_*$ follows by the chosen logarithms, and $H'=-1/a+a/\sinh^2a$. Let $d=2/5-i$. There is a real $s_0\in(-1.6,-1.5)$ such that $a_*+d s_0$ lies on the real-midpoint first-root curve. Along the ray $a=a_*+d s$, write $h(s)=\operatorname{Im}H(a)$, so $h(0)=h_*$. We use the bounds

$$
 \begin{array}{ll}
 h''(s)>0.07 & (|s|\le1/2),\\
 h(s)>2.57 & (-1.6\le s\le-1/2\ \text{or }s\ge1/2).
 \end{array}
 \tag{41}
$$

Here are elementary details and a reproducible certificate for the small numerical bounds. At $c$, $|\sinh c+c|<2\cdot10^{-5}$ and $|\cosh c+1|>4$. The second derivative of $\sinh a+a$ has modulus below six in the disk. Comparison with the linear term on its circle of radius $10^{-5}$ gives the stated root by Rouché's theorem. Along $c+ds$ the imaginary part of $X$ is above $0.01$ at $s=-1.6$ and below $-0.08$ at $s=-1.5$, and $|X'|<2$ there and under the shift $c\mapsto a_*$. At an intervening zero of that imaginary part we have $\pi/2<-\operatorname{Im}a<\pi$, as required.

For the second derivative on $[-1/2,1/2]$, the grid with mesh $1/50$ using $c$ gives values above $0.12$. On this segment including the small shift, $4<|a|<5.5$ and $\operatorname{Re}a>2.05$. The variation bound $|d|^3|H'''(a)|<4$ follows by differentiating

$$
 H''(a)=1/a^2+(1-2p(a))/\sinh^2 a .
$$

Thus mesh and center errors are less than $0.041$. On $[-1.6,-1/2]$ the grid gives $h>2.60$ and $|d H'|<2$ by the formula for $H'$, so the errors there are below $0.021$. For $s\ge1/2$ use

$$
 h(s)\ge \pi/2+\arctan\frac{-\operatorname{Im}a}{\operatorname{Re}a}
               -\frac{1+2|a|}{e^{2\operatorname{Re}a}-1}>2.57 .
$$

The ratio in the arctangent increases along the ray and the error decreases by differentiation. Evaluate at $s=1/2$ using the disk about $c$.

The following standard Python checks use rational arithmetic. The exponential Taylor remainder for modulus below eleven at degree sixty is at most $11^{61}/(61!(1-11/62))<10^{-20}$. The final coordinate roundings cost at most another $10^{-20}$ each. The arctangent and logarithm series errors in the displayed ranges are bounded by $(2/3)^{91}/91$ and $(1/20)^{11}/(11(1-1/20))$. Use $|\pi-3.14159265359|<10^{-12}$. These errors change the checked values by less than $10^{-9}$, since $|a|>3$, $|1-e^{-2a}|>0.94$ on the grid, and the residual and derivative tests at $c$ have only additions and squaring.

~~~python
from fractions import Fraction as F

class C:
    def __init__(self, x, y=0):
        self.x, self.y = F(x), F(y)
    def __add__(a, b):
        return C(a.x+b.x, a.y+b.y)
    def __sub__(a, b):
        return C(a.x-b.x, a.y-b.y)
    def __mul__(a, b):
        return C(a.x*b.x-a.y*b.y, a.x*b.y+a.y*b.x)
    def n2(a):
        return a.x**2+a.y**2
    def __truediv__(a, b):
        u = a*C(b.x, -b.y)
        return C(u.x/b.n2(), u.y/b.n2())

one, two = C(1), C(2)
def exp60(z):
    assert z.n2() < 121
    b = one
    for j in range(60, 0, -1):
        b = one+z*b/C(j)
    return C(round(b.x, 20), round(b.y, 20))

def sample(s):
    a = c+d*C(s)
    r = exp60(C(-2)*a)
    p = a*(one+r)/(one-r)
    pp = d*d*(one/(a*a)+(one-two*p)*C(4)*r/((one-r)*(one-r)))
    x = a.x/(-a.y)
    assert 0 < x < F(2, 3) and r.n2() < F(1, 20)**2
    angle = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(45))
    power, log_im = one, F(0)
    for j in range(1, 11):
        power = power*r
        log_im -= power.y/j
    X_im = a.y+F("3.14159265359")-angle+log_im
    return X_im, X_im-p.y, pp.y

c, d = C("2.25073", "-4.21239"), C("0.4", -1)
e, f = exp60(c), exp60(C(-1)*c)
assert ((e-f)/two+c).n2() < F(2, 10**5)**2
assert ((e+f)/two+one).n2() > 16
assert sample(F(-8, 5))[0] > F("0.01")
assert sample(F(-3, 2))[0] < F("-0.08")
assert F("2.549") < sample(0)[1] < F("2.550")
assert min(sample(F(k, 50))[1] for k in range(-80, -24)) > F("2.60")
assert min(sample(F(k, 50))[2] for k in range(-25, 26)) > F("0.12")
~~~

#### Step 3. Reduction of the composition to the saddle integral

For $x=-R$ and $z$ compact, let $y$ be the intermediate position, $X=(y-R)/2$ and $Y=(y+z)/2$. We first justify keeping only the leading terms of (38) and (39) and only the range

$$
 y\ge R+2X(a_*+d s_0).
$$

All errors from this restriction are $O_g(e^{-6.70R/g})$ for large $R$.

For $|y+R|\le2$ use a smooth cutoff equal to one at distance at most one. The local $\widehat Z$ action on the cutoff times $K_B(\cdot,z)$ is superexponentially small. Indeed the kernel integral with the $Z$ symbol is bounded by $C e^R$ times the supremum of the first four input derivatives including order zero, by $|Z|\le |X|+s$, the midpoint bounds of Section 3.6 and integration by parts in $y$ at $|p|>1$. The inputs have the superexponential bounds of Step 1. This also justifies the distributional composition near its singular diagonal. On the remaining part with $y\le0.92R$ the midpoint $X\le-0.04R$ is large negative. The shifted-contour argument in Section 3.10 permits a shift of size $R^2$ in momentum here. Its variance criterion is $C R^4 e^X<1/2$, so the kernel at separation at least one has a uniform exponential bound $C_g e^{-R^2/g}$ times the inverse squared separation.

For $0.92R\le y\le R+2X(a_*+d s_0)$, the magnitude of the first negative imaginary part in (37) is at least $2.80$. At $s_0$ this follows from $v>2.612$ and $u<1.651$ in $v\coth u$, and the magnitude increases toward smaller real midpoints. Thus (38) and (39) give a damping coefficient in units of $R/g$ of at least $1.92\cdot2.80+0.92\pi/2>6.8$, up to polynomial factors and constants uniform for compact $z$. On the retained range, the higher roots in (38) contribute a coefficient at least $3\pi+\pi/2$ in the product and the remainder in (39) contributes at least $\pi+4$. All the estimates are integrable in $y$ with at most polynomial prefactors in $R$.

Using $y=R+2X(a)$, the remaining integral is

$$
 \begin{aligned}
 &\int_{\mathcal C} D(a,R,z)e^{i\Theta(a,R,z)/g}\,da,\\
 &D=-\frac{i X'(a)}{g(R+X)}
             [d_1(Y)+i(R+2X-z)d_2(Y)/g],\\
 &\Theta=-2(R+X)p(a)+(R+2X-z)P(Y)\\
 &\hspace{14mm}=(R^2-z^2)/2+2(R+X)H(a)+(R+2X-z)(P(Y)-Y).
 \end{aligned}
 \tag{42}
$$

At first $\mathcal C$ is the curve of first lower roots from $a_*+ds_0$ toward infinity. Deform it to $a_*+ds$, $s\ge s_0$. On and between the two paths $\operatorname{Re}a$ is bounded below by a positive constant and $|\operatorname{Im}a|\le C(1+\operatorname{Re}a)$. Thus $\operatorname{Re}X$ is bounded below and grows like $\operatorname{Re}a$ at infinity. Uniformly for large $R$, $Y$ lies in the sector of (40), and $R+X$ does not vanish. The integrand is analytic there. To close the contour on a vertical segment with $\operatorname{Re}a\to\infty$ at fixed $R$, use

$$
 H(a)=-\log(2a)+i\pi/2+O((1+|a|)e^{-2\operatorname{Re}a}),
 \qquad
 P(Y)-Y=\log(2a)+i\pi/2+O_R((1+\log|a|)/|a|).
$$

The terms in $X\log(2a)$ cancel in (42), giving $\operatorname{Im}\Theta=2\pi\operatorname{Re}a+O_R(1+\log|a|)$ along the closing segment. Its contribution vanishes.

#### Step 4. Uniform control of the deformed tails and the asymptotic

Write $a=a_*+ds$ on the deformed ray. On bounded $s$ intervals, $\operatorname{Im}\Theta/R$ converges uniformly to $\pi/2+2h(s)$. By (41) the limiting minimum occurs only at zero. To show the unbounded parts cannot compete, consider any sequence $s,R\to\infty$. Put $d_0=2/5$ and $\theta=\arctan(1/d_0)$.

* If $s/R\to0$, the limit of $\operatorname{Im}\Theta/R$ is $3\pi/2+2\theta$. To see the cancellation of large real logarithms, combine the log terms in (42) as $-(R+z)\log(2a)+(R+2X-z)\log(Y/a)$. The possible error from $(X/R)\log|Y/a|$ vanishes as $O((s/R)(1+\log(R/s)))$.
* If $2s/R\to r\in(0,\infty)$, put $v=1+dr$. The limit is

$$
 \operatorname{Im}\{v\log v-(1+v)\log(v-1)+i\pi(v+1/2)\}.
$$

This follows by substituting $2X/R\to dr$ and $2Y/R\to v$ in the same combined logarithms and using (40). Equivalently the limit is

$$
 3\pi/2+2\theta+\pi d_0r+
       \int_0^1\arg(dr+u)\,du
 \ \ge\ 3\pi/2+2\theta+
       r\left(\pi d_0-\log(1+1/(d_0 r))\right)>6.75 .
$$

For the first inequality use $\arctan x\le x$ for $x\ge0$. For the last, at the unique minimum of the last $r$-term, $q=1/(1+d_0 r)$ solves $-\log(1-q)-q=\pi d_0$, so $q>0.87$. The minimum is $-(1-q)/d_0>-0.325$, while $3\pi/2+2\theta>7.09$.
* If $s/R\to\infty$, then $\operatorname{Im}\Theta/s\to2\pi d_0>0$. In the combined logarithms use $\log(Y/a)=O((R+\log s)/s)$.

These sequential limits imply a uniform strict exponential margin outside any fixed small neighborhood of $s=0$, with the bound $\operatorname{Im}\Theta\ge \pi d_0 s$ when $s$ is larger than a sufficiently large constant times $R$. Since $D$ grows at most polynomially in $R+s$, the tails are negligible in (36).

Finally put $L_R=\log R+i\pi/2$. Uniformly near $s=0$, (40) gives

$$
 \begin{aligned}
 D&=-\frac{R^2 X'(a)}{4g^2}
           \left(1+O((1+\log R)/R)\right),\\
 \Theta&=R^2/2+R L_R+2R H(a)+(2X+2)L_R+2XH(a)+2X\\
 &\hspace{14mm}-z L_R+z-z^2/2+O((1+\log R)^2/R).
 \end{aligned}
 \tag{43}
$$

At $a_*$ one has $X'=(p-1)/a\ne0$. Substitute $s=u/\sqrt R$ in (42) and expand $H$ at $a_*$. The quadratic term in the exponent is $i d^2 H''(a_*)u^2/g$ and has strictly negative real coefficient by (41). The leading constant, apart from the phase and the constant factors from (43), is

$$
 -\frac{d X'(a_*)}{4g^2}
       \int_{\mathbb R}\exp(i d^2 H''(a_*)u^2/g)\,du\ne0 .
$$

For an explicit remainder estimate use $|u|\le R^{1/10}$ in the Taylor expansion. The phase errors there are bounded by $C_g(|u|^3/\sqrt R+|u|(1+\log R)/\sqrt R+(1+\log R)^2/R)$, and the amplitude after division by $R^2$ has variation $O(|u|/\sqrt R+(1+\log R)/R)$. Their Gaussian integrals are $O_g((1+\log R)^2/\sqrt R)$. The remaining local part is negligible by $h(s)-h_*\ge0.035s^2$ from (41), which dominates the $O(|s|\log R)$ change from the lower-order terms.

The imaginary parts of $R L_R+2R H(a_*)$ and $(2X_*+2)L_R$ are $\kappa R$ and $\pi-\pi\log R$, respectively. Together with the $R^2/\sqrt R$ amplitude and the $z$-dependent terms in (43) these give precisely (36). This proves Proposition 7. $\square$

**Application to compact tests of the original finite angular model.** At a fixed angle and fixed upper endpoint $v_0>\epsilon$, take compact corner bands on which $t(v_0)\gamma>4$ and $k$ lies in a compact set away from zero. Nonzero inputs compactly supported in $x$ on these bands cannot have a finite natural weighted column up to $v_0$. Indeed the excluded set of times on every such fiber has positive measure, and a finite column would have fiber values almost everywhere. The conclusion also applies to a closure obtained by graph limits, since those limits retain (20) almost everywhere by passing to subsequences. This excludes an entire natural test class for the product despite essential self-adjointness of its individual factors. It does not exclude tails carefully correlated across the two ends of the position line.

### 3.13 Exclusion of Gaussian and finite occupation inputs

The leading Fourier transform in (36) may be much smaller than the displayed error for a Gaussian input. A second contour shift handles this case. This produces a direct obstruction for the usual finite occupation tests.

**Proposition 8.** In Proposition 7 the same domain exclusion holds for every nonzero finite sum of functions

$$
 f(z)=P_0(z)\exp(-b z^2+c z),\qquad
 \operatorname{Re} b>0 ,
 \tag{44}
$$

with complex coefficients and polynomial $P_0$. This includes the ordinary oscillator vacuum, finite occupation tests and finite linear combinations of translated Gaussians. The shift of coordinates used in Proposition 7 preserves this class.

**Proof for one summand.** Work in the time-one variables of Proposition 7. These inputs belong to $D(\widehat B)$ by Section 3.3. If they were in the domain of the weighted component, (35) would again be necessary. We show that the output on its left side has the asymptotic

$$
 (\widehat Z\widehat B f)(-R)
  = C_g R^{3/2+\pi/g}e^{-\kappa R/g} e^{i\phi_g(R)}
       \sqrt{\pi/b'}\,e^{c_R^2/(4b')}\,P_0(z_R)\,(1+o(1)),
 \tag{45}
$$

where

$$
 b'=b+i/(2g),\qquad c_R=c+\pi/(2g)+i(1-\log R)/g,\qquad
 z_R=c_R/(2b').
$$

The square root uses the branch positive on the positive axis. Since $|z_R|$ grows linearly in $\log R$, the extra Gaussian factor and polynomial lose at most $\exp(-C(1+\log R)^2)$ in the lower bound for the absolute value. This is incompatible with (35) for $\beta>\kappa/g$.

Here are details of the uniformity needed for (45).

1. For all real $z$, $|L(-R,z)|\le C_g e^R(1+R+|z|)^N$ for some finite $N$. Indeed the fixed endpoint derivatives of $K_B(y,z)$ are polynomially bounded in the midpoint. For a negative midpoint the differentiated momentum integrals are uniformly bounded by the estimates of Step 1 above. For a positive midpoint $Y$, integrate first on $|p|\le C(1+Y)$, using the polynomial derivative bounds there, and then on the complementary part where $w$ in (7) is at least $c|p|$ for sufficiently large $C$. The small $s$ case uses $B=m^2/F^2$. The local estimate at the singular diagonal of $K_Z$ in Step 3 and (26) away from it give the asserted kernel bound. These estimates justify integration against (44) and show that discarding $|z|>R^{2/3}$ costs at most $\exp(-c_1 R^{4/3})$ for large $R$ and some $c_1>0$.

2. For the remaining real $z$, the discarded terms in Step 3 are still $O_g(e^{-6.70R/g})$. All lower bounds on real midpoints of order $R$ remain valid up to $O(R^{2/3})$, and all the exponential estimates there had a strict margin. The retained integral (42) is analytic in the rectangle $|\operatorname{Re} z|\le R^{2/3}$, $|\operatorname{Im} z|\le C(1+\log R)$ for each fixed $C$ and large $R$, because (40) holds throughout the required sector. The contour bounds of Step 4 off the local saddle are uniform there. For bounded $s/R$, the new terms in $\operatorname{Im}\Theta$ relative to $z=0$ have size $O((1+|z|)(1+\log R))=o(R)$ by (42), including $\operatorname{Im}z^2=2\operatorname{Re}z\,\operatorname{Im}z$. Here one uses $(P(Y)-Y)'=O(1/|Y|)$ from (40) by analytic differentiation on a slightly larger sector. For $s/R\to\infty$ replace $\log R$ by $\log(R+s)$ in the bound and the error is $o(s)$. These estimates also justify analyticity after integration in $a$ by local uniform convergence.

3. Shift the retained $z$ integration to $\operatorname{Im}z=\operatorname{Im}z_R$ in this rectangle. The two vertical legs are negligible by Gaussian decay $\exp(-c_2 R^{4/3})$ there and the preceding bounds. Off any fixed small neighborhood of the $a$ saddle the integral has the strict exponential margin of Step 4, even after multiplying by the input, whose modulus on the shifted line is bounded by $\exp(-c_3(\operatorname{Re}z)^2+C'(1+\log R)^2)$. In that neighborhood one may discard $|\operatorname{Re}z|>R^{1/12}$ at a cost bounded by
$\exp(-\kappa R/g-c_4 R^{1/6})$ for large $R$. Indeed (41) controls the leading real damping, while the change in the exponent from $z$ is at most $C'(1+|z|)(1+\log R)$ as above. The quadratic Gaussian decay absorbs this and all polynomial factors.

4. On the restricted shifted line $|\operatorname{Re}z|\le R^{1/12}$, (43) holds with the amplitude error $O((1+\log R+|z|)/R)$ and phase error $O((1+\log R+|z|)^2/R)$. Both follow by expanding $\log(2Y)=\log R+\log(1+(2X+z)/R)$ in (40). The Gaussian estimate of Step 4 now gives (36) with its entire bracket replaced by

$$
 e^{-iz\log R/g+i(z-z^2/2)/g+\pi z/(2g)}(1+O_g(R^{-1/3})).
$$

The error is relative to this factor, since the explicit $z$ terms in (43) are independent of the contour parameter $a$. Multiplication by (44) completes the exponent to $c_R^2/(4b')-b'(z-z_R)^2$. Along the shifted line $z-z_R$ is real. The uniform error times the absolute Gaussian integral with polynomial weight is $O(R^{-1/3}(1+|z_R|)^{\deg P_0})$ after extracting $e^{c_R^2/(4b')}$. The leading integral is $\sqrt{\pi/b'}P_0(z_R)(1+o(1))$ by the finite polynomial expansion in $z-z_R$. This proves (45).

**Finite sums.** Combine identical pairs $(b,c)$ first. Put $u=\log R$. After removing the common prefactor of (45), each nonzero term is a nonzero polynomial in $u$ times $\exp(Au^2+Bu+C)$ up to relative $o(1)$. Distinct pairs give distinct complex pairs $(A,B)$ since $A=-1/(4g^2 b')$ determines $b$ and $B=-i(c+\pi/(2g)+i/g)/(2g b')$ then determines $c$. Keep the terms maximal in lexicographic order of $\operatorname{Re}A,\operatorname{Re}B$ and polynomial degree. On dividing by their common real exponential and power of $u$, the sum is

$$
 \sum_j d_j e^{i(\alpha_j u^2+\beta_j u)}+o(1)
$$

with nonzero $d_j$ and distinct real pairs $(\alpha_j,\beta_j)$. Its mean square on $[U,2U]$ tends to $\sum_j|d_j|^2>0$. Each cross term has vanishing average by integration by parts when the quadratic coefficients differ and by direct integration otherwise. Since the expression is bounded, its modulus is bounded below by a fixed positive number on sets of measure at least $cU$ there for large $U$. The common factor after the weight of (35) grows at least like $\exp((\beta-\kappa/g)e^u-C(1+u)^2)$ there. This contradicts (35) also for the sum. $\square$

#### Consequence for a finite angular cutoff

Let $v_0\in(\epsilon,1)$ and retain the homogeneous radial basis as before. For every sufficiently large but finite angular degree $L$,

$$
 2\pi G_N\hbar H^2(1/\epsilon-1/v_0)> A/(4\pi),
 \qquad H^2=(L+1)^2/(4\pi D).
 \tag{46}
$$

At fixed corner coordinates the angular average of $\rho_y^2$ is $A/(4\pi)$. Hence the set where $\rho_y^2$ is strictly below the left side has positive measure. On that set $t(v_0)\gamma>4$, so the excluded times reach a positive-length interval below $v_0$.

Take a finite linear combination of polynomial-times-Gaussian radiative vectors, allowing arbitrary square-integrable corner coefficients. In the finite-dimensional radiative space the angular rotation, partial Fourier transform in $u$ from Section 3.1 and translation by $\log |k|$ leave a finite sum of the form (44) for almost every fixed choice of $k$ and the spectators. Indeed orthogonal changes preserve positive definite Gaussian decay, a partial Fourier transform is computed by completing the square, and the remaining coefficients can depend on the fixed parameters. Where the radiative vector at a corner is nonzero, each such angle has a positive-measure set of nonzero fibers by unitarity. Proposition 8 excludes those fibers from a finite weighted derivative column up to every $v\ge v_0$.

Assume the incoming realization of (4.16) uses the natural column or its graph closure, and (5.5) uses the corresponding positive spectral exponential and the stated positive coordinate weights. Finite cost requires membership in the focusing square-root domain for almost every $(y,v)$ after the area multiplier, since $e^X\ge X$ in the spectral calculus. Fubini over the angles, corners and fibers, with the strictly positive area multipliers, gives a contradiction for every nonzero vector in the indicated Gaussian span. Therefore **the uncapped finite-cost domain excludes this dense test span** at every angular cutoff satisfying (46), in this homogeneous model. A dense subspace can be disjoint from a different dense linear domain except at zero. Neither triviality of the domain nor a conclusion for the nonconstant radial cosines follows from this exclusion.

### 3.14 Analytic control of the local term when time is varied

The local contribution at $x=-R$ to $\widehat Z\widehat B f$ can contain a factor of order $e^R$. For inputs without Gaussian or compact tails this term cannot simply be discarded. We prove an analytic estimate on it that uses an interval of times. Unlike Section 3.12, the input $f$ below can be arbitrary in $L^2$.

Use $\omega=1/(t\gamma)$ in a compact real interval $I=[a,b]\subset(0,\infty)$, with fixed $\gamma>0$. After the time-one rescaling the new input is $f(z-\ell)$ with $\ell=\log(\gamma\omega)$. Thus if $z$ now denotes the original input coordinate it is the kernel $K_B(y,z+\ell)$ that acts on $f(z)$. Write $Z_\omega,B_\omega$ for the time-one Weyl actions with parameter $1/\omega$. For the normalization define

$$
 \begin{aligned}
 U_R&=R^2/2+R L_R+2R H(a_*)+(2X_*+2)L_R+2X_* H(a_*)+2X_*,\\
 L_R&=\log R+i\pi/2 .
 \end{aligned}
 \tag{47}
$$

This is the common complex phase in (43), with $\operatorname{Re}U_R=R^2/2+O(R\log R)$ and $\operatorname{Im}U_R=\kappa R+O(\log R)$. Take a fixed smooth cutoff $\chi$ equal to one on $[-1,1]$ and supported in $[-2,2]$.

**Lemma 9.** For real $\omega\in I$, the local term

$$
 e^{-i\omega U_R}
 \left[Z_\omega\left(\chi(\cdot+R)\, B_\omega(f(\cdot-\ell))\right)\right](-R)
 \tag{48}
$$

is the sum of a term of size $O(e^{-R})\|f\|$ and a function holomorphic for $a<\operatorname{Re}\omega<b$, $-\delta<\operatorname{Im}\omega<0$, continuous up to the edges, bounded there by

$$
 C\|f\|\exp(CR-c R^2|\operatorname{Im}\omega|).
 \tag{49}
$$

Here $\delta,c,C>0$ can depend on the fixed interval and $\gamma$. The expression involving $B_\omega$ on $L^2$ is interpreted as its distributional kernel action. It is smooth locally, by the Fourier estimates below.

**Proof.** In the local action of $Z_\omega$, $|y+R|\le2$. Split the original $z$ integration at $R-C_0$ with $C_0$ a sufficiently large constant independent of $\omega,R$. The part $z\le R-C_0$ uses only real $\omega$. For $z\le R/2$, the midpoint $Y=(y+z+\ell)/2$ is at most $-R/4+C$ and the kernel with any fixed number of $y$ derivatives decays as $\exp(-c e^{-Y})$. This bound is square integrable in $z$ with superexponentially small norm. For $R/2\le z\le R-C_0$ the separation has size at least $R$. At the negative midpoints here shift the momentum contour down by $iV$ in magnitude for arbitrarily large fixed $V$, increasing $C_0$ in advance. To justify this shift and differentiation with respect to the endpoint, for $|\operatorname{Im}p|\le V$ and $m=e^{-Y}$ sufficiently large write $s=(p^2+m^2)^{1/2}$ with $\operatorname{Re}s\ge c(m+|\operatorname{Re}p|)$. Then

$$
 F=\frac{m^2 e^s}{2s(s+p)}
     \left(1+\frac{(s+p)^2}{m^2} e^{-2s}\right).
 \tag{50}
$$

The parenthesis differs from one by less than $1/2$, and $B=m^2/F^2$ with any fixed derivatives on the contour is bounded by a polynomial in $m+|p|$ times $e^{-2\operatorname{Re}s}$. Hence the shifted integral and the required local derivatives cost at most $C_V e^{-aVR}$. After the local field action of size $O(e^R)$ and normalization of size $e^{O(R)}$ on the real interval, choosing $V$ large gives the stated negligible term.

Next retain $z\ge R-C_0$. Throughout the complex rectangle take the principal logarithm for $\ell$. The midpoint $Y$ has real part bounded below by a fixed constant and $|\operatorname{Im}Y|\le C\delta$. For $A=\omega(y-z-\ell)$ one has

$$
 \operatorname{Re}A\le-c(R+z),\qquad
 0\le\operatorname{Im}A\le C\delta|\operatorname{Re}A|.
$$

Use the bent contour

$$
 p=u-i\pi/4-i d_1(-u)_+,\qquad u\in\mathbb R ,
$$

with $d_1>0$ small and then $\delta$ so small that $C\delta<d_1/2$. Along it,

$$
 |e^{i A p}|\le e^{-(\pi/4)|\operatorname{Re}A|}.
 \tag{51}
$$

For real $\omega$ the original contour can be moved to this one. In the region above it up to the real axis, for real midpoints, (37) excludes zeros for negative real parts of $p$, and all the first imaginary magnitudes exceed $\pi/2$. For large positive $u$, the two exponential terms of $F$ on the contour have relative phase separated from $\pi$ as in (39), now with limiting phase $-\pi/2-2\operatorname{Im}Y$. For large negative $u$ along the bent part the $e^{-p}$ term dominates. These estimates are uniform for $\operatorname{Re}Y$ bounded below, since $|m|$ is bounded. They also give decay on the closing segments for real $\omega$. On bounded $u$ continuity gives a positive lower bound for $|F|$ for sufficiently small $\delta$, including the limit $m\to0$.

The contour integral is therefore holomorphic in the rectangle. For clarity, the $L^1(du)$ norms of its differentiated symbol factors grow at most polynomially in $1+(\operatorname{Re}Y)_+$. For $u\gg1$ the reciprocal of $|F|$ is bounded by
$C/(e^{-u}+|m|^2 e^u/(1+u^2))$.
The resulting $|m|^2/|F|^2$ is bounded by $C(1+u^2)$ everywhere in that range, and by an exponentially decreasing function for $u>C'(1+(\operatorname{Re}Y)_+)$. Derivatives in $Y$ cost at most polynomial factors by differentiating the two exponentials. Negative $u$ tails decrease exponentially. Thus (51) gives, even after fixed $y$ derivatives, a bound polynomial in $1+R+z$ times $e^{-c(R+z)}$. Integration against $f$ is justified by Cauchy–Schwarz.

Finally continue the local $Z_\omega$ action by writing the kernel in the fixed Weyl convention with parameter one and symbol $Z(X,p/\omega)$, where $X=(-R+y)/2$. This change of variable is exact for positive real $\omega$. Now $m=e^{-X}$ is large and the direction of $p/\omega$ stays near the real axis for real $p$. Use the square root with $\operatorname{Re}s\ge c(m+|p|)$ and (50) with $p/\omega$ in place of $p$. The logarithms can be taken continuously from positive real $\omega$, since $s$ and $s+p/\omega=m^2/(s-p/\omega)$ have no zeros. The real logarithmic growth is bounded by $C(1+R+\log(1+|p|))$, apart from the explicit $s$ term. The arguments are bounded by the near-real sector and (50). Consequently $Z(X,p/\omega)$ and its first four $X$ derivatives have modulus bounded by $C(e^R+|p|)$ by direct differentiation. As in Step 3 of Section 3.12, four integrations by parts in $y$ for $|p|>1$ give an absolutely convergent analytic integral with the local field cost $C e^R$. Multiplication by $e^{-i\omega U_R}$ gives exactly (49). $\square$

### What this establishes and where it stops

For fully specified natural products, any weak or strong operator limit of the resulting bounded clock filters on embeddings preserving the same $h$ factor inherits the symmetry. The closability result gives no estimate that the products have a common dense domain or that any vector has finite exponential clock cost. The nonconstant radial modes change the geodesic equation to the two-variable system (A.44). Deriving (1) or (4) there and demonstrating nonzero survival in (5.5) remain necessary tasks for this route. The heuristic explicitly identified in footnote 23 and the density question in §7.2 cannot be used as proofs of survival.

**Related analyses.** C. J. Mogni, [arXiv:2611.40520v1](https://arxiv.org/pdf/2611.40520v1), Appendix A.2, discusses the classical independence from a corner conjugate at fixed angular embedding and warns about the fully coupled case. D. S. Ageev, [arXiv:2612.15375v1](https://arxiv.org/pdf/2612.15375v1), (178)–(181), gives a unitary reduction of a derivative plus a smooth scalar potential for a matter model and (366) gives a shift-based multiplicity test. Section 3.5 above instead encounters an operator coefficient singular at $k=0$ on a two-polarization vacuum truncation. Neither reference supplies a self-adjointness or survival theorem for the full nonlinear vacuum clock considered here.
