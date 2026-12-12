# A reduction for one time-integrated weighted derivative

This note continues Sections 3.10–3.14 of [the Weyl note](weyl.md). It concerns that note's finite angular, constant radial, two-polarization model and uses the actual ordered second component of (4.16) in [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). The first coordinate, after isolating the two collective pairs, is $x=q-\log|k|$. Fix $k\ne0$ and the effective Planck parameter $\gamma>0$.

## 1. Statement

Write $\widehat Z_t,\widehat B_t$ for the Weyl actions of (7) of the Weyl note, with their unique closures. Suppose $f$ is one fixed $L^2$ input and that, for some $a>0$,

$$
 \|e^{a|x|}f(x)\|_2<\infty .
 \tag{1}
$$

For a.e. $t$ in an open interval of positive times suppose there is a measurable vector $Y_t$ such that

$$
 \langle e^{-\widehat Z_t}v,Y_t\rangle
       =\langle\widehat B_t v,f\rangle
 \quad(v\in C_c^\infty),\qquad
 \int\|Y_t\|^2dt<\infty .
 \tag{2}
$$

This is the weak product identity (20) of the Weyl note. It includes the natural second component with its constant sign and scalar removed, and its closure. The hypothesis is local in time and the interval may be shrunk.

**Reduction theorem.** Take any

$$
 0<\lambda_0<10^{-5}\min(1,a),\qquad
 t_0=\frac1{\gamma\lambda_0}
$$

with $t_0$ interior to the interval of (2). Let $\theta=1/12$ and

$$
 c_0=\lambda_0(1-\log(\gamma\lambda_0)),\qquad
 h(z)=\exp\!\left(-i\lambda_0 z^2/2+i c_0 z+\pi\lambda_0 z/2\right) f(z).
$$

For all sufficiently large real $R$ there are functions $m_R$ holomorphic on a neighborhood of $|z|\le2R^\theta$ such that

$$
 \sup_{|z|\le2R^\theta}|m_R(z)|\le C,\qquad |m_R(0)|\ge c>0,
 \tag{3}
$$

and

