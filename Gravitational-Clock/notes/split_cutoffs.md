# A test with two ordinary harmonic resolutions

This is a conditional counterexample criterion for [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (5.48c). It uses a single incoming Gaussian, all the radial cosines, and only ordinary spherical harmonics. It allows the position and momentum **fields** in (A.45b) to approach angular point evaluation at different rates. Every retained variable is a smearing in the original canonical representation (4.14). The larger of the two finite lists still consists of complete canonical pairs. Some variables in that list do not appear in the fields being inserted.

The conclusion is strong. If the four paths below yield the same physical capped clocks at positive rational caps, then under the stated locality, covariance and ordering assumptions **one nonzero finite terminal form vector on a positive-measure set of angles forces an infinite incoming window at a fixed finite reading**. A genuine self-adjoint terminal focus at almost every angle suffices for that last hypothesis. No convergence in mode count at individual angles or separate times, no trial vector for the exponential clock and no comparison between different infinite Gaussian states are needed.

The extra hypothesis is important. V4 uses a common upper angular degree in §4.4. The limit in (C.14) is a limit in a spectral cap on a given family. It does not establish the common mode limits tested here. A companion construction with [one fixed dual angular basis](angular_mixed.md) keeps the numbers of retained coordinates and momenta equal at every step.

## 1. The finite identity

Use normalized surface measure $d\sigma=d\Omega/(4\pi)$ for angular **averages**, and harmonics orthonormal in $d\Omega$ for the canonical pairs. Let $D_k$ project onto angular degrees $0,\ldots,k-1$. At $y$, write $u_k=D_k\delta_y$, $K=k/\sqrt{4\pi}$. By the addition theorem and nesting,

$$
  \|u_k\|^2=K^2,\qquad
  \langle u_k,u_l\rangle=\min(k,l)^2/(4\pi).
 \tag{1}
$$

At each radial resolution $N$ retain the $2(N+1)$ channels of the two polarizations with cosines $0,\ldots,N$. In each channel, evaluate its position field with $D_k$ and its momentum field with $D_l$. The reference Gaussian is centered in these variables and has arbitrary positive widths, equal across angular labels within each channel as in §4.4. The same widths are used throughout.

Set $r_0=A/(4\pi)$ and write $r=r_0e^x$ for the local density. Assume a measurable positive self-adjoint finite focus and the following canonical covariance at each time $v$. With the evaluated data of (A.44)–(A.45b) of the form

$$
           K q',\qquad K p'/(r_0e^{x'})
 \tag{2}
$$

apart from the same fixed constants in both experiments, where $q',p'$ are standard canonical pairs, the prescription on these pairs is the ordinary $X_{N,k}(x',v)$, with identity on spectators. This concerns the chosen domains, products and extensions as well as the symbols. It would follow from using the evaluated fields alone with an ordering and domains covariant under the indicated finite linear changes of variables. The same hypothesis can be imposed directly for the bounded spectral functions. Notice that $p'$ in (2) is the canonical variable **before** division by the local density.

Fix a rational $t>1$ and choose an integer $k$ with $tk$ and $k/t$ both integral. Compare these two experiments:

| Angular counts $(k,l)$ | Position direction $\alpha$ | Momentum direction $\beta$ | Argument $x'$ in (2) |
|---|---|---|---|
| $(k,tk)$ | $u_k/K$ | $u_{tk}/K$ | $x$ |
| $(k,k/t)$ | $u_k/K$ | $t^2 u_{k/t}/K$ | $x+2\log t$ |

In both experiments $q'=q(\alpha)$ and $p'=p(\beta)$ in each channel. Equation (1) gives the **same Gram matrix**

$$
 \begin{pmatrix} \|\alpha\|^2&\langle\alpha,\beta\rangle\\
       \langle\beta,\alpha\rangle&\|\beta\|^2
 \end{pmatrix}
 =\begin{pmatrix}1&1\\1&t^2\end{pmatrix}.
 \tag{3}
$$

In particular $[q',p']=i\hbar$. Both pairs of angular vectors are related by a real orthogonal transformation fixing $\alpha$, extended by identity as needed. This transformation acts on both position and momentum. It preserves the reference vacuum exactly. One may also take $q'=q_1,\ p'=p_1+\sqrt{t^2-1}\,p_2$ in two orthonormal angular directions in each experiment. The active state is generally mixed. Equality of the states is exact and independent of how many radial modes there are.

For any bounded Borel function $f$ let $b_{N,k,l}^f(x)$ be the finite vacuum expectation of $f$ of the focus integrated over $[\epsilon,1]$, at local density $x$. Equations (2)–(3) give

$$
   b_{N,k,k/t}^f(x)=b_{N,k,tk}^f(x+2\log t).
 \tag{4}
$$

The same comparison works for time-dependent bounded tests whenever the integrals exist. The only cases needed below are $f_R(s)=e^{\min(s,R)}$ with positive rational $R$. There is no identification of $f_R$ with the Weyl quantization of a classical capped exponential.

## 2. Passing to the integrated clock

Use the centered $H^4$ corner Gaussian with nonzero variance in each nonconstant mode as in [the profile theorem](cap_profiles.md). Set

$$
 r_h(y)=r_0\frac{e^{h(y)}}{\int e^{h(z)}d\sigma(z)},\quad
 x_h(y)=\log(r_h(y)/r_0),\quad
 a(h)=\int\sqrt{r_h(y)}\,d\Omega(y),\quad \Delta=1-\epsilon .
$$

Allow the full corner or its increasing harmonic truncations $h_j$. Choose two rational multipliers $t_1,t_2>1$ with irrational log ratio, for instance $2,3$. They can be arbitrarily close to one by taking $(d+1)/d,(d+2)/(d+1)$ with $d$ a large even integer. Equality of positive powers would imply $(d+1)^{a+b}=d^a(d+2)^b$, impossible by parity. Take $N_j,k_j\to\infty$ with the four momentum counts $k_j t_i^{\pm1}$ integral. No relation between radial and angular growth is needed.

**Hypothesis on limits.** For each positive rational cap $R$, assume the four sequences of capped clock resolvents at one fixed positive parameter converge weakly to the same physical capped clock resolvent, on the fixed incoming representation. The physical clocks must be given by (5.5) with cap $R$ on one and the same focusing family. The parameter can depend on $R$.

**Claim.** At each cap the time-integrated vacuum profiles on all four paths converge weak-* in $L^\infty(dx)$ to a common **constant** $c_R$, and the physical capped clock is multiplication by $A c_R/a(h)$.

We give details of the passage because two angular directions per channel, including their spectator correlations, now enter the observable. At a fixed cap the time-integrated operator at $y$ acts on at most the two-dimensional angular span of $u_k,u_l$ per channel. Its norm is at most $B_R=\Delta e^R$. Denote the projection onto this angular span by $Q_y$. From (3), for a constant $C_t$ depending only on the fixed ratio,

$$
 Q_y\le C_t\left(|\alpha\rangle\langle\alpha|+|\beta\rangle\langle\beta|\right),
 \qquad
 \left\|\int Q_y\,d\Omega(y)\right\|\le C'_t/k^2 .
 \tag{5}
$$

The integral estimate follows from $\int |u_k\rangle\langle u_k|d\Omega=D_k$ and its analogue for $l$. Repeating the projection on each channel preserves the bound by direct sum. Let $E_y$ project onto at least one particle in these directions, tensored with identity elsewhere. On the sector of at most $m$ particles, $E_y$ is bounded above by the second-quantized number in these directions, so $\|\int E_y d\Omega\|\le m C'_t/k^2$ there. On the full space with its vacuum removed the corresponding estimate **on the projection onto states with all their particles active** is $C'_t/k^2$ on every sector, since $Q_y^{\otimes n}\le Q_y\otimes I^{\otimes(n-1)}$ for $n\ge1$.

For clarity about the output on low input sectors, let $B_y$ denote the local operator with its active vacuum mean subtracted, so $\|B_y\|\le2B_R$ and $(1-E_y)B_y(1-E_y)=0$. For a vector $\psi$ of at most $m$ particles the term $B_y E_y\psi$ is small after integration by (5) and Cauchy–Schwarz. The other term $B_y(1-E_y)\psi$ contains at least one active particle and at most $m$ spectators. On the $n$-particle sector of the output the projection onto this condition is bounded by $(m+1)$ times the active number divided by $n$ for $n\ge1$, since $n\le(m+1)$ times the active count. Its integral is therefore bounded by $(m+1)C'_t/k^2$ on the whole Fock space. By duality and Cauchy–Schwarz, for any scalar $w\in L^2(d\Omega)$,

$$
 \left\|\int w(y) B_y\psi\,d\Omega(y)\right\|
 \le 2B_R\sqrt{C'_t}\,(\sqrt m+\sqrt{m+1})\,k^{-1}
                           \|w\|_2\,\|\psi\| .
 \tag{6}
$$

This includes all output occupations and requires no bounds on a high-particle tail of the local operator.

At almost every fixed corner take $w=r_{h_j}/a(h_j)$, uniformly bounded there. Every subsequential weak-* limit $b_R(x)$ of the bounded profiles gives the scalar clock

$$
             a(h)^{-1}\int r_h(y)b_R(x_h(y))\,d\Omega(y).
 \tag{7}
$$

Indeed the weighted angular laws of $x_{h_j}$ converge in total variation at regular corners, by §2 of [the profile theorem](cap_profiles.md). Equation (6), density and boundedness at the fixed corner give strong convergence of the capped clock there. The resolvents are uniformly bounded over all corners, so they converge strongly on the full space by dominated convergence.

The common weak limit identifies these multipliers. The uniqueness of the bounded profile in §3 of [the profile theorem](cap_profiles.md), or the more general Lemma 2 in [the local identification argument](width_concentration.md), gives equality of the four limiting profiles almost everywhere. This also gives full weak-* convergence by compactness on each bounded ball. Passing (4) to the limit shows that the common profile has periods $2\log t_1,2\log t_2$. Translation continuity in local $L^1$ forces constancy almost everywhere, proving the claim.

## 3. Why the cap constants must eventually stop increasing

Now use the common physical family of §2. For almost every $y,v$ require the focus to act within the incoming space fiberwise in the corner variables, with bounded spectral functions depending on the log-area field $h$ only through $x_h(y)$, as measurable functions of $(y,x_h(y),v)$ with values in bounded operators on the remaining separable space. Explicit angle dependence and arbitrary radiation action are allowed at this step. Operators at earlier cuts are ordered cumulatively in the sense of quadratic forms at almost every angle. Assume order through the terminal cut and a nonzero vector of finite terminal form at each angle in some set of positive measure. The vector may depend on the angle. Order between earlier cuts is required fiberwise. The upper comparison with the terminal form can be on the whole incoming space.

For each positive rational $R$, identification with (7) and the constancy in §2 give

$$
 \int r_h(y)
 \left[\int_\epsilon^1 f_R(X(y,x_h(y),v))\,dv-c_R I\right]\,d\Omega(y)=0
                    \qquad\text{for almost every }h .
 \tag{8}
$$

The integrand in brackets is bounded. Applying [Lemma 2](width_concentration.md) to it and taking a countable intersection yields

$$
       \int_\epsilon^1 f_R(X(y,x,v))\,dv=c_R I
       \qquad\text{for almost every }(y,x),\text{ all such }R.
 \tag{9}
$$

The law of $x_h(y)$ is equivalent to Lebesgue measure, so the result also holds at $x=x_h(y)$. The constant function and rational caps span a uniformly dense space of continuous functions on $[0,\infty]$. Indeed continuous functions are uniformly approximated by ones constant above a large rational cutoff, and piecewise linear interpolation in $e^s$ with knots at rational cut levels gives linear combinations of the caps and one.

Put $z=(v-\epsilon)/\Delta$ and $T_z=I-(I+X)^{-1}$. This is an increasing positive contraction in each fiber by inverse order. Equations (9) give a **common** scalar spectral law for $T_z$ averaged with $dz$ in every good fiber. Apply the [operator quantile theorem](quantile.md). There is one scalar nondecreasing function $\lambda(v)\in[0,\infty]$, independent of angle and density, with

$$
              X(y,x,v)=\lambda(v)I\quad\text{almost everywhere}.
 \tag{10}
$$

For genuine positive self-adjoint operators the value $+\infty$ can occur only on a null set. If $\lambda$ were essentially unbounded, choose a good angle with a nonzero terminal form vector $\psi$. Take good times increasing to $1$ with $\lambda(v)\to\infty$, where (10) holds in almost every corner fiber and the terminal comparison holds. This gives $q_{\rm terminal}[\psi]\ge\lambda(v)\|\psi\|^2$ along the sequence, a contradiction. Thus $M=\operatorname*{ess\,sup}_{v<1}\lambda(v)$ is finite. A possible jump at the very last cut is immaterial to the argument.

Consequently all $c_R$ for $R\ge M$ equal one finite number

$$
             c=\int_\epsilon^1 e^{\lambda(v)}\,dv,\qquad
             \Delta\le c\le \Delta e^M .
$$

By (C.14) the clock on the incoming representation is multiplication by $c A/a(h)$. Its finite-cost vectors are precisely $D(a^{-1/2})$. The maximum of $a$ is $\sqrt{4\pi A}$, by Cauchy–Schwarz, with equality only for constant $h$ modulo null sets. The maximum has zero probability, while every neighborhood of it has positive probability. Thus at fixed $A,G_N,\hbar,\epsilon$ the ranks are

$$
  \operatorname{rank}P_\ell|_{K_A}=
   \begin{cases}
    0,&\ell\le c\sqrt{r_0},\\
    \infty,&\ell>c\sqrt{r_0}.
   \end{cases}
 \tag{11}
$$

Above the threshold, use one normalized corner indicator supported where $a>cA/\ell$ times arbitrary radiation vectors. Under (4.27) and (5.6), any such **fixed finite** threshold contradicts (5.48c). No passage to $\ell\to\infty$ is involved.

## 4. What would falsify the argument as an application to v4?

In the stated class a nonconstant physical cap profile forces at least one of the four ordinary harmonic paths to fail convergence to that physical cap. Unless one path is separately identified, all four might agree on a different, nonphysical limit. This is a direct test on bounded data. There is no automatic invariance under a change in the relative angular resolutions. One elementary comparison illustrates this. In one fixed radial channel take the positive symbol

$$
          Y=\frac{(P_1(y)/r)^2}{1+Q_2(y)^2},
$$

using two different polarizations, so its two ingredients commute. This changes the focusing prescription. In the centered vacuum $Q_2(y)$ and $P_1(y)$ are independent Gaussians with standard deviations $K\sigma$ and $l\tau/\sqrt{4\pi}$ for fixed $\sigma,\tau>0$. At $l=s k$ the limiting law of $Y$ at fixed $r$ is that of

$$
               \frac{s^2\tau^2}{r^2\sigma^2}\,\frac{Z_1^2}{Z_2^2}
$$

for independent standard normal variables, by division of numerator and denominator by $K^2$. It is finite and positive almost surely. The mean of $(1+Y)^{-1}$ and every nontrivial capped exponential expectation distinguish $s=t$ from $s=1/t$. For the latter use strict increase on a set below the cap of positive probability. This example also satisfies the shift identity (4). One can multiply $Y$ by a smooth nonnegative increasing time profile rising from zero to obtain the same distinction for a time integral. All the angular sums converge on smooth classical data. Thus agreement on smooth inputs, even with the full canonical relations, cannot alone supply the common limits in §2. The example tests an inference and does not implement (A.44).
