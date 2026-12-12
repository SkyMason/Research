# A bounded correlation test and the norm closure of incoming pulses

This note uses (4.9)–(4.16), (5.5)–(5.7), (A.48a) and (C.19)–(C.21) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). It gives two independent, conditional routes to a nonempty incoming window. The first uses only the small-displacement behavior of bounded correlations. The second gives the exact operator-norm distance of a local multiplier to a specified algebra of incoming operations.

Use the assumptions (R1)–(R2) of [the corner regularity note](corner_regular.md) at fixed positive area $A$. In particular, for $d\sigma=d\Omega/(4\pi)$, write

$$
 \nu_h(dz)=\frac{e^{h(z)}d\sigma(z)}{\int e^h\,d\sigma},\qquad
 x_y(h)=h(y)-\log\int e^h\,d\sigma,\qquad
 X_y=\widehat\Xi_y(1)=\lambda(x_y(h))I .
$$

The nonnegative function $\lambda$ is finite almost everywhere and common to the good angles. Fix one such $y$. The reference $\Omega$ is the centered product Gaussian. The nonconstant real harmonics of $h$ have independent positive variances with $\mathbb E\|h\|_{H^4}^2<\infty$. In particular every smooth mean-zero profile lies in the uniform support, also after deleting any finite set of coordinates and projecting the profile onto the remaining modes.

Both tests concern $X_y$ alone. To infer survival, the earlier focusing operators must also decompose over corners and satisfy $0\le\widehat\Xi_y(v)\le X_y$ in form order almost everywhere as in (R2). Local integrability of $e^\lambda$ near zero then gives an infinite-rank incoming window for some fixed finite threshold by (R3)–(R5). A nonzero such window contradicts (5.48c) under the inclusion (5.6). Neither of the extra tests below is proved by v4.

## 1. A little-o condition at one dipole

Let $V_s=e^{-isP}$ translate $h$ by $s\,\varphi$ for $\varphi(z)=y\cdot z$. The generator $P$ incorporates the choice of units for $s$. For any bounded measurable set $T\subset\mathbb R$ of positive measure put

$$
 D(s)=\int_T\|(V_s-I)e^{itX_y}\Omega\|^2\,dt
 =2\int_T\left(1-\operatorname{Re}
  \langle e^{itX_y}\Omega,V_s e^{itX_y}\Omega\rangle\right)dt .
 \tag{D1}
$$

**Theorem 1.** If $D(s)=o(|s|)$ at zero, then

$$
                       e^{q\lambda}\in L^1_{\rm loc}(\mathbb R)
                       \qquad(0<q<\infty).
 \tag{D2}
$$

The same hypothesis can be imposed with the squared norms of $[V_s,e^{itX_y}]\Omega$. Indeed the two square roots of the integrals differ by at most $|T|^{1/2}\|(V_s-I)\Omega\|=O(|s|)$.

**Equivalent tail test.** Define the finite positive measure

$$
 \mu(B)=\int_T \|1_B(P)e^{itX_y}\Omega\|^2dt .
$$

Then (D1)'s little-o condition is equivalent to

$$
                R\,\mu\{|p|>R\}\longrightarrow 0.
 \tag{D3}
$$

Indeed $\int_{-\delta}^\delta D(s)ds=4\delta\int(1-\operatorname{sinc}(\delta p))d\mu(p)$, where $\operatorname{sinc}(u)=\sin(u)/u$ with value one at zero. The integrand has a positive lower bound on $|\delta p|\ge1$. In the reverse direction use $R=|s|^{-1}$ and

$$
 D(s)\le 4\mu\{|p|>R\}+s^2\int_{|p|\le R} p^2d\mu(p),\qquad
 \int_{|p|\le R} p^2d\mu(p)
 \le 2\int_0^R r\,\mu\{|p|>r\}\,dr=o(R).
$$

In particular finite integrated first absolute momentum moment suffices. A cutoff version of this sufficient condition is a uniform bound on
$\int_T\||P|^{1/2}U_n(t)\Omega\|^2 dt$
and weak convergence $U_n(t)\Omega\rightharpoonup e^{itX_y}\Omega$ almost everywhere. Apply weak lower semicontinuity and Fatou first to bounded spectral truncations of $|P|^{1/2}$, then increase the truncation. There is no need for a derivative of $X_y$ on a common domain.

### From (D1) to local oscillations

Let $m(a)=\min(1,|a|^2)$. There is $c_T>0$ such that

$$
 \int_T|e^{ita}-1|^2dt\ge c_T\,m(a)
 \qquad(a\in\mathbb R).
$$

