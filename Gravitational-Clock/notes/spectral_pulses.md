# Where the capped clock loses states

Take the ordered, self-adjoint capped clocks of (C.12)–(C.14) in [v4](https://arxiv.org/pdf/2611.34924v4). This note gives a way of measuring the part lost at cap removal. It uses one bounded smooth function held fixed for all caps. It also gives a return-probability test with one ordinary oscillator pulse. The probability test needs no external ancilla, no commutation of clock readings with that oscillator and no matrix elements of unbounded products.

There are two separate conclusions.

* Loss is exactly the largest persistent variation of certain bounded matrix elements, even restricting to entire functions with arbitrarily low bandwidth and derivatives vanishing at infinity. One such function attains the exact variation on **every** vector of a separable Hilbert space. The two subsequences needed can also be chosen simultaneously.
* One orientation of a finite-mode projection and a single reference trial vector suffice to test whether the trial survives at all, using only probabilities. With the incoming symmetry of [the spectator test](spectators.md) or [the one-mode test](one_pulse.md), a strictly submaximal variation proves an infinite-rank window at some finite reading.

This is an analytic criterion for (5.48c). It does not assume a physical matching principle for all the bounded probes. In particular, §6 explains why replacing their spectral action by direct Weyl quantization of a function of the classical clock can give a wrong conclusion.

## 1. One fixed probe and all vectors

Let $D_j$ be nonnegative self-adjoint operators on a Hilbert space $H$. Suppose for a closed subspace $\mathcal M$, its orthogonal projection $P$, and a nonnegative self-adjoint operator $D$ on $\mathcal M$,

$$
     (1+D_j)^{-1}\ \longrightarrow\ (1+D)^{-1}P
                    \quad\text{strongly}.
 \tag{S1}
$$

Use $Q=I-P$. Take $D_j=\widehat{\bar u}_*(R_j)$ at any prescribed sequence of increasing caps $R_j\to\infty$. Then (S1) is precisely (C.14) at one parameter and $\mathcal M=\overline{D(q)}$ is the closure of the uncapped form domain. In equations containing a function of $D$ we indicate the projection onto $\mathcal M$ explicitly.

Fix $b>0$. Use the class $\mathcal B_b$ of entire functions $f$ with $0\le f(x)\le1$ for real $x$, Fourier support in $[-b,b]$ on the real line in the distributional sense, and

$$
        f^{(m)}(x)=o(|x|^{-m})\quad(|x|\to\infty),\qquad m\ge1 .
 \tag{S2}
$$

All real derivatives are bounded. The functions need not themselves have a limit at infinity.

**Theorem 1.** If $H$ is separable, there is one $f\in\mathcal B_b$ such that for every $c\in[0,1]$ there is a subsequence $j_s(c)$ with

$$
     g(f(D_{j_s(c)}))\longrightarrow g(f(D))P+g(c)Q
                      \quad\text{strongly}                       \tag{S3}
$$

for all continuous complex $g$ on $[0,1]$. We can also arrange that $f$ is arbitrarily small on any given compact interval. For nonseparable $H$ the same statement holds on any prescribed separable set of vectors.

For a scalar sequence $a_j$ write $\operatorname{osc}_j a_j=\lim_{n\to\infty}\sup_{i,j\ge n}|a_i-a_j|$. For vectors use norm in place of absolute value. If $\psi$ is any unit vector and $\delta=\|Q\psi\|^2$, then

$$
 \begin{split}
 \max_{f\in\mathcal B_b}\operatorname{osc}_j
              \langle\psi,f(D_j)\psi\rangle &=\delta,\\
 \max_{f\in\mathcal B_b}\operatorname{osc}_j
              \langle\psi,e^{i\tau f(D_j)}\psi\rangle
                         &=2\sin(|\tau|/2)\,\delta,\\
 \max_{f\in\mathcal B_b}\operatorname{osc}_j
                 e^{i\tau f(D_j)}\psi
                         &=2\sin(|\tau|/2)\sqrt\delta
                    \qquad (|\tau|\le\pi).
 \end{split}                                                       \tag{S4}
$$

To take the maximum, first calculate each oscillation for one fixed function.

### Proof

By polynomial approximation in the bounded resolvent in (S1), for every continuous $h$ on $[0,\infty)$ with a finite limit at infinity,

$$
         h(D_j)\longrightarrow h(D)P+h(\infty)Q
                    \quad\text{strongly}.                         \tag{S5}
$$

The change of variable is $z=(1+x)^{-1}$, with $z=0$ added. Thus for $\phi\in\mathcal M$, the laws in $\phi$ have arbitrarily small tails uniformly for large $j$. Indeed use continuous cutoffs equal to one on growing compact intervals and compactly supported. Truncating a bounded continuous $h$ by those cutoffs proves $h(D_j)\phi\to h(D)\phi$ even when $h(\infty)$ does not exist. For $\xi\in QH$, the spectral mass on every fixed compact interval tends to zero.

For the desired separable set take a countable dense sequence in the closed span of its $Q$ projections and let $\nu_j$ be a positive summable mixture of the corresponding unit-vector laws, giving every member positive weight and with total mass one. Then $\nu_j([0,R])\to0$ for every $R<\infty$. If the projected space is zero, $f=0$ works for (S3). Otherwise choose a sequence $c_s\in[0,1]$ having every point as a subsequential limit. Choose $u_0>10$ as large as desired. Recursively choose

$$
     l_s>e^{s+4}u_{s-1},\qquad
     j_s>j_{s-1},\qquad u_s>l_s,\qquad
       \nu_{j_s}([l_s,u_s])>1-2^{-s}.
$$

Choose the lower endpoint first, then the index by escape, then the upper endpoint by finiteness of each measure.

Make a smooth even function $F$ between zero and one, equal to $c_s$ on $[l_s/2,2u_s]$ and zero up to $2u_0$ on the positive half-line. Interpolate on each gap by a fixed smooth step from zero to one, flat at both ends, applied to the affine rescaling of $\log x$ from that gap onto $[0,1]$. In each gap the length in log coordinates tends to infinity, so $(x\partial_x)^m F=o(1)$ at infinity for each positive $m$. Expanding ordinary derivatives proves (S2) for $F$.

Convolve with a nonnegative even Schwartz kernel $K$ of integral one and Fourier support in $[-b,b]$ as in [the one-mode calculation](one_pulse.md), §3. Then $f=K*F$ is entire and satisfies the bounds on its values and spectrum. For the derivatives split the convolution at $|z|=|x|/2$ in the kernel variable. The inner integral uses (S2) for $F$ uniformly there and the outer uses the rapid decay of $K$. On $[l_s,u_s]$ one has $|f-c_s|\le\int_{|z|\ge l_s/2}K(z)\,dz\to0$. The analogous estimate on the initial compact interval is arbitrarily small by the choice of $u_0$.

Along any subsequence of these indices with $c_s\to c$, the norm of $(g(f(D_{j_s}))-g(c)I)\xi$ tends to zero for each of the selected vectors in $QH$ by its spectral measure and uniform continuity of $g$. Uniform operator norm bounds extend this convergence to their closed span. The assertion on $P$ was already proved, giving (S3).

For each fixed admissible $f$ and bounded continuous function of it, mixed matrix elements between $P\psi$ and $Q\psi$ tend to zero by the strong convergence on $P\psi$, applied also to the conjugate function. On the complementary vector use $0\le f\le1$. For a phase, the arc $e^{i\tau x}$ for $0\le x\le1$ lies in the disk with center $e^{i\tau/2}\cos(\tau/2)$ and radius $\sin(|\tau|/2)$ when $|\tau|\le\pi$. Subtract the center before taking norm bounds. This gives all upper bounds in (S4), and (S3) at $0,1$ attains them. $\square$


## 2. A return probability with one oscillator

Take a separable $H$ as in (4.12). Let $\phi,\phi'$ be orthogonal unit vectors and $E$ any orthogonal projection with $E\phi=\phi$ and $E\phi'=0$. For the application use $\phi=\Omega_A$, $\phi'$ the first excitation in just one mode and $E$ the vacuum projection in that mode, tensored with identity on all others. These require no infinite product of sources. The reflection in (C.20c) for the normalized vector $(|0\rangle-\zeta)/\||0\rangle-\zeta\|$, where $\zeta=(|0\rangle+|1\rangle)/\sqrt2$ in that mode, takes the vacuum to $\zeta$. Thus the test input $w=(\phi+\phi')/\sqrt2$ is prepared by a single finite-mode Schwartz pulse. The proposed bounded measurement at cap $j$ is

