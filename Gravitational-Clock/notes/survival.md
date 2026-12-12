# What a surviving clock state requires

Equation labels refer to V. Chandrasekaran, *An algebraic quantization of gravity from the null cone*, [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). In particular see pp. 31–32, 37–40, 43–46, 68, 76–77, 83–84 and 87–88.

## Conclusions

* **Classical reconstruction under the Gaussian Wigner law.** With the actual reflected cosines and both polarizations, focusing diverges in probability already at every fixed $v>\epsilon$. Section 1 gives a quantitative estimate in a shrinking interval next to the outer cut. This verifies the decay suggested in footnote 18 for the specified centered data at fixed area, including arbitrary independent Gaussian widths. [A separate argument](clock-filter.md) treats operator norms for direct Weyl filters of the full classical clock.
* **Exact quantum test.** The classical functions in the flux and area derivative can be combined into a bounded observable. Its direct Weyl matrix elements vanish on finite occupation tests in the continuum limit. The corresponding combination formed with the spectral exponential of (4.16) must have expectation at least $((1-\epsilon)\sqrt{A/(4\pi)}/\ell)^3$ in any normalized state of clock cost at most $\ell$, in units of its norm bound. Section 2 proves this without a common domain for the bare fields and the accepted states. It quantifies an ordering difference that survival would require.
* **Two further quantum tests.** Section 3 bounds the integrated length of the vector of the two ordered derivatives. It excludes any nonzero finite-cost state under a specified weak implementation of the transported probes of (C.24). Section 4 proves a related obstruction at a single fixed probe. The Weyl source of (4.17d) has a continuum matrix element concentrated at infinite affine distance. A direct implementation with bounded transported vectors and a spectral switch measuring finite affine distance cannot reproduce it on a nonzero finite-cost state.
* **Scope.** The ordering used for (4.37) differs from the functional calculus in (4.44). The whole source in (4.17d) is Weyl ordered in Appendix C.4. The needed product comparisons are additional conditions. These results do not determine whether the nonlinear domain $M$ in (C.14) contains a nonzero vector. Empty incoming windows alone would leave the dimension of the rest of the GNS space undecided.

Throughout, $A,G_N,\hbar>0$ and $0<\epsilon<1$ are fixed. Set

$$
\Delta=1-\epsilon,\qquad D=\Delta/2,\qquad r_A=\sqrt{A/(4\pi)},\qquad s=A/(4G_N\hbar).
$$

Use the single-cone reflection at the end of (A.47) and the angular measure $d\Omega=\epsilon_0$ of total mass $4\pi$. We write $\rho=\varrho_S$ and $a=\int\rho\,d\Omega$. In estimates at one angle, fix $0<\rho_y<\infty$. The corner representation in the integrated statements uses coordinate multiplication as in (5.1)–(5.3), with $\int\rho_y^2d\Omega=A$. It suffices for the classical limits to fix a positive continuous density, then integrate over such densities, independently of the radiative Gaussians.

