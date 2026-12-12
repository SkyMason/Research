# The first two increments decide a high-resolution obstruction

This note checks the distinction between finiteness at one cut and finiteness after integrating the clock. The model is precisely the increment prescription of M. Perreault, [Zenodo 24882013, v1.2.3](https://doi.org/10.5281/zenodo.24882013), §2, including the specified sign bracket. It uses a free polarization, a log grid and a boundary choice. It is a test of a related model. No identification with the nonlinear clock of arXiv:2611.34924v4 is assumed.

## 1. Statement

Let $h=\log(1/\epsilon)/(2N)$, $r=e^{-h}$, $v_j=\epsilon e^{jh}$ and $\Delta_j=z_j-z_{j-1}$. Use the bracket $[z_j,z_k]=i\eta\,\mathrm{sgn}(k-j)/(v_j v_k)$, $\eta>0$, in a regular Weyl representation. Put $\kappa=\eta/\epsilon^2$. Then

$$
 c=\frac{[\Delta_1,\Delta_2]}i=\kappa(r-r^2+r^3)>0,\qquad
 \lambda=\frac{c}{4h},\qquad q=\Delta_1/\sqrt c,\qquad p=\Delta_2/\sqrt c.
$$

The first two increments alone give a canonical pair, possibly with multiplicity. No commutation of the later increments with this pair is required. On each of the first two cells use its fractional coordinate $s\in[0,1]$. The two focusing operators are

$$
              X_1(s)=\lambda s q^2,\qquad
              X_2(s)=\lambda(q^2+s p^2).                              \tag{1}
$$

For fixed $N,\epsilon$ the integration weights $\epsilon h\exp(h(j-1+s))$ are bounded above and below by positive constants. We test finiteness of

$$
           \sum_{j=1}^2\int_0^1\|e^{X_j(s)/2}\psi\|^2\,ds.             \tag{2}
$$

Take the **maximal** domain of this expression, allowing every $L^2$ input. In one irreducible pair let $G_a(q)=(a/\pi)^{1/4}e^{-a q^2/2}$ and let $\lambda_*>0$ solve $\lambda_*\tanh\lambda_*=1$ (about $1.199679$). Then

| Parameter | Domain of (2) |
|---|---|
| $0<\lambda<\lambda_*$ | Dense, with polynomial multiples of $G_a$ for $\lambda<a<\coth\lambda$ |
| $\lambda=\lambda_*$ | Exactly $\mathbb C G_{\lambda_*}$ |
| $\lambda>\lambda_*$ | $\{0\}$ |

At equality with multiplicity, tensor the stated line with the entire multiplicity space. For $N=1$, (2) with the weights restored is the full model clock. For general $N$ it is a positive portion. At fixed $\kappa>0$ and fixed $\epsilon$, $\lambda\sim\kappa N/(2\log(1/\epsilon))$, so the **whole** model clock has zero form domain at all sufficiently high resolution.

A separate threshold governs the reference oscillator vacuum $G_1$ at $N=1$. Its integrated form is finite exactly for $\lambda\le1$, including equality. This endpoint corrects the strict inequality inferred from the cut-by-cut test in the paragraph “Thresholds” after Lemma F of v1.2.3. The apparent divergence at the common endpoint of the two cells is integrable. The finite particle core in the reference Fock space does not contain the squeezed line at $\lambda_*$. Indeed at $\lambda>1$ its nonzero polynomial Gaussians already fail the first cell.

## 2. Necessity and the borderline

Finiteness on the first cell is equivalent to

$$
  \int_{\mathbb R} \frac{e^{\lambda x^2}}{1+x^2}|\psi(x)|^2\,dx<\infty
                                                                         \tag{3}
$$

because the integrated multiplier is $(e^{\lambda x^2}-1)/(\lambda x^2)$. For $s>0$ write $q=s^{1/4}Q$, $p=s^{-1/4}P$ and $u=\lambda\sqrt s$. Then $X_2=u(Q^2+P^2)$. In momentum space the Mehler convolution estimate of [the quadrature test](quadrature.md), §1, gives

$$
 \int e^{b(s)\xi^2}|\widehat\psi(\xi)|^2d\xi
       \le C_\lambda \|e^{X_2(s)/2}\psi\|^2,\qquad
 b(s)=\sqrt s\tanh(\lambda\sqrt s),\qquad 1/2\le s\le1.
$$

The constant is uniform since all Gaussian convolution parameters and dilations range over a compact nonsingular interval. The Fourier convention uses the phase $e^{-ix\xi}$. Since $b$ has bounded derivative there, integrating over an interval at the right end of length $1/(2+2\xi^2)$ gives

$$
          \int \frac{e^{(\tanh\lambda)\xi^2}}{1+\xi^2}
                    |\widehat\psi(\xi)|^2\,d\xi<\infty .              \tag{4}
$$

Here is a proof of the exact weighted Hardy statement needed for (3)–(4). If $\lambda\tanh\lambda\ge1$, rescale to $f(x)=\lambda^{-1/4}\psi(x/\sqrt\lambda)$. Both $f$ and its Fourier transform are square integrable with weight $e^{x^2}/(1+x^2)$. Consider the entire transform

$$
             F(z)=e^{-z^2/2}\int_{\mathbb R}
                       e^{-t^2/2+\sqrt2 tz}f(t)\,dt .
$$

Cauchy–Schwarz with the weight gives $|F(x+iy)|\le C(1+|x|)e^{y^2/2}$. Transforming the Gaussian kernel gives $F_{\widehat f}(z)=F_f(-iz)$ and the bound with $x,y$ interchanged.

In the first quadrant divide by $1+e^{-i\pi/4}z$ and multiply by $e^{i\delta z^2}$ for $\delta>0$. The resulting function is bounded by $C'\exp(\min(x^2,y^2)/2-2\delta xy)$, with $C'$ independent of $\delta$. Hence it is bounded by $C'$ in equal small sectors adjacent to either axis. In the remaining sector of opening $\theta<\pi/2$ its growth is at most $O(e^{C|z|^2})$. Apply the maximum principle there after multiplying by $\exp[-\alpha(e^{-i\pi/4}z)^d]$ with $2<d<\pi/\theta$, and let $\alpha\downarrow0$. Thus the bound $C'$ holds in the entire quadrant. Let $\delta\downarrow0$ and apply the same reasoning after each rotation by a multiple of $\pi/2$. Hence $F$ is a polynomial of degree at most one. The transforms of $e^{-t^2/2}$ and $t e^{-t^2/2}$ span this space and the transform is injective by evaluation on the imaginary axis and Fourier uniqueness. The linear term fails the weighted $L^2$ condition. It follows that $\psi$ must be a multiple of $G_\lambda$. In the strict case even this Gaussian violates (4). Multiplicity is handled by scalar testing or a basis expansion.

## 3. Sufficiency

For $a\ge\lambda$ the Gaussian $G_a$ passes (3). In the rescaled $Q$ coordinate of cell two its width is $b=a\sqrt s$. Put $R=(1-b)/(1+b)$. The exact expectation is

$$
 \|e^{X_2(s)/2}G_a\|^2
   =e^u\sqrt{\frac{1-R^2}{1-e^{4u}R^2}}
   =\left[
      \frac{b\cosh u-\sinh u}{b}\,
                       (\cosh u-b\sinh u)
     \right]^{-1/2}.                                                 \tag{5}
$$

It is finite if and only if $\tanh u<b<\coth u$. Indeed the oscillator expansion has probabilities $\sqrt{1-R^2}\binom{2m}{m}(R^2/4)^m$ in level $2m$ and zero in odd levels, by integrating the Hermite generating function against the Gaussian. Multiplication by $e^{(4m+1)u}$ and the binomial series give (5), with divergence at the series endpoint.

If $\lambda\le a\le\coth\lambda$, then $\tanh u<u\le b$ and $b<\coth u$ for $0<s<1$. The first factor in brackets in (5) tends to $1-\lambda/a$ as $s\downarrow0$. When $a=\lambda$ it is $\lambda^2s/3+O(s^2)$. The second factor equals one at zero and can vanish at $s=1$ only for $a=\coth\lambda$, where the zero is simple by strict positivity of $(b\tanh u)'$. Every singularity is therefore integrable. This proves sufficiency at the critical line and the stated vacuum endpoint.

When both inequalities on $a$ are strict, density follows by taking derivatives of $G_a(x)e^{zx}$ at $z=0$ in the integrated norm. Here are details for uniformity near $s=0$. In the oscillator Bargmann variable $w$ its transform after rescaling is

$$
      C_b\exp\!\left(\tfrac R2 w^2+
                \frac{\sqrt2 s^{1/4}z}{1+b}w+
                \frac{s^{1/2}z^2}{2(1+b)}\right),\qquad
                  |C_b|^2=\sqrt{1-R^2}.
$$

This follows by the same Gaussian integration. Applying $e^{X_2/2}$ replaces $w$ by $e^u w$ and multiplies by $e^{u/2}$. In the squared norm with measure $e^{-|w|^2}d^2w/\pi$, the quadratic coefficients are $1\pm e^{2u}R$. Their minimum is bounded below by a positive constant times $\sqrt s$ for $0<s\le1$, since $a>\lambda$, $a<\coth\lambda$. The linear terms are $O(s^{1/4}|z|)$. Completing the squares bounds the norm squared by (5) times $e^{C|z|^2}$, uniformly on the cell. The first cell has the same uniform bound up to a fixed factor by $a>\lambda$. Cauchy's formula on a fixed $z$-circle now gives finite integrated norm for every polynomial times $G_a$. Their span is dense by the Hermite basis.

This classification relies on the first two cells having precisely (1). A family that merely dominates these quadratics need not satisfy the same exponential-domain conclusion, as shown in [§4 of the quadrature test](quadrature.md).


## 4. A different ordering and its sharp domain threshold

Perreault's [anti-Wick treatment](https://doi.org/10.5281/zenodo.24962199), §3 Theorem 2, gives the one-pair finiteness threshold on finite particle vectors for the **classical clock** integrated against the positive coherent-state density. In our notation it is $2\lambda<1$. Here one can check its sharpness for **all** inputs, also in several pairs when the coherent frame is chosen in the Williamson basis of the final classical quadratic.

Indeed write that last quadratic as $X_{\rm end}=\sum_i \lambda_i(q_i^2+p_i^2)$, with $z_i=(q_i+ip_i)/\sqrt2$. In the increment model $0\le X(t)\le X_{\rm end}$ pointwise. On the last cell with fractional coordinate $s$, $X(t)\ge s X_{\rm end}$. Consequently the classical integrated exponential lies between positive fixed multiples of

$$
           \frac{e^{X_{\rm end}}}{1+X_{\rm end}}
                \qquad\text{and}\qquad e^{X_{\rm end}}
$$

as lower and upper bounds respectively, by direct integration in $s$. For the lower bound use $(1-e^{-x})(1+x)\ge x$ for $x\ge0$. If every $2\lambda_i<1$, all polynomial Bargmann functions pass the upper bound. If any $2\lambda_i\ge1$, hold the other coordinates fixed. The lower bound times the coherent density dominates a positive constant depending on those coordinates times

$$
                  \frac{|F(z)|^2}{1+|z_i|^2}\,d^2z_i ,
$$

where $F$ is the entire Bargmann function of the state. Integration around circles, using the power series in $z_i$, shows that even a nonzero constant coefficient gives a divergent integral and higher coefficients fare worse. Fubini and holomorphic uniqueness therefore force zero. In particular at $N=1$ the anti-Wick integrated domain has already collapsed at $\lambda=1/2$, whereas the spectral clock in (1)–(2) has a dense domain there.

## 5. The full classical two-polarization symbol under anti-Wick quantization

For this ordering there is an even stronger failure for the original nonlinear **classical** reconstruction in v4. At every finite cosine and harmonic resolution including both constant modes, every positive coupling, fixed $0<\epsilon<1$ and finite positive corner density, the anti-Wick form of the classical clock on the radiation variables has zero domain. Use the product coherent frame of any fixed strictly positive finite oscillator widths. This is a statement about integrating the classical symbol against the Husimi law, distinct from the ordered chain of operators in (4.16) and (5.5).

Here is a proof. At an angle put $X=\Xi_y(1)$ for the classical value. Equations (C.25)–(C.26) imply

$$
 X\ge c_y'\int_0^D e^{-2Q^1(r,y)}P_2(r,y)^2\,dr,\qquad
 \int_\epsilon^1 e^{\Xi_y(v)}\,dv\ge \frac{c_\epsilon}{N+1}\,e^{X/4},
                                                                        \tag{6}
$$

with $c_y'=\epsilon^4(16\pi G_N/(\epsilon^2\rho_y^2))^2/8>0$. For the second inequality, the derivative is bounded by $C_\epsilon(N+1)X e^{C_\epsilon\sqrt X}$ by (C.26). Thus on a terminal interval of length $c(N+1)^{-1}e^{-C_\epsilon\sqrt X}$ the value is at least $X/2$. Absorb $C_\epsilon\sqrt X$ into $X/4$ plus a constant. The bound includes $X=0$.

Choose the second-polarization pair with both the radial and angular constant labels. In its canonical coherent coordinates $(q,p)$, the corresponding coefficient of $P_2$ is a nonzero constant times $p$, up to a fixed translation of the origin. Freeze all other phase coordinates. There is an open set of those coordinates on which $Q^1(r,y)\le -B$ for every $r$ and the remaining contribution to $P_2$ has bounded $L^2$ norm. One can simply move the first-polarization constant position and keep the other coefficients in bounded open balls. Thus for arbitrarily large fixed $B$ on such a set,

$$
                    X/4\ \ge\ c'e^{2B} p^2-C_B .
$$

The inequality uses $(u+v)^2\ge u^2/2-v^2$ and is independent of $q$. Choose $B$ so that $c'e^{2B}\ge1$. For almost every choice in the open set, finiteness of the form would then imply

$$
 \int_{\mathbb R^2}
      |F(z,z')|^2 e^{-(q^2+p^2)/2+p^2}\,dq\,dp<\infty ,
 \qquad z=(q+ip)/\sqrt2 .
$$

Here $z'$ denotes the other coherent coordinates. The integrand is $|e^{-z^2/2}F(z,z')|^2$. An entire function square integrable on the plane for flat measure is zero by the disk mean inequality. Hence $F$ vanishes on almost every slice over that open set, and by continuity and analytic continuation vanishes identically. This works at each angle. Positivity and Tonelli pass it to the angular integral with positive weights, and to a direct integral in the corners if desired. Spectator spaces cause no change by scalar testing.

The two arguments use different mechanisms. In §4 the obstruction first appears at a finite width in an isotropic plane. In §5 arbitrarily negative first positions produce arbitrarily large momentum amplification in the other polarization, even at a single finite resolution. Neither conclusion identifies the spectrum of the spectral exponential of a Weyl-ordered positive square.


### An obstruction at each individual cut

In fact the same zero-domain result holds for the anti-Wick form of $e^{\tau\Xi_y(v)}$ for **every** $v>\epsilon$ and $\tau>0$. This removes any reliance on a terminal cut. To see it, keep $-B-1<Q^1<-B$ on the full reflected side and all nonconstant coefficients, the other first-polarization variables apart from the constant position, and the other second-polarization momenta bounded in a fixed small open set. This can be done for each $B\ge1$. There is no restriction on the constant second position $q$.

On the initial side (A.45b) gives
$2\partial_l Z=c_y\,g^{-1}P-\partial_r Q$, where $\partial_r Q$ here denotes the derivative along the side and $c_y=16\pi G_N/(\epsilon^2\rho_y^2)$. The second component in an orthonormal target frame is $c_y e^{-Q^1}P_2-e^{Q^1}\partial_r Q^2$ for twice this derivative. Thus for sufficiently large $|p|$, uniformly in the side parameter,

$$
   |\partial_l Z|_g\ge c e^B|p|,\qquad
   M_a=\max_{\rm side}\max(|\partial_l Z|_g,|\partial_r Z|_g)
                     \le C e^B|p| .
$$

The constants may depend on the finite cutoff and the angle, and are independent of $B,p,q$. Write $T=1-\epsilon$. Along the segment from $(t,T-t)$ to $(0,T-t)$, (A.46) and isometric parallel transport give

$$
  (\epsilon+t)|\partial_l Z(0,T-t)|_g
        \ge \epsilon c e^B|p|-t M_a ,
$$

using the interior bound (A.47). Hence on $0\le t\le \min(v-\epsilon,\epsilon c/(2C))$ the left hand side is at least $\epsilon c e^B|p|/2$. Integrating the square with weight $1/(4(\epsilon+t))$ gives $\Xi_y(v)\ge c(v)e^{2B}p^2$ for large $|p|$. Choose $B$ after $v,\tau$ so that $\tau c(v)e^{2B}\ge1$. On the remaining bounded $p$ strip the extra factor $e^{p^2}$ is bounded. The Bargmann slice proof therefore applies unchanged.

In particular no positive multiple of this anti-Wick form can be a lower form bound for an exponential with nonzero form domain. This rules out one proposed comparison even when the classical reconstruction and all finitely many modes agree.
