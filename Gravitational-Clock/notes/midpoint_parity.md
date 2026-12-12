# An exact interior reflection identity for the first velocity

This identity uses the full nonlinear fields of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (4.16), (A.43)–(A.47), with the ordinary cosine prescription of §4.4. It requires both the actual characteristic equation and the symmetric extension of the half-diagonal data for a single incoming cone. The integrated first velocity over the **first half** of the physical time interval has an explicitly known part odd under a radial unitary. That part is a linear quadrature, independent of the nonlinear evolution and of the corner density.

## 1. The classical identity

Let $\Delta=1-\epsilon=2D$, $v_*=\epsilon+D=(1+\epsilon)/2$. Fix a generator at positive corner density. The characteristic coordinates are $r,l\ge0$, $r+l\le2D$ as in Figure 38 of v4. The initial data on the diagonal are

$$
 Q^\alpha(r)=Z^\alpha(r,2D-r),\qquad
 P_\alpha(r)=\frac{\epsilon^2\rho_S^2}{16\pi G_N}
        g_{\alpha\beta}(Q)(\partial_r+\partial_l)Z^\beta(r,2D-r).
$$

Here $g=\operatorname{diag}(1,e^{2Z^1})$. The entire diagonal is the reflected extension of the cosine polynomials on $[0,D]$, equivalently the same cosine formulas on $[0,2D]$. The right profile is $z_R^\alpha(v)=Z^\alpha(0,1-v)$, with $z_R^\alpha(\epsilon)=Q^\alpha(0)$.

Let $\mathcal R$ multiply **both** positions and momenta of **both** polarizations at radial index $n$ by $(-1)^n$. On the initial segment $0\le r'\le D$ this gives

$$
  (\mathcal R Q)^\alpha(r')=Q^\alpha(D-r'),\qquad
  (\mathcal R P)_\alpha(r')=P_\alpha(D-r')                                      \tag{1}
$$

by the cosine identity. Denote by $Z'$ the solution for these transformed data. On the smaller triangle

$$
        r'\ge0,\qquad l'\ge D,\qquad r'+l'\le2D
$$

one has

$$
               Z'(r',l')=Z(l'-D,r'+D).                                  \tag{2}
$$

Indeed the map $(r,l)=(l'-D,r'+D)$ interchanges the two derivative directions, preserves $r+l$, and leaves the right side of
$\nabla_r\partial_l Z=(\partial_r Z+\partial_l Z)/(1-r-l)$ unchanged. The left side is unchanged because the connection is torsion free. On the initial segment $l'=2D-r'$ we have $r=D-r'$ and the sum of the two derivatives is preserved. Thus (1) holds also for the full momentum with the metric evaluated at the transformed position. The difference of the derivatives is fixed by differentiating (1). Uniqueness in this domain of dependence gives (2), without any assumption that the solution is homogeneous in $r$. In particular the map fixes $(0,D)$.

Writing $D_v=\partial_v z_R^1(v)$ and $a(Q,P)=\int_\epsilon^{v_*}D_v\,dv$, we therefore have

$$
 \begin{aligned}
       a(Q,P)&=Z^1(0,D)-Q^1(0),\\
       a(\mathcal R Q,\mathcal R P)&=Z^1(0,D)-Q^1(D),\\
       a(Q,P)-a(\mathcal R Q,\mathcal R P)&=Q^1(D)-Q^1(0).
 \end{aligned}                                                           \tag{3}
$$

The meeting value is at an interior time on the right profile. Reflecting the two original axes through each other would instead give the same profile for symmetric incoming data. The subtriangle in (2) matters.

## 2. Weyl matrices

Use $M=(L+1)^2$, $H=\sqrt{M/(4\pi)}$ and the normalized angular evaluation vector $u_y=(Y_{\ell m}(y)/H)_{\ell\le L}$ in the orthonormal real harmonics for $d\Omega$. At $y$ let $I_y v=u_y\otimes v$ be the active embedding of the channel list. In standard deviation one coordinates the active positions are $x_{1,n}=a^\dagger_{1,n}+a_{1,n}$. The first diagonal position is

$$
  Q^1(r)=H\left(\frac{\Delta q_{1,0}}{\sqrt D}x_{1,0}
          +\sqrt{\frac2D}\sum_{n=1}^N
                  \Delta q_{1,n}\cos(\pi n r/D)x_{1,n}\right).
$$