$$
 E(R)=\int_{|z|\le R^\theta} h(z)e^{-i\lambda_0\log R\,z}m_R(z)\,dz,
 \qquad
 \int_{R_0}^\infty e^{c' R^\theta}|E(R)|^2dR<\infty
 \tag{4}
$$

for some $c'>0$. In fact $m_R$ converges uniformly on these growing disks to a nonzero constant. The constants can depend on the fixed parameters, the input and the chosen time interval.

The very small constant in the restriction on $\lambda_0$ is convenient for the tail estimates and has no claimed optimality. No cutoff or coupling is varied in this reduction. $R$ is a coordinate on the far left of a single fiber.

## 2. The weighted output and a local term

Write $\lambda=1/(t\gamma)$, $\ell=\log(\gamma\lambda)$, and choose a compact interval $I=[\lambda_-,\lambda_+]$ containing $\lambda_0$ in its interior, inside the time range expressed in $\lambda$ and with $\lambda_+\le2\lambda_0$. Use the time-one variables of Section 3.12 of the Weyl note. The unitary translation $S_t f(x)=f(x+\log t)=f(x-\ell)$ sends the operators at time $t$ to $\log t+Z_\lambda$ and $t^{-2}B_\lambda$, where now $Z_\lambda,B_\lambda$ are at time one with Weyl parameter $1/\lambda$. Thus (2) gives the same weak product identity for $S_t f$ with output $t S_tY_t$ square integrable over $I$.

Write $w_\lambda=B_\lambda(f(\cdot-\ell))$. This vector belongs to $L^2$ and is the action of the closed operator. Indeed the time-one kernel has the bound

$$
 |K_{B,\lambda}(y,z)|\le C(1+|y|+|z|)^3 e^{-c|y-z|},
 \tag{5}
$$

uniform on $I$. Shift by $\pm i\pi/4$ in momentum. The Laplace representation in Section 3.10 of the Weyl note bounds the absolute value of the shifted symbol by twice its real-axis value. Its real momentum integral is $O(1+X_+^3)$ for midpoint $X$, by (17) and Step 1 of Section 3.12 there. The kernel bound and (1) give an $L^2$ output by convolution. Pairing on compact tests proves the domain assertion by essential self-adjointness. Local smoothness follows by the same argument with differentiated integrands, or the contour estimates in Lemma 9 there. By the core property for the inverse exponential and (2),

$$
 w_\lambda\in D(e^{Z_\lambda}),\qquad
 e^{Z_\lambda} w_\lambda=t S_tY_t .
$$

Define $W_\lambda(-R)=(Z_\lambda w_\lambda)(-R)$ distributionally as in (35) of that note. The $j=1$ estimate in its Section 3.10 with $\beta=1/2$ gives

$$
 \int_I\int_{R_0}^\infty e^R |W_\lambda(-R)|^2\,dR\,d\lambda<\infty .
 \tag{6}
$$

It is uniform on this compact interval. All field estimates used there are uniform on compact subsets of positive Weyl parameters, as is also seen by retaining the factors of the parameter in (8), (12) and (26). The kernel composition used below represents that distribution by the local cutoff and the separated integral of Step 3 in Section 3.12. The latter is absolutely convergent by (5), (1) and the separated bound (26).

Use $U_R$ of (47) in the Weyl note, $L_R=\log R+i\pi/2$, and set

$$
 N_R(\lambda)=R^{-3/2}e^{-i\lambda U_R} W_\lambda(-R),\qquad
 \varphi_R(\lambda)=\frac{R}{\sqrt\pi}e^{-R^2(\lambda-\lambda_0)^2}.
$$

Since $\operatorname{Im}U_R=\kappa R+O(\log R)$ with $\kappa<6.68$ and $2\lambda_+\kappa<1/2$, (6) and $\|\varphi_R\|_2^2=O(R)$ imply

$$
 \int_{R_0}^\infty e^{R/4}
       \left|\int_I \varphi_R(\lambda)N_R(\lambda)\,d\lambda\right|^2dR
       <\infty .
 \tag{7}
$$

**Local contribution.** Split off the intermediate positions with the smooth cutoff $\chi(y+R)$ of Lemma 9 in the Weyl note. In the notation of that lemma $\omega=\lambda$. The local part of $N_R$ is a uniformly exponentially small remainder plus a function holomorphic below $I$ with bound $C\exp(CR-cR^2|\operatorname{Im}\lambda|)$. After multiplication by $\varphi_R$ and integration on $I$, this contribution is $O(e^{-c'R})$. In fact shift the contour down by $iD/R$ in magnitude for a fixed $D$ large enough that $cD>C+1$. The Gaussian acquires a factor $e^{D^2}$ in modulus on the shifted line and the local contribution there costs at most $C e^{-R}$. The vertical segments at the ends cost $O(\exp(-c_I R^2+CR+D^2))$ since $\lambda_0$ is strictly interior. This step handles the possibly large local multiplication of $w_\lambda(-R)$ by a factor of order $e^R$.

## 3. The nonlocal kernel at real $\lambda$

Use $z$ for the original input coordinate and $\zeta=z+\ell$ for the shifted one. In the part with $1-\chi(y+R)$ we can discard $|z|>R/1000$ with error $O(e^{-cR})$ in $N_R$ uniformly on $I$. For $|y+R|\ge1$ the kernel of $Z_\lambda$ is bounded by $C e^{-c|y+R|}$ by (26) in the Weyl note. Combining this with (5) and integrating in $y$ costs at most a polynomial in $1+R+|z|$. Cauchy–Schwarz and (1) then give a polynomial times $\exp((\kappa\lambda_+-a/1000)R)$, which is exponentially small.

For the retained inputs one has $|\zeta|\le0.002 R$ for large $R$. Use $X(a')$, $H(a')$, $a_*$, $d$, $s_0$, $P(Y)$, $\Theta$ and $D$ of Steps 2–4 in Section 3.12 of the Weyl note, with $g=1/\lambda$. The prime in the variable $a'$ distinguishes the contour variable from the exponent in (1). Define

$$
 M_R(\lambda,z)=R^{-3/2}\int_{a_*+d[s_0,\infty)}
       D(a',R,\zeta)\exp\!\left(i\lambda(\Theta(a',R,\zeta)-U_R)\right)\,da' .
 \tag{8}
$$

This represents the normalized kernel up to $O(e^{-cR})$ for real $|z|\le R/1000$. Indeed Step 3 of that proof already separated the same local cutoff. At $y\le0.92R$ away from the cutoff, (26) permits the shift of size $R^2$ there while (5) costs polynomial growth. For $0.92R\le y\le R+2X(a_*+ds_0)$ the damping coefficient in units of $\lambda R$ is at least
$1.92\cdot2.80+(0.92-0.002)\pi/2>6.8$
up to sublinear errors. Beyond this the remainders of the root expansions have coefficients at least $3\pi+(1-0.002)\pi/2$ and $\pi+4(1-0.002)$, respectively, up to sublinear errors. All exceed $\kappa$. The deformation in (42) holds for each such $z$ since $\operatorname{Re}Y$ is still large throughout and the sector condition of (40) holds. This proves the reduction to (8) even though the support now grows with $R$.

Here are useful uniform bounds on (8). Write $a'=a_*+ds$, $s_+=\max(s,0)$, $X=X(a')$, $Y=(R+2X+\zeta)/2$. Throughout the contour and $|\zeta|\le0.002R$ even complex,

$$
 \left|\Theta(a',R,\zeta)-\Theta(a',R,0)+\frac{\zeta^2}{2}
                      +\zeta\log(R+s_+)\right|\le20|\zeta|.
 \tag{9}
$$

To verify this, the only dependence on $\zeta$ besides $-\zeta^2/2$ in the last line of (42) is through $(R+2X-\zeta)(P(Y)-Y)$. Its derivative is

