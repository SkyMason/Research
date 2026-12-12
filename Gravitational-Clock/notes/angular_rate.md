# A quantitative angular limit with unrestricted corner mixing

This supplements [the angular average analysis](angular_average.md) for (4.16), (5.5) and (C.12)–(C.14) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). It proves that fixed-cap resolvents can lose all radiation dependence in weak operator limits even when the capped factors mix corners with the active radiation arbitrarily. It gives a growing-cap estimate as well. No convergence of forms on a core, uniform angular bound on the corner density or individual pointwise limit is required.

The substantive assumption is **exact separation from the inactive radiative modes at each finite cutoff**, including for bounded functions of the chosen focusing realization. The statement after (4.14) concerns ordering where products are defined. It does not prove this domain and limit prescription for the full theory.

## 1. Setting and result

Use $d\mu=d\Omega/(4\pi)$ and cutoff degree $L\ge3$. On the one-particle space $L^2(S^2,d\Omega;\mathcal R)$ let the active space at $y$ be the span of the normalized evaluation vector

$$
 u_y=\frac{\sqrt{4\pi}}{L+1}(Y_{\ell m}(y))_{\ell\le L}
$$

tensored with any retained subspace of the channel space $\mathcal R$ of radial and polarization labels. All omitted modes are inactive. The harmonics are orthonormal for $d\Omega$. In particular an $\mathcal R$-valued spherical polynomial of degree at most $L$ vanishing at $y$ is orthogonal to the active space there.

Write $\mathcal F$ for the symmetric Fock space, $\mathcal H_c$ for the corner space and $\mathcal H=\mathcal H_c\otimes\mathcal F$. An operator on the corners alone is always extended by identity on radiation. Take a contraction

$$
 V:\mathcal H_c\longrightarrow L^2(S^2,d\mu;\mathcal E)
$$

with an auxiliary Hilbert space $\mathcal E$, also extended by radiation identity. On the output of $V$ let $C$ be a measurable family $C_y$ of positive operators of norm at most $B=B_L\ge1$. At $y$ it acts only on $\mathcal E$ and the active Fock factor, with identity on the inactive Fock factor. All spaces can be taken separable. Suppose $M$ acts on the corners alone with $m I\le M\le m_+ I$ for fixed $0<m\le m_+<\infty$. Put

$$
 S=V^* C V,\qquad R=(M+S)^{-1},\qquad
 \eta_L=\frac{B(\log L)^2}{L}.
$$

For any bounded $U$ and test vectors $b,g$ with at most $n$ particles, define the linear functional

$$
 d_U(f)=\langle g,U a^\dagger(f)b\rangle-\langle a(f)g,U b\rangle .
                                                                    \tag{1}
$$

The inner product is linear in its second variable. This tests a commutation relation without requiring the bounded operator to map into the domain of a creation operator. Always

$$
 |d_U(f)|\le 2\sqrt{n+1}\,\|g\|\|b\|\|U\|\|f\|_2 .
$$

**Theorem 1.** Suppose $\eta_L\to0$. For all sufficiently large $L$ and every $\mathcal R$-valued spherical polynomial $f$ of angular degree at most $L/2$,

$$
 |d_R(f)|\le C_0\sqrt{n+1}\,\|g\|\|b\|\|f\|_\infty\,
                \eta_L^{1/3}.                                      \tag{2}
$$

The constant depends only on $m,m_+$ and absolute geometric constants. It is independent of channel count, the corner action and the particle content created by $C_y$. In particular if $B=O(L^{1-\epsilon_0})$ with fixed $\epsilon_0>0$, the rate on fixed tests is $O(L^{-\epsilon_0/3}(\log L)^{2/3})$.

Every weak operator cluster point of $R$ is a corner operator tensored with radiation identity. Indeed (1) vanishes in the limit for all one-particle vectors by density. Matrix elements in occupation strings then obey the creation and annihilation recurrence. Explicitly if the input string has $k_i>0$ in mode $i$, its matrix element against the output string with $l_i$ equals $\sqrt{l_i/k_i}$ times the matrix element with both occupations lowered by one, or zero if $l_i=0$. Self-adjointness covers an empty input string. Only equal strings remain and every diagonal equals the vacuum block, including arbitrary corner arguments. The same recurrence gives the rate of (2), up to a fixed constant, for differences from the vacuum block on any fixed finite list of finite occupation strings in spherical harmonics.

### Clock application

For regular positive corner density $\rho_y^2$ normalized by $\int\rho_y^2 d\Omega=A>0$, set $a_c=\int\rho_y\,d\Omega$, $B_c=A/a_c$, $\Delta=1-\epsilon$ and

$$
 (V\psi)(y)=\sqrt{4\pi/A}\,\rho_y\psi,\qquad
 C_y=\int_\epsilon^1\big(e^{\min(X_{L;y}(v),\Xi_*)}-I\big)\,dv .