Related arguments appear in C. J. Mogni, [arXiv:2611.40520v1](https://arxiv.org/pdf/2611.40520v1), §§3–4 and Appendix A, on linearized Gaussian suppression, packet uncertainties and the interior radiative bracket. The length estimate below adapts a classical argument of D. S. Ageev, [arXiv:2612.15375v1](https://arxiv.org/pdf/2612.15375v1), Eqs. (90)–(97), to the vector of the ordered squares. Section 5 here uses the canonical cosine limit at the outer endpoint. Its coefficient and sign refer to that particular boundary convention, including the derivative of the one-sided initial data.

## 1. Interior focusing for the full smooth reconstruction

### Proposition 1

Let $N\ge1$ be the radial cutoff and $L\ge0$ the angular degree. Write $B=(L+1)/\sqrt{4\pi}$ and $m=BN$. Use independent centered Gaussian Wigner coordinates of (4.9) and (C.16a), with

$$
\operatorname{Var}q_{\alpha n j}=\frac{1}{2sn},\qquad
\operatorname{Var}p_{\alpha n j}=\frac{\hbar^2sn}{2}\qquad(n\ge1).
$$

The zero-mode widths are fixed and positive, and all widths at each radial frequency and polarization are independent of angular index $j$. Let $\Xi^{\rm cl}_{N,L;y}$ be the classical focusing (C.17b) integrated up to the indicated $v$. For $0<T\le\min(D,\epsilon/64)$, every $z>0$ and fixed corner data,

$$
\boxed{\displaystyle
\Pr\left\{\Xi^{\rm cl}_{N,L;y}(\epsilon+T)\le z\right\}
\le C\left(T+\frac{\rho_y^2\sqrt z}{m\sqrt T}\right).}
\tag{1}
$$

The constant can depend on $\epsilon,G_N,\hbar,A$ and the Gaussian scales. No upper or lower bound on the first position field is imposed. For example, $T=m^{-8/7}$ and $z=m^{1/2}$ give $O((1+\rho_y^2)m^{-5/28})$ for sufficiently large $m$. For fixed $z$, taking $T=m^{-2/3}$ gives $O((1+\rho_y^2\sqrt z)m^{-2/3})$. The bound applies as either cutoff grows, including their joint limit. Every classical datum in the proof is a finite sum.

### The transport estimate

Fix $y$. Use the notation $Z$ of (A.43)–(A.47), $t=\Delta-l$, and $w=1-r-l=\epsilon+t-r$. On $0\le r\le t\le T$ put

$$
 U(r,t)=w|\partial_rZ(r,l)|_g,\qquad V(r,t)=w|\partial_lZ(r,l)|_g .
$$

Write $U_0(r)=U(r,r)$, $V_0(t)=V(t,t)$, $U_*(r)=\sup_{r\le t\le T}U(r,t)$, $V_*(t)=\sup_{0\le r\le t}V(r,t)$. Parallel transport preserves norms, so integrating (A.46) toward the axis gives

$$
 U_*(r)\le U_0(r)+\epsilon^{-1}\int_r^T V_*(u)du,\qquad
 V_*(t)\le V_0(t)+\epsilon^{-1}\int_0^t U_*(r)dr .
\tag{2}
$$

Each integral operator has $L^2([0,T])$ norm at most $T$ by Cauchy–Schwarz. Summing the two inequalities in norm yields

$$
 \|U_*\|_2+\|V_*\|_2\le 2(\|U_0\|_2+\|V_0\|_2).
$$

Use the reverse triangle inequality on the characteristic from $(t,t)$ to $(0,t)$ to conclude

$$
 \|V(0,\cdot)\|_2\ge \|V_0\|_2-
 \frac{2T}{\epsilon}(\|U_0\|_2+\|V_0\|_2).
\tag{3}
$$

The observed profile is $z(\epsilon+t)=Z(0,\Delta-t)$. Since $v\le1$,

$$
 \Xi^{\rm cl}_{N,L;y}(\epsilon+T)=\tfrac14
  \int_0^T\frac{V(0,t)^2}{\epsilon+t}dt\ge\tfrac14\|V(0,\cdot)\|_2^2 .
$$

### Why the two initial directions rarely cancel

In the target frame $(\partial_1,e^{-Q^1}\partial_2)$, write

$$
 a_1=\epsilon c_y(P_1,e^{-Q^1}P_2),\qquad
 b_1=\frac{\epsilon}2((Q^1)',e^{Q^1}(Q^2)'),\qquad
 c_y=\frac{8\pi G_N}{\epsilon^2\rho_y^2}.
$$

The factor $c_y$ is half the coefficient multiplying $P$ in (C.25). Equation (A.45b) and differentiation of $Q(r)=Z(r,\Delta-r)$ give $\|U_0\|_2=\|a_1+b_1\|_2$ and $\|V_0\|_2=\|a_1-b_1\|_2$. Conditional on the positions, $a_1$ is a centered Gaussian vector of the real Hilbert space $L^2([0,T],\mathbb R^2)$ and $b_1$ is fixed. Put $K=\epsilon/(8T)\ge8$. On the event $\|U_0\|_2>K\|V_0\|_2$ one has

$$
 \|a_1-b_1\|_2<2\|b_1\|_2/(K-1).
\tag{4}
$$

For $b_1=0$ the event is empty. Otherwise project onto $b_1/\|b_1\|_2$. A centered scalar Gaussian of any positive variance has density at $x>0$ at most $1/(\sqrt{2\pi e}\,x)$, by maximization over the variance. The interval in (4) has width $4\|b_1\|_2/(K-1)$ and lies above $\|b_1\|_2/2$. A zero variance gives zero probability. The conditional probability of (4) is therefore $O(1/K)$, uniformly in the positions. Outside this exceptional event, (3) gives $\|V(0,\cdot)\|_2\ge\tfrac12\|V_0\|_2$, since $(2T/\epsilon)(K+1)\le1/2$.

The first component $g=\epsilon c_y P_1-\epsilon (Q^1)'/2$ of $a_1-b_1$ is unconditionally centered Gaussian. Its covariance has trace

$$
 \mathbb E\|g\|_2^2\ge
 \epsilon^2 c_y^2 B^2\sum_{n=1}^N
 \frac{\hbar^2 s n}{2}\int_0^T e_n(r)^2dr
 \ge c\,\rho_y^{-4}m^2 T .
\tag{5}
$$

Here $e_0=D^{-1/2}$, $e_n=(2/D)^{1/2}\cos(\pi n r/D)$. The addition theorem gives the angular factor $B^2$. The integral of $\cos^2(\omega r)$ is at least $T/4$, using the integral formula if $\omega T\ge1$ and $\cos^2(1)>1/4$ otherwise. Independence of positions and momenta gives the first inequality.

For any centered finite-rank Gaussian vector with covariance eigenvalues $\lambda_j$,

$$
 \Pr(\|g\|_2\le u)
 \le \sqrt e\,\mathbb E e^{-\|g\|_2^2/(2u^2)}
 =\sqrt e\prod_j(1+\lambda_j/u^2)^{-1/2}
 \le \sqrt e\,u\left(\sum_j\lambda_j\right)^{-1/2}.
$$

Take $u=4\sqrt z$ and combine with (3)–(5) by a union bound. This proves (1) without applying Gaussian estimates to the nonlinear solution itself. The argument needs only the momentum variances of polarization one in (5), the centered conditional momentum law and the indicated independence. In particular the classical bound does not rely on a separate assumption of a smooth Gaussian continuum field.

### Corollary for arbitrary widths

Allow arbitrary positive independent centered Gaussian widths in (4.9), even varying across the retained angular harmonics. The Wigner variances satisfy $\Delta p\,\Delta q=\hbar/2$ for each pair. The previous transport and cancellation argument still applies. To replace (5), put $s_n(r)=(2/D)^{1/2}\sin(\omega_n r)$, $\omega_n=\pi n/D$. For a mode with angular label $j$, its contribution to the trace, divided by $\epsilon^2 Y_j(y)^2$ when nonzero, is

$$
 c_y^2(\Delta p)^2\int_0^T e_n^2 dr
 +\tfrac14\omega_n^2(\Delta q)^2\int_0^T s_n^2 dr
 \ge \frac{\hbar c_y\omega_n}{2}
 \left(\int_0^T e_n^2dr\int_0^T s_n^2dr\right)^{1/2}.
$$

Here $n\ge1$. The sine integral is bounded below by $cT\min(1,(nT)^2)$. Use the integral formula for $\omega_nT\ge1$ and $\sin x\ge x/2$ for $0\le x\le1$. Sum over angles by the addition theorem and over $N/2\le n\le N,\ n\ge1$. This gives

$$
 \mathbb E\|g\|_2^2\ge c\,\rho_y^{-2}m^2 T\min(1,NT).
$$

Consequently $T=m^{-1/2}$ and $\min(1,NT)\ge T$ imply, for sufficiently large $m$,

$$
 \Pr\{\Xi^{\rm cl}_{N,L;y}(\epsilon+m^{-1/2})\le z\}
 \le C(1+\rho_y\sqrt z)m^{-1/2}.
\tag{5a}
$$

The constant is independent of the widths. This conclusion concerns the Gaussian Wigner laws for each finite truncation. Comparisons of quantum states across truncations separately require specified embeddings.

## 2. A necessary discrepancy between two quantum prescriptions

### Vanishing for the whole classical symbol

At finite resolution define the nonnegative classical quantities

$$
 J^{\rm cl}=\frac{1}{4\pi G_N}\int \rho_y e^{-\Xi^{\rm cl}_y(1)}d\Omega,\qquad
 R^{\rm cl}=\int d\Omega\,\rho_y\int_\epsilon^1 e^{-\Xi^{\rm cl}_y(v)}dv.
$$

The first is the symbol used for the area derivative (4.37), restricted here to fixed area. By integrating (4.43) by parts the second satisfies

$$
 R^{\rm cl}=4\pi G_N(E_H^{\rm cl}(\epsilon)+J^{\rm cl})-\epsilon a.
\tag{6}
$$

Both are bounded by constants at fixed area since $a\le a_{\max}=\sqrt{4\pi A}$. At fixed corner data and angle, (1) and $0\le e^{-\Xi^{\rm cl}}\le1$ give vanishing mean at each $v>\epsilon$. Integration in $v,y$ and then over corner data gives vanishing Gaussian mean for each of $J^{\rm cl},R^{\rm cl}$. Boundedness also gives vanishing Gaussian second moments. Quantitatively, integrate (1) against $e^{-z}dz$ and use monotonicity to obtain

$$
 \mathbb E[e^{-\Xi^{\rm cl}_y(v)}\mid\rho]\le C(1+\rho_y^2)m^{-2/3}
 \quad (v\ge\epsilon+m^{-2/3}).
$$

The omitted initial layer contributes at most $m^{-2/3}a_{\max}$ to $R^{\rm cl}$. When $\mathbb E\int\rho^3d\Omega<\infty$ both means are therefore $O(m^{-2/3})$. This moment condition holds for the $H^4$ Gaussian corner widths specified before (C.30), since $\int\rho^3\le A\sup\rho$ and the density estimate there bounds $(\sup\rho)^2$ by a constant times $A(1+\|h\|_{H^4})$.

Alternatively (5a) gives $O(m^{-1/2})$ for both means uniformly in the independent radiative widths and corner laws, since $\int\rho_y(1+\rho_y)d\Omega\le a_{\max}+A$. This also controls resolution-dependent corner densities normalized to the same $A$.

Write $\mathcal Q_{N,L}$ for finite-mode Weyl quantization in matrix elements. For fixed finite sums $\phi,\chi$ of occupation vectors, their mixed Wigner function equals the vacuum Wigner density times a polynomial $P_{\phi,\chi}$ in finitely many standardized variables, of fixed Gaussian $L^2$ norm. This follows from the oscillator wavefunctions (4.11)–(4.12) by Fourier transforming a Gaussian times a polynomial. Thus for $g=J^{\rm cl},R^{\rm cl}$,

$$
 |\langle\phi,\mathcal Q_{N,L}(g)\chi\rangle|
 \le \|P_{\phi,\chi}\|_2\,(\mathbb E_\Omega g^2)^{1/2}\ \longrightarrow\ 0 .
\tag{7}
$$

The same proof permits bounded corner multipliers on the tests, or finite corner-coordinate Hermite factors, using the corner multiplication convention. It only asserts convergence of the stated matrix elements. In particular, boundedness of a Weyl symbol alone would not justify a uniform bound on the operator norm.

### A lower bound from the actual clock form

Now use the positive self-adjoint focusing family $\widehat\Xi_y(v)$ of (4.16) and the clock form $q$ in (5.5), whenever realized as stated. Define

$$
\begin{aligned}
 J_{\rm sp}&=\frac1{4\pi G_N}\int
  \rho_y^{1/2}e^{-\widehat\Xi_y(1)}\rho_y^{1/2}d\Omega,\\
 R&=\int d\Omega\int_\epsilon^1
  \rho_y^{1/2}e^{-\widehat\Xi_y(v)}\rho_y^{1/2}dv
   =4\pi G_N(\widehat E_H(\epsilon)+J_{\rm sp})-\epsilon a .
\end{aligned}
\tag{8}
$$

The last identity is (4.44) and $\Xi_y(\epsilon)=0$. The name $J_{\rm sp}$ denotes a spectral choice for the area derivative. Its equality to the direct Weyl expression of (4.37) is **not** assumed. The integral definition of $R$ also works without any separately defined operator at $v=1$. These integrals use bounded forms, with $0\le R\le\Delta a_{\max} I$.

Let $\psi$ have finite uncapped cost and let $\phi$ be arbitrary. Put $\xi_y=\rho_y a^{-1/2}\psi$. Equations (5.3) and (C.12) give $\int\|\xi_y\|^2d\Omega=A\|a^{-1/2}\psi\|^2$. In the inner product of $\rho_y^{1/2}\phi$ and $\xi_y$, insert $e^{-\widehat\Xi_y(v)/2}$ on the former and $e^{+\widehat\Xi_y(v)/2}$ on the latter. This preserves the product almost everywhere by the spectral theorem. Cauchy–Schwarz yields

$$
 \boxed{\quad\Delta^2|\langle\phi,B_0\psi\rangle|^2
 \le q[\psi]\langle\phi,R\phi\rangle,\qquad
 B_0=a^{-1/2}\int \rho_y^{3/2}d\Omega.\quad}
\tag{9}
$$

The operator $B_0$ is bounded, positive and injective. Indeed Cauchy–Schwarz and Jensen applied to the commuting coordinate functions give $a/\sqrt{4\pi}\le B_0\le\sqrt A I$. This argument never commutes $\rho_y$ through the focusing family.

**Even without survival, exact continuum agreement is impossible for an ordinary self-adjoint focusing family.** Each $e^{-\widehat\Xi_y(v)/2}$ is injective by the spectral theorem. A vector of zero $R$-expectation would therefore satisfy $\rho_y^{1/2}\phi=0$ almost everywhere, hence $\langle\phi,a\phi\rangle=0$ and $\phi=0$. The identical argument gives strict positivity of $J_{\rm sp}$ when the final cut has such a realization. Each bounded operator individually differs from the zero matrix-element limit (7). There need be no uniform spectral gap. A sequence of injective positive operators can converge strongly to zero, and a prescription assigning infinite focusing on part of the Hilbert space changes the injectivity premise.

For normalized $\psi$, (C.12) implies

$$
 \langle a\rangle_\psi\ge\langle a^{-1}\rangle_\psi^{-1}
 \ge\Delta A/q[\psi].
$$

Using $\phi=\psi$ in (9) consequently gives the dimensionless bound

$$
 \boxed{\displaystyle
 \frac{\langle\psi,R\psi\rangle}{\Delta\sqrt{4\pi A}}
 \ge \left(\frac{\Delta r_A}{q[\psi]}\right)^3 .}
\tag{10}
$$

For a round fixed corner and no focusing, $q[\psi]=\Delta r_A$ and both sides equal one. For an accepted unit vector, $q[\psi]\le\ell$. By approximating it by fixed normalized finite-occupation vectors and using $\|R\|\le\Delta a_{\max}$, (7) and (10) imply a discrepancy at least $(\Delta r_A/\ell)^3$ minus any prescribed positive tolerance on one fixed such test, in the same units. The test may depend on the state and tolerance.

**Consequence for limits.** Suppose a sequence of spectral prescriptions on a common space has the same corner multiplication operators and matrix elements of $R_{N,L}$ agreeing with those of $\mathcal Q_{N,L}(R^{\rm cl})$ up to $o(1)$ on the indicated dense tests. Then every bounded sequence $\psi_{N,L}$ of bounded uncapped cost tends weakly to zero. Indeed, (7) and (9) give $\langle B_0\phi,\psi_{N,L}\rangle\to0$, and the range of $B_0$ on the tests is dense. In particular every fixed finite-window projection tends strongly to zero by taking $\psi_{N,L}$ to be the projection of a fixed unit vector. The same proof works if the $B_{0,N,L}$ converge strongly to the specified $B_0$. A single continuum realization whose $R$ has the limit matrix elements in (7) has no nonzero finite-cost vector.

The premise of this consequence is substantial. The product law (C.10) and expansion (C.11) explicitly allow differences between the two prescriptions. Applying (4.37) to $J^{\rm cl}$ alone cannot supply the premise for $R$.

## 3. The ordered derivative length and a conditional $N^2$ lower bound

### A quantum length estimate

On a finite-cost vector put

$$
 D_y(v)\xi_y=\left(\partial_v\widehat z^1\,\xi_y,\
            e^{\widehat z^1}\partial_v\widehat z^2\,\xi_y\right),\qquad
 E_y=\int_\epsilon^1\|e^{\widehat\Xi_y(v)/2}\xi_y\|^2dv .
$$

Only the two-component vector supplied by the squares of (4.16) is needed. Precisely, require a measurable vector field consistent as the upper endpoint increases, satisfying

$$
 F_y(v)=\tfrac14\int_\epsilon^v u\|D_y(u)\xi_y\|^2du
 \le \|\widehat\Xi_y(v)^{1/2}\xi_y\|^2
$$

almost everywhere. This follows for the direct integral of the two squared norms. A realization by other extensions must establish it on its actual domain. There is no use here of a separate endpoint field.

Writing $m_y=\|\xi_y\|^2$, Jensen in the spectral measure of $\widehat\Xi_y(v)$ gives

$$
 m_y e^{F_y(v)/m_y}\le\|e^{\widehat\Xi_y(v)/2}\xi_y\|^2,\qquad
 F_y(v)\le m_y\log\frac{E_y}{(1-v)m_y}.
\tag{11}
$$

For the second bound integrate the first from $v$ to 1 and use monotonicity of the scalar $F_y$. No monotonicity of the operator exponential is required. Zero $m_y$ gives zero derivative length. For $m_y>0$, set $G_y=F_y/m_y$. This scalar function is absolutely continuous on compact subintervals up to every $v<1$. Weighted Cauchy–Schwarz as in Ageev (92) gives

$$
 L_y^2:=\left(\int_\epsilon^1\|D_y(u)\xi_y\|du\right)^2
 \le\frac{4m_y}{\epsilon}
 \left(\int_\epsilon^1 e^{G_y(u)}du\right)
 \left(\int_\epsilon^1 G'_y(u)e^{-G_y(u)}du\right)
 \le\frac{4}{\epsilon}E_y .
\tag{12}
$$

The last factor is $1-e^{-G_y(1-)}\le1$, allowing $G_y(1-)=+\infty$, while the other factor is bounded by (11). Also $F_y(v)\le\|e^{\widehat\Xi_y(v)/2}\xi_y\|^2$ gives

$$
 \int d\Omega\int_\epsilon^1 (1-v)v\|D_y(v)\xi_y\|^2dv\le 4q[\psi],
 \qquad \int L_y^2d\Omega\le4q[\psi]/\epsilon .
\tag{13}
$$

The second estimate reaches the final cut. The first by itself would leave a divergent integral of $1/(1-v)$ in a direct Cauchy bound for $L_y$.

### Two classical currents

Write $f=Y_{00}=1/\sqrt{4\pi}$, $\omega_n=\pi n/D$, $s_n(r)=\sqrt{2/D}\sin(\omega_n r)$. Continue the cosines and sines by their formulas to $0\le r\le\Delta=2D$. Let $Q^1_n(y)$ denote the first-polarization position coefficient in the **cosine** basis. Define the incoming canonical operators

$$
 P_n=p_{1,n,00},\qquad Z_n=\int d\Omega\,\rho_y^2 f(y) Q^1_n(y).
$$

At finite mode count these are ordinary operators on the product representation. With infinitely many angles, $Z_n$ exists as a coordinate multiplier for the stated Gaussian widths and $\rho^2\in L^2(d\Omega)$ almost surely, by square summability at each fixed radial frequency. The coefficient of $q_{1,n,00}$ in $Z_n$ is $A/(4\pi)$ independently of the corner variables. The other coordinates commute with its momentum. This gives the Weyl translation law with infinitesimal bracket

$$
 [Z_n,P_j]=i\hbar\,\delta_{nj} A/(4\pi).
\tag{14}
$$

The conservation identity (C.24b) follows by differentiating the paired currents using (A.46) and (C.24a). There is no need for $H_r=H_l$ on the initial diagonal to obtain conservation. For a real packet $b(r)$, prescribe $H_r=b(r) f\,\partial_1$ and $H_l=b(\Delta-r) f\,\partial_1$ on that diagonal. This gives the reflection symmetry required for the two axes to contribute equally. For $b=e_n$ the initial sum of the two derivatives is $16\pi G_N P_1/(\epsilon^2\rho_y^2)$ in its first component, by (A.45b). For $b=s_n$ their difference is $\partial_r Q^1$ in its first component. The integral of $s_n\partial_r Q^1$ on the half interval equals $-\omega_n Q^1_n$, by integration by parts. Integrating (C.24b) as in (C.24c) therefore gives

$$
 \int d\Omega\,\rho_y^2\int_\epsilon^1 v^2
      \langle\partial_v z,H_r(1-v,0)\rangle_g dv
 =\begin{cases}
 -16\pi G_N P_n & b=e_n,\\
 +\epsilon^2\omega_n Z_n & b=s_n.
 \end{cases}
\tag{15}
$$

These are identities of smooth classical data. The sine in the second line is a test function. The canonical mode expansion stays exactly the cosine expansion of §4.4.

### Additional quantum hypothesis

Here is one precise weak implementation of (15). It is stronger than the assumptions in (11)–(13). For $N\ge2$ test the adjacent differences

$$
 g_n^+=e_n-e_{n+1},\quad g_n^-=s_n-s_{n+1},\quad
 V_n=P_n-P_{n+1},\quad U_n=\omega_n Z_n-\omega_{n+1} Z_{n+1},
 \qquad 1\le n<N.
$$

Take arbitrary tests $\phi_n$ in operator cores of the corresponding $V_n$ or $U_n$. Write $\Gamma_y=\rho_y a^{1/2}$ and prescribe a column in the first target component on the diagonal,

$$
 b_y(r)= f \sum_{n=1}^{N-1}g_n^\pm(r)\,\Gamma_y\phi_n,\qquad
 h_y(r)=\|b_y(r)\| .
$$

The two initial vectors are $b_y(r)$ and $b_y(\Delta-r)$. The bound $\int\|\Gamma_y\phi\|^2d\Omega\le A a_{\max}\|\phi\|^2$ ensures that these are defined almost everywhere for the tests. Assume an axis column $H_y(v)$ satisfies

$$
\begin{aligned}
 \|H_y(v)\|&\le \frac{\epsilon}{v}h_y(1-v)+
            \frac{1}{\epsilon}\int_0^\Delta h_y(r)dr,\\
 \int d\Omega\int_\epsilon^1 v^2\langle D_y(v)\xi_y,H_y(v)\rangle dv
 &=\begin{cases}
 -16\pi G_N\sum_{n=1}^{N-1}\langle\psi,V_n\phi_n\rangle & (+),\\
 +\epsilon^2\sum_{n=1}^{N-1}\langle\psi,U_n\phi_n\rangle & (-).
 \end{cases}
\end{aligned}
\tag{16}
$$

Only the paired identity is required on the specific vector $\psi$. The two area weights split as $\rho_y a^{-1/2}$ on the clock side and $\rho_y a^{1/2}$ on the test side. The factorization in (16) imposes an ordering.

The norm estimate follows if transport in (C.24a) uses unitary parallel propagation in the two-component Hilbert space. Indeed, writing $w=1-r-l$, integration gives

$$
 w\|H_r(r,l)\|\le\epsilon h_y(r)+
        \int_l^{\Delta-r}\|H_l(r,u)\|du
$$

and the reflected estimate for $H_l$. After subtracting the initial terms from the two weighted norms, the positive remainders on strips $w-\epsilon\le t$ are bounded by

$$
 R_y(t)\le\int_0^\Delta h_y(r)dr+\int_0^t R_y(u)\,\frac{du}{\epsilon+u}.
$$

This uses $\epsilon/w\le1$ for the initial contribution. Grönwall gives $R_y(t)\le(\epsilon+t)\int h_y/\epsilon$. The same bound follows by iteration for the Volterra integral solutions, using the finite $\int_0^\Delta du/(\epsilon+u)$. Evaluating on $l=0$ proves (16)'s first line. Covariant vector equations with a shared skew connection, the stated boundary traces and valid integration by parts would also preserve the paired current. Weyl ordering a whole nonlinear symbol need not implement this transport or the second line of (16).

### Proposition 2

If (16) holds on the cores just described for a finite-cost vector, then

$$
\boxed{\displaystyle
 q[\psi]\ge
 \frac{2\pi G_N\hbar\,\epsilon^2}{C_\epsilon^2\sqrt{4\pi A}}
 (N^2-1)\|\psi\|^2,\qquad
 C_\epsilon=2\epsilon+\frac{\sqrt2\,\Delta}{\epsilon^{3/2}}.}
\tag{17}
$$

Consequently (16) for arbitrarily large $N$ forces $\psi=0$. This test uses both ordered squares, permits fluctuating positive corner density and uses no high-frequency choice of variances in the uncertainty step.

**Proof.** Put $\Phi^2=\sum_n\|\phi_n\|^2$. On $[0,D]$ each $g_n^\pm$ is, up to sign, $2\sin(\pi r/(2D))$ times the normalized half-integer sine or cosine of frequency $(n+1/2)\pi/D$. In either family the half-integer functions are orthonormal. Hence $4\sin^2(\pi r/(2D))\le 2\pi r/D$, reflection with $1/r\le1/(\Delta-r)$ on the other half, and the bound on $\Gamma_y$ yield

$$
 \int d\Omega\int_0^\Delta h_y(r)^2\,\frac{dr}{r}
 \le (4\pi/D) f^2 A a_{\max}\Phi^2
 = (A a_{\max}/D)\Phi^2 .
\tag{18}
$$

Apply the first estimate of (13) to the $\epsilon h_y/v$ term in (16). This contributes at most $2\epsilon\sqrt{q[\psi]}$ times the square root of the left side of (18). For the remainder use the second estimate of (13) and $(\int h_y)^2\le(\Delta^2/2)\int h_y^2dr/r$. Thus both right sides of (16) are bounded in absolute value by $K_\epsilon\sqrt{q[\psi]}\Phi$, with $K_\epsilon=C_\epsilon\sqrt{A a_{\max}/D}$. The adjoint definition on cores gives membership in the indicated operator domains and

$$
 16\pi G_N\left(\sum_n\|V_n\psi\|^2\right)^{1/2}\le K_\epsilon\sqrt{q[\psi]},\qquad
 \epsilon^2\left(\sum_n\|U_n\psi\|^2\right)^{1/2}\le K_\epsilon\sqrt{q[\psi]} .
$$

The form uncertainty inequality from (14) gives

$$
 \hbar\,\frac A{4\pi}(\omega_n+\omega_{n+1})\|\psi\|^2
 \le 2\|U_n\psi\|\,\|V_n\psi\|.
$$

For example translate by $e^{itV_n/\hbar}$, which shifts $U_n$ by a scalar. Pair the commutator with $\psi$, divide by $t$ and take $t\to0$ using the domain of $V_n$. This avoids any product-domain requirement. Sum in $n$, use $\sum_{n=1}^{N-1}(2n+1)=N^2-1$, and apply Cauchy–Schwarz. The result is (17).

If either identity in (16) has an error bounded by $d_N\Phi$, with a common bound for both signs, the same proof gives

$$
 K_\epsilon\sqrt{q[\psi]}+d_N
 \ge \sqrt{2\pi G_N\hbar\,\epsilon^2 A/D}\ \sqrt{N^2-1}\ \|\psi\|.
\tag{19}
$$

Thus an aggregate error $o(N)$ would still exclude a nonzero fixed vector of finite cost. With the norm bound and a surviving vector, (19) instead demands a correction of at least linear size in this test norm, or failure of a domain premise.

**Using only the cosine current.** In the widths of §4.4, even the single-mode first line of (15) gives a test. Choose a finite occupation unit vector $\phi$ with $\langle\psi,\phi\rangle\ne0$. For a mode $n$ outside its occupied labels, $\phi_n=P_n\phi/\sigma_n$ has norm one with $\sigma_n^2=\hbar^2sn/2$. The vectors $(P_n^2/\sigma_n^2-I)\phi$ are orthogonal with norm $\sqrt2$, by (4.11). Hence

$$
 \frac{\langle\psi,P_n\phi_n\rangle}{\sigma_n}
 \longrightarrow\langle\psi,\phi\rangle .
$$

An implementation of that matrix element by the derivative pairing in (16) with $L^2(d\Omega)$ norm of $\sup_v\|H_y(v)\|$ growing as $o(\sqrt n)$, even up to an $o(\sqrt n)$ error, contradicts (12). A unitary transport of the original first-polarization cosine satisfies a uniform bound by the estimate preceding Proposition 2. This variant needs no sine probe and no common operator core for the clock and the momenta.

## 4. What becomes of the affine switch in (4.17d)?

### Proposition 3

Return to the equal-angular-width representation of §4.4. Choose a single fixed first-polarization cosine packet $b=e_jY_{00}\partial_1$, with $j\ge1$ fixed, so that $\Pi_b=P_j$. Write $d_y(v)=\int_v^1 e^{\Xi^{\rm cl}_y(u)}du$ as in (4.17c). For a fixed smooth function $\theta$ equal to zero on $[0,1]$, equal to one on $[2,\infty)$, with $0\le\theta\le1$, put $\tau_R(d)=\theta(d/R)$, $R\ge1$.

Let $\chi$ be a Gaussian translated in finitely many radiative positions times a square-integrable corner wavefunction supported where $0<\rho_-\le\rho_y\le\rho_+<\infty$ for every $y$. Assume the same corner representation at every resolution. For $N\ge j$ the direct Weyl source obeys

$$
 \left\|[\mathcal Q_{N,L}(\Pi_{b,\tau_R})-P_j]\chi\right\|^2
 \le C_\chi\,R\,(N+1)\frac{C_1^N}{(N!)^2}
\tag{20}
$$

with constants uniform in $L$ and $R$. This is the part of (C.30) needed here, with explicit dependence on the size of the switch interval. It allows, for example, $R=N^N$ by $N!\ge(N/e)^N$. The proof below uses the finite-mode Weyl kernel and the exact classical reconstruction.

Suppose also that $\tau$ is smooth, zero near 0 and constant for large $d$. Denote that constant by $\tau(\infty)$. The same bound with $P_j$ replaced by $\tau(\infty)P_j$ holds for fixed $\tau$ with constants depending on the switch. This follows by the identical proof for a bounded multiplier $\tau-\tau(\infty)$ supported in a bounded interval. Consequently for every Hilbert vector $\psi$

$$
 \lim_{N,L\to\infty}
 \langle\psi,\mathcal Q_{N,L}(\Pi_{b,\tau})\chi\rangle
 =\tau(\infty)\langle\psi,P_j\chi\rangle.
\tag{21}
$$

Every switch of compact support in $(0,\infty)$ gives zero. Taking the continuum limit with a fixed switch that returns to one at any sufficiently large distance retains the entire momentum matrix element. These limits concern the symbol of the complete source with its field-dependent position, as ordered after (C.27).

### Proof of (20)

**Classical localization.** At one angle write $X=\Xi_y^{\rm cl}(1)$ and $Q^1=u+\widetilde Q^1$, where $u$ is its radial average. On a fixed corner band, (C.25) gives with positive constants uniform in $y$

$$
 X\ge c\left(\|(Q^1)'\|_2^2+\|P_1\|_2^2+
    \|e^{Q^1}(Q^2)'\|_2^2+\|e^{-Q^1}P_2\|_2^2\right),\qquad
 \|\widetilde Q^1\|_\infty\le C\sqrt X .
\tag{22}
$$

For a sine or cosine sum, the sup norm is bounded by $C\sqrt{N+1}$ times its $L^2$ norm. Applying this also to each of the last two unweighted sums, the cost of restoring the weight is at most $e^{2\|\widetilde Q^1\|_\infty}$. Equations (A.45b), (A.47) then give the estimate of (C.26),

$$
 \sup_v\partial_v\Xi_y^{\rm cl}(v)\le C(N+1)X e^{C\sqrt X}.
$$

For $d_y(v)\le2R$, integration of $\partial_{d_y}\exp(\Xi_y^{\rm cl})=-\partial_v\Xi_y^{\rm cl}$ gives

$$
 e^{\Xi_y^{\rm cl}(v)}\ge e^X-2R\,C(N+1)X e^{C\sqrt X}.
$$

If the right side is at least $e^X/2$, the interval of those $v$'s has length at most $4Re^{-X}$ by $dv/dd_y=-e^{-\Xi_y^{\rm cl}(v)}$. Otherwise $e^X\le4RC(N+1)Xe^{C\sqrt X}$, so even the trivial length bound $\Delta$ is bounded by a constant times $R(N+1)e^{-X/2}$. In both cases the latter bound holds. The classical $H_b$ of (C.24a) is bounded in target norm by $\sup |b|_g$, by the same weighted maximum argument as (A.47). This is uniform for the chosen polarization. Denote the local difference integrand in (4.17d) by $F_y$, so $\Pi_{b,\tau_R}-\Pi_b=\int \rho_y^2 F_y d\Omega$. Cauchy–Schwarz in $v$, using $\int v|\partial_v z|_g^2dv=4X$, gives

$$
 |F_y|^2\le C R(N+1)e^{-cX}.
\tag{23}
$$

**An estimate of the Weyl kernel with its midpoint retained.** Shift symmetry of $Z^2$ makes $F_y$ independent of the constant $Q^2$ mode. Rotate angular modes so that the active coordinates are the combinations in direction $(Y_{\ell m}(y))/B$. The physical coefficients $q_{\alpha n},p_{\alpha n}$ at this angle are $B$ times those canonical variables. Their effective commutator is $i\hbar B^2$. Orthogonal angular combinations are spectators. Equal widths at each frequency preserve the Gaussian product under this rotation, allowing the translated centers to rotate as well.

Fourier transform the constant second mode to its momentum $k=p_{2,0}$. It is a multiplication parameter in the kernel. At fixed $k$, let $x,x'\in\mathbb R^{d}$, $d=2N+1$, be output and input coordinates in the remaining physical variables and write $q=(x+x')/2$. Let $K_k(x,x')$ denote the Weyl kernel of $F_y$ with effective Planck constant $\hbar B^2$. Put $u=q_{1,0}/\sqrt D$ and choose the positive midpoint weight

$$
 \gamma(q)=e^{-u/2}(1+e^{2u}q_{2,1}^2)^2 .
$$

The input density in $x'_{2,1}$ is Gaussian with a uniformly bounded supremum since $B\ge1/\sqrt{4\pi}$ and its width is fixed before multiplication by $B$. Integrating $\gamma^{-1}$ against that one-dimensional input probability gives a bound

$$
 e^{u/2}\min(1,C e^{-u})\le C'
$$

uniformly in $x$ and the remaining input coordinates. Here the midpoint substitution in $x'_{2,1}$ costs a factor of two. The remaining input density integrates to one. Cauchy–Schwarz in $x'$ with $\gamma$ therefore bounds the squared output norm on this normalized active packet by $C'\int\gamma|K_k|^2dx\,dx'$. Integrating the squared norm in $k$ against its Gaussian probability $\nu$, and using Plancherel in $x-x'$, gives

$$
 \frac{C'}{(2\pi\hbar B^2)^d}
 \int \nu(dk)\int dq\,dp\,\gamma(q)|F_y(q,p,k)|^2 .
\tag{24}
$$

The Fourier transform is interpreted in $L^2$ for almost every midpoint and fiber. The bound below gives finiteness of the weighted kernel integral and hence the action on the stated tests.

**Integrating both tails of the free first coordinate.** From (22), $e^u|q_{2,1}|\le C e^{C\sqrt X}\sqrt X$, so the polynomial part of $\gamma$ can be absorbed in (23) by decreasing $c>0$. Write $d_1=\|(Q^1)'\|_2$. For $1\le n\le N$, let $G_+$ be the Gram matrix of $s_n$ in weight $e^{2Q^1}$, and $G_-$ the Gram matrix of $e_n$ in weight $e^{-2Q^1}$. Integration in the nonconstant $Q^2,P_2$ coordinates in (22) costs at most

$$
 \frac{C^N}{N!\sqrt{\det G_+\det G_-}} .
$$

For the $P_2$ integral complete the square at fixed $k$, dropping the nonnegative minimum. Reserve half of its exponent first, since for the full sum $\|e^{-Q^1}P_2\|_2^2\ge e^{-2u-Cd_1}k^2$. Integration of this reserved factor over $\nu$, using its uniformly bounded density, therefore contributes at most $\min(1,C e^{u+Cd_1})$. In particular

$$
 \int_{\mathbb R} e^{-u/2}\min(1,C e^{u+Cd_1})\,du\le C'e^{C'd_1}.
$$

This step controls the negative tail as well as the positive tail. No Gaussian in the Weyl midpoint was substituted for an input Gaussian.

As in (C.29), diagonalize each Gram matrix and apply Jensen to each normalized eigenfunction squared. Summing gives

$$
 \log(\det G_+\det G_-)
 \ge 2\int_0^D Q^1\sum_{n=1}^N(s_n^2-e_n^2)dr
 \ge -C d_1 .
$$

Only the coefficients at $2n$ enter, and their absolute sum is bounded by $C d_1$ using $\sum n^{-2}<\infty$. The resulting $e^{Cd_1}$ factors are absorbed into $e^{-c d_1^2}$ by changing constants. Integrating the nonconstant $Q^1$ variables supplies another $C^N/N!$ since $d_1^2=\sum_{n\ge1}\omega_n^2 q_{1,n}^2$. The $P_1$ Gaussian integral costs at most $C^{N+1}$. This proves (20) at fixed angle and corner, since the prefactor in (24) is at most exponential in $N$ uniformly in $L$. The angular integral follows by the triangle inequality with total weight $A$, then integrate over the corner band. Constants may depend on the band, the packet and the fixed parameters.

### A test for survival at a single fixed source

The vectors $P_j\chi$ in (21) span a dense subspace as the finite position translations and corner tests vary. To see this, use the momentum Gaussian probability representation with vacuum equal to one. Orthogonality annihilates every finite-dimensional Fourier transform of the putative orthogonal vector times $p_{1,j,00}$ against that probability. This product is integrable by Cauchy–Schwarz. Cylinder sets determine the measure, and $p_{1,j,00}=0$ has probability zero. Corner test functions on increasing bands are dense for positive continuous densities. This proves the claim including the corner variables.

Thus for **every** nonzero $\psi$, some test has $\langle\psi,P_j\chi\rangle\ne0$. For that test (21) cannot be represented by integration of $\tau$ against a finite complex measure on $0<d<\infty$. In fact it cannot even be continuous under the single switch sequence $\tau_R\to0$ pointwise at each finite distance. As a linear functional on the stated switches, it is evaluation at infinity times a fixed coefficient.

For a concrete sufficient condition for such continuity on finite-cost states, suppose the matrix elements for $\tau_R$ have the form

$$
 -\frac{1}{16\pi G_N}\int d\Omega\int_\epsilon^1 v^2
 \langle D_y(v)\xi_y,H_{R,y,\chi}(v)\rangle dv+o_{R\to\infty}(1),
\tag{25}
$$

where $\|H_{R,y,\chi}(v)\|\le C_\chi(y)\in L^2(d\Omega)$ and $H_{R,y,\chi}(v)\rightharpoonup0$ for almost every $(y,v)$. The integrand is dominated in absolute value by $\|D_y(v)\xi_y\| C_\chi(y)$, integrable by (12). The limit in (25) vanishes. For instance a true spectral switch $\theta(d_y(v)/R)$ acting on a fixed transported test column meets the convergence requirement if $d_y(v)$ is an ordinary self-adjoint operator on the test space. Unitary transport of a fixed first-polarization packet as above supplies the bound on the column. This comparison uses the continuum matrix elements **after** the cutoff limit.

By (21) and density, (25) for all these tests forces $\psi=0$. Equivalently, a surviving vector must exhibit a discrepancy of magnitude tending to $|\langle\psi,P_j\chi\rangle|$ on some test, or fail one of the stated pairing hypotheses. The order of limits is essential. A change of source at each cutoff, a field-dependent Weyl switch with no spectral representation, or a singular contribution at infinite distance could evade (25). The classical source identity alone supplies none of these implementation choices.

## 5. The classical endpoint bracket on smooth data

This is a check on the commutator question in [the endpoint note](endpoint.md), §3. Fix a single smooth reconstructed solution, both polarizations allowed, and keep the corner data fixed. For one angular fiber take the derivative of $z^1(v)$ in the $P_1$ direction

$$
 K_N(u)=\sum_{n=0}^N e_n(0)e_n(u)
 =\frac{\sin((N+1/2)\pi u/D)}{D\sin(\pi u/(2D))}.
$$

This is the canonical bracket of the truncated endpoint coordinate with the interior field, with $\{q,p\}=1$. Reflection supplies the continuation to $[0,2D]$. For any $\epsilon<v<1$, let $\Pi_v$ be target parallel transport along the observed axis from its outer endpoint to $v$. With $e_1=\partial_1$ a unit vector at each end,

$$
 \lim_{N\to\infty}\delta_{K_N} z^1(v)
 =-\frac{8\pi G_N}{\epsilon\rho_y^2 v}
   \langle e_1,\Pi_v e_1\rangle_g .
\tag{26}
$$

In particular the limiting magnitude is bounded independently of shear. For a normalized angular harmonic $f$ used at both ends, the full bracket is the integral of this expression times $f^2d\Omega$. A smooth interior smearing supported away from the endpoints can also be integrated into (26).

**Proof.** Use $t=\Delta-l$, $w=\epsilon+t-r$ and $Y=w\,\delta Z$ on $0\le r\le t\le T<\Delta$. Covariantly vary (A.44). The first derivatives of $\delta Z$ cancel against the two derivatives of $w$ when computing $\nabla_r\nabla_t Y$. What remains is

$$
 \nabla_r\nabla_t Y=\mathcal R(r,t)Y,\qquad
 Y(t,t)=0,\qquad
 \nabla_tY(t,t)=-\epsilon c_y K_N(t)e_1 .
$$

Here $c_y=8\pi G_N/(\epsilon^2\rho_y^2)$ as in §1, and $\mathcal R Y=-{\rm Riem}(Y,Z_r)Z_t$ in the convention $[\nabla_s,\nabla_r]V={\rm Riem}(Z_s,Z_r)V$. The initial derivative follows by varying (A.45b) at fixed positions and using $\partial_t=-\partial_l$ in these coordinates. For the fixed smooth background, the coefficients are bounded.

Integrate first in $r$ from $r=t$ and then in $t$ from $t=r$, with parallel transport on each segment. This yields $Y=F_N+\mathcal VY$, where

$$
 F_N(r,t)=-\epsilon c_y\int_r^t
       \Pi_{(r,u)\to(r,t)}\,\Pi_{(u,u)\to(r,u)} e_1(u,u) K_N(u)\,du,
 \qquad
 |(\mathcal VY)(r,t)|\le C\int_r^t du\int_r^u |Y(x,u)|dx .
$$

The transport kernel and its first $u$-derivative are uniformly bounded on this fixed triangle. Primitives of $K_N$ are uniformly bounded there. Indeed on $[0,D]$ split off $u\lesssim D/(N+1)$, then apply integration by parts to the sine against the decreasing reciprocal denominator. On compact subintervals of $(0,2D)$ its integral against a smooth coefficient tends to zero by oscillation. Since $\int_0^D K_N=1$, subtracting the kernel value at zero shows that $\int_0^t K_N(u)F(u)du\to F(0)$ for smooth $F$ and $0<t<2D$.

Consequently $F_N$ is uniformly bounded and tends to zero at every $r>0$. At $r=0,\ t>0$ its limit is $-\epsilon c_y\Pi_{\epsilon+t}e_1$. The iterates $\mathcal V^k F_N$ for $k\ge1$ tend to zero everywhere by dominated convergence, since the line $x=0$ has zero integration measure. The tail is uniform by the bound $\|\mathcal V^k\|\le (CT^2)^k/k!$, obtained by iterating the outer time integral. Dividing by $w=v$ on the axis gives (26). Bounded convergence applies to the stated smearings on a fixed smooth background and positive continuous density.

For the shear-free solution the transport factor is one. For a radial constant geodesic with $P_1=0,\ P_2=k\ne0,\ Q^1=q$, put $u=(8\pi G_N/\rho_y^2)(1/\epsilon-1/v)|k|e^{-q}$. Then $z^1=q+\log\cosh u$ and $z^2=Q^2-\operatorname{sgn}(k)e^{-q}\tanh u$. The rotation angle in the orthonormal frame has magnitude $\int_0^u\operatorname{sech}(x)dx=\arctan(\sinh u)$, giving the factor $\operatorname{sech}u$ in (26).

At finite mode count, the commutator with a linear canonical observable gives $i\hbar$ times the Weyl quantization of the bracket wherever that kernel identity is defined. The estimates for the Volterra remainder in (26) can depend on the entire smooth solution, including its derivatives. They do not control the associated Weyl operator on the varying Gaussian data of §1. A quantum estimate on the shrinking phase orbit in the endpoint note remains an independent requirement.