$$
 -(P(Y)-Y)+\tfrac12(R+2X-\zeta)(P'(Y)-1).
$$

Use (40) and its analytic derivative on a slightly larger sector. For large $R$, $0.1(R+s_+)\le |Y|\le5(R+s_+)$ on this ray and $\operatorname{Re}Y>0$, since $X=a'+O(\log(2+|a'|))$ and $\operatorname{Re}d=0.4$. The logarithm $\log(2Y)-\log(R+s_+)$ has modulus below five, while $P'-1=1/Y+O((1+\log |Y|)/|Y|^2)$. These bounds give (9) by integration in $\zeta$.

Also $|D|\le C(R+s_+)^2$ there. At $\zeta=0$, Step 4 of the Weyl note gives, uniformly in $\lambda\in I$,

$$
 \left|e^{i\lambda(\Theta(a',R,0)-U_R)}\right|
 \le\begin{cases}
 C e^{-cR s^2} & |s|\le1/2,\\
 C e^{-c(R+s_+)} & |s|>1/2 .
 \end{cases}
 \tag{10}
$$

For the first line, (43) and (41) give the negative quadratic plus $O(|s|\log R+(\log R)^2/R)$ in the real exponent. Absorb the linear term into half the quadratic. The second line is exactly the strict margin and the linear tail in Step 4. Thus for real $z$ with $|z|\le R/1000$, (9) yields

$$
 |M_R(\lambda,z)|\le C e^{20\lambda_+ |z|}.
 \tag{11}
$$

In particular (1) and $20\lambda_+<a/2$ allow discarding $R^\theta<|z|\le R/1000$ at cost $O(e^{-c R^\theta})$, uniformly on $I$.

## 4. The analytic multiplier near a single frequency

Put

$$
 G_R(\zeta)=-\zeta L_R+\zeta-\zeta^2/2,\qquad
 m_R^0(\lambda,z)=e^{-i\lambda G_R(\zeta)} M_R(\lambda,z).
$$

For real $\lambda\in I$, these functions of $z$ are holomorphic on $|z|\le 2R^\theta$ and a neighborhood. Moreover

$$
 m_R^0(\lambda,z)=C(\lambda)+o(1)
 \quad\text{uniformly on } I\times\{|z|\le2R^\theta\},
 \qquad
 C(\lambda)=-\frac{d\lambda^2 X'(a_*)}{4}
       \int_{\mathbb R}\exp(i\lambda d^2 H''(a_*)u^2)\,du\ne0 .
 \tag{12}
$$

Indeed the sector used for (9) gives analyticity of the retained integrand. Outside the local saddle $|s|\le1/2$, (9) and (10) give a majorant with exponential decay in $R+s_+$ even after factoring out $G_R$. The additional growth there is at most $\exp(C(R^{2\theta}+R^\theta\log(R+s_+)))$. Locally use (43) with $z$ replaced by $\zeta$. As in Section 3.13 of the Weyl note the amplitude error is $O((1+\log R+|\zeta|)/R)$ and the phase error is $O((1+\log R+|\zeta|)^2/R)$ by expanding the logarithm in (40). All explicit $\zeta$ terms in (43) are exactly $G_R(\zeta)$. Thus after extraction the local Gaussian calculation of Step 4 applies, with errors tending to zero uniformly. This proves (12). In particular the claim concerns the analytic kernel of the retained root term. No analytic continuation of the input vector is used.

Let $\ell_0=\log(\gamma\lambda_0)$ and set

$$
 m_R(z)=\int_I \varphi_R(\lambda)m_R^0(\lambda,z)
 \exp\!\left(i\lambda G_R(z+\ell)-i\lambda_0 G_R(z+\ell_0)\right)d\lambda .
 \tag{13}
$$

On $|z|\le 2R^\theta$,

$$
 |\partial_\lambda(\lambda G_R(z+\ell))|
 \le C_I(1+|z|+\log R)^2\le C'_I R^{1/4}.
$$

This follows directly from $\partial_\lambda\ell=1/\lambda$. The exponential in (13) consequently differs from one by at most
$C R^{1/4}|\lambda-\lambda_0|\exp(C R^{1/4}|\lambda-\lambda_0|)$.
Its Gaussian average tends to zero for this difference, by the substitution $u=R(\lambda-\lambda_0)$. From (12) and continuity of $C(\lambda)$ we obtain $m_R(z)=C(\lambda_0)+o(1)$ uniformly on the stated disks. This proves (3).

Finally

$$
 e^{i\lambda_0 G_R(z+\ell_0)}
   =e^{i\lambda_0 G_R(\ell_0)}
       e^{-i\lambda_0 z\log R}
       \exp(-i\lambda_0 z^2/2+i c_0 z+\pi\lambda_0 z/2).
$$

The first scalar on the right has constant nonzero modulus. Combining (7) with the local contour shift, (8), (11) and (13) therefore gives (4), since all omitted terms are bounded by $C e^{-cR^\theta}$ after averaging. $\square$
