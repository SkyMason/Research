# When do normalized probabilities force finite dimension?

A sequence of states can look settled on every fixed finite list of oscillators while its entire weight moves away from every finite-dimensional subspace. For example put one quantum at site $n$ and vacuum elsewhere, then send $n$ to infinity. Every fixed finite list eventually looks exactly like the vacuum. The states themselves remain orthogonal.

**Proved on the specified incoming Gaussian space.** One family of bounded sources, indexed by a real number and chosen before any states or cutoffs, detects every such failure. Convergence of its return probabilities at **every** parameter is equivalent to convergence of the density matrices in trace norm. There is a version that still works when both the sources and the states are truncated to the same growing sets of modes.

**Conditional for gravity.** A normalized closure rule that requires this convergence on the tested space forces finite dimension for an exhausting sequence with the weight bounds of [v4 (5.39c)](https://arxiv.org/pdf/2611.34924v4#page=51). We have not derived that rule for these sources or identified the entire cut with this space. In particular (4.52) composes amplitudes between fixed external states. Here the normalized preparations themselves change as the cut grows.

## What to compare

Fix a nonzero finite-rank cut $Q$ and the right marginal of the normalized vector in (D.22), with the conjugate leg identified for probabilities. Write

$$
       \rho_Q=\frac{Q W Q}{\operatorname{Tr}(QW)},\qquad
       W=C_b^\dagger C_b,\qquad mI\le W\le MI,\quad m>0 .
$$

Only the common bounds on the accepted space matter for the sequential test. For a bounded self-adjoint generator $L(t)$ the number compared is

$$
          p_Q(t)=\left|\operatorname{Tr}\big(\rho_Q
                                     e^{i\pi L(t)/2}\big)\right|^2 .
$$

The parameter $t$ controls the shape of the classical source. Physical time is a separate variable. The exponential is taken on the ambient space first, as in (C.22). Compressing the generator first changes the test.

If $\operatorname{rank}Q\to\infty$, then $\|\rho_Q\|\le M/(m\operatorname{rank}Q)\to0$. A trace-norm limit would have operator norm zero and trace one, an impossibility. Thus the measurement theorem rules out unbounded ranks as soon as the required probabilities converge, regardless of their predicted values. This argument makes no estimate of the unnormalized gravitational partition function.

## Which version fits the data?

| Information provided | Mathematical conclusion | Proof |
| --- | --- | --- |
| A state on the incoming space, with a Borel return function for a specified entire classical family | It is represented by an ordinary density matrix. The probabilities determine that matrix. | [Normality and reconstruction](notes/normal_curve.md), §§1–7 |
| A sequence with pointwise convergence of all these probabilities, using the full incoming operators | Trace-norm convergence. No continuity hypothesis on the limit. | [Sequence argument](notes/normal_curve.md), §§6–7 |
| Varying finite sets of modes, with omitted modes in the vacuum for states and centered at zero for symbols | A second family gives the same equivalence for simultaneous cutoffs. | [Simultaneous theorem](notes/simultaneous_curve.md) |
| A single state with probabilities tending to one at an explicit sequence of source settings approaching zero | Normality. Two samples also give a quantitative bound for a finite weighted cut. | [Countable test](notes/normal_samples.md) |
| Convergence directed by inclusion of all finite subspaces, common weight and ambient probes | Every sequence of ranks tending to infinity has the same limits. This can exclude an infinite incoming subspace even inside a larger cut. | [Finite additions](notes/normal_curve.md), §8 |

For the countable test put $m_j=2^{j^2}$ and sample at $t_j=1/m_{j+1}$. Let $D_d$ be the larger deficit $1-p_Q(t_j)$ for $j=2d-1,2d$. If $1-2(D_d+e_d)>0$, with $e_d$ the explicit error in (CT4)–(CT5), then

$$
         \operatorname{rank}Q\ \le\
           \frac{M}{m}\,\frac{(2d+1)^d}{1-2(D_d+e_d)} .
$$

In an exhausting net the same conclusion of finite dimension follows if for these particular probes the limiting probabilities exist and tend to one as $j\to\infty$. Pointwise convergence alone need not give that continuity. A further distinction matters for the Borel test. A pointwise limit of a **sequence** of Borel probabilities is Borel. For a general directed net that implication is unavailable.

## How the construction works

1. **A small symbol can have a large Weyl operator.** Exchange the vacuum and level 81 on each site of a long auxiliary block. The operator has norm one. Its classical symbol has supremum at most $0.843$ per site. Making the block longer pays for the derivatives of an increasingly complicated event on other sites. [Classical charts and flows](notes/tagged_chart.md) cover the angular walls as well as the canonical coordinates.
2. **A first successful exchange reads an event.** On every finite occupation string sufficiently late unused blocks are in vacuum. Two exchanges with different phases therefore square to the chosen projection and anticommute. One consequence is a single [exact vacuum reflection](notes/vacuum_pulse.md). A simpler [sequence-dependent construction](notes/sequence_trace.md) gives a quantitative separation without encoding a parameter.
3. **Probabilities suffice.** Varying the direction of the two exchanges makes the imaginary part of the amplitude arbitrarily small while keeping its real part fixed. Binary instructions encode a list of events and any chosen sublist. A real parameter approximates the resulting operator in norm. Measurability on these sublists forces countable additivity by a two-color and three-color partition argument. That step matters for a state which could otherwise assign zero to every finite-dimensional space.
4. **Changing the mode cutoff introduces another failure.** Put one quantum on *each* retained site. Every complete vacuum-to-81 exchange misses the vector. An incomplete block gives zero after omission. The first family then returns probability one at every matching cutoff. [Smoothed dilations](notes/simultaneous_tags.md) solve this problem on occupied blocks. The [combined family](notes/simultaneous_curve.md) codes the required choices before the state sequence is known.

For the combined smooth family, each real parameter has a finite sum of Schwartz cylinders at each finite cutoff. For the entire variant a norm limit of such operators is used there. The shape dependence of the quantum generators is weak-operator continuous. Assuming their operator-norm continuity in shape would change the problem.

## What could settle the physical question?

For this route, identify an allowed source prescription in the full representation and prove that the normalized closed probabilities converge for that prescription. Specify the order of removal of mode and cut restrictions. Testing just a reduced state leaves the dimension of any discarded multiplicity uncontrolled. The problem of finding a nonzero state of finite clock cost is independent.

The [offline controls](checks/check_normal.py) check the exchange identities under omissions, parity traces, sample and decoding bounds, the dilation Gaussian integral and the occupied-block example. The proofs of the infinite-dimensional statements are in the linked notes.
