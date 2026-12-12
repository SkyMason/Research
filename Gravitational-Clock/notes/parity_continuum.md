# A necessary loss of first-velocity amplitudes in the continuum

A single angular harmonic and odd radial cosines suffice to test (4.16) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). The calculation uses the **interior midpoint** $v_*=(1+\epsilon)/2$ and the bare Weyl matrices of both polarizations. The half-interval test below applies even when no angular point values are assumed. It rules out an ordinary first-velocity vector on a stated input, if the specified weak amplitudes are retained. It also tests a pointwise limit of the focusing resolvents without assuming a common operator core. The hypotheses and the endpoint of the test in time matter.

## 1. One input and one angular harmonic

Put $D=(1-\epsilon)/2$, $s_A=A/(4G_N\hbar)$ and $\mathcal H=L^2(C,\mu;\mathcal R)$ as in [the spectator theorem](spectators.md), with centered radiation vacuum and real harmonics orthonormal for $d\Omega$. Use a unit vector $f$ of finite occupation support in radiation, with arbitrary corner coefficients in $L^2$. Assume it has definite parity under reversal of all odd radial cosines of both polarizations. For example $f$ can be the vacuum times any normalized corner mask. Write $g_{ni}$ for the vector obtained by adding one quantum in an unused first-polarization site of odd radial index $n$ and angular index $i$. These vectors form an orthonormal family. For all sufficiently large rectangles including that site the time-integrated *bare* mixed matrix equals

$$
   \int_\epsilon^{v_*}\langle g_{ni},\widehat D_{y,t} f\rangle\,dt
                   = -\frac{Y_i(y)}{\sqrt{D s_A n}} .                \tag{PC1}
$$

Here $\widehat D$ is the first velocity. This follows from [the exact midpoint identity (4)](midpoint_parity.md) since the two vectors have opposite global odd parity. Only the corresponding creation term contributes, with coefficient $-\sqrt{2/D}\,\Delta q_{1,n}Y_i(y)$ and $\Delta q_{1,n}^2=(2s_A n)^{-1}$. The identity holds at each fixed regular corner, scaled by the squared norm of the corner fiber of $f$. With general masks one can first integrate in time at that fixed corner and then integrate the result, which is absolutely integrable in the corner. No separate bound on the even part at unbounded corner density is required. Equivalently one can start on bands where the density and its reciprocal are bounded.

Suppose a continuum first column exists on $f$ with squared cost

$$
      E_{\mathcal O}[f]=\frac14\int_{\mathcal O}\int_\epsilon^{v_*}
                            t\|\widehat D_{y,t} f\|^2\,dt\,d\Omega<\infty
                                                                    \tag{PC2}
$$

for some angular set $\mathcal O$ of positive area. The outputs can also be given as one element of this weighted Hilbert space. The time integral $A_y f$ then satisfies

$$
          \int_{\mathcal O}\|A_y f\|^2\,d\Omega\le
                          c_*^2 E_{\mathcal O}[f],\qquad
               c_*=2\sqrt{\log(v_*/\epsilon)} .                     \tag{PC3}
$$

For any $\phi\in L^2(\mathcal O)$ define
$A_\phi f=\int_{\mathcal O}\overline{\phi(y)} A_y f\,d\Omega$.
Fix one index $i$ with
$\beta=\int_\mathcal O\overline\phi Y_i\,d\Omega\ne0$.
The monopole and any nonnegative nonzero test suffice. If (PC1) holds after this one angular integration for all sufficiently large odd $n$, Bessel's inequality gives

$$
 \begin{split}
 c_*^2\|\phi\|_2^2 E_{\mathcal O}[f]
  &\ \ge\ \|A_\phi f\|^2\\
  &\ \ge\ \frac{|\beta|^2}{D s_A}
                        \sum_{\substack{n\ {\rm odd}\\n>n_0}}\frac1n
       =\infty .
 \end{split}                                                        \tag{PC4}
$$

This contradiction also follows if the only object assumed to exist is the single Hilbert vector $A_\phi f$ with those pairings. One need not assume that the bras have finite cost. In particular convergence of all the indicated finite Hermite matrix entries cannot be convergence to an ordinary operator acting on this ket.

