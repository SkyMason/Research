# A zero domain for one integrated weighted derivative at a single angle

This note concerns the bare homogeneous model of Section 3 of [the Weyl analysis](weyl.md), with both polarizations, fixed $\gamma>0$, and the order in (4.16) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). We use its kernel estimates, in particular Sections 3.10, 3.12 and 3.14. We also use the contour estimates (8)–(10) of [the real-time reduction](saddle_reduction.md). The last part of the argument adapts the proof of Theorem 1 of [the uncertainty analysis](uncertainty.md).

## 1. Statement and scope

Use $x=q-\log|k|$ on a fixed fiber $k\ne0$, with geodesic time $t$ and operators $\widehat Z_t,\widehat B_t$ as in (7) of the Weyl note. The weighted second component up to a constant sign is $e^{\widehat Z_t}\widehat B_t$. Before returning to $v$ this is the component in the time variable $t$. All constants in the argument are allowed to depend on the fixed positive parameters. In particular this proof takes no semiclassical limit.

**Theorem 1.** Suppose a fixed $f\in L^2(\mathbb R_x)$ and a measurable vector $Y_t$ on an open interval $J\subset(0,\infty)$ satisfy

$$
 \langle e^{-\widehat Z_t}v,Y_t\rangle
   =\langle\widehat B_t v,f\rangle
       \quad\text{for all }v\in C_c^\infty,\ \text{for a.e. }t\in J,
 \qquad
 \int_J\|Y_t\|^2dt<\infty .
 \tag{1}
$$

If $J$ contains any $t_0$ with $t_0\gamma>\kappa-\pi$, then $f=0$. Here $\kappa$ is the saddle constant of (36) in the Weyl analysis, with $6.66<\kappa<6.68$. In particular $t_0\gamma>3.54$ suffices. Section 6.1 relaxes the interval to **any measurable set of positive measure** above the threshold.

The hypothesis includes the natural product, its graph closure, and the closure of the corresponding integral column. In the last case a subsequence of approximants converges in the output space for almost every time and (1) passes to the limit. The vector $f$ need not lie in $D(\widehat B_t)$, and no decay of $f$ is assumed beyond square integrability. The theorem uses an interval of times at **one fixed angle**. It requires neither the first component nor angular mixing. It makes no assertion about the domain of the product at just one time. The starting symbols are the actual homogeneous truncation of the nonlinear reconstruction. The theorem does not apply those symbols to the omitted radial modes.

### Proof outline

After changing the time variable to $\lambda=1/(t\gamma)$, the normalized output observed at $x=-R$ is exponentially small in an averaged sense as $R\to\infty$. For unrestricted inputs, parts of the kernel could individually overwhelm the saddle contribution computed for compact inputs. We continue these terms into a small rectangle below the real $\lambda$ axis. The remote-input and local terms then decay with a factor $e^{-cR^2|\operatorname{Im}\lambda|}$ that dominates their possible real-axis growth. The central saddle has much slower growth and acquires a Gaussian weight in the input variable. Harmonic measure and an entire-function uniqueness argument complete the proof.

## 2. Weighted data for a distributional input

Take a small compact interval $I=[\lambda_-,\lambda_+]$ containing $\lambda_0=1/(t_0\gamma)$ in its interior, with $0<\lambda_-<\lambda_+<1/(\kappa-\pi)$ and the corresponding times in $J$. Put $\ell=\log(\gamma\lambda)$. In the time-one variables of Section 3.12 of the Weyl note use $Z_\lambda,B_\lambda$ for the time-one actions at Weyl parameter $1/\lambda$. The unitary input translation $S_t f(x)=f(x+\log t)=f(x-\ell)$ turns (1) into

$$
 \langle e^{-Z_\lambda} v,V_\lambda\rangle
   =\langle B_\lambda v,f_\lambda\rangle,\qquad
 f_\lambda=S_t f,\qquad V_\lambda=t S_tY_t .
 \tag{2}
$$

In particular $\int_I\|V_\lambda\|^2d\lambda<\infty$.

Use $w_\lambda=B_\lambda f_\lambda$ in the distributional sense of the right side of (2). Its kernel integral is smooth with at most polynomial growth. In fact, uniformly on $I$,

$$
 |K_{B,\lambda}(y,z)|\le C(1+|y|+|z|)^3 e^{-\pi\lambda |y-z|/4}.
 \tag{3}
$$

