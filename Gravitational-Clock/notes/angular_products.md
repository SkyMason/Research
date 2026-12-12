# Angular locality survives weak limits of products and clock resolvents

This note uses the real spherical harmonics and equal angular Gaussian widths of §4.4 in [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). It treats the cap of (C.12) **before** removing it. It strengthens the fixed-cap conclusion of [the angular average estimate](angular_average.md) in a different direction.

We allow the capped focusing factors to mix corner variables arbitrarily, and make no assumption of a common operator core or convergence of the quadratic form values on tests. The key hypothesis is that the realized bounded factors at an angle use only the radiative oscillators at that angle, with identity on their orthogonal complement. In particular this concerns the realized spectral factors, not just their formal symbols.

**Consequence.** If at each fixed focusing cap the incoming clock resolvent is a weak operator limit of the indicated angularly local constructions, then each of its spectral projections acts as the identity on the entire radiation factor tensored with a corner projection. Raising the cap as in (C.14) preserves this property. Thus **every nonzero incoming window is infinite dimensional**. This argument gives no finite-cost vector. The conclusion for the actual clock remains conditional on how its bounded factors or resolvents are defined.

## 1. General setting

Use an auxiliary Hilbert space $\mathcal C$, a separable one-particle space

$$
 \mathcal H=L^2(S^2,d\Omega;\mathcal R)
$$

with $\mathcal R$ indexing radial frequencies and polarizations, and the symmetric Fock space $\mathcal F=\Gamma_s(\mathcal H)$. Vectors are in $\mathcal C\otimes\mathcal F$. Take inner products linear in the second variable. Write $u_L(y)$ for the unit angular evaluation vector in harmonics through degree $L$. For fixed $y$, the active one-particle space is a subspace of $u_L(y)\otimes\mathcal R$. The set of retained radial channels can depend on $L$. An active operator acts on the auxiliary and active Fock factors with identity on the complementary Fock factor. Its action on the active factor can change particle number without any upper bound.

Consider contractions at each cutoff of the form

$$
 S_i(\alpha)=V_i^* \,\alpha(y)\, C_i(y)\, V_i,\qquad
 (V_i f)(y)=(J_i(y)\otimes I) f .
 \tag{G1}
$$

Here $V_i$ is a contraction into $L^2(d\mu(y);\mathcal C\otimes\mathcal F)$ with $\mu=d\Omega/(4\pi)$, each $C_i(y)$ is an active contraction, and $|\alpha|\le1$ is a scalar angular mask. We allow more general bounded masks at the cost of their sup norms. The $J_i$ may depend on the cutoff. For the operator fields here and for their bounded approximants assume strong measurability on each vector for the fields and their adjoints, so they give multiplication operators on the indicated $L^2$ spaces. In the separable setting weak measurability of the bounded fields suffices. They can be unbounded corner multipliers with $\int J_i(y)^*J_i(y)\,d\mu\le I$ in the form sense, provided $V_i$ is a strong limit of the same construction with bounded multipliers and with adjoints converging strongly. This last property follows by truncating scalar multipliers and applying dominated convergence to the output-space truncations. For the arguments below it suffices to approximate each $S_i(\alpha)$ strongly for each mask at a fixed $L$. Additional contractions on $\mathcal C$ tensored with radiation identity can be inserted anywhere. Dependence on $L$ is suppressed.

Let $U=S_k(1)\cdots S_1(1)$, allowing those extra contractions. Use $k$ fixed while $L\to\infty$. Products with adjoints are included by replacing $C_i$ by its adjoint and conjugating masks.

**Theorem 1.** Every weak operator cluster point of these products as $L\to\infty$ belongs to $\mathcal B(\mathcal C)\otimes I_{\mathcal F}$. In fact for each fixed one-particle vector $f$ and fixed vectors $b,g$ supported in finitely many particle-number sectors,

$$
 D_U(f;g,b):=\langle g,U a^\dagger(f)b\rangle
                   -\langle a(f)g,U b\rangle\longrightarrow0 .
 \tag{G2}
