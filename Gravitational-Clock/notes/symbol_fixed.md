# The classical clock under a Gaussian law at fixed angular resolution

Let the angular resolution be fixed and let the reflected radial cosine cutoff tend to infinity. We determine the leading exponent of the nonlinear classical clock of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (5.13), (A.44)–(A.47). The Gaussian law includes both the ordinary vacuum Wigner probability and the law obtained by halving every variance. The result concerns a classical sample before ordering. In particular the halved law occurs by multiplying the vacuum Wigner probability by the vacuum projector symbol. It is not the Wigner law of a state with both quantum uncertainties reduced.

## 1. Statement

Use the coordinates, orthonormal cosines and angular harmonics in [the classical energy estimate](clock-filter.md), §§1–2, with

$$
        D=(1-\epsilon)/2,\quad L\ge0,\quad M=(L+1)^2,\quad
        k^2=M/(4\pi),\quad s_A=A/(4G_N\hbar).
$$

Hold $0<\epsilon<1$, $A,G_N,\hbar>0$ and $L$ fixed. Use the centered independent Gaussians with the variances following (4.18), multiplied by a fixed $\alpha>0$. Thus for $n\ge1$ both polarizations have

$$
       \operatorname{Var} q_{n\ell m}=\frac{\alpha}{2s_A n},\qquad
       \operatorname{Var} p_{n\ell m}=\frac{\alpha\hbar^2s_A n}2 .
 \tag{SF1}
$$

Use fixed finite positive variances for the finitely many $n=0$ entries. Take nested cutoffs of one sequence of coefficients. Write $U_N$ for the reading at any regular corner in a fixed band $0<w_-\le w(y)=\rho_S^2(y)\le w_+<\infty$ of total area $A$. Use fixed units for the logarithms.

Put

$$
      \tau^2=\frac{\alpha k^2}{2D s_A},\qquad
      F_\tau(\beta)=
         \begin{cases}
            \beta^2\tau^2/2, &\beta\tau\le\sqrt2,\\
            \sqrt2\,\beta\tau-1,&\beta\tau\ge\sqrt2
         \end{cases}
                \qquad(\beta\ge0).
$$

Then almost surely,

$$
             \lim_{N\to\infty}
                 \frac{\log\log(1+U_N)}{\log N}
                                  = 2+F_\tau(2) .
 \tag{SF2}
$$

The convergence is uniform over the corner band. In fact for the terminal classical focus $X_{N,y}$,

$$
             \frac{\log(1+X_{N,y})}{\log N}\longrightarrow 2+F_\tau(2)
 \tag{SF3}
$$

uniformly in angle and on that band, almost surely. For halved variances $\alpha=1/2$ and $\tau^2=k^2/(4D s_A)$. In particular if $R_N$ satisfies $\log(1+R_N)=N^{q+o(1)}$, the probability of $U_N\le R_N$ tends to zero for $q<2+F_\tau(2)$ and to one for $q>2+F_\tau(2)$. No assertion at equality follows from the leading exponent.

Here is the link to the original reconstruction. With initial data $Q^\gamma,P_\gamma$ and radial derivative denoted by a prime, define

$$
 E_N(y)=\int_0^D\left(
       |(Q^1)'|^2+P_1^2+e^{2Q^1}|(Q^2)'|^2+e^{-2Q^1}P_2^2
                                      \right)\,dr .
$$

The two-sided energy comparison and the terminal-interval estimate in (4)–(5) of [the classical energy estimate](clock-filter.md) give

$$
 \begin{split}
         c E_N(y)&\le X_{N,y}\le C E_N(y),\\
    \frac{c}{N+1}\exp(c\inf_y E_N(y))
            &\le U_N\le C\exp(C\sup_y E_N(y)).
 \end{split}
 \tag{SF4}
$$

All constants may depend on the fixed data and the corner band but are independent of $N$ and the profile in the band. Thus it suffices to compute the exponent of this energy. In particular a large terminal value does not by itself supply the required lower bound for a time integral. The first inequality for $U_N$ uses the genuine terminal-interval estimate.

## 2. Exponential integrals of a cosine field

Write $x=\pi r/D\in[0,\pi]$ and $Q_N(x,y)=Q^1(r,y)$. For each fixed angle $y$, by the addition theorem the field has the form

$$
      Q_N(x,y)=G_0(y)+\sqrt{2}\tau
                           \sum_{n=1}^N g_n(y)\cos(nx)/\sqrt n ,
 \tag{SF5}
$$

with $g_n(y)$ independent standard real normals in $n$, independent of $G_0(y)$ of bounded variance. The angular functions have degree at most the fixed $L$. For an interval $J$ write

