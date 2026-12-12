# One smooth symbol, one angular basis and two different clock windows

This note tests whether the incoming source algebra of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4) can by itself justify the convergence assumption in [the dual angular basis argument](angular_mixed.md). We use the **same single dual basis** from that argument. All calculations take place in one fixed incoming Gaussian representation. Even the two subsequences of this one basis need not give the same integrated limit.

**Result for a comparison.** At one fixed finite threshold, the limiting window has rank zero on the ordinary harmonic subsequence and infinite rank on the oblique subsequence. The clock uses (5.5) with a cumulative square of the form (4.16) made from a single smooth classical expression. Its formula contains no mode count, vacuum width or fitting parameter depending on resolution. All finite exponentials in the example are uniformly bounded. Each subsequence separately has a simultaneous scalar realization of all its capped clock limits. Section 6 also gives a discrepancy for bounded unitary deformations of the literal finite Schwartz class (C.19). Section 7 describes additional source control that would suffice for common limits.

The comparison changes the interior reconstruction. It does not satisfy the full nonlinear equations (A.44)–(A.45b). Its role is to distinguish a statement about the source algebra from a statement about those fields.

## 1. The angular data used here

Adopt the notation of [the dual basis construction](angular_mixed.md), §§1–3. At cutoff $k$ there are $k^2$ angular pairs per channel. Write $K=k/\sqrt{4\pi}$, $d\sigma=d\Omega/(4\pi)$, and let $D_k$ be orthogonal harmonic projection onto degrees below $k$ in $L^2(d\Omega)$. The angular projection on the momentum field is $P$ and that on the position field is $P^*$. Thus the coefficient vectors on the original oscillator labels are

$$
             \xi_y=P^*\delta_y\quad\text{for momentum},\qquad
             \zeta_y=P\delta_y\quad\text{for position}.
 \tag{1}
$$

At ordinary stages $k=k_j^{50}$ one has $P=D_k$ and both norms are $K$. At oblique stages $k=k_j$, one has

$$
 E=D_k,\qquad F=E-D_{\lfloor\sqrt k\rfloor},\qquad
 P=E+(I-E)\rho F .
$$

Here $\rho$ is a real polynomial multiplier bounded by $1/4$ in absolute value. On each of four fixed latitude bands $i$ it approximates $g_i(k^8 y_3)-1$ in $L^1(d\Omega)$ with error tending to zero. Each $g_i$ is positive and periodic of period one, with mean one and second moment $1+c$, $c>0$. We use $\mathbb E_i$ for its distribution over a period. The basis has the compressed moment bounds $\|E\rho E\|+\|E(\rho^2-c)E\|=o(1)$. All the kernels are finite harmonic sums.

For clarity these properties imply

$$
 \frac{\|\xi_y\|}{K}=1+\rho(y)+o(1),\qquad
 \frac{\|\zeta_y\|}{K}=\sqrt{1+c}+o(1)
 \tag{2}
$$

uniformly on the sphere at oblique stages. Indeed

$$
 \xi_y=E\delta_y+\rho(y)F\delta_y-F\rho E\delta_y,
 \qquad
 \|\zeta_y\|^2=K^2+\|\rho F\delta_y\|^2-\|E\rho F\delta_y\|^2 .
$$

Now $\|(E-F)\delta_y\|/K=O(k^{-1/2})$ and the compressed bounds give (2). Both lists have norms comparable to $K$. In particular the rank is $k^2$ and $\|P\|$ stays bounded. The projections on both fields converge in every smooth seminorm on smooth angular data, including along the two sequences used below. These classical facts are independent of the Gaussian calculation.

## 2. A fixed bounded comparison in the ordered square

Use the first polarization and its positive radial labels $1,2,3$. Let $Q_1(y)$ be the evaluated first position coefficient (radial label 1), and $P_2(y),P_3(y)$ the evaluated momenta at labels 2 and 3. Thus in (1) their finite versions are $q_1(\zeta_y)$ and $p_n(\xi_y)$ respectively. For $r=\rho_y^2>0$ define