The discrepancy is quantitative. Put $b_n=-\beta/\sqrt{D s_A n}$ and $e_n=\langle g_{ni},A_\phi f\rangle-b_n$. For any finite-cost realization,

$$
 \left|\left(\sum_{n\le N}|e_n|^2\right)^{1/2}
       -\left(\sum_{n\le N}|b_n|^2\right)^{1/2}\right|
        \le c_*\|\phi\|_2 E_{\mathcal O}[f]^{1/2},                    \tag{PC5}
$$

summing only the indicated indices. Thus the squared discrepancy divided by $\log N$ tends to $|\beta|^2/(2D s_A)$. Even relative accuracy bounded away from complete loss on a subset of divergent harmonic sum is impossible, in the sense that for any $\delta>0$ the indices with $|e_n|\le(1-\delta)|b_n|$ have finite harmonic sum.

There is a second version with just **one** fresh odd radial index and every angular mode. If (PC1) holds at an angle, Bessel on the time integral there gives

$$
           \|A_y f\|^2\ge
                    \frac{(L+1)^2}{4\pi D s_A n}                    \tag{PC6}
$$

for every $L$ by the addition theorem. Here take the entire radial channel unused. No angular set of positive area can meet both (PC2) and the indicated mixed identities. The same proof works pointwise at fixed corner. For either test, parity of $f$ can be dropped if $f$ and $Rf$ both have columns, their linear combinations do too, and the reflection identity holds on a nonzero definite-parity component. The assumption of finite occupation support can be weakened whenever (PC1) and orthogonality on the fresh sites are known directly.

## 2. Testing a resolvent on one late cut

Here is one way to force the input in the preceding argument. Fix $y$ and $v\ge v_*$. Suppose $X_y(v)$ is a positive self-adjoint focus on a closed subspace of $\mathcal H$ with

$$
        B=(1+X_y(v))^{-1}P_{\overline{D(X_y(v))}}
              =\mathop{\rm w\!-\!lim}_j (1+X_{y,j}(v))^{-1}P_j .      \tag{PC7}
$$

The right side uses the ordinary cofinal radial and angular rectangles with zero extension off the indicated subspaces. Assume each approximant commutes with the corner phases and with the matrix units on finite lists of exact angular spectators, eventually for each list. For example, the active finite pairs can act fiberwise in the corner and tensor with identity on every complementary oscillator, including in their domain choice.

Then $B$ commutes with the same fixed bounded tests. For a given channel the finite harmonic sums vanishing at $y$ are dense in the one-particle space. Subtract the value at $y$ times the normalized reproducing kernel of norm $\sqrt{4\pi}/(L+1)$ to see this. Thus the exact spectator modes can be chosen to form a complete orthonormal basis. Their matrix units generate $B(\mathcal R)$, and the corner phases generate all bounded corner multipliers, by [§2 of the spectator theorem](spectators.md). Hence $B=M_b\otimes I_\mathcal R$ with $0\le b\le1$. Only bounded weak convergence at this one cut has been used. The same conclusion holds with the operator test of that theorem in place of (PC7) on an ordinary dense domain.

If $B\ne0$, choose a positive-measure corner set $C_0$ where $b\ge d>0$, and the classical density and reciprocal are bounded. Such bands exhaust the regular incoming corners. The unit vector

$$
               f=\mu(C_0)^{-1/2}1_{C_0}\otimes\Omega
$$

belongs to the operator domain of $X_y(v)$ since it is in the range of $B$. Its focus expectation is at most $d^{-1}-1$. If (4.16) dominates the integrated first square through $v_*$ on this input, its time integral has finite norm. If (PC1) also holds there, even just for one odd radial channel and all its angular sites, (PC6) contradicts that bound.

Consequently **the only possible limit (PC7) under these first-column tests is the zero resolvent**. A densely defined positive self-adjoint focus on the whole incoming space has injective resolvent and is excluded. With the extended convention this conclusion at almost every late angle and time forces the incoming domain of (5.5) to be zero. Indeed a nonzero input remains nonzero after the strictly positive weight $\rho_y a^{-1/2}$ wherever defined, and no such input has finite exponential cost at those points. For this last statement infinity on the excluded part is the increasing limit of exponential caps, as in (C.14) applied to the limiting form. A rule that *discards* the excluded part before capping would have to be analyzed separately.

