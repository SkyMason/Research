# Can bounded angular operations stay inside a finite clock window?

The incoming data in [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4#page=77) include a real coordinate $\xi_i$ controlling how two angular labels are identified and a canonical momentum conjugate to it. **Both drop out of the classical clock in the paper's common generator labels.** If the quantum clock leaves this oscillator unrestricted, there is an immediate obstruction to a nonzero finite number of states. A second question is whether operations on this oscillator still act as expected after an arbitrary preparation that may change the area.

The results here make that question quantitative. For example, in the ordinary representation there are two explicit bounded pulses such that **every nonzero finite-dimensional subspace loses more than 8.25% of its uniform mixture under at least one pulse**. This bound is independent of the dimension. We give several ways to test whether the physical theory preserves the relevant amplitudes. The result for the full clock is conditional.

## 1. Why this pair?

In the diagonal data (A.45b) the coefficients of the reconstruction are determined by $Q^\alpha,P_\alpha,\rho_y^2$ and the fixed parameters. Equation (A.44) uses no extra angular identification. The corner momentum shift is inverted *after* reconstructing those fields. The area density in (5.1) uses the log-area variable $h$, which is independent of $\xi_i$. Thus at fixed canonical data the clock symbols omit this pair at all angles simultaneously. [The calculation](notes/identification_pair.md) discusses the pullback in (A.13), the order of the momentum shift and what happens on operator domains.

On the incoming space $K_A$ the oscillator is an ordinary $L^2(\mathbb R)$ factor. A clock constructed on the remaining factors and tensored with identity has either zero or infinite incoming rank at each threshold. The same follows for a weak limit of the bounded resolvents respecting the symmetry. The hard question for this argument on $K_A$ is whether any state is accepted. On the larger GNS space $H_\omega$ one must also identify how the angular operations act on states outside the incoming subspace.

## 2. Two copies and two tests of rank

Fix the other variables arbitrarily. Divide momentum into overlapping intervals whose squared weights add to one. Send each interval twice to two fresh disjoint intervals by modulation in position. The [explicit placement](notes/angular_copies.md) makes every midpoint stay away from momentum zero. This matters because the canonical momentum in $\xi_i$ tends to zero at either coordinate wall at fixed physical chart momentum. The resulting smooth bounded classical sources extend by zero through the walls and have complete flows. Their Weyl generators on the chosen pair are bounded.

The two copy operators $S_i$ are finite linear combinations of the source unitaries, with

$$
           S_0^*S_0=S_1^*S_1=I,\qquad S_0^*S_1=0 .
$$

* If the two copies obey these identities on the accepted space and take it into itself, $k$ repetitions produce $2^k$ orthogonal copies of any one accepted vector.
* Even without invariance, suppose the inputs $S_0^n S_1 u$ retain their ordinary Gram matrix. For unit $u$ these are orthonormal. If the accepted probabilities have positive upper limit, the window cannot be finite-rank, by Bessel's inequality. Equations (B13)–(B14) give the corresponding test with the area weight and time evolution of (5.32).

## 3. Which measurements would suffice?

The rows of this table are separate sufficient tests. Each requires that the indicated operations preserve the proposed finite window, or the corresponding intertwining statement where specified. Each measurement must refer to the same canonical pair and sphere labels as the clock.

| Measurements to compare with ordinary oscillator calculations | Consequence if the proposed window has finite rank $d>0$ |
|---|---|
| [Two matrices of single-pulse amplitudes](notes/angular_gap.md), (G1)–(G3), in one orthonormal list spanning the window | At least one compression has mean squared leakage greater than $0.0825$ in every ordinary realization. Two unitary restrictions cannot both agree with the matrices. |
| [Two correlations in a normalized doubled state](notes/angular_gap.md), (G6)–(G8), with arbitrary unitaries on the other leg | In the ordinary calculation the sum of real parts is less than $1.835$. Exact intertwining on the nonzero finite-rank preparation (5.32) gives $2$. |
| [Three individual expectations on each tested vector](notes/few_pulses.md), (T6) | For some vector at least one discrepancy exceeds $1/144$. The state in the ordinary comparison can vary between vectors. Only the first two operations need preserve the window. A separate pair of probes gives a positive uniform gap with two expectations in (T18). |
| [One word of eight group commutators](notes/identification_commutator.md), (H2), (H8)–(H12) | Matching the real part after a known phase correction to one forces an irrational scalar commutator phase on the window. The determinant there must be one. These pulses have **all derivatives bounded** in the canonical chart. |
| [Sequential probabilities on a dense set and compact reflections](notes/angular_compact.md), (AC2), (AC9) | Every loss of one-mode mass at infinity forces an oscillation under a suitable smooth pulse. In its absence the compact projections span the whole representation, whereas every such projection must vanish on a finite invariant window. |

The proof of (G3) uses the fact that the two copies move all momentum components outward by at least a fixed amount. It constructs an orthogonal basis indexed by words with two letters. A change of basis using the semicircle measure converts two functions of the pulse operators into translations on the four-regular tree. The upper bound $2\sqrt3$ on its adjacency operator gives the stated discrepancy, including when the other leg in a doubled experiment acts on a different Hilbert space.

## 4. Where a gravitational argument must go further

The arithmetic identity of a source word can be exact on every ordinary oscillator, for every other state and at every resolution. To apply it in (4.27), it must remain true **after the earlier preparation** being tested. Equation (F.8d) discusses ordered products of dressed sources, and §7.1 discusses an extension once a state on the full quadratic-action algebra is specified. The incoming representation and packet comparisons alone have not supplied these identities on arbitrary histories. The new pulses meet the bounded-generator conditions in (C.7). They are more general than the Schwartz symbols explicitly used in (C.19).

An independent issue is whether the actual closed fields and their domains preserve the angular operations. Conjugating a clock and its projector together under relabeling, as in (E.16), does not prove this for one fixed projector. Dropping the second term of (C.22) without proving invariance can erase precisely the loss measured here.

These distinctions give two concrete directions for an independent check.

1. Test just the real word identity (H9) on the states $\pi_\omega(a)\Omega_A$ used in the GNS construction. It is enough for their projections to span the proposed finite window. Explain whether the area resolution preserves that particular zero deficit.
2. Check whether the bounded clock resolvents commute with those same source factors on the actual represented space. Alternatively compute the two correlations in (G6) on the proposed normalized preparation and compare with (G7).

If those tests exclude positive finite rank, the possibility of zero rank still matters for the inequality in (5.48c). It would also make the thermal normalization in (5.48a) undefined. Determining whether there is a surviving vector at fixed positive coupling remains open.

[Finite checks](checks/check_angular_pair.py) verify the interval separations, half-shifts, two-component rotations, tree moments, overlap corrections and margins in the scalar tests. Run `python3 -I checks/check_angular_pair.py` in this directory. The analytic proofs and their hypotheses are in the linked notes.
