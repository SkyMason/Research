# Corner regularity tests for a nonempty incoming window

The zero-or-infinite rank tests leave one central issue. Does the ordered cost in (5.5) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4) admit even a single nonzero vector? We give tests on the **terminal focusing operator**, before exponentiating it in the clock. They apply under the scalar density hypothesis below. They also identify singular behavior that would be necessary for every incoming window to vanish.

## 1. What is assumed

Use the centered corner Gaussian of (4.9) in the real log-area harmonics from (A.48a). Assume all its log-area widths are positive and $\mathbb E\|h\|_{H^4(S^2)}^2<\infty$. The only support and regularity properties used below are continuity, full uniform support on smooth mean-zero profiles, and independence of a few harmonic coordinates. For full support, first approximate a given smooth function in $H^4$ by a finite harmonic sum. A neighborhood of those finitely many coefficients has positive probability. Use the summable second moments and the Sobolev bound on the tail independently of that event. Write

$$
 r_h(y)=\frac{A e^{h(y)}}{\int e^{h(z)}d\Omega(z)},\qquad
 r_0=A/(4\pi),\qquad
 x_y=\log(r_h(y)/r_0),\qquad a(h)=\int \sqrt{r_h(y)}\,d\Omega(y).
$$

Fix positive $A,G_N,\hbar$ and $0<\epsilon<1$. At almost every $y$ assume a positive self-adjoint terminal focus of the form

$$
 X_y=\widehat\Xi_y(1)=\lambda(x_y) I_{\rm rad}
 \tag{R1}
$$

as a multiplication operator in the corner variables with one measurable $\lambda$ finite almost everywhere. Assume also

$$
 0\le \widehat\Xi_y(v)\le X_y,\qquad \epsilon<v<1,
 \tag{R2}
$$

in form order, and that earlier operators decompose over the same corner coordinates. The form order follows from a common cumulative positive integral in (4.16), if realized on its natural domain. The earlier factors may act arbitrarily on radiation subject to the fiberwise bound. The commutation with corners in this paragraph is important for the local integrability argument. It is not an application of operator monotonicity of the exponential.

At finite resolution, (A.44)–(A.45b) use the corner through the local density in this chart. Equation (R1) is a stronger continuum assumption. For example suppose the point resolvents are limits of angularly local positive contractions with no other dependence on the corners, and that the centered active vacuum diagonal depends on $y$ only via $x_y$. For fixed particle labels the active vacuum compression of the input and output changes matrix elements by $o(1)$ as $L\to\infty$. This follows from the squared active overlap $O((L+1)^{-2})$ on each fixed angular label and the bound by the number of active particles. If the weak operator limits at almost every $y$ are genuine resolvents, the joint limit is multiplication by a common function of $x_y$ times radiation identity. Indeed the bounded vacuum diagonals are in a weakly closed subspace of the joint $L^2(d\Omega\,d\mathbb P)$, the functions measurable in $x_y$. Test the convergence on products of angular functions and corner vectors, and use dominated convergence and density. Invert the multiplier by the spectral theorem. This is one route to (R1). The [averaged resolvent theorem](angular_products.md) alone would not give a pointwise resolvent.

## 2. Local exponential integrability suffices

Select a test angle $y$ where (R1) holds. By (R1) the function $\lambda$ is common to the angles. Suppose

$$
 \int_{-\eta}^{\eta}e^{\lambda(x)}\,dx<\infty\qquad\text{for some }\eta>0 .
 \tag{R3}
$$

Then for some fixed finite threshold $\ell$ the incoming window in (5.6)–(5.7) has infinite rank.

Here are two elementary facts about the corner law. In the three dipole coordinates use the direction $z\mapsto y\cdot z$. Condition on the orthogonal residual, denoting the coefficient in this direction by $t$. Its conditional Gaussian variance has a uniform positive lower bound by positive definiteness of the three-dimensional covariance. One has

$$
 \frac{d x_y}{dt}
 =1-\frac1A\int (y\cdot z)\, r_h(z)\,d\Omega(z)>0.
 \tag{R4}
$$

On $\{\|h\|_\infty\le b\}$ the derivative is at least $e^{-2b}$ by the lower bound on $r_h$ and $\int y\cdot z\,d\Omega(z)=0$. Therefore the law of $x_y$ restricted to this event has a bounded Lebesgue density uniformly in $y$. This includes unequal dipole variances by conditioning. Conversely the unrestricted law dominates a positive multiple of Lebesgue measure on any compact interval. One can first bound the residual in uniform norm on an event of positive probability. On this event the function of $t$ is increasing onto the line uniformly in the sense that fixed compact intervals are reached on a bounded $t$ interval. Indeed for zero residual $x_y=t-\log(\sinh t/t)$, and a bounded residual changes this by at most twice its norm. The conditional density of $t$ has a strictly positive lower bound on bounded intervals after also restricting the remaining dipole coefficients to a bounded set of positive joint probability. Use $d x_y/dt\le2$.

