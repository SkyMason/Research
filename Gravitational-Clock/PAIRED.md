# Can two normalized copies test the dimension?

**Yes, given access to a specified family of experiments.** One projection acting on a pair of copies is enough. The two copies can make both the difference of their positions and the sum of their momenta small. A state with few independent terms across the two copies has a very low probability of doing this in many modes. This gives a dimension test for the entire $H_D$ of [arXiv:2611.34924v4, (5.48c)](https://arxiv.org/pdf/2611.34924v4#page=53), even if no incoming state survives.

**The gravitational conclusion remains open.** The experiment uses the nonlinear classical reconstruction on commuting combinations of variables. The operator whose spectral projection selects $H_D$ uses the ordered one-copy squares in (4.16) and (5.5). The paper does not supply the probability of the new experiment on the selected states.

## The test in three steps

1. Prepare a normalized finite section of (D.22). For a rank-$r$ cut $F$ in $H_D$ and an orthonormal basis $e_i$ of its range, removing a fixed isometric part leaves

$$
       \Phi_F=\frac{\sum_i T^{1/2}e_i\otimes\bar e_i}
                        {\sqrt{\operatorname{Tr}(FT)}},
       \qquad cI\le T=C_b^*C_b\le I,\quad c>0 .
$$

   The weight bound is (5.39c). A version using $T=I$ needs only the Hilbert space and its finite cuts.

2. Act by one unitary on each copy, after clock selection. Project onto a fixed copy of the incoming radiation space on each side, available by (4.27). Count a miss as failure. Within those spaces measure

$$
             q=(q_L-q_R)/2,\qquad p=(p_L+p_R)/2 ,
$$

   where $p_R$ is the ordinary coordinate momentum on the second wavefunction. The commutators cancel. [The exact transform](notes/symbol_window.md) specifies the signs, the reference area profile and the probability law.

3. Read the classical clock $U$ on these data with both polarizations. Test $U\le R$ at any fixed $R$ strictly above the shear-free reading of that profile. For the optimized test take the supremum over both unitaries and all finite cuts, assigning zero to the empty case.

| Dimension of $H_D$ | Optimized probability | Fixed operations and growing cuts |
| --- | --- | --- |
| Finite | Tends to zero as the number of measured nonconstant modes grows | For all finite cuts ordered by inclusion the probabilities eventually stabilize |
| Infinite | Equal to one as a supremum at **every** finite resolution | At one fixed resolution there are fixed operations for which probabilities have liminf zero and limsup one |

[The fixed-operation theorem](notes/paired_fixed.md) works for every specified sequence of unbounded ranks. The operations may depend on that sequence and are fixed before the experiment runs through it. They can be self-adjoint involutions. On the net of all finite cuts, the same operation can be used on both sides. One can even choose a single basis with the finite cycle grouping from (5.47) for which the oscillation occurs. The construction does not identify its projection with the shifted boost probe of (5.46a).

## How many terms does it take?

Let $N\ge1$ be the radial frequency limit and $M=(L+1)^2$ the number of real angular harmonics. Put $d=(2N+1)M$. A pure state of Schmidt rank $r$ is a sum of $r$ product terms. For **every** such state, at any resolution, the probability is bounded by

$$
           r\left(\frac{C\log(e+R)}{N^2 M}\right)^{d-1}.
$$

The result allows arbitrary correlations within each leg. For the sections above, the leading transition in optimized probability from zero to one occurs at

$$
                     \log r \sim d\log(N^2 M)
$$

as $NM\to\infty$. More precisely, any fixed fractional deficit forces probability tending to zero, and any fixed fractional excess gives probability tending to one. Either resolution can stay fixed. The formula makes no prediction exactly at equality.

* [The paired proof](notes/paired_rank.md) gives a product-vector estimate and a matching construction from a projection onto all oscillator strings of bounded total number. A displacement calculation shows why its joint probability concentrates. Grouping ordered Schmidt coefficients into equal-size blocks handles every admissible weight.
* [The energy estimate](notes/weighted_energy.md) proves that small classical readings control the diagonal energy with weight $\sqrt r$ in the radial position $r$. It identifies all bounded nonnegative radial weights that work. The unweighted energy can grow as $\log N$ on a fixed sublevel even for one geodesic in the target.
* [The volume proof](notes/angular_volume.md) combines radial Gram determinants and an angular determinant inequality to retain the first radial constants. Counting only nonconstant radial labels would miss a leading contribution when $N$ is fixed. The second constant positions do not affect the clock, and their momenta can be squeezed locally.
* [The fixed-input limit](notes/symbol_window.md) applies to every normal input, without optimizing operations. It gives a necessary condition on the actual incoming restriction of a finite-rank clock projector, using only ordinary finite-coordinate Weyl transforms.

## What still has to be shown?

There are two different uses of (4.28). For the optimized probabilities the unitaries can be approximated on each finite list by source operations. For the fixed experiments, the proof uses the whole von Neumann algebra at once. A strong approximation on fixed vectors alone need not be uniform as the tested states change. Thus one route to finiteness would be to prove convergence for the indicated **fixed** probes as a consequence of gravitational gluing. To disprove finiteness one could instead independently bound the success probabilities away from zero along increasing resolutions, even on a subsequence.

The [open and closed gluing review requested by Justin Candler](https://github.com/nousentllc/chandrasekaran-section-5-2-review/blob/d6027fde66c60fcdf4cabf3518311fa5563d220a/reviews/gluing-bound/README.md) already identifies two sufficient results. A finite-norm connected preparation with the stated product overlaps gives a Bessel bound. A strictly positive limiting replica purity also bounds rank. For the first, $n$ orthogonal product states with squared overlaps at least $c$ cost squared norm at least $nc$. For the second, if $c\le t_i\le1$ are the compressed weight eigenvalues, then $\sum t_i^2/(\sum t_i)^2\le (1+c)^2/(4cr)$ by $t_i^2\le(1+c)t_i-c$. Both calculations check out. Establishing either physical premise independently is still necessary for those approaches. The new tests require only normalized finite sections and a convergence or probability estimate on them. See also [the prior claims review](PRIOR_CLAIMS.md) for the correspondence between equation numbers in different versions.

[Offline controls](checks/check_paired.py) compare radial integrals against independent oscillator transition sums using exact rational arithmetic. They also cover the angular kernel, determinant sampling, finite Schmidt approximations and weighted pulses.