In a fully fiberwise implementation (PC1) need only be asserted on the vacuum at almost every tested corner with finite focus. This avoids selecting mask-dependent exceptional sets. In the Hilbert-space version one must require the mixed identity for the actual selected masks at the tested angles. An assertion almost everywhere for every fixed mask with exceptional sets depending on the mask need not cover that choice. One alternative is a common family of mixed identities on a countable collection of bands known to hit a positive-measure region of bounded focus.

## 3. A limit taken only on open time intervals

The mixed identity uses integration over the first half, including a trace at $\epsilon$ and another at $v_*$. The equality at each finite resolution does not by itself show that one can pass to those traces. A precise necessary loss can be stated without presuming any pointwise convergence at an endpoint.

Use the angular test of §1 with masks supported on a fixed regular band, so the finite mixed amplitudes can be integrated in any order by (A.47). Let $d_{j,n}(t)$ be the corresponding finite mixed first velocities. Suppose for each fixed fresh $n$ these distributions converge on smooth tests compactly supported in $(\epsilon,v_*)$ to $d_n(t)=\langle g_{ni},\widehat D_{\phi,t} f\rangle$ from a finite column. Choose $0\le\chi_a\le1$ smooth and compactly supported there, equal to one at distance at least $a$ from the two ends. Then the finite equalities and interior convergence imply

$$
     \lim_{a\downarrow0}\lim_j\int_\epsilon^{v_*}
                    (1-\chi_a(t))\,d_{j,n}(t)\,dt
                =b_n-\int_\epsilon^{v_*}d_n(t)\,dt=-e_n .             \tag{PC8}
$$

In particular defects in these endpoint neighborhoods must obey the full lower estimate (PC5). Uniform integrability there even **separately for each fixed $n$** excludes that conclusion. For example, if $e_n\ne0$, Cauchy–Schwarz gives

$$
     \liminf_{a\downarrow0} a\liminf_j
           \int_{\{1-\chi_a\ne0\}}|d_{j,n}(t)|^2\,dt
                              \ \ge\ |e_n|^2/2 .                    \tag{PC9}
$$

The two edge intervals have total length at most $2a$. Convergence of distributions on an open interval larger than the half interval still need not identify a trace at its interior cut when there is no local integrability bound uniform in the resolution. Opposite concentrations immediately on the two sides can cancel.

A finite-dimensional-coefficient example makes this last issue explicit. Take the odd contribution $B_{N,L}(y)/2$ from the midpoint identity multiplied by a smooth, nonnegative unit-integral pulse of width tending to zero just after $\epsilon$. It recovers exactly the odd step matrices and vanishes against every fixed test supported strictly inside $(\epsilon,1)$ for all sufficiently large resolutions. Subtracting a pulse of the same size just after $v_*$ from one just before it gives the other trace example on each fixed finite radiation pairing. These are linear comparison columns, not solutions of (A.44). They show why the mixed step identity is a condition on the realized operator. They do not show that the actual nonlinear amplitudes concentrate in this way.

The argument establishes no uniform integrability for the nonlinear vacuum amplitudes and asserts no convergence of spectral measurements on states outside $K_A$. It tests a literal realization of the first velocity and its time integral. It does not convert bare entries into coefficients of a spectral exponential by formal power series.

## 4. A test by finite displacements with no source derivative

There is a version of (PC4) requiring only one scalar per resolution of the **test**, with no hypothesis on the domains of any displaced input. Use $f$ as in §1 and retain the angular test with $\beta\ne0$. Take real $u$ of finite support on fresh odd radial indices on this same harmonic. Let

$$
            W(u)=\exp\!\left(\sum_n u_n(a_{ni}^*-a_{ni})\right),
                \qquad k(u)=(W(u)-W(-u))f .
$$

Here the index $i$ is fixed and the creation and annihilation operators are those of the first polarization. Each operation is an ordinary finite real position displacement. The ket $k(u)$ has the parity opposite to $f$. On these sites $f$ is vacuum, giving

$$
     \|k(u)\|^2=2(1-e^{-2\|u\|^2}),\qquad
     \langle k(u),g_{ni}\rangle=2e^{-\|u\|^2/2}u_n .