$$
 B_j(f)=E f(D_j) E,\qquad
 p_j(f)=|\langle w,e^{i\pi B_j(f)}w\rangle|^2,\qquad
        \Gamma=\sup_{f\in\mathcal B_b}\operatorname{osc}_j p_j(f).
 \tag{S6}
$$

The generator compresses **after** applying the bounded spectral function. The exponential acts on that compressed generator. The implementability of the latter operation is an extra question for proposed physical sources. The following is a statement about spectral measurements.

**Theorem 2.** With $\delta=\|Q\phi\|^2$ one has

$$
     \max\{\delta,\sin^2(\pi\delta/2)\}\le\Gamma\le1-\frac{(1-\delta)^2}{2+4/\pi^2},\qquad
     \Gamma=1\ \Longleftrightarrow\ P\phi=0 .
 \tag{S7}
$$

If $P\phi=0$, a single $f$ attains oscillation one. In particular even if the pulse matrices are measured only up to cap-dependent scalar phases, a strictly submaximal supremum proves survival. By attainment in the case of complete loss, it also suffices to prove $\operatorname{osc}_j p_j(f)<1$ separately for **every** $f$ in this class.

**Proof.** For $0\le B\le I$ annihilating $\phi'$ write $m=\langle\phi,B\phi\rangle$. The spectral measure in $w$ is half the law in $\phi$ plus half a point mass at zero. In particular

