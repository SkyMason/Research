# A fixed-cap concentration test using partial clocks

This note concerns the active radiation modes in [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (4.16) and (5.4)–(5.6). The question is whether agreement of angularly averaged operators can force concentration of a **single angular generator** before averaging. Full clocks alone do not do this. We give a positive result for partial clocks and identify the additional product information required in a GNS representation.

Here is one application. Use the widths of the paper as reference. Assume the finite operator prescription is independent of widths and obeys the density squeeze. Test mixed widths only by convergence of the ordinary integrated capped clocks. At the countably many eventually constant choices, impose stronger tests on time subintervals, still averaged over the whole sphere. Under the locality and identification hypotheses below, a single finite-energy terminal vector on a positive-measure set of angles at the reference widths forces an infinite-rank incoming window. No pointwise terminal mode limit, uniform endpoint continuity or scalar upper bound on the terminal focus is required. The additional convergence hypotheses have not been proved for the nonlinear prescription of v4.

## 1. A bounded operator on one angular generator

Use the reference widths, two binary spaces $\mathcal W_t=\{1,t\}^{\mathbb N_0}$ and paths $(N_j,k_j)$ of [the binary consistency test](widths.md), §1. Thus $k=L+1$ and the two multipliers $t_1,t_2>1$ have irrational log ratio. The three angular paths are $k_j,t_1 k_j,t_2 k_j$. At every time $v\in[\epsilon,1]$ impose the finite positive self-adjoint, angle, active mode and corner assumptions of [the profile theorem](cap_profiles.md), §1. Write

$$
 d\sigma=\frac{d\Omega}{4\pi},\qquad \Delta=1-\epsilon,\qquad
 r_0=\frac{A}{4\pi},\qquad
 r_h(y)=r_0\frac{e^{h(y)}}{\int e^h d\sigma},\qquad
 x_h(y)=\log(r_h(y)/r_0).
$$

Use the centered log-area Gaussian $\mu$ there, with positive widths in every nonconstant harmonic and finite $H^4$ second moment. We allow the same corner approximations $h_j\to h$ almost surely in $C^1$. The finite active operators $X_{N,k}(x,v)$ use a common prescription independent of the choice of radiation widths. Require the squeeze identity (1) in the binary test at each time for the relevant paths, or its consequence for the means and variances below.

Fix an integer $R>0$ and put

$$
 \begin{aligned}
  g_R(u)&=e^{\min(u,R+1)}-e^{\min(u,R)},\\
  A_{j,k}(x)&=\int_\epsilon^1 g_R(X_{N_j,k}(x,v))\,dv,\\
  H_{j,k}^{w}(x)&=\langle A_{j,k}(x)\rangle_{N_j,w},\qquad
  V_{j,k}^{w}(x)=\|(A_{j,k}(x)-H_{j,k}^{w}(x))\Omega_{N_j,w}\|^2 .
 \end{aligned}
 \tag{C1}
$$

Here $\Omega_{N_j,w}$ is the active product vacuum with widths scaled by $w_n$ on both polarizations of frequency $n$. All integrals of bounded operators can be taken weakly. The compression to the active system is **before** angular averaging.

**Proposition 1.** Suppose the following conditions hold at this one $R$.

1. For the reference $\mathbf1$ the means in (C1) have a common weak-* limit $H_R$ in $L^\infty(dx)$ along all three paths. The variances tend to zero in local $L^1(dx)$ there.
2. On the path $k_j$ the variances tend to zero in local $L^1(dx)$ at each eventually constant choice in either binary space.
3. In each binary space the means along $k_j$ converge weak-* on a nonmeagre set of choices. By [the profile theorem](cap_profiles.md), Theorem 1, it suffices that on this set both capped clock resolvents at $R,R+1$ converge weakly at one positive parameter.

Then $H_R$ is constant almost everywhere.

**Proof.** For each finite change $w'$ of a width sequence $w$, the active vacuum overlap is a fixed positive number $a$ for all large $j$. The matrix element of $A_{j,k_j}$ between the two vacua gives

$$
 a|H_{j,k_j}^{w}-H_{j,k_j}^{w'}|\le
          \sqrt{V_{j,k_j}^{w}}+\sqrt{V_{j,k_j}^{w'}} .
$$

Therefore all eventual-one choices have weak-* limit $H_R$, and all eventual-$t$ choices have weak-* limit $H_R(\cdot+2\log t)$ by the squeeze. These classes are both dense. If the limits differ, their integrals over some bounded rational interval differ. Each finite integral depends on only finitely many width entries. For either limiting value $z$ the union over $j\ge n$ of the sets where the integral is within $1/n$ of $z$ is open and dense. Intersect over the two values and all $n$. This gives a residual set of nonconvergence, contradicting condition 3. Thus $H_R$ has both periods, and local $L^1$ continuity under translations gives constancy. $\square$

In fact the proof only needs the finite-change matrix elements of the centered operator to tend to zero after integration over each bounded rational interval. Norm concentration in (C1) is a convenient stronger test.

## 2. Recovering an angular density from the corner dependence

Here is the local hypothesis on a physical bounded insertion. In the corner position representation it acts by a bounded operator $D(y,x_h(y))$ on the remaining Hilbert space. The dependence on $y$ may be arbitrary. We require no locality within the radiation space. Additional spectator factors can be included in the remaining space. All spaces are separable and all matrix coefficients measurable.

**Lemma 2.** Suppose $\|D(y,x)\|\le C$ and

$$
       \int r_h(y)D(y,x_h(y))\,d\sigma(y)=0
       \quad\text{for }\mu\text{-almost every }h .
 \tag{C2}
$$

Then $D=0$ for $d\sigma\,dx$-almost every $(y,x)$.

**Proof.** Test a scalar matrix element and put $G(y,r)=rD(y,\log(r/r_0))$ in that element, with $|G(y,r)|\le Cr$. Since $G$ may be merely measurable in $y$ as well as $r$, continuity of the marginal law of $r_h$ alone would not suffice.

For $\delta>0$ add a dipole $a\cdot y$ to $h$, with $a$ uniform in the three-dimensional ball of radius $\delta$. Each such translation preserves the Gaussian measure class, since it changes only three coordinates with nonsingular joint density. Thus the dipole average of the left side of (C2) vanishes almost surely. This average is continuous along uniformly bounded, almost everywhere converging sequences of profiles. Indeed for each fixed $y$ split $a=b+t y$ with $b\perp y$. As a function of $t$ on its chord in the ball,

$$
 \partial_t x_{h+a\cdot(\cdot)}(y)=
 \frac{\int(1-y\cdot z)e^{h(z)+a\cdot z}\,d\sigma(z)}
      {\int e^{h(z)+a\cdot z}\,d\sigma(z)}
 \ \ge\ e^{-2(\|h\|_\infty+\delta)} .
$$

Both $r$ and $\partial_t r$ converge uniformly on the chord for almost every $y$, by dominated convergence in the defining integrals and the uniform exponential bounds. The derivatives are bounded above and away from zero. The change of variable $t\mapsto r$ thus gives convergence in $L^1(dr)$ of the chord densities, using pointwise convergence off their two endpoints and domination on a common compact interval. Integrate against $G$ and then over $b,y$ to obtain the continuity assertion.

Every smooth centered profile is in the uniform support of $\mu$ by finite harmonic approximation and control of the independent $H^4$ tail. Thus the averaged identity holds at every smooth profile, since constants cancel. It extends to every bounded measurable profile by bounded almost everywhere smooth approximation, for instance by smoothing and extracting an almost everywhere convergent subsequence.

For almost every $r>0$, $r$ is a Lebesgue point of $G(y,\cdot)$ for almost every $y$. Pick two such levels $u<r_0<v$. For any measurable set $E$ of area fraction $p=(v-r_0)/(v-u)$ take the profile $h=\log(u/r_0)$ on $E$ and $\log(v/r_0)$ elsewhere. Its normalized density has precisely these two values. Let $\delta\downarrow0$ in the averaged identity. For each $y$ the perturbed density stays within $C'\delta$ of its level and its law has density at most $C'/\delta$, by the chord substitution and the transverse area bound $\pi\delta^2$. Lebesgue differentiation and dominated convergence therefore give

$$
       \int_E G(y,u)\,d\sigma+\int_{E^c} G(y,v)\,d\sigma=0 .
 \tag{C3}
$$

It follows that $G(y,u)-G(y,v)$ is constant almost everywhere in $y$. Otherwise one could exchange small equal-area sets where a real or imaginary component has separated values, keeping the total area fraction $p$ fixed. The sphere is atomless. By taking countable sequences of good $u\downarrow0$ and using $|G(y,u)|\le Cu$, we see first that $G(y,v)$ is constant in $y$ for each good $v>r_0$, and then the same for each good $u<r_0$. For those constants, (C3) gives

$$
        (v-r_0)G(u)+(r_0-u)G(v)=0 .
$$

Letting $u\downarrow0$ forces $G(v)=0$ and hence $G(u)=0$. Fubini and a countable dense family of matrix elements finish the proof. $\square$

## 3. A sufficient product test using partial clocks

Work in one width representation along a single path. For any bounded test function $Q$ on $[0,\infty)$ and any time interval $I\subset[\epsilon,1]$ define the normalized angular operator

$$
 \mathcal C_{j,I}(Q)=\frac1A\int r_{h_j}(y)\int_I
       Q(X_{N_j,k}(x_{h_j}(y),v))\,dv\,d\Omega(y) .
 \tag{C4}
$$

The finite operators in (C4) are placed on their angular evaluation modes. The norm is at most $|I|\|Q\|_\infty$. Define $\mathcal C_I(Q)$ by the same rule using full corners and a physical family $X_y(v)$ acting fiberwise over $h$. For the tests below assume the physical bounded functions act **within** the incoming space and depend on $h$ only through $x_h(y)$ as in Lemma 2.

Use $B(u)=\sqrt{g_R(u)}$ and $J=[\epsilon,1]$. Suppose that

* $\mathcal C_{j,I}(B)$ converges weakly to $\mathcal C_I(B)$ for all intervals with endpoints in a fixed countable dense set including the two boundary cuts,
* for the full incoming vacuum $\Omega$,

$$
 \limsup_j\langle\Omega,\mathcal C_{j,J}(g_R)\Omega\rangle
       \le\langle\Omega,\mathcal C_J(g_R)\Omega\rangle .
 \tag{C5}
$$

**Proposition 3.** These two tests imply $V_{j,k}^{w}\to0$ locally in $L^1(dx)$. In fact for a bounded nonnegative $b(x,v)$ the physical insertion satisfies $B(X_y(v))=b(x_h(y),v)I$ in the fibers almost everywhere, and on each bounded interval $K$,

$$
 \int_K\int_J
       \|(B(X_{N_j,k}(x,v))-b(x,v))\Omega_{N_j,w}\|^2\,dv\,dx
        \ \longrightarrow\ 0 .
 \tag{C6}
$$

In particular $H_{j,k}^{w}\to\int_J b(\cdot,v)^2dv$ in local $L^1$.

**Proof.** From an arbitrary subsequence extract weak-* limits

$$
 \begin{aligned}
 \langle B(X_{N_j,k}(x,v))\rangle_{N_j,w}&\longrightarrow b(x,v)
                    &&\text{in }L^\infty(dx\,dv),\\
 H_{j,k}^{w}(x)&\longrightarrow p(x)
                    &&\text{in }L^\infty(dx).
 \end{aligned}
$$

The bounded balls here are weak-* compact metrizable. For each $I$ the angular average (C4) tends strongly to the scalar multiplier

$$
       \frac1A\int r_h(y)\int_I b(x_h(y),v)\,dv\,d\Omega(y).
 \tag{C7}
$$

This is the argument of [the bounded profile theorem](cap_profiles.md), §2. The angular estimate there is linear in the bound on the integrated operator and applies to $Q=B$. Almost surely $h_j\to h$ in $C^1$ with the critical set of $h$ of area zero. The weighted angular laws of $x_{h_j}$ then converge in total variation. The factor $1/A$ in (C4) gives a uniform norm bound. The same argument for $g_R$ on $J$ gives (C7) with the inner integral replaced by $p$.

By the assumed identification, applying Lemma 2 to the difference of the two local densities for each $I$ gives

$$
 \int_I B(X(y,x,v))\,dv=\left(\int_I b(x,v)\,dv\right)I_{\rm rad}
$$

almost everywhere in $(y,x)$, where the last identity acts on all remaining factors. The notation $B(X(y,x,v))$ denotes the measurable local representative. Countably many intervals and matrix elements now give $B(X(y,x,v))=b(x,v)I_{\rm rad}$ almost everywhere. This also determines $b$ uniquely across the subsequences. The statement transfers to $x_h(y)$ since its law has a density at each fixed $y$, by the same dipole derivative as above.

Weak lower semicontinuity gives $p(x)\ge\int_J b(x,v)^2dv$ almost everywhere. Explicitly integrate the nonnegative square in (C6) against any nonnegative compactly supported $L^1(dx)$ weight and use the two weak-* limits. On the other hand the physical product is $g_R(X_y(v))=B(X_y(v))^2$ on the incoming space. Thus (C5) bounds the angular and corner average of $p-\int_J b^2$ with weight $r_h/A$ by zero. The law of $x_h(y)$ is equivalent to Lebesgue measure. Conditional on the other coordinates one can vary a dipole in direction $y$ with positive Gaussian density on $\mathbb R$ and strictly positive derivative for $x_h(y)$. Its range is the real line, since for a bounded residual profile the dependence is within a bounded term of $t-\log(\sinh(t)/t)$ at both ends. Hence the nonnegative difference vanishes almost everywhere. Taking indicator weights in the expanded square proves (C6), first on this subsequence, then on the entire sequence by uniqueness.

Finally $g_R=B^2$, and the norm of $(B^2-b^2)\Omega_{N_j,w}$ is at most $2\|B\|_\infty\|(B-b)\Omega_{N_j,w}\|$. Integrate in time and use Cauchy–Schwarz to conclude the variance and mean assertions. $\square$

### How ordinary cap operations suffice

The constant $1$ and the differences $e^{\min(u,s)}-e^{\min(u,R)}$ for rational $s\in[R,R+1]$ span a uniformly dense subset of the continuous functions of $u$ constant separately below $R$ and above $R+1$. Indeed in the variable $z=e^u$ they generate the piecewise linear interpolants with knots $e^s$ and flat exterior pieces. Thus identification of (C4) for these partial cap tests implies the first hypothesis for $B$, and taking the two full interval tests at $R,R+1$ gives (C5) with equality.

One can equally use the physical clock weights in (5.4), with $1/a(h)$ in place of $1/A$ in the infinite expression and $1/a(h_j)$ at finite resolution. For each cap and interval of positive length assume weak resolvent convergence at one positive parameter to the corresponding physical partial clock. Extract any weak-* limit of its bounded active profile. The proof of (C7) gives fiberwise strong convergence to the scalar partial clock, now with the factor $A/a(h)$, which is finite at each regular corner. Bounded resolvents converge strongly over the corner law. Equality of resolvents identifies the physical partial clock, and canceling the factor $A/a(h)$ gives precisely (C4) with its physical limit. The argument works on every subsequence. The physical hypothesis concerns a common family at all the indicated intervals and caps.

## 4. Consequence for the terminal focus

For each sufficiently large integer $R$ assume Proposition 1, with the concentration hypotheses for the reference and eventually constant choices supplied by Proposition 3. At the reference choice use the same physical family on the three paths and at all $R$. For the mixed choices only condition 3 of Proposition 1 is needed. Suppose in addition that $X_y(v)$ is a cumulative family in form order through $v=1$, with a nonzero finite terminal form vector at a positive-measure set of angles. A genuine positive self-adjoint terminal operator suffices. We require this order and terminal condition only at the reference choice.

Then $H_R$ is constant and at the reference it is $\int_J b_R(x,v)^2dv$ by Proposition 3. If this constant is positive, at almost every $(y,h)$ the scalar $b_R(x_h(y),v)$ is positive on a set of times of positive measure. There the spectral theorem gives $X_y(v,h)\ge R I$ since $g_R$ vanishes on $[0,R]$. By cumulative order this lower bound persists up to the terminal cut. If the terminal operator is also fiberwise, it follows directly that $X_y(1)\ge R I$ for almost every $y$.

The conclusion also holds with fiberwise order only at earlier times and global order $X_y(v)\le X_y(1)$ for almost every $(y,v)$. Fix a good $y$ and choose a sequence $v_l\uparrow1$ from the full-measure set of cuts where this comparison holds and fiberwise order holds against almost every earlier cut in almost every fiber. Then $X_y(v_l,h)\ge R I$ eventually for almost every $h$, with starting index allowed to depend on $h$. For any $\psi$ with finite terminal form at this $y$, Fatou gives

$$
 R\|\psi\|^2\le\liminf_l\int q_{X_y(v_l,h)}[\psi(h)]\,d\mu(h)
       \le q_{X_y(1)}[\psi] .
$$

Here $q_D$ denotes the quadratic form of a positive operator $D$.

Such a bound for arbitrarily large integers $R$ contradicts the terminal hypothesis, by intersection over countably many full-measure sets of angles. Thus at some fixed $R$ one has $H_R=0$. At the reference choice Proposition 3 then gives $g_R(X_y(v))=0$ almost everywhere, so

$$
      0\le X_y(v)\le R I\quad\text{a.e.},\qquad
      q[\psi]\le \Delta A e^R\|\hat a^{-1/2}\psi\|^2 .
 \tag{C8}
$$

In fact the argument yields a bound on the **earlier** focus without an upper comparison on the terminal spectrum. As in [the binary test](widths.md), §3, every $\ell>\Delta e^R\sqrt{r_0}$ now accepts an infinite-dimensional incoming space by the variational principle and positive corner probability near $h=0$. This contradicts (5.48c) under (5.6) and the extra hypotheses of this section.

## 5. What gluing and full clocks do not supply

Two distinctions matter. First, in a larger GNS space write $P$ for the projection onto the incoming space. For a bounded self-adjoint insertion $B$,

$$
        PB^2P-(PBP)^2=((1-P)BP)^*((1-P)BP).
 \tag{C9}
$$

A pure incoming state on the incoming algebra alone need not make this difference zero for other insertions. In Proposition 3 it vanishes by the assumed action of the spectral factors within the incoming space, consistent with the intended reading of (5.4). If one only has compressed amplitudes, the upper bound in (C5) must use the **squares of the compressions**, or the extra norm in (C9) must be ruled out on the tests used.

Second, agreement of products of angularly averaged full clocks does not supply the partial amplitudes in Proposition 3. Here is a bounded example with terminal concentration and exact agreement for every full cap. It changes the interior fields and serves only to separate hypotheses.

Let $P_j(y)$ be the spectral projection onto the positive half-line for a retained first-polarization position of nonzero radial frequency in the angular evaluation direction. Its active mean is $1/2$ at every centered width. Take a smooth real bump $f$ supported in $(\epsilon,1)$ with $\int f^2=1$ and put $s(v)=\int_\epsilon^v f(w)^2dw$. For $0<\alpha\le1$ let

$$
 s_\alpha(v)=
 \begin{cases}
    0,& v\le 1-\alpha\Delta,\\
    s\big(1-(1-v)/\alpha\big),&v>1-\alpha\Delta .
 \end{cases}
$$

For fixed $M>R+1$ use

$$
 X_j(y,v)=M\big(s(v)P_j(y)+s_{1/j}(v)(I-P_j(y))\big).
 \tag{C10}
$$

This is a positive cumulative square by integrating the two rescaled bumps on the two orthogonal subspaces, with the first velocity multiplied by $2\sqrt{M/v}$ and zero second velocity. It has the squeeze, since the sign is dilation invariant, and the terminal operator is exactly $M I$. For every bounded continuous $Q$ the full-time active mean converges to

$$
     \tfrac12\int_J Q(Ms(v))dv+\tfrac12\Delta Q(0)
          =\int_J Q(Ms_{1/2}(v))dv .
$$

The physical scalar comparison $X_y(v)=M s_{1/2}(v)I$ thus matches every full cap and the terminal operator. The normalized averages (C4) converge strongly by angular averaging, as do arbitrary fixed products of them and the corresponding fixed-cap resolvents. Yet the active variance in (C1) tends to

$$
       \tfrac14\left(\int_J g_R(Ms(v))\,dv\right)^2>0 .
$$

For example $f$ can be supported entirely in the first quarter of $J$. On a subsequent interval in the first half the finite active amplitude $B$ then has mean $\tfrac12 B(M)$ for large $j$, while the compressed time profile gives zero. Identification on subintervals fails.

Alternatively take the enlarged representation $\mathcal K_A\otimes\mathbb C^2$ with incoming subspace $\mathcal K_A\otimes e_+$, $e_+=(e_1+e_2)/\sqrt2$. The incoming algebra acts on the first factor and its restriction of the product vacuum state remains pure for $\mathcal B(\mathcal K_A)$. The enlarged bounded focus $M s(v)|e_1\rangle\langle e_1|$ has compressed amplitudes matching the limiting active means of (C10) on every subinterval, including the mean of their squares. Its pointwise product defect (C9) on the incoming space is $\tfrac14 B(Ms(v))^2$ for the insertion $B$. This alternative comparison does not assert terminal identification at the one endpoint. The full algebra can be taken to be all bounded operators on the enlargement with its vector state, so purity of that state alone does not remove the defect either.

These comparisons address different steps. Equations (4.13) and (5.6) concern an incoming algebra and a window, whereas (C.12)–(C.14) remove a cap at a given realization of (5.5). None gives convergence under removal of the spatial mode cutoffs for the required partial-time operators at multiple widths. The above argument leaves that question open for the original reconstruction.
