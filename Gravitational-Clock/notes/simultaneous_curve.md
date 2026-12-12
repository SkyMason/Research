# One real parameter for simultaneous mode and state cutoffs

An ordinary finite-mode test can lose exactly the events that detect escape to infinity. For example let the first $n$ oscillators be in level one and put the rest in vacuum. At the matching mode cutoff every complete auxiliary block using the exchanges of (V1) kills this vector. Every incomplete one has zero symbol after omission. Thus the probabilities of the family in [the normality theorem](normal_curve.md), including §7, are all one at every matching cutoff. These states are mutually orthogonal.

Here we give a family fixed **before** the cutoffs and the states. It also works on this example. We present two versions because the distinction between smooth classical symbols and operator-norm continuity at a finite cutoff affects the result.

## 1. The theorem

Use the notation of [the simultaneous construction](simultaneous_tags.md). For any finite set of pairs $S$, omit other positions and momenta at their centered zeros. Let $S_n$ be any sequence eventually containing each finite set. The states $\rho_n$ are trace-one positive densities on those modes, embedded in the full Fock space $K$ by the reference vacuum on omitted modes. No inclusion relations among the $S_n$ are required. Write $S=\infty$ for no omission.

**Theorem.** There is a family of real classical symbols $f(t)$ for $0\le t\le1$ with self-adjoint Weyl contractions $L_S(t)$ such that the following three conditions are equivalent.

1. The embedded densities converge in trace norm.
2. For every fixed $t$ the probabilities $|\operatorname{Tr}\rho_n\exp(i\pi L_{S_n}(t)/2)|^2$ converge.
3. For every fixed $t$ the probabilities with $L_\infty(t)$ converge.

The limiting probabilities in 2 and 3 then agree. For every state $\omega$ on $B(K)$, even without a sequence, its full probability $|\omega(\exp(i\pi L_\infty(t)/2))|^2$ is Borel in $t$ if and only if $\omega$ is normal.

The same assertions hold for each of the following choices.

* **Smooth family.** Each real $t$ gives a bounded smooth symbol with all fixed phase derivatives bounded globally and with finite sums of Schwartz cylinders at every finite restriction. Dependence on $t$ is smooth with all phase derivatives on bounded subsets of each Hilbert chart of [the chart estimates](tagged_chart.md). On the full chart, uniform joint bounds hold through any initially chosen finite phase order $M$, with arbitrary fixed orders in $t$.
* **Entire family.** The parameter dependence extends to entire on complex parameter disks in the just specified bounded-set and low-order global estimates. At a finite cutoff and fixed real $t$ the operator is a **norm limit** of finite sums of Schwartz-cylinder operators. We only need a bounded classical symbol with polynomial growth bounds on each derivative beyond the prescribed order, even at finite cutoff. Quantization there can equivalently use the pairing with Schwartz cross-Wigner functions.

Both families have complete classical flows and $L_S(t)\to L_\infty(t)$ strongly along every mode exhaustion for fixed $t$. For each $S$, including $\infty$, the generators are weak-operator continuous in $t$. No operator-norm continuity in this parameter is asserted. The **physical time** dependence can be a fixed compact smooth scalar profile, multiplying the entire source, of integral $\pi\hbar/2$. In physical time the bounded Hamiltonians give norm-continuous propagators. The normalized probability uses the full propagator before any further compression.

## 2. A countable tree chosen independently of the states

Start with the header $0^d1$ and $d$ angle bits from (R4)–(R9) of [the normality theorem](normal_curve.md), $d\ge1$. Use one more bit to select one of two alternatives. A missing or invalid header emits zero.

* In the first alternative use exactly the tree of that theorem including its §7, after the existing angle bits. There is just one new type bit before the old continuation. All choices of a row for different angles are shared as there. Call these the **exchange branches**.
* In the second alternative ignore the angle and enter the **dilation branches** defined below. The number $d$ and all preceding bits are still part of the word.

