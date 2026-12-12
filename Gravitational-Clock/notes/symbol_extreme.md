# The reading scale seen by finite-rank Weyl symbols

The vacuum projector is a useful reference for [arXiv:2611.34924v4 (5.5), (5.11)–(5.14)](https://arxiv.org/pdf/2611.34924v4). It is positive and its Weyl symbol is positive. When we integrate that symbol against the vacuum Wigner probability, where do the **classical** clock readings lie? The scale turns out to be doubly exponential. It controls all other positive contractions of bounded rank, even ones with signed symbols.

The first step is an exact Hilbert–Schmidt identity. The second is an extreme-value calculation for the actual reflected cosines with the Gaussian widths of §4.4. The endpoints of the cosine interval matter in the leading term. We then pass to the full nonlinear reconstruction without replacing it by a quadratic clock. All statements concern the incoming radiation oscillators at a fixed regular corner, uniformly on the positive bands below.

## 1. An exact measure for the error

Use [the direct clock notation](clock-filter.md) and [the standardized variables](symbol_mass.md). Write $M=(L+1)^2$, $N\ge1$, $b=2(N+1)M$, and $s_i=x_i^2+\xi_i^2$. The vacuum Wigner probability is $\mu$ with density $\pi^{-b}e^{-S}$, $S=\sum_{i=1}^b s_i$. Denote by $\mu_{1/2}$ the probability obtained by **halving all variances**, of density $(2/\pi)^b e^{-2S}$. Let $P_\Omega$ be the retained vacuum projector.

If $A$ has finite Hilbert–Schmidt norm and Weyl symbol $f$, then for every measurable set $E$

$$
                 \int_E |f|\,d\mu
           \le\|A\|_{\rm HS}\sqrt{\mu_{1/2}(E)}.                  \tag{SX1}
$$

Indeed in these coordinates Weyl Plancherel says $\|A\|_{\rm HS}^2=(2\pi)^{-b}\int |f|^2dx\,d\xi$. Apply Cauchy–Schwarz to this integral and the square of the density of $\mu$. There is **no exponential dimension factor**. Equivalently the trace test with Wigner density $1_E\,d\mu/(dx\,d\xi)$ has squared Hilbert–Schmidt norm precisely $\mu_{1/2}(E)$. For $A=P_\Omega$ one has

$$
                            f\,d\mu=\mu_{1/2}                       \tag{SX2}
$$

as measures, since the symbol is $2^b e^{-S}$. Testing the complement as well as $E$ makes (SX1) useful on both sides of a transition.

## 2. The angular and radial transition

Write $D=(1-\epsilon)/2$, $A_{\rm area}>0$, $s_A=A_{\rm area}/(4G_N\hbar)$ and $k=\sqrt{M/(4\pi)}$. The first-polarization position variances in $\mu$ are $\sigma_0^2>0$ for the radial constant and $1/(2s_A j)$ for radial frequency $j\ge1$. In each channel the widths agree across angular labels. Both polarizations have the fixed positive zero widths and ordinary positive-frequency widths of [the half-weight theorem](symbol_mass.md). Only the stated first position variances enter the leading term. Let

$$
 \begin{split}
    m&=\log M,\qquad n=\sum_{j=1}^N\frac1j+s_A\sigma_0^2,\qquad
                   \tau^2=\frac{k^2}{4D s_A},\\
    h(n,m)&=\max_{0\le a\le n}\sqrt{2(n+a)(m+n-a)}\\
      &=\begin{cases}
          \sqrt2(n+m/2), & m\le 2n,\\
          2\sqrt{nm}, & m\ge 2n ,
       \end{cases}\qquad H=\tau h(n,m).
 \end{split}                                                      \tag{SX3}
$$

Retaining the exact harmonic sum and the zero width lets us include fixed $N$. The classical clock $U$ is

$$
          U=\frac{\int w(y)\int_\epsilon^1 e^{X_y(v)}dv\,d\Omega}
                        {\int\sqrt w\,d\Omega},\qquad
          X_y(v)=\frac14\int_\epsilon^v s|z'_y(s)|_g^2\,ds ,
$$

with the two-polarization reconstruction (A.44)–(A.47), $0<w_-\le w\le w_+$, $\int w\,d\Omega=A_{\rm area}$. Use fixed units.

**Theorem.** Under $\mu_{1/2}$ as $M\to\infty$, with $N$ arbitrary,

$$
        \frac{\log\log(1+U)}{2H}\longrightarrow1
                          \quad\text{in probability}.             \tag{SX4}
$$

For each fixed $\delta>0$ the probability of deviation greater than $\delta$ is at most $C_\delta (MN)^{-c_\delta}$ for large $M$, with $c_\delta>0$.

**Implication.** Let $A$ be a positive contraction, $p_0=\langle\Omega,A\Omega\rangle$ and $\operatorname{Tr}A^2\le(MN)^{o(1)}$. This includes every bounded-rank sequence. Set $D_R=\log\log(1+R)$ for $R>0$. Then

$$
 \begin{array}{ll}
 D_R\le (1-\delta)2H
   &\Longrightarrow\displaystyle\int_{U\le R}|f|d\mu=o(1),
          \quad\int_{U>R}f_+d\mu\ge p_0-o(1),\\[3pt]
 D_R\ge (1+\delta)2H
   &\Longrightarrow\displaystyle\int_{U>R}|f|d\mu=o(1),
          \quad\int_{U\le R}f_+d\mu\ge p_0-o(1).
 \end{array}                                                       \tag{SX5}
$$

Use (SX1) and $\int f\,d\mu=p_0$. The lower bounds are attained asymptotically by the vacuum projector. Formula (SX4) is about the logarithm of a logarithm. It does not give a small relative error in $U$ itself. For fixed $M$ and growing $N$, terms of order $\log N$ no longer drop out of the numerator. See [the fixed-angle-count calculation](symbol_fixed.md) for that regime.

## 3. Maximum of the reflected Gaussian field

Set $x=\pi r/D\in[0,\pi]$, $r$ the radial coordinate. In law under $\mu_{1/2}$,

$$
     Z(x,y)=Q^1(r,y)/\tau
         =\sqrt{2s_A\sigma_0^2}\,g_0(y)
            +\sum_{j=1}^N\sqrt{2/j}\,g_j(y)\cos(jx) ,              \tag{SX6}
$$

where the $g_j$ are independent standard normal fields of covariance
$\rho(y,y')=\langle u_y,u_{y'}\rangle$ and $u_y$ is the unit harmonic evaluation vector. This follows from the cosine normalizations and the addition theorem. In particular

$$
      \operatorname{Var} Z(x,y)=n+s_A\sigma_0^2
                          +\sum_{j=1}^N\frac{\cos(2jx)}j
                          \le 2n .
$$

We prove

$$
          \frac{\max(-Z)}{h(n,m)}\to1,\qquad
          \frac{\max |Z|}{h(n,m)}\to1
                        \quad\text{in probability}.                \tag{SX7}
$$

### Upper bound by layers

The variance at distance $d$ from the nearer endpoint is at most
$n+\min(n,\log^+(1/d))+C$, with the endpoint value interpreted by continuity. For nonzero distance split the cosine sum at $1/d$ and bound the tail by summation by parts and the geometric series. We use a grid with spacings at most $1/(N W)$ in the radial variable and $1/((L+1)W)$ on the sphere, $W=(2+n+m)^2$. The maximum absolute value on this grid controls the true supremum up to a relative $O(1/W)$. Indeed a degree-$p$ trigonometric polynomial has derivative bounded by $C p$ times its sup norm. Multiply by the $p$th power of the circle variable and use Cauchy's estimate on circles of radius $1/p$, bounding the resulting polynomial of degree $2p$ outside the unit circle by its boundary maximum times the radius to power $2p$. Apply the result to the even radial extension and to great circles. A maximal separated spherical grid has $O(MW^2)$ points by disjoint caps, and take equally spaced radial points.

For $n\to\infty$ assign each point its integer layer $j=\lfloor\min(n,\log^+(1/d))\rfloor$. There are at most $C W^3 e^{m+n-j}$ points in that layer and the variance is at most $n+j+C$. By (SX3),

$$
         h^2/(2(n+j))\ge m+n-j,\qquad
         h^2/(2(n+j))\ge(m+n)/2 .
$$

A fixed fractional increase of $h$ therefore leaves a positive constant times $m+n$ in the exponent of the Gaussian tail after the union bound, absorbing the polynomial factors. If $n$ stays bounded use the exact variance bound $2n$ and $h=2\sqrt{nm}$ for large $m$. Subsequence extraction covers arbitrary paths.

### An angular maximum

For any independent standard normal coefficients in a unit evaluation direction, the maximum on the sphere is at least $(1-o_{\mathbb P}(1))\sqrt{2m}$. Indeed
$\int|\rho(y,y')|^2d\Omega(y')/(4\pi)=1/M$.
Greedily select at least $\lfloor M/(2(1+m)^2)\rfloor$ points with pairwise absolute correlations at most $1/(1+m)$. Each earlier point forbids measure at most $(1+m)^2/M$. Compare with standard normals of common correlation $1/(1+m)$, realized by adding a common normal to suitably rescaled independent ones. The maximum of $q$ independent standard normals is at least $(1-o_{\mathbb P}(1))\sqrt{2\log q}$ by the Gaussian tail lower bound and independence.

Here and below the comparison for centered Gaussians with equal individual variances states that increasing the off-diagonal covariances increases the probability that the maximum is below a given threshold. To verify it, interpolate the covariance matrices linearly. For the expectation of a product of smooth decreasing approximations of the half-line indicators the derivative is half the covariance increment contracted with the expected Hessian, by differentiating the Gaussian density and integrating by parts. The mixed derivatives are nonnegative and the diagonal increments zero. Add a common small multiple of the identity if necessary and take limits.

### A radial maximum on a short interval

For $1\le K<N$ set $b_*=\log(N/K)$. At a fixed angle take just frequencies $K<j\le N$ in (SX6) and call the process $Z_>$. Whenever $b_*\to\infty$ we have

$$
          \max_{1/K\le x\le2/K}(-Z_>(x))
                       \ge(\sqrt2-o_{\mathbb P}(1)) b_* .         \tag{SX8}
$$

On this interval variances are $b_*+O(1)$ and the off-diagonal covariances are at most $\log^+(1/(K|x-x'|))+C$. Both follow by the cosine product identity and geometric partial sums. The $x+x'$ term is bounded uniformly since the distance of that sum from $2\pi\mathbb Z$ is at least $c/K$. Scale each variable by a factor $1+O(1/b_*)$ to make its variance $b_*$. This changes the covariance bound by at most a fixed additive constant.

For clarity fix a branching number $p\ge2$ and $q=2p$. At each step divide the interval into $q$ equal parts and keep parts numbered $0,2,\ldots,2p-2$. Use centers of the final intervals after $J$ steps. Two leaves with $\ell$ shared steps are separated by at least $q^{-\ell-1}/K$. Thus their covariance is at most $(\ell+1)\log q+C$. Use a comparison process with one common normal of variance $\log q+C$ and one independent normal of variance $\log q$ on each edge of this tree, summed on each path. Choose $J=\lfloor(b_*-\log q-C)/\log q\rfloor$, increasing $C$ to be positive. Add independent leaf noise of variance below $\log q$ to match the variances exactly. Off-diagonal covariances of the comparison process dominate the original ones.

Follow the largest of the $p$ increments at each next branch. The selected increments are independent with the law of $\sqrt{\log q}$ times the maximum of $p$ standard normals. The last independent noise and the common term are $o_{\mathbb P}(b_*)$ at fixed $p$. By the law of large numbers the maximum divided by $b_*$ is thus at least $\mathbb E\max_{i\le p} G_i/\sqrt{\log q}-o_{\mathbb P}(1)$ for independent standard normals $G_i$. The comparison above transfers the estimate to the original field. Letting $p$ grow, the constants approach $\sqrt2$ by the Gaussian maximum estimate and uniform integrability from the Gaussian upper tail. Undo the variance normalization to obtain (SX8).


### Combining the two maxima

If $m\ge2n$, use the angular result at $x=0$, with variance exactly $2n$. This gives the whole lower bound. In the remaining case $m<2n$ we have $n\to\infty$. Put $K=\min(N,\lfloor\sqrt M\rfloor)$ and split $Z=Z_\le+Z_>$ at $K$. Then $\log K=m/2+O(1)$. Choose $y_*$ by maximizing $-Z_\le(0,y)$ over the angular set in the previous argument. Its value is at least

$$
            (1-o_{\mathbb P}(1))\,2\sqrt{m(\log K+O(1))}
                     =\sqrt2 m-o_{\mathbb P}(m)
$$

in the lower-bound sense, since $\operatorname{Var}Z_\le(0,y)=2\log K+O(1)$.

This value is retained up to $o_{\mathbb P}(m)$ throughout $[1/K,2/K]$ at the chosen angle. In fact the difference $Z_\le(x,y)-Z_\le(0,y)$ has variance bounded by $C$ on that interval by $1-\cos(jx)\le j^2 x^2/2$. Evaluate at a grid of spacing at most $1/(K(1+m)^2)$ and every candidate angle, before choosing $y_*$. The maximum difference there is $O_{\mathbb P}(\sqrt{m})$ by the Gaussian tail. The derivative bound fills in the grid since the sup norm of $Z_\le$ over the whole radial period and the candidate angles is $O_{\mathbb P}(m)$ by the earlier grid argument with $K$ frequencies.

The high modes at $y_*$ have the original law at a fixed angle by independence. If $\log(N/K)\to\infty$ add (SX8) to get at least

$$
               \sqrt2 m+\sqrt2(n-m/2)-o_{\mathbb P}(n+m)
                    =h(n,m)-o_{\mathbb P}(n+m).
$$

If $\log(N/K)$ stays bounded a single value of the high process on this interval is $O_{\mathbb P}(1)$ and the low modes alone give the required leading term. These two subsequence alternatives prove (SX7). In particular the intermediate regime uses a layer of radial width comparable to $1/\sqrt M$, with the choice of angle made **before** examining its high frequencies.

### A quantitative tail

Both maxima in (SX7) are $\sqrt{2n}$-Lipschitz functions of the finite standard Gaussian coefficient vector by the point variance bound. For a $K_0$-Lipschitz function $F$ of a standard Gaussian vector $G$, a direct estimate is

$$
   \mathbb E\exp(t(F(G)-\mathbb EF(G)))\le
                           \exp(\pi^2 t^2 K_0^2/8).
$$

First smooth by convolution, which preserves the Lipschitz bound. Introduce an independent copy $G'$ and apply Jensen to replace $\mathbb EF$ inside the exponential by $F(G')$. Write the difference as the integral of the derivative of $F(G'\cos u+G\sin u)$ on $[0,\pi/2]$. Jensen on the normalized interval and independence of the standard Gaussian velocity from the position at each $u$ give the bound. Remove smoothing by dominated convergence. Exponential Markov bounds now give tails $2\exp(-c v^2/n)$ at distance $v$ from the mean for the two maxima. As $h^2/n\ge2(m+n)\to\infty$, (SX7) also places their means at $(1+o(1))h$. Each fixed relative deviation in (SX7) has probability at most $C_\delta e^{-c_\delta(m+n)}$.

## 4. From the maximum to the nonlinear clock

Use (4)–(5) of [the energy estimates](clock-filter.md) for the full classical reconstruction. In particular with

$$
  E(y)=\int_0^D \big(
          |(Q^1)'|^2+P_1^2+e^{2Q^1}|(Q^2)'|^2
                               +e^{-2Q^1}P_2^2\big)dr
$$

we have

$$
       \int E\,d\Omega \le C\log(e(N+1)(1+U)),\qquad
       \log(1+U)\le C(1+\sup_y E(y)).                               \tag{SX9}
$$

The first uses the lower focus comparison and the terminal time interval from (C.25)–(C.26). The second follows from the upper flux comparison and the fixed corner bands. All constants are independent of $M,N$.

Let $V=\sup |Q^1|$ and $V_-=\max(-Q^1)$. Outside an event of probability at most $C e^{-c(m+n)}$ all momenta and first spatial derivatives in $E$ are bounded by a fixed polynomial in $MN$. Indeed the widths and inverse widths, the basis suprema and the number of coefficients have polynomial bounds. Impose the bound $MN$ on the absolute value of every standardized Gaussian and use a union bound. Thus

$$
                  \log\log(1+U)\le 2V+C(m+n).                      \tag{SX10}
$$

For the lower bound, take any small fixed $\eta>0$ and restrict to $V_-\ge(1-\eta)H$, $V\le(1+\eta)H$. The complement has probability at most $C_\eta e^{-c_\eta(m+n)}$. The trigonometric derivative estimate at a maximizing point of $-Q^1$ gives a radial interval of length at least $c_\eta/N$ times a spherical cap of area at least $c_\eta/M$ on which $-Q^1\ge(1-2\eta)H$. Use a one-sided interval if necessary. It follows that

$$
       \int e^{-2Q^1}\,dr\,d\Omega
                 \ge \frac{c_\eta}{NM}\exp(2(1-2\eta)H).
$$

Conditionally on this first position field, the independent $P_2$ has point variance at least $c M$ from the radial constant alone. The conditional mean of
$W=\int e^{-2Q^1}P_2^2\,dr\,d\Omega$ is thus at least $c M$ times that integral. The conditional law of $W/\mathbb E(W\mid Q^1)$ is a weighted sum of standard normal squares with weights $p_i\ge0$ summing to one. For $0<z<1$ the lower-tail probability below $z$ is bounded by

$$
              e^{1/2}\prod_i(1+p_i/z)^{-1/2}
                       \le \sqrt{e z} ,
$$

using the negative exponential moment at $1/(2z)$. With $z=e^{-2(m+n)}$, except on a further event of probability at most $\sqrt e\,e^{-m-n}$, we get

$$
                 \log W\ge 2(1-2\eta)H-C_\eta(m+n).
$$

Finally $H/(m+n)\to\infty$ uniformly as $M\to\infty$, by (SX3) and $n\ge1$. In (SX9) the term $1+\log(N+1)$ is negligible compared with $W$. Hence
$\log\log(1+U)\ge2(1-2\eta)H-C'_\eta(m+n)$ on the same event for large $M$. Together with (SX10) and the maximum estimates this proves (SX4) and its tail bound.

The negative maximum uses the **second** polarization and its actual exponential weight, and remains valid at a radial endpoint where the spatial derivative of every cosine vanishes. No uniform approximation to the time derivative near the endpoint, or interchange of Weyl and spectral calculus, is involved.

## 5. Interpretation

The same proof describes the ordinary vacuum Wigner probability $\mu$ itself by multiplying $\tau$ by $\sqrt2$, leaving $m,n$ fixed. Under the rank-one projector test it is (SX2), with the smaller variance, that matters. In particular these two scales are inequivalent even at leading order. All projections and ranks here concern the retained radiation oscillators. An identity extension in the other modes has different rank.

A comparison at bounded rank can rule out a proposed representation of the quantum clock window by a symbol concentrated at low classical readings. This calculation does not show that the physical ordered window has such a representation or that it is nonzero. In particular (SX4) is not the spectral distribution of (5.5).
