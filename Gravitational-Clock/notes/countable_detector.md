# Prescribed probes, all caps and the order of observation

This note complements [the spectral pulse tests](spectral_pulses.md) and [the local-density profile criterion](cap_profiles.md) for [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (5.5), (5.20) and (C.12)–(C.14). The cutoff here is the focusing cap itself. All convergence examples below work along **every real cap** $R\to\infty$, including every integer, on a single fixed Hilbert space.

* For commuting capped clocks, one predetermined entire probe of arbitrarily small bandwidth detects the lost projection exactly by an order limit of the oscillations. In the local-density setting the same probe tested at a countable sequence of deterministic nearly round corners decides whether **some** finite incoming window survives.
* Ordinary strong convergence of a countable list of those probes can miss **complete** loss, even for a scalar local-density profile with finite terminal focus at every density and with the positive corner law of (A.48a). The example works for every prescribed countable list in the class (S2) of the spectral pulse tests.
* Without the local-density restriction one can defeat any countable prescribed list of bounded Borel functions in this strong-convergence test. Every angular terminal focus in the example is a bounded operator.

The examples use cumulative positive squares with the exact time and area weights. They replace the interior fields, so they do not establish a physical clock outcome in (5.48c).

## 1. A fixed probe for scalar and commuting families

Fix $b>0$. Let $F$ be smooth, even and between zero and one, equal for large $|x|$ to

$$
       \frac{1+\sin(\log\log |x|)}2 .
$$

Use any smooth cutoff at small $|x|$. Convolve with an even nonnegative Schwartz kernel $K$ of integral one and Fourier support in $[-b,b]$, for example the normalized square of the inverse Fourier transform of a nonzero even real smooth bump in $[-b/2,b/2]$. Put $f_*=K*F$. The argument of [spectral_pulses.md](spectral_pulses.md), §1, gives an entire extension and

$$
 0\le f_*\le1,\qquad f_*^{(m)}(x)=o(|x|^{-m}),\quad m\ge1 .
 \tag{D1}
$$

Indeed the bounds on $F$ follow by differentiation and those on its convolution follow by splitting the kernel integral at $|x|/2$. Also $f_*(x)-F(x)\to0$ by bounded convergence in the kernel variable. Its positive-tail cluster set is $[0,1]$ and

$$
    \sup_{\lambda\in[c,C]}|f_*(\lambda x)-f_*(x)|\longrightarrow0
           \qquad(x\to\infty,\ 0<c<C<\infty).
 \tag{D2}
$$

The latter follows by integrating the derivative over a bounded logarithmic interval.

Let $0<d_j\le d_{j+1}\le e\,d_j$. This bound holds for any scalar clock at successive integer caps since the exponential of a capped nonnegative number increases by at most a factor $e$. Then

$$
 \inf_N\sup_{j,k\ge N}|f_*(d_j)-f_*(d_k)|
                  =1_{\{\lim d_j=\infty\}} .
 \tag{D3}
$$

If the readings stay finite use continuity. Otherwise for every sequence $x_n\to\infty$ choose the first $j$ with $d_j\ge x_n$. Eventually $x_n\le d_j\le e x_n$ and (D2) applies. This also proves the full cluster assertion.

In any **commuting** joint spectral representation of such positive clocks $D_j$, the lost projection $Q=I-P_{\mathcal M}$ of (C.14) is therefore

$$
         Q=\inf_N\ \sup_{j,k\ge N}
                    |f_*(D_j)-f_*(D_k)| .
 \tag{D4}
$$

These are bounded lattice operations in the abelian von Neumann algebra. The suprema can be taken as increasing limits of finite maxima. The formula follows by (D3) in the joint representation, or on each cyclic summand. It concerns the pointwise oscillation followed by averaging against a state. Taking the norm of an individual difference on that state **before** forming the supremum can give a different answer, as §3 shows.

For a useful ordinary strong-convergence test suppose, on a positive-probability subset of a multiplier representation, that $d_j(h)/c_j$ and $c_j/d_j(h)$ are tight under the conditional probability, with $c_j\to\infty$ deterministic, nondecreasing and $c_{j+1}\le e c_j$. By (D2), $f_*(d_j(h))-f_*(c_j)\to0$ in conditional probability. Thus the restricted multipliers cannot converge strongly. This applies in particular to a common scalar profile $d_j(h)=c_j A/a(h)$ with $0<a(h)<\infty$. In that case ordinary strong convergence of $f_*(D_j)$ is equivalent to finiteness of the limiting scalar $c_j$.

## 2. A test at deterministic corners

Under the hypotheses of [cap_profiles.md](cap_profiles.md), let $F_R(x)$ be the common bounded profile at cap $R$ and

$$
 \begin{gathered}
 d\sigma=d\Omega/(4\pi),\qquad r_0=A/(4\pi),\qquad
 r_h=r_0 e^h/\int e^h d\sigma,\qquad x_h=\log(r_h/r_0),\\
 a(h)=\int\sqrt{r_h}\,d\Omega,\qquad
 \mu_h=(x_h)_*(r_h\,d\Omega/a(h)),\qquad
 d_R(h)=\int F_R\,d\mu_h .
 \end{gathered}
 \tag{D5}
$$

The corner law is the centered mean-free Gaussian with independent positive widths in all nonconstant real harmonics and finite expected squared $H^4$ norm. For integer caps the inequalities $F_j\le F_{j+1}\le e F_j$ pass through weak-* profile limits and hold simultaneously off one null set.

Take the deterministic densities $r_t(y)=r_0(1+t y_3)$ with $t=1/m$, $m=2,3,\ldots$, and the corresponding mean-free $h_t=\log(1+t y_3)-\int\log(1+t y_3)d\sigma$. The pushforward $\mu_{h_t}$ has density

$$
        \frac{2\pi r_0}{t\,a(h_t)} e^{2x}
        1_{[\log(1-t),\log(1+t)]}(x) .
$$

This uses $d\Omega=dy_3\,d\varphi$. It is bounded above and away from zero on this interval for each fixed $t$. By the local integrability test (3) of [cap_profiles.md](cap_profiles.md) and (D3),

$$
 \boxed{\quad
 \text{Some finite incoming window survives}
   \quad\Longleftrightarrow\quad
 \text{for some }m\ge2,\quad f_*(d_j(h_{1/m}))\text{ converges as }j\to\infty .
 \quad}
 \tag{D6}
$$

This uses identification of the common capped limits with the physical forms and cap removal (C.14). Without identification it tests the specified iterated limit. The surviving multiplier has infinite rank under those hypotheses.

Although each selected profile has Gaussian probability zero, (D6) has an operational expression using limits of ordinary bounded matrix elements. At fixed $j$, condition the corner state on $\|h-h_t\|_{C^1}<\eta$, with normalization, and use any unit radiation vector. Each such ball has positive probability. As $\eta\downarrow0$, the expectation of $f_*(D_j)$ tends to $f_*(d_j(h_t))$. Indeed $h_t$ has just two critical poles, so total variation continuity of the pushforwards at $h_t$ follows from [cap_profiles.md](cap_profiles.md), §2. The profile is bounded at this fixed cap. The shrinking neighborhood limit precedes the cap limit. There is no uniform assertion in $j$.

For comparison, a sufficient condition to detect complete loss by ordinary strong nonconvergence on a fixed band is

$$
 \int_{-2n}^{2n} F_j(x)dx\le C\int_{-\eta}^{\eta} F_j(x)dx
 \tag{D7}
$$

for all large $j$, with $n,\eta>0$ such that the event $\|h\|_\infty\le n$, $[-\eta,\eta]\subset\operatorname{int}(\operatorname{ran}x_h)$ has positive probability. Indeed at complete loss $c_j=\int_{-\eta}^{\eta} F_j dx\to\infty$. On this event $\mu_h$ dominates a positive, $h$-dependent multiple of Lebesgue measure on $[-\eta,\eta]$, by the arc argument of [cap_profiles.md](cap_profiles.md), §4. Thus $c_j/d_j(h)$ is tight. The bounded density in expectation on $\{\|h\|_\infty\le n\}$ from the same argument gives $\mathbb E[1_{\{\|h\|_\infty\le n\}}d_j(h)]\le C_n\int_{-2n}^{2n} F_j$. This proves the other tightness bound under (D7). A uniform upper and lower bound on the **corner density itself** on a band does not give (D7).

## 3. A scalar focus depending only on local density

Let $f_1,f_2,\ldots$ be any prescribed countable list of bounded Borel functions satisfying (D2), with $f_i$ in place of $f_*$. This includes all functions in the class of (D1). We construct one example with (D5), with $d_R(h)\uparrow\infty$ almost surely, yet with **all** $f_i(d_R)$ converging strongly to scalar multipliers as $R\to\infty$. The same conclusion holds upon restricting to any positive-probability corner band. The functions $f_i$ need not have limits at infinity.

Fix a smooth nonnegative bump $g$ supported inside $(\epsilon,1)$ with squared integral one and put

$$
  u(v)=\int_\epsilon^v g(w)^2dw,\qquad
  A_R(n)=\int_\epsilon^1 e^{\min(nu(v),R)}dv,\qquad
  A_\infty(n)=\int_\epsilon^1 e^{nu(v)}dv .
$$

The final plateau of $u=1$ has positive length. For $n\ge1$,

$$
 \theta_n(R)=\frac{A_R(n)-\Delta}{A_\infty(n)-\Delta}
    \in[0,1],\qquad
 \theta_n(R)=1\ \text{if }R\ge n,\qquad
 \theta_n(R)\le C e^{R-n}.
 \tag{D8}
$$

This follows from $A_\infty(n)-\Delta\ge c e^n$ and $A_R(n)\le\Delta e^R$. Put $\Delta=1-\epsilon$ as throughout.

By diagonal selection on the bounded disks of values choose $C_s>0$, $C_{s+1}\ge2C_s$, with $f_i(C_s)\to c_i$ for every $i$. At stage $s=1,2,\ldots$ divide $[0,s]$ into $s^2$ intervals of length $1/s$, in order from high $x$ down to zero. Use a single index $q=1,2,\ldots$ for the resulting sequence of bins $J_q$ ordered first by stage, then as just described. Put $s(q)=s$ and $w_q=\int_{J_q} e^{-x}dx$. In each stage $\sum w_q\le1$.

In bin $q$ choose an integer $n_q>n_{q-1}$, starting with $n_0=0$, so large that

$$
   C C_{s(q)} w_q e^{n_{q-1}-n_q}\le 2^{-q},\qquad
   l_q=\frac{C_{s(q)} w_q}{A_\infty(n_q)-\Delta}
$$

is small enough to fit a compact nowhere dense set $K_q$ of length $l_q$ in the interior of $J_q$ disjoint from all earlier such sets. The constant $C$ is the one in (D8). The finite union of previous sets is closed nowhere dense, so an open interval is available, and $l_q$ can be made arbitrarily small. A closed positive-measure Cantor set of the specified length is obtained by deleting middle gaps of the required total length inside a slightly larger closed interval. Fix those choices once and for all.

Let $n(x)=n_q$ on $K_q$, zero elsewhere. The scalar cumulative focus and profile are

$$
  X(x,v)=n(x)u(v),\qquad
  F_R(x)=\Delta+\sum_q
        C_{s(q)}w_q\,\theta_{n_q}(R)\frac{1_{K_q}(x)}{l_q}.
 \tag{D9}
$$

Every $x$ has finite terminal $X(x,1)$ since the sets are disjoint. The time derivative in the first velocity square is implemented by $2\sqrt{n(x)}g(v)/\sqrt v$, with zero second velocity. This uses exactly the factor $v/4$ in (4.16). The focus can act as a scalar on every active and spectator radiation space. The formula for $F_R$ is the integral of the capped exponential and lies between $\Delta$ and $\Delta e^R$. There is no separate angular or nonlocal corner dependence.

One can obtain these profiles as the fixed-cap limits of finite smooth comparison functions of $x$. For the first $m$ sets choose disjoint open neighborhoods with total excess length less than $2^{-m}$. Use smooth cutoffs equal to one on the sets, supported in the respective neighborhoods, to replace each indicator in $\sqrt{n(x)}$ and then square the sum. These smooth approximations converge almost everywhere to $n$ by summability of the excess lengths. At each fixed cap bounded convergence gives weak-* convergence of the profiles. The construction is a comparison with the stated dependence on density, without asserting a reconstruction by the fields of (A.44).

### How the caps are seen at random corners

For the corner law in §2 write $M_h=\max_y x_h(y)$. Then $0<M_h<\infty$ almost surely by area normalization and nonconstancy. Its distribution has no atoms. To see this condition on all harmonics except the three dipoles, writing $h=h_0+d\cdot y$ with a nondegenerate Gaussian $d\in\mathbb R^3$. The maximum of $h$ is Lipschitz in $d$. Wherever differentiable its gradient equals every maximizing $y$, by the supporting affine functions, and hence has norm one. The gradient of $\log\int e^h d\sigma$ is a positive weighted average of the entire sphere, of norm strictly less than one. Thus $M_h$ has nonzero gradient almost everywhere in $d$ by Rademacher's theorem. A level set of positive measure would have a density point of differentiability where the gradient must be zero, a contradiction.

Integrate (D9) in (D5). At any corner with $M_h>0$ there is a compact interval $I$ of positive length inside $(0,M_h)$ with $\mu_h\ge c_h dx$ there. This follows by joining values below and above the interval by a smooth arc and thickening it to a strip, as in [cap_profiles.md](cap_profiles.md), §4. In every sufficiently late completed stage $s$ the bins contained in $I$ give a contribution at least

$$
              c_h C_s\sum_{J_q\subset I,\ s(q)=s} w_q
                    \ge c'_h C_s .
 \tag{D10}
$$

Thus $d_R(h)\to\infty$ almost surely.

For upper estimates use the fixed band $B_m=\{\|h\|_\infty\le m\}$. There is a constant $C_m$ with

$$
       \mathbb E[1_{B_m}\mu_h(K)]\le C_m |K|
                  \quad\text{for all Borel }K .
 \tag{D11}
$$

Indeed at fixed $y$, vary the dipole coefficient in direction $z\mapsto y\cdot z$, conditioning on its complement. Its conditional Gaussian density has a uniform finite upper bound since the three-dimensional covariance is nondegenerate. On the band, $x_h(y)$ has derivative $\int(1-y\cdot z)r_h(z)d\Omega(z)/A\ge e^{-2m}$ in this coordinate, and the weight in (D5) is bounded above. Change variables and integrate over $y$. A completed stage therefore contributes in restricted expectation at most $C_m C_s$.

Now fix any sequence of real caps tending to infinity and for each cap let $q$ be the first index with $n_q>R$. Write $s=s(q)$ and $z_R=\inf J_q$. All earlier bins are complete. All bins after $q$ contribute in restricted expectation at most $C_m\sum_{i>q}2^{-i}$ by (D8) and the gap choices. Bin $q$ may be partially active. The full clock divided by $C_s$ is bounded in restricted expectation, using geometric growth of $C_s$ and (D11). The clock with the completed and partial bins of stage $s$ omitted is bounded in restricted expectation after division by $C_{s-1}$.

Pass to a subsequence with $z_R\to z\in[0,\infty]$. Almost surely $M_h\ne z$. If $M_h<z$, no completed or partial bin of stage $s$ contributes eventually, since its support is above $z_R$. The preceding stage gives a positive lower multiple of $C_{s-1}$ by (D10). If $M_h>z$, take an interval inside $(z,M_h)$ in (D10). Its bins at stage $s$ are complete eventually because the current bin has length $1/s$. They give a positive lower multiple of $C_s$.

In the first case the ratio to $C_{s-1}$ and its inverse are tight on that event. In the second case the same holds with $C_s$. Indeed the upper estimates follow by Markov on each $B_m$ and exhaustion by these bands. In the first case the probability of failure of the eventual omission tends to zero. For the lower estimates the pointwise eventual positive lower bounds suffice. Now (D2) gives $f_i(d_R(h))\to c_i$ in probability along the chosen subsequence on both events. Every original sequence has such a further subsequence with the same constants, proving convergence in probability as $R\to\infty$. Uniform boundedness gives strong convergence of the multipliers, also tensored with radiation identity, by first testing bounded functions and then by density.

Thus even the single fixed probe in §1 can converge strongly while its pointwise oscillation projection is identity. This is consistent with (D6), which fixes a corner first by a separate limit. It also illustrates that a uniform bound on $r_h$ and $1/r_h$ in a selected corner band is different from the relative profile bound (D7).

## 4. Any countable list of bounded Borel probes without the local-density restriction

We now allow a separate multiplication variable in the focus, keeping a constant corner radius $b_0>0$. Use $H=L^2([0,1]^2,dw\,dt)$ with coordinates $w,t$. Normalized angular area is uniform in $z=(1+y_3)/2$. The clock multiplier is $b_0$ times the integral in normalized angular measure and $dv$. Write $C_0=\Delta b_0$, $\eta_0=0$.

Let $f_i$ be any prescribed countable list of bounded complex Borel functions. Choose common Lebesgue points $C_s>C_{s-1}+3$ of all $f_i$ and $|f_i|^2$ along which $f_i(C_s)\to c_i$ simultaneously, by full measure and diagonal extraction. Choose $0<\eta_s\le1$ decreasing for $s\ge1$ so that

$$
         \frac1{4\eta_s}\int_{C_s-2\eta_s}^{C_s+2\eta_s}
                  |f_i(x)-f_i(C_s)|^2dx\le1/s,\qquad i\le s .
 \tag{D12}
$$

The small extra continuous variation ensures that no continuity of $f_i$ at the selected values is required. Set $d_s(t)=C_s-C_{s-1}+(\eta_s-\eta_{s-1})t>0$.

At stage $s$, partition the $w$ interval into $s$ sets of equal measure, with any fixed convention at endpoints. Order the pairs of stage and set by increasing stage and then by set index. Write $q$ for this single index, $s(q)$ for its stage and $I_q$ for its set. As in (D8) choose increasing positive integers $n_q$, starting after $n_0=0$, with gaps large enough that

$$
 \begin{gathered}
 C(\|d_s\|_\infty+\|d_s'\|_\infty)e^{n_{q-1}-n_q}
       \le2^{-q-5}\eta_s,\qquad s=s(q),\\
 \beta_q(t)=\frac{d_s(t)}{b_0(A_\infty(n_q)-\Delta)},\qquad
                  \|\beta_q\|_\infty\le2^{-q-1}.
 \end{gathered}
$$

Place disjoint angular intervals $J_q$ in the $z$ variable of lengths $\|\beta_q\|_\infty$. Let $J_q(t)$ be the initial subinterval of length $\beta_q(t)$. Take the focusing multiplier

$$
           X(y,v;w,t)=\sum_q n_q u(v)1_{I_q}(w)1_{J_q(t)}(z).
$$

At each angle at most one term can occur. Its terminal value is a bounded positive operator, and its time dependence is again a cumulative square as in §3. Direct angular integration gives

$$
       D_R(w,t)=C_0+\sum_q 1_{I_q}(w)d_{s(q)}(t)\theta_{n_q}(R).
 \tag{D13}
$$

All capped operators are bounded, since the angular intervals are disjoint and the exponential is capped.

At any real $R$ let $q$ be the first incomplete index and $s=s(q)$. Every earlier stage is complete, so $D_R\ge C_{s-1}$ and the limiting form domain is zero. Discard just $I_q$ in $w$, of measure $1/s$. For every remaining $w$, either its own stage-$s$ bin has already completed or it has not yet been reached. In the two cases set $r=s$ or $r=s-1$ respectively. Then, ignoring the first stage,

$$
       D_R(w,t)=C_r+\eta_r t+\text{an affine remainder in }t .
$$

The sum of the sup norm and derivative norm of this remainder is bounded by $\sum_{i>q}2^{-i-5}\eta_{s(i)}\le\eta_r/16$ by the gap choice. Its slope after adding $\eta_r t$ is therefore at least $15\eta_r/16$ and the image is inside $[C_r-2\eta_r,C_r+2\eta_r]$. At fixed such $w$, changing variables from $t$ to the reading in (D12) gives

$$
    \int_0^1|f_i(D_R(w,t))-f_i(C_r)|^2dt\le 5/r\qquad(i\le r).
$$

Since $f_i$ are bounded and the discarded $w$ set has vanishing measure, $f_i(D_R)\to c_i$ in $L^2$ of the probability space. This yields strong convergence as multiplication operators, for every fixed $i$ along the whole cap limit.

This last example retains the finite terminal condition at each angle and the time and area factors. Its additional variables $w,t$ do not have the local-density meaning of (D5). Both comparisons keep the countable list fixed before choosing the focus. A new probe chosen afterwards can still exhibit complete oscillation as in [spectral_pulses.md](spectral_pulses.md), §1.