For $0<2b<\eta$, the event $\|h\|_\infty\le b$ has positive probability and implies $|x_y|\le2b$ for all angles. On each such corner fiber (R1)–(R2) give

$$
 q[\psi](h)\le
 \frac{1-\epsilon}{a(h)}\int r_h(y)e^{\lambda(x_y)}d\Omega(y)
                   \,\|\psi(h)\|^2 .
 \tag{R5}
$$

This uses the upper bound on the spectrum of each earlier operator by a scalar on the fiber. By (R3), (R4) and Tonelli the right side's scalar coefficient is integrable on that event. Choose a positive-probability subset where it is bounded by some finite $\ell_0$. Every radiation state tensored with the normalized indicator of that subset has cost at most $\ell_0$ times its norm squared, as does their entire closed linear span. At $\ell>\ell_0$, a finite-rank spectral projection would miss a nonzero vector from this subspace lying in the finite-cost domain. Spectral order there contradicts its cost. This proves the assertion under (R3), including the convention of §7.2 on domain closures. The threshold is chosen once and is independent of the number of trial vectors.

If $\lambda\le K$ essentially on a neighborhood of zero, one can take **every** $\ell>(1-\epsilon)e^K\sqrt{r_0}$ by shrinking the uniform band about $h=0$. This follows from $a(h)\to\sqrt{4\pi A}$ uniformly as the band shrinks and $\int r_h=A$. These conclusions concern the actual physical cut through (5.6) whenever its incoming inclusion holds.

## 3. One finite displacement

Let $\phi$ be any nonconstant mean-zero finite harmonic sum. Let $V$ implement translation by $\phi$ on log-area positions, with sign chosen so that a point $h$ goes to $h+\phi$. The Radon–Nikodym factor for the Gaussian coordinate representation is nonzero, and $V^*X_y V$ multiplies by $\lambda(x_y(h+\phi))$. It is a finite collection of Weyl translations of (4.14).

**Joint law lemma.** For any real $s$, the joint law of

$$
 \big(x_y(h),x_y(h+\phi)\big)
 \tag{R6}
$$

dominates a positive multiple of Lebesgue measure on some open rectangle $I\times J$ with $s\in J$.

**Proof.** Choose a smooth mean-zero $h_*$ attaining $x_y(h_*+\phi)=s$ by the dipole observation following (R4). The two differentials there on a smooth direction $w$ are

$$
 w(y)-\frac1A\int w r_{h_*}\,d\Omega,\qquad
 w(y)-\frac1A\int w r_{h_*+\phi}\,d\Omega .
$$

They are independent. A linear dependence on mean-zero tests would be a dependence on all tests since both kill constants. Cancellation of the point mass requires coefficients summing to zero. The two remaining continuous densities differ since $\phi$ is nonconstant. Hence a pair of harmonic coordinate directions already has invertible Jacobian by polynomial density. Condition on all other coordinates near the residual of $h_*$. On a sufficiently small ball in the selected two coordinates the Jacobian stays close to its invertible center value, uniformly on a uniform-norm neighborhood of that residual. All resulting maps are injective there and their images contain a common rectangle about (R6) at $h_*$. For example compose with the inverse center Jacobian and apply contraction mapping to solve for each target on a smaller ball, using derivative error below $1/2$. The two Gaussian densities have a positive lower bound on that coordinate ball, the absolute Jacobian is bounded above, and the residual event has positive probability by support. Change variables and integrate. $\square$

**Theorem 1.** Under (R1), if for this single $y$ and $\phi$ there are finite-valued Borel functions $F,G$ on $[0,\infty)$ with $|G(t)|\to\infty$ as $t\to\infty$ and

$$
 V D(F(X_y))\subset D(G(X_y)),
 \tag{R7}
$$

then $\lambda$ is locally essentially bounded on the entire line. In particular (R2) gives infinite rank at all thresholds above the finite bound in §2.

**Proof.** By the closed graph theorem $V$ is bounded as a map between the two graph-norm spaces. Unitarity and the multiplication representation turn the bound into