$$

The normalization makes $V$ an isometry. The upper bound for $C_y$ can be taken as $B=\max(1,\Delta(e^{\Xi_*}-1))$. Let $T$ be the capped clock. Its form is $B_c^{1/2}(\Delta I+S)B_c^{1/2}$ and for $a>0$

$$
 (T+a)^{-1}=B_c^{-1/2}(\Delta I+a B_c^{-1}+S)^{-1} B_c^{-1/2}.
                                                                    \tag{3}
$$

This follows by changing variables to $B_c^{1/2}\psi$ in the form equation. The map is onto since $B_c\ge\sqrt{A/(4\pi)}$. Thus $M=\Delta I+a B_c^{-1}$ has uniform positive bounds and the exterior factors are bounded corner operators. No commutation of $X$ with the corners was used.

Under the stated active-space premise, every weak operator limit of (3) acts by identity on radiation when

$$
 e^{\Xi_*}(\log L)^2=o(L).                                          \tag{4}
$$

This includes each fixed cap and unmodified finite harmonic and cosine mode spaces with arbitrary radial cutoff **if** their bounded focusing factors satisfy the premise. If the fixed-cap limits are identified with the physical capped clock resolvents, the subsequent cap limit of (C.14) and all finite spectral windows belong to the same von Neumann algebra of corner operators. A nonzero incoming window then has infinite rank by radiation multiplicity. This inference does not prove survival or the required identification. The argument does not bound the norm of a changing spectral projection from its weak resolvent limit.

## 2. Patches and angular polynomials

We give the proof of (2). Constants denoted by $C_0,C_1,\ldots$ may be enlarged by fixed factors. Normalize $b,g$ to norm one and $\|f\|_\infty\le1$. We shall approximate inverse operators on the interval $[m,U]$, where

$$
 t=\sqrt B,\qquad U=m_++B+t,\qquad
 d=\left\lceil20\sqrt{U/m}\,\log L\right\rceil .
$$

Use angular polynomials of degree at most $D=\lfloor L/(4d)\rfloor$. Put $p=\lceil40\log L\rceil$, $q=\lfloor D/(2p)\rfloor$ and $\tau=4\pi/q$. Under the rate hypothesis $q\to\infty$ and

$$
 \tau\asymp \sqrt B\,(\log L)^2/L,\qquad t\tau\asymp\eta_L.
$$

Choose patch diameter scale $r=(\tau/B)^{1/3}$. Thus $\tau/r\to0$, $t r=(t\tau)^{1/3}$ and $\sqrt{\tau/r}=(t\tau)^{1/3}$.

Partition the sphere into $J=O(r^{-2})$ cells $E_j$ of diameter at most $C_0 r$ and areas comparable to $r^2$. Use, for instance, the radial projections to the sphere of square subdivisions of the six faces of a centered cube with side length two. Each map and its inverse on a face have bounded first derivatives in the corresponding surface metrics. The open $\tau$-neighborhoods $O_j$ of the cells have bounded overlap. The union of the $\tau$-neighborhoods of their boundaries has probability $O(\tau/r)$, by summing the strip areas along the grid lines.

Smooth these indicators with the nonnegative zonal polynomial kernel proportional to

$$
 \left(1+2\sum_{\nu=1}^{q}\cos(\nu\vartheta)\right)^{2p},
$$

normalized to integrate to one in $d\mu$. Its degree is at most $D$, and its mass at distance $\vartheta\ge\tau$ is at most $\delta=L^{-50}$ for large $L$. Indeed the absolute value in parentheses is at least $q$ for $\vartheta\le1/(3q)$, and at most $\pi/\vartheta$ elsewhere by the finite sine quotient. The tail fraction is at most $C_0 q^2(\pi/(q\tau))^{2p}$. Denote the smoothed indicators by $\chi_j$. Then $0\le\chi_j\le1$, $\sum_j\chi_j=1$ and $\chi_j\le\delta$ off $O_j$. At points in a cell farther than $\tau$ from its boundary, its own smoothed indicator is at least $1-\delta$.

Use the unnormalized vectors $w_j=f\chi_j^{2d}$. We have

$$
 \begin{aligned}
 \|f-\textstyle\sum_j w_j\|_2&\le C_0(\sqrt{\tau/r}+d\delta),\\
 \max_j\|w_j\|_2&\le C_0 r,\qquad
 \sum_j |w_j\rangle\langle w_j|\le C_0 r^2 I .
 \end{aligned}                                                      \tag{5}
$$

For the first estimate use the boundary area and the bound $1-(1-\delta)^{2d}\le2d\delta$. For the last use Cauchy–Schwarz with the weight $\chi_j$, $\int\chi_j\,d\mu=\mu(E_j)$, then sum using $\sum\chi_j=1$. In particular