This is the shift by $\pm i\pi/4$ proved in (5) of the real-time reduction. For any fixed number of derivatives the same statement holds with polynomial factors of possibly higher degree. To see this, at large negative midpoints use (50) of the Weyl note with the fixed shift. At large positive midpoints the two terms of $F$ on the shifted line have relative phase separated from $\pi$ for large positive real momentum, so differentiated integrals grow at most polynomially by the proof of (51) there. The remaining bounded midpoints are handled by continuity on compact subsets and the exponential momentum tails. Thus the kernel and its required derivatives can be paired with $L^2$ inputs. In particular $w_\lambda$ is locally smooth even when it is initially only a distribution.

Let $W_\lambda=Z_\lambda w_\lambda$, defined by testing $w_\lambda$ against $Z_\lambda v$ for compact smooth $v$. These test outputs have exponential tails by (26) of the Weyl note. We claim that

$$
 \int_I\int_{R_0}^\infty e^{2\beta R}|W_\lambda(-R)|^2\,dR\,d\lambda<\infty,
 \qquad 0<\beta<1+\pi\lambda_- .
 \tag{4}
$$

Indeed for each good $\lambda$ first take $w_n=e^{-Z_\lambda}1_{[-n,n]}(Z_\lambda)V_\lambda$. Then $\|e^{Z_\lambda}w_n\|\le\|V_\lambda\|$. The proof of Proposition 5 of the Weyl note, including its $j=1$ estimate, gives

$$
 \|D_\beta w_n\|+\|D_\beta Z_\lambda w_n\|\le C_\beta\|V_\lambda\|,
 \qquad D_\beta(x)=
 \begin{cases}
 e^{-\beta x}&x<0,\\
 (1+x)^{-2}&x\ge0 .
 \end{cases}
$$

All constants are uniform on $I$ by the strict inequality for $\beta$ and compactness of the range of Weyl parameters. Equation (2) implies $w_n\to w_\lambda$ in distributions on compact tests. Hence $D_\beta w_n$ converges weakly in $L^2$ to $D_\beta w_\lambda$, by the uniform bound and density of $D_\beta^{-1}C_c^\infty$. Since $D_\beta^{-1}Z_\lambda v\in L^2$, the same reasoning gives weak convergence of $D_\beta Z_\lambda w_n$ to $D_\beta W_\lambda$. This proves (4) upon integration. The kernel representation uses the local cutoff and the separated integral of Step 3 of Section 3.12 in the Weyl note, justified by (3) and the separated exponential decay there. These formulas give measurable representatives.

Let $U_R$ be the common phase (47) of the Weyl note. Recall that

$$
 \operatorname{Re}U_R=R^2/2+O(R\log R),\qquad
 \operatorname{Im}U_R=\kappa R+O(\log R),\qquad
 6.66<\kappa<6.68 .
$$

Since $\lambda_0<1/(\kappa-\pi)$, shrink $I$ so that $\kappa\lambda_+<\beta<1+\pi\lambda_-$ for some fixed $\beta$. Define

$$
 N_R(\lambda)=R^{-3/2}e^{-i\lambda U_R} W_\lambda(-R).
$$

It follows from (4) that for some $d>0$,

$$
 \int_{R_0}^\infty e^{dR}\|N_R\|_{L^2(I)}^2\,dR<\infty .
 \tag{5}
$$

## 3. Contributions from the local field and remote input

We will decompose on the real interval $I$

$$
 N_R(\lambda)=A_R(\lambda)+M_R(\lambda)+O(e^{-cR})\,\|f\|,
 \tag{6}
$$

where $A_R,M_R$ extend holomorphically into a fixed rectangle below $I$, continuously on its edges. In that rectangle write $\lambda=\alpha-iq$ with $\alpha\in I$ and $0\le q\le\delta$. We can decrease the fixed $\delta>0$ finitely many times. Real and complex bounds below are uniform as $R\to\infty$. The term $A_R$ will obey

$$
 |A_R(\lambda)|\le C\|f\|\exp(CR-cqR^2).
 \tag{7}
$$

We use the principal logarithm for $\ell=\log(\gamma\lambda)$.

**Local field.** As in the real-time reduction use $y$ for the intermediate position and $z$ for the original input coordinate, so the input of $K_{B,\lambda}$ is $\zeta=z+\ell$. First remove the part of the composition with smooth cutoff $\chi(y+R)$ equal to one at $|y+R|\le1$ and supported at $|y+R|\le2$. By Lemma 9 of the Weyl note this has exactly the form (7) plus the allowed real remainder. That proof requires only $f\in L^2$.

