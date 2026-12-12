# Preparing exact Gaussian sectors at a single area

[The history obstruction](incoming_admissibility.md) uses a sequence of disjoint pulses accumulating inside the time interval. Here the finite pulses return every auxiliary mode to its vacuum. The resulting sharp-area vectors have **exactly prescribed product-Gaussian laws on the finite canonical variables**. We consider a change of the second radial-zero widths, and separately a family that changes no measurement law on the variables occurring in (4.16) and (5.5) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4).

The right framework for this test is an enlarged representation with the finite incoming rules and (IA2) for the indicated histories. The whole history is not a (C.7) evolution. As shown below, admitting these histories on the single space $K_A$ is impossible. We use no new condition on the physical clock until §3.

## 1. Prescribing a product on a chosen channel

Use the centered Gaussian product at fixed $A>0$ and the ordinary widths common to angular labels in each radiation channel. In each degree-$\ell$ angular basis of the second radial-zero channel, enumerate the real modes in order of degree. Write $i=1,2,\ldots$ for the successive sites. Choose a normalized Schwartz vector $w_i$ on each site, with uniformly bounded Schwartz seminorms in standardized variables. Let $v_i$ be its original vacuum. All other sites are intended to remain in their original vacuum.

For each $i$ reserve $i$ fresh auxiliary modes $B_i$ from a different fixed radial radiation channel, in order of angular degree. Put $u_i$ for their vacuum and $e_i$ for their all-level-$3$ product vector. In the product of site $i$ and its auxiliaries put

$$
       a_i=v_i\otimes u_i,\qquad b_i=v_i\otimes e_i,\qquad
       c_i=w_i\otimes u_i.
$$

For orthogonal unit vectors $x,y$ define the self-adjoint operator

$$
        K(x,y)=i(|y\rangle\langle x|-|x\rangle\langle y|).
$$

Then $e^{-i\pi K(x,y)/2}x=y$. On the $i$-th interval apply two separated pulses with these angles, first for $K(a_i,b_i)$ and then for $K(b_i,c_i)$. The orthogonality needed in both steps comes from the auxiliaries, regardless of $\langle v_i,w_i\rangle$. Therefore the finite product takes the initial vacuum **exactly** to the desired product on the completed sites and vacuum on every auxiliary. This includes the case $w_i=v_i$.

Both generators have real Schwartz Weyl symbols. The cross symbol for $|3\rangle\langle0|$ has supremum $\sqrt{18/e^3}<1$ by the Hermite integral (TCa3) in [the chart estimates](tagged_chart.md). The single-site cross symbols of $w_i,v_i$ have uniformly bounded Schwartz seminorms by the ordinary linear change of variables and partial Fourier transform. Thus both pulse symbols are bounded by $C(\sqrt{18/e^3})^i$, and any fixed number of derivatives costs only polynomial factors in $i$. This uses equality of widths within each chosen channel. Use the same time intervals of length comparable to $i^{-2}$ and unit-integral bumps as in (IA4), now with two bumps per interval. Multiply the two symbols by $-\pi\hbar/2$ and their respective bumps in the action. The estimates of §2 there prove smoothness, boundedness with all fixed derivatives bounded, and completeness of the classical flow on smooth data. Every finite head uses exactly the Schwartz rule of (C.19).

If the history $F_w$ and tails are admitted as in §1 of the history obstruction, the vector $\zeta_w=S(F_w)\Omega_A$ has the product law $w_i$ on the designated sites and the original vacuum on every other site. Specifically, for every **finite product of Weyl operators**, (IA2) lets us compute the matrix element on a head long enough to have no tested label in the tail. None of the remaining, untouched labels occur in the tail either. The boost commutes as in (IA1), so $\zeta_w$ has sharp area $A$. The cyclic subspace generated from this vector by finite Weyl operations is unitarily the ordinary incomplete tensor product with reference $w$ by equality of all the inner products and density of the finite Weyl orbits. For density one may use irreducibility on every finite collection of coordinates. This conclusion does not identify $S(F_w)$ on every input with a product of the desired one-site transformations.

## 2. Two uncountable families

**Width changes only.** Write $p$ for standardized momentum on one selected site, so $v(p)=\pi^{-1/4}e^{-p^2/2}$. Take

$$
             w_\tau(p)=\tau^{-1/2}v(p/\tau),
                     \qquad 0<\tau\le1,                          \tag{GS1}
$$

on every selected label. This changes only the second radial-zero momentum widths by factor $\tau$ and the conjugate position widths by $1/\tau$. All positive radial frequencies, all centers and all other labels are unchanged. These are genuine product wavefunctions of the shape (4.9), with the high-frequency variances of (4.35) unaffected. A single common interval bounded away from zero suffices for uniform seminorms. The one-site expectation of $\cos(t\hat p)$ is $e^{-\tau^2 t^2/4}$. Its empirical averages at one fixed $t\ne0$ converge strongly on the corresponding cyclic space to that scalar, by the same variance estimate as (IA7) tested on finite products. Distinct $\tau$ therefore give orthogonal cyclic subspaces at the same area.