$$
 \sum_j\|a(w_j)b\|^2\le C_0 r^2 n                                  \tag{6}
$$

by second quantization of the last bound. The estimate holds with $g$ in place of $b$.

## 3. Removing the active action in one patch

For each patch write

$$
 W_j=V^*1_{O_j}V,\quad D_j=V^*1_{O_j} C V,\quad
 A_j=M+S-D_j+tW_j,\qquad R_j=A_j^{-1}.
$$

Here $W_j$ acts on corners alone and $0\le D_j\le BW_j$. We have $mI\le A_j\le UI$, $\sum W_j\le C_0 I$ and $\sum D_j\le C_0 S$. The auxiliary term $tW_j$ will be used to control both sides of the comparison.

**Lemma 2.** For $U_j=R_j$ or $U_j=R_j W_j R_j$, the commutation test (1) satisfies

$$
 |d_{U_j}(w_j)|\le C_1\sqrt{n+1}\,L^{-30}.                          \tag{7}
$$

This estimate is homogeneous in $b,g$ and also holds with other finite-particle test vectors after including their norms and particle bound.

**Proof.** Set $\ell(x)=(U+m-2x)/(U-m)$. With $T_i$ the Chebyshev polynomial of the first kind, use the degree-$d$ polynomial

$$
 P_d(x)=\frac{1-T_{d+1}(\ell(x))/T_{d+1}(\ell(0))}{x}.
$$

The numerator vanishes at zero. Since $\operatorname{arcosh}((U+m)/(U-m))\ge2\sqrt{m/U}$, its difference from $1/x$ on $[m,U]$ has norm at most $2L^{-40}/m$. Replace both copies of $R_j$ where present by $P_d(A_j)$, at cost $O(L^{-40})$ in operator norm.

The important estimate is on a polynomial perturbation. Set

$$
 A_j(z)=A_j+z V^* 1_{O_j^c}\chi_j C V .
$$

Let $F(z)$ be $P_d(A_j(z))$ or $P_d(A_j(z))W_jP_d(A_j(z))$ as appropriate. It has degree at most $2d$. Write $F_i=[z^i]F(z)$ for its coefficients. The following identity is exact,

$$
 \sum_{i=0}^{2d}(-1)^i d_{F_i}\big(f\chi_j^{2d-i}\big)=0 .           \tag{8}
$$

To see this first suppose $V$ is given by a uniformly bounded pointwise family $V_y$ of corner maps. Expand the products of the polynomials into words using corner factors and factors $V^*1_{O_j^c}(1+z\chi_j)C V$. In a word with $k$ such factors, hold the $k$ angles $y_1,\ldots,y_k$ fixed. The alternating sum of the contributions in (8) is the commutation test on that word with one-particle vector

$$
 f(x)\chi_j(x)^{2d-k}\prod_{i=1}^k\big(\chi_j(x)-\chi_j(y_i)\big).
$$

It has degree at most $L/2+2dD\le L$ and vanishes at every angle in the word. It is therefore an exact spectator. Every factor commutes with its creation operator on its natural domain, because the factor acts by the identity on that spectator. In particular the commutation test vanishes even when the active factors create states of unbounded particle number. Integration uses ordinary Fubini on bounded integrands in the pairings.

For general $V$ take projections $Q_l$ to increasing finite spans of bounded scalar spherical harmonics on the angular variable in its output, with dense union. Then $V_l=Q_l V$ and $V_l^*=V^*Q_l$ converge strongly to $V,V^*$. Each $V_l$ has a uniformly bounded pointwise representation for fixed $l$, and all are contractions. Every word with the fixed bounded masks converges strongly as $l\to\infty$, so (8) passes to the limit.

To control the coefficients in (8) without estimating individual monomials, observe

$$
 \|A_j(z)-A_j\|\le B\delta |z|,\qquad
 \|\ell(A_j(z))-\ell(A_j)\|\le 2\delta |z|.
$$

On $|z|\le s_0=(8(d+1)^2\delta)^{-1}$ the first is less than $m/2$ for large $L$. The second is at most $1/(4(d+1)^2)$. If $H$ is a self-adjoint contraction and $\|E\|\le1/(4k^2)$ then $\|T_i(H+E)\|\le2$ for $0\le i\le k$. Indeed the Chebyshev recursion gives for $i\ge1$

$$
 T_i(H+E)-T_i(H)
   = U_{i-1}(H)E
      +2\sum_{\nu=1}^{i-1} U_{i-1-\nu}(H) E T_\nu(H+E),
$$

where $U_j$ here denotes the Chebyshev polynomial of the second kind. Its norm on $H$ is at most $j+1$. The right side has norm at most $2i^2\|E\|$ by induction. Hence on this disk $\|A_j(z)^{-1}\|\le2/m$ and the displayed formula for $P_d$ gives $\|F(z)\|\le C_1$. Cauchy's estimate now yields