$$
 U=Q_1(y),\qquad V=(P_2(y)-P_3(y))/r,\qquad
 D=\frac{V}{\sqrt{1+V^2+U^2}},\qquad Y=D^2 .
 \tag{3}
$$

Take fixed units for the two components in this formula, or absorb fixed positive scale factors into them. The formula is smooth. Its two input channels commute at every pair of angles, since the radial labels are disjoint. The joint Weyl rule for functions of them is ordinary multiplication in the mixed position and momentum representation. This follows by Fourier transformation of the momentum labels, or by the Weyl rule on a commuting linear subspace. It uses no commutation of a general nonlinear spectral calculus with Weyl quantization.

Fix $0<\epsilon<1$, $\Delta=1-\epsilon$. Choose a smooth real $g$ compactly supported in $(\epsilon,1)$ with $\int_\epsilon^1 g^2=1$ and put

$$
 s(v)=\int_\epsilon^v g(w)^2dw,\qquad
 \bar s=\int_\epsilon^1 s(v)dv,\qquad 0<\bar s<\Delta.
$$

Retain both initial endpoint positions $Q^{\rm end}_1,Q^{\rm end}_2$ from the radial cosine expansion of (A.45b), evaluated at the end where all positive cosine labels have the same coefficient. For the comparison use

$$
 z^1(v)=Q^{\rm end}_1+2D\int_\epsilon^v
             \frac{g(w)}{\sqrt{w(1+s(w)D^2)}}\,dw,\qquad
 z^2(v)=Q^{\rm end}_2.
$$

The two momentum coefficients in (3) are subtracted with the same angular smearing. Their commutators with the first endpoint cancel, since the nonzero cosine labels have equal coefficients there. The other commutations are immediate. The first field is a bounded perturbation of its self-adjoint endpoint at fixed resolution. The second velocity is zero. The positive square with the precise weight of (4.16) is

$$
 X(v)=\int_\epsilon^v \frac{g(w)^2 D^2}{1+s(w)D^2}\,dw
      =\log(1+s(v)Y).
 \tag{4}
$$

Thus $0\le X\le\log 2$ and every cap $R\ge\log 2$ gives the same clock as the uncapped form. All other radial labels may be retained as usual, with identity action in the focus. The same formula is applied to the evaluated inputs at all cutoffs. It is invariant under constant first-coordinate translation with second-coordinate scaling, and under shifts and parity of the second coordinate. The local density enters through the physical momentum combination in (3). There is no dependence on the chosen basis other than the evaluation of the two fields.

## 3. The angular means

The incoming Gaussian has angularly uniform positive widths as in §4.4 of v4. Let $\sigma_q^2$ be the single-label position variance at frequency 1, and let $\tau^2$ be the sum of the single-label momentum variances at frequencies 2 and 3. At fixed $r,y$, the variables in (3) have law

$$
 U=\sigma_q\|\zeta_y\| Z,\qquad
 V=\tau\|\xi_y\| Z'/r
$$

for independent standard real Gaussians $Z,Z'$. Write $\beta=\sigma_q/\tau$. For any limiting scaled norms $d=\|\xi_y\|/K>0$, $e=\|\zeta_y\|/K>0$, the limiting variable for $Y$ is

$$
     Y_{d,e}(r)=\frac{d^2 Z'^2}{d^2 Z'^2+(\beta e r)^2 Z^2},
 \qquad
     \mathbb E Y_{d,e}(r)=\frac{d}{d+\beta e r}.
 \tag{5}
$$

