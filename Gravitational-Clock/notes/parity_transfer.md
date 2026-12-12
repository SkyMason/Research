# Angular control of the exact midpoint reflection

This note turns the half-time identity of [midpoint_parity.md (3)–(7)](midpoint_parity.md) into tests on **all** low-energy vectors at fixed positive couplings. We use actual first-velocity energy through the middle cut $v_*=(1+\epsilon)/2$ of [v4 (4.16)](https://arxiv.org/pdf/2611.34924v4). No upper bound on a total occupation moment is assumed. The essential estimate controls occupation after contraction against a fixed low-degree spectator tensor. It works for the ordinary spherical cutoff and for a family of nearby dual cutoffs.

Two consequences are distinct. For ordinary harmonics, survival forces escape of the local first odd endpoint excitation up to all spectral levels $o(M\log(N+1))$. For a suitable dual angular cutoff, a bounded displacement on the extra oscillators rules out survival directly. Both statements require the midpoint identity on the indicated measured domains. Changing the angular basis or assuming invariance of the physical limit under such a change is a separate issue.

## 1. Angular spaces and the cap estimate

Use real spherical harmonics through degree $K-1=L$, $M=K^2$, normalized area $d\sigma=d\Omega/(4\pi)$ and normalized evaluation vector

$$
          u_y=(\sqrt{4\pi/M}\,Y_{\ell m}(y))_{\ell<K},
$$

where $Y_{\ell m}$ are orthonormal for $d\Omega$. Write $D_k$ for projection through degree $k-1$. The raw active angular space $W_y$ is either $\mathbb C u_y$ or the following three-dimensional space. In the latter case take $K$ a multiple of $16$, put $q=K/8$ and $F=D_K-D_q$. On $\operatorname{ran}F$ take a real orthogonal skew map $J$. Let $H$ send that space into $(\operatorname{ran}D_K)^\perp$ with norms bounded above and below uniformly, so

$$
       c\|v\|\le\|H v\|\le C\|v\|,\qquad
       W_y=\operatorname{span}\{u_y,\, JFu_y,\, HFu_y\}.               \tag{1}
$$

The three generators are orthogonal since $J$ is skew, with norms comparable to one. No derivative bounds on $H$ are needed. Use complexifications of real maps. Write $P_y$ for projection onto $W_y$, tensored with the retained channel projection when acting on the full one-particle space.

**Angular lemma.** Uniformly in either setting, for $K$ large,

$$
     \left\|\int P_y\,d\sigma\right\|\le C/M,\qquad
     \|P_yP_z\|\le1-c\min\{1,K^2\operatorname{dist}(y,z)^2\},\qquad
     \left\|\int P_y^{\otimes p}d\sigma\right\|\le \frac C{M p}
                                  \quad(p=1,2,\ldots).                  \tag{2}
$$

The first estimate follows by integrating the three rank-one upper bounds from (1), using $\int |u_y\rangle\langle u_y|\,d\sigma=D_K/M$. For the second, put $\theta=\operatorname{dist}(y,z)$ and $d=\min(1,K\theta)$. The normalized kernels for $u_y$ and $D_q u_y$ obey the claimed gap $c d^2$ in absolute value by [angular_domain.md (7)](angular_domain.md), since $q/K=1/8$. Recall the proof. The degree-$j$ Legendre kernel $P_j(\cos\theta)$ has nonnegative Fourier coefficients summing to one, supported in $[-j,j]$ and with second moment $j(j+1)/2$. For $j\theta\le1$ this gives $1-P_j(\cos\theta)\ge j(j+1)\theta^2/6$ and $P_j(\cos\theta)\ge\cos 1$. Retain a fixed fraction of degrees up to $K/4$ when $\theta\le4/K$. For $\theta>4/K$ the normalized kernel has modulus at most $\pi/(K\theta)$ by the Christoffel–Darboux formula and Legendre integral. The analogous estimates use $q$ in place of $K$.

For the normalized vectors $Fu_y/\|Fu_y\|$ the same gap holds. On $\theta\le4/K$ retain the degrees from $K/8$ through $K/4$. Outside that region subtract the low kernel, giving an upper bound $(\pi/4+1/64)/(1-1/64)<1$ in modulus. We also have $\|u_y-u_z\|\le C d$ by the same Fourier second moments and the unit norm bound. The normalized kernels of $D_q u_y$ are real and at least $1/2$ for $K\theta\le1$.

For $v=a u_y+b JFu_y+c' HFu_y$ and the analogous $v'$ at $z$ with coefficients $a',b',c''$, let $D=\|v-v'\|$. In the low projection,

$$
          \|aD_q u_y-a'D_q u_z\|\le D .
$$

The kernel gap gives $(|a|+|a'|)d\le C D$ by the two-vector Gram matrix. It also gives $|a-a'|\le C D$ by the kernel lower bound for $K\theta\le1$ and the preceding estimate otherwise. Thus $\|a F u_y-a' F u_z\|\le C D$. Subtract this term in the middle band of the difference and apply $J^{-1}$ there. We obtain $\|b Fu_y-b' Fu_z\|\le C D$, hence $|b|d\le C D$. In the high band the uniform lower bound on $H$ gives $|c'|d\le C D$ in the same way. Therefore $D\ge c d\|v\|$ for all $v'\in W_z$. Taking the distance to that space and squaring proves the second estimate of (2).

For $p\ge2$ use the analysis map into the angular $L^2$ space with values in the tensor power, sending $f$ to $P_y^{\otimes p} f$. The kernel of its product with its adjoint has norm at most $\|P_yP_z\|^p$. The integral of the square of this overlap in $z$ is $O(1/M)$ by the first estimate and angular rank at most three, using the angular Hilbert–Schmidt norm **before** tensoring with the channels. For $\theta\le1/K$ integrate $e^{-cpK^2\theta^2}$ against the area measure. For $\theta>1/K$ use the square-integral bound times $(1-c)^{p-2}$. The Schur test proves the last estimate of (2).

## 2. Spectator slices and their occupation bound

Let $\mathcal N$ be total number, $N_y=d\Gamma(P_y)$ and $J_y=\mathcal N-N_y$, counting raw active and spectator occupations. Here $J_y$ is a count, unrelated to the angular map $J$ of (1). For every fixed integer $k\ge0$,

$$
                 \int N_y\mathbf1_{\{J_y\le k\}}d\sigma
                            \ \le\ \frac{C(k+1)}M I .                   \tag{3}
$$

This is a form inequality on the whole Fock space. In total degree $n\le4(k+1)$ use the first estimate in (2). For $n>4(k+1)$ sample $p=\lfloor n/(2(k+1))\rfloor$ slots without replacement. On $J_y\le k$ the ratio $\binom{N_y}{p}/\binom np$ is at least $1-pk/n\ge1/2$ by the union bound. Its average as an operator is bounded by $C/(Mp)$ by (2) on those slots and identity on the others. Multiply by $2n$ and sum the orthogonal degree blocks. This proves (3).

For each $y$ split the full Fock space as the raw active and spectator factors. Fix a global unit vector $\eta$ in total degrees through $k$ and set

$$
      \eta_y=\Gamma(I-P_y)\eta,\qquad
      f_y=(I\otimes\langle\eta_y|)f,\qquad c_f=\langle\eta,f\rangle .
$$

We identify $\eta_y$ with its spectator vector, of norm at most one, and $f_y$ is now a vector on the raw active space. Let $\mathcal N_a$ denote number there and $\Omega_y$ its vacuum. Then

$$
 \boxed{\displaystyle
    \int\|(\mathcal N_a+1)^{1/2}(f_y-c_f\Omega_y)\|^2\,d\sigma
                              \le\frac{C(k+1)}{M}\|f\|^2 .}            \tag{4}
$$

The squared error in the vacuum coefficient is at most $\|f\|^2\|(I-\Gamma(I-P_y))\eta\|^2$, whose integral is at most $Ck\|f\|^2/M$ by (2). On positive active count, use $\mathcal N_a+1\le2\mathcal N_a$ and contract the spectator rank-one test bounded by $\mathbf1_{\{J_y\le k\}}$, then apply (3). This proves (4) even if $\eta,f$ depend on the cutoff. In particular for any unit one-particle direction $v_y$ in the raw active space the quadrature $x_y=a^*(v_y)+a(v_y)$ satisfies

$$
     \int\|x_y f_y-c_f v_y\|^2\,d\sigma
                       \le \frac{C(k+1)}M\|f\|^2                         \tag{5}
$$

by the ordinary ladder bounds. No total-number restriction on $f$ has been used.

## 3. The measured midpoint hypothesis

Let $E_y$ be the nonnegative first-column cost through $v_*$ from [midpoint_parity.md (6)](midpoint_parity.md), acting on the identified raw active space, and $A_y$ the integral of that first velocity. Use spectator identity for this column. Thus for finite integrated cost

$$
            \mathcal E[f]=\int(E_y\otimes I)[f]\,d\sigma
$$

we have $\int E_y[f_y]d\sigma\le\mathcal E[f]$ and $\|A_y f_y\|\le c_* E_y[f_y]^{1/2}$, where $c_*=2\sqrt{\log(v_*/\epsilon)}$. The spectator contraction inequality follows by evaluating a Hilbert-valued column in a spectator orthonormal basis with first direction proportional to $\eta_y$. Equivalently it follows by the form of $E_y^{1/2}$ on that tensor product. Assume measurable actions.

The radial odd parity $R_y$ flips all odd radial pairs in the raw active space of both polarizations. It fixes the raw vacuum. Let $B_y=b_y x_y$ be the reflection difference with $R_y v_y=-v_y$ and

$$
             b_y\ge b_0>0,\qquad b_0^2\ge c M\log(N+1)
                                  \quad(N\ge1).                         \tag{6}
$$

For ordinary harmonics this is exactly (4)–(5) of the midpoint note. The allowed additional active angular directions in (1) are useful for dual bases, where the position coefficient in that formula is the corresponding real angular vector. We require the measured identity

$$
      b_y\langle R_y g_y,x_y f_y\rangle
          =\langle R_y g_y,A_y f_y\rangle-\langle A_y g_y,R_y f_y\rangle .
                                                                         \tag{7}
$$

Here $g_y$ is the indicated auxiliary test in §§4–5 below. Each use of (7) requires validity on that pair of first-column domains. The left side is an ordinary pairing by (4)–(5). We do not assume a finite cost on $R_y f_y$ or $R_y g_y$.

One sufficient interpretation is graph approximation of both inputs by finite Hermites with the stated midpoint matrices. As observed in [angular_thermal.md §3](angular_thermal.md), the approximants need no further graph control for $x_y$. First hold the approximating $g_y$ fixed and move $x_y$ onto its reflected finite vector. Pass to the limit on the $f_y$ side, then return $x_y$ to the actual $f_y$ by (4). Now pass to the limit in $g_y$. This also works with finite Hermites in the evaluated pairs tensored with arbitrary complementary vectors when the joint parity and the quadrature have the indicated factorization.

Alternatively a common **global** approximation of $f$ in the norm of $1+\mathcal E$ by finite Hermite vectors, with the asserted first-column matrices on their slices, gives even $D(x_y)$ convergence of its slices along a subsequence for almost every $y$. Indeed (4) gives $L^2$ convergence of the sliced inputs in the number half-norm, and the first-column contractions converge in angular $L^2$ by the graph bound. Extract almost everywhere convergence of both. In §5 the second input will be a bounded displacement of the first. Another sufficient route there is to check (7) directly with the displacement on the approximating inputs and pass using its graph commutation. These domain requirements are additional to the finite Hermite matrix calculation. The latter alone cannot determine an arbitrary closed realization.

## 4. Ordinary harmonics force local escape on a moving one-particle test

Let $X_y(v)$ be a nonnegative self-adjoint local focus with $X_y(v)\ge E_y$ in form order for $v\ge v_*$. Here and below the same argument works for extended forms with projections extended by zero off the domain closure. Take

$$
                g_y=\mathbf1_{[0,r]}(X_y(v))v_y,\qquad r\ge0
$$

in (7). Then $\|g_y\|\le1$ and $E_y[g_y]\le r\|g_y\|^2$. For

$$
            p(v,r)=\int\langle v_y,\mathbf1_{[0,r]}(X_y(v))v_y\rangle
                                                          \,d\sigma
$$

we obtain

$$
    |c_f|\,p(v,r)\le
       C\sqrt{\frac{k+1}{M}}\,\|f\|
       +\frac{c_*}{b_0}\big(\sqrt{\mathcal E[f]}+\sqrt r\,\|f\|\big).
                                                                         \tag{8}
$$

Indeed $R_y v_y=-v_y$ gives the leading pairing $-c_f\|g_y\|^2$ after dividing (7) by $b_y$. The error from the left side is bounded by (5), and both terms on the right by Cauchy–Schwarz using $\|f_y\|\le\|f\|$. Integration proves (8). In fact **every term on the right can be multiplied by $\sqrt{p(v,r)}$**, since each estimate uses a factor $\|g_y\|$ or the bound on $E_y[g_y]^{1/2}$. Thus whenever $c_f\ne0$,

$$
       p(v,r)\le\frac{C}{|c_f|^2}
                \left(\frac{k+1}{M}\|f\|^2+
                           \frac{\mathcal E[f]+r\|f\|^2}{b_0^2}\right).
                                                                         \tag{9}
$$

Suppose a bounded sequence of global states has bounded integrated first cost and a nonzero weak limit. Choose a fixed $\eta$ with finite total degree and overlap bounded away from zero. Equation (9) implies $p(v,r_M)\to0$ for every $r_M=o(M\log(N+1))$, uniformly over $v\ge v_*$ where the measured assumptions hold. The statement includes arbitrary growing radial cutoff, and fixed positive $N$. The moving vector is the single normalized odd first-polarization endpoint combination of the midpoint note. The classical density does not occur in its coefficients.

For the unmodified clock at a fixed regular corner, the first cost is controlled by the full **uncapped** integral since $e^s\ge s$ for $s\ge0$, $X_y(v)\ge E_y$ for $v\ge v_*$ and the geometric weight is bounded below. Thus (9) is a necessary condition on low uncapped states under (7). For example, if $p(v,r_M)$ stays bounded below for such levels at a fixed admissible $v$ or in a positive-length average over $v\ge v_*$, every fixed finite window escapes strongly. Indeed a nonzero limiting window probability supplies states $f$ by applying the projections to one fixed vector. Their norms and costs are bounded, and testing against that same vector gives positive overlap. Approximate the test by a fixed finite-degree $\eta$. This contradicts (9). There is no use here of operator monotonicity of the exponential.

## 5. An extra commuting displacement

Suppose instead there are measurable unitaries $U_y$ on the raw active space preserving the first cost, such that (7) holds with $g_y=U_y f_y$ and

$$
                \int |\langle R_y U_y\Omega_y,v_y\rangle|\,d\sigma
                                    \ge\delta_M>0 .                     \tag{10}
$$

Then $f$ in the domain of $\mathcal E$ satisfies

$$
 \boxed{\displaystyle
        \delta_M |c_f|^2
          \le C\sqrt{\frac{k+1}{M}}\|f\|^2
                     + \frac{2c_*}{b_0}\|f\|\sqrt{\mathcal E[f]} .}       \tag{11}
$$

Indeed divide (7) by $b_y$ and take absolute values pointwise. The leading term in the left pairing is $|c_f|^2\langle R_y U_y\Omega_y,v_y\rangle$. The error is bounded in angular $L^1$ using (4)–(5), since the two summands obtained by varying the first and second slots separately are bounded by

$$
       \|f\|\|x_y f_y-c_f v_y\|+
                          |c_f|\|f_y-c_f\Omega_y\|
$$

at each $y$. Both velocity terms on the right are bounded by $c_*\|f\|\sqrt{\mathcal E[f]}/b_0$ after integration. Taking the supremum over $\eta$ in degrees through $k$ makes $|c_f|$ in (11) exactly $\|\Pi_{\le k}f\|$. The bound is uniform because (4) allowed all those tests, assuming (7) for the indicated spectator slices.

A useful improvement holds even if the displacement signal is available only in the averaged sense of (10). Put $d=\sqrt{(k+1)/M}\,\|f\|$. The angular $L^2$ norm of $\|f_y\|$ is bounded by $|c_f|+C d$ by (4). Before integration in the preceding proof, retain $\|f_y\|$ in place of $\|f\|$ on both the left error and the right velocity terms. Cauchy–Schwarz now gives

$$
       \delta_M |c_f|^2
         \le C(|c_f|+d)(d+\sqrt{\mathcal E[f]}/b_0).
$$

If $|c_f|\ge d$, divide by $|c_f|$ when nonzero. In the other case use $\delta_M\le1$. Maximizing over the spectator tests and squaring yields

$$
        \delta_M^2\|\Pi_{\le k} f\|^2\le C
                 \left(\frac{k+1}{M}\|f\|^2+
                                       \frac{\mathcal E[f]}{b_0^2}\right).
                                                                         \tag{12}
$$

For a uniform pointwise signal [angular_thermal.md (T9)–(T12)](angular_thermal.md) gives a direct local estimate and the improved dependence on the uncapped clock threshold.

For a dual angular pair take real vectors $\alpha_y,\beta_y\in W_y$ with $\langle\alpha_y,\beta_y\rangle=1$, norms uniformly bounded and component of $\alpha_y$ perpendicular to $\beta_y$ bounded below in norm. Suppose the physical positions use $\alpha_y$ and momenta $\beta_y$ in every retained channel. Then $v_y$ uses the unit vector $\alpha_y/\|\alpha_y\|$ times the odd radial direction, and (6) has the additional factor $\|\alpha_y\|^2$. Let $h_y$ be the normalized orthogonal projection of $v_y$ onto the complement of the span of the physical momentum directions $\beta_y$ in all channels. The Weyl displacement

$$
                     U_y=W(i h_y)
$$

shifts only momenta and commutes with every physical position and momentum Weyl operator, by the real orthogonality to the momentum directions. Its one-particle coefficient on the raw vacuum is $i e^{-1/2} h_y$. Hence the integrand in (10) is $e^{-1/2}|\langle h_y,v_y\rangle|$, bounded below uniformly. Commutation with the **realized column** follows, for example, if that column acts on the physical canonical pairs with identity on their symplectic complement. This is a hypothesis on the domains as well as the matrix expressions.

Whenever $\delta_M\sqrt M\to\infty$, (11) forces every sequence with bounded norm and bounded first cost to tend weakly to zero. For fixed regular geometric weights as in §4, all finite uncapped clock windows therefore escape strongly. The same argument applies to any positive observable dominating a fixed positive multiple of the first cost. It does not apply just from a spectral cap on the local exponential, since a cap need not control the full first cost. The particular dual angular construction and the interpretation of that comparison are separate from the ordinary harmonic test (9).