**Real-axis truncations.** On the rest, $|y+R|\ge1$. The part $y\le0.92R$ is negligible. The contour of (26) of the Weyl note can be moved by $R^2$ in momentum as in Step 3 of Section 3.12 there, since its midpoint $(y-R)/2\le-0.04R$. Thus the separated kernel decays as $C|R+y|^{-2}e^{-\lambda R^2 |R+y|}$ against the polynomial bound for $w_\lambda$. For $y\ge10R$, (38) of the Weyl note gives a damping coefficient in units of $\lambda R$ of at least $11\pi/2$, and within $0.92R\le y\le10R$ the terms beyond the first root have coefficient at least $1.92\cdot3\pi/2$. Both exceed $\kappa$ with a strict margin. Integration against the polynomial bound for $w_\lambda$ leaves exponentially small normalized remainders.

For the retained range of $y$ split the $z$ integral into $|z|\le R/1000$ and its complement. The former defines the central term in Section 4 below. On the complement, (3) discards $|z|\ge25R$ at real $\lambda$ with damping coefficient at least $15\pi/4$ up to $O(1/R)$ and polynomial losses. This follows by Cauchy–Schwarz on the exponentially decreasing tail in $z$ since $|y|\le10R$ and $|\ell|$ is bounded. Also discard $(y+z)/2<-C_0$ for a large fixed constant. In that case $y-\zeta\ge1.84R-O(1)$ and a fixed shift of size ten in momentum for $K_{B,\lambda}$ is valid by (50) of the Weyl note, taking $C_0$ large enough. All these bounds dominate the real normalization factor $R^{-3/2}e^{\lambda\operatorname{Im} U_R}$ exponentially.

### 3.1 Analytic continuation in the remote region

We have reduced the remote contribution to the fixed real integration region

$$
 0.92R\le y\le10R,\qquad R/1000<|z|\le25R,\qquad
 Y_0=(y+z)/2\ge-C_0 .
 \tag{8}
$$

It is essential that this region does not move when $\lambda$ is continued. The first kernel is

$$
 -\frac{1}{R+y}\exp(-i\lambda(R+y)p_-(X)),\qquad X=(y-R)/2 .
$$

The pole $p_-(X)$ in (37) of the Weyl note has negative imaginary part and $\operatorname{Re}p_-(X)\ge\max(0,X-C)$. Indeed at $a'=u-i v$ on the first branch, $\operatorname{Re}p_-=u\tanh u\ge u-C$ and $X=\operatorname{Re}X(a')\le u+C$. The product of this kernel with $e^{-i\lambda U_R}$ therefore has modulus bounded by

$$
 C\exp\!\left(C R+CqR\log R
       -q[R^2/2+(R+y)\max(0,X)]\right).
 \tag{9}
$$

For the second kernel let $H_0=y-z$, $Y=Y_0+\ell/2$ and $A=\lambda(H_0-\ell)$. We prove that the momentum integral

$$
 K_{B,\lambda}(y,\zeta)=\frac{\lambda}{2\pi}
                   \int e^{i A p}B(Y,p)\,dp
$$

has a holomorphic continuation with bound

$$
 |K_{B,\lambda}(y,\zeta)|\le
 C\exp\!\left(CR+CqR\log R+q(H_0)_+(Y_0)_+\right).
 \tag{10}
$$

The only term quadratic in the positions in this bound keeps its exact coefficient.

The real part of $Y$ is bounded below, $|\operatorname{Im}Y|\le C\delta$, and $\operatorname{Re} A=\alpha H_0+O(1)$, $\operatorname{Im} A=-qH_0+O(q)$. On the real $p$ axis the analytically continued $B(Y,p)$ is polynomially bounded in $1+|p|$ uniformly over these $Y$ after choosing $\delta$ small. For large positive $p$ this follows from

$$
 F(Y,p)=e^{-p}(1+o(1))+
        \frac{e^{-2Y} e^p}{4p^2}(1+o(1)),
 \tag{11}
$$

where the phases stay separated from cancellation. The same formula for $F$ holds at large complex $p$ in a small fixed sector about the positive axis by $s=p+O(e^{-2\operatorname{Re}Y}/|p|)$, with the errors uniform as $|p|\to\infty$. On the real axis the sum of the two magnitudes is at least $c|e^{-Y}|/p$, yielding the polynomial bound for $B=e^{-2Y}/F^2$. At large negative $p$ use $s\sim-p$ and the dominant term $e^{-p}$. On bounded real momenta nonvanishing follows by compactness in $e^{-\operatorname{Re}Y}$ and continuity from $\operatorname{Im}Y=0$, including the limit $e^{-Y}=0$.

