# Finitely many translated raw area integrals can miss an eigenvector

The [dipole inequality](area_tilt.md) uses either a bounded normalized identity (D4) or a lower bound (D12) for the translate of a raw integral over a patch. Here we test a different hypothesis, exact translation of finitely many **whole-sphere** raw integrals. It does not suffice. There is an example for every prescribed number of consecutive moments, even when the normalized operator densities all commute.

## 1. The distinction

Use $g(y)=e^{c y_3}$, $c\ne0$, on the sphere with normalized probability measure $d\nu=d\Omega/(4\pi)$. Write

$$
       G_j=\int g(y)^j E_y\,d\nu(y)
       \qquad(j\in\mathbb Z)
 \tag{M1}
$$

for integrals of nonnegative forms of positive self-adjoint raw densities $E_y$. In this note the forms have dense domains, the operators $E_y,G_j$ are bounded below by positive constants, and their inverses are bounded. The actual operators may be unbounded. Write

$$
    Z=G_0^{-1/2}G_1G_0^{-1/2},\qquad
    Z_2=G_0^{-1/2}G_2G_0^{-1/2}
$$

using the bounded forms, since the scalar weights are bounded above and below.

For every fixed integer $J\ge2$ we construct such densities and a unitary $S$ satisfying

$$
                 S^j G_0 S^{*j}=G_j\quad(-J\le j\le J)
 \tag{M2}
$$

as self-adjoint operators, yet $S$ has a nonzero fixed vector. Here $S^{*j}=(S^*)^j$ also for negative integers. In particular (M2) yields the literal translated normalization

$$
               S Z S^*=G_1^{-1/2}G_2G_1^{-1/2},
 \tag{M3}
$$

which in this example cannot equal $Z^{-1/2}Z_2 Z^{-1/2}$. The order in the latter identity matters.

## 2. Smooth scalar densities with prescribed moments

Put $M=e^{|c|}$, fix $1<d<M$ and define $m(k)=\int g^k\,d\nu$ for all integers $k$. Choose nonnegative smooth functions $\chi_\pm$ supported in $g^{\pm1}>d$ and strictly positive on some open set there. There are real Laurent polynomials $P_\pm$ in powers $-J,\ldots,J$ such that

$$
           \int g^j \chi_\pm P_\pm(g)\,d\nu=m(j)
                         \qquad(-J\le j\le J).
$$

Indeed the Gram matrix of these powers against $\chi_\pm\,d\nu$ is positive definite. A Laurent polynomial vanishing there must vanish on an interval and hence identically.

Use the sign of $k$, taking $+$ at zero, and let

$$
          a_k(y)=g(y)^k+\varepsilon d^{|k|}
                       (1-\chi_\pm(y)P_\pm(g(y))).
 \tag{M4}
$$

Choose $\varepsilon>0$ small enough that $\varepsilon\|\chi_\pm P_\pm(g)\|_\infty\le1/2$. On the corresponding support $g^k\ge d^{|k|}$. We obtain

$$
    a_k\ge\tfrac12 g^k+\varepsilon d^{|k|},\qquad
    \int g^j a_k\,d\nu=m(k+j)\quad(-J\le j\le J).
 \tag{M5}
$$

The added lower bound is essential for the domains below. Also every fixed order derivative of $1/a_k$ is bounded by a constant times a polynomial in $1+|k|$ times $d^{-|k|}$. This follows by differentiating the reciprocal, using the first inequality and the polynomial factors from differentiating $g^k$.

## 3. Closed raw forms and the added atom

Let $\mathcal H=\ell^2(\mathbb Z)\oplus\mathbb C$. For absolutely summable $x=(x_k)$ write

$$
                   Lx=(x,\sum_k x_k).
$$

The images of finitely supported sequences span a dense subspace of $\mathcal H$. Indeed averages of arbitrarily many distinct standard basis vectors have coordinate sum one and norms tending to zero. Thus the closure contains the additional direction $e_*=(0,1)$ and then all of $\ell^2\oplus0$.

Define the raw form on

$$
 \begin{aligned}
  \mathcal D_y&=\{Lx:\sum_k a_k(y)|x_k|^2<\infty\},\\
          E_y[Lx]&=C\sum_k a_k(y)|x_k|^2 .
 \end{aligned}
 \tag{M6}
$$

We use the same notation for an operator and its form. Cauchy–Schwarz and (M5) show that $\sum |x_k|$ is bounded by a fixed constant times the weighted norm. Thus $Lx$ is well-defined and controlled by that norm, and the form is closed by completeness of the weighted sequence space. It is dense as just proved. Choose the constant $C$ so all $E_y\ge I$. Their logarithms exist and $E_y=e^{\log E_y}$.