$$
     p=|\langle w,e^{i\pi B}w\rangle|^2
         =\left|\frac{1+\langle\phi,e^{i\pi B}\phi\rangle}{2}\right|^2,
     \qquad (1-m)^2/(1+4/\pi^2)\le p\le\cos^2(\pi m/2)\le1-m^2 .
 \tag{S8}
$$

For the upper bound take the modulus inside the spectral average. Since $|(1+e^{i\pi x})/2|=\cos(\pi x/2)$, concavity of cosine on the quadrant gives the first upper estimate. Concavity of sine gives $\sin(\pi m/2)\ge m$. For the lower bound use $Z(x)=(1+e^{i\pi x})/2$ and

$$
      1-x\le \operatorname{Re}Z(x)+(2/\pi)\operatorname{Im}Z(x).
$$

Indeed for $y=1-x$ the difference $\sin^2(\pi y/2)+\sin(\pi y)/\pi-y$ vanishes at both endpoints. Its derivative is $\sin(\pi y/2)[\pi\cos(\pi y/2)-2\sin(\pi y/2)]$, changing sign only from positive to negative inside. Integrate the inequality against the spectral law in $\phi$ and use Cauchy–Schwarz in two dimensions.

For $B_j$, $m_j=\langle\phi,f(D_j)\phi\rangle$. Write $x=\liminf_jm_j$. By (S4), $\limsup_jm_j\le\min(1,x+\delta)$. It follows that

$$
  \operatorname{osc}_j p_j
       \le 1-x^2-\frac{\max(0,1-x-\delta)^2}{1+4/\pi^2}
       \le 1-\frac{(1-\delta)^2}{2+4/\pi^2}.
$$

The last step minimizes the sum of the two squares, or uses Cauchy–Schwarz.

For the lower bound take functions from (S3) with the initial constant on $[0,2u_0]$ changed from zero to $1/2$. This preserves (S3). As $u_0\to\infty$, the resulting $f(D)P$ tend strongly to $P/2$ by dominated convergence. First at fixed $u_0$ take the two subsequences of (S3) at $c=0,1$. The compressed generators there converge strongly to $E(f(D)P+c Q)E$. Then let $u_0$ grow. On $EH$ these latter two operators converge strongly to $(I-R)/2,(I+R)/2$ respectively, for $R=EQE|_{EH}$. Strong limits of these bounded self-adjoint contractions pass through continuous functions. Put $z=\langle\phi,e^{i\pi R/2}\phi\rangle$. In (S8) the inner phase expectations thus approach $i\bar z$ and $iz$, respectively. The difference of the two probabilities approaches