For the expectation, $|Z/Z'|$ has density $2/[\pi(1+t^2)]$ on $t>0$. Integrate its product with $1/[1+(\beta e r/d)^2 t^2]$ by partial fractions, taking the continuous value at equal scales. The finite mean of every continuous test of $Y$ differs by $o(1)$ from the same test of (5) using its actual scaled norms in place of $d,e$, uniformly on compact positive ranges of $d,e,r$. This follows by compactness and bounded convergence along each convergent parameter sequence after division by $K^2$.

For ordinary stages the limiting mean is

$$
      M_0(r)=\frac1{1+\beta r}.
$$

For oblique stages the mean in angular integrals in band $i$ is

$$
      M_i(r)=\mathbb E_i\frac{g_i}{g_i+C},\qquad
      C=\beta r\sqrt{1+c}.
 \tag{6}
$$

Indeed (2) permits replacement of the scaled norms by $g_i(k^8 y_3),\sqrt{1+c}$ in the angular integral, by uniform continuity on compact sets and the $L^1$ error. For each plateau value of $g_i$, its periodic indicator in $k^8 y_3$ converges weak-* to its period mean. One can first test intervals in the height coordinate by counting periods, and then approximate every $L^1$ test by step functions after integrating longitude. This also works with $r=r_h(y)$ a fixed positive continuous corner density, or a uniformly convergent sequence of such densities. It gives the cap means at every cap by applying the same argument to the continuous function $Y\mapsto\int_\epsilon^1 e^{\min(\log(1+s(v)Y),R)}dv$.

Two distinctions are useful. First, by concavity and the first moment of $g_i$,

$$
                M_i(r)\le\frac1{1+C}< M_0(r)
                     \quad (r>0).
 \tag{7}
$$

Second, even bands with the same first and second moments have different means. For the two signed laws in [the dual basis construction](angular_mixed.md), §2, write $d_n=t^n$, $-1\le n\le2$, and $p_n^\pm=p_n\pm\theta a_n$. Then

$$
 M_+(r)-M_-(r)
   =2\theta\,\frac{C\prod_{i=-1}^1(d_2-d_i)}
                    {\prod_{i=-1}^2(d_i+C)}>0 .
 \tag{8}
$$

To verify this, the $a_n$ sum to zero against $1,d_n,d_n^2$, with $a_2=1$. Thus their sum against any function is its third divided difference multiplied by $\prod_{i<2}(d_2-d_i)$. The third divided difference of $u/(u+C)=1-C/(u+C)$ is $C/\prod_{i=-1}^2(d_i+C)$.

## 4. Operator limits and a fixed threshold

The pointwise Gaussian calculations determine the actual integrated operators here. To see this, use the common mixed representation of all the independent modes in (3) with their product vacuum law. At two angles $y,z$ the cross correlations between the normalized Gaussian inputs are diagonal, with entries

$$
 \frac{\langle\xi_y,\xi_z\rangle}{\|\xi_y\|\|\xi_z\|},
 \qquad
 \frac{\langle\zeta_y,\zeta_z\rangle}{\|\zeta_y\|\|\zeta_z\|}.
$$

For any of the time-integrated capped factors the two-variable function is even in each input and bounded by $2\Delta$. Expanding the centered functions in normalized Hermite polynomials and applying Cauchy–Schwarz bounds the absolute covariance by $(2\Delta)^2$ times the sum of the squares of those two correlations. Indeed each contributing multi-index has even components and total degree at least two, and the Gaussian mixed moment of equal indices is the product of the respective powers of the correlations. For the first correlation, its squared integral in $d\Omega(y)d\Omega(z)$ is $O(k^{-2})$ by (2) and

$$
       \iint |\langle\xi_y,\xi_z\rangle|^2d\Omega(y)d\Omega(z)
                 =\operatorname{Tr}((PP^*)^2)\le k^2\|P\|^4 .
$$

The other correlation has the same bound. At each fixed regular corner the weights $r_h(y)/a(h)$ are bounded, so the variance of the integrated clock is $O_h(k^{-2})$.