**Equal laws on the clock variables.** On the same sites choose

$$
            w_\lambda(p)=e^{i\lambda p^2}v(p),\qquad 0\le\lambda\le1 .
                                                                    \tag{GS2}
$$

These are sheared Gaussians. The complex quadratic phase changes the position variances, so we distinguish this family from (4.9). In the dimensionless conjugate position $x=i\partial_p$ the translation overlap gives

$$
         \langle w_\lambda,e^{it\hat x}w_\lambda\rangle
                        =e^{-t^2/4-\lambda^2 t^2}.                \tag{GS3}
$$

Indeed shift the momentum by $t$ and center the product of the two Gaussians at $t/2$. The oscillatory part is the Fourier transform of that Gaussian at $2\lambda t$. Again one real Weyl average separates all the cyclic spaces. At $\lambda=0$ one may simply use the original vacuum and unmodified representation. The same choices and conclusions hold if some finite prefix of the channel is left untouched. Conversely all the one-site **momentum** laws in (GS2) coincide exactly. By the first paragraph of §4 of the history obstruction, only momenta of this channel occur in the classical focusing data and area factors.

For an alternative construction of (GS2) without auxiliaries, take $\lambda>\sqrt{15}$ and change the scalar phase of $w_\lambda$ to make $\beta=\langle v,w_\lambda\rangle=(1+\lambda^2)^{-1/4}>0$. The cross Weyl symbol of $|w_\lambda\rangle\langle v|$ in $(x,p)$ has absolute value

$$
                2\beta\exp\!\left(-p^2-\frac{(x+\lambda p)^2}{1+\lambda^2}\right)
$$

up to reversal of the Fourier variable, by the Gaussian integral. Thus $2\beta<1$. Group the sites in successive blocks of lengths $m=1,2,\ldots$. With $v_m=v^{\otimes m}$ and $w_m=w_\lambda^{\otimes m}$ use one generator per block,

$$
        \frac{i(|w_m\rangle\langle v_m|-|v_m\rangle\langle w_m|)}
                  {\sqrt{1-\beta^{2m}}} .
$$

It is $K(v_m,(w_m-\beta^m v_m)/\sqrt{1-\beta^{2m}})$. A rotation by $\arccos(\beta^m)$ maps the block vacuum to $w_m$. The symbol bounds are now geometric in $m$ with factor $2\beta$. The proof uses complete heads, without a requirement that a partially omitted block vanish.

## 3. Tests for one common clock

Write $P_n$ for a common sequence of spectral projections through readings $n=1,2,\ldots$ in the ambient representation, and $\mathcal M$ for the closed span of their ranges. Allow the zero extension in (C.14).

* If a vector in the Gaussian cyclic space of (GS1) has any nonzero component in $\mathcal M$ for uncountably many $\tau$, some single $P_n$ has nonseparable range. Indeed (IA15) holds for every pairwise orthogonal family of subspaces. In particular imposing (5.24) for the whole interval of those width choices in **one common representation with the same clock** is incompatible with (5.48c) at all finite thresholds. The result concerns one operator. It does not compare dimensions of unrelated choices of extension $\omega$.
* In (GS2), let $\mathcal B$ be generated as a von Neumann algebra by all finite canonical Weyls omitting the position phases of the changed modes, retaining their momentum phases. All vectors $\zeta_\lambda$ have identical expectations on $\mathcal B$. This follows first on finite products by the momentum law and then on $\mathcal B$ by normality of vector functionals. In particular if $P_n$ belongs to this algebra and has positive vacuum response, its range is nonseparable. It suffices even that its **scalar** expectations in these vectors are obtained by the same limits of expectations on the indicated products. There is no interchange with a sum over all the sectors.
* For the last test one can replace positive vacuum response by $P_n K_A\ne0$ if $P_n$ has the same membership property. Some product of a finite-label vector with the untouched vacuum elsewhere has positive expectation in $P_n$, by density and positivity. Start the construction after its last occupied selected label and choose all auxiliaries outside the finite support. The first product argument goes through with that finite-label vector in every sector, since the heads and tails commute with operations on those labels. Orthogonality is still detected by (GS3).

For instance, membership holds for a clock projection constructed by taking common weak limits of bounded spectral effects on the indicated variables in the whole represented space. This is a sufficient test, not a proof that the specific ordering and domain of (4.16) have such a common realization. In particular an incoming projection that vanishes throughout the domain of testing still gives no contradiction.

## 4. Gaussian widths on sparse subsets

Can one transfer a positive reading to uncountably many **real** product Gaussians of type (4.9) even though a change of width changes the momentum law? There is a useful sufficient condition on the limiting probabilities. The construction modifies an infinite set of angular labels in a single radial-zero channel. It leaves all positive frequencies alone. It permits nonuniform angular widths at radial index zero. The uniform family in §2 does not need this last freedom.

