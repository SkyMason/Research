# A quantitative obstruction using two source unitaries

An ordinary angular oscillator has two explicit real smooth bounded source symbols such that **every nonzero finite-dimensional space loses a fixed fraction of its weight under their action**. The loss bound has no dependence on Planck scale, area, resolution, dimension of the proposed window or number of entangled modes. It is stable under convergence of fixed matrix entries. There is a related bound using just two scalar correlations in a normalized doubled state, with any unitaries at all on the other side.

We prove both statements directly. The operators are constructed in [the copy formula](angular_copies.md) for the angular identification pair of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (A.48b). The rank tests for (5.48c) in §§5–6 distinguish ordinary oscillator identities, additional amplitude matches and actual nonvanishing of the clock window.

## 1. The probes and bounds

Let $S_i$ for $i=0,1$ be the two isometries (B3)–(B5), including arbitrary tensor factors. In this note use just the two **unitaries**

$$
         X_i=S_i+S_i^*,\qquad U_i=\exp(i\pi X_i/2).
         \tag{G1}
$$

There is a single pulse per unitary. The real symbol for $X_i$ is twice the real part of the sum in (B8) over $l=0,1,2$ with $g$ in place of $u$. The real symbols and their Weyl operators are bounded, $\|X_i\|\le2$. All symbol and angular extension estimates in (B8)–(B9) apply. In particular the two generators vanish in an open strip containing $p=0$ and extend smoothly by zero through each bounded angular coordinate wall at every finite conjugate momentum. On the ordinary pair (C.7) implements (G1) with the fixed strength $\pi\hbar/2$ in a time smearing of integral one.

Let $T$ be any Hilbert–Schmidt operator from the ordinary space $\mathcal H$ to an arbitrary complex Hilbert space $\mathcal L$, and let $W_0,W_1$ be **any** unitaries on $\mathcal L$. Write $\|\cdot\|_2$ for Hilbert–Schmidt norm and set

$$
              \kappa=(\pi/4)^2(4-2\sqrt3)>0.330 .
$$

**Theorem 1.** We have

$$
          \boxed{\displaystyle
          \sum_{i=0}^1\|T U_i-W_i T\|_2^2
                   \ \ge\ \kappa\,\|T\|_2^2 .}
          \tag{G2}
$$

In particular for an orthogonal projection $P$ of finite rank $d$, taking $T=P$ and $W_i=U_i$ gives

$$
 \begin{aligned}
       \sum_{i=0}^1\|(I-P) U_i P\|_2^2 &\ge \tfrac12\kappa d,\\
       \sum_{i=0}^1\|P U_i P\|_2^2 &\le (2-\tfrac12\kappa)d.
 \end{aligned}
 \tag{G3}
$$

Indeed the two off-diagonal blocks of a unitary across a finite-rank projection both have squared norm $d-\|P U_i P\|_2^2$. Thus at least one of the two pulses ejects more than $8.25\%$ of the uniform mixture on any nonzero finite-dimensional subspace. The theorem also holds for direct sums with arbitrary multiplicities, as follows from the proof.

## 2. The free word basis of this oscillator

The isometries have orthogonal ranges. They also send every momentum component strictly outward. For a contribution from an input momentum $p$ in the $(l,k)$ interval, the output is $p+a_{ilk}$. If $k\ge0$, the shift is at least $3/2$ and $p\ge-1/5$, so the absolute momentum increases by at least $11/10$. If $k<0$, then $p\le-1+2/3+1/5<0$ and $a_{ilk}\le-15+11+1/2=-7/2$. This proves that every product of length $n$ has output supported in $|p|\ge n$, even where the input windows of different colors overlap.

Write $\mathcal D=(I-S_0S_0^*-S_1S_1^*)\mathcal H$. For a finite binary word $\alpha$ use $S_\alpha$ in the indicated order and $I$ for the empty word. Orthogonality of the ranges gives the direct sum up to length $n-1$ of $S_\alpha\mathcal D$ plus the remaining orthogonal sum of $S_\alpha\mathcal H$ at length $n$. The remaining projection is dominated by $1_{\{|P_{\rm mom}|\ge n\}}$ for the momentum observable, so tends strongly to zero. Hence

$$
            \mathcal H=\bigoplus_{\alpha} S_\alpha\mathcal D .
            \tag{G4}
$$

Under (G4) each $S_i$ prepends the letter $i$. This proof of the decomposition is specific to the placement in (B4). Merely knowing (B1) would not justify discarding a residual subspace.

Decompose each word into alternating runs of constant letters. Fix a letter $i$ and a tail starting with the other letter or the empty word. On the chain obtained by prepending $n=0,1,\ldots$ copies of $i$, the operator $X_i$ is the sum of the unilateral shift and its adjoint. The unitary taking the $n$th basis vector to $\sqrt{2/\pi}\sin((n+1)\theta)$ on $0<\theta<\pi$ gives multiplication by $2\cos\theta$. The spectral law of the initial vector is