The clocks at this corner are bounded multipliers on radiation. The variance bound and convergence of the means imply strong convergence to the respective scalar on the vacuum and then on bounded wavefunctions, which are dense in the product $L^2$ space. The uniform bound at this corner extends the conclusion to every radiation vector. Bounded resolvents then converge strongly on the full incoming space by dominated convergence over corners. The same proof applies to harmonic corner approximations converging almost surely in $C^1$ as in [the profile theorem](cap_profiles.md).

For the ordinary and oblique stages let $M(y,r)$ denote $M_0(r)$ or the appropriate $M_i(r)$ respectively. Using $r_0=A/(4\pi)$, $\int r_h d\sigma=r_0$ and $m(h)=\int\sqrt{r_h}\,d\sigma=a(h)/(4\pi)$, their uncapped costs are

$$
       T(h)=\frac{\Delta r_0+\bar s\int r_h(y) M(y,r_h(y))d\sigma(y)}{m(h)} .
 \tag{9}
$$

In particular the oblique cost is strictly lower at every regular corner by (7). The capped clock resolvents for $R\ge\log 2$ therefore fail even weak convergence along the combined subsequence, on the **single fixed incoming vacuum**.

At the ordinary stages Cauchy–Schwarz gives

$$
 \int\frac{r_h}{1+\beta r_h}\,d\sigma
       \ge\frac{m(h)^2}{1+\beta r_0}.
$$

Since $m(h)\le\sqrt{r_0}$ and $\bar s<\Delta$, the function $\Delta r_0/m+\bar s m/(1+\beta r_0)$ decreases on $(0,\sqrt{r_0}]$. The ordinary cost is minimized at $h=0$, where it equals

$$
     \ell_0=\sqrt{r_0}\left(\Delta+\frac{\bar s}{1+\beta r_0}\right).
$$

The oblique cost $\ell_1$ at $h=0$ is strictly smaller. Choose the single threshold

$$
                        \ell=(\ell_0+\ell_1)/2 .
 \tag{10}
$$

The limiting ordinary projection has rank zero. The limiting oblique projection has infinite rank, since the oblique cost is continuous near $h=0$ in the uniform topology and a neighborhood there has positive Gaussian probability. Its indicator can be tensored with arbitrary radiation vectors. This uses the positive nonconstant log-area widths and finite $H^4$ second moment in the profile theorem.

In fact the finite projections converge strongly to these respective projections. Neither limiting cost has atoms. Condition on all but one dipole coefficient and write $h=h_*+t y_3$ after choosing a polar axis. As a function of $t$ each expression (9) is real analytic. On each compact real interval the exponentials, normalization and finitely many rational denominators in (6) admit a common complex neighborhood of the interval with bounded analytic integrands. The integrals inherit analyticity. Also $m(h_*+t y_3)\to0$ as $|t|\to\infty$. For zero residual the dependence is proportional to $(\sinh(t/2)/(t/2))/\sqrt{\sinh(t)/t}$, and a bounded residual changes this by bounded positive factors. Thus (9) tends to infinity by its first term. A nonconstant analytic function has null level sets, and the conditional Gaussian has a density. Strong convergence of the spectral projections now follows by continuous approximation at the corresponding continuity threshold of the bounded resolvent. Strong convergence to zero makes no assertion of rank zero at each finite stage.

**Reproducible threshold check.** For one instance take $\epsilon=1/2$, $r_0=\beta=1$, four equal-area bands and a symmetric normalized pulse $g$ about the midpoint, so $\bar s=\Delta/2$. Use $t_1=17/16,\ t_2=18/17$, $1+c=(20001/20000)^2$ and $\theta=\tfrac12\min_n p_n/|a_n|$ for each multiplier with the masses of [the dual basis construction](angular_mixed.md), §2. The algebraic check below uses Python 3 rational arithmetic. It gives $\ell_1\simeq0.62499382473894<\ell\simeq0.62499691236947<\ell_0=0.625$. The result (10) does not depend on a numerical estimate of a projection.

