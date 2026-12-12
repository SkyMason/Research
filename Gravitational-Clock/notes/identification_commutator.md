# One finite word of smooth angular pulses with an irrational scalar phase

Use the ordinary Schrödinger factor of one angular identification pair $(q,p)=(\xi_i,p_i)$ of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (A.48b). The momentum is conjugate to $\xi_i$ after the corner momentum shift on p. 77. Choose units for momentum and the reciprocal units for position, with $\hbar>0$ fixed. Write $Q=q,\ P=-i\hbar\,\partial_q$. An elementary pulse in this note is

$$
       \exp(i\operatorname{Op}^W(a)),\qquad
       a\in C^\infty(\mathbb R^2;\mathbb R),\qquad
       \sup_{q,p}|\partial_q^j\partial_p^k a|<\infty
       \quad(j,k\ge0),\qquad
       a(q,p)=0\quad (|p|<1/4).
       \tag{H1}
$$

All Weyl operators constructed here are bounded self-adjoint. A real smooth compactly time-supported smearing $j$ of integral one gives the action deformation $\hbar\int j(t)a(q(t),p(t))dt$ of (C.7). The strip in (H1) permits smooth extension through the angular chart endpoints.

**Theorem.** With $\alpha=2\pi\sqrt 2/32$ one has an exact identity

$$
 \mathcal R=\prod_{\ell=1}^{8}[A_\ell,B_\ell]
       =e^{i\alpha}I,\qquad [A,B]=ABA^{-1}B^{-1},
       \tag{H2}
$$

where each $A_\ell,B_\ell$ is a finite product of elementary pulses. Spectators of arbitrary multiplicity can be tensored with this identity. There is no limit in (H2), no linear combination of source words in the matching test, and no assumption that a represented one-parameter source group is continuous. The proof only uses such continuity in the ordinary construction of the individual pulses.

A finite nonzero invariant clock space cannot inherit (H2) by the determinant. Section 5 gives the exact matching and reduction required, including a version with only one real expectation per preparation. The theorem about one ordinary angular factor does not imply these requirements on all of $H_\omega$.

## 1. A finite-shift calculus

In the momentum representation let $V_b=e^{ibQ/\hbar}$, so $(V_bu)(p)=u(p-b)$. The term $V_b g(P)$ has Weyl symbol

$$
                   e^{ibq/\hbar} g(p-b/2).
                   \tag{H3}
$$

This follows by taking the momentum kernel with midpoint momentum. The adjoint has conjugate symbol. We use finite sums of these terms, with every $g$ smooth and bounded with all derivatives bounded. Such sums are bounded operators even on a spectator extension. For each term it suffices to keep the midpoint of the input and output momenta away from $|p|<1/4$ whenever its coefficient is nonzero. The separate input and output need not obey that restriction. The unitaries $V_b$ by themselves will never be required as pulses.

Choose a real nonnegative $h\in C_c^\infty((-3/5,3/5))$ with

$$
                         \sum_{k\in\mathbb Z}h(p-k)^2=1.
                         \tag{H4}
$$

For example normalize a nonnegative bump positive on $[-1/2,1/2]$ by the square root of its periodized sum of squares. Put

$$
      m_r(p)=\sum_{n\in\mathbb Z}h(p-r-4n)^2,
      \qquad M_r=\exp(i\alpha m_r(P)).
$$

First we produce $M_r$ as a product of two commutators for each of $r=1,3$. A final conjugation transfers the construction to four other choices of $r$.

## 2. A pair of copies and one commutator

Fix $r=1$ or $3$. For any center $c$ define an isometry from $L^2(0,1)$ into the momentum line by

$$
              (J_c f)(p)=h(p-c) f(\{p-c\}),
$$

where braces denote fractional part. The isometry follows from (H4). Set

$$
       c_n=r+8n,\quad d_n=c_n+4,\qquad
       E=\sum_n J_{c_n}J_{c_n}^*,\quad
       F=\sum_n J_{d_n}J_{d_n}^* .