$$
       d\mu(x)=\frac{\sqrt{4-x^2}}{2\pi}\,1_{[-2,2]}(x)\,dx .
$$

The initial vector is cyclic, either by the three-term recursion or by the sine representation. Let $F(x)=\mu([-2,x])$ on this interval and put

$$
              V_i=e^{2\pi i F(X_i)} .
$$

The vectors obtained by acting on the initial vector of a chain by $V_i^m$, $m\in\mathbb Z$, are an orthonormal basis of that chain. Indeed the spectral change $x\mapsto F(x)$ takes the law to Lebesgue measure on $[0,1]$ and the exponentials form a basis. For $m\ne0$ they span exactly the positive run lengths in that chain.

There is now a second description of (G4). For any fixed alternating list of letters $i_1,\ldots,i_l$, the subspace of words with exactly these runs is the tensor product of $l$ copies of the positive-length sequence space, times $\mathcal D$. Replacing the length basis for each run by the nonzero-power basis just obtained changes that subspace to the span of

$$
      V_{i_1}^{m_1}\cdots V_{i_l}^{m_l}\mathcal D,
           \qquad m_j\in\mathbb Z\setminus\{0\}.
$$

Each change acts on the prepended run independently of its tail. This proves orthogonality and completeness by induction, including the empty word. Left multiplication by $V_i$ on these words performs precisely free group reduction, adding one to an initial power of $i$ and deleting it if the sum is zero. Consequently $V_0,V_1$ are the two left translations of the free group on two generators with multiplicity $\mathcal D$. This argument needs no abstract freeness or faithfulness theorem.

## 3. A bound on the tree

Let $C_i$ be arbitrary unitaries on $\mathcal L$. The action $T\mapsto C_i T V_i^*$ on Hilbert–Schmidt operators is unitarily equivalent to left translation on the same free group with a new multiplicity. In fact $T$ is a square-summable family of Hilbert–Schmidt columns $T_g:\mathcal D\to\mathcal L$ indexed by group elements $g$. If $a_i$ is the $i$th generator, the action sends $T_g$ to $C_i T_{a_i^{-1}g}$ in the output column $g$. Write $C_g$ for the product indicated by the reduced word, taking adjoints for inverses. The unitary change of columns $T_g\mapsto C_g^*T_g$ removes $C_i$.

For ordinary left translations $L_i$ the adjacency operator $\sum_i(L_i+L_i^*)$ has norm at most $2\sqrt3$. Root its tree at the empty word. The absolute contribution of the edge from parent $a$ to child $b$ to a quadratic form on a finitely supported family $\xi$ is at most

$$
           \frac1{\sqrt3}\|\xi_a\|^2+\sqrt3\|\xi_b\|^2 .
$$

Each nonroot vertex is a parent three times and a child once. At the root $4/\sqrt3\le2\sqrt3$. This proves the norm estimate, for arbitrary Hilbert-valued columns as well. Expanding the squares now gives

$$
        \sum_i\|T V_i-C_i T\|_2^2
                   \ge (4-2\sqrt3)\|T\|_2^2 .
        \tag{G5}
$$

## 4. Returning to the two bounded generators

On the circle set $h(e^{i\theta})=\exp(2\pi i F(2\theta/\pi))$ for $-\pi\le\theta\le\pi$. The endpoint values coincide. The rate of change of the angle is at most $4/\pi$ because $\|F'\|_\infty=1/\pi$. This gives Lipschitz constant $4/\pi$ also for chord distance. To see it, for shortest angular separation $s\le\pi$ the image separation is at most $\min(\pi,4s/\pi)$. Use monotonicity of sine through $\pi/2$ and decreasing $\sin u/u$ there to compare the chords. We have $V_i=h(U_i)$.

For any unitaries $U,W$ on the domain and target of $T$, respectively,

$$
       \|T h(U)-h(W)T\|_2\le (4/\pi)\|T U-WT\|_2 .
$$

Indeed right multiplication by $U$ and left multiplication by $W$ on the Hilbert–Schmidt space are commuting normal unitaries with commuting spectral measures. Integrate the squared scalar chord inequality in their joint spectral measure on $T$. This use of a scalar Lipschitz estimate is specific to Hilbert–Schmidt norm. No operator-norm Lipschitz theorem is needed. Take $C_i=h(W_i)$ in (G5). The result is (G2). $\square$


## 5. A test on finitely many preparation amplitudes

Let $\widetilde U_i$ be the two represented pulse unitaries in $\widetilde{\mathcal H}$. A sufficient matching condition for (G3) on this space is as follows. For any finite list of preparations in a dense linear subspace, their Gram matrix and the two matrices with a single $\widetilde U_i$ inserted can be approximated to arbitrary accuracy by the same matrices on an ordinary realization, using one common list for the three matrices. The ordinary space and its multiplicity can vary with the list and the accuracy. This requires no single limiting representation of all words or any choice of vectors beyond these preparations.

