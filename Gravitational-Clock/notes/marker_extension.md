# An irreducible extension by smooth radiation histories

On the enlarged incoming space there is a concrete realization of the marker test (IA10) in [the history argument](incoming_admissibility.md). The construction uses the actual incoming oscillator widths of [v4](https://arxiv.org/pdf/2611.34924v4), (4.9), (4.14) and §4.4. It includes (4.2d,e) for arbitrary backgrounds in the stated class, a pure vacuum on the enlarged algebra, and the usual finite-mode representation. It gives the exact criterion for two superselection sectors of the **finite-mode** algebra to coincide. They are connected by the extra histories.

This is a representation of a specified collection of kinetic deformations. It does not construct the evolution by (3.53b) or a state on the full algebra of all gravitational preparations. Section 6 gives the precise distinction between extending this example and conclusions valid for *any* extension of the ordinary finite preparations. The question of which histories are admitted matters even for the conclusions about Hilbert-space dimension.

## 1. Histories and shifts

Fix $A>0$ and the centered incoming space $K_A$. Mark the second polarization, radial-zero pairs, in increasing angular degree. Denote their ordinary momenta by $p_i$, $i\ge1$, and their identical normalized positive momentum wavefunction by $v$. All mode sites, including unmarked ones, carry their ordinary finite translations. Take a nonzero real $g\in C_c^\infty((1,2))$, $0\le g\le1$, and choose momentum units so that the two functions of a marker momentum used below are $g(p)$ and $p^2$. Let

$$
  \mathcal P=\{u\in\mathbb R^{\mathbb N}: |u_i|\le C(1+i)^m
                              \text{ for some } C,m<\infty\}.
$$

Include finite sums of the following deformations on the kinetic chart, with compact interior time support.

* Real scalars and real linear pulses, allowing smooth shifts of all radiation pairs. For linear coefficients $a_j(t) q_j+b_j(t)p_j$ use continuous time dependence in the norm

$$
   \left[\sum_j\left((\Delta q_j)^2 |a_j|^2+
                     (\Delta p_j)^2 |b_j|^2\right)\right]^{1/2}.               \tag{ME1}
$$

Require smooth classical smearings and rapid decay in the marked sites, uniformly in time. Finite-coordinate pulses are sufficient for other corner labels. Smooth compactly supported radiation shifts satisfy the analogous conditions for their time derivatives at the usual widths in §4.4. Indeed the radial cosine coefficients of smooth data are $O((1+n)^{-2})$ by two integrations by parts, also after any fixed angular derivatives. The variances at most grow linearly in $n$ and the angular coefficients decay faster than any power. No reflection at the *outer* end of the radial interval is needed.
* Finite-coordinate real Schwartz pulses with smooth compact time support, also permitting spectators. More generally one can include smooth finite-coordinate bounded insertions with bounded spatial derivatives for which Weyl quantization is covariant under translations and the bounded time propagators exist as in (C.7), also after smooth time-dependent displacements. Schwartz pulses alone suffice below.
* Marked terms of the form

$$
      \hbar\sum_{i\ge1} \big[c_i(t)\,g(p_i+s_i(t))+d_i(t)p_i^2\big],\qquad
      \kappa_i=\int (|c_i(t)|+|d_i(t)|)\,dt\le C(1+i)^m .                      \tag{ME2}
$$

The functions are smooth, $s_i$ uniformly rapidly decreasing in the marked labels, with all time derivatives rapidly decreasing. Each $c_i$ need only be smooth at its own site. The $d_i$ and each of their time derivatives are bounded by some polynomial in $i$, possibly different for each derivative. Time supports of the coefficients are in a common compact interior interval. For a sum of such terms use the sum of the $\kappa_i$ as a bound. Write

$$
                    \beta_i(F)=\sum_{\rm terms}\int (c_i(t),d_i(t))\,dt .
                                                                    \tag{ME3}
$$

Any $u\in\mathcal P^2$ occurs, for example by taking $(c_i(t),d_i(t))=u_i h(t)$ with a common smooth unit-integral bump. The separated bumps of (IA10) work too.

The terms involving $g$ in (ME2) are locally finite on smooth classical paths. On a neighborhood of any such path all sufficiently late $|p_i+s_i(t)|$ are less than one, uniformly in $t$, by compactness of the projected time image in $L^2$. Every derivative of those terms vanishes there. The quadratic terms are smooth continuous forms on rapid angular data, and their velocity contributions are rapidly decreasing on these data. The marker flow holds its momenta fixed and adds smooth translations to the conjugate positions. Even with the linear pulses present the momentum changes on the tail are rapidly decreasing, so the same local finiteness holds on trajectories. Finite mixed Schwartz generators have bounded spatial derivatives. Thus the indicated smooth data and finite or rapidly decreasing shifts give complete classical evolutions on the kinetic chart. The classical clock invariance asserted below concerns the marked histories by themselves.

A shift $q\mapsto q+\alpha,\ p\mapsto p+\gamma$ is compactly supported in the interior. We take the radiation shifts just described, with $-\dot\gamma,\dot\alpha$ satisfying (ME1), and finite canonical corner shifts when admissible on the chart. Their kinetic correction is

$$
                \Delta I_0=\int (p\dot\alpha-q\dot\gamma+
                                           \gamma\dot\alpha)\,dt .
                                                                    \tag{ME4}
$$

Pairings are summed over the sites. They converge by the dual weights $\Delta q_j\Delta p_j=\hbar/2$. The class is closed under addition, translation of the fields, and these corrections, since shifting the quadratic terms adds only linear and scalar terms. A scalar uniform boost phase at $A$ can be included throughout.

## 2. A representation with exact source relations

Use a fixed increasing exhaustion of the canonical sites by finite sets $E_l$. Set omitted fields to centered zero and write $S_l(F)$ for the finite evolution, acting by identity on the remaining tensor factors of $K_A$. For each finite label set use the propagator of the linear and quadratic parts. The linear propagator is a Weyl translation times a scalar, and after removing it the quadratic terms are time-dependent real polynomials in commuting momenta. Their propagator is the exponential of the integrated polynomial times $i/\hbar$. Conjugate the bounded remaining terms by the resulting propagator and solve the bounded evolution (C.7). This defines the finite unitaries for any background in the class.

At this finite level time composition gives (4.2e). For (4.2d) let

$$
           R(t)=e^{-i\gamma(t)\hat q/\hbar}e^{i\alpha(t)\hat p/\hbar}.
$$

It sends $(\hat q,\hat p)$ by conjugation to $(\hat q+\alpha,\hat p+\gamma)$, and

$$
         \dot R R^*=(i/\hbar)
              (-\dot\gamma\,\hat q+\dot\alpha(\hat p+\gamma)).
$$

Thus left multiplication of the evolution by $R(t)$ replaces $F$ by $F^s+\Delta I_0$ for the truncated shift, and $R$ equals the identity at both exterior times. This computation can first be made on the polynomial propagator, using translations and quadratic phases on Schwartz vectors. The remaining bounded interaction-picture generators agree by translation covariance, so no invariance of a domain under a general bounded perturbation is required. Truncating the shifted classical deformation instead makes only a scalar error tending to zero. The omitted linear and kinetic scalar tails tend to zero by (ME1) and (ME4), the mixed terms eventually have all their sites present, and omitted terms involving $g$ vanish identically for large $l$ since $g$ vanishes near zero. The additional quadratic constants tend to zero in the tails by rapid decay. The relations therefore hold with errors tending to zero in operator norm. The same reasoning works for equality of action functionals, since evaluation on every retained classical history gives their centered restrictions.

Choose a free ultrafilter on the exhaustion. On formal words $B,C$ in these generators and their adjoints set

$$
       \langle B,C\rangle_{\infty}
              =\lim_{\mathcal U}\langle B_l\Omega_A,C_l\Omega_A\rangle ,
                                                                    \tag{ME5}
$$

where $B_l,C_l$ use the finite evolutions. This is a positive Gram form by the ordinary finite Gram inequalities. Quotient by zero norm and complete to $\mathcal H$. Left multiplication by every generator is unitary, with inverse given by its adjoint. All the norm identities above hold on $\mathcal H$, including the phase for a constant addition to the action. The vector of the empty word is cyclic. Equivalently one takes the cyclic subspace in an ultrapower of $K_A$, writing $[v_l]$ for a bounded sequence of vectors modulo sequences whose norm tends to zero along $\mathcal U$. Finite Weyls give the constant copy of $K_A$ by cyclicity of the ordinary vacuum.

The generalized limit fixes phases of infinite products, including phases of sequences of unitaries that already have the same action on all finite observables. It is not an assertion that an oscillating sequence of ordinary cutoff amplitudes converges. All the sector and dimension statements below are independent of this choice.

## 3. Exact sector classification

For $\alpha\in\mathcal P^2$, write $\alpha_i=(u_i,w_i)$ and

$$
     T_{\alpha,l}=\prod_{i\in E_l\ {\rm marked}}
                     \exp(i[u_i g(\hat p_i)+w_i\hat p_i^2]),\qquad
     J_\alpha\psi=[T_{\alpha,l}\psi].
                                                                    \tag{ME6}
$$

Each $J_\alpha$ embeds $K_A$ isometrically in $\mathcal H$, by the marked histories with a common bump. Denote its range by $\mathcal K_\alpha$. We claim

$$
    \begin{split}
       \mathcal K_\alpha=\mathcal K_{\alpha'}
          &\quad\Longleftrightarrow\quad
                      \alpha-\alpha'\in\ell^2(\mathbb N;\mathbb R^2),\\
       \mathcal H&=\bigoplus_{\mathcal P^2/\ell^2}\mathcal K_\alpha,\qquad
       S(F)\mathcal K_\alpha=\mathcal K_{\alpha+\beta(F)} .
    \end{split}                                                     \tag{ME7}
$$

Finite-coordinate insertions declared separately in §1 need not be counted in $\beta(F)$. A change in finitely many coordinates does not affect the sector.

To prove the first line set

$$
                 c(u,w)=\int |v(p)|^2 e^{i(u g(p)+w p^2)}\,dp .
$$

Then $1-|c(u,w)|$ is bounded above and below by positive constants times $\min(1,u^2+w^2)$. At zero this is the second-order characteristic-function expansion with strictly positive covariance matrix. No nontrivial linear combination of $g(p)$ and $p^2$ is constant under the Gaussian law. Away from zero the modulus is strictly less than one by continuity of the polynomial-plus-bump phase on a connected line. Uniformity at infinity follows by two tests. For $|w|\to\infty$ use a fixed negative interval bounded away from zero, where $g=0$, and the ordinary Fourier lemma after changing variables to $p^2$. For bounded $w$ and $|u|\to\infty$ take an interval where $g'$ stays away from zero. Integration by parts on it gives convergence of its contribution to zero uniformly in such $w$. In both cases the rest has mass strictly less than one.

For a nonsquare-summable difference, products of these overlap moduli on the tail tend to zero, even after removal of any finite set. Finite strings are dense, giving orthogonality of the two entire ranges. For a square-summable difference subtract the mean of each phase in (ME6). The resulting differences from one in single-site *expectations* are absolutely summable since $|e^{it}-1-it|\le t^2/2$. The centered products are therefore strongly Cauchy on the vacuum, then on every finite string. The same holds for their adjoints. Their limits are unitary. The removed scalar phases have an ultralimit of modulus one. Applying this to $T_{\alpha,l}^*T_{\alpha',l}$ proves equality of the ranges.

For the second line of (ME7) it suffices to prove ordinary strong convergence together with adjoints on $K_A$ for

$$
                T_{\alpha+\beta(F),l}^*\, S_l(F)\, T_{\alpha,l}.
                                                                    \tag{ME8}
$$

Discard a fixed finite set of sites containing all mixed terms by keeping its ordinary propagator as a separate factor. Remaining unmarked sites involve just linear propagators. Their displacement vectors converge in the one-particle norm by (ME1), and the phases converge by Cauchy–Schwarz in the dual weights, also after the time integration. Equivalently use the single-site Weyl multiplication rule (4.14) and the Gaussian overlaps of (4.9). This gives the two strong limits there.

On a marked tail site let $\epsilon_i$ bound the integrated absolute linear coefficients and the suprema of the shifts $s_i$ over all the finitely many terms. It decays rapidly. Remove the linear propagator $L_i(t)$. The remaining generator is now a sum of commuting functions of $\hat p_i$ with arguments shifted by at most $C\epsilon_i$. The resulting integrated real phase differs from $\beta_i(F)\cdot(g(p),p^2)$ by at most

$$
                       C\kappa_i\epsilon_i(1+|p|+\epsilon_i).
$$

Its exponential therefore differs from the unshifted one on $e^{i(u_i g+w_i p^2)}v$ by at most $C'\kappa_i\epsilon_i(1+\epsilon_i)$ in norm. The final linear factor $L_i$ applied to the unshifted product phase times $v$ changes it by at most $C''\epsilon_i(1+\epsilon_i+|\alpha_i|+\kappa_i)$. In fact the Weyl parameters are $O(\epsilon_i)$, the scalar phase is $O(\epsilon_i^2)$, and the derivative norm in momentum of the phased Gaussian is $O(1+|\alpha_i|+\kappa_i)$. These bounds are summable. They show that the single-site factors of (ME8) have summable norm differences from the identity *on the vacuum vector*. The same differences hold for their adjoints by unitarity. Telescoping on finite strings proves the asserted strong limits. The limit in (ME8) is thus unitary and gives the translation rule in (ME7). The orthogonal sum contains the vacuum and is invariant under the generators and their inverses. Cyclicity proves that it is the entire space.

There is no conflict with (C.7) on the original copy. For example if the quantum generators of the marked histories are bounded with integrable norm in the ordinary multiplier prescription, with no uncanceled linear or quadratic terms, the effective undisturbed coefficients $c_i^{\rm tot}(t)=\sum_{\rm terms} c_i(t)$ satisfy

$$
                         \int\sum_i|c_i^{\rm tot}(t)|\,dt<\infty .
                                                                    \tag{ME9}
$$

Indeed replacing displaced bumps by undisplaced ones gives an integrable operator-norm error bounded in integral by $C\sum_i\epsilon_i\kappa_i$. On any finite set, the oscillation of the sum of the undisplaced terms is $\operatorname{osc}(g)\sum_i |c_i^{\rm tot}|$ for those sites, since the Gaussian product gives positive mass to every finite open cylinder. A bounded multiplier given by the ordinary sum must have at least this oscillation, by holding the tail fixed. Its norm bounds half that oscillation. Mixed finite bounded terms may be removed first. Integrate and increase the finite sets. Conversely (ME9) and the displaced-bump error give integrated norm convergence of the marked truncations, and hence norm convergence of their bounded evolutions by Duhamel's inequality. Thus they act on $K_A$ by the ordinary prescription whenever (C.7) is applied this way.

## 4. Purity and the clock subalgebra

Each $\mathcal K_\alpha$ reduces the algebra of all finite Weyls and carries an irreducible representation of that algebra. Indeed on pulling back by $J_\alpha$ one gets each finite oscillator representation conjugated by its finite phase in (ME6). The von Neumann algebras of the individual finite factors are unchanged. A bounded operator commuting with all these factors takes the ordinary vacuum to a multiple of itself by the joint single-site vacuum projections. Finite strings then force scalarity.

These irreducible representations on distinct summands are inequivalent. To see it directly, in the representation on $\mathcal K_\alpha$ take the projection requiring the first $n$ marked sites to be in their respective phased vacua $e^{i(u_i g+w_i p^2)}v$, using their actual finite canonical observables. The projection is in the local von Neumann algebra. Any intertwiner of the finite Weyls respects this projection by finite-mode canonical regularity and the spectral theorem. The projection fixes $J_\alpha\Omega_A$. On $\mathcal K_{\alpha'}$ the same projections tend strongly to zero by the product overlap estimate and density of finite strings. Thus no nonzero intertwiner exists. A projection on the local vacuum is used here in the ordinary infinite-dimensional Schrödinger representation of *finitely many* pairs.

Consequently a bounded operator commuting with all the sources is scalar on each sector and has no off-diagonal blocks. Since (ME6) itself occurs among the histories and translates sectors transitively, all these scalars coincide. This proves irreducibility, including on the nonseparable sum. The cyclic state is pure. There are continuum many summands, already by the constant sequences $\alpha_i=(u,0)$ with real $u$.

Let $\mathcal B$ be generated as a von Neumann algebra by the unmarked finite Weyls and the marked momentum phases, together with the fixed-area boost. On every sector its action pulled back by $J_\alpha$ is identical, first on each generator and then on all of $\mathcal B$ by weak closure. Thus any bounded clock test in that algebra has identical responses on corresponding vectors, and any nonzero spectral projection in it has nonseparable range. A self-adjoint clock defined on $K_A$ and affiliated with this algebra restricted to $K_A$ has an isometric copy on each sector. The orthogonal sum is self-adjoint with the ordinary square-summable graph domain. It is the unique such extension whose bounded spectral calculus is in $\mathcal B$. The same conclusion for bounded tests holds when the same active approximants on every copy have a uniformly bounded weak limit on $K_A$. The direct-sum convergence follows first on vectors with finitely many sector components, then by the uniform bound.

The omission of the second radial-zero positions in the classical clock follows from the target translation in (A.44)–(A.45b), as in (IA10). This observation specifies a natural candidate for $\mathcal B$. It does not force a choice of closed quantum extension in that algebra or establish its existence on the original copy.

## 5. A single exact quadratic shear

For the zero-mode shear the sector obstruction needs no quantization postulate about bounded nonlinear functions. It follows just from the linear Weyls and (4.2d,e) for one classical polynomial action and the indicated shifts. In the following formulas $p_i$ has the momentum units fixed in §1. With a smooth compactly supported unit-integral bump $h$ take

$$
               F_\lambda=\hbar\int h(t)\sum_i\lambda_i p_i^2\,dt ,
                          \qquad \lambda\in\mathcal P.             \tag{ME10}
$$

The sign is fixed by the kinetic action $I_0+F_\lambda$. It fixes all $p_i$ and sends $q_i$ to $q_i-2\hbar\lambda_i p_i$. Polynomial growth preserves smooth angular data and the map is complete, invertible and clock-preserving at every finite centered restriction as well as classically on the full chart. The action is unbounded. No (C.7) assertion is being made for (ME10).

Use $T_i(a)=S(\int j(t)p_i\,dt)$ and $W_i(b)=S(\int k(t)q_i\,dt)$, of integrated strengths $a,b$. These are $e^{ia\hat p_i/\hbar}$ and $e^{ib\hat q_i/\hbar}$ on the original copy. Different linear representatives of the same strength agree by interior shifts, as in (IA1). Write $S_\lambda=S(F_\lambda)$. A position shift constant through the pulse shows that $S_\lambda$ commutes with $T_i(a)$. On a single site ramp $\gamma$ from zero to $b$ before the pulse, keep it constant through the pulse, then ramp it back to zero. Choose $\alpha$ zero initially, with $\dot\alpha=-2\hbar\lambda_i b h$ during the pulse, and restore it to zero only after $\gamma$ has returned to zero. By (ME4) the full change $F_\lambda^s-F_\lambda+\Delta I_0$ is a $q_i$ pulse of strength $-b$, a scalar $-\hbar\lambda_i b^2$ during the original pulse, a $q_i$ pulse of strength $b$, and a final $p_i$ pulse of strength $2\hbar\lambda_i b$, in that order. Therefore

$$
     S_\lambda W_i(b) S_\lambda^*
           = e^{-i\lambda_i b^2} T_i(2\hbar\lambda_i b)\, W_i(b).
                                                                    \tag{ME11}
$$

On the ordinary single site the right side is conjugation by $e^{i\lambda_i\hat p_i^2}$, since $p^2-(p-b)^2=2bp-b^2$. The covariance on all unmarked modes follows by their independent shifts.

Suppose in an arbitrary enlarged representation a subspace $K_A$ carries the prescribed unmarked and marked finite Weyls. Then $S_\lambda K_A$ reduces all those Weyls by (ME11), its inverse obtained using the $T_i$ commutation, and the unmarked relations. On pulling back to $K_A$ they act just as on the summand $\mathcal K_{(0,\lambda)}$ of §4. In particular **whenever $\lambda-\lambda'\notin\ell^2$, the two images are orthogonal**, by the inequivalence proof there. Indeed the projection from one reducing subspace to the other is an intertwiner. No infinite tensor phase, joint selection of a group law for $S_\lambda$, or continuity in $\lambda$ is needed. Constant real $\lambda_i$ give continuum many pairwise orthogonal copies, with identical restrictions to the active observables. If the boost is included as in (IA1), they have the same sharp area $A$.

## 6. What carries over to a larger source algebra

There are two distinct extension arguments.

1. Consider the universal algebra $\mathcal C$ of the chosen histories and relations, and the homomorphism $q:\mathcal C\to\mathcal A$ into a larger source algebra with the same labels. The specific representation $\pi$ of §§2–4 descends to $q(\mathcal C)$ exactly if $\ker q\subseteq\ker\pi$. In that case its pure vector state extends to a pure state of $\mathcal A$. Indeed the state-extension set is a nonempty compact convex face by purity on the subalgebra. Any extreme point is pure, and its GNS space contains the entire constructed cyclic space with the same inner products. The same test applies to just the original ordinary incoming algebra. For a presentation by unitary word identities and prescribed central phases, one sufficient condition for the kernel inclusion is that the representation of the smaller presented group be well defined on its image subgroup in the larger one. Induce this subgroup representation to the larger discrete group. Concretely use one copy of its Hilbert space per left coset. Left multiplication permutes the copies with the subgroup correction from the chosen coset representatives, and the identity coset recovers the prescribed subgroup representation. Central phases act as the prescribed scalars throughout if the central subgroup was included. This gives the norm bound needed to descend to the full universal completion. Additional relations can still collapse words in the subgroup. We do not presume that adjoining all physical deformations preserves this kernel condition.
2. If a larger representation already has the ordinary linear incoming Weyls and includes (ME10) and its indicated shifts, (ME11) holds there directly. Likewise the argument (IA10)–(IA11) works with the finite bounded multiplier prescription and the marker histories and tails. Neither conclusion requires extending the particular state in (ME5).

In the second situation a positive densely defined self-adjoint clock on the *entire* enlarged space has $1_{[0,n]}(\hat{\bar u}_*)\uparrow I$ strongly. Some finite threshold must have nonseparable range, as otherwise the countable union of these ranges would have separable closed span. More precisely, given any fixed unit vector $\psi\in K_A$ and $0<\epsilon<1$, for some finite $n$ uncountably many pairwise orthogonal translates $S_\lambda\psi$ have squared projected norm greater than $1-\epsilon$. This follows by a countable union over $n$. If the clock and area strongly commute the same statement holds in the sharp-area sector. With affiliation in the active algebra, a single nonzero response on the original sector already suffices at that particular threshold. Without it the countable-union argument does not select a prescribed threshold.

Thus admitting the histories while keeping all the copies in the spectral resolution would contradict (5.48c) for all sufficiently large thresholds of that same clock. Assigning an infinite reading to a nonseparable orthogonal complement in a cutoff limit need not give such a resolution. Restricting the admissible histories to operators on just the original $K_A$ also excludes the displayed obstruction, since (ME11) with a constant nonzero shear already makes that representation of the enlarged history class impossible.