$$

No creation or annihilation operator is applied to a vector of the form $U b$ in this formula.

## 2. An identity for angular regions avoided by the product

Suppose $\mathcal O$ is open and every mask in $U$ vanishes there. Then (G2) holds for $f$ supported in $\mathcal O$. The same is true with no factors, since auxiliary operators commute with creation.

**Proof.** Start with $w$ a finite sum of spherical harmonics with channel coefficients, and $r$ a scalar spherical polynomial. At each fixed tuple $(y_1,\ldots,y_k)$ consider the one-particle function

$$
 w(x)\prod_{i=1}^k(r(x)-r(y_i)).
 \tag{G3}
$$

Its angular degree is at most $\deg w+k\deg r$. For $L$ at least that large, it is orthogonal to every active space at the tuple, by evaluation at $y_i$. The product of the individual operators at the tuple acts by identity on that common one-particle direction's Fock factor. Hence the difference in (G2), evaluated there with (G3), vanishes. This uses only the tensor product identity between the two finite-particle test vectors, regardless of the intermediates.

Expand (G3) and integrate. This is legitimate first with bounded $J_i(y)$ by the ordinary product of weak integrals, or simple-function approximation in the strong topology on vectors. In each of the $2^k$ terms the scalar functions $r(y_i)$ merely multiply individual masks. Thus the result also holds for the allowed unbounded $J_i$ by approximation at fixed $L$ in this finite **expanded** identity.

For fixed $k,g,b$, the absolute value of each term is bounded by a constant times $\|w\|\max(1,\|r\|_\infty)^k$ by contraction and the finite-particle bounds. These bounds are independent of $L$. Therefore for every continuous $r$ and $w\in\mathcal H$ the expanded identity tends to zero as $L\to\infty$, by uniform polynomial approximation of $r$ and $L^2$ approximation of $w$. Take $r$ supported in $\mathcal O$ and equal to one on a compact subset there. If $w$ is supported in this subset, all terms with a factor $r(y_i)$ vanish by the masks. Only the term $w r^k=w$ remains. Exhaust $\mathcal O$ by compact subsets and use the same continuity in $w$. This proves the assertion. $\square$

In particular the assertion holds for a product in which some additional factors act on $\mathcal C$ alone, even if they were obtained by integrating a different mask. Such factors do not enter (G3).

## 3. Decomposition at the first factor inside a region

Partition the sphere up to a null set into finitely many disjoint open patches $\mathcal O_j$ with boundary of measure zero. Write $\chi_j=1_{\mathcal O_j}$. Split $f=\sum_j c_j w_j$ with $c_j=\|\chi_j f\|$, $w_j=\chi_j f/c_j$, omitting the zero terms. The $w_j$ are orthonormal. We first hold the partition fixed while $L$ increases.

Write $U^{(j)}$ for the product with every mask replaced by $1-\chi_j$, and $U_{<i}^{(j)}$ for its part preceding factor $i$ in order of application. All masks were initially one. Retain any auxiliary contractions in their original places. Write $U_{>i}$ for the unrestricted later factors. Telescoping gives

$$
 U-U^{(j)}=\sum_{i=1}^k U_{>i} V_i^*\,\chi_j C_i\, V_i U_{<i}^{(j)} .
 \tag{G4}
$$

The sum of $c_j D_{U^{(j)}}(w_j;g,b)$ tends to zero by §2. We control the differences using (G4). Put

$$
 R_{ij}=\chi_j V_i U_{<i}^{(j)} .
$$

**Two bounds.** For any fixed $b$,

$$
 \sum_j\|R_{ij}b\|^2\le i^2\|b\|^2 .
 \tag{G5}
$$