Put $R_y=\Gamma(\mathcal R)$ on the active modes with identity on spectators, a self-adjoint unitary. Let $A_y$ denote the Weyl matrix of $a$, equivalently the time integral of the weak Weyl matrices of $D_v$. On finite Hermite pairs we have the exact equality

$$
 \boxed{\displaystyle
      A_y-R_y A_y R_y=B_y
          =-2H\sqrt{2/D}\sum_{1\le n\le N,\ n\ {\rm odd}}
                                       \Delta q_{1,n}\,x_{1,n}.}         \tag{4}
$$

Indeed the phase-space change on the finite active factor is orthogonal and canonical. Covariance follows by the substitution of these signs in the position and momentum variables of the mixed Wigner integral. Every entry in this calculation is absolutely integrable jointly in phase space and time by the Gaussian-polynomial mixed density and the initial speed bound (A.47), with at most linear factors of the momenta and exponential weights in positions at fixed cutoffs. Thus (3) gives (4), with no symbolic product approximation. Spectator identity extends it to finite Hermites in all labels.

For $N\ge1$ write $B_y=b_{N,L} x_y$ with $x_y$ a unit first odd radial position, the sign included in its direction. With $s=A/(4G_N\hbar)$ and $(\Delta q_{1,n})^2=(2sn)^{-1}$ from v4 near (4.19),

$$
    b_{N,L}^2=\|B_y\Omega\|^2
       =\frac{4H^2}{Ds}\sum_{1\le n\le N,\ n\ {\rm odd}}\frac1n
           \asymp M\log(N+1).                                           \tag{5}
$$

At $N=0$ this comparison quadrature is zero. At every $N\ge1$, $R_yB_yR_y=-B_y$ on the natural position domain, and $B_y\Omega$ is a single one-particle vector. The corner density enters neither (4) nor (5).

## 3. Weak forms and domains

Take inner products linear in the second argument. Whenever the measured first column

$$
      f\longmapsto (\sqrt v\,\widehat D_{y,v} f/2)_{\epsilon<v<v_*}
$$

has finite squared norm $E_y[f]$, write $A_y f$ for its vector-valued time integral with coefficient $2/\sqrt v$. Then

$$
      \|A_y f\|\le c_* E_y[f]^{1/2},\qquad
          c_* = 2\sqrt{\log(v_*/\epsilon)} .                            \tag{6}
$$

We give precise sufficient conditions for using (4). They do not assume a priori that $R_y$ preserves the domain.

* Suppose $f,R_y f$ both have finite cost. Assume that on these inputs the pairing of $A_y$ against any finite Hermite bra uses a common symmetric regularization of the bare matrices, e.g. applying positive oscillator heat to the kets and removing it, or taking ordinary total-degree sums if they converge. The regularization commutes with $R_y$. In the heat version one can use the mixed integrals directly at positive heat, or first pass from the finite Hermite sums to them by Gaussian decay. Then $f\in D(B_y)$ and (4) holds as a vector equality on $f$. Indeed on subtracting the two regularized expressions the right side tested against a finite Hermite $g$ tends to $\langle B_y g,f\rangle$, since $B_y g$ is finite. The bound from the two outputs and the fact that finite Hermites are a core for the position operator prove the claim. Equivalently it suffices that $A_y$ be symmetric with the stated matrix on a domain containing all finite Hermites and the two inputs.
* Suppose $f,g$ are finite-cost inputs approximated in the measured graph by finite Hermites, and those finite approximants have the stated mixed matrices. For a bounded spectator operator $S_y$, on finite Hermites one has

$$
  \langle R_y S_y g,B_y f\rangle
       =\langle R_y S_y g,A_y f\rangle
                    -\langle A_y g,R_y S_y^* f\rangle .                 \tag{7}
$$

Indeed this is (4) with symmetry and spectator identity. In this argument the matrix of $S_y$ need only be tested between the finitely many spectator occupations present. The right side extends continuously to the indicated graph limits by (6). The left side has the same limit whenever interpreted by that simultaneous graph approximation. For the ordinary pairing it suffices that $f\in D(B_y)$, with **no** convergence in the graph of $B_y$ required. First keep the finite approximant $g_n$ fixed and move $B_y$ onto $R_y S_y g_n$, which has finite active degree even for a general spectator operator. Pass to $f$ in the measured graph, move $B_y$ back onto this fixed $f$, then pass to $g$ in the measured graph. The same pairing is available if the angular average of the left sides extends continuously in ambient norm and there are global graph approximations. The spectator slices of [parity_transfer.md (4)–(5)](parity_transfer.md) supply the required position domain on almost every angle for the indicated contracted $f$. A finite-matrix formula by itself need not control graph limits of a chosen extension.