~~~python
from fractions import Fraction as F
from math import prod

u = F(20001, 20000)
c = u*u - 1
means = []
for t in (F(17, 16), F(18, 17)):
    d = [t**n for n in (-1, 0, 1, 2)]
    a = [-t**3, t + t**2 + t**3, -(1 + t + t**2), F(1)]
    s = c / (t*(t+2)*(1-1/t)**2 + (t-1)**2 + (t*t-1)**2)
    p = [t*(t+2)*s, 1-(t*(t+2)+2)*s, s, s]
    theta = min(pi/abs(ai) for pi, ai in zip(p, a))/2
    for sign in (1, -1):
        q = [pi + sign*theta*ai for pi, ai in zip(p, a)]
        assert min(q) > 0
        assert [sum(qi*xi**n for qi, xi in zip(q, d))
                for n in (0, 1, 2)] == [1, 1, 1+c]
        means.append(sum(qi*xi/(xi+u) for qi, xi in zip(q, d)))
    gap = 2*theta*u*prod(d[-1]-x for x in d[:-1])/prod(x+u for x in d)
    assert means[-2] - means[-1] == gap > 0
assert max(means) < 1/(1+u) < F(1, 2)
ordinary = F(5, 8)
oblique = F(1, 2) + sum(means)/16
print(float(oblique), float((ordinary+oblique)/2), float(ordinary))
~~~

## 5. Each subsequence admits one cumulative family at every cap

For a fixed band and density let $Y_*$ have the corresponding limiting law in (5), including the period average over $d$ in the oblique case. Take an independent uniform $V_*$ on $[\epsilon,1]$. Let $q$ be the increasing quantile on $[0,1]$ of $\log(1+s(V_*)Y_*)$. It realizes every time-integrated bounded spectral mean by the usual quantile identity. The quantile depends measurably on the band and density, by testing its distribution function at rational numbers.

This scalar trajectory has $q(0)=0$, $q(1)=\log2$ and is Lipschitz at each fixed band and density. Indeed $s=1$ on a terminal interval of positive length. For fixed $d,e,r$ put $c_*=\beta e r/d$. A change of variables in the half-Cauchy density used in (5) gives the density of $Y_*$ before any finite mixing as

$$
 \frac{c_*}{\pi\sqrt{u(1-u)}(1-u+c_*^2 u)},\qquad 0<u<1 .
$$

It has a positive lower bound on that interval. Mixing finitely many such laws and changing variables $u\mapsto\log(1+u)$ preserves a positive lower density bound. The event $s=1$ therefore gives the required bound on $(0,\log2)$ for the whole distribution. The mass between any two quantile values is at least this lower bound times their distance and at most the difference of the probability levels, yielding the Lipschitz estimate.

Consequently the scalar family $X_*(v)=q((v-\epsilon)/\Delta)$ is a cumulative square. Use first velocity $2\sqrt{\partial_v X_*(v)/v}$ on its differentiation set and zero elsewhere, and second velocity zero. The two subsequences thus have all their capped clocks identified separately with ordinary bounded scalar families in the same incoming space. They have different integrated profiles, so no common physical family can identify both limits.

## 6. A discrepancy for the finite Schwartz unitaries themselves

The preceding calculation used the mixed multiplication rule for bounded functions of commuting variables. There is also a distinction directly within (C.19a)–(C.19d), with no invocation of clock spectral projections. Fix $r=r_*>0$ in (3) as a numerical parameter for this separate radiation source. Use the same finite complete harmonic list on both substages of block $j$, through degrees below $k_j^{50}$ for radial frequencies $1,2,3$ in the first polarization. It contains all inputs to (3) in the two experiments. Take these as the finite canonical pairs of (C.19). Write $q_{na},p_{na}$ for these original coefficients, with $a$ a real harmonic of degree $\ell_a$.