$$

At finite cutoff including the supports, the exact mixed integral therefore gives

$$
     \langle k(u), A_\phi f\rangle_{\rm bare}
       =-\frac{2\beta e^{-\|u\|^2/2}}{\sqrt{D s_A}}
                              \sum_n\frac{u_n}{\sqrt n}.              \tag{PC10}
$$

This follows by reflection directly in the mixed Wigner integral. For a fixed finite displacement this is a Gaussian times a polynomial and an oscillatory phase, up to a finite constant and a shift of center. The mixed integral at a fixed corner is still absolutely convergent by (A.47). Work with regular bands as in §3 for corner integration. Contributions from any previously occupied site are zero after taking the odd combination on the fresh sites.

Let $H_m$ be the sum of $1/n$ over the first $m$ fresh odd indices above a fixed finite prefix. Use $u_n=n^{-1/2}/H_m$ on these sites, zero otherwise. Then $\|u\|^2=1/H_m\to0$, whereas the last sum in (PC10) is identically one. An ordinary $A_\phi f$ has matrix elements on this sequence tending to zero. Thus even agreement with (PC10) within any fixed absolute error strictly less than $2|\beta|/\sqrt{D s_A}$ eventually, or along an infinite subsequence, precludes that vector. For a real nonzero $\beta$ the real parts alone suffice. The kets converge in the original incoming space and the displacement strengths vanish in its one-particle norm. The angular degree stays fixed. The growing sum reflects the failure of point evaluation on the radial one-particle space. We have made no assertion about smallness in a classical smooth topology.

## 5. A trace formulation independent of the order of the mode limits

Instead of convergence from the finite Weyl integrals one can check the following two weak traces on the single input of §1. Let $F_n(t)$ denote the angularly smeared first **position** amplitude on the bra $g_{ni}$. Require an absolutely continuous representative on $[\epsilon,v_*]$ with derivative the mixed first velocity of that column. It suffices that $F_n$ be locally integrable on the open interval with that distributional derivative there and that the two specified traces be the endpoint limits of its continuous representative. Indeed the derivative is in $L^2$ by (PC2) since $\epsilon>0$, and subtracting its primitive leaves a constant distribution. The two trace requirements are

$$
         F_n(\epsilon)=\frac{\beta}{\sqrt{D s_A n}},\qquad
         F_n(v_*)=0.                                                   \tag{PC11}
$$

The first is exactly the mixed matrix of the first canonical position at the end of the diagonal, retaining only the indicated site. The second is a branch-exchange symmetry at the meeting point, since the two radiation tests have opposite parity. These conditions imply (PC1) after angular smearing and hence the same contradiction. In particular if the first trace is kept but the second fails, the second trace must reproduce the first up to an $\ell^2$ error over the odd frequencies. A similar statement holds in the opposite direction.

There is a classical way to locate this specific branch exchange. In the subtriangle used in [the reflection calculation](midpoint_parity.md), put

$$
        r'=r/v_*,\quad l'=(l-D)/v_*,\quad
        \epsilon'=\epsilon/v_*,\qquad \rho'_S=v_*\rho_S .
$$

Then $1-r-l=v_*(1-r'-l')$ and the diagonal has length $1-\epsilon'=D/v_*$. These are the coordinates of the same two-branch equation (A.44), now on the smaller triangle. The diagonal data there are

$$
       Q'(r')=Q(v_*r'),\qquad P'(r')=v_* P(v_*r').
$$

Indeed the density and $\epsilon$ enter the momentum as $\epsilon^2\rho_S^2$, unchanged by the substitution, and each derivative gains $v_*$. Thus $\int P'\,\delta Q'\,dr'=\int_0^D P\,\delta Q\,dr$ at fixed corner. The exchange $r'\leftrightarrow l'$ has fixed vertex $(0,0)$ and reverses the full diagonal, exactly the signs of the cosine modes. If quantization of this meeting value respects that exchange on the tested mixed traces, it gives the second condition in (PC11). This is a check on an **auxiliary** characteristic problem. Gluing actual spacetime regions or transporting a boundary frame does not by itself provide that quantum identification. A general smooth half-diagonal need not obey the same end conditions as every finite cosine polynomial.