$$

The copies have disjoint supports on the momentum line. The sums are orthogonal projections with $EF=0$. Use the partial isometry $J:E\mathcal H\to F\mathcal H$ identifying equal labels, extended by zero on the complement. On $E\mathcal H$ let $Z$ multiply the $n$-th copy by $e^{i\alpha n}$ and let $T$ send the $n$-th copy to the $(n+1)$-st, preserving $f$.

For $W=I,Z,T$ on $E\mathcal H$, the partial isometry $S=JW$ and the projections $E,F$ have the calculus of §1. In fact $S$ has the form $\sum_n z_n J_{d_{n+s}}J_{c_n}^*$ for $s=0$ or $1$, $|z_n|=1$. Its action is

$$
 (Su)(p)=\sum_{n\in\mathbb Z}\sum_{k=-1}^1
 z_n h(p-d_{n+s})h(p-d_{n+s}-k)\,
 u(p-(4+8s+k)).
 \tag{H5}
$$

To see this, the adjoint of $J_c$ sums $h(t+l)u(c+t+l)$ over integers $l$, for $0<t<1$. Only differences $k=0,\pm1$ between two arguments in the bump support are possible. For a fixed $k$ the sum of coefficients in (H5) is smooth with uniformly bounded derivatives because the translates have disjoint supports. Its midpoint lies within $3/5$ of $r+2+4s+8n$, at distance at least $1-3/5$ from zero. The projections obey the same calculation with equal input and output centers and shifts $k$ alone. Their centers also have distance at least one from zero.

Consequently the exact swap

$$
 R_{JW}=\exp\!\left(\frac{i\pi}2(E+F-JW-(JW)^*)\right)
       = I-E-F+JW+(JW)^*
$$

is an elementary pulse. The operator multiplied by $i\pi$ in its exponent is a projection, as is seen on $E\oplus F$ and its complement. Identify $F$ with $E$ using $J$. Then $R_J R_{JW}$ acts by $\operatorname{diag}(W,W^*)$ on the two copies and as identity outside. Since $ZT=e^{i\alpha}TZ$ and $Z^*T^*=e^{i\alpha}T^*Z^*$, the first commutator is

$$
             C_r=[R_J R_{JZ},R_J R_{JT}]
                 =\exp(i\alpha(E+F)).
                 \tag{H6}
$$

## 3. Correcting the overlap with a second commutator

For each $c=r+4n$, pair the momenta $c+t$ and $c+t-1$, $0<t<1$, in that order. The resulting two-component fibers over all $n$ account for disjoint intervals of length two. Elsewhere $E+F$ and $m_r(P)$ vanish. On such a fiber let

$$
 v(t)=\begin{pmatrix}h(t)\\ h(t-1)\end{pmatrix},\qquad
 U(t)=e^{i\alpha vv^*},\qquad
 D(t)=\operatorname{diag}(e^{i\alpha h(t)^2},e^{i\alpha h(t-1)^2}) .
$$

Here $\|v(t)\|=1$ by (H4). Thus $C_r$ acts by $U$ and $M_r$ by $D$. They agree off $2/5<t<3/5$. On the two-component fiber put

$$
   L=D^{1/2}=\operatorname{diag}
       (e^{i\alpha h(t)^2/2},e^{i\alpha h(t-1)^2/2}),
   \qquad H=L U^{-1} L,\qquad
   J_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

Then $H$ is symmetric, unitary, and has determinant one. Also $\|H-I\|=\|D-U\|\le2|\alpha|<1$. The principal logarithm $K=\log H$ is smooth skew-adjoint and zero off the overlap. Direct multiplication gives

$$
             J_0 H J_0^{-1}=H^{-1},\qquad
             J_0 K J_0^{-1}=-K,\qquad
             [J_0,e^{-K/2}]=H .
$$