$$
      \operatorname{Im}z
        =\langle\phi,\sin(\pi R/2)\phi\rangle
        \ge \langle\phi,R\phi\rangle=\delta.
$$

Alternatively leave the initial value at zero. As $u_0$ grows, the two generator limits are then $0,R$. Hence one probability approaches one and the other is at most $\cos^2(\pi\delta/2)$ in the limit by (S8). Together the two constructions give the lower bound. If $P\phi=0$, one fixed $f$ from (S3) already gives limits of $m_j$ equal to zero and one, hence both return probabilities one and zero by (S8). $\square$

In fact if $P\phi=0$, along the same subsequences one obtains $\cos^2(\tau c/2)$ at every pulse strength $\tau$ and $c\in[0,1]$. Indeed $B_{j_s(c)}\phi\to c\phi$ and $B_j\phi'=0$. Functional calculus follows by polynomial approximation. At $\tau=\pi$ the complete cluster set is $[0,1]$ even though the cutoff generators are uniformly bounded between zero and one.

## 3. What survives and at which threshold

For the physical capped clock on $K_A$ set $\phi=\Omega_A$. From (S1) and (C.14),

$$
      1-\delta=\|P\phi\|^2
           =\lim_{\ell\to\infty}\|P_\ell\phi\|^2 .
$$

Thus $\Gamma<1$ implies a nonzero window at some finite threshold. Under a commuting operator with no point spectrum on the incoming space, for example the realized corner test in [the spectator note](spectators.md), this gives infinite rank by (5.6). Under the local-density limit hypotheses of [the bounded profile theorem](cap_profiles.md), even one nonzero incoming window has positive Gaussian vacuum probability, since such windows are corner multipliers and the corner vacuum measure is the reference measure. In that class $\Gamma=1$ implies loss of **all** finite incoming windows. Without those hypotheses a vacuum test alone need not decide survival of other vectors.

For a specified $\ell$, let $p>0$ and $d=\lim_j\langle\phi,p(p+D_j)^{-1}\phi\rangle$. Use functional calculus in (S5). Splitting at $\ell$ gives

$$
 d\le \|P_\ell\phi\|^2+
      \frac{p}{p+\ell}\big(1-\delta-\|P_\ell\phi\|^2\big),
 \qquad
 \|P_\ell\phi\|^2\ge d-\frac{p}{\ell}(1-\delta-d)
                                      \quad(\ell>0).
 \tag{S9}
$$

In particular $d>0$ alone suffices at some finite $\ell$. The role of (S6) is to detect loss through bounded pulses where testing a low-frequency resolvent directly may be difficult. These tests do not compute $d$ for the nonlinear clock.


## 4. Exact measurements even with noncommuting compression

There is a refinement of (S7) using a small perturbation of the constant function $1/2$. Set $f_t=1/2+(t/\pi)f$ for $0<t\le\pi/2$, still a member of $\mathcal B_b$. Then

$$
 \left|\frac{2}{t}\sup_{f\in\mathcal B_b}
             \operatorname{osc}_j p_j(f_t)-\delta\right|
          \le t/4+t^2/3 .                                           \tag{S10}
$$

The bound holds with the supremum replaced by **one fixed** $f$ attaining (S4). Indeed $p_j(f_t)=|1+i z|^2/4$ for $z=\langle\phi,e^{it B_j(f)}\phi\rangle$. The variance in this vector is at most $1/4$ by comparison with the squared distance to $1/2$. Consequently

$$
 1-|z|^2\le t^2/4,\qquad
 |\operatorname{Im}z-tm_j|\le t^3/6,\qquad
 |p_j(f_t)-(1/2-tm_j/2)|\le t^2/16+t^3/12 .
$$

Use the independent-pair calculation of [the one-pulse test](one_pulse.md), (P8), and the scalar sine remainder. Oscillations differ by at most twice the last error. Apply (S4) to $m_j$. In particular no unbounded derivative or interchange of a source derivative and a mode limit enters (S10).

There is also a two-probability identity with no small parameter. Instead of the exponential in (S6) use the unitary

$$
        V_j=\sqrt{I-B_j(f)^2}+i B_j(f).
$$