Let $S$ be a random subset of the positive integers, choosing $i$ independently with probability $\delta_i=1/(i+1)$. Fix $0<\tau<1$. On sites $i$ of the selected channel use (GS1) if $i\in S$ and the original vacuum otherwise. Use §1 with these choices and denote the resulting unit vector by $\zeta_S$. Let $\mu_S$ be its product probability law for the selected momenta alone, let $\mu_0$ be the original product law, and write $\mathbb P$ for the law of $S$.

**The scalar test.** Let $P$ be any ambient orthogonal projection. Suppose there is a sequence of common Borel functions $f_n$ of the selected momenta, $0\le f_n\le1$, with

$$
 \begin{split}
    \langle\Omega_A,P\Omega_A\rangle
                &=\lim_n \int f_n\,d\mu_0>0,\\
    \langle\zeta_S,P\zeta_S\rangle
                &=\lim_n \int f_n\,d\mu_S\qquad(\mathbb P
                                          \text{-almost every }S).
 \end{split}                                                        \tag{GS4}
$$

Then $P$ has nonseparable range. The functions can include expectation over all unmodified coordinates, and need not be symbols of a spectral exponential. Finite ordinary effects reducing the selected momenta have such conditional probabilities when constructed identically in every sector. We require convergence of the scalar expectations alone. This includes a single common measurable response by using a constant sequence.

**Proof.** The mixture $\nu=\int\mu_S\,d\mathbb P(S)$ is equivalent to $\mu_0$. In one coordinate let

$$
                h(p)=\tau^{-1}\exp(-(1/\tau^2-1)p^2).
$$

The density for the first $k$ coordinates is

$$
               Z_k=\prod_{i\le k}(1+\delta_i(h(p_i)-1)).
$$

It is a mean-one martingale under $\mu_0$, with bounded second moments since $h$ is bounded and $\sum\delta_i^2<\infty$. Thus it has an $L^2$ limit $Z$, and this gives the density of the mixture by testing cylinders. Moreover $Z>0$ almost surely. The sum of the centered independent increments $\delta_i(h(p_i)-1)$ converges almost surely by summability of the variances, and the sum of squares is finite almost surely. Expanding the log of each factor outside a finite prefix proves convergence to a finite real logarithm, since every factor is strictly positive. This proves equivalence.

Take a weak-star limit $f$ of a subsequence of the $f_n$ in $L^\infty(\mu_0)$. This is possible by separability of $L^1$ for the countable product. Then $0\le f\le1$ and $\int f\,d\mu_0>0$. Since $Z>0$, dominated convergence in the outer law and weak-star convergence on the chosen subsequence give

$$
           \int \langle\zeta_S,P\zeta_S\rangle\,d\mathbb P(S)
                    =\int f Z\,d\mu_0>0.                           \tag{GS5}
$$

Here and in (GS4) one can use measurable versions given by the scalar integrals, without assuming strong measurability of the vectors $S\mapsto\zeta_S$ in a nonseparable Hilbert space. In particular the order of integration does not require integrating vector-valued states.

If $S$ and $S'$ have infinitely many differences then the two finite-Weyl cyclic spaces are orthogonal. Use the empirical means of the bounded momentum tests from §2 along an infinite subset on which one choice is always changed and the other always unchanged. For each fixed $S'$, the class of sets differing from it at finitely many sites is countable and has probability zero. Indeed every individual set has probability at most $\prod_i(1-\delta_i)=0$. Thus the positive-measure family in (GS5) contains uncountably many pairwise orthogonal choices, proving the claim by (IA12).

This test extends to countably iterated bounded pointwise limits of the scalar responses. More explicitly, consider a pair consisting of a number $p_0$ and a measurable function $p(S)$ with values in $[0,1]$. For a common Borel $f$ in $[0,1]$, the response pair

$$
              \left(\int f\,d\mu_0,\ S\mapsto\int f\,d\mu_S\right)
$$

depends, up to almost-everywhere equality, only on the $\mu_0$-class of $f$, by equivalence of the mixture. The set of all such pairs is sequentially closed for convergence of the number and almost-everywhere convergence of the functions. To see this take the same weak-star subsequence and test the second components against every bounded measurable function $g(S)$. The induced signed measure $\int g(S)\mu_S\,d\mathbb P(S)$ has bounded variation dominated by $\|g\|_\infty\nu$, so its density is in $L^1(\mu_0)$. This identifies the limiting second component as the displayed response to the weak-star limit. In particular separate sequential limits in resolution and in focusing cap are allowed when the corresponding scalar identifications are available. No assertion about an unrestricted net of limits in singular sectors follows.

### Limit of the method

A given $\mu_S$ for an infinite $S$ is singular relative to $\mu_0$, by the strong law on the changed sites and the different one-site momentum means. The **mixture** still has positive density. Thus merely specifying a projection in a direct sum of separately represented momentum algebras would not prove (GS4). One could deliberately keep the original summand and set the projection to zero on every inequivalent summand, without a common sequence as in (GS4). This distinction is relevant when passing from the incoming wavefunctions to the full space in (4.27).