The first condition in §3 implies

$$
       \|B_y f\|^2\le 2c_*^2\big(E_y[f]+E_y[R_y f]\big) .               \tag{8}
$$

The same holds with the full odd radial reflection $R$ replacing $R_y$ on inputs because $R R_y$ acts only on spectators, when the measured column respects that factorization. No invariance of the clock under $R$ has been used. The second condition permits (7) without paying for the reflected input's energy. Both statements concern assumptions about the realization of (4.16) beyond the formal Weyl matrix identity.

## 4. Exponential cost of a radial reflection on the full clock

Use the global odd radial reflection $R$ at each rectangle. Let $U$ be the actual positive incoming clock form (5.5) at that resolution, including the corner weights. Here we fix a corner and assume the usual active-factor action with spectator identity. Take a measurable angular set $\mathcal O$ with $\sigma(\mathcal O)=p>0$ on which $4\pi\rho_S(y)^2/a_c\ge w_0>0$, where $a_c=\int\rho_S\,d\Omega$. For a sequence of resolutions we use common positive lower bounds for $p,w_0$. We allow a nondense form domain, assigning infinite cost outside it. Use the first weak condition in §3 whenever the two inputs have finite first-column costs, or simply the resulting (8).

For any unit vector $\psi$, one has

$$
 \boxed{\displaystyle
 U[\psi]+U[R\psi]\ \ge\
        2D w_0 p\,
        \exp\!\left(\frac{b_{N,L}^2}{4c_*^2 p}
                     \int_{\mathcal O}\|x_y\psi\|^2\,d\sigma\right) .}   \tag{9}
$$

Indeed $v\ge v_*$ leaves the first square up to $v_*$ in the focus, so for almost every such $v$,

$$
       \|e^{\widehat\Xi_y(v)/2}\psi\|^2
          \ge \exp\big(\|\widehat\Xi_y(v)^{1/2}\psi\|^2\big)
          \ge \exp(E_y[\psi])
$$

by ordinary scalar Jensen in the spectral law of this unit vector. The inequalities include the infinite case. Integrating over the remaining time length $D$ and over $\mathcal O$, then applying Jensen over the two inputs and angles and using (8), proves (9). It uses the uncapped exponential in (5.5).

The right side controls fixed-test overlaps with **no occupation restriction on $\psi$**. For any fixed unit $g$ through degree $k$ in the common Fock space there is $C_k\ge1$ such that for every unit oscillator position $x$,

$$
                   \|\mathbf1_{\{|x|\le d\}}g\|\le C_k\sqrt d
                                       \qquad(d>0).                    \tag{10}
$$

In fact write $g$ in the first $k+1$ normalized single-oscillator Hermites times vectors of the other modes. Cauchy–Schwarz bounds its squared marginal density by the sum of the squared absolute values of these Hermites, a bounded function independent of the chosen direction. The argument works unchanged with arbitrary spectator multiplicity. For $|\langle g,\psi\rangle|\ge\beta>0$, take $d=\beta^2/(4C_k^2)$ in (10). The norm of $\psi$ on the complement must be at least $\beta/2$, so

$$
       \|x_y\psi\|^2\ge\frac{\beta^6}{64 C_k^4}
                        \qquad\text{for every }y.                      \tag{11}
$$

Consequently as $M\log(N+1)\to\infty$, $N\ge1$, every such unit vector must pay at least $\exp(c_{k,\beta}b_{N,L}^2)$ in the sum of the two clock costs for all large cutoffs. An arbitrary fixed nonzero test can be approximated in norm by finite degrees while preserving a strictly positive lower overlap.

### An angular improvement

When $M\to\infty$, the averaged position in (9) obeys the stronger estimate

$$
 \frac1p\int_{\mathcal O}\|x_y\psi\|^2\,d\sigma
        \ge\big(|\langle g,\psi\rangle|-o_k(1)\big)_+^2(1-o_k(1))      \tag{12}
$$

for any unit $g$ through degree $k$, even one varying with the resolution. One proof uses the positive matrix

$$
       T=p^{-1}\int_\mathcal O |u_y\rangle\langle u_y|\,d\sigma ,
                       \qquad \operatorname{tr}T=1,\quad
                             \|T\|\le1/(pM).
$$