It is a continuous function of the same compressed self-adjoint operator and fixes $\phi'$. From input $w$, measure along the orthonormal directions $(\phi\pm i\phi')/\sqrt2$. The probabilities $p_\pm$ obey

$$
         p_- -p_+ =\operatorname{Im}\langle\phi,V_j\phi\rangle=m_j .
$$

Indeed the amplitudes are $(\langle\phi,V_j\phi\rangle\mp i)/2$. Thus (S4) gives the exact lost mass directly from their difference. This requires the specified additional functional calculus.

### A mixing example

At full strength in (S6), $\Gamma$ need not vanish even if $\delta=0$. On three orthogonal coordinates take $D_j=\operatorname{diag}(0,a,j)$ for $a>0$ and $\phi=(1,1,0)/\sqrt2$. Let $E$ project onto the span of $\phi$ and $d=(1,-1,\sqrt2)/2$, and take $\phi'$ in its orthogonal complement. Here $\phi\in\mathcal M$ and $\delta=0$. For a probe whose values at $0,a$ are $0,1$ and with subsequential tail values $c=0,1$, the two compressed limiting matrices in this basis are

$$
       B(c)=
       \begin{pmatrix}1/2&-1/(2\sqrt2)\\-1/(2\sqrt2)&1/4+c/2\end{pmatrix}.
$$

At $c=0$ the spectral weights in $\phi$ are $1/3,2/3$ at $0,3/4$. At $c=1$ they are reflected about $1/2$ since the matrix is $I-B(0)$ conjugated by $\operatorname{diag}(1,-1)$. Thus $p(0)-p(1)=(1-\sqrt2)/3$ by (S8). To realize a strict separation at any prescribed $b$, take $a$ sufficiently large and use the construction of §1 with a smooth initial excursion from 0 to 1 and back, equal to 0 around $0$ and to 1 around $a$, each on a wide interval. The tail plateaux start beyond this excursion, with $j_s$ selected on the integer grid. Convolution changes the two finite values arbitrarily little as those intervals enlarge. Matrix continuity preserves the strict separation. This is also possible in an oscillator tensor product, by placing $\phi$ and $d$ in the range of a single-mode vacuum projection and $\phi'$ in its kernel and extending the three-dimensional construction by a direct sum.

If $E$ has rank one, $B_j(f)=m_j E$. Then $p_j(f)=\cos^2(\pi m_j/2)$, and the **exact** value is $\Gamma=\sin(\pi\delta/2)$. Indeed for two arguments in $[0,1]$ separated by at most $\delta$ the largest difference of the squared cosines is attained by centering their interval at $1/2$. The midpoint construction in §2 approaches that difference. On $K_A$ the full vacuum projection is the strong limit of the finite ones in (C.21). For this use, take the finite-projection limit at each fixed cap before computing the oscillation.

## 5. Why a countable predetermined list can miss complete loss

Fix a countable collection of bounded probes $f_1,f_2,\ldots$ on the reading line. We give an example of the precise (S1) obstruction with integer caps such that each of the sequences $f_i(D_j)$ converges along one common **subsequence** of those caps despite $\mathcal M=0$. This distinction matters when only subsequential matching is required.

Use constant radius $r>0$, angular variable $u=(1+y_3)/2$ uniform on the sphere, and focusing profile

$$
 X(y,v)=\frac{v-\epsilon}{\Delta}(1-3\log u)\,I.
$$

Give the pole $u=0$ any finite value using the same linear time dependence. At each fixed angle this is a bounded increasing positive square of a first velocity with zero second velocity. Its scalar capped clock $d_j I$ at cap $j$ tends to infinity by integration of $u^{-3s}$ at $s=(v-\epsilon)/\Delta\ge1/3$. Diagonal subsequence selection in the countable product of the bounded closed disks of scalar values gives simultaneous convergence on the list. Every unbounded subsequence of caps still satisfies (S1) with $P=0$. Theorem 1 applies on that same subsequence with a new probe chosen afterwards. This comparison changes the focusing fields and makes no claim about a particular list sampled at *every* cap.

## 6. A direct Weyl test with the unmodified classical clock