$$
                      Z_N(J,y)=\int_J e^{\beta Q_N(x,y)}\,dx .
$$

For each fixed $\beta>0$, almost surely,

$$
 \begin{split}
   \limsup_N\ \sup_y\frac{\log Z_N([0,\pi],y)}{\log N}
                                                &\le F_\tau(\beta),\\
   \liminf_N\ \inf_y\frac{\log Z_N(J_0,y)}{\log N}
                                                &\ge F_\tau(\beta),
                   \qquad J_0=[\pi/4,3\pi/4].
 \end{split}
 \tag{SF6}
$$

Both statements hold also with $-Q_N$. We prove them directly, including the possible doubling of pointwise variance at the two ends.

**Uniform elementary estimates.** Almost surely, for all sufficiently large $N$,

$$
 \begin{split}
    \|Q_N\|_\infty+\|\nabla_y Q_N\|_\infty&\le C\log N,\\
 \sum_{\gamma=1}^2\big(\|(Q^\gamma)'\|_\infty+\|P_\gamma\|_\infty\big)
                                                   &\le C N\sqrt{\log N},\\
    \sup_{H\le N\le2H}\|Q_N-Q_H\|_\infty&\le C\sqrt{\log H}
                                             \quad(H\text{ dyadic}).
 \end{split}
 \tag{SF7}
$$

For the first two bounds the variances at a point of each angular coefficient are respectively $O(\log N)$ and $O(N^2)$. A radial grid of $C_0 N^2$ points on the full period bounds the supremum of each trigonometric polynomial by twice its grid maximum. Indeed each Fourier coefficient is bounded by the supremum and differentiating the series gives a derivative bound $C N^2$ times the supremum. Apply Gaussian tails, a union bound and summability in $N$ for a sufficiently large fixed multiplier. The same proof for the last line uses the $O(1)$ variance of every coefficient increment over the dyadic block and a union over its $O(H)$ cutoffs. The finitely many angular harmonics and their derivatives are bounded, giving the estimates on the sphere. This reasoning needs no independence between different grid values.

For $x\in[0,\pi]$ write $d(x)=\min(x,\pi-x)$. The variance bound with the correct leading coefficient is

$$
 \operatorname{Var}Q_N(x,y)
       \le \tau^2\big(\log N+\log^+(1/(d(x)+N^{-1}))\big)+C .
 \tag{SF8}
$$

Indeed use $2\cos^2(nx)=1+\cos(2nx)$ and the bound on $\sum_{n\le N}\cos(nu)/n$ obtained by summing absolutely to the reciprocal distance from $2\pi\mathbb Z$, then using summation by parts and the finite geometric sum. On each closed interior band this gives $\operatorname{Var}Q_N=\tau^2\log N+O(1)$ uniformly. On $J_0$ one also has

$$
   \operatorname{Cov}(Q_N(x,y),Q_N(x',y))
         \le \tau^2\log^+(1/|x-x'|)+C
                         \qquad(x\ne x'),
 \tag{SF9}
$$

because $x+x'$ stays away from $2\pi\mathbb Z$.

**Upper bound.** For dyadic $N$ take a uniform grid $x_j$ with $m=\lceil N\log^2 N\rceil$ subintervals. On the event in (SF7) the integral is at most a fixed constant times $m^{-1}\sum_j e^{\beta Q_N(x_j,y)}$, by the radial derivative bound. Put

$$
                a=\min(1,\sqrt2/(\beta\tau)),\qquad
                \gamma=a^2\beta^2\tau^2/2\le1 .
$$

By subadditivity of the power $a$ and (SF8),

$$
    \mathbb E\!\left(m^{-1}\sum_j e^{\beta Q_N(x_j,y)}\right)^a
     \le C m^{-a} N^\gamma
                        \sum_j (d(x_j)+N^{-1})^{-\gamma}
     \le N^{1-a+\gamma+o(1)} .
 \tag{SF10}
$$

For the last estimate the endpoint sum is at most $C m(1+\log N)$ by comparison with the integral plus the two endpoint terms. The variance increase therefore contributes at most logarithmic factors. The exponent $1-a+\gamma$ is $a F_\tau(\beta)$ in both regimes. For every fixed $\delta>0$ Markov's inequality bounds the probability of the grid sum exceeding $N^{F_\tau(\beta)+\delta}$ by $N^{-a\delta+o(1)}$. This is summable over dyadic $N$ even after taking a union over an angular net of mesh $(\log N)^{-2}$ of cardinal $O((\log N)^4)$. By (SF7), the logarithm of each integral changes by at most $O(1/\log N)$ from this net to the full sphere. The last line of (SF7) then extends the dyadic result to every $N$ with loss $o(\log N)$ in the logarithm. Use a countable sequence $\delta\downarrow0$ to obtain the first half of (SF6).

## 3. A lower bound using separated interior points

Fix an integer $K\ge4$, let $b=\lfloor K/2\rfloor$ and $m=\lfloor\log_K N\rfloor$. Inside a fixed interval of length one centered at $\pi/2$, subdivide into $K$ equal intervals and keep those numbered $0,2,\ldots,2b-2$ starting at zero. Repeat inside each retained piece to depth $m$. The $b^m$ final centers give points $x_i$ in $J_0$. If two leaves have $p$ initial digits in common before differing, their centers are separated by at least $K^{-(p+1)}$. In particular the final centers have spacing at least $N^{-1}$.

Write $X_i=Q_N(x_i,y)$ at fixed $y$. On the same tree define $Y_i$ by summing independent centered normal increments of variance $\tau^2\log K$ over the edges from the root to leaf $i$, using the same increment on a shared edge. Equations (SF8)–(SF9), with the interior variance equality, give

$$
        \mathbb E(X_i-X_j)^2
             \ge \mathbb E(Y_i-Y_j)^2-C(1+\log K),
                \qquad \mathbb E(Y_i-Y_j)^2=2\tau^2(m-p)\log K
 \tag{SF11}
$$

for distinct leaves. Consequently

$$
    \mathbb E\log\sum_i e^{\beta X_i}
       \ \ge\ \mathbb E\log\sum_i e^{\beta Y_i}-C_\beta(1+\log K).
 \tag{SF12}
$$

To see this, interpolate by the independent combination $\sqrt{s}X+\sqrt{1-s}Y$. Differentiation and Gaussian integration by parts give the derivative of the expected log sum as

$$
 \frac{\beta^2}{4}\mathbb E\sum_{i,j}w_i w_j
   \left(\mathbb E(X_i-X_j)^2-\mathbb E(Y_i-Y_j)^2\right)
$$

where $w_i$ are the normalized exponential weights at $s$. This follows also for degenerate covariance matrices by writing both vectors as linear images of independent normals. Since the weights sum to one, (SF11) gives (SF12).

For $g_1,\ldots,g_b$ independent standard normals define

$$
                H_K=\mathbb E\log\sum_{l=1}^b
                                  e^{\beta\tau\sqrt{\log K}g_l}.
$$

Then $\mathbb E\log\sum_i e^{\beta Y_i}\ge m H_K$. Indeed at the first branch write the sum as the sum of first-edge exponentials times the respective subtree sums. Factor out the sum of first-edge exponentials and use concavity of the logarithm on the remaining weighted mean. The weights depend only on the first edges, so the expected weighted mean of the subtree log sums equals the expected log sum of one subtree. Induction proves the assertion.

One has

$$
 \liminf_{K\to\infty} H_K/\log K
    \ge \sup_{0\le u<\sqrt2}
               (1-u^2/2+\beta\tau u)=1+F_\tau(\beta).
 \tag{SF13}
$$

For any fixed such $u$, the number of $g_l$ exceeding $u\sqrt{\log K}$ is binomial with mean $K^{1-u^2/2+o(1)}$, by the one-dimensional Gaussian tail estimate. For a direct lower estimate integrate on an interval of width $1/\sqrt{\log K}$ to the right of the threshold. With probability tending to one the count is at least half its mean by the variance bound. On that event retain those terms alone. On its complement the log sum is at least $\beta\tau\sqrt{\log K}g_1$, whose possible negative expectation costs at most $O(\sqrt{\log K})$. This proves (SF13). No assertion about a second-order term at the meeting of the two regimes is needed.

For completeness the finite Gaussian log sum $W=\log\sum_i e^{\beta X_i}$ satisfies

$$
        \Pr\{W<\mathbb EW-\delta\log N\}\le N^{-c_\beta\delta^2}
 \tag{SF14}
$$

for fixed $\delta>0$ and large $N$, uniformly in $y$ and the number of centers. As a function of independent standard normals its gradient norm is bounded by $\beta\max_i\sqrt{\operatorname{Var} X_i}\le C_\beta\sqrt{\log N}$, since the gradient is a weighted mean of the linear coefficient vectors times $\beta$. Here is an elementary concentration argument. For a smooth function $w$ of gradient norm bounded by $H$ and independent standard Gaussian vectors $G,G'$, Jensen gives

$$
 \mathbb E e^{t(w(G)-\mathbb E w(G))}
             \le\mathbb E e^{t(w(G)-w(G'))}
             \le\exp(t^2\pi^2 H^2/8).
$$

For the last bound integrate the derivative along $G'\cos a+G\sin a$ from $0$ to $\pi/2$, then apply Jensen with uniform $a$ before taking expectation. At each $a$ the tangent vector is a standard normal independent of the point, so the Gaussian exponential formula applies. Optimizing the exponential Markov estimate gives (SF14).

Now in (SF12) fix $K$ large enough that (SF13) gives $H_K/\log K\ge1+F_\tau(\beta)-\delta$. Then take dyadic $N\to\infty$, so the error in (SF12) is fixed while $m\log K=\log N+O_K(1)$. Apply (SF14) on the same angular nets as in §2. On the intervals of radius $1/(4N)$ about the final centers, contained in $J_0$ for large $N$, the field differs from its center value by $O(\sqrt{\log N})$ by (SF7). The intervals are disjoint. Consequently

$$
         \log Z_N(J_0,y)
             \ge W-\log N-O(\sqrt{\log N})
             \ge \big(F_\tau(\beta)-2\delta-o(1)\big)\log N
$$

almost surely for all sufficiently large dyadic $N$ on the nets. Extension to the whole sphere, intermediate cutoffs and a countable sequence $\delta\downarrow0$ is as in §2. This proves (SF6).

## 4. Restoring the other polarization

The upper energy bound now follows uniformly from (SF6)–(SF7) with both signs at $\beta=2$,

$$
       \sup_y E_N(y)\le N^{2+F_\tau(2)+o(1)}\quad\text{almost surely}.
 \tag{SF15}
$$

For the reverse bound we need the second-polarization derivative on the same small intervals that may carry the mass of $e^{2Q_N}$. A pointwise lower bound on that derivative would be false. Instead we show that for each fixed $0<\delta<1$, almost surely eventually every interval $I$ in a uniform partition of $J_0$ into $N$ intervals satisfies

$$
     \inf_y\frac{1}{|I|}\int_I
               |(Q^2)'(Dx/\pi,y)|^2\,dx\ge N^{2-\delta}.
 \tag{SF16}
$$

Here the prime is still differentiation in $r$, and the length of each interval in the $x$ coordinate is $c_0/N$ with $c_0=\pi/2$.

Fix an integer $m$ for now. On each $I=[x_0,x_0+c_0/N]$ take the averages of $N^{-1}(Q^2)'(Dx/\pi,y)$ on its $m$ equal successive subintervals. Their covariance matrix at a fixed $y$ has smallest eigenvalue bounded below by a positive number depending on $m$ but independent of $N,x_0,y$ for sufficiently large $N$. In fact set

$$
       a_j=(j-\tfrac12)c_0/m,\quad b=c_0/(2m),\quad
       \operatorname{sinc}(u)=\sin(u)/u,\quad \operatorname{sinc}(0)=1 .
$$

Up to the fixed positive factor $2\tau^2(\pi/D)^2$, the covariance entry $(j,l)$ is

$$
 \frac1{N^2}\sum_{n=1}^N n\operatorname{sinc}^2(b n/N)
          \sin(nx_0+a_j n/N)\sin(nx_0+a_l n/N).
$$

Uniformly in $x_0\in J_0$ this tends to

$$
             \tfrac12\int_0^1 u\operatorname{sinc}^2(bu)
                                   \cos((a_j-a_l)u)\,du .
$$

The difference-angle term is a Riemann sum. The sum-angle term tends uniformly to zero by summation by parts, using bounded geometric sums of $e^{2inx_0}$ and smooth bounded amplitudes in $n/N$. The limiting matrix is strictly positive on real vectors, since its quadratic form integrates a positive weight times $|\sum_j v_j e^{ia_j u}|^2$. A zero would give the zero exponential polynomial on the interval and hence $v_j=0$ by the Vandermonde determinant.

Thus the joint Gaussian density at the origin, and everywhere else, is bounded by $C_m$. If the mean square on $I$ of the normalized derivative is at most $4N^{-\delta}$, each subinterval average has absolute value at most $2\sqrt m\,N^{-\delta/2}$ by Cauchy–Schwarz. The probability is at most $C'_m N^{-m\delta/2}$. Use an angular net of mesh $N^{-1}$ with $O(N^2)$ points and a union bound over all $N$ intervals. Take $m$ so large that $m\delta/2>5$ for summability over all cutoffs. The angular gradient of the normalized derivative is bounded by $C\sqrt{\log N}$ eventually by the angular-coefficient argument of (SF7). Moving off the net therefore changes the root mean square by at most $C N^{-1}\sqrt{\log N}=o(N^{-\delta/2})$. This proves (SF16).

Finally $Q_N$ oscillates by at most $C\sqrt{\log N}$ on each $I$ by (SF7). Using (SF16) and the nonnegative second-polarization position term in $E_N(y)$ yields

$$
      E_N(y)\ge \frac D\pi e^{-C\sqrt{\log N}} N^{2-\delta} Z_N(J_0,y)
                                     \qquad(\beta=2).
 \tag{SF17}
$$

Apply (SF6) and let $\delta\downarrow0$ along a countable sequence. Combined with (SF15) and (SF4), this proves (SF2)–(SF3).

The exponent uses the unmodified classical initial value problem. It does not transfer to a spectral exponent for the operator in (5.5). Even the nonnegative density obtained by multiplying the vacuum Wigner probability by the vacuum projector symbol is a weight in a Weyl pairing, with no automatic relation to the state conditioned on a spectral clock reading.

## 5. Finite-rank measurements and the two variance conventions

There is a polynomial tail bound in (SF2)–(SF3). For every fixed $\zeta>0$ the probability of a deviation larger than $\zeta$ at cutoff $N$ is at most $C_\zeta N^{-c_\zeta}$ for some $c_\zeta>0$, uniformly on the corner band. Indeed apply the estimates directly at this $N$ in place of a dyadic one. The first two bounds in (SF7) have arbitrarily large fixed inverse-power error by increasing the constants. Equations (SF10) and (SF14) give inverse-power errors on each angular net after choosing fixed sufficiently small $\delta$ in terms of $\zeta$, and then fixed sufficiently large $K$ in §3. The angular nets cost only logarithmic powers there. In (SF16) take the stated $m$ for this $\delta$, giving the simultaneous inverse-power error over the $N$ intervals and $O(N^2)$ angles. All remaining losses in the exponent are deterministic $o(1)$ on these events. The tail estimate does not require any coupling of different cutoffs.

For a bounded positive contraction $A_N$ on the retained oscillators with Weyl symbol $f_N$, put

$$
     p_0=\langle\Omega,A_N\Omega\rangle,\qquad
         \mu=\mu_1,\qquad
         q_\alpha=2+F_{\sqrt{\alpha k^2/(2D s_A)}}(2).
$$

Here $\mu_\alpha$ is the Gaussian law of (SF1) including the same variance multiplier on the constant modes. The law $\mu$ is the ordinary vacuum Wigner probability. The exact Hilbert–Schmidt comparison (SX1)–(SX2) of [the angular extreme calculation](symbol_extreme.md) is

$$
       \int_E |f_N|\,d\mu\le
             (\operatorname{Tr} A_N^2)^{1/2}\,\mu_{1/2}(E)^{1/2}
 \tag{SF18}
$$

on every measurable set $E$, with $f_N\,d\mu=\mu_{1/2}$ for the vacuum projector. Indeed in standardized coordinates the squared density of $\mu$ multiplied by $(2\pi)^{2(N+1)M}$ is the density of $\mu_{1/2}$, precisely the factor needed by Weyl Plancherel and Cauchy–Schwarz.

Suppose $\operatorname{Tr} A_N^2\le N^{o(1)}$, in particular if the ranks are uniformly bounded. Write $B_R=\log\log(1+R)/\log N$ for $R>0$. For every fixed $\zeta>0$ there is $c>0$ such that

$$
 \begin{array}{lll}
 B_R\le q_{1/2}-\zeta
     &\Longrightarrow \displaystyle\int_{\{U_N\le R\}} |f_N|d\mu=O(N^{-c}),
     &\displaystyle\int_{\{U_N>R\}} (f_N)_+d\mu\ge p_0-O(N^{-c}),\\[5pt]
 B_R\ge q_{1/2}+\zeta
     &\Longrightarrow \displaystyle\int_{\{U_N>R\}} |f_N|d\mu=O(N^{-c}),
     &\displaystyle\int_{\{U_N\le R\}} (f_N)_+d\mu\ge p_0-O(N^{-c}).
 \end{array}
 \tag{SF19}
$$

This follows by (SF18), the polynomial tail estimate and $\int f_N\,d\mu=p_0$. The same errors are $o(p_0)$ if $p_0\ge N^{-o(1)}$. The vacuum projector attains both transitions. These ranks are measured on the retained space, before tensoring with identities on other modes.

Direct probabilities under the ordinary vacuum law change at $q_1>q_{1/2}$. For example if $q_{1/2}<q<q_1$ and $\log R=N^q$, then $\mu\{U_N\le R\}\to0$ while the contribution of that set to the vacuum projector integral tends to one. The two calculations use the same classical reading on the same phase space. It is the weight in the integral that changes.
