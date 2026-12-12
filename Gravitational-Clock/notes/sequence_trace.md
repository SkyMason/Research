# One bounded source detects escape from an entire Fock space

Consider the normalized sums from finite cuts in [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (5.39) and (D.22). A sequence of increasing ranks can give convergent probabilities on **each fixed finite list of modes**, even when no probability remains on any finite-dimensional subspace. On the incoming space a larger class of bounded Weyl sources separates these two statements. The class uses one scalar time profile for the whole source. Each of its finite restrictions is a finite sum of the Schwartz cylinders of (C.19). One need only test a return probability at a single strength.

The theorem is about **sequences**, with no assumptions on their order of exhaustion. It is independent of the reconstruction of the clock. Applying it to the gravitational trace requires both a representation of the tests on the relevant cut and a matching rule there. Section 6 explains the extent of this requirement.

## 1. Statement

Use the Gaussian Fock space $K$ with countably many canonical pairs of (4.9)–(4.12), including the corner modes when desired. Each factor has the specified unit Gaussian as its vacuum. Use centered data and write

$$
 x_j=\frac{q_j}{\sqrt2\,\Delta q_j},\qquad
 p'_j=\frac{\sqrt2\,\Delta q_j}{\hbar}p_j,\qquad
 [\hat x_j,\hat p'_j]=i .
$$

A finite occupation string has only finitely many nonzero entries. The corresponding number vectors form an orthonormal basis. Use an enumeration containing arbitrarily late radiation modes of one fixed radial index and polarization. They all have the same Gaussian width as in §4.4.

**Theorem 1.** Let $\rho_n$ be positive trace-class operators of trace one on $K$. Suppose they do not form a relatively compact set in trace norm. There exists a single real bounded classical function $f$ as in §2 with all the following properties.

1. Setting all but any finite set of coordinates to zero gives a finite sum of real Schwartz cylinders. Its Weyl operator is a self-adjoint contraction. These operators converge strongly, independently of the exhausting finite sets, to a self-adjoint $H$ with $H^3=H$. The same operator is uniquely determined by Weyl pairing against all finite occupation tests in the vacuum Gaussian law.
2. The function can be taken smooth and bounded with all fixed derivatives bounded on the standardized square-summable classical data. In the mode charts its derivatives through any prescribed finite order can be made arbitrarily small. See [the classical extension argument](tagged_chart.md) for the domain, time flow and angular walls.
3. At the **fixed** strength $\pi/2$ the return probabilities

$$
                 p_n(f)=\left|\operatorname{Tr}
                       \left(\rho_n e^{i\pi H/2}\right)\right|^2
                                                               \tag{T1}
$$

do not converge.

Thus convergence of (T1) for this class forces trace-norm relative compactness. If in addition the corresponding probabilities for the finite rank-one cylinders (C.20a) converge, the $\rho_n$ themselves converge in trace norm. No assumption of positivity or normality of a proposed limiting functional is needed.

The classical function depends on the sequence. Once chosen it is fixed at every cut, including its strengths, coefficients and mode labels. To apply (C.7) use $f_t=\hbar(\pi/2)j(t)f$ with real $j\in C_c^\infty$ of integral one. The displayed limiting generator is bounded and the entire time dependence is scalar.

## 2. A family of sources and their finite restrictions

For a single oscillator let $P_l$ project onto its $l$th real Hermite function. The Weyl symbol of $P_l$ is Schwartz with value $2(-1)^l$ at zero. Indeed in (C.20a) set both phase coordinates to zero, use parity of the Hermite function and rescale the relative coordinate by two. In particular each of

$$
        \sum_{l=a+1}^{a+2m}P_l,\qquad P_0+P_{2m+1}
             \quad(a\ge0,\ m\ge1)                                  \tag{T2}
$$

has symbol zero at the origin. Omitting the mode by setting both coordinates to zero replaces that projection by zero. Complements, products on different sites and their Boolean combinations admit a convenient restriction rule. On omitted sites replace the elementary projection by zero before taking these combinations. We will only multiply projections from independent sites, with one exception where products of distinct same-site projections are already identically zero.

Use events $F_i$ in the occupation basis. An event also denotes its diagonal projection. It depends on finitely many modes, and all of the following requirements are imposed.

* Either the events use pairwise disjoint finite mode sets, with each $F_i$ a Boolean combination of one (T2) projection per site, or the events are disjoint intervals of the first kind in (T2) on the same single mode.
* Each event vanishes on the vacuum of its mode set, including after any omissions under the preceding rule. The event modes are disjoint from all the auxiliary blocks below.

Use finite disjoint blocks $D_i$ of fresh radiation labels, of sizes $d_i\ge1$. Let $0_i,3_i$ be the tensor products on this block with respectively zero and three quanta in **each** oscillator. Put

$$
 \begin{split}
 X_i &= |3_i\rangle\langle 0_i|+|0_i\rangle\langle 3_i|,\qquad
 X_i^2=|0_i\rangle\langle0_i|+|3_i\rangle\langle3_i|,\\
 E_i &= F_i\prod_{k<i}(I-F_k),\qquad
 H=\sum_{i\ {\rm even}} E_i X_i .
 \end{split}                                                        \tag{T3}
$$

Here and below all indices $i$ start at one. The $E_i$ select the **first** true event. They are orthogonal and commute with all $X_j$. Thus $H$ is a self-adjoint contraction, $H^2=\sum_{i\ {\rm even}} E_i X_i^2$ is a projection and $H^3=H$. The series converges strongly by orthogonality. On each finite occupation vector only finitely many terms act.

**The symbol.** In one oscillator the two off-diagonal rank-one operators in the exchange of $0$ and $3$ have conjugate Weyl symbols. Up to conjugation they are

$$
 b(x,p')=2 e^{-x^2-(p')^2}
              \frac{[\sqrt2(x+ip')]^3}{\sqrt{3!}},
       \qquad \|b\|_\infty=c=\sqrt{18/e^3}<1 .                     \tag{T4}
$$

For example insert the Hermite generating function $\exp(2(x-y/2)t-t^2)$ in the Gaussian relative-coordinate integral of (C.20a). Integration gives $2e^{-x^2-(p')^2}\exp(2(x+ip')t)$. Extract the cubic coefficient with its normalization. The maximum occurs at $x^2+(p')^2=3/2$.

Take the real classical function

$$
           f=\sum_{i\ {\rm even}} e_i\,
                        2\operatorname{Re}\prod_{j\in D_i} b(x_j,p'_j),
                                                                    \tag{T5}
$$

where $e_i$ is the finite Weyl symbol of $E_i$. In the repeated single-site case $E_i=F_i$ and we just use its symbol. Otherwise use ordinary multiplication for products across disjoint modes. Each $e_i$ is a finite linear combination of tensor products of identities and real Schwartz functions. It has bounded derivatives of every order, with constants allowed to depend on $i$.

After the first $i$ events are chosen we may take $d_i$ as large as needed. The auxiliary factor in (T5) has derivatives of order $l$ bounded in multilinear norm by $C_l(2d_i)^{l/2}c^{d_i-l}$ in the standardized coordinates. Each derivative tensor entry differentiates at most $l$ factors, and there are at most $(2d_i)^l$ entries. Thus, for any $M\ge0$ and $\gamma>0$, the $i$th summand and its first $i+M$ derivatives can all be made smaller than $\gamma 2^{-i}$. This gives a bounded smooth sum and arbitrarily small prescribed low derivatives. The sum also converges absolutely and uniformly on **all** phase sequences as a function of their individual real coordinates. In particular the product Gaussian integrals exist. The [chart argument](tagged_chart.md) permits imposing additional smoothness estimates at the same time.

**Restriction to arbitrary finite sets.** Omitting even one label of $D_i$ kills the associated summand by (T4). Only finitely many blocks can remain. On each retained term the event projections have the stated restriction rule. The modified $E_i$ are still orthogonal, since all earlier events are included in the product in (T3) even if their auxiliary blocks were omitted. The same-site case is immediate. Thus ordinary finite-dimensional Weyl quantization of the restricted symbol gives the analogous finite operator sum, again a self-adjoint contraction with cube itself.

For a finite occupation vector, all events disjoint from its occupied modes vanish even if some sites have been omitted. This uses the vacuum condition above. In the disjoint-interval case at most one interval can act, and omission of the tested site kills every term. Once the relevant events, their predecessors and the relevant auxiliary blocks are present, the action is therefore exact. Density and the common bound give strong convergence as the finite sets exhaust all modes. No relation between the rates of the radial and angular truncations is needed.

**Uniqueness under Gaussian Weyl pairing.** For two finite occupation tests $u,v$, the cross-Wigner density divided by the vacuum density is a complex polynomial $P_{u,v}$ in their finitely many labels. Use the convention in which integration against a finite symbol gives $\langle u,Q(f)v\rangle$. Take the independent product of the laws $\pi^{-1}e^{-x^2-(p')^2}dx\,dp'$ and denote it by $\mu$. For each finite subset containing these test labels the ordinary pairing holds. The restricted symbols converge pointwise to (T5) and are uniformly bounded by the sum of the term bounds. Thus

$$
               \langle u,Hv\rangle=\int f P_{u,v}\,d\mu .           \tag{T6}
$$

This determines a bounded generator uniquely by density. It is also independent of the particular expansion of the same bounded function in this family. The normalized cut probabilities (T1) use the exponential of that generator, not Weyl quantization of a classical exponential.

## 3. Separation by a single probability

In each $\rho_n$ let $\mathbb P_n$ denote the diagonal occupation law. It is a probability on finite strings, allowing infinitely many possible strings. Relative compactness of the $\rho_n$ in trace norm is equivalent to uniform tightness of these laws on that countable discrete set. Indeed the projections $P$ onto increasing finite lists of strings exhaust the identity strongly. Their missing probabilities tend to zero uniformly on trace-norm compact sets by a finite net. Conversely, if $\delta=\operatorname{Tr}\rho(I-P)$, then

$$
                 \|\rho-P\rho P\|_1\le2\sqrt\delta
$$

by factoring each of the two error terms through $\sqrt\rho$ and applying Hilbert–Schmidt Cauchy–Schwarz. The finite compressions are totally bounded.

The following criterion will give the required events. Here $D_i$ may be chosen after choosing the subsequence index $n_i$ and its event, and before choosing the next index. Set $0<\beta\le1$ and $e=\beta/1000$. Suppose for increasing $n_i$,

$$
 \begin{aligned}
 {\mathbb P}_{n_i}(F_i)&\ge\beta-3e,\qquad
 {\mathbb P}_{n_i}\big(\textstyle\bigcup_{k<i}F_k\big)\le e,\\
 {\mathbb P}_{n_i}\big(\textstyle\bigcup_{k>i}F_k\big)&\le e,\qquad
 {\mathbb P}_{n_i}(D_i\text{ not vacuum})\le e .
 \end{aligned}                                                      \tag{T7}
$$

No independence of any of these events is needed.

By (T3) the pulse is $I-H^2+iH$. For $\rho=\rho_{n_i}$ write $h=\operatorname{Tr}\rho H^2$ and $z=\operatorname{Tr}\rho H$. Both are real. If $i$ is odd then $h\le 2e$, whence $p_{n_i}\ge1-4e$. If $i$ is even, the event $E_i$ and the block vacuum occur together with probability at least $\beta-5e$, so $h\ge\beta-5e$. The $i$th exchange has expectation bounded in magnitude by $2\sqrt e$ by Cauchy–Schwarz between its two orthogonal blocks. All the other terms together have expectation bounded in magnitude by $2e$ by their support. Therefore

$$
 \begin{aligned}
           p_{n_i}&=(1-h)^2+z^2\\
                   &\le 1-\beta+5e+(2\sqrt e+2e)^2
                       \le 1-\beta+21e\qquad(i\ {\rm even}).
 \end{aligned}                                                      \tag{T8}
$$

The two bounds are separated by at least $0.975\beta$. This estimate handles coherent superpositions as well as mixtures. A test of diagonal occupation laws alone would not justify ignoring $z$.

## 4. Selecting the events

Write $N_j$ for the number at site $j$. There are two cases.

### 4.1. Loss within one oscillator

If the marginal laws at some site $j$ are not uniformly tight, pass to a sequence for which the probability of $N_j$ exceeding a threshold tending to infinity stays at least $\beta>0$. Pass again so the individual point probabilities converge. They give a subprobability measure on the nonnegative integers. Choose an even $a_0$ so its mass above $a_0$ is less than $e/2$.

Having fixed $a_{i-1}$, take $n_i$ late enough that the probability beyond $a_{i-1}$ is at least $\beta$ and the probability in $(a_0,a_{i-1}]$ at most $e$. Choose a finite even $a_i>a_{i-1}$ so the probability beyond $a_i$ in that state is at most $e$. Use $F_i=\{a_{i-1}<N_j\le a_i\}$. The auxiliary block can be placed arbitrarily far beyond previously used labels, with probability of any excitation there at most $e$ in this state, since it is supported on finite strings. These choices give (T7).

### 4.2. Loss despite tightness in each oscillator

Suppose every single-site marginal is uniformly tight. Then for every fixed $J$ the occupancies on the first $J$ sites are uniformly tight by the union bound. Write

$$
       A_{b,c}=\{\text{some }N_j>0,\ b<j\le c\},\qquad
       A_b=A_{b,\infty}.
$$

Lack of uniform tightness on finite strings now implies that along a subsequence the probability of $A_{b_n}$ is at least some $\beta>0$ with $b_n\to\infty$. Otherwise a common tail cutoff and finitely many one-mode bounds would give the missing finite list. No fixed state has a positive limiting tail probability. Thus the indices can be taken strictly increasing.

Pass to a further subsequence along which every finite occupation event used below has a probability limit $\mathbb P_*$, by diagonal extraction. More explicitly, convergence of individual finite-prefix probabilities together with finite-prefix tightness gives convergence on every subset of that prefix. Only these finite-prefix laws are needed. Put

$$
   r_a=\lim_{c\to\infty}\mathbb P_*(A_{a,c}),\qquad
   r_\infty=\lim_{a\to\infty}r_a .
$$

Both limits exist by monotonicity. They allow a nonzero probability of infinitely many excitations in the limiting laws. In particular no normal infinite-mode limit has been assumed.

Construct disjoint successive blocks for each event and its auxiliary test. Write $\eta_i=e\,2^{-i-2}$. Take $a$ beyond every previously used label with $r_a-r_\infty<\eta_i$. Take $n_i$ sufficiently late that

$$
      \mathbb P_{n_i}(A_a)\ge\beta,\qquad
      \mathbb P_{n_i}\left(\textstyle\bigcup_{k<i}F_k\right)\le e .
$$

The second choice will be valid because the limiting probabilities of earlier events are bounded by $3\eta_k$ each. For this fixed state choose $b>a$ with $\mathbb P_{n_i}(A_b)\le e$. On the block $(a,b]$ test whether **some** site has occupation in $\{1,\ldots,2m\}$ with $m$ large enough to miss at most $e$ of the probability of $A_{a,b}$ in this state. Call this event $B_i$.

Now choose $c>b$ large enough that

$$
 \begin{split}
 \mathbb P_*(A_{a,b}\cap A_{b,c}^{\,c})
   &=\mathbb P_*(A_{a,c})-\mathbb P_*(A_{b,c})\\
   &<2\eta_i .
 \end{split}                                                        \tag{T9}
$$

Indeed the difference tends to $r_a-r_b\le r_a-r_\infty$. Here the superscript $c$ denotes event complement. On the block $(b,c]$ test whether **every** occupation is either zero or one specified large odd number $2m'+1$. Call this event $C_i$. Choose $m'$ so the probability under $\mathbb P_*$ of that odd occupation anywhere in this finite block is less than $\eta_i$.

Set $F_i=B_i\cap C_i$. Its indicator uses (T2), complements and products. On the vacuum, including after any omission of labels, $B_i$ is false. We have

$$
       \mathbb P_*(F_i)\le3\eta_i,\qquad
       \mathbb P_{n_i}(F_i)\ge\beta-3e .
$$

For the second bound use the high probability of $A_a$, the tail bound at $b$, the finite upper cutoff in $B_i$ and the fact that $C_i$ contains the vacuum event on its block. Place the auxiliary block $D_i$ beyond $c$ and choose it as large as necessary for (T5). All future $F_k$ imply $A_b$, as does a nonvacuum $D_i$. This proves (T7) by induction. The extra vacancy test $C_i$ matters for strings such as $|1\rangle^{\otimes n}\otimes |0\rangle^{\otimes\infty}$, where the first excited label stays fixed. Equations (T7)–(T8) finish the separation proof.

## 5. Uniqueness from additional finite pulses

Suppose (T1) converges for all of (T5). By the previous sections there is trace-norm relative compactness. Let $\rho,\sigma$ be two possible subsequential limits. Assume the single-strength probabilities also converge for all projections onto a finite Hermite superposition on the first $m$ sites, tensored with identity elsewhere. These are real Schwartz symbols by (C.20). At strength $\pi/2$ the return probability for such a projection $P$ is $1-2p(1-p)$ with $p=\operatorname{Tr}\rho P$. The analogous expression for $\sigma$ is the same. For a fixed finite occupation superposition $u$, extending the tested head by more vacuum factors gives a decreasing sequence of these projections with strong limit $|u\rangle\langle u|$. Both limiting densities are trace class, so the same quadratic identities hold for every such rank-one projection and then every unit vector by norm density.

For a unit vector $u$ choose orthonormal $v_j\perp u$. Test $\sqrt t\,u+\sqrt{1-t}\,v_j$ at fixed $0<t<1/2$. Compactness of both densities lets $j\to\infty$, giving equality of the quadratic expression at $t\langle u,\rho u\rangle$ and $t\langle u,\sigma u\rangle$. These arguments are below $1/2$, so they agree. Polarization proves $\rho=\sigma$, hence convergence. A countable norm-dense choice of finite head tests suffices.

## 6. Implication for normalized cuts

Let $Q_n$ be nonzero finite-dimensional cut projections in an isometric copy of a subspace of $K$. Suppose the right marginal of the normalized preparation is

$$
 \rho_n=\frac{Q_n W Q_n}{\operatorname{Tr}(Q_n W)},\qquad
           mI\le W\le MI,\quad m>0                                  \tag{T10}
$$

on that cut space before imposing $Q_n$. Varying weights with the same bounds work as well. This is the marginal of the normalized vector obtained by summing $C_b u\otimes\bar u$ over an orthonormal basis of $Q_n$ in (D.22), identifying the conjugate leg with the original leg for probabilities, and using $W=C_b^\dagger C_b$ there. The lower bound follows on the accepted space from (5.30d), (5.32), (5.34) at fixed parameters. The probes act on the ambient space. One compresses the pulse **after exponentiating**, in accord with (C.22).

If the ranks are unbounded, a subsequence tending to infinite rank gives

$$
             \|\rho_n\|\le M/(m\operatorname{rank}Q_n)\to0 .
$$

It cannot have a trace-norm convergent subsequence of trace one. In fact $\operatorname{Tr}(\rho_n P)\to0$ for every finite-rank $P$. By Theorem 1 some single source (T5) has no limiting return probability. Consequently, requiring convergence for all these tests along **one fixed sequence** forces bounded ranks. If that sequence exhausts a space strongly, the space has finite dimension. For example, arbitrarily many orthonormal vectors in the limit range would give arbitrarily large ranks by summing their diagonal expectations.

This proves a conditional finiteness criterion with neither absolute convergence of unnormalized sums nor invariance of normalized limits under reordering. It applies on the full cut if its marginals and source tests have the stated Fock realization. It also applies to an incoming cut tested separately. Tightness of a reduced density on just one tensor factor cannot bound the dimension of an unrestricted multiplicity space.

**What v4 supplies.** The finite cylinders, incoming Gaussian, and norm-continuous bounded Hamiltonian evolution on $K_A$ give the finite tests and a precise way to represent (T5) there. The sources have a fixed smooth classical definition, a unique Gaussian pairing (T6), and a strong limit under arbitrary finite restrictions at the centered origin. Formula (C.7) applies to the resulting bounded generators. Whether this class is included in the deformations whose **closed** measurements must agree in the physical theory is a separate matter. Equations (4.52)–(4.54) concern fixed externally prepared vectors. They do not establish convergence of (T1) in the growing closed preparations (D.22). Equation (4.27) embeds $K_A$ in $H_\omega$ and does not identify the full space with this Fock space. For certain nets with no cofinal sequence see [the finite-addition argument](normal_curve.md). Thus the criterion alone does not decide (5.48c).