Diagonalize by a real orthogonal matrix and write $X=\sum_i t_i x_i^2$ for the operator of the averaged form, in the resulting independent angular positions of the selected radial channel. Here $t_i$ are the eigenvalues. On degrees through $k$,

$$
 \|(X-I)\Pi_{\le k}\|\le
   2k\|T\|+
   \big(\sqrt{(k+1)(k+2)}+\sqrt{k(k-1)}\big)
                                        \Big(\sum_i t_i^2\Big)^{1/2}.
$$

Indeed the number term is $2\sum_i t_i a_i^\dagger a_i$. The pair creation term is symmetrized tensoring with $\sum_i t_i e_i\otimes e_i$, times the indicated number factor, and annihilation is the adjoint. Thus the bound is $O_k((pM)^{-1/2})$ for $p$ bounded below. The scalar law of $X$ in $g$ has norm mass $\|\mathbf1_{\{X<1-M^{-1/4}\}}g\|=O_k(M^{-1/4})$. Pairing against $\psi$ on the complementary set proves (12).

For the full sphere $T=I/M$. Another proof, applying to a fixed total degree component with arbitrary labels, uses

$$
  \left(\int\|x_y\psi\|^2d\sigma\right)^{1/2}
       \ge \|\Pi_m\psi\|-\sqrt{(m+2)/M}\,\|\Pi_{m+2}\psi\| .             \tag{13}
$$

Project the output onto degree $m+1$. Creation from degree $m$ has norm at least $\|\Pi_m\psi\|$ at every angle, and the angular mean square of annihilation from degree $m+2$ is at most $(m+2)\|\Pi_{m+2}\psi\|^2/M$ by the frame identity. This proves (13) by the triangle inequality. The argument uses only the two indicated sectors, since the position pairing against finite Hermites determines that output sector.

## 5. Spectral consequences and the distinction between the two costs

Let $\widetilde U$ be the closed extended form $U+RUR$ with domain $D(U)\cap R D(U)$, writing $D$ here for the form domain. It reduces the two parity spaces, on either of which it is twice the form restriction of $U$. All projections in the following statement are extended by zero off the corresponding domain closures. For every sequence $\ell_{N,L}\ge0$ with $\log(1+\ell_{N,L})=o(b_{N,L}^2)$,

$$
       \mathbf1_{[0,\ell_{N,L}]}(\widetilde U)\ \longrightarrow\ 0
                                \quad\text{strongly}                   \tag{14}
$$

as $b_{N,L}^2\to\infty$. The same holds separately on both parity spaces for the **restricted forms** of $U$. In fact a nonzero lower window mass on a fixed input gives a normalized projected vector of the same lower overlap in norm with that input. Equations (9)–(11) contradict its cost bound. The identical argument gives strong escape of the orthogonal projection onto the intersection of the two actual low spectral spaces of $U$ and $RUR$, since every unit vector in it has cost at most $2\ell_{N,L}$ for the sum.

For the original window $P=\mathbf1_{[0,\ell_{N,L}]}(U)$ itself there is the following necessary condition on any surviving sequence. If $\|P g\|\ge\beta>0$ for a fixed finite-degree unit $g$, take $\psi=P g/\|P g\|$. Then

$$
        U[(I-P)R\psi]\ \ge\
          2D w_0p\,\exp\!\left(
                 \frac{\beta^6 b_{N,L}^2}{256 c_*^2 C_k^4}\right)
                         -2\ell_{N,L} .                                \tag{15}
$$

This follows from $U[\psi]\le\ell_{N,L}$, $U[PR\psi]\le\ell_{N,L}$ and the spectral splitting, including if the left side is infinite. For $M\to\infty$ the exponent can be replaced by $(\beta^2-o_k(1)) b_{N,L}^2/(4c_*^2)$ by (12). In particular a reflection bound

$$
    U[Rf]\le C_{N,L}(\|f\|^2+U[f]),\qquad
         \log(1+C_{N,L})=o(b_{N,L}^2)
$$

on the form domain forces strong escape of the original windows. A bound only on the normalized projected tests above would suffice. An upper bound of this kind is an additional premise. Equation (15) is a lower bound on an unbounded cost and does not force a positive norm for the reflected leakage.

For a common direct integral of corners with decomposable forms, (14) and the corresponding statements with the reflection bound hold whenever the hypotheses hold almost surely with sample-dependent constants and the stated asymptotics. Indeed the projection norms are bounded by one and strong convergence follows by dominated convergence. At a single rectangle the identities are angular identities at a fixed corner. No invariance of the realized clock under an arbitrary change of corner is required.