$$
 1+|G(\lambda(x_y(h+\phi)))|^2
       \le C\,[1+|F(\lambda(x_y(h)))|^2]\quad\text{a.e.}
 \tag{R8}
$$

For a direct verification, test with indicators where the right side is bounded and exhaust the space. The lemma transfers (R8) to almost every pair on a rectangle through each desired output value. By Fubini fix one input value in $I$ giving a finite right side for almost every output in $J$. This bounds $\lambda$ essentially on $J$. Finite subcovers give the compact-interval result. $\square$

The input domain can be as small as that of a rapidly growing spectral function, while $G$ may tend to infinity arbitrarily slowly. Even the following bounded test suffices. For each integer $n\ge1$ require some finite $R_n$ such that

$$
 \left\|1_{(R_n,\infty)}(X_y)\,V\,1_{[0,n]}(X_y)\right\|_{\rm ess}<1 .
 \tag{R9}
$$

The essential norm here is distance to the compact operators. After multiplication by $V^*$ on the left the operator is a product of commuting characteristic functions. If nonzero it is an infinite-rank projection and has essential norm one. Thus (R9) implies $\lambda(x_y(h+\phi))\le R_n$ a.e. on the input band $\lambda(x_y(h))\le n$. On any rectangle from the lemma some such input band has positive measure. This proves the same conclusion as (R7). Just one $n$ is enough for survival if its band has positive measure in the rectangle through $s=0$.

There is also a two-angle version. For distinct good angles $y,z$, the joint law of $(x_y,x_z)$ dominates Lebesgue measure locally, with a positive constant on each sufficiently small rectangle, about **any** prescribed pair of values. Indeed choose smooth bumps $\chi_y,\chi_z\in[0,1]$ of disjoint, sufficiently small supports taking value one at their centers. For desired densities $a_1,a_2>0$, set $r=a_1\chi_y+a_2\chi_z+c(1-\chi_y-\chi_z)$ with $c>0$ chosen to give integral $A$. Center $\log r$ by its mean. The two differentials are independent by the distinct point masses. Apply the same local argument as above. Thus if $D(F(X_y))\subset D(G(X_z))$, (R8) holds for Lebesgue almost every pair on the plane, by a countable cover. One finite input value then gives a **global** essential bound. The same follows from a single bound (R9) with $X_z$ on the left, no translation, and a nonzero input projection.

A finite source pulse is unitary on the Hilbert space under (4.14). This fact alone does not imply (R7) or (R9) for an unbounded terminal observable. The tests specify the additional domain control that would suffice.


## 4. A single vector and the dipole momentum

Fix one good $y$ and use the coordinate $t$ in (R4). Let $P$ be the generator of translations in that coordinate, with the convention $P=-i\hbar\partial_t$ in the Lebesgue Schrödinger representation of the three dipoles. Denote the centered product Gaussian by $\Omega$. The inequalities below concern just **one** angle and a single dipole momentum. Define

$$
 G_*(u)=\frac{e^{iu}}{\log(e+u)},\qquad 0\le u<\infty .
$$

**Theorem 2.** Under (R1), each of the following is sufficient for (R3).

* For some $\sigma>1/2$, $G_*(X_y)\Omega\in D(|P|^\sigma)$. This uses one bounded continuous function vanishing at infinity. It gives local essential boundedness of $\lambda$.
* $\Omega\in D(X_y^{1/2})$ and $(1+X_y)^{-1/2}\Omega\in D(P)$. These also give local essential boundedness.
* For two nonzero times $s_1,s_2$ with irrational ratio, $e^{is_j X_y}\Omega\in D(P)$ for $j=1,2$. These also give local essential boundedness.
* $(1+X_y)^{1/2}\Omega\in D(|P|^{1/2})$, which includes the requirement that the vector exists in the Hilbert space. This gives $\exp(q\lambda)\in L^1_{\rm loc}(\mathbb R)$ for every finite $q>0$.

**Reduction.** For any test $F$ above, the asserted momentum regularity of $F(X_y)\Omega$ gives the same local Sobolev regularity to $F(\lambda(x))$ in one Lebesgue variable $x$. To see this, discard any excess regularity above order one. Use the partial Fourier transform in $t$ and Fubini. On almost every residual slice the product of $F(\lambda(x_y))$ with a strictly positive Gaussian in $t$ has the indicated Sobolev regularity. Choose one common slice for all tests. Division by the Gaussian on compacts and change of variable (R4) preserve local $H^\sigma$ by the chain rule at order one and by the difference quotient integral at $0<\sigma<1$. The derivative and its reciprocal are bounded on compact preimages, and $x_y$ covers the line.