Take an orthonormal basis for any $d$-dimensional test space and approximate it by such a list. The ordinary representatives can be made orthonormal at a cost tending to zero for fixed $d$. Indeed if $J$ maps the standard basis of $\mathbb C^d$ to these representatives then $J^*J\to I$ and one replaces $J$ by $J(J^*J)^{-1/2}$. Matrix entries of either contraction change by $o(1)$. Apply (G3) and pass to the limit. Thus (G3) holds for every finite-rank projection in $\widetilde{\mathcal H}$. One may use just diagonal amplitudes on the dense linear subspace if the same representatives respect finite linear combinations in the limit. Polarization then supplies the matrices.

A quantitative alternative is to test one proposed window. If both pulse matrices on a $d$-dimensional window are unitary, **no ordinary orthonormal list** can reproduce the two matrices even with Hilbert–Schmidt error smaller than

$$
                 \big(1-\sqrt{1-\kappa/4}\big)\sqrt d
$$

on each. The reverse triangle inequality would violate (G3). This tolerance is a root-mean-square column error independent of $d$.

In particular if these two represented operations preserve the closed clock and hence its windows, the matching test excludes positive finite rank on the entire representation. Even with imperfect invariance one can test the left side of (G3). The inequality applies to **all** finite-dimensional subspaces, independently of how a clock is constructed. In (5.30)–(5.32) it would test the same incoming $P_D$ before the outgoing evolution. Matching on $K_A$ alone tests just subspaces of $K_A$.

## 6. Two scalar correlations in a doubled state

Write $\mathcal L\otimes\overline{\mathcal H}$ for the doubled space, identifying its vectors with Hilbert–Schmidt maps from $\mathcal H$ to $\mathcal L$. A bar denotes the conjugate space. For any unit vector $\Psi$ and arbitrary unitaries $W_i$ on the first factor, (G2) gives

$$
       \boxed{\displaystyle
       \sum_i \operatorname{Re}
       \langle\Psi,(W_i\otimes\overline{U_i})\Psi\rangle
                  \le 2-\kappa/2 .}
       \tag{G6}
$$

Indeed multiplication by $W_i\otimes\overline{U_i}$ corresponds to $T\mapsto W_i T U_i^*$. The same bound holds on normal mixed states by convexity, and on limits preserving just these two numbers. It is enough for **one leg** to be the ordinary representation of (G1). On the other leg the operations need not be the same pulses. No choice of the doubled state, including an entangled one with very large Schmidt rank, removes the gap.

For the application suppose $0<\operatorname{rank}P_D<\infty$, with the area bounds and preparation identity (5.30)–(5.32). Put $C=C_D=U_{\rm ev} e^{-\widehat A/(8G_N\hbar)}P_D$. Then $T=C/\|C\|_2$ exists and is a unit vector in this doubled description, with ordinary time evolution denoted by $U_{\rm ev}$. On the actual input suppose the two pulse unitaries $\widetilde U_i$ commute with the clock window and the area weight, or more generally that

$$
       C \widetilde U_i=\widetilde W_i C,\qquad i=0,1
       \tag{G7}
$$

for specified outgoing unitaries. In the commuting case take $\widetilde W_i=U_{\rm ev}\widetilde U_i U_{\rm ev}^*$. Then both corresponding correlations in (G6) equal **one**. Positive finite rank is impossible if the same two correlations in the normalized preparation are reproduced by ordinary doubled experiments to total absolute error less than $\kappa/2$. Equivalently it suffices to reproduce their sum with an error smaller than $\kappa/2$. The ordinary experiments can include arbitrary other excitations. This uses no trace formula outside the assumed finite-rank case.

For approximate intertwining let $\delta$ be an upper bound for the loss in the sum of real correlations from the actual doubled experiment to ordinary ones, up to a vanishing error. Then

$$
       \sum_i\|C\widetilde U_i-\widetilde W_i C\|_2^2
                        \ge(\kappa-2\delta)\|C\|_2^2 .
       \tag{G8}
$$

This follows by expanding the squares. The same reasoning applies to a bounded function of area multiplying the preparation, as long as the norm is nonzero and the corresponding correlations are tested. In (G7) no operation is projected in the middle of a source word. The projector is part of $C$.

### What these comparisons leave open

Taking a single ordinary leg and computing (G6) is an exact result. Identifying its limit with the **normalized closed preparation** of the paper is a separate requirement. A finite-mode expression for $C_D$ could already have infinite Hilbert–Schmidt norm because of the spectator pair. One must not silently divide that expression by its norm. The test allows any bona fide normalized approximants with the stated two measurement matches. Gluing fixed external vectors as in (4.52)–(4.54) does not alone supply that approximation. Nor does (E.16) imply (G7) for a fixed preparation.

Sections 5 and 6 are independent tests. The former uses a fixed finite list if the window were finite. The latter uses only two scalar correlations but in a doubled experiment. Both require identifying the correct operations of the full state, and neither constructs a nonzero accepted vector. As in the [copy formula](angular_copies.md), rejection of every vector remains a logical possibility for the dimension inequality.