When $|H_0|$ is bounded by a fixed large constant, take $\delta$ small so $|\operatorname{Im} A|\le1/2$ and use the real momentum line. The resulting integral is $O(e^{CR})$ by the polynomial bound up to $|p|\le C'(1+R)$ and by the exponential tails thereafter from (11) and its negative counterpart. This gives (10) on this part.

For all remaining $H_0$ the constant threshold and the rectangle can be chosen so

$$
 \operatorname{sgn}\operatorname{Re} A=\operatorname{sgn}H_0=:\tau,\qquad
 |\operatorname{Im} A|\le|\operatorname{Re} A|/8 .
$$

Retain the real momentum segment from $P_l=-10\log R$ to $P_r=(Y_0)_++10\log R$. Bend the two tails to the rays

$$
 P_l-u+i\tau u/4,\qquad P_r+u+i\tau u/4 \qquad (u\ge0),
$$

oriented from left to right. At and beyond the right endpoint in this wedge the second term in (11) dominates. Indeed the ratio of the first to the second magnitude is at most
$C(R+u)^2 R^{-20}e^{-2u}$
where $u$ is the increment in real part. In the left wedge $F\sim e^{-p}$. Thus the deformations for real $\lambda$ cross no poles and the closing edges at infinity vanish. The wedge estimates remain valid at complex $\lambda$ in the small rectangle. In particular on the right ray
$|B(Y,p)|\le C(R+u)^4 e^{-2(\operatorname{Re}p-\operatorname{Re}Y)}$,
and on the left ray $|B(Y,p)|\le C e^{2\operatorname{Re}p}$. The integrated symbol bounds are at most polynomial in $R$. The phase factor decreases from each endpoint by at least the factor $e^{-|\operatorname{Re} A|u/8}$ along its ray. On the retained real segment its modulus is bounded by

$$
 \exp\!\left(q(H_0)_+(Y_0)_++CqR\log R\right)
$$

using the exact value of $\operatorname{Im} A$ up to $O(q)$. This proves (10). The contours are independent of $\lambda$ and the bounds justify holomorphic continuation under the integrals.

When $H_0,Y_0>0$, $H_0Y_0=(y^2-z^2)/2$ and $(R+y)X=(y^2-R^2)/2$. Hence the combined quadratic term of (9) and (10) is at most $-qz^2/2$. If either is nonpositive it is at most $-qR^2/2$. By (8) these powers absorb $CqR\log R$ with room to spare for large $R$. The integrations in $y,z$ cost only a polynomial in $R$ times $\|f\|$, so this part satisfies (7). This proves the remote and local assertions of (6).

## 4. A Gaussian weight from the central saddle

We now continue the central term of (6). The input $z$ stays real throughout, while $\zeta=z+\ell$ may be complex. In the notation of (42)–(43) of the Weyl note, set

$$
 M_R(\lambda)=\int_{|z|\le R/1000} f(z) K_R(\lambda,z)\,dz,
 \qquad
 K_R(\lambda,z)= R^{-3/2}
    \int_{a_*+d_*[s_0,\infty)}
          D(a',R,\zeta)e^{i\lambda(\Theta(a',R,\zeta)-U_R)}\,da',
 \tag{12}
$$

where $d_*=2/5-i$ is the contour direction, $a'=a_*+d_*s$, and the prefactor $D$ uses $g=1/\lambda$. On the real $\lambda$ interval this is precisely the central integral up to the exponentially small remainder of Section 3 of [the real-time reduction](saddle_reduction.md), (8). That calculation uses only the bounded region $|z|\le R/1000$ after the remote and local parts have been separated. It applies to the present $f$ by Cauchy–Schwarz on this region, at a cost $O(\sqrt R)\|f\|$ against a uniform exponentially small kernel error. In particular the real remainder in (6) is established. We continue only the displayed central integral. No contour shift of the input function is needed.

### 4.1 Control of the phase at zero input