For $v_k=(e_k,1)$ the inverse has the explicit formula

$$
        E_y^{-1}=C^{-1}\sum_k a_k(y)^{-1}|v_k\rangle\langle v_k|.
 \tag{M7}
$$

One verification is to apply the right side to a vector $u$ and pair in the form (M6) with $Lx$, obtaining $\langle Lx,u\rangle$. The sum converges in trace norm with all angular derivatives by the estimates in §2. This gives, in particular, smooth resolvents at zero and the measurability needed in (M1).

The form domain of $G_0$ is exactly

$$
       \mathcal D=\{Lx:\sum_k m(k)|x_k|^2<\infty\}.
$$

Indeed finite cost requires membership in $\mathcal D_y$ for almost every $y$. Membership for even one $y$ ensures that the scalar component is the sum of the sequence, and Tonelli's theorem and (M5) give the asserted criterion and its converse. All $G_j$ have this same domain by two-sided bounds on the weight. The integral forms are closed as before. For the tested indices,

$$
             G_j[Lx]= C\sum_k m(k+j)|x_k|^2
                          \qquad(-J\le j\le J).
 \tag{M8}
$$

Let $S^*$ be the bilateral shift $e_k\mapsto e_{k+1}$ on the first summand and identity on the second. The coordinate sum is unchanged by the shift. Thus $G_0[S^{*j} Lx]=C\sum_k m(k+j)|x_k|^2$, with domain $\mathcal D$ since $m(k+j)/m(k)$ is bounded above and below for each fixed $j$. This proves (M2), with the sign fixed by the raising shift being $S^*$. The vector $e_*$ is fixed by $S$ and belongs to none of the raw form domains. The equations hold on the whole space for the corresponding bounded inverses. Restricting to such inverse tests does not lose the example.

## 4. The normalized columns

Define a unitary $U:\mathcal H\to\ell^2(\mathbb Z)$ by

$$
       (Uu)_k=\sqrt{C m(k)}\,x_k,\qquad
                    G_0^{-1/2}u=Lx .
$$

It is isometric by (M8) at zero, and onto since $G_0^{-1/2}$ maps onto $\mathcal D$. In these coordinates the density obtained by the ordering of (5.2a) is

$$
         w_y=G_0^{-1/2}E_yG_0^{-1/2}
             =U^*\operatorname{diag}\big(a_k(y)/m(k)\big)U
 \tag{M9}
$$

in form notation. Indeed substitute $Lx$ in (M6), also obtaining the domain of the diagonal form. These densities strongly commute. They are bounded at every $y$ with $M^{-1}<g(y)<M$, since $m(k)$ grows at least as a positive constant times $D^{|k|}$ for any fixed $1<D<M$ by integrating over caps, and one can take $D>\max(g(y),g(y)^{-1},d)$ at such a point. The normalization $\int w_y\,d\nu=I$ holds on every vector in the sense of forms by (M5). The square roots are positive self-adjoint and injective.

Under the same unitary $Z$ has diagonal entries $\alpha_k=m(k+1)/m(k)$ and $Z^{-1/2}Z_2 Z^{-1/2}$ has entries $\alpha_{k+1}$. The numbers $\alpha_k$ are strictly increasing by strict Cauchy–Schwarz for the nonconstant $g$. Hence an identity

$$
                 S Z S^*= Z^{-1/2}Z_2 Z^{-1/2}
$$

would force $U S U^*$ to map each $e_k$ to a phase times $e_{k-1}$. Such a bilateral shift has no eigenvectors. This directly verifies the failure of the normalized identity despite (M3). No commutation of the **raw** densities is asserted.

## 5. Scope

The number $J$ is fixed before the construction. With a single family satisfying (M2) for every positive integer $j$ the conclusion changes. Indeed on $g\ge d>1$ a positive injective patch integral $B$ gives $G_j\ge d^j B$ for all $j>0$. Thus $(I+G_j)^{-1}\to0$ strongly by resolvent order and spectral calculus, contradicting a fixed expectation on an eigenvector of $S$. For the assumptions of (D12) a single patch already suffices. The model does not satisfy that patch inequality.

This comparison addresses an operator implication concerning normalization and finitely many raw moments. It replaces the area fields of [v4](https://arxiv.org/pdf/2611.34924v4) and does not prescribe the logarithms to be linear quantum coordinates with a vanishing angular average. No pointwise translation law for these logarithms or their exponentials, represented canonical shear, or gravitational dynamics has been assumed or derived. The example is not a counterexample to (5.48c).