Indeed conjugation by $J_0$ sends a symmetric two-by-two matrix to its adjugate. Multiplying the last identity by $L$ on the left and $L^{-1}$ on the right produces $D U^{-1}$.

To implement this simultaneously on every fiber, take a smooth cutoff $\chi$ supported in $(1/4,3/4)$ equal to one on $[2/5,3/5]$ and put

$$
    X_r=\exp\big((\pi/2)\chi(t)LJ_0L^{-1}\big),\qquad
    Y_r=\exp\big(-LKL^{-1}/2\big),
$$

with zero exponents outside the fibers. Both exponents are smooth skew-adjoint matrices vanishing near both endpoints. Their diagonal entries are smooth periodic multipliers on their respective bands, and the off-diagonals have only shifts $\pm1$. The diagonal momenta stay within $3/4$ of $c$ and their off-diagonal midpoints stay within $1/4$ of $c$. Since $|c|\ge1$, dividing the exponents by $i$ gives self-adjoint generators satisfying (H1). On the overlap $\exp((\pi/2)J_0)=J_0$, while elsewhere $Y_r=I$. This proves

$$
                        M_r=[X_r,Y_r]\, C_r .
                        \tag{H7}
$$

## 4. Four transfers

Use $j=1/2,3/2,5/2,7/2$. For each $j$ choose $r=1$ or $3$ so the distance of $j-r$ to $4\mathbb Z$ is at least $3/2$. Choose $b=j-r+4k$ with $k=0$ or $1$ so the distance of $r+b/2$ to $4\mathbb Z$ is at least one. Indeed changing $k$ shifts this midpoint by two. With a real smooth bump $g$ supported in $(-7/10,7/10)$ equal to one on $\operatorname{supp}h$, put

$$
      G_r(p)=\sum_n g(p-r-4n),\quad
      B=V_b G_r(P),\qquad
      D_j=\exp\big(i(\pi/2)(B+B^*)\big) .
$$

The input and output bands of $B$ are disjoint since $2(7/10)<3/2$. Its midpoint has absolute value at least $1-7/10>1/4$. Thus $D_j$ is an elementary pulse. On the bands supporting $M_r-I$ and their translated copies it acts as $i$ times the swap by translation, and

$$
                D_j M_r D_j^{-1}=M_j .
$$

Each conjugated commutator is a commutator of the conjugates. Multiplying these four instances of (H7) gives eight commutators. By (H4),

$$
             \prod_{j\in\{1/2,3/2,5/2,7/2\}} M_j
               =\exp\!\left(i\alpha\sum_j m_j(P)\right)
               =e^{i\alpha}I .
$$

This proves (H2). Each commutator can be expanded using only the elementary pulses and their inverses, in a fixed finite order. The proof used sums and products of ordinary operators to construct the symbols. Only the resulting unitary word needs to be matched.

## 5. Exact transfer and its scope in v4

**Angular regularity.** Let $\eta$ be the bounded coefficient of (A.48b), $b_i$ its half-width and $\pi$ its shifted conjugate momentum. In the chart,

$$
       q=\eta/\sqrt{1-(\eta/b_i)^2},\qquad
       p=D(\eta)\pi,\qquad
       D(\eta)=(1-(\eta/b_i)^2)^{3/2}.
$$

For each finite $\pi$ the pullback of any of our symbols vanishes on a neighborhood of the two angular walls by (H1). Extension by zero is smooth. On the derivative support $D^{-1}\le4|\pi|$, and $D'$ is bounded. Hence $\partial_\pi a$ is bounded and $|\partial_\eta a|\le C(1+|\pi|)$. These bounds imply complete two-dimensional Hamiltonian flow by the linear growth estimate and uniqueness at the stationary walls. As in (C.19), localize to the larger angular chart by a smooth position cutoff equal to one on all Gaussian coordinates. A squared $H^3$ norm cutoff has smooth variational derivatives on smooth configurations by integration by parts. The other angular positions are fixed, the additional momentum shifts integrate bounded-time derivatives at these positions along the motion of this one coefficient, and the motion stops outside the larger chart. The ordinary Weyl calculation throughout is in $(q,p)$. No reordering in a second canonical chart was used.