**First test.** The function $G_*(\lambda)$ has a continuous representative $g$ locally Hölder of any order $0<\alpha<\min(\sigma-1/2,1/2)$. For example after localization use Fourier inversion with $|e^{ih\xi}-1|\le 2|h\xi|^\alpha$ and Cauchy–Schwarz. On the open set where $g\ne0$, recover a continuous representative of $\lambda$ by $u=\exp(1/|g|)-e$. The identity $g=G_*(u)$ holds there by continuity. A finite endpoint of a component would require $u\to\infty$ at that endpoint. Starting at an interior point and going toward the endpoint, take successive first visits to $u=n\pi$ for large integers $n$. The values of $g$ there alternate in sign with magnitude $1/\log(e+n\pi)$. The Hölder estimate forces the separations to be at least $c(\log(e+n\pi))^{-1/\alpha}$. Their sum diverges. This contradicts the finite endpoint. Since $g\ne0$ almost everywhere, that open set must be the whole line. This proves the first test.

**Second test.** Now $g=(1+\lambda)^{-1/2}$ has a locally absolutely continuous representative with square-integrable derivative on compacts. Also $\lambda\in L^1_{\rm loc}$ by the first moment and the lower density bound after (R4). A zero at $x_0$ would give $|g(x)|^2\le C|x-x_0|$ nearby by Cauchy–Schwarz, contradicting this integrability. Invert on compacts.

**Third test.** Each continuous representative of $e^{is_j\lambda}$ on a compact interval is circle-valued and absolutely continuous. It admits an absolutely continuous real lift $\theta_j$ there, by integration of the imaginary part of the logarithmic derivative. Then $s_2\theta_1-s_1\theta_2$ takes values in $2\pi(s_2\mathbb Z-s_1\mathbb Z)$ almost everywhere. An absolutely continuous real function with almost everywhere countable range is constant. Indeed at almost every point of each level set its derivative exists and vanishes, by the density theorem, so its derivative vanishes almost everywhere. Irrationality now fixes both integers in $\theta_j=s_j\lambda+2\pi k_j$ uniquely almost everywhere. This gives the asserted bound.

**Fourth test.** We recall an elementary endpoint estimate. For $f\in H^{1/2}(\mathbb R)$ with norm $a>0$ decompose into frequencies below and above $R\ge2$. Then

$$
 \|f_{\le R}\|_\infty\le C a\sqrt{\log R},\qquad
 \|f_{>R}\|_2^2\le a^2/R .
$$

These follow by Cauchy–Schwarz and Plancherel. At level $d$ large compared with $a$, take $R=\exp(d^2/(4C^2a^2))$. The measure of $\{|f|>d\}$ is at most $4a^2/(Rd^2)$. On a bounded interval this proves integrability of $\exp(c|f|^2/a^2)$ for a universal small $c>0$ by integrating the tail. For each fixed $f$ it also gives integrability of $\exp(q|f|^2)$ for **every** finite $q>0$. Split off a bounded low-frequency part to leave a remainder of arbitrarily small $H^{1/2}$ norm and use $|u+v|^2\le2|u|^2+2|v|^2$. Apply this to smooth cutoffs of $\sqrt{1+\lambda}$ equal to that function on the desired compact intervals. This proves the fourth test. $\square$

None of these tests requires the shifted vector to be in the domain of the **exponential** of $X_y$. Conversely, the common-domain assertion about derivatives of (4.14) for smooth smearings concerns the canonical fields. It does not show that any of the vectors in Theorem 2 belong to the required dipole momentum domains after applying a nonlinear terminal field at a point.


## 5. The critical order with one bounded observable

There is a stronger test. It uses a bounded continuous function vanishing at infinity and **no moment assumption on $X_y$**. Set

$$
 \Gamma(u)=(1+u)^{-1/4}e^{iu},\qquad u\ge0.
$$

**Theorem 3.** Under (R1), if for one good angle

$$
 \Gamma(X_y)\Omega\in D(|P|^{1/2}),
 \tag{R10}
$$

then $\exp(q\lambda)$ is locally integrable for every finite $q>0$. Consequently under (R2) some fixed finite window has infinite rank.

The proof uses a planar line integral. One cannot simply invert a continuous representative at this regularity. At the critical Sobolev index such a representative need not exist.

**Lemma.** Let $u$ be a nonnegative measurable function finite almost everywhere on an open interval. If $T=\Gamma(u)$ belongs locally to $H^{1/2}$, then on every bounded interval $J$ with closure in the open interval,