$$
 \sum_{i=1}^{2d}\|F_i\|\le C_1/(s_0-1)\le C_2 (d+1)^2\delta .
$$

Use (8), $\|f\chi_j^{2d-i}\|_2\le\sqrt{4\pi}$ and the approximation error at zero. This proves (7). $\square$

## 4. Balancing the patch errors

For any unit vector $b$, let $z_j=(R_j-R)b$. Then

$$
 A_j z_j=(D_j-tW_j)R b .
$$

Put $u_j=\|W_j^{1/2}z_j\|$ and
$h_j=\|D_j^{1/2}R b\|+\|W_j^{1/2}R b\|$. Since $\sqrt B=t$,

$$
 m\|z_j\|^2+t u_j^2
 \le |\langle z_j,(D_j-tW_j)R b\rangle|
 \le t u_j h_j .
$$

The sum of $h_j^2$ is bounded by a constant since $\sum D_j\le C_0 S$, $RSR\le R$, $\sum W_j\le C_0 I$ and $\|R\|\le1/m$. In particular $u_j\le h_j$ and

$$
 \sum_j\|W_j^{1/2} R_j b\|^2\le C_1,\qquad
 \sum_j\|(R_j-R)b\|^2\le C_1 t .                                    \tag{9}
$$

These bounds do not require a particle restriction on $b$.

For the creation inputs we need the stronger estimate

$$
 \sum_j\|W_j^{1/2} R_j a^\dagger(w_j)b\|^2
               \le C_2(n+1) r^2 .                                  \tag{10}
$$

Write $H_j=R_jW_j R_j$. Apply (7) first with output test $a^\dagger(w_j)b$ and input $b$. Then use $a(w_j)a^\dagger(w_j)=\|w_j\|^2+a^\dagger(w_j)a(w_j)$. Apply (7) again with output $b$ and input $a(w_j)b$ and take the conjugate. This gives

$$
 \begin{aligned}
 \langle a^\dagger(w_j)b,H_j a^\dagger(w_j)b\rangle
   &=\|w_j\|^2\langle b,H_j b\rangle
     +\langle a(w_j)b,H_j a(w_j)b\rangle\\
   &\quad+O\big((n+1)r L^{-30}\big).
 \end{aligned}
$$

The first terms sum to at most $C_1 r^2$ by (9) and (5). The next terms sum to at most $C_2 n r^2$ by (6). There are $O(r^{-2})$ errors, and $r\gtrsim L^{-1/2}$ since eventually $B\le L$. This proves (10).

Finally expand $d_R(f)$ into the error from the first line of (5), the sum of the tests for $R_j$ on $w_j$ and the sum for $R-R_j$. The first two contributions are bounded by

$$
 C_1\sqrt{n+1}\,(\sqrt{\tau/r}+d\delta+r^{-2}L^{-30}).
$$

For the difference on creation inputs use

$$
 R-R_j=R(tW_j-D_j)R_j .
$$

The part with $D_j$ has total absolute value at most

$$
 \left(\sum_j\|D_j^{1/2}R g\|^2\right)^{1/2}
 \left(B\sum_j\|W_j^{1/2}R_j a^\dagger(w_j)b\|^2\right)^{1/2}
 \le C_2\sqrt{n+1}\,t r .
$$

Here $D_j\le BW_j$ is used only on the second side. For $tW_j$, both sides use $W_j$ and the same bound follows with the factor $t$ outside. For the annihilation inputs use (6), (9) and Cauchy–Schwarz,

$$
 \sum_j|\langle a(w_j)g,(R-R_j)b\rangle|\le C_2\sqrt{n t}\,r .
$$

Combining the bounds with $\sqrt{\tau/r}=t r\asymp \eta_L^{1/3}$ proves (2). $\square$

## 5. What the estimate tests

The positive lower bound $m$ in the normalized inverse matters. The split in (3) supplies it without using a lower bound on $\rho_y$ independent of the corner. The positive term $tW_j$ in §3 is a comparison device, with no change to the original integrand. It acts on corners alone, so its insertion preserves the exact spectator identity (8). Deleting the patch without this term would lose the $t u_j^2$ bound used in (9).

The conclusion is about commutation in fixed matrix elements. For example, a sequence of rank-one projections onto orthogonal unit vectors tends weakly to zero with norm one at every cutoff. Similarly one cannot infer a rank for a limiting spectral window without identifying the limiting resolvents and showing that a nonzero window survives. In the special case of corner multipliers with uniform density bounds the sector norm estimates of [the angular average analysis](angular_average.md) are stronger and allow a larger cap range. No optimality claim is made for (4) under arbitrary mixing.