**One word on a total set.** Suppose the factors in (H2) have represented unitary words on $\mathcal H$, with inverses represented by adjoints. Denote the resulting product by $R$. No identity between the individual factors other than unitarity is needed there. For a total set $\mathcal T\subset\mathcal H$ suppose

$$
   \operatorname{Re}\big(e^{-i\alpha}\langle v,Rv\rangle\big)=\|v\|^2
                    \qquad(v\in\mathcal T).
                    \tag{H8}
$$

Then $R=e^{i\alpha}I$. In fact the deficit in (H8) is exactly $\|(R-e^{i\alpha}I)v\|^2/2$. Zero deficit propagates by linearity and density. It is enough to use one real number per preparation, with no crossed comparisons of distinct preparations. If a finite-rank projection $P$ has range invariant under the represented $A_\ell,B_\ell$, their restrictions are unitary by finite dimension and every commutator has determinant one there. Thus $1=e^{i\alpha\operatorname{rank}P}$, forcing $P=0$. For this conclusion it even suffices that $P\mathcal T$ span the finite range. Indeed invariance in finite dimension implies reduction, so projecting the null vectors commutes with the word.

In (4.27)–(4.28), a total set is $v=\pi_\omega(a)\Omega_A$ with $a$ running over products of source unitaries and their adjoints. On each such preparation the sole required identity reads

$$
         \operatorname{Re}\big(e^{-i\alpha}\omega(a^\dagger R a)\big)
                      =\omega(a^\dagger a).
                      \tag{H9}
$$

Here $R$ also denotes the corresponding abstract word. The phase can be supplied by a constant deformation in §4.1. At any ordinary resolution where the same angular factor is available after the preparation and the constituent pulses act as above, (H9) is exact for every input, even one entangled with the rest, and also for any mixture. It survives any common normalized area averaging or limit that preserves this zero deficit. No convergence of the individual prepared vectors or of their angular marginals is needed. A matching rule allowing an unspecified nonzero error on this particular deficit would be weaker. Matching only the modulus of the word overlap would also be weaker.

**One closed preparation.** Alternatively suppose the rank of $P$ is finite positive and the represented factors reduce $P$ as above. Let $\sigma$ be a normalized density matrix on the range. A single test

$$
                \operatorname{Re}\big(e^{-i\alpha}
                       \operatorname{Tr}(\sigma R)\big)=1
                       \tag{H10}
$$

forces $R=e^{i\alpha}I$ on $\operatorname{supp}\sigma$ by the same nonnegative deficit. This gives the determinant contradiction when $\sigma$ is faithful there, meaning on the whole range of $P$, or when its nonzero support is invariant under all commutator factors. For instance if $P$ and these factors commute with the spectral projections of area, normalized weights $\sigma\propto P h(\widehat A)P$ suffice whenever the denominator is finite and positive and $h\ge0$. This includes the weight in (5.48a) under the finite positive rank hypothesis. For a positive area band profile it also covers the corresponding normalized squared weights from (5.34) if the closed preparation has that density. No projection has been inserted between source factors.

For a faithful $\sigma$ on a reducing range of dimension $d>0$, the deficit in (H10) is at least

$$
       \frac{2\lambda_{\min}(\sigma)}{\pi^2 d}
                 \operatorname{dist}(d\alpha,2\pi\mathbb Z)^2.
                 \tag{H11}
$$

Indeed the principal eigenphases $\theta_j$ of $e^{-i\alpha}R$ there have sum $-d\alpha$ modulo $2\pi$. Use $1-\cos\theta\ge2\theta^2/\pi^2$ and Cauchy–Schwarz. This bound depends on $d$.