Code a dilation branch as follows. Use a bit for the kind of escape in §4 of [the simultaneous construction](simultaneous_tags.md). Read a sequence of instructions indexed by $i=1,2,\ldots$. Each describes a finite event $F_i$, a finite block $D_i$ of radiation oscillators and an integer $b_i\ge1$. Enumerate all such finite triples by natural numbers, for example by the sum of all nonnegative integer entries then lexicographically. Encode index $r\ge0$ by $1^r0$. Each instruction is complete at the terminating zero. Stop at the first invalid instruction. An infinite unfinished code contributes no new term.

For the first kind use disjoint even-length intervals of positive occupation levels on a common site. For the second kind use the two-block events $B_i C_i$ of (ST10) and its preceding paragraph, on pairwise disjoint finite sites between events. The blocks $D_i$ must be pairwise disjoint and disjoint from every event site along the path. Check these conditions against all earlier choices as each instruction arrives. Require

$$
                        |D_i|>4(i+M+2) .                           \tag{SC1}
$$

Here $M\ge1$ can be as large as desired. Replacing $M$ by a larger integer in (ST8) is allowed.

Form $E_i=F_i\prod_{k<i}(I-F_k)$. On completing an even instruction at a word $s$ emit the term

$$
           e_i\operatorname{Im}\prod_{j\in D_i}a_{\lambda_s}(x_j,p'_j),
                       \qquad \lambda_s\in\mathbb N,\quad
                               \lambda_s\ge b_i,                  \tag{SC2}
$$

with $e_i$ the reduced symbol of $E_i$ and $a$ from (ST2). Odd instructions enter all following heads and emit no term. We choose $\lambda_s$ in §3 using only this finite history. **Every integer lower bound is available** for fixed earlier instructions, event and block. The bound is part of the code. The resulting choices at other nodes cannot invalidate a completed instruction.

On a full binary path $\alpha$, for either alternative denote the resulting operator by $J_S(\alpha)$. At an exchange node include the full auxiliary row after restriction. At a dilation node use the operator of (SC2) after restriction. For finite $S$ only finitely many terms survive on any path. In (SC2) one needs at least one retained site in $D_i$, since each omitted site contributes a real factor at zero and the imaginary part is taken. Every partial sum over completed instructions is a self-adjoint contraction, including when $S=\infty$. This follows from the orthogonal support proofs in (V4), (R12) and (ST7). The same reasoning permits multiplying each instruction by any real scalar in $[0,1]$. At $S=\infty$ use the strong sum. For every path the finite restrictions converge strongly along every mode exhaustion as in (R5) and (ST7). For every fixed vector the path dependence is Borel by finite word approximations.

## 3. Bounds on the classical functions

Use weights $w_s(t)$ as specified below, either smooth or entire. Multiply each emitted term by the weight of its instruction. In the exchange rows choose all the auxiliary lengths as in §3 of the normality theorem with the corresponding finite weight and its required derivatives included. Choose disjoint exchange blocks across these rows, sharing a row across different angle choices as there. Dilation sites may overlap exchange blocks on other paths. At any given node its event and its own auxiliary blocks must be disjoint.

Here is the choice in (SC2). Enumerate the even dilation words as $s_n$, $n\ge1$, by length and lexicographically. At each word all the finitely many event and auxiliary labels have already been specified. Denote its even instruction index by $i$, its block length by $h$ and the term before weighting by $g_s$. For every fixed differential order $k$ and each indicated chart norm, writing $\phi$ for the input, (ST2) gives

$$
 \begin{aligned}
  \|D^k g_s(\phi)\|
      &\le C_{s,k} e^{-h\lambda_s/2}(1+\|\phi\|)^k,\\
  \sup_\phi\|D^k g_s(\phi)\|
      &\le C'_{s,k} e^{(-h/2+2k)\lambda_s}.
 \end{aligned}                                                     \tag{SC3}
$$

The constants are finite and independent of the integer $\lambda_s\ge1$. Indeed $\operatorname{sech}(\lambda_s/2)\le2e^{-\lambda_s/2}$, the quadratic coefficients in (ST2) are uniformly bounded and its exponential has modulus at most one. Differentiating any fixed number of times costs a polynomial of at most that degree with bounded coefficients. This proves the first estimate since all coordinate conversions at these fixed labels are bounded. The second uses (ST3). The finite head includes the angular wall extensions in the regular chart. The same estimates hold for restrictions, for derivatives of the Hamiltonian fields before the common angular cutoff with one extra scalar derivative, and for their indicated output norms, with new finite label-dependent constants. One can include the sup norm of the scalar on all real sequences in order zero.

At step $n$ choose $\lambda_s\ge b_i$ sufficiently large that the following weighted bounds are at most $2^{-n}$, or any fixed smaller multiple of it.

1. In the first estimate of (SC3), the constants after division by $(1+\|\phi\|)^k$ through order $k=n+M+2$, including smooth output norms through order $n$ for fields using these scalar derivatives.
2. In the second estimate, the constants through order $i+M+1$ with the same finite output requirements.
3. For smooth weights use the suprema of each corresponding product with weight derivatives of orders $0$ through $n$. For entire weights use the suprema on $|t|\le n$.

These finite requirements are possible by (SC1). Including a fixed common factor $\Theta$ on the regular angular chart is as in [the chart estimates](tagged_chart.md), §§2–5. In particular it changes no value at finite canonical coordinates. All fixed derivatives on bounded phase sets now converge locally uniformly with respect to the parameter. The global bounds in prescribed low phase orders are uniform as well. Cauchy's formula gives the entire assertion for entire weights. Each scalar sum is bounded even on arbitrary real phase sequences. The fields are locally Lipschitz on bounded sets and bounded globally in the basic spaces since $M\ge1$. The smooth output estimates and the common angular cutoff give completeness and preservation of smooth data and angular walls by the same integral argument as in the chart estimates. For smooth weights we will also have at most one nonzero dilation term of each index $i$ at any one real $t$. Thus the second estimate gives **all** global phase derivative bounds at that $t$, since only finitely many active $i$ can fall short of any required fixed order.

## 4. Two ways of realizing the tree

### Smooth weights and exact values

For each nonempty binary word $s$ of length $l$ put

$$
        a_s=\sum_{j=1}^l 2s_j3^{-j},\qquad
        w_s(t)=\chi(3^l(t-a_s)),
                                                                    \tag{SC4}
$$

where $0\le\chi\le1$ is a smooth bump, one on $[-1/10,11/10]$ and zero outside $(-1/4,5/4)$. At each fixed length these supports are disjoint because the intervals have length $3^{-l}$ and gaps at least that long before enlargement. Each child's support lies in its parent's region of value one since $1/12<1/10$. The nonzero weights for any $t$ therefore form a chain. At a Cantor parameter

$$
                         t(\alpha)=\sum_{j\ge1}2\alpha_j3^{-j}
                                                                    \tag{SC5}
$$

the weights are exactly one for prefixes of $\alpha$ and zero elsewhere. At any other parameter there are only finitely many nonzero weights, since an infinite chain identifies the limit point of the nested intervals. For those finitely many the chain lies along a single path, possibly with a fractional last weight. The path argument of §2 now gives contractions, strong convergence of finite restrictions and exact $L_S(t(\alpha))=J_S(\alpha)$ simultaneously for every $S$. At each finite $S$ and real $t$ we have a finite sum of Schwartz cylinders.

### Entire weights and controlled errors

Use (R4) for every word including the extra type bit. At fixed real $t$ let $\nu_t$ be the corresponding product probability. For each $S$ set

$$
                       L_S(t)=\int J_S(\alpha)\,d\nu_t(\alpha)
                                                                    \tag{SC6}
$$

on vectors. Indeed instruction sums through any fixed depth are uniformly contractive, even after restriction, and their integrals simply use the prefix probabilities. Dominated convergence first in depth and then under mode exhaustion proves the claims of contractivity and strong convergence. At **finite** $S$ the depth approximants converge on each path in norm, since only finitely many terms are retained on that path. The tails in norm are bounded by two and measurable by the finite approximations. Thus the averages at each fixed $t$ converge in operator norm by dominated convergence. This last assertion has no uniformity in $t$. It places the finite operator in the unital norm algebra generated by finite Schwartz cylinders.

Along (R6) use $t(\alpha)=\frac12\sum_{j\ge1}\alpha_j2^{-j^2}$. Equation (R7) is uniform in the instructions after the header. Hence, including at every finite $S$,

$$
 \| L_S(t(\alpha))-J_S(\alpha)\|\le 2C\,2^{-4d},\qquad
 \|e^{i\pi L_S(t(\alpha))/2}-e^{i\pi J_S(\alpha)/2}\|
                                             \le\pi C\,2^{-4d}.    \tag{SC7}
$$

### Identifying the Weyl operators

For both families, (SC3) and the exchange estimates give absolute uniform convergence of the symbols on all real sequences for real parameters. At a finite mode cutoff the pairings against Schwartz cross-Wigner functions pass through those sums. In the entire case one can first group by depth, since the fixed coefficients are prefix probabilities, and use the norm convergence just proved. This identifies (SC6) with the Weyl operator of the restricted symbol. Conversely, the integrable polynomial tests in (T6) from [the sequence test](sequence_trace.md) give the full generator by strong convergence and dominated convergence. These pairings are continuous in $t$ both at finite cutoffs and in the limit, by the uniform symbol estimates. For finite occupation tests they are even smooth or entire in the corresponding version. The uniform real contraction bound and density give weak-operator continuity on all vectors. The map $t\mapsto e^{i\pi L_S(t)/2}$ is strongly Borel on vectors, by expanding products using a countable orthonormal basis and taking norm-convergent exponential series at each $t$. Thus probabilities are Borel for normal states.

## 5. Proof of separation

For the full operator the exchange branches alone give the Borel criterion (R1) and uniqueness for normal states by (R9)–(R13). In fact (SC5) or (R6) is continuous in all instruction bits and the error in (SC7) tends to zero as $d\to\infty$. The original argument applies unchanged, using zero error in the smooth case.

For simultaneous cutoffs suppose the embedded sequence is not relatively compact in trace norm. Section 4 of [the simultaneous construction](simultaneous_tags.md) supplies a subsequence, events, and auxiliary blocks satisfying (ST9) and (SC1) with some $\beta>0$, $e=\beta/1000$. The blocks are chosen **before** their respective subsequence indices, but their dilation strengths are chosen **after** those indices. At each even step the choice for (ST11) is valid for all sufficiently large real strengths, by (ST6) for that one fixed compressed state. Choose $b_i$ above this threshold. This produces a valid infinite path after any prescribed header, even though the actual $\lambda_s$ were chosen by the tree in advance. The argument needs no uniform weak limit in the states.

For the resulting path operators, (ST12)–(ST13) bound the defects from probability one by $5e$ on odd selected indices and from below by $\beta/2-3e$ on even ones, for **both** cutoff prescriptions. In the smooth case (SC5) gives those same defects. In the entire case choose $d$ so large that $2\pi C\,2^{-4d}<\beta/10$ and use (SC7), since the squared moduli of two amplitudes of modulus at most one differ by at most twice the modulus of their difference. The gap persists in both cases. We have found one fixed parameter where both sequences fail convergence.

Finally, for a subsequence converging in trace norm to $\rho$, the finite probabilities at each fixed $t$ converge to the full probability of $\rho$. This follows by the contraction bound and strong convergence of the exponentials tested against the fixed trace-class $\rho$. If 2 or 3 holds, relative compactness has been proved and the exchange branches force all subsequential limits to agree. Thus 1 holds. The same fixed-state argument proves that 1 implies 2 and 3. This finishes the proof.

The difference between the two versions concerns only the regularity of the family and its finite restrictions. In both cases the statement requires **every** fixed parameter. The proof gives no common set of typical parameters with this property. Nor does a state on a reduced Fock factor control multiplicity that was traced out. As in [the normality theorem](normal_curve.md), a physical application to (5.48c) requires a representation of the tested pulses and convergence of normalized closed probabilities in that representation.
