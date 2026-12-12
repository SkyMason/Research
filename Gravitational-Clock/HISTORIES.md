# Which preparations fit in the incoming Hilbert space?

There is a representation question before counting the states in a gravitational clock window. [Section 4.1 of the paper](https://arxiv.org/pdf/2611.34924v4#page=27) prescribes identities for adding sources to the action, including changes of variables away from the boundary. Sections 4.3–4.5 specify how incoming sources act at a fixed area. **A smooth, complete, area-preserving classical history can satisfy the geometric conditions and still have no unitary on the chosen incoming Fock space compatible with the finite source rules.** This can happen even when the history leaves the entire classical clock unchanged.

There are two implications for (5.48c).

* If the incoming representation is required on just $K_A$, one must check which histories it admits. Smoothness and preservation of area alone are insufficient.
* If a larger representation admits the histories below, it contains uncountably many orthogonal states at a single fixed area. A self-adjoint clock densely defined on that whole representation then has a nonseparable window at some finite reading. With the smaller domain allowed in (C.14), it matters which states ever receive a finite reading.

These are mathematical results about specified source classes. We have no proof that v4 admits the additional histories on its full algebra or that any particular state has a finite reading. Admitting the histories on a larger space can change the incoming subalgebra in (4.27).

## One calculation with a quadratic source

Take the second polarization and its constant radial mode in each angular harmonic. Denote the resulting canonical pairs by $(q_i,p_i)$. Adding an angular function independent of the radial coordinate to the second position shifts $Z^2$ by that function. Both velocities and $Z^1$ are unchanged by (A.44)–(A.45b). The clock in (5.4) can depend on $p_i$ but omits $q_i$.

Fix a smooth time pulse $h$ of integral one. In the kinetic reference action (4.4), consider the deformation

$$
                  F_\lambda=\hbar\int h(t)\sum_i\lambda p_i^2\,dt.
$$

On smooth angular data the series defines a smooth quadratic form. Its complete flow holds $p_i$ fixed and sends $q_i$ to $q_i-2\hbar\lambda p_i$. All classical readings are unchanged. It is an unbounded action and the bounded-generator theorem (C.7) does not apply to it.

If $S_\lambda=S(F_\lambda)$ exists with the indicated compact shifts, (4.2d,e) force the exact transformation of the finite Weyl operators

$$
  \begin{split}
      S_\lambda T_i(a)S_\lambda^*&=T_i(a),\\
      S_\lambda W_i(b)S_\lambda^*&=
                    e^{-i\lambda b^2} T_i(2\hbar\lambda b)W_i(b).
  \end{split}
$$

Here $T_i(a)=e^{ia\hat p_i/\hbar}$ and $W_i(b)=e^{ib\hat q_i/\hbar}$ on $K_A$. The [derivation in §5](notes/marker_extension.md) only shifts one site at a time. It never assumes that the infinite product of the finite shear operators exists on $K_A$.

In units with original momentum wavefunction $\pi^{-1/4}e^{-p^2/2}$, a single-site shear multiplies it by $e^{i\lambda p^2}$ after absorbing the fixed width into $\lambda$. For two choices the modulus of their overlap on $m$ sites is

$$
                    (1+(\lambda-\lambda')^2)^{-m/4}.
$$

It tends to zero when the strengths differ. Testing the corresponding local vacuum projections beyond any fixed finite set proves that the entire spaces $S_\lambda K_A$ and $S_{\lambda'}K_A$ are orthogonal. This gives the obstruction already for $\lambda'=0$ and one nonzero strength. If the uniform boosts are represented as in (4.23), these spaces have the same area. The construction keeps all positive radial widths fixed.

## Can bounded histories do this?

Yes, with a distinction between a classical bound and a quantum one. [The bounded example](notes/incoming_admissibility.md) uses disjoint blocks of $j$ radiation oscillators. The Weyl symbol for exchanging levels $0$ and $81$ has supremum below $0.843$. Taking the product gives a bound of $0.843^j$ while the quantum generator still has norm one. Successive pulses can accumulate inside a compact time interval, with the classical data and all fixed derivatives smooth through that time. Every finite set of pulses uses the stated Schwartz rule (C.19). The time integral of the norms of all their quantum generators diverges.

The source relations still determine every finite set of one-site measurements after the whole history, **if admitted**. The empirical mean of bounded cosine tests distinguishes every pair of strengths. This argument also works for a variant preserving the classical clock in §4. A unitary for a completed history is a weaker requirement than norm-continuous evolution of the vacuum through the accumulation time. The latter is impossible even on a larger space for the example.

## How much of a larger representation does the clock see?

Write $\mathcal M$ for the closure of the finite-cost domain and extend its finite-window projections by zero as in (C.14). If all the windows through integer readings are separable, their closed linear span $\mathcal M$ is separable. Thus $\mathcal M$ must be orthogonal to **all but countably many** of the mutually orthogonal copies at this area. This conclusion needs no symmetry of the clock.

| Further information | Consequence |
|---|---|
| The actual bounded spectral effects belong to the algebra generated by the unmodified variables and the indicated momentum phases. | The copies related by quadratic shears have identical readings. A nonzero response on $K_A$ gives nonseparable range at that threshold. |
| [Two-pulse preparations](notes/gaussian_sectors.md) are admitted, giving distinct real product Gaussians of the shape (4.9). | Individual momentum laws can be singular while their mixture is equivalent to the original law. A common sequence of scalar probabilities can then transfer a positive response to uncountably many orthogonal sectors. |
| [A one-sided test](notes/gaussian_transfer.md) holds for arbitrarily small width changes within whole angular multiplets. | With the original response bound there, every threshold strictly above one with a nonzero incoming state has nonseparable range. Only one direction of comparison on the extra sectors is needed. |
| A countable common family of actual graph pairs satisfies (GT12), with a core on the original sector alone. | [The graph argument](notes/gaussian_transfer.md) forces a common measurable clock resolvent on almost every tested sector. This works even with a nondense final clock form. |

The last two tests allow width variation between angular degrees in the second radial-zero channel. They examine alternative preparations in one common representation. The original §4.4 cutoff calculation keeps the widths equal in every angular label of a channel.

[An explicit pure representation](notes/marker_extension.md) realizes the finite operations and the indicated extra phase histories, including arbitrary backgrounds in that class. Two phase sequences give the same sector exactly when their difference is square summable. Extending this representation to all gravitational sources would require the compatibility in §6 there. No such extension is used in proving the obstruction for any representation that already contains the required operations.

## Checks

Run `python3 -I checks/check_histories.py` here. The [script](checks/check_histories.py) controls the exchange bound, the one-mode phases, the empirical mean, the restoration of auxiliary sites and the density moments for the two mixtures. Proofs of the infinite-dimensional assertions are in the linked notes. The [angular pair test](ANGULAR_PAIR.md) treats different bounded sources that act within the original representation.