There is also a first-order obstruction. Replace $\alpha$ by $t$ with $0<t<1/2$ throughout the construction, and let $R(t)$ be the corresponding represented commutator word. Suppose the same finite-dimensional space is invariant for each $t$ and each factor preserves the eigenspaces of a fixed $\sigma$ there. Write

$$
    r(t)=1-\operatorname{Re}\operatorname{Tr}(\sigma R(t)),\qquad
    s(t)=\operatorname{Im}\operatorname{Tr}(\sigma R(t)).
$$

If $r(t)\to0$ along any sequence, then along that sequence

$$
                         |s(t)|=O_\sigma(r(t)^{3/2}).
                         \tag{H12}
$$

To see this, on positive-weight blocks the principal eigenphases of $R(t)$ are uniformly $O_\sigma(\sqrt{r(t)})$. In each such block their sum is a multiple of $2\pi$ by the determinant and therefore exactly zero eventually. The weights are constant within the blocks. Subtract the weighted sum of phases in the imaginary part and use $|\sin x-x|\le |x|^3/6$. Thus even the single asymptotic match $\operatorname{Tr}(\sigma R(t))=1+it+o(t)$ is incompatible with the finite rank assumptions. No differentiability or continuity of the individual pulse families in the representation is required. The parameter $t$ changes the symbols, in particular the phases $e^{it n}$ in (H5). It is more than a change of one common source strength.

**Scope of the matching requirement.** The statements in v4 distinguish several levels.

* Section 4.1 allows real, spatially nonlocal deformations meeting its action and constraint requirements. On p. 27 the norm is the supremum over unitary representations satisfying (4.2d,e) with the specified phases. A relation calculated in one ordinary representation by Weyl ordering does not thereby have zero universal norm.
* Equations (C.7) and (C.19c,d) identify time-smeared generators on the incoming $K_A$. The symbol class explicitly used in (C.19) is Schwartz. Our symbols satisfy the operator conditions in (C.7) and the endpoint and flow tests above, and are generally outside that Schwartz class. Treating them as admitted sources after any other preparation is a further identification. For admissible deformations the change of reference in (C.4)–(C.6) preserves the state together with its null vectors, so one can use the analogue of (C.19b) without presuming the state is unchanged under a change of reference.
* Section 7.1 explicitly invokes the extension of (4.22) to successive insertions by gluing, time reflection for adjoints, and norm density of products of the unitaries and adjoints. Equation (F.8d) says that the same prescription applies to ordered products of dressed sources. These statements motivate the histories $a^\dagger R a$ in (H9). If the prescription requires exact transfer of their real overlaps with the angular factors represented as above on every resolved history, (H9) follows immediately. Neither arbitrary polynomial convergence nor a common sequence for different $a$ is needed.
* Section 7.1 conditions its uniqueness statement on a state on the **full** quadratic-action algebra. In §4.5 the pure extension is required to reproduce the reflected radiative overlaps to the preparation's area resolution. Equations (F.3) and (F.8d) use a packet $\chi$. Its nonzero boost spread already distinguishes it from an exact sharp-area state. The packet does not spoil an exact operator identity acting trivially on its spectator variables, but it does not by itself assert the required angular action after all histories, or exact matching of (H9). Similarly, (C.6) discusses faithfulness of the closed density on $H_D$. A calculation of the actual normalized closed test (H10) or (H12) would still be needed if using that route.
* Finally, (C.22) retains excursions outside the accepted space between insertions. Invariance of the represented commutator factors on a finite window cannot be inferred from their compressed actions alone. The missing-pair calculation in [the missing pair](identification_pair.md) explains a sufficient reduction on the incoming tensor space and the separate issue of extending that property to the full closed clock. Section 7.3 warns that nonlinear canonical coordinate changes need not preserve Weyl ordering.

Thus the ordinary identity is exact. Applying it to a full clock window needs both the indicated word comparison and invariance. It gives a zero-or-infinite rank alternative under those hypotheses, without establishing survival at a finite reading.
