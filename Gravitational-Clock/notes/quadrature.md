# A directional Gaussian test and the reflected cosine modes

The obstruction below is to the joint domain of **spectral exponentials**. It concerns finite quadratic Hamiltonians. It gives a version of [Zhuk's Mehler–Hardy test](https://doi.org/10.5281/zenodo.24653684), Theorem 2.2, without a Fresnel chart and includes the equality case. It then applies the test to the full list of reflected cosine modes of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), with the reconstruction linearized about a shear-free cone. In this model the clock domain collapses at sufficiently high but finite resolution. The final section exhibits a precise obstruction to using this proof for the nonlinear Hamiltonians.

## 1. Two quadratures

Write $Y$ for a finite column of real linear quadratures in a regular representation of the Weyl relations, $[Y_i,Y_j]=iA_{ij}I$, with $A$ a real invertible skew matrix including the Planck constant. Tensor multiplicities are allowed. For a real positive definite matrix $H$ write

$$
 X=\tfrac12(Y-y)^T H(Y-y)+c,\qquad
 C_H=H^{-1/2} f(|H^{1/2}A H^{1/2}|)H^{-1/2},\qquad
 f(u)=u\coth(u/2),\quad f(0)=2.                                      \tag{1}
$$

Here $y$ is a real vector, $c$ a real scalar and $|B|=(B^TB)^{1/2}$. These oscillator Hamiltonians have their usual self-adjoint realizations. For two such operators $X_1,X_2$ in the **same** variables, set $C_r=C_{H_r}$. If there exist nonzero column vectors $a,b$ such that

$$
               |a^TA b|^2\ \ge\ (a^TC_1a)(b^TC_2b),                  \tag{2}
$$

then $D(e^{X_1/2})\cap D(e^{X_2/2})=\{0\}$. The centers and additive constants may differ. Equivalently this sufficient condition is $\|C_1^{-1/2} A C_2^{-1/2}\|\ge1$ in Euclidean operator norm.

**Proof.** In orthogonal block coordinates for $H^{1/2}A H^{1/2}$, divide the components of $H^{1/2}(Y-y)$ in each plane by the square root of the corresponding positive frequency $\omega_j$. This gives canonical pairs $Q_j,P_j$, after orienting the planes. The operator $X-c$ is $\sum_j\omega_j(Q_j^2+P_j^2)/2$. Rotate each plane so that $a^T(Y-y)=\sum_j d_j Q_j$. Then

$$
 D_a:=a^TC_H a=\sum_j d_j^2/\tanh(\omega_j/2).
$$

In these coordinates a vector $\psi\in D(e^{X/2})$ is the image of an $L^2$ vector under the product of Mehler kernels at times $\tau_j=\omega_j/2$, up to a constant. In each variable that kernel is proportional to

$$
  \exp[-x^2\tanh(\tau)/2]\,
  \exp[-\coth(\tau)(z-x\,\mathrm{sech}(\tau))^2/2].
$$

Consequently $e^{\sum_j x_j^2\tanh(\tau_j)/2}\psi(x)$ is both bounded and square integrable, in the norm of any spectator space. Indeed convolution with the remaining Gaussian gives both bounds and the dilation is nonsingular. Let $m_a(t)$ be the square root of the spectral density of $a^T(Y-y)$ in $\psi$. Integrating the pointwise squared bound over the affine hyperplane $\sum d_j x_j=t$ gives

$$
 m_a(t)\le C e^{-t^2/(2D_a)},\qquad
                         e^{t^2/(2D_a)}m_a(t)\in L^2(dt).            \tag{3}
$$

For the second assertion use $(\sum d_j x_j)^2\le D_a\sum x_j^2\tanh(\tau_j)$. The density depends only on the observable and state, so the two estimates can now be used in a common representation.

Put $k=a^TA b\ne0$. Complete $a^T(Y-y_1)$ and $b^T(Y-y_2)/k$ to an affine canonical frame. In its Schrödinger representation the two observables are multiplication by $t$ and $-i\partial_t$, with all other variables in a multiplicity space. Apply a fixed continuous linear functional on that space. The resulting scalar function and its unitary Fourier transform are bounded by constants times $e^{-t^2/(2D_a)}$ and $e^{-k^2\xi^2/(2D_b)}$ respectively, where $D_a,D_b$ use their respective Hamiltonians. Hardy's Fourier uncertainty theorem gives zero for strict (2). At equality it allows only a scalar multiple of the first Gaussian. Weighted square integrability in (3) excludes that Gaussian as well. Testing all functionals gives $\psi=0$. $\square$

For comparison with Zhuk, let $Y$ be canonical and $S_r$ be Williamson matrices, optionally followed by independent rotations of each plane. Then $C_r=S_r\operatorname{diag}(T_r^{-1},T_r^{-1})S_r^T$ where $T_r=\operatorname{diag}(\tanh(\omega_{rj}/2))$. Test $a^TY$ on the positions of frame 1 and $b^TY$ on the momenta of frame 2. The commutator block is the position-position block $B$ of $S_1^{-1}S_2$. Maximizing the quotient in (2) over just those coefficients gives $\|T_1^{1/2} B T_2^{1/2}\|^2$. This recovers the sufficient strict test including singular $B$. No extrapolation from a single isolated pair to a many-mode truncation is needed.

## 2. A short change in the upper cut

Here is an estimate allowing arbitrarily many coupled oscillators. Normalize the quadratic part at the last cut to $I$ by a linear coordinate change, retaining the transformed commutator $A$. Suppose that at the cut a distance $\delta$ earlier the quadratic part is

$$
 H_\delta=I-E,\qquad E=\int_0^\delta g(t)g(t)^T\,dt.
$$

Let $K\ge1$ measure resolution. On a fixed terminal neighborhood assume

$$
 \|g(t)\|\le C\sqrt K,\quad \|g'(t)\|\le CK^{3/2},\qquad
        |\operatorname{proj}_j g(0)|\ge c>0                          \tag{4}
$$

for one rotation plane of $A$ of frequency $\omega$. Constants here are independent of $K$. If $\omega\ge C_0+C_1\log(1+K)$ for sufficiently large constants depending on these bounds and the neighborhood, the domains at the two cuts have zero intersection for a suitable $\delta$.

Take a unit vector $q$ parallel to the indicated projection, and a unit $p$ in its plane with $|q^TAp|=\omega$. Choose $\delta=d K^{-3}$ for a sufficiently small fixed $d>0$. Then

$$
 \|E\|\le C^2\delta K\le\tfrac12,\quad
 q^TE q\ge c^2\delta/4,\qquad
 p^TEp\le C^2\delta^3 K^3/3.
$$

Thus $p^TH_\delta^{-1}p\le1+2p^TEp$ and $p^TAH_\delta A^Tp=\omega^2(1-q^TEq)$. For every $u\ge0$ and $\omega\ge16$,

$$
 f(u)\le (u^2+\omega^2)/(2\omega)+2\omega e^{-\omega/2}.              \tag{5}
$$

Indeed $f(u)-u=2u/(e^u-1)\le2$ and $(u-\omega)^2/(2\omega)\ge2$ on $[0,\omega/2]$. Above that interval bound the decreasing excess by its value at $\omega/2$. Functional calculus in (1) now gives

$$
 C_{H_\delta}\le
  (\omega/2+2\omega e^{-\omega/2})H_\delta^{-1}
                   +(2\omega)^{-1} A H_\delta A^T.
$$

In the $p$ direction, after division by $\omega$, this is at most $1-c^2\delta/8+C'\delta^3 K^3+4e^{-\omega/2}$. The last-cut variance in the $q$ direction divided by $\omega$ is $\coth(\omega/2)=1+O(e^{-\omega})$. First choose $d$ small, then the lower bound on $\omega$ so that the product is strictly less than one. This proves strict (2). By continuity of positive definite matrices and (1) the strict inequality persists on an open rectangle of cuts, also when the last cut is moved slightly inside. A vector belonging to the individual domains for almost every cut must vanish.

The bound is intentionally one-sided. The test compares two near-vacuum Gaussian widths on a fast plane. It needs no uniform perturbation expansion of a Williamson basis.

### 2.1 A frequency band with no logarithmic loss

Suppose the first two bounds of (4) hold and for some frequency scale $W$ and fixed $0<a<b$,

$$
           \|1_{[aW,bW]}(|A|)g(0)\|^2\ge c K.                        \tag{6}
$$

There is then a **constant** threshold $W_*$ independent of $K$ such that $W\ge W_*$ implies strict (2) for two open sets of cuts. This is useful when the density, hence the effective coupling, varies.

Divide the band into $M$ bins of equal length, with endpoints assigned to one bin each. Write $q$ for the unit vector along the projection of $g(0)$ to a bin of mass at least $cK/M$, $p=-A|A|^{-1}q$ and $\omega=q^T|A|q=q^TAp$. Then $p^Tg(0)=0$ by skew symmetry, $A^Tp=-|A|q$ and

$$
  \|A^Tp\|^2\le\omega^2(1+C'/M^2),\qquad
     |g(0)^T A^Tp|\ge\omega\sqrt{cK/M}.
$$

Use $\delta=M^{-2/3}/K$ and choose $M$ large. Throughout this short interval the change in $g(t)^TA^Tp$ is at most $C''\omega\delta K^{3/2}$, at most half the last lower bound. Thus

$$
 p^T A E A^T p\ge c\omega^2 M^{-5/3}/4,\qquad
  p^TEp=O(\delta^3 K^3)=O(M^{-2}).
$$

All implicit constants are independent of $M,K,W$. As in (5), the earlier variance divided by $\omega$ is at most

$$
 1-\tfrac c8 M^{-5/3}+O(M^{-2})+4e^{-\omega/2}.
$$

The last-cut variance in $q$ divided by $\omega$ is at most $1+O(e^{-aW})$. First choose $M$ large and fixed, then $W_*$ sufficiently large. The strict test follows even though $p,q$ need not span a single invariant plane.

## 3. All nonconstant cosines with the zero modes retained

Here we linearize the reconstruction at the fixed background $Z^1=Z^2=0$ and keep the quadratic focusing term with the background target metric equal to the identity. One may also take the exactly linear single-polarization model obtained by deleting the second canonical field. This deletion is a change of system. Setting two conjugate variables to zero is not a state of the two-polarization CCR.

Let $0<\epsilon<1$ and $G_N,\hbar>0$. Fix an angle $y$, set $T=1-\epsilon=2D$, $v=\epsilon+t$ and $\gamma=8\pi G_N/(\epsilon^2\rho_y^2)>0$. At angular degree $L$ use the values of the radiative fields at $y$. With harmonics orthonormal for $d\Omega$, the commutator of their physical coefficients $q_n,p_n$ is $[q_n,p_m]=i\hbar J_L\delta_{nm}$, $J_L=(L+1)^2/(4\pi)$, by the addition theorem. The other angular variables are spectators. Use the modes

$$
 e_0=D^{-1/2},\quad e_n(t)=(2/D)^{1/2}\cos(k_n t),\quad
 k_n=n\pi/D,\qquad
 Q=\sum_{n=0}^N q_n e_n,\quad P=\sum_{n=0}^N p_n e_n.
$$

They are orthonormal on $[0,D]$ and reflected on $[0,T]$. In the linear equation (A.44) the field $(1-r-l)Z$ has vanishing mixed derivative. Its two summands are related by reflection. Differentiating along the initial side and using (A.45b) gives on the axis

$$
 \begin{aligned}
 x(t)&=v z(v)=\tfrac\epsilon2\{Q(0)+Q(t)\}
                     +\int_0^t(Q-\epsilon\gamma P)(s)\,ds,\\
 v z'(v)&=(\mathcal T R)(t)=R(t)-\frac1{\epsilon+t}\int_0^t R(s)\,ds,\\
 R(t)&=x'(t)-Q(0)=Q(t)-Q(0)+(\epsilon/2)Q'(t)-\epsilon\gamma P(t).
 \end{aligned}                                                       \tag{7}
$$

Indeed, writing $(1-r-l)Z=F(r)+F(l)$ gives $F'(t)-F'(T-t)=\epsilon Q'(t)$ and $F'(t)+F'(T-t)=-2Q(t)+2\epsilon\gamma P(t)$, so $x'(t)=-F'(T-t)$, with $x(0)=\epsilon Q(0)$.

Consider the quadratic focusing family from this linear velocity,

$$
                 X(v)=\tfrac14\int_0^{v-\epsilon}
                     \frac{|(\mathcal T R)(t)|^2}{\epsilon+t}\,dt.    \tag{8}
$$

The $q_0$ terms cancel identically. Fourier transform the constant-mode position, and work in each $p_0$ fiber. The remaining velocity is affine in the $2N$ variables

$$
 a_n=\epsilon k_n q_n/2,\qquad b_n=\epsilon\gamma p_n,\qquad
 [a_n,b_m]=i\,\sigma k_n\delta_{nm},\qquad
 \sigma=4\pi G_N\hbar J_L/\rho_y^2.                                  \tag{9}
$$

Let $U$ be their column and let $r(t)^TU$ denote the part of $R(t)$ linear in $U$. Then its $a_n$ coefficient is $(2/D)^{1/2}[2(\cos(k_nt)-1)/(\epsilon k_n)-\sin(k_nt)]$, its $b_n$ coefficient is $-e_n(t)$. Write $\ell(t)=(\mathcal T r)(t)/\sqrt{2(\epsilon+t)}$. The full quadratic matrix $H$ in the convention (1) is $\int_0^T\ell\ell^Tdt$ and satisfies

$$
 \begin{aligned}
 c_\epsilon I&\le H\le C_\epsilon I,\\
 \sup_{[0,T]}\|\ell(t)\|&\le C_\epsilon\sqrt N,\quad
 \sup_{[0,T]}\|\ell'(t)\|\le C_\epsilon N^{3/2},\quad
 \ell_{b_n}(T)=-1/\sqrt D.
 \end{aligned}                                                       \tag{10}
$$

For the first bound, $\mathcal T$ is boundedly invertible on $L^2[0,T]$ with inverse $B\mapsto B+\int_0^t B(s)/(\epsilon+s)\,ds$. Odd reflection about $D$ extracts the sine part, whose norm controls all $a_n$. The remaining $a$ terms have norm at most $C_\epsilon\|a\|$ by $\sum n^{-2}<\infty$. Subtracting them leaves the cosine part controlling $b$. The reverse bound follows by the same estimates. The remaining assertions follow termwise, using $\int_0^T e_n=0$ for $n>0$. Thus the affine part depending on $p_0$ can be absorbed in the center and constant near either cut. The matrices are positive definite there. The same is true for every positive integration length by analyticity and (10).

Use $Y=H^{1/2}U$, $A=H^{1/2}A_0 H^{1/2}$ where $A_0$ is the commutator matrix of (9), and $g(t)=H^{-1/2}\ell(T-t)$. The last quadratic part is now $I$ and decreasing the upper cut by $\delta$ subtracts the matrix $E$ of §2. By (10),

$$
 \|A\|\le C_\epsilon\sigma N,\qquad
 \|A g(0)\|^2=\|H^{1/2}A_0\ell(T)\|^2\ge c_\epsilon\sigma^2 N^3.
$$

The second inequality uses just $\sum_{n=1}^N k_n^2/D$. Since $\|g(0)\|\le C_\epsilon\sqrt N$, the low band $|A|<a\sigma N$ contributes at most $C_\epsilon^2 a^2\sigma^2 N^3$ to this squared norm. Choosing $a$ small shows (6) with $K=N$ and $W=\sigma N$. All constants are independent of $p_0,\rho_y,L,N$.

**Conclusion.** For $N\ge1$ there is a constant $C(\epsilon)$ for which

$$
                 G_N\hbar (L+1)^2 N/\rho_y^2\ \ge\ C(\epsilon)        \tag{11}
$$

excludes any nonzero vector in $D(e^{X(v)/2})$ for almost every $v$ **simultaneously**. More precisely, any vector in those domains for a full-measure set of $v$ is zero. This holds after including the constant-mode fibers by Fubini, and with a second independent linearized polarization by restricting the quadrature test to the first block. The $N=0$ linearized family depends only on commuting momenta and does not satisfy this argument.

With fluctuating positive density in a decomposable corner realization, at each configuration at least half the angles satisfy $\rho_y^2\le 2A_{\rm area}/(4\pi)$ by (5.3). Hence at fixed positive total area $A_{\rm area}$, sufficiently large $(L+1)^2N$ forces the **entire** linearized incoming clock domain to be $\{0\}$ at finite resolution. Indeed finiteness in (5.5) requires membership for almost every angle and cut at almost every corner configuration. The positive scalar corner factors cannot affect that membership. No common set of angles for all configurations is required. A fixed finite cap on $X$ removes the domain obstruction, so this statement alone says nothing about removing the modes first with a cap held fixed.

## 4. Why this does not transfer by positivity

In the actual two-polarization reconstruction, $z^1$ itself depends on the second canonical pair. Its velocity need not be (7). Even a lower bound on the positive quadratic form from a linear velocity would be insufficient for this particular test.

For a concrete example, take any positive matrix path $H(t)=\int_0^t\ell(s)\ell(s)^Tds$ in Euclidean canonical variables for which the strict test holds at two cuts. One may take the example above without the affine term and rescale to canonical coordinates. The path

$$
            \widetilde H(t)=I\int_0^t\|\ell(s)\|^2ds
$$

dominates $H(t)$ **on every increment**. The difference of derivatives is positive semidefinite, hence a sum of additional squares. Yet all the new operators are multiples of the same oscillator. Every finite Hermite span lies in the integrated exponential domain over the compact time interval. Thus positivity of extra squares can coexist with restoration of a dense domain. A nonlinear use of §1 would require genuine quadrature-tail estimates or an independent input fixing the domain.