For a fixed $s_0>1$ and a fixed small $\eta>0$, put

$$
 \begin{aligned}
 B(q,p)&=\sum_{n=1}^3\sum_a (1+\ell_a(\ell_a+1))^{-s_0}
                      (q_{na}^2+p_{na}^2),\\
 f_{P,\eta}(q,p)&=e^{-\eta B(q,p)}\int Y_P(y;r_*)\,d\sigma(y) .
 \end{aligned}
 \tag{11}
$$

Here $Y_P$ is (3) at the indicated stage. The factor $B$ is the restriction of one fixed negative Sobolev quadratic form to the common finite list. Every finite symbol (11) is real Schwartz, since the quadratic form is positive definite and the smooth rational factor and its derivatives have polynomial growth. On smooth classical data both sequences approach the same functional, by smooth angular convergence and convergence of the Sobolev sum.

In the mixed representation take as positions $x$ the $q_1,p_2,p_3$ coefficients and as conjugate momenta $\pi$ the $p_1,-q_2,-q_3$ coefficients. Then $f_{P,\eta}$ factors as $a(x)e^{-\eta\sum w_j\pi_j^2}$ where $0\le a\le1$ and $w_j$ are the positive weights in (11). Its finite Weyl operator $B_{P,\eta}$ is a self-adjoint contraction. Indeed the kernel is $a((x+x')/2)$ times the normalized convolution Gaussian with variances $2\eta\hbar^2 w_j$ in the differences. Its absolute row and column integrals are bounded by one, so the Schur estimate applies.

In the positive Gaussian Wigner law (C.16a), the expected value of $B(q,p)$ is bounded by a constant $C_*$ independent of $j$, since $\sum_{\ell\ge0}(2\ell+1)(1+\ell(\ell+1))^{-s_0}<\infty$ and only three radial channels are used. The exact finite Weyl expectation therefore gives

$$
 \left|\langle B_{P,\eta}\rangle-\int\mathbb E Y_P(y;r_*)\,d\sigma\right|
           \le \eta C_* .
$$

The latter angular means have a strictly positive limiting gap by (7). Choose $\eta$ once so that $2\eta C_*$ is less than half this gap. For the unitaries $U_{P,\eta}(\lambda)$ of (C.19d), the contraction bound and $\left|\sin x-x\right|\le |x|^3/6$ give

$$
 \left|\frac{\hbar}{\lambda}\operatorname{Im}\langle U_{P,\eta}(\lambda)\rangle
                     -\langle B_{P,\eta}\rangle\right|
       \le \frac{(\lambda/\hbar)^2}{6}\qquad(\lambda\ne0).
$$

A single sufficiently small positive $\lambda$ preserves a positive separation between the two sequences. This calculation uses the given finite source rule with the two different approximations of the evaluated fields. It supplies no equality constraint on their limits from the canonical commutation relations alone.

**Including the true corner weight in the finite Schwartz test.** One may instead use the bounded symbol

$$
     \frac1A\int r_{h_j}(y)Y_P(y;r_{h_j}(y))\,d\Omega(y)
        =\frac{a(h_j)T_{P,j}-\Delta A}{A\bar s}
$$

in place of the angular average in (11), where $T_{P,j}$ denotes the uncapped comparison clock before damping. This equality follows from (4) in the mixed multiplication representation. Use full harmonic truncations $h_j$ on a common finite list in the two substages. For instance take independent centered real log-area modes with variances $(1+\ell(\ell+1))^{-7}$, which have finite total $H^4$ second moment. Include the log-area coordinates and their conjugate momenta in $B$ with $s_0=10$. The expected damping quadratic form is still bounded uniformly, since even the contribution of inverse variances is bounded by a constant times $\sum_\ell(2\ell+1)(1+\ell(\ell+1))^{-3}$.

At fixed resolution the derivatives involving $r_{h_j}$ or its inverse grow at most exponentially in the finite log-area coordinates, by the normalized exponential formula on a compact sphere. All other growth in the rational expression and its derivatives is at most polynomial in the radiation variables at fixed corner, with at most exponential coefficients. The damping therefore gives a real Schwartz function in every finite list of canonical variables. The undamped symbol is in $[0,1]$ by the area normalization and depends only on the mixed positions, now including $h_j$. Thus the same kernel and Wigner estimates apply. Its two undamped limiting vacuum means differ strictly by (7), integrated over the corner law with weight $r_h/A$. The limits follow by bounded convergence since the weighted average is at most one for each corner. Choosing the damping and source strength sufficiently small once again gives separated unitary tests in (C.19). The Weyl rule is applied to the complete damped symbol here. No operator product formula for the added damping is assumed.

## 7. An additional algebraic hypothesis that would suffice

Here is a positive test in the same representation. For a fixed cap, normalize the time and angle integral by $1/A$ in place of $1/a(h)$, so the resulting operator $C_P$ has norm at most $\Delta e^R$. Suppose the following at that cap.

* At any tolerance $\delta>0$ there is one finite sum of words $L_\delta$ in Weyl operators of (4.14) with fixed smearings of finite Gaussian variance, and fixed bounded corner coefficients. For each mode projection $P$, truncate the smearings in those words by the same maps as in the fields to get $L_{\delta,P}$. Assume these truncated smearings converge to the fixed ones in the one-particle norm. This holds for the fixed finite radial labels here since the projections and their adjoints are uniformly bounded and converge strongly on angular $L^2$.
* The errors obey $\limsup_P\|(C_P-L_{\delta,P})\psi\|\le\delta\|\psi\|$ along the two subsequences combined, for the finite incoming strings $\psi$ and their span.

Then $C_P$ has a common strong limit. Indeed each fixed finite word converges strongly by continuity of the Weyl representation in the one-particle norm and uniform boundedness of the factors. For any fixed test, the triangle inequality bounds the limiting Cauchy error by $2\delta\|\psi\|$. Let $\delta\downarrow0$ and extend by density. A sufficient version is a single absolutely norm-summable envelope for an integral or series of these fixed words with the correct truncated realizations. In the fiberwise setting of [the dual basis argument](angular_mixed.md) with full corners, the physical capped resolvents then have a common limit as well. For instance $C_P$ commutes with the corner multipliers. Restrict first to $a(h)\ge 1/n$, where the factor $A/a(h)$ is uniformly bounded, then exhaust the corner space using contractivity.

These requirements are stronger than the finite-source formulas. The preceding example satisfies the finite canonical algebra exactly and has a unique smooth classical limit, but it fails the common integrated limit at every cap above $\log 2$. It cannot meet the uniform source approximation of this section. Establishing such control, or a different intrinsic definition of the high-frequency products, remains a question for the original gravitational construction.


A separate sufficient test for commuting Gaussian variables is continuity on their distribution space. For a centered white angular channel $Z$ with variance $\sigma^2$ per harmonic and $s_0>1$, write $w_a=(1+\ell_a(\ell_a+1))^{-s_0}$. Then

$$
 \mathbb E\|(P-I)Z\|_{H^{-s_0}}^2
      =\sigma^2\sum_a w_a\|(P^*-I)Y_a\|_2^2
        \longrightarrow0
$$

by summability of the weights, boundedness of the projections and strong convergence of the adjoints. The same argument applies with $P,P^*$ interchanged. Thus any single bounded functional of finitely many such commuting fields, continuous in these negative Sobolev norms at almost every Gaussian sample, gives a common strong multiplication limit by convergence in probability and density. The point-evaluated nonlinear expression in (3) cannot have such a continuous extension for its integrated observable, since its limiting means disagree. Smooth classical data alone do not test this topology at a typical sample.