Use the positive second moment of $T$ at zero, the Riemann–Lebesgue lemma at infinity and strict positivity away from zero.

Write $h=u\varphi+h^\perp$ by splitting the three real dipoles. Conditional on the residual $h^\perp$, the law of $u$ is Gaussian with fixed positive variance. Use Lebesgue measure in $u$ and the positive conditional Gaussian amplitude for $\Omega$. In the commutator version of (D1), the squared norm is the integral of
$|e^{it\lambda(x(u+s))}-e^{it\lambda(x(u))}|^2$
against the original conditional Gaussian law of $u$, where $x(u)=x_y(u\varphi+h^\perp)$. This follows by applying $V_s^*$ to the difference.

Fix a compact interval $K$. On a positive-probability event where the residual has bounded uniform norm and its two remaining dipole coefficients are bounded, every $x\in K$ is reached on a fixed bounded interval of $u$. Indeed $x(u)$ differs from $u-\log(\sinh(u)/u)$ by at most $2\|h^\perp\|_\infty$. On this interval the conditional Gaussian density is bounded below. Also

$$
            0<c_K\le x'(u)=\int(1-\varphi)\,d\nu_h\le 2
$$

by the uniform bound on $h$. Integrate in $|s|\le\delta$ and change variables $(u,u+s)\mapsto(x,x')$ for the two dipole arguments. Pairs in $K^2$ with $|x-x'|\le c_K\delta$ are covered and the Jacobian is bounded above by four. The estimate in $t$ and the little-o bound give

$$
 \int_{K^2,\ |x-x'|\le c_K\delta}
    m(\lambda(x)-\lambda(x'))\,dx\,dx'=o(\delta^2).
 \tag{D4}
$$

The bound uses the same function $\lambda$ throughout the residual event.

### From truncated oscillations to all finite exponential moments

Fix $\eta\in(0,1/8)$. Equation (D4) applied with $\delta=|J|/c_K$ implies that every sufficiently short interval $J\subset K$ has a finite center $b_J$ satisfying

$$
        |\{x\in J:|\lambda(x)-b_J|>1\}|\le\eta |J|.
 \tag{D5}
$$

Indeed the bad proportion for a pair of uniform points tends uniformly to zero, so some first point gives such a center.

On $J$ stop at the first dyadic subintervals $J'$ where the bad set in (D5) occupies more than $1/4$ of $J'$. These disjoint intervals have total length at most $4\eta|J|$. Their union covers the bad set up to a null set by dyadic differentiation. In each $J'$ the bad proportion is at most $1/2$ by the parent bound. Thus the good sets for $b_J$ and $b_{J'}$ overlap inside $J'$, giving $|b_J-b_{J'}|\le2$. Iterate using the new centers. At generation $k$ the retained total length is at most $(4\eta)^k|J|$, and wherever the iteration leaves those intervals the distance from $b_J$ is at most $2k+1$. Consequently

$$
 \int_J e^{q|\lambda-b_J|}\,dx
 \le |J|e^q\sum_{k\ge0}(4\eta e^{2q})^k .
$$

Choose $\eta$ for the desired $q$ and cover $K$ by finitely many sufficiently short intervals. This proves (D2). $\square$

The little-o condition need not hold even for finite clocks. For instance $\lambda(x)=1_{\{x>0\}}$ violates (D4) on an interval containing zero in its interior, as pairs straddling zero give an order-$\delta^2$ contribution. Conversely a logarithmic singularity can destroy survival at the big-O scale, as discussed in [the corner regularity note](corner_regular.md). The proof above uses a family of bounded spectral phases to distinguish large differences of $\lambda$ even after wrapping around the circle.

## 2. Which local functions can be norm limits of incoming operations?

Let $\mathfrak B$ be the unital norm-closed operator algebra generated by the following operators and their adjoints in the incoming representation.

* All bounded operators on finitely many harmonic oscillators of $h$ together with the full remaining Hilbert space of **non-$h$** variables. They act as identity on all other $h$ oscillators.
* Implementable Weyl unitaries of the $h$ modes. Position displacements belong to the Cameron–Martin space and hence are continuous functions by the stated variance bound. The conjugate phases may use any implementable linear labels.
* Bounded functions $F(\nu_h)$ uniformly continuous in total variation on probability densities. This includes the phases $\exp(i\int\beta\,d\nu_h)$ for any bounded real angular profile $\beta$.
* Compact operators on the entire incoming space.

The first class includes the finite Schwartz pulses of (C.19)–(C.20) in the harmonic chart. The algebra permits much more than these pulses. We make no identification of $\mathfrak B$ with the entire action algebra of §4.1.

For $b\in L^\infty(\mathbb R)$ let $M_b$ multiply by $b(x_y(h))$, with identity on the remaining variables. The distribution of $x_y$ is equivalent to Lebesgue measure by the conditional change of variables above.

**Theorem 2.** One has the exact distance formula

$$
       \operatorname{dist}(M_b,\mathfrak B)
       =\inf_{c\in\mathbb C}\|b-c\|_{L^\infty(\mathbb R)} .
 \tag{D6}
$$

For real $b$ this is half its essential range length. In particular, if $(1+X_y)^{-1}\in\mathfrak B$ at one good angle, then $\lambda$ is almost everywhere constant. Under (R1)–(R2) with this constant $M$, every fixed threshold $\ell>(1-\epsilon)e^M\sqrt{A/(4\pi)}$ has infinite incoming rank.

### A simpler obstruction without the boost multipliers

For a finite polynomial in the first two classes, choose a nonzero finite harmonic $\phi$ outside the active harmonic labels that also annihilates the finitely many Weyl commutation functionals. Such directions exist by linear algebra in arbitrarily many remaining harmonics. Every translation by $t\phi$ commutes with the polynomial. Yet for every nonconstant $\phi$

$$
 \sup_t\|[M_b,V_{t\phi}]\|
 =\operatorname{diam}(\operatorname{essran} b).
 \tag{D7}
$$

To see the lower bound, choose two distinct Lebesgue points $x>x'$ of $b$ and a smooth $h$ with $x_y(h)=x$. Change the sign of $\phi$ if necessary so that $\max\phi>\phi(y)$. Then $x_y(h+t\phi)\to-\infty$ and attains $x'$ at some $t>0$. The joint law argument in (R6) gives positive density locally about this pair, since the two differentials there are independent. The essential supremum of the phase-space difference is therefore at least $|b(x)-b(x')|$. Taking the supremum proves (D7). This alone gives half the diameter as a lower bound on the distance to the smaller algebra. The next argument handles the additional multipliers and yields the precise radius in (D6).

### Proof of (D6)

The upper bound uses scalar operators. For the lower bound fix a finite polynomial $B$ in the generators. Terms containing a compact operator are compact. For the rest choose a finite set $S$ of $h$ harmonics containing every active label of the first class and the three dipoles. Write $h=l+k$ with $l\in S$ (identifying $S$ with its linear span) and $k$ supported on the remaining modes. Choose $\phi\ne0$ a finite harmonic sum outside $S$ annihilating the finitely many Weyl commutation functionals as above. Choose $z_0\ne y$ with $\phi(z_0)\ne\phi(y)$.

Take finitely many Lebesgue points $x_1,\ldots,x_m$ of $b$, and choose real $t_j$ by

$$
                x_1+t_j(\phi(y)-\phi(z_0))=x_j .
$$

We construct unit vectors $\psi_n$ on which the translates $V_{t_j\phi}\psi_n$ give almost identical expectations of $B$ but probe all the chosen $b(x_j)$.

**Concentrated profiles.** Choose smooth bumps $\chi_{z,n}$ around $z=z_0,y$, supported within distance $1/n$, equal to one within $1/(2n)$ and valued in $[0,1]$. Set

$$
 d_n=\int e^{n\chi_{z_0,n}}d\sigma\asymp e^n/n^2,\qquad
 \widetilde h_n=n\chi_{z_0,n}+(\log d_n+x_1)\chi_{y,n}.
$$

The second bump adds $O(d_n/n^2)$ to the integral of the exponential. Remove the constant and all $S$ modes of $\widetilde h_n$ to obtain $h_n$. Each removed coefficient is $O(1/n)$ by the shrinking areas. Thus $x_y(h_n)\to x_1$, and $\nu_{h_n}$ concentrates at $z_0$. Write $E_n=\{k:\|k-h_n\|_\infty<1/n\}$, a set of positive Gaussian probability in the remaining modes.

For $k\in E_n$ and $w$ in any fixed compact set of continuous functions, uniformly,

$$
 \|\nu_{k+w}-\nu_k\|_{\rm TV}\longrightarrow0,\qquad
 x_y(k+w)=x_1+w(y)-w(z_0)+o(1).
 \tag{D8}
$$

Indeed $e^w/\int e^w\,d\nu_k$ tends to one in $L^1(\nu_k)$ by equicontinuity and concentration. The second assertion follows by taking the logarithm of the denominator. For $w=l+t_j\phi$ with $l$ in a bounded subset of $S$, the second limit also holds in $C^1$ in $l$ by differentiating the integral against each of the finitely many harmonics.

**Test packets.** For a small fixed $\gamma>0$, choose the low-mode wavefunction whose squared modulus gives uniform Lebesgue probability on a cube of side $\gamma$ centered at zero in $S$. Use a fixed unit vector in the non-$h$ variables. Tensor these with the normalized indicator of $E_n$ in the high Gaussian coordinates to make $\psi_n$. The translated high packets are supported on $E_n+t_j\phi$. All these packets tend weakly to zero since the sets leave every bounded uniform-norm ball.

After translation the observed coordinate equals

$$
          x_j+l(y)-l(z_0)+o(1)
$$

on the cube, uniformly in $k\in E_n$. The linear part is nonzero because $S$ contains the dipoles. Along some one coordinate the derivative stays bounded away from zero by (D8). Hence for large $n$ the conditional density of the observed coordinate is bounded by $C/\gamma$ on an interval of radius $C\gamma$ around $x_j$, uniformly in $k$. This follows by changing that coordinate alone. By the Lebesgue point property,

$$
 \lim_{\gamma\downarrow0}\limsup_{n\to\infty}
 \|(M_b-b(x_j))V_{t_j\phi}\psi_n\|=0 .
 \tag{D9}
$$

The packets may depend on $\gamma$. Boundedness of $b$ gives the squared-difference version of the Lebesgue point property.

**Comparison of operations.** In each product replace every $F(\nu_h)$ by the high-only multiplier $F(\nu_k)$. On each of the chosen packets the replacement error tends to zero in norm for fixed $\gamma$. To check this, process the word from right to left. In the replaced word the state stays a product of a fixed low and non-$h$ vector and a high vector of bounded norm supported on $E_n+t_j\phi+w_0$, where $w_0$ is a finite sum of fixed high-mode Weyl displacements. This uses factorization of each Weyl unitary over the two sets of labels. At the next replacement, restrict the low vector first to a bounded cube. Equation (D8) and uniform continuity of $F$ give a uniform error tending to zero on this cube. The norm outside is arbitrarily small for a sufficiently large fixed cube. Boundedness of the remaining factors and finite telescoping give the assertion.

For the replaced word, move $V_{t_j\phi}$ from the input to the output. This is exact through the first two classes by the choice of $\phi$. At each high-only multiplier the error tends uniformly to zero on the relevant support, since

$$
   F(\nu_{k+w_0+t_j\phi})-F(\nu_{k+w_0})\longrightarrow0
   \quad(k\in E_n)
$$

by (D8). Compact terms vanish on the weakly null packets. Thus for fixed $\gamma$,

$$
 \|B V_{t_j\phi}\psi_n-V_{t_j\phi}B\psi_n\|\longrightarrow0 .
 \tag{D10}
$$

Let $c_n=\langle\psi_n,B\psi_n\rangle$. Test $M_b-B$ on all $m$ translated packets and use (D9)–(D10). First send $n\to\infty$ with the same $c_n$ for all $j$, then $\gamma\downarrow0$. This gives

$$
       \|M_b-B\|\ge \inf_{c\in\mathbb C}\max_{1\le j\le m}|b(x_j)-c|.
$$

Values at Lebesgue points are dense in the essential range with its usual precise representative. Finite nets in this compact range give the lower bound in (D6), which passes to the norm closure. $\square$

## 3. What is required of the source prescription

The norm test uses a specific mode of approximation. Even norm limits of finite sums of products of the listed operations, allowing the boost phases and arbitrary compact corrections, cannot produce a nonconstant local resolvent. A bounded spectral function in the von Neumann algebra (4.13) has no such restriction. For instance $b(x)=1_{\{x>0\}}$ is a strong limit of the corresponding finite harmonic multipliers by almost sure uniform convergence of the harmonic cutoffs and the atomless law of $x_y$. Its distance in (D6) is $1/2$. The same example gives the failure of (D1)'s little-o condition when $b=\lambda$. Thus strong convergence alone supplies neither test.

One sufficient route to the norm hypothesis is a norm approximation by propagators (C.7) whose bounded generator functions are Bochner integrable with values in $\mathfrak B$. Each such propagator belongs to $\mathfrak B$ by the norm-convergent Dyson series. If this argument yields $e^{itX_y}\in\mathfrak B$ at two nonzero times of irrational ratio, (D6) makes both phases constant almost everywhere. Their joint values determine $\lambda$ uniquely. Strong continuity of the time-dependent bounded generator alone does not give the Bochner approximation in operator norm. The source algebra's abstract norm completion in §4.1 does not establish a norm approximation by the particular generators listed here. The ordering prescription after (4.14) and the spectral cap limit (C.14) also supply no estimate on the dipole tails (D3) of pointwise terminal phase vectors.