Indeed replace $U_{<i}^{(j)}$ by the unrestricted product $U_{<i}$. The $\ell^2$ norm over $j$ of the result is at most $\|b\|$ by disjointness. In the difference of the two products telescope using an unrestricted prefix and a restricted suffix, the reverse of (G4). Each of at most $i-1$ terms for index $j$ has norm at most $\|\chi_j V_h U_{<h}b\|$ at the changed factor $h$, all later maps being contractions. Each such array has $\ell^2$ norm at most $\|b\|$. The triangle inequality proves (G5).

For $b$ in sectors of total number at most $n_b$ we also have

$$
 \limsup_{L\to\infty}\sum_j\|R_{ij}a^\dagger(w_j)b\|^2
      \le(i^2+n_b)\|b\|^2 .
 \tag{G6}
$$

To prove this, consider the positive contraction $H_{ij}=R_{ij}^*R_{ij}$. Its middle factor $V_i^*\chi_j V_i$ acts only on the auxiliary space. All its other angular factors avoid $\mathcal O_j$. Therefore §2 applies to $H_{ij}$ and $w_j$. Move the creation on the input across $H_{ij}$ **in matrix elements**, with output test $a^\dagger(w_j)b$. Then use $a(w_j)a^\dagger(w_j)b=b+a^\dagger(w_j)a(w_j)b$ and apply §2 a second time to the adjoint pairing. This gives

$$
 \|R_{ij}a^\dagger(w_j)b\|^2
   =\|R_{ij}b\|^2+\|R_{ij}a(w_j)b\|^2+o(1).
$$

The number of terms is fixed at this stage. Sum, use (G5) and $\sum_j\|a(w_j)b\|^2\le n_b\|b\|^2$ to get (G6). Nothing in this step assumes the intermediate particle count is bounded.

**Finishing (G2).** In the first term of (G2), the sum over patches at factor $i$ in (G4) is bounded by

$$
 \max_j c_j
 \left(\sum_j\|\chi_j V_i U_{>i}^*g\|^2\right)^{1/2}
 \left(\sum_j\|R_{ij}a^\dagger(w_j)b\|^2\right)^{1/2}.
$$

The first square root is at most $\|g\|$. In the second term of (G2) use $\sum_j\|a(w_j)g\|^2\le n_g\|g\|^2$ for the output factor and (G5) for the input. We get

$$
 \limsup_{L\to\infty}|D_U(f;g,b)|
 \le\|g\|\,\|b\|\,\max_j c_j
       \sum_{i=1}^k\left(\sqrt{i^2+n_b}+i\sqrt{n_g}\right).
 \tag{G7}
$$

Refine the partition. The maximum tends to zero by absolute continuity of the integral of $\|f(y)\|_{\mathcal R}^2$. This proves (G2).

For a weak cluster point $U_\infty$ the identity in (G2) is now exact. With $g$ of radiation particle number zero it annihilates all matrix elements from a positive particle number to the radiation vacuum, by density of creation images. Taking adjoints gives the reverse direction. Move each creation in turn to the output test to find that all finite-particle matrix elements coincide with those of $\langle\Omega,U_\infty\Omega\rangle_{\rm rad}\otimes I_{\mathcal F}$. Boundedness and density prove Theorem 1. $\square$


## 4. The incoming clock with unbounded corner weights

Take fixed $A>0$, $\Delta=1-\epsilon>0$, and $R\ge0$ a fixed focusing cap. Include all corner and any auxiliary factors in $\mathcal C$. At each cutoff let $\rho_y$ be the nonnegative commuting radius multipliers on that space with $\int \rho_y^2\,d\Omega=A I$ and $a_c=\int\rho_y\,d\Omega$ having trivial kernel. They may change with the cutoff. Set

$$
 J_y=\sqrt{4\pi/A}\,\rho_y,\qquad
 B=\Delta A/a_c,\qquad
 C(y)=\Delta^{-1}\int_\epsilon^1 e^{\min(X_y(v),R)}\,dv .
 \tag{G8}
$$