Write $s_+=\max(s,0)$ and $\Phi=\Theta(a',R,0)-U_R$. We first check that for a sufficiently small $\delta$, uniformly in the rectangle,

$$
 |e^{i\lambda\Phi}|\le
 \begin{cases}
 C e^{-cR s^2}& |s|\le 1/2,\\
 C e^{-c(R+s_+)}& |s|>1/2 .
 \end{cases}
 \tag{13}
$$

For real $\lambda$ this is (10) of the real-time reduction. The extra term in the real exponent is $q\operatorname{Re}\Phi$, so an upper bound on that real part is sufficient. Near the saddle, (43) of the Weyl note gives

$$
 \Phi=2R\big(H(a')-H(a_*)\big)
       +O(|s|\log R+(1+\log R)^2/R).
$$

The increment is $O(s^2)$ in absolute value since $H'(a_*)=0$, and its imaginary part is at least $0.035s^2$ by (41). Taking $\delta$ small compared to $\lambda_-$ and absorbing the remaining linear term gives (13) locally.

Outside that neighborhood $\operatorname{Re}\Phi\le C(R+s_+)$. To see the direction of this inequality let $X=X(a')$ and $Y=R/2+X$. In the last line of (42) replace $H$ by $-\log(2a')+i\pi/2$ up to a bounded error, and $P(Y)-Y$ by $\log(2Y)+i\pi/2$ up to a bounded error. This costs $O(R+s_+)$. After cancellation of $R^2/2$ and subtraction of the $R\log R$ part of $U_R$, the logarithms combine into

$$
 -R\log(2a')+(R+2X)\log(Y/a')-R\log R .
$$

Use the difference of the chosen logarithms for the quotient. The first term has real part bounded above by $CR$. We have $|a'|\asymp1+s_+$, $|Y|\asymp R+s_+$, $|X|\le C(1+s_+)$ and bounded arguments. The real part of $R\log(Y/a')$ is at most $R\log R+CR$, while $|X\log(Y/a')|$ is at most
$C(1+s_+)(1+\log(1+R/(1+s_+)))\le C'(R+s_+)$.
All terms involving the fixed imaginary constants have size $O(R+s_+)$. This proves the claimed one-sided bound and hence (13) after decreasing $\delta$. The sign $q\ge0$ matters in this argument.

### 4.2 Positive and negative input tails

For $|\zeta|\le0.002R$ the sector of (40) in the Weyl note gives analyticity of the integrand and $|D|\le C(R+s_+)^2$. By (9) of the real-time reduction,

$$
 \Theta(a',R,\zeta)-\Theta(a',R,0)
       =-\zeta^2/2-\zeta\log(R+s_+)+O(|\zeta|),
 \tag{14}
$$

where the error is bounded in modulus by $20|\zeta|$. In particular, for $\zeta=z+\ell$ with real $z$ in (12), its contribution to the real exponent is bounded above by

$$
 -qz^2/4+C|z|+C(1+\log(R+s_+))^2.
 \tag{15}
$$

Indeed the quadratic term gives $-qz^2/2$ plus a linear term and a constant because $\ell$ is bounded. In the logarithmic term $-qz\log(R+s_+)$ is bounded above by $qz^2/4+q\log^2(R+s_+)$. The imaginary part of $\ell$ contributes at most $C\log(R+s_+)$.

Combining (13) and (15) gives a holomorphic $M_R$ with the bound

$$
 |M_R(\lambda)|\le C\|f\|\exp\!\left(C(1+\log R)^2+C\min(R,1/q)\right)
 \tag{16}
$$

throughout the rectangle, using the value $R$ in the minimum at $q=0$. In fact the supremum of $-qz^2/4+C|z|$ on $|z|\le R/1000$ is at most $C'\min(R,1/q)$. Off the saddle the negative linear tail in (13) absorbs the squared logarithm, and on the saddle $s$ is bounded. The $z$ integral costs at most $C\sqrt R\|f\|$ times the kernel bound. These estimates justify the analytic integrations and continuity to the edges.

For any **fixed** interior value $\lambda_*=\alpha_*-i q_*$, $q_*>0$, the extra Gaussian factor in (15) allows us to discard $R^\theta<|z|\le R/1000$ in (12), $\theta=1/12$, at cost $O(e^{-c R^{2\theta}})\|f\|$. The remaining kernel has a useful factorization. Put

$$
 G_R(\zeta)=-\zeta(\log R+i\pi/2)+\zeta-\zeta^2/2,\qquad
 \ell_*=\log(\gamma\lambda_*),\qquad
 m_R(z)=e^{-i\lambda_*G_R(z+\ell_*)} K_R(\lambda_*,z).
$$

On a neighborhood of $|z|\le2R^\theta$, $m_R$ is holomorphic and on these disks

$$
 m_R(z)\longrightarrow C_*=
 -\frac{d_*\lambda_*^2 X'(a_*)}{4}
        \int_{\mathbb R}e^{i\lambda_* d_*^2 H''(a_*)v^2}\,dv\ne0
 \quad\text{uniformly}.
 \tag{17}
$$

For clarity, (13) controls the off-saddle integral after extraction of $G_R$. By (14) the additional factor grows there by at most $\exp(C(R^{2\theta}+R^\theta\log(R+s_+)))$. On $|s|\le1/2$, use (43) of the Weyl note. The explicit $\zeta$ terms in that equation are exactly $G_R(\zeta)$. For $|\zeta|\le 3R^\theta$ its amplitude and phase errors are respectively
$O((1+\log R+|\zeta|)/R)$ and $O((1+\log R+|\zeta|)^2/R)$, by expanding $\log(2Y)$ in (40). Both tend uniformly to zero. The centered Gaussian estimate after $s=v/\sqrt R$ is still valid at $\lambda_*$ by (13) and the same Taylor expansion at the simple saddle. In particular the quadratic coefficient in the integrand of (17) has strictly negative real part. The integral is nonzero and $X'(a_*)\ne0$, proving (17).

## 5. Propagating the measured smallness

Let $T_R=A_R+M_R$ on the rectangle. By (5) and (6), decreasing $d>0$ if necessary, we have

$$
 \int_{R_0}^\infty e^{dR}\|T_R\|_{L^2(I)}^2\,dR<\infty .
$$

Call $R$ good if $\|T_R\|_{L^2(I)}\le e^{-dR/4}$. The remaining measurable set $\mathcal B$ satisfies $\int_{\mathcal B} e^{dR/2}dR<\infty$. For every sufficiently large good $R$ we claim

$$
 |T_R(\lambda_*)|\le e^{-c_* R}
 \tag{18}
$$

for some fixed $c_*>0$.

To prove it apply the subharmonic maximum principle to $\log|T_R|$ at $\lambda_*$ with harmonic measure on the rectangle. One can first truncate the logarithm below and then let the truncation decrease to $-\infty$. The harmonic measure on each side has bounded density, for example by comparison for nonnegative data on that side with the Poisson integral on its containing half-plane. The upper side $I$ has strictly positive mass $m_*$. By Jensen its contribution is bounded above by

$$
 m_*\log\big(C_*\!'\,\|T_R\|_{L^2(I)}\big)
 \le -m_* d R/4+O(1),
$$

where $C_*'$ is a finite constant depending on harmonic measure. On the lower side (7) and (16) contribute at most $C(1+\log R)^2$ to the positive part of the logarithm for large $R$. On either vertical side the same bound on the integral of its positive part follows since

$$
 \int_0^\delta (CR-cq R^2)_+\,dq=O(1),\qquad
 \int_0^\delta\min(R,1/q)\,dq=O(1+\log R).
$$

This proves (18). By (7) the term $A_R(\lambda_*)$ is already $O(e^{-cR^2})$ there. Hence $M_R(\lambda_*)$ is exponentially small for good $R$.

Now set

$$
 h(z)=f(z)\exp\!\left(-i\lambda_*
         [z^2/2+(\ell_*-1+i\pi/2)z]\right).
$$

We have $e^{b z^2}h\in L^2$ for any $0<b<q_*/2$. Using (12) and (17), take out the constant factor $e^{i\lambda_*G_R(\ell_*)}$, whose modulus and reciprocal grow at most polynomially in $R$. The preceding estimates imply that

$$
 E(s)=\int_{|z|\le e^{\theta s}} h(z)e^{-i\lambda_* s z}m_{e^s}(z)\,dz,\qquad
 \int^\infty e^{d' e^{\theta s}}|E(s)|^2 ds<\infty
 \tag{19}
$$

for some $d'>0$. Indeed for good $R=e^s$ the error from the discarded Gaussian tail is $O(e^{-c R^{2\theta}})$ up to powers of $R$. For $R$ in $\mathcal B$, the crude bound $|E(\log R)|\le C e^{C(1+\log R)^2}$ follows by the Gaussian weight and Cauchy–Schwarz. It is sufficient there because $\mathcal B$ has the stated exponential integrability and $ds=dR/R$.

## 6. Entire-function uniqueness with the moving multiplier

We finish the proof of Theorem 1. Define

$$
 F(w)=\int_{\mathbb R}h(z)e^{-i\lambda_* w z}\,dz .
$$

This is entire, with $|F(w)|+|F'(w)|\le C e^{C|w|^2}$ by $e^{b z^2}h\in L^2$. Unlike the strip case in [the uncertainty analysis](uncertainty.md), the transform need not be bounded on the positive real line of $w$. We use a two-sided local maximum in the iteration.

Write $H=e^{\theta s}$, $\rho=H^{-1/4}$ and $\eta=e^{-2H^{1/4}}$. By (19), for every large real $s$ there is $u\in[s,s+\eta]$ with $|E(u)|\le e^{-d'H/4}$. Otherwise this short interval alone gives an integral tending to infinity. The derivative bound gives $|F(s)-F(u)|\le e^{-H^{1/4}}$ for all sufficiently large $s$. Set

$$
 m=\max\!\left(\sup_{|v-s|\le2\rho,\ v\in\mathbb R}|F(v)|,\
                     e^{-H^{1/4}}\right).
$$

In the two half-disks of radius $\rho$ about $u$, the diameter has bound $m$ and both arcs have bound $B_s=e^{C'(1+s)^2}$ for a suitable $C'$. The harmonic measure of the arc at distance $r\le \rho/2$ from $u$ is at most $C r/\rho$, as in the proof of (U3) of the uncertainty note. Thus for $D=\log(B_s/m)$,

$$
 |F(w)|\le m\exp(C D r/\rho),\qquad |w-u|\le r.
$$

Here $0\le D\le C'(1+s)^2+H^{1/4}$, so taking $r=\rho/(2+2D)$ gives

$$
 |F^{(j)}(u)|\le C m\,j!\,(C_1 H^{1/2})^j .
 \tag{20}
$$

By (17) the Taylor coefficients $b_j$ of $m_{e^u}$ satisfy $|b_0|\ge c$, $|b_j|\le C(2e^{\theta u})^{-j}$. Truncate before degree $K=\lfloor H^{1/3}\rfloor$. The integrated error on $|z|\le e^{\theta u}$ is at most $C\,2^{-K}e^{C(1+s)^2}$ by the Gaussian weight on $h$. Extending the polynomial terms to $\mathbb R$ costs at most $C e^{-cH^2}$. In fact for $|z|\ge e^{\theta u}$ the factor $(|z|/e^{\theta u})^j$ is bounded by $e^{K |z|/H}$, and this growth together with $e^{|\lambda_*|u|z|}$ is absorbed by the quadratic weight. Hence

$$
 E(u)=b_0 F(u)+\sum_{1\le j<K} b_j(i/\lambda_*)^j F^{(j)}(u)
                      +O(e^{-cH^{1/3}}).
$$

By (20) the absolute sum above degree zero is bounded by
$C m\sum_{j\ge1}(C_2 H^{-1/6})^j=o(m)$
since $j!\le K^j$ on the truncated range. We conclude that for all large $s$,

$$
 |F(s)|\le \tfrac12\sup_{|v-s|\le2e^{-\theta s/4},\,v\in\mathbb R}|F(v)|
              + C e^{-c e^{\theta s/4}} .
 \tag{21}
$$

Iterate (21) along all possible choices of points in the displayed neighborhoods for $\lfloor e^{-\theta/4}e^{\theta s/4}/4\rfloor$ steps. Every path stays within $[s-1,s+1]$ since each allowed step there has length at most $2e^{\theta/4}e^{-\theta s/4}$. The final supremum is bounded by $e^{C'(1+s)^2}$ and is multiplied by $2$ to the negative number of steps. The intervening errors form a geometric sum bounded by twice their largest value. It follows that

$$
 |F(s)|\le C e^{-c' e^{\theta s/4}} .
 \tag{22}
$$

For a sufficiently large fixed $K_0$ the function $F(w)e^{-K_0 w^2}$ is bounded on each fixed finite horizontal strip. Choose a strip $0<\operatorname{Im}w<B$ with $B>4\pi/\theta$ and normalize its supremum to at most one. If the function were nonzero, the Jensen and Fatou argument of (U5) in the uncertainty note would give integrability of its negative log-modulus on the positive real axis against $e^{-\pi s/B}ds$. For completeness, the map $\xi=e^{\pi w/B}$ sends this strip to the upper half-plane. Map that half-plane to the disk taking a point where the function is nonzero to the center. The subharmonic mean inequality for the logarithm and Fatou's lemma give the stated boundary integrability since harmonic measure on $\xi\ge1$ has density comparable to $\xi^{-2}d\xi$. Equation (22) contradicts it. Thus $F$ is identically zero. Taking $w=\xi/\lambda_*$ with $\xi$ real and using Fourier uniqueness proves $h=0$, hence $f=0$. $\square$

### 6.1 Positive-measure time sets

For a fixed nonzero $f$, (1) cannot hold with a measurable finite output even on a measurable set of positive measure in $\{t:t\gamma>\kappa-\pi\}$. To see this, restrict to a compact range of positive times and to $\|Y_t\|\le B$ for some finite $B$ while retaining positive measure. Change to $\lambda$ and choose an interior Lebesgue density point $\lambda_0$ of the resulting set. In a sufficiently small interval $I$ around it we still have $\kappa\lambda_+<\beta<1+\pi\lambda_-$. Denote by $E$ the intersection of the set with $I$.

Equations (4) and (5) and the definition of good $R$ now use $L^2(E)$ in place of $L^2(I)$. The kernel decompositions in §§3–4 hold on the whole interval for every $f\in L^2$ and do not use (1). On $I\setminus E$ they give $\log^+|T_R|\le C R$ with $C$ independent of the interior observation point. At $\lambda_*=\lambda_0-iq_*$ with fixed sufficiently small $q_*>0$, harmonic measure of $I\setminus E$ tends to zero as $q_*\downarrow0$. Indeed it is bounded above by the half-plane Poisson integral of its indicator, which tends to zero at a density point. The other three sides have total harmonic measure tending to zero by continuity of the Dirichlet solution at this interior point of the top edge, or by comparing with a continuous boundary function supported away from the point. Thus harmonic measure of $E$ tends to one. Fix $q_*$ so the positive linear contribution $CR$ times the mass of $I\setminus E$ is less than $dR/8$ times the mass of $E$. The Jensen bound in §5 on $E$ and the unchanged estimates on all other sides prove (18). The rest of §§5–6 gives the contradiction. This argument concerns a fixed input. It does not require, or imply, a common null set for all inputs.

## 7. What this says about a fixed angle

At fixed corner coordinates and fixed angular label $y$, the time transformation is

$$
 t(v)=\frac{8\pi G_N}{\rho_y^2}
      \left(\frac1\epsilon-\frac1v\right),
 \qquad \gamma=\hbar\frac{(L+1)^2}{4\pi D},
 \qquad D=(1-\epsilon)/2 .
$$

If $t(v_0)\gamma>\kappa-\pi$, there is a compact positive-length time interval below $t(v_0)$ still above the threshold. The transformation and its Jacobian, and the remaining scalar factors in the second column, are bounded and bounded away from zero on this interval. A finite integrated second component would therefore imply (1) on its interior for almost every $k\ne0$ and spectator fiber. By Theorem 1 every such fiber must vanish. The **single-angle integrated domain** in the conditioned radiative space is then zero. The same conclusion applies to a graph closure because one can pass to a subsequence converging almost everywhere in the parameters and time. The exceptional hyperplane $k=0$ has Lebesgue measure zero.

For the full direct integral over corners at a given $y$, this proves that the column domain vanishes on the part of corner space satisfying the strict inequality. If that part has positive corner measure, the natural column cannot be densely defined on the whole space at this $(y,v_0)$. This differs from proving that a common domain over many angles is zero, which by itself would still permit a dense domain at each angle.

For any fixed $v_0>\epsilon$ and sufficiently large angular cutoff, (46) of the Weyl note holds. Then for every admissible corner configuration the set of $y$ with $t(v_0)\gamma>4$ has positive angular measure by the fixed area constraint. The same holds for every greater upper endpoint. Fubini gives failure of density for a positive measure set of individual angle and upper-endpoint pairs and rules out a nonzero vector with finite natural columns almost everywhere. A positive self-adjoint focusing operator equal to the square of that column on its natural closed form domain would require density. The obstruction concerns that realization of the homogeneous model, before any spectral cap. It does not give a rank statement for the full cosine reconstruction, for a different product prescription or for the rest of the GNS representation.

### When a corner mode already rules out density

Suppose the position distribution includes a real coefficient $u$ of a nonconstant continuous harmonic $g$ with a Gaussian of nonzero variance independent of the other coordinates. Write the log density as $h_0+ug$ and suppose $0<e^{h_0}<\infty$ almost everywhere with finite integral, as in any finite corner truncation. For fixed $y$ with these properties there is a positive-measure patch on which either $g>g(y)+c$ or $g<g(y)-c$ for some $c>0$. On the first patch compare the denominator of (5.1) with the numerator at $y$ as $u\to+\infty$. On the second use $u\to-\infty$. The comparison gives $\rho_y^2\to0$ in the chosen tail for almost every fixed residual configuration. Consequently, for any $v_0>\epsilon$ and any fixed $\gamma>0$, the set of corner coordinates satisfying $t(v_0)\gamma>\kappa-\pi$ has positive measure at almost every $y$.

The preceding non-density conclusion therefore holds at **every** angular resolution of this homogeneous radiative model under the indicated corner assumption. The same proof works for any finite span constant on an initial segment with nonzero endpoint evaluation, using $v_0$ strictly inside that segment. At a small angular resolution this argument excludes density on the whole corner direct integral. It alone would allow surviving vectors supported on other corner configurations. The large-resolution statement in §7 uses the area constraint to exclude even that possibility for a common column.
