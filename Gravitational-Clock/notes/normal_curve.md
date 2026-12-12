# One real source parameter tests normality on the incoming Fock space

The normalized cut sums in [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (5.39)–(5.41) and (D.22), pose a convergence question. At each finite rank they are ordinary density matrix expectations. A limiting state on an infinite-dimensional space might assign probability zero to every finite-dimensional projection. We give a one-parameter test for exactly this issue, using bounded generators on the incoming Fock space. Sections 6–8 state the implications for dimension, the additional hypotheses and the recovery of density matrices. The [simultaneous version](simultaneous_curve.md) addresses varying cutoffs on the sources as well.

## 1. Result and assumptions

Use the centered Gaussian space $\mathcal K=K_A$ with fixed parameters as in [the sequence test](sequence_trace.md). A state $\omega$ on $B(\mathcal K)$ is a positive linear functional with $\omega(I)=1$. It is **normal** if $\omega(B)=\operatorname{Tr}(\rho B)$ for some positive trace-class $\rho$ of trace one. In this note the letter $\omega$ can denote any such functional, including a candidate normalized closed state. It need not be the particular pure extension used for the open preparations in (4.27).

**Theorem 1.** There is a single real family of bounded classical symbols $f(t)$, $0\le t\le1$, chosen independently of $\omega$, with the following properties.

* The dependence on $t$ extends to an entire function of a complex parameter, with uniform convergence on compact parameter disks in each of the smooth symbol norms specified in §3. For real $t$ the symbols are real. They have bounded derivatives of every fixed order. The parameter is a control of the shape of the source. For physical time $\tau$ one may take a single profile $(\pi\hbar/2)j(\tau)f(t)$, with $j$ real, smooth of compact support and integral one.
* On setting omitted canonical coordinates to their centered zeros, every finite restriction is a finite sum of Schwartz cylinders. Its Weyl operator $L_\Lambda(t)$ is a self-adjoint contraction for real $t$. As finite mode sets exhaust the labels these converge strongly for each fixed $t$ to a self-adjoint contraction $L(t)$ determined by (T6). Write $U(t)=e^{i\pi L(t)/2}$.
* A state on $B(\mathcal K)$ is normal **if and only if**

$$
                t\longmapsto |\omega(U(t))|^2
                    \quad\text{is Borel measurable on }[0,1].       \tag{R1}
$$

Borel measurability here is for the ordinary Borel sets, with no completion by sets of measure zero. The proof takes restrictions along continuous maps from the space of binary sequences. Lebesgue measurability alone would not justify those restrictions.

Only the **classical symbols** are claimed to be entire in the shape parameter. The family of Hamiltonians is weak-operator continuous on $\mathcal K$. We make no assertion of norm continuity of these Hamiltonians or continuity of their pulse probabilities in $t$. At fixed $t$, evolution in the physical time of (C.7) is norm continuous. The proof exploits this distinction.

## 2. Two countable lists of possible projections

Let $P_{j,n}$ be the projection for occupation $n$ at site $j$, with identity elsewhere. Use two types of lists of events $F_i$, each a diagonal projection on a finite set of sites.

1. Each event in the list is a pair of positive levels

$$
        F=P_{j,2a+1}+P_{j,2a+2},\qquad a\ge0.
$$

Allow any sequence of distinct such labels $(j,a)$. Repeating a site with a different pair is allowed.
2. Each event in the list is a product on a finite nonempty set of sites $B$,

$$
        F=\prod_{j\in B}(P_{j,0}+P_{j,m_j}),
                \qquad m_j>0\text{ odd}.
$$

Use disjoint sets $B$ within each list. The odd levels may be chosen independently.

In both cases use $E_i=F_i\prod_{k<i}(I-F_k)$. These are mutually orthogonal. At a repeated site of type 1 reduce products first by orthogonality of the distinct pairs. A single level projection has symbol $2(-1)^n$ at zero, so both elementary pairs have symbol zero at the omitted site. As in [the vacuum construction](vacuum_pulse.md), restricting the symbols gives the same first-event calculation, with any event having an omitted site set to zero. Orthogonality survives every finite restriction.

On an event $E$ of this form, construct two self-adjoint contractions $H_E,K_E$ as in (V1)–(V5). We are free to construct new copies for different finite histories. The identities are

$$
    H_E^2=K_E^2=E,\qquad H_E K_E+K_E H_E=0 .                         \tag{R2}
$$

For clarity, the construction uses infinitely many finite auxiliary blocks of fresh radiative modes outside the finite support of $E$. On each site exchange levels zero and 81. The two choices on the first site of the block differ by a phase of $i$ in one direction and its conjugate in the other. On the rest of the block use the real exchange. The projection $G$ of the block is the product of $P_0+P_{81}$ on its sites. In that row apply the exchange only on $E$ and on failure of all earlier block projections, inserting their complements. Every finite occupation string is vacuum on sufficiently late blocks. Thus the first successful block gives (R2). All finite restrictions retain the support in the restricted $E$, with the square possibly smaller, and every real unit linear combination remains a contraction. On omitting any block site both exchanges and the block projection become zero. See [the full proof](vacuum_pulse.md), §§1–2.

For any one list, infinite or finite, and any selection of its indices, let $P$ be the strong sum of the selected $E_i$. Choose one pair (R2) per selected event and sum the pairs strongly to obtain $H,K$. Then $H^2=K^2=P$ and $HK+KH=0$. No commutation between exchanges and the events of *different* rows is needed, since each exchange has its own two-sided orthogonal support. For $J_\theta=(\cos\theta)H+(\sin\theta)K$,

$$
 e^{i\pi J_\theta/2}=I-P+iJ_\theta,\qquad
        \inf_\theta |\omega(e^{i\pi J_\theta/2})|=1-\omega(P).       \tag{R3}
$$

Indeed $\omega(H),\omega(K)$ are real and some direction on the circle is orthogonal to the resulting real pair. At every direction the real part is $1-\omega(P)\ge0$. This uses positivity of the state and involves no exchange of a functional with an infinite sum.

## 3. One analytic family for all lists and all selections

The construction has two stages. Binary instructions select events, an angle and the terms to include. A single real parameter then produces a probability law on these instructions. The averaging that defines $L(t)$ is done on the **ordinary Fock space**, before applying any possibly singular functional.

### 3.1. Instructions

Use infinite sequences of bits. A finite prefix is called a word. The following decoding gives a specific countable tree.

* Start with $d$ zeros and a one, $d\ge1$. The next $d$ bits specify the integer $b\in[0,2^d)$ in binary. Set $\theta=2\pi b/2^d$. If no valid header is completed, emit no events.
* One more bit selects type 1 or type 2 above. For each type fix an enumeration of its countable possible elementary events. For example order them by increasing sum of the integer entries in their description, then lexicographically, using increasing site lists.
* Read successive instructions $1^k0a$, $k\ge0$, $a\in\{0,1\}$. The zero-based index $k$ specifies the event. The final bit $a$ says whether to include its row. All earlier events, included or not, enter the first-event projection $E_i$. Stop at an invalid event such as an exact repeat of a type 1 pair or overlapping type 2 blocks. An unfinished instruction emits nothing.

Each finite word ending exactly at the completion of a valid, included instruction is an active node $s$. Construct a pair $H_s,K_s$ supported by its $E_i$. **For fixed $d$ and identical event instructions, use the same pair for all $2^d$ choices of the angle bits.** The choices of blocks may depend on $d$ and the finished instructions, and never require future input. This convention makes (R3) applicable as the angle varies at fixed $d$.

For a path $\alpha$, let $J(\alpha)$ be the strong sum of $(\cos\theta)H_s+(\sin\theta)K_s$ over its active nodes. It is a self-adjoint contraction. It acts by zero if there are no active nodes. For each vector the dependence on $\alpha$ is Borel by the finite-depth approximations. Its finite mode restriction $J_\Lambda(\alpha)$, constructed by the restriction of the individual symbols, is also a self-adjoint contraction.

The finite mode restrictions converge strongly for every path. On a finite string with a first true event, all tests up to that event stabilize. If the row is selected, its first successful auxiliary block also stabilizes. If the row is skipped, no later row can act. On a string with no true event, omission can only delete events and cannot create one. This also covers paths with finitely many complete instructions. Extend from the finite strings by the common bound.

### 3.2. Weights and convergence

For $l\ge1$ choose independent bits with probabilities of one

$$
    p_l(t)=\frac{1-\cos(2\pi\,2^{l^2} t)}2,\qquad
      w_s(t)=\prod_{l=1}^{|s|}p_l(t)^{s_l}
                         (1-p_l(t))^{1-s_l}.                       \tag{R4}
$$

Here $w_s$ is the probability of prefix $s$. Define the symbol $f(t)$ by adding the real symbols of the active nodes, each multiplied by its $w_s(t)$ and with the indicated orientation. All these scalar weights are entire. To specify the convergence, enumerate the pairs of a node (ignoring the finitely many angle choices) and an auxiliary block number in its row. Choose an enumeration putting earlier block numbers of any row first, for instance by increasing sum of word length and block number. At every step there are only finitely many preceding blocks.

The head of each exchange term is fixed before the length of its new block is chosen. It is the finite symbol of the first-event projection times the complements of earlier block projections in its row. By (V2) and [the chart estimates](tagged_chart.md), enlarge the block at step $n$ until both exchange terms, **including all their finitely many angle choices and weights**, have total bound at most $2^{-n}$ through the first $n$ phase derivatives on the disk $|t|\le n$. One may add a fixed number of derivative orders, replace $2^{-n}$ by $\gamma 2^{-n}$, and require at least $n$ sites in the new block. These estimates concern the classical symbols in the canonical and regular angular chart norms of that note, including its smooth output estimates. They are possible because the finite weights have finite maxima on each disk, while an exchange on $D$ has symbol bounded by $0.843^{|D|}$ and derivative costs only polynomial in $|D|$ at fixed order. We can and do require the bounds also for all restrictions at centered zeros and for the sup norms on all real phase sequences. For a definite choice, take the first available block in the fixed radial channel of the least length meeting these bounds. Avoid previously used auxiliary sites and the current event sites.

This proves local uniform convergence in the complex parameter in each indicated norm, hence entire dependence by the Weierstrass theorem or the Cauchy integral formula. For real $t$ the bounds on the scalar weights can also be imposed over the entire real line by periodicity. No complex Hamiltonian estimate is required.

Only finitely many terms survive any finite restriction. By linearity, their self-adjoint operator is

$$
             L_\Lambda(t)=\int J_\Lambda(\alpha)\,d\nu_t(\alpha)
                \qquad(t\text{ real}),                             \tag{R5}
$$

where $\nu_t$ is the probability law in (R4). Each term has exactly its prefix probability as coefficient. This proves the contraction bound, even though the number of possible instructions grows with the cutoff. Dominated convergence on each vector gives the strong limit $L(t)=\int J(\alpha)\,d\nu_t(\alpha)$. One can take any sequence eventually containing each finite set. Such sequences check convergence for the directed finite sets as well, since there are countably many labels. Uniform absolute bounds on the restricted symbols and the finite-polynomial Wigner tests give (T6). This proves weak-operator continuity of $L(t)$ first on finite tests and then by uniform boundedness on all vectors.

The finite $L_\Lambda(t)$ are norm continuous because there are only finitely many terms. Their pulse exponentials converge strongly to $U(t)$ by bounded polynomial approximation. For normal $\omega$, the return amplitude is thus a pointwise limit of continuous functions. This proves the forward implication of (R1).

## 4. Decoding return probabilities

For a path $\alpha=(\alpha_1,\alpha_2,\ldots)$ starting with $d$ zeros then a one, define

$$
                t(\alpha)=\frac12\sum_{j\ge1}\alpha_j 2^{-j^2}.
                                                                    \tag{R6}
$$

This map to $[0,1]$ is continuous in the product topology. In $2^{l^2}t(\alpha)$ the earlier bits contribute an integer, the $l$th bit contributes $\alpha_l/2$ and the remaining part is a nonnegative $u_l$. The probability in (R4) of a mismatch with the prescribed $l$th bit is at most $\pi^2 u_l^2$. For $l\le d$, $u_l\le 2^{l^2-(d+1)^2}$ by a geometric tail bound. For $l>d$, $u_l\le 2^{-(2l+1)}$. Consequently

$$
             1-\nu_{t(\alpha)}(\{\alpha\})
                    \le \pi^2\sum_l u_l^2\le C\,2^{-4d}.            \tag{R7}
$$

The first $d$ terms form a sum bounded by a constant times the last of them, read in reverse order. In the second range consecutive bounds on the squares have ratio $1/16$. These estimates are independent of every other instruction.

Since each branch operator is a contraction, (R5)–(R7) give

$$
 \|L(t(\alpha))-J(\alpha)\|\le2C\,2^{-4d},\qquad
 \|U(t(\alpha))-e^{i\pi J(\alpha)/2}\|\le\pi C\,2^{-4d}.            \tag{R8}
$$

The last inequality follows by integrating the derivative of the product of the two unitary evolutions with complementary times. The error is in operator norm. Thus (R8) can be used inside a state even if the state does not preserve any of the strong limits used earlier. In particular there is no step of interchanging the possibly singular $\omega$ and the branch integral.

Fix *any* infinite valid event list of either type. For each subset $S\subset\mathbb N$ put $P_S=\sum_{i\in S}E_i$ strongly. For $d,b$ choose $\alpha(d,b,S)$ with this header and event list, taking the activation bits to be $1_{i\in S}$. This is a continuous function of $S$ in the binary product topology. Equation (R3) for the finite angular grid and (R8) now give

$$
 \boxed{\displaystyle
 \omega(P_S)=1-\lim_{d\to\infty}
       \min_{0\le b<2^d}\left|\omega\!\left(
           U(t(\alpha(d,b,S)))\right)\right|.}                     \tag{R9}
$$

Indeed the chosen $H,K$ for a given $d,S$ are the same across that grid. The function $\omega(J_\theta)$ is real with derivative bounded by one, since the perpendicular combination is a contraction. At least one grid direction makes it at most $\pi/2^d$ in magnitude. The real part $1-\omega(P_S)$ is common to all grid directions and all $d$. Hence the total error is at most $\pi/2^d+\pi C\,2^{-4d}$. Different auxiliary choices as $d$ changes do not affect the identity. The absolute values in (R9) are just square roots of the tested probabilities.

### A countable additivity lemma

If (R1) holds then $S\mapsto\omega(P_S)$ is Borel for each fixed list. It is a bounded nonnegative finitely additive measure on $\mathbb N$. Every such Borel measure on the space of subsets is countably additive.

To prove this last claim, subtract the sum of the point masses in $S$. This is a Borel function by countable summation, and the resulting measure $\zeta$ is nonnegative and unchanged under finite modifications of $S$. A Borel set invariant under finite bit flips is either meagre or comeagre. In fact, if nonmeagre, it is comeagre in some basic open cylinder by the Baire property. Flipping the finitely many prescribed bits covers the whole space by copies of that cylinder. Applying this to rational sublevel sets shows that $\zeta(S)$ equals one constant $z$ on a comeagre set. A property is called comeagre when its complement is a countable union of nowhere dense sets.

For $k=2,3$ partition the indices by a sequence of $k$ colors. Each map from color sequences to the subset of a given color is a continuous open surjection. The preimage of a comeagre set is therefore comeagre. By the Baire theorem there is a coloring for which all $k$ sets have value $z$. Finite additivity gives $\zeta(\mathbb N)=2z=3z$, so $\zeta=0$. This proves

$$
                 \omega(P_S)=\sum_{i\in S}\omega(E_i)
                       \quad\text{for every tested list}.          \tag{R10}
$$

## 5. From finite occupation laws to a density matrix

We detail this step because separate normality on every fixed finite subsystem does not imply a density matrix on the given infinite tensor product.

**Single sites and finite prefixes.** Use the type 1 list of all positive pairs on a single site $j$. Their strong sum is $I-P_{j,0}$. By (R10) the weights of all levels at this site add to one. On each finite list of sites, a union bound on the neglected high levels then gives the same conclusion for the joint number law. The resulting consistent finite probability laws give a probability measure $\mu$ on $\mathbb N_0^{\mathbb N}$ by countable product extension. This intermediate law may initially put mass on strings with infinitely many nonzero entries. On every finite-coordinate event it agrees with $\omega$ on the corresponding projection, by the finite-prefix tail bound.

**Eliminating infinite strings.** Write $\mathcal I$ for the set of strings with infinite support. Suppose $\mu(\mathcal I)=\delta>0$. Starting beyond any previous block, extend a new finite block $B_i$ until

$$
 \mu(\mathcal I\cap\{\text{all entries on }B_i\text{ zero}\})
                         <\delta\,2^{-i-3}.
$$

This is possible by continuity of probability from above. On this finite block choose odd positive levels with probability of seeing any of them less than $\delta 2^{-i-3}$. For the corresponding type 2 event $F_i$, $\mu(\mathcal I\cap F_i)<\delta 2^{-i-2}$. Therefore $\mu(\bigcup_i F_i)<1$. On the Fock space, however, every basis string is eventually vacuum on these disjoint blocks. Thus the strong sum of the first-event projections is the identity. Equation (R10) gives

$$
           1=\sum_i\omega(E_i)=\sum_i\mu(E_i)
                             =\mu\left(\bigcup_i F_i\right)<1 ,
$$

a contradiction. This proves $\mu(\mathcal I)=0$.

**Eliminating loss invisible to the prefix laws.** A singular state could still agree with the vacuum on every fixed prefix. For any $J$, use the type 1 list of all positive pairs on all sites $j>J$, in any enumeration. Their first-event projections sum strongly to $I-V_J$ where $V_J$ requires the tail after $J$ to be vacuum. Equation (R10) gives

$$
        1-\omega(V_J)=\mu\{\exists j>J,\ N_j>0\}\longrightarrow0 .
                                                                    \tag{R11}
$$

The convergence uses the preceding paragraph. Constrain the first $J$ levels above only by finite upper bounds, large enough to lose arbitrarily little weight under the single-site laws. Intersecting with $V_J$ gives finite-rank projections $R$ with $\omega(R)$ arbitrarily close to one. For $\|B\|\le1$ Cauchy–Schwarz for the positive functional gives

$$
                   |\omega(B)-\omega(R B R)|
                           \le2\sqrt{1-\omega(R)} .
$$

Thus $\omega$ is a norm limit of finite matrix functionals. The trace-class predual is norm closed in the dual by isometry and completeness. This proves normality and finishes Theorem 1.

## 6. Consequences for closing a cut

**A single fixed sequence.** Let $Q_n$ be finite projections on a subspace of $\mathcal K$ and let $\rho_n=Q_n W Q_n/\operatorname{Tr}(Q_n W)$ with $mI\le W\le MI$ on that subspace. Suppose $|\operatorname{Tr}(\rho_n U(t))|^2$ has a limit at every fixed $t\in[0,1]$. These scalar functions are Borel by the forward part of the theorem. Their pointwise limit is Borel. If the ranks are unbounded, pass to a subsequence tending to infinite rank. Compactness of the state space in the weak-star topology gives a cluster **subnet** with limiting state $\omega$ on $B(\mathcal K)$. Since

$$
             \|\rho_n\|\le M/(m\,\operatorname{rank} Q_n),
$$

the state kills every finite-rank projection. It cannot be normal. Yet its pulse probabilities are exactly the given Borel limit, contradicting Theorem 1. Thus the ranks are bounded. Strong exhaustion of a cut then implies finite dimension. Neither a common nonzero limiting probability nor a hypothesis on its value is needed.

More generally **any sequence** of density matrices on $\mathcal K$ with pointwise convergence of the probabilities in (R1) is relatively compact in trace norm. Otherwise there are increasing finite occupation lists exhausting the basis and a subsequence with missing probability at least $\delta>0$ on the corresponding projections. A cluster subnet would give a state with that loss on every list, contradicting normality. In particular the shape family can be chosen before knowing the escaping sequence. The simpler [direct separation proof](sequence_trace.md) instead gives quantitative oscillation for one source chosen for the sequence.

**Directed nets and uncut data.** The same rank argument works for a net tending to infinite rank if its limiting return probability is Borel on this curve. This measurability is automatic for pointwise limits of sequences of Borel functions and is not automatic for general nets. For instance, a separately given uncut prediction obtained as a pointwise limit of finite continuous calculations would have the required measurability. With hypotheses just on an operator subalgebra containing the pulses, every state there extends positively with norm one to $B(\mathcal K)$, and the test applies to each such extension. In fact (R8) and the real part in (R3) show that all the $P_S$ tested in (R9) belong to the norm algebra generated by these pulses and the identity. This follows from the norm limits of $I-\operatorname{Re}U(t(\alpha(d,0,S)))$.

**What remains specific to gravity.** The weights of (5.39c) have the required two-sided bounds, and (D.22) has the right marginal used here. The pulse is applied on the ambient space before compressing, as in (C.22). The criterion requires that these measurements of a normalized cut actually be compared across cut size. Equation (4.52) concerns a pair of fixed external vectors. It does not supply this convergence. Moreover, $\mathcal K$ is the incoming space. If the full cut has extra states, a test on a reduced Fock factor need not control the rank in the omitted space. Neither (R1) on a full realization nor normality of its proposed closed state follows simply from purity of the open state in (4.27). The identification of the physical clock and existence of nonzero windows also remain separate. This result is a test of a closing rule, not an unconditional proof of (5.48c).

## 7. Reading every entry of a normal state on the same curve

One may enlarge the tree of Theorem 1 before the construction so that **pointwise convergence of return probabilities on this one curve is equivalent to trace-norm convergence** of density matrices. The following detail is useful because an ordinary return probability gives no phase.

After the angle bits put one additional type bit. A zero continues with the original instructions. A one asks for a single projection $P=|v\rangle\langle v|\otimes I$ on a finite prefix of $k$ modes, where $v$ is a normalized finite Hermite superposition. A countable dense set per prefix suffices, for example by normalizing nonzero finite combinations with rational real and imaginary parts. Index the prefix and vector together by a unary code $1^r0$. At its completion add one row of (V4) with head $P$, and then stop. An infinite unfinished code gives zero. As before choose the same blocks for all the angles at this header size and code.

For this row multiply both generators by $a_k=2^{-k}$. Indeed if one omits $l$ of the $k$ sites, evaluation of the symbol at their zeros gives the operator

$$
           2^l \operatorname{Tr}_{\rm omitted}
                       \!\left[(I\otimes\Pi) |v\rangle\langle v|\right]
                                                                    \tag{R12}
$$

on the retained part, with $\Pi$ the joint parity on those omitted sites. This follows by expanding into matrix units in (C.20a), since the value at zero of $|n\rangle\langle m|$ is $2(-1)^n\delta_{nm}$. It is self-adjoint and has trace norm at most $2^l$, by trace-norm duality. The scaling therefore keeps every restricted head contractive. No idempotence of (R12) is required. The auxiliary exchanges act on disjoint sites, and their first-success sum remains a contraction. On the full space the head is the desired projection before scaling. Strong stabilization follows by first including its entire finite prefix and then the first successful auxiliary block on each finite string. The estimates for (R5)–(R8) are unchanged. The original paths with the additional zero bit still give (R9).

Write $H,K$ for the *unscaled* exchanges on $P$. For $p=\omega(P)$ the amplitude on this branch is

$$
       1-(1-\cos(\pi a_k/2))p+
                i\sin(\pi a_k/2)\,\omega((\cos\theta)H+(\sin\theta)K).
                                                                    \tag{R13}
$$

The real part is nonnegative. The minimum over the $2^d$ directions of the observed square-root probabilities tends to this real part by the same argument as (R9). The coefficient of $p$ is nonzero for each fixed $k$. Hence the curve determines the expectation of every chosen finite projection, even for a non-normal state. It still tests normality by (R1).

For a sequence with pointwise converging probabilities, §6 gives relative compactness. Any two trace-norm subsequential limits have the same probabilities at each shape. They agree on every finite projection just tested, then on all the finite-prefix rank-one cylinders by density. For a finite occupation superposition one can extend the prefix by arbitrarily many additional vacuum requirements. The projections decrease strongly to the full rank-one projection, so normality gives agreement there too. Density and polarization give equality of the two trace-class operators. Relative compactness and uniqueness imply convergence. The reverse implication follows from trace-norm duality, even uniformly over all shapes. This proves the equivalence.

## 8. A directed family with finite additions

There is a useful distinction between a general net and the net of **all finite subspaces ordered by inclusion**. Let a fixed $W$ obey the two-sided bounds of (T10) on a Hilbert space $\mathcal D$. For $Q\le R$ of finite positive rank put $e=\operatorname{rank}(R-Q)$. Then

$$
  \|\rho_R-\rho_Q\|_1\le\frac{3Me}{m\operatorname{rank}Q}.
                                                                    \tag{R14}
$$

Indeed $RWR-QWQ=(R-Q)WR+QW(R-Q)$ has trace norm at most $2Me$, and the two traces differ by $\operatorname{Tr}((R-Q)W)\le Me$. Divide by $\operatorname{Tr}(R W)\ge m\operatorname{rank}Q$ and use the triangle inequality. The probabilities for a common contraction differ by at most twice (R14).

Suppose the return probabilities of a fixed ambient pulse have a limit over all finite subspaces. Along **every** sequence $Q_n$ with ranks tending to infinity they must then have the same limit. Indeed for an accuracy tolerance take a finite head $F$ from the net convergence, and replace $Q_n$ by the projection onto $\operatorname{ran} Q_n+\operatorname{ran} F$. This costs at most $\operatorname{rank} F$ new dimensions, so (R14) finishes the proof. The argument also works for a directed rule that can add each required fixed head to the chosen sequence at cost $o(\operatorname{rank} Q_n)$. It requires a common weight or an equivalent estimate controlling the change of marginals, and pulses independent of the cut.

In particular $\mathcal D$ may be part of a **larger representation** than the incoming one. Suppose every tested pulse has the specified compression to the incoming space. If $\mathcal D$ contains an infinite-dimensional incoming subspace, choose $Q_n$ entirely inside that subspace with ranks tending to infinity. The common compression of $W$ there still satisfies the two-sided bounds. The preceding argument gives pointwise convergence along this sequence for each shape, contradicting §6. This eliminates an infinite incoming contribution under the full directed rule even if the full representation has extra states. It does not impose this rule on v4 and gives no bound on a contribution wholly outside the tested subspace.