The only spectral assumption besides positivity and measurability is that $C(y)$ acts on the auxiliary and active radiative factors. It may fail to commute with the area density or any individual corner multiplier. We have $I\le C(y)\le e^R I$. Also $V f(y)=J_y f$ is an isometry by the area normalization. Use the form definition of the capped clock $T$, with $S=V^* C V$,

$$
 q_R[f]=\langle B^{1/2}f,S B^{1/2} f\rangle,\qquad
 D(q_R)=D(B^{1/2}),\qquad I\le S\le e^R I .
 \tag{G9}
$$

This is (5.5) with the cap from (C.12), including both factors $\rho_y a_c^{-1/2}$ in their stated order. By Cauchy–Schwarz $a_c\le\sqrt{4\pi A}$ and $B\ge b_0 I$ with $b_0=\Delta\sqrt{A/(4\pi)}>0$. For $a>0$ the form resolvent is

$$
 (a+T)^{-1}=B^{-1/2}\big(S+a B^{-1}\big)^{-1}B^{-1/2}.
 \tag{G10}
$$

Indeed $B^{-1/2}$ is bounded onto $D(B^{1/2})$, and substitution in the weak resolvent equation proves (G10). The spectrum in the middle lies in $[1,e^R+a/b_0]$ before inversion.

**Theorem 2.** Every weak operator limit of (G10) at fixed $R$ and fixed $a>0$ is an auxiliary operator tensored with radiation identity. This includes the case of a common limiting corner distribution but no uniform pointwise bound for the densities over that distribution.

**Proof.** Approximate $1/x$ uniformly on the last compact interval by a polynomial. This approximates (G10) in norm to within the scalar uniform error divided by $b_0$. Each power of $S+a B^{-1}$ expands in the given order into finitely many terms covered by Theorem 1, after normalizing $C$ and the auxiliary factors by their uniform bounds. Therefore (G2) for the approximant tends to zero. The error in (G2) is controlled by the operator norm error times fixed test norms, independently of the cutoff. Let the polynomial error tend to zero after the angular limit. The final paragraph of §3 applies. $\square$

Suppose now that for each fixed positive integer $R$ these weak limits are the resolvents of the capped clocks in (C.12). They all belong to the same weakly closed algebra $\mathcal B(\mathcal C)\otimes I_{\mathcal F}$. By increasing form convergence, the limit in (C.14) does too, with extension by zero on the orthogonal complement of the limiting form-domain closure $\mathcal M$. For the uncapped clock $T_\infty$ on $\mathcal M$,

$$
 F_a=a(a+T_\infty)^{-1}P_{\mathcal M},\qquad
 P_\ell=1_{[a/(a+\ell),1]}(F_a)
 \tag{G11}
$$

give the same assertion for each finite incoming window by Borel functional calculus. Every nonzero projection in this algebra has infinite rank since $\mathcal F$ has infinite dimension. This proof needs weak convergence of the **resolvents** at fixed cap. It never identifies their limit by interchanging inversion with weak convergence of the capped forms.

## 5. Boundaries of the inference

* For the finite cosines and real harmonics of §4.4, (A.44) acts at one angular label in the given chart. The position and momentum combinations used there are the active ones above by equal widths over angular labels. A natural tensor extension of any chosen realization on these combinations has the required property. An extension coupling inactive radiation through its domain might not. The formal product in (C.10) does not by itself prove the hypothesis.
* Raising the cap in (C.14) and constructing the spectral factors in (G8) by removing mode cutoffs are separate operations. Section 4 of [the angular average note](angular_average.md) tests the order of these operations.
* Even if the hypotheses on the resolvents hold, (G11) gives no nonzero spectral weight. If any such window is nonzero it disproves finite dimension via (5.6). If every incoming window is zero then the incoming finite-cost domain is trivial. The full GNS space may contain additional states.

Theorems 1 and 2 use no special formula for the radial reconstruction apart from the active radiation property. In particular these statements also cover a realization with genuinely nondiagonal auxiliary dynamics that cannot be analyzed by conditioning on a corner coordinate.