$$
 2(\sqrt{1+u}-1)=h+b,\qquad
 h\in H^{1/2}(\mathbb R),\qquad b\in L^\infty(J)
 \tag{R11}
$$

almost everywhere on $J$.

**Proof.** Regard complex numbers as pairs of real coordinates. Multiply $T$ by a smooth cutoff between zero and one supported compactly in the open interval and equal to one near $\overline J$. Continue the result by zero, using $T$ also for this extension. It lies in $H^{1/2}(\mathbb R;\mathbb R^2)$ with $|T|\le1$.

**Step 1. Recover truncated primitives on the spiral.** Let $\chi$ be smooth nondecreasing on $[0,\infty)$, zero through one and equal to one from two onward. For integers $m\ge3$ use the one-form on $\mathbb R^2$

$$
 \alpha_m(z)=\chi(m|z|)(-z_2\,dz_1+z_1\,dz_2).
$$

Its norm on the unit disk and the norm of its first derivative there are bounded uniformly in $m$. In differentiating the cutoff the factor $m$ is multiplied by $|z|\le2/m$ on the transition. On the spiral take the primitive

$$
 L_m(v)=\int_0^v\chi\big(m(1+s)^{-1/4}\big)(1+s)^{-1/2}\,ds .
$$

Indeed $L_m'(v)=\alpha_m(\Gamma(v))[\Gamma'(v)]$. For each fixed $m$ there is a smooth real $F_m$ on the plane, constant outside a compact set, satisfying on the whole spiral

$$
 F_m(\Gamma(v))=L_m(v),\qquad dF_m(\Gamma(v))=\alpha_m(\Gamma(v)).
 \tag{R12}
$$

Here no uniform bounds on $F_m$ are asserted. To construct it, the primitive is already constant and the one-form zero on a tail. On a slightly extended compact embedded initial arc, write points in a tube as $\Gamma(v)+a n(v)$ using a smooth unit normal. Use $L_m(v)+a\alpha_m(\Gamma(v))[n(v)]$. Subtract the tail constant, cut off in the tube by a smooth function equal to one near the required arc, then restore the constant. Extend the arc and the formula a little past the initial endpoint before cutting off. The radius is strictly decreasing, so the portion where the formula differs from the constant can be kept disjoint from the remaining tail. This verifies the full differential in (R12).

**Step 2. A boundary estimate uniform in the truncation.** With $x\in\mathbb R$ and $t>0$ let $W(x,t)=P_t*T(x)$ be the Poisson extension to the upper half-plane. Then $|W|\le1$ and

$$
 \int_{t>0}|\nabla W|^2\,dx\,dt\le C\|T\|_{H^{1/2}}^2 .
$$

Both properties follow from the positive Poisson kernel and its Fourier multiplier $e^{-t|\xi|}$. For $\psi\in C_c^\infty(J)$ put $\Psi(x,t)=\eta(t)(P_t*\psi)(x)$ with $\eta$ smooth, equal to one near zero, $0\le\eta\le1$ and zero for $t\ge1$. Stokes' formula for the one-form $\Psi\,W^*\alpha_m$ gives

$$
 \big\langle (L_m(u))',\psi\big\rangle
 =\int_{t>0} d\Psi\wedge W^*\alpha_m
      +\int_{t>0}\Psi\, W^*(d\alpha_m).
 \tag{R13}
$$

Use orientation $dx\wedge dt$ so the bottom boundary runs toward increasing $x$. Here $W^*$ denotes pullback of differential forms.

For detail on the trace in (R13), first work above $t=\delta>0$, cutting off in $x$ and passing to infinity by the $L^2$ bounds on $\Psi$ and $\nabla W$. At the boundary $W(\cdot,\delta)\to T$ and $\Psi(\cdot,\delta)\to\psi$ strongly in $H^{1/2}$, while $\partial_x W(\cdot,\delta)\to T'$ in $H^{-1/2}$. For fixed $m$, the coefficients $\Psi\,\alpha_m(W)$ converge strongly in $H^{1/2}$ to $\psi\,\alpha_m(T)$. The same holds with $dF_m$ in place of $\alpha_m$. This is continuity of smooth composition on these uniformly bounded ranges. In the difference quotient norm, extract from each subsequence a further one with almost everywhere convergence and with a common square-integrable majorant for the divided differences, by summing the differences along a rapidly converging subsequence. Apply the Lipschitz bound on the range and dominated convergence. Apply the same argument in $L^2$ to the values, using that the product contains $\Psi$. Thus the limiting pairings with $T'$ agree by (R12), since $\psi$ is supported in $J$. For the $dF_m$ pairing the ordinary smooth chain rule and integration by parts give the distributional derivative of $F_m(T)=L_m(u)$ on $J$ in the limit. One may subtract the constant $F_m(0)$ when taking the $L^2$ limit. This justifies the boundary term even for a discontinuous trace.