For the smooth cosine and harmonic truncations let $U_{N,L}$ be the classical clock in (3.27) with the normalized positive corner density, evaluated in the centered product Gaussian Wigner law (C.16a). Along the ordinary joint limit it tends to infinity in probability. One can see this directly using [the short interval bound](survival.md), (1). At each fixed regular corner and each fixed $v_0>\epsilon$ the bounded-focus probability tends to zero at every angle. Use scalar monotonicity and bounded convergence for the angular mass below any fixed threshold. The mass above that threshold then approaches the full area in probability. Integration on $[v_0,1]$ gives an arbitrarily large lower bound on the clock in probability. Integrating over independent regular corners preserves this conclusion.

On any prescribed countable path to that limit use the escaping laws as $\nu_j$ in the construction of §1. There is one $f\in\mathcal B_b$ such that for each $c\in[0,1]$, on its subsequence

$$
              f(U_{N_j,L_j})\longrightarrow c
          \quad\text{in } L^p \text{ of the Gaussian law},\quad 1\le p<\infty .
 \tag{S11}
$$

This follows from the plateaux and the bound by one. Consequently, for every pair of fixed finite occupation labels the **direct weak Weyl matrices of this classical symbol** tend to $c$ times the inner product. Indeed the radiative mixed Wigner density is the Gaussian times a fixed polynomial on finitely many coordinates. Cauchy–Schwarz applies by (S11). For a corner multiplier the same argument uses the two fixed corner factors, first bounded and then by truncation in $L^2$. Thus even the vacuum diagonal of a fixed, arbitrarily low-bandwidth, bounded smooth function of this scalar clock can have every value in $[0,1]$ as a subsequential limit.

This is a statement about weak Weyl integrals, without a claim of uniform boundedness or self-adjointness of Weyl operators for the nondecaying symbol. There is no corresponding inference for $f(D_j)$ without an ordering and limit comparison. The earlier [filter bound](clock-filter.md) controls a different family of direct symbols in operator norm. Formula (S4) with the actual spectral order measures precisely what the capped sequence would have to do to give either outcome for the state.


## 7. One-angle lower bounds on the lost mass

There is a link to the original harmonic cutoffs using the [local variational estimate](angular_domain.md), which includes all occupations. Use $\phi=\Omega_A$. At a fixed cap $R_j$ suppose the regulated clock $D_{J,j}$ is decomposable over the same corner space and its vacuum resolvent expectation converges to the physical one at that cap for each $p$ sufficiently large. Here $J=(L+1)^2$ and the radial resolution may depend on it. At each corner define $V_{J,j}$ by (3) of the cited note for the local capped forms or any available nonnegative lower forms satisfying the same active tensor hypothesis. For $p$ above an absolute constant and $d_p$ the left-hand resolvent limit in (S9),

$$
        d_p\le\liminf_j\liminf_J
              \int \frac{p}{p+V_{J,j}}\,d\mu_{\rm corner} .
 \tag{S12}
$$

Indeed in one corner fiber write a trial vector as $\psi=c\Omega+\eta$, $\eta\perp\Omega$, for the radiation vacuum $\Omega$. Contract the spectator variables against vacuum. The active vacuum coefficient is $c$ at every angle. In (9) of the cited estimate with $m=0$ the positive local number only sees $\eta$. Equations (3) and (9) there give

$$
        V_{J,j}|c|^2\le q_{J,j}[\psi]+C\|\eta\|^2.
$$

For $p\ge C$ add $p\|\psi\|^2$ to the cost to get a lower bound $(p+V_{J,j})|c|^2$. If $V_{J,j}=\infty$, every finite-cost vector has $c=0$. The variational quotient for the resolvent then gives $\langle\Omega,p(p+D_{J,j})^{-1}\Omega\rangle\le p/(p+V_{J,j})$, with the excluded complement contributing zero. Integrate in the corner and take the indicated limits to obtain (S12).

For example, if on a set of corners of measure $s$ one has $\liminf_j\liminf_J V_{J,j}=+\infty$ almost everywhere, bounded reverse Fatou twice gives $d_p\le1-s$. Taking $p\to\infty$ implies $\delta\ge s$, hence $\Gamma\ge\max(s,\sin^2(\pi s/2))$. This argument makes no comparison of two *uncapped* operators at different mode resolutions. The difficult local estimate in the nonlinear theory must hold on the full variational domain.
