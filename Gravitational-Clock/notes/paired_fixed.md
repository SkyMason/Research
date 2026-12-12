# One fixed two-copy experiment detects unbounded cut ranks

Use [the normalized sections and notation (PR1)–(PR4)](paired_rank.md) for [arXiv:2611.34924v4, (5.39c)–(5.40), (D.22)](https://arxiv.org/pdf/2611.34924v4). We ask about convergence with **fixed** operators. No optimization at each cut is required for this result. Choose once and for all a finite resolution and $R>U_0$. In fact $N=1,L=0$ suffices. Write $D$ for the corresponding projection $D_b$ on the pair of copies.

## 1. Results

Suppose $cI\le T\le I$ on $H_D$, with $c>0$. In particular one may always use the flat sections with $T=I$. We use the fixed incoming radiation copy $Y\subset H_\omega$ of (PR1), with an infinite-dimensional orthogonal complement. For example take one corner unit vector in the incoming representation (4.27), leaving an orthogonal corner direction and all its radiation states.

**Theorem.** For every sequence $F_n$ of nonzero finite cuts of unbounded rank there exist two fixed unitaries $V,W$ on $H_\omega$ such that

$$
       a_F(V,W)=\|D(V\otimes\bar W)\Phi_F\|^2,\qquad
       \liminf_n a_{F_n}(V,W)=0,\quad
       \limsup_n a_{F_n}(V,W)=1 .                                 \tag{PF1}
$$

There is also one fixed unitary $V$ on both legs with

$$
       \liminf_n a_{F_n}(V,V)=0,\qquad
       \limsup_n a_{F_n}(V,V)\ge \frac{4\sqrt c}{(1+\sqrt c)^2}.                              \tag{PF2}
$$

For the net of **all** finite cuts ordered by inclusion of their ranges, if $H_D$ is infinite-dimensional there is one fixed $V$ for which the liminf is zero and the limsup is one even with $W=V$. This last assertion also holds for all finite unions of cycles in a suitably chosen single basis with the grouping of §5.4 of v4.

In particular in the nonempty case, convergence along all finite cuts for every probe with $W=V$ is equivalent to finite dimension. For finite dimension the entire space eventually occurs. The same equivalence holds for a specified exhausting sequence if one exists. There is no claim that one universal $V$ independent of the sequence works for every possible sequence.

All the fixed unitaries in this statement can be chosen as self-adjoint involutions, hence as single pulses $e^{i\pi P}$ of orthogonal projections $P$ in the **von Neumann algebra** in (4.28). A strong approximation by source-algebra operations at each finite cut does not by itself yield a fixed operation from the norm-closed source algebra. This distinction is important for applying the test.

## 2. Proof for any sequence

Both successful and unsuccessful target frames can be placed outside any previously specified finite-dimensional target spaces on the two sides. For failure simply choose the right target in $Y^\perp$. For success use (PR7) and §§3–4 of the paired proof with fresh omitted-mode tags. For each tag and each of the finitely many retained strings the orthogonality conditions on a tag are finitely many linear equations against vectors on the omitted factor. Infinitely many independent tags remain. Distinct tags eliminate all cross terms for the projection $D$.

Construct the two unitaries by finite extensions, alternating desired probabilities one and zero. On each side keep a list consisting of all earlier input and target directions together. Require all new assignments to avoid that list. Each list used up to a given step is finite.

Given the finite lists, choose a later cut $F=F_n$ of rank $r$ as large as needed. Restrict its range to the subspace $E$ satisfying

$$
     e\perp\{\text{old right inputs and targets}\},
       \qquad
     T^{1/2}e\perp\{\text{old left inputs and targets}\}.
$$

The codimension $m$ of $E$ in $F H_\omega$ is at most the total length of both lists, independent of the new rank. Denote its projection also by $E$. The summands in (PR3) from complementary orthonormal lists on the right are orthogonal in the tensor product, so

$$
       \|\Phi_F-\Phi_E\|^2
              = 2-2\sqrt{\operatorname{Tr}(ET)/\operatorname{Tr}(FT)}
                         \le 2m/(cr).                              \tag{PF3}
$$

On failure steps send the right frame of $E$ into the available part of $Y^\perp$. On success steps use the two Schmidt frames for $E$ and the construction (PR16), with the finite block size chosen for the current desired accuracy **before** selecting the large cut. Their input directions lie in $E$ and $T^{1/2}E$, and the new target frames can be chosen as above. Require each new target frame to be orthogonal also to the new input frame on that side. Assign the unitary by exchanging the two frames. All these extensions are consistent. By (PF3) and (PR16) we can make each error tend to zero with the step number.

Take the orthogonal sum of all the exchanges and act as the identity on each remaining complement. This gives two self-adjoint unitaries, regardless of separability. Their actions on the errors omitted at each step do not change the estimates. This proves (PF1).

For the same unitary on both legs impose both input conditions on the one list. On a success step apply the flat construction to

$$
      \Theta_E=(\operatorname{rank}E)^{-1/2}
                  \sum_{i=1}^{\operatorname{rank} E} e_i\otimes\bar e_i.
$$

Take the same assignment for the two frames. The flat vector has success probability tending to one. Now

$$
    \langle\Theta_E,\Phi_E\rangle
      =\frac{\operatorname{Tr}(E T^{1/2})}
              {\sqrt{\operatorname{rank} E\,\operatorname{Tr}(E T)}}
                                               \ge\sqrt c .
$$

The overlap of these two unit vectors after the common operation is at most the norm of the projected weighted vector plus the norm of the rejected flat vector. For the stronger constant in (PF2), write $m_1,m_2$ for the first two moments of $T^{1/2}$ in the uniform mixture on $E$. On its spectral interval $x^2\le(1+\sqrt c)x-\sqrt c$, so

$$
        \frac{m_1^2}{m_2}
        \ge\frac{m_1^2}{(1+\sqrt c)m_1-\sqrt c}
        \ge\frac{4\sqrt c}{(1+\sqrt c)^2}.
$$

The last inequality is equivalent to a square. This and (PF3) prove (PF2).

## 3. All finite cuts and a single group of cycles

Assume $H_D$ is infinite-dimensional. By compactness of the spectrum choose $\lambda\in[\sqrt c,1]$ such that every neighborhood of $\lambda$ has infinite-dimensional spectral projection for $T^{1/2}$. Otherwise a finite subcover would give finite dimension. Pick orthonormal finite lists in successively smaller neighborhoods, each list orthogonal to all earlier inputs and targets and to a finite list of extra reserved directions that grows by one at each step. These reserves are for the cycle construction below and are also avoided by new targets. Alternate success and failure, using lengths tending to infinity as fast as needed for (PR7) at each success step. Write $B_j$ for the projection onto list $j$, lying in the spectral band of radius $\varepsilon_j\to0$. Uniformly in its rank,

$$
                 \|\Phi_{B_j}-\Theta_{B_j}\|
                            \le 2\varepsilon_j/\sqrt c .             \tag{PF4}
$$

Indeed replace $T^{1/2}$ by $\lambda$ before normalization and apply the triangle inequality. Make one common frame assignment on both legs as in §2 with probabilities tending to one and zero on the respective lists.

For any prescribed finite starting subspace of $H_D$, enlarge it by the full list $j$, taking the linear span. The added subspace beyond that list has dimension at most the dimension of the starting subspace. By (PF3) the square root of the probability on this larger cut differs from that on the list by a quantity tending to zero. This gives the two net limits claimed, even in nonseparable spaces. It uses arbitrarily late extensions of every starting cut. It does not require a countable cofinal chain.

For the cycle variant, use the area operator $\hat s$ on $H_D$ and assume the source weight $T=e^{-\hat s} f_b(\hat s)$ as in (5.32)–(5.39). Fix a narrow area interval $I$ with spectral dimension equal to that of $H_D$, chosen from the finite partition in §5.4. On that spectral subspace repeat the previous construction using the restriction of $T^{1/2}$. Reserve countably many additional orthogonal directions inside it as the lists are chosen. Choose each length divisible by the fixed cycle length $r_0\ge2$. Use whole cycles inside each such list. The orthogonal complement of the lists within $I$ has the original infinite dimension by the reserve in the separable case and countability of the lists otherwise. Extend to a basis adapted to $I$. Assign every basis vector outside $I$ to a cycle with $r_0-1$ unused inside vectors. This is possible by infinite cardinal arithmetic, keeping a set of the original infinite cardinality for cycles wholly inside $I$. Adding a list to any finite union of cycles again gives an allowed finite union. The preceding argument now applies. Narrowness of $I$ and the size of $r_0$ can also meet the separate boost bound in (5.41).

## 4. What kind of closed rule would settle the question?

The theorem rules out an infinite window if **every fixed probe in this family** has a cut-independent limiting probability in the indicated sense. It needs no prediction of those probabilities, no absolute normalization, no moment bounds and no assumption that the putative limiting state is normal. It works with probes of the form $(V\otimes\bar V)^*D(V\otimes\bar V)$, after the fixed removal of the polar part in (PR3). It does require agreement on these particular full-algebra probes. The strong density in (4.28) only supplies the varying approximants of the paired proof. The fixed-external-vector formula (4.52) does not assert convergence for the varying normalized states $\Phi_F$. An independent argument for this last convergence is still needed.