The first integral on the right of (R13) defines a distribution $D_m$ on the full line with

$$
 \|D_m\|_{H^{-1/2}(\mathbb R)}\le C\|\nabla W\|_2 ,
$$

by $\|\nabla\Psi\|_2\le C\|\psi\|_{H^{1/2}}$. The second defines a finite signed measure $\mu_m$ there of total variation at most $C\|\nabla W\|_2^2$, by $|\Psi|\le\|\psi\|_\infty$ and $|W^*(d\alpha_m)|\le C|\nabla W|^2$. These bounds are independent of $m$. Both integrals are absolutely convergent.

**Step 3. Take one primitive and remove the truncation.** For the high frequencies $|\xi|\ge1$ of $D_m$ divide its Fourier transform by $i\xi$. This gives $h_m$ bounded uniformly in $H^{1/2}(\mathbb R)$. The low-frequency part is uniformly bounded pointwise by Cauchy–Schwarz and has a uniformly bounded primitive on $J$. A primitive of $\mu_m$ is uniformly bounded by its total variation. Hence on $J$

$$
 L_m(u)=h_m+b_m+c_m
$$

with $b_m$ uniformly bounded in $L^\infty(J)$ and $c_m$ constant. The constants are uniformly bounded too. On a fixed positive-measure subset of $J$ the original $u$ is bounded, so $L_m(u)$ is bounded there and one can average the identity. Now $L_m(u)$ increases to $2(\sqrt{1+u}-1)$. The uniform $L^2(J)$ bound gives this limit in $L^2$ by monotone and dominated convergence. Weak compactness of the Sobolev ball and weak-* compactness of the $L^\infty$ ball give (R11). $\square$

For Theorem 3 apply the reduction of §4 to (R10), then the lemma with $u=\lambda$. On compact intervals the endpoint estimate of §4 gives integrability of $\exp(q|h|^2)$ for every finite $q>0$. Equation (R11) therefore gives the same conclusion for $\exp(q\lambda)$. This proves Theorem 3. $\square$

In (R10) one can equivalently integrate the squared displacement norm of the single vector against $ds/s^2$ for $0<|s|<1$. This follows by the spectral theorem for translations, since $\int_{\mathbb R}|e^{is\xi}-1|^2\,ds/s^2=C|\xi|$ and the omitted tail is bounded. The winding factor in $\Gamma$ is important for this argument. It recovers an increasing primitive even when the radius approaches zero.


## 6. Sharpness and the distinction from the field equations

Here is an exact test of the logical role of (R10). For $x\ne0$ put

$$
 \lambda(x)=\log^+\frac1{|x|},\qquad \lambda(0)=0,\qquad
 \widehat\Xi_y(v)=g(v)\lambda(x_y) I .
 \tag{R14}
$$

Use $g(v)=\int_\epsilon^v s\,w(s)^2\,ds/4$ with $w$ smooth, supported strictly inside $(\epsilon,1)$ and normalized to give $g(1)=1$. Thus $g=1$ on a nondegenerate final interval. The model satisfies (R1)–(R2) and can even be written as a cumulative first square with velocity $w(v)\sqrt{\lambda(x_y)}$. It replaces the nonlinear reconstruction (A.44)–(A.45b). It tests the regularity criteria and does not settle (5.48c).

**Empty windows.** Almost every $h$ is nonconstant and $C^1$. Since the mean of $r_h$ is $r_0$, $x_y$ as a function of $y$ takes values on both sides of zero. Join two such points by a smooth embedded arc on the sphere and take a sufficiently narrow rectangular strip about that arc. Every parallel arc in it still crosses an entire fixed interval $[-d,d]$ and the coordinate area Jacobian is bounded below by a positive constant. On each arc the map to $x_y$ has a uniform Lipschitz constant $K$. The preimage of every Borel $E\subset[-d,d]$ therefore has length at least $|E|/K$ because its image covers $E$. The angular integral of $e^{\lambda(x_y)}$ is infinite by comparison with $\int_0^d dx/x$. The positive continuous density on each such sphere and the final interval of $v$ give infinite scalar cost almost surely, so the finite-cost domain is zero.

**All lower momentum orders pass.** In fact for each globally Lipschitz function $F$ on $[0,\infty)$ and every $0<\sigma<1/2$,

$$
 F(X_y)\Omega\in D(|P|^\sigma) .
 \tag{R15}
$$

This includes $\Gamma$, the identity and the square-root test. We give the estimates in the full Gaussian, with no cutoff on the other modes.

Write $h=t\varphi+k$ with $\varphi(z)=y\cdot z$ and $B=\|k\|_\infty$. Conditional on $k$, the density of $t$ is Gaussian with variance fixed positive and mean $m$ bounded by $C B$ in absolute value. This follows by the finite-dimensional dipole conditioning, since the other two dipole coefficients are bounded by a constant times $B$. Comparing (R4) with the zero-residual tilted sphere gives

$$
 \partial_t x_y(t\varphi+k)
 \ge e^{-2B}\big(1-\coth t+1/t\big)
 \ge \frac{c\,e^{-2B}}{1+|t|}.
 \tag{R16}
$$

The middle expression has its continuous value at zero and the bound follows from its strict positivity and asymptotics at both infinities. For $|d|\le1$ the conditional distribution of $x(t+d)=x_y((t+d)\varphi+k)$ has density bounded by $C e^{2B}(1+B)$, by taking the supremum of the translated Gaussian density times $1+|t+d|$. This is integrable over $k$. Indeed the independent harmonic variances in the $H^4$ norm have finite sum, so $\mathbb E e^{c_0\|h\|_{H^4}^2}<\infty$ for sufficiently small $c_0>0$ by the one-coordinate Gaussian integral and convergence of its product. Bound $B$ by this Sobolev norm times a constant. Thus the laws of $x(t+d)$ have a common finite density bound and $\lambda(x(t+d))$ has uniformly bounded moments of every finite order.

For $0<|d|<1/8$, $|x(t+d)-x(t)|\le2|d|$. Off $|x(t)|\le4|d|$ the absolute change in $\lambda$ is at most $C|d|/|x(t)|$ by integration along the segment, up to a null event. Its squared integral is $O(|d|)$ by the density bound. On the excluded band both arguments have magnitude at most $6|d|$. For either argument $z$, subtract $\log(1/|d|)$ from $\lambda(z)$ there. The integral of the squared difference is bounded by

$$
 C\int_{|z|\le6|d|} \big|\log(|d|/|z|)\big|^2\,dz=O(|d|).
$$

Combining the two bounds gives $\mathbb E|\lambda(x(t+d))-\lambda(x(t))|^2=O(|d|)$. This also controls $F\circ\lambda$ by Lipschitz continuity. To pass to the translated vector in Lebesgue coordinates include the Gaussian amplitude. With $p$ the conditional density of $t$, the ratio $\sqrt{p(t+d)/p(t)}$ differs from one by $O(|d|)$ in conditional $L^4(p\,dt)$ uniformly in $k$, by the Gaussian exponential moment of $t-m$. Multiply by $F(\lambda(x(t+d)))$, uniformly bounded in joint $L^4$ by the moment assertion. The extra squared norm is $O(d^2)$. We conclude that

$$
 \|(e^{idP/\hbar}-I)F(X_y)\Omega\|^2=O(|d|) .
 \tag{R17}
$$

Integrating against $|d|^{-1-2\sigma}$ near zero proves (R15). The constants are uniform for $F(u)=e^{isu}$ over bounded sets of $s$. Thus even the averaged phase criterion of [the dipole correlation note](dipole_criterion.md) would fail with a big-O bound in place of its little-o bound. The critical order in Theorem 3 cannot be reduced in this class.

**Consequences and limits.** When the local exponential integrability holds on the entire line as in Theorem 3, (R5) on the bands $\|h\|_\infty\le n$ for all integers $n$ also proves density. Indeed the scalar upper bound is finite almost surely, so cutting a vector off where this bound exceeds an increasing threshold gives a dense finite-cost domain. Local integrability only near zero guarantees survival and already suffices for a contradiction to universal finiteness if the specified clock obeys these hypotheses. The paper's finite-occupation source calculations do not by themselves control (R10). They concern different vectors. The unresolved task is to verify a survival test or to prove loss of the domain for the prescribed nonlinear fields.


The failure for lower orders can even hold for **every bounded Borel test** at once. Replace $\lambda$ in (R14) by $\lfloor\lambda\rfloor$. The nonintegrable lower bound still holds with an extra factor $e^{-1}$. A bounded test of this new profile can change under displacement $d$ only within $2|d|$ of one of the jump locations $\pm e^{-n}$ or at zero, modulo null sets. Their union of neighborhoods has length $O(|d|\log(1/|d|))$ as only $O(\log(1/|d|))$ jumps lie outside $[-4|d|,4|d|]$. The bounded density and Gaussian displacement estimate give (R15) simultaneously for all such tests.

## 7. Sharp decay of the bounded observable at the critical order

Theorem 3 also holds with the **faster-decaying** filter

$$
 \Gamma_{1/2}(u)=(1+u)^{-1/2}e^{iu}.
 \tag{R18}
$$

This exponent is sharp within the power family $\Gamma_\beta(u)=(1+u)^{-\beta} e^{iu}$, $\beta>0$, at momentum order $1/2$.

**Proof at the endpoint.** Use $T=\Gamma_{1/2}(u)$ in the argument of §5. In Step 1 take instead

$$
 \alpha_m(z)=\chi(m|z|)\frac{-z_2\,dz_1+z_1\,dz_2}{|z|},\qquad
 L_m(v)=\int_0^v\frac{\chi(m/\sqrt{1+s})}{\sqrt{1+s}}\,ds .
$$

The one-form is extended by zero near the origin. Equation (R12) still holds with these choices on the new spiral. For $v\ge m^2$ the integral through $s=m^2/4-1$ gives $L_m(v)\ge m-2$.

In (R13) the distributions $D_m$ from the first integral now **converge strongly** in $H^{-1/2}(\mathbb R)$. Indeed $\alpha_m$ is bounded by one and converges pointwise including at zero. Its pullback converges in $L^2$ by domination by $|\nabla W|$, which gives the norm convergence on testing against $d\Psi$. The measures from the second integral satisfy

$$
 \|\mu_m\|_{\rm TV}=o(m) .
$$

In fact $\|d\alpha_m(z)\|\le Cm$ and $m^{-1}d\alpha_m(z)\to0$ at each $z$, including zero, so use dominated convergence against $|\nabla W|^2$. Step 3 gives strongly converging $h_m$ in $H^{1/2}$ and $\|b_m\|_\infty+|c_m|=o(m)$, where for $c_m$ we again average over a fixed subset with bounded $u$. Hence for all large $m$

$$
 \{x\in J:u(x)\ge m^2\}\ \subseteq\
 \{x\in J:|h_m(x)|\ge m/2\}\quad\text{up to null sets}.
$$

The endpoint estimate of §4 gives $\sup_m\int_J e^{q|h_m|^2}<\infty$ for each finite $q>0$. The split into a bounded low-frequency part and a small high-frequency remainder is uniform on a compact subset of $H^{1/2}$. This follows by using a finite norm net and the contraction bound for the high-frequency projections. Thus $|\{x\in J:u(x)\ge m^2\}|\le C_{q,J} e^{-qm^2/4}$. Sum over the slabs $m^2\le u<(m+1)^2$ choosing $q$ arbitrarily large. This proves all the required exponential moments. For $0<\beta<1/2$ the same implication follows by the Lipschitz map $z\mapsto z|z|^{1/(2\beta)-1}$ on the disk, applied after the local Sobolev reduction. $\square$

**Failure above the endpoint.** In (R14) take $F=\Gamma_\beta$, $\beta>1/2$. For small $\delta=|d|$, on $|x(t)|\le4\delta$ both values of $F\circ\lambda$ are bounded by $C(\log(1/\delta))^{-\beta}$ up to null sets. On $4\delta<|x(t)|\le\sqrt\delta$ the absolute difference is at most

$$
 \frac{C\delta}{|x(t)|(\log(1/\delta))^\beta}
$$

by differentiating $F$ and using $|x(t+d)-x(t)|\le2\delta$. Beyond $\sqrt\delta$ use $C\delta/|x(t)|$. Integrating the squares against the bounded density in §6 and including the Gaussian displacement error gives

$$
 \|(e^{idP/\hbar}-I)\Gamma_\beta(X_y)\Omega\|^2
 \le C\left(\frac{\delta}{(\log(1/\delta))^{2\beta}}
                         +\delta^{3/2}\right).
$$

This is integrable against $d\delta/\delta^2$ near zero. Thus the half-order test passes for every $\beta>1/2$ even though all finite windows are empty. The sharp endpoint result uses a single bounded complex function of the terminal focus at a single angle. Its use for (5.48c) still requires (R1)–(R2) and a proof of that vector estimate for the realized (4.16).
