# One bounded source at the same cutoff as the varying state

The [fixed-operator detector](sequence_trace.md) uses ordinary states on a common Fock space. A distinct question arises when **the source itself is restricted at the same finite mode cutoff as each state**. Strong convergence on fixed inputs alone would not settle it. Here one bounded smooth symbol still detects escape. Its finite restrictions and its full Gaussian Weyl operator work on the very same bad subsequence. The proof uses a small classical symbol producing a large quantum effect even if all selected auxiliary oscillators are occupied.

This is a result for the indicated canonical prescriptions of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). The existence of these probes as smooth Hamiltonians is separate from a requirement that their closed or mixed probabilities match on physical preparations.

## 1. Statement

Use the centered Gaussian Fock space $K$, Hermite occupation basis, standardized coordinates and vacuum of [sequence_trace.md](sequence_trace.md), §1. Let $S_n$ be finite sets of mode labels exhausting the countable list, in the sense that every finite subset is eventually included. They need not be nested. Use both members of each retained pair. Let $\rho_n$ be trace-one positive densities on the corresponding finite-mode Hilbert spaces, embedded in $K$ by putting all omitted modes in their reference vacuum. Tracing out any additional spectator multiplicity first is allowed. An infinite supply of radiation oscillators is available for the auxiliary blocks, as in [tagged_chart.md](tagged_chart.md).

**Theorem.** If the embedded $\rho_n$ are not relatively compact in trace norm, there is a single real symbol $f$ with the following properties.

* It is bounded, smooth with all fixed derivatives bounded in the indicated Hilbert charts, and admits the angular extension and complete flow of [tagged_chart.md](tagged_chart.md). The suprema through any initially specified finite order can be made arbitrarily small. The symbol has an absolutely uniformly convergent expression even on arbitrary sequences of real phase values.
* For every finite set $S$, setting all omitted coordinates to their centered zeros produces a finite sum of Schwartz cylinders. Its ordinary Weyl operator $H_S$ is a self-adjoint contraction with identity on the omitted factors. The $H_S$ converge strongly under arbitrary finite exhaustion to a self-adjoint contraction $H$ fixed by the Gaussian pairing (T6) of [sequence_trace.md](sequence_trace.md).
* At strength $\pi/2$ neither sequence

$$
   \left|\operatorname{Tr}\rho_n e^{i\pi H_{S_n}/2}\right|^2,\qquad
   \left|\operatorname{Tr}\rho_n e^{i\pi H/2}\right|^2
                    \tag{ST1}
$$

converges. We use the exponential of the Weyl operator in each case. The same choices of subsequence and parity separate both probabilities.

Thus convergence for every fixed probe of this class at simultaneous cutoffs forces trace-norm relative compactness of the vacuum-extended densities. With the additional finite Hermite superposition probabilities of §5 of the fixed-operator note it forces trace-norm convergence, since each fixed finite projection pulse then eventually has no omitted coordinates. There is no assertion of tightness in a multiplicity space that was traced out, or of any earlier state on modes discarded before taking the probes.

## 2. A smoothed unitary dilation

Work first in normalized one-mode Schrödinger variables $(x,p)$ with $[x,p]=i$. For $\lambda\ge1$ define

$$
   (D_\lambda\psi)(x)=e^{\lambda/2}\psi(e^\lambda x),\qquad
   (W(u,v)\psi)(x)=e^{iv(x-u/2)}\psi(x-u).
$$

The Weyl symbol of $D_\lambda$ is $c e^{i\kappa xp}$ with

$$
                  c=\operatorname{sech}(\lambda/2),\qquad
                  \kappa=2\tanh(\lambda/2).
$$

Indeed insert the kernel $e^{\lambda/2}\delta(y-e^\lambda x)$ into the Weyl inversion formula in (C.20a). Its relative coordinate is forced to $-2\tanh(\lambda/2)x$ at midpoint $x$, with the indicated Jacobian factor. Conjugation by $W(u,v)$ translates the symbol to $(x-u,p-v)$.

Take $\sigma=e^{-2\lambda}$ and let $A_\lambda$ be the average of $W(u,v)D_\lambda W(u,v)^*$ for independent $N(0,\sigma^2)$ variables $u,v$. The average on each vector exists by strong continuity of the ordinary displacements. It is a contraction. The symbol, by the two Gaussian integrals, is

$$
 a_\lambda(x,p)=
    \frac{c}{\sqrt{1+\kappa^2\sigma^4}}
       \exp\left(\frac{i\kappa xp-\kappa^2\sigma^2(x^2+p^2)/2}
                        {1+\kappa^2\sigma^4}\right).
                        \tag{ST2}
$$

For instance integrate first in $v$ to obtain $e^{i\kappa(x-u)p-\kappa^2\sigma^2(x-u)^2/2}$ before the last Gaussian average and the factor $c$. The Weyl identity for the average follows also by pairing with Schwartz test vectors, since the initial symbols are bounded and their cross-Wigner tests integrable. Formula (ST2) is Schwartz for each finite $\lambda$. At the origin it is real and at most one. For every fixed nonnegative integer $k$,

$$
            \|D^k a_\lambda\|_\infty
                     \le C_k \exp(-\lambda/2+2k\lambda).
                     \tag{ST3}
$$

Indeed the coefficient of the Gaussian decay is at least a positive constant times $\sigma^2$ for $\lambda\ge1$, and each derivative costs at most one position or momentum power with uniformly bounded coefficient. Maximizing the polynomial times the Gaussian costs at most $C_k\sigma^{-k}$.

At the same time

$$
        (A_\lambda-D_\lambda)\psi\to0,\qquad
        (A_\lambda^*-D_\lambda^*)\psi\to0
                    \quad\text{for each fixed }\psi .
                    \tag{ST4}
$$

To see this write $(u,v)=\sigma(\xi,\eta)$ using a fixed standard Gaussian law. Subtract $D_\lambda\psi$ from the conjugated action. Its error is bounded by

$$
       \|(W(u,v)^*-I)\psi\|+
              \|(D_\lambda^*W(u,v)D_\lambda-I)\psi\|.
$$

The conjugated displacement is $W(e^\lambda u,e^{-\lambda}v)$ and both arguments tend to zero for each fixed $\xi,\eta$. Use dominated convergence. For the adjoint the two scale factors interchange.

For a fixed block of $d\ge1$ modes put

$$
       X_{\lambda,d}=\frac{A_\lambda^{\otimes d}-
                            (A_\lambda^*)^{\otimes d}}{2i}.
                            \tag{ST5}
$$

This is a self-adjoint contraction whose symbol is the imaginary part of the product of the $a_\lambda$. If all sites are omitted it gives **zero**. If some are omitted, the restriction gives the same construction on the retained sites multiplied by a real scalar of modulus at most one, by (ST2). For each fixed $d$ as $\lambda\to\infty$,

$$
            X_{\lambda,d}\ \longrightarrow\ 0,\qquad
            X_{\lambda,d}^2\ \longrightarrow\ \tfrac12 I
                       \quad\text{weakly}.
                       \tag{ST6}
$$

Indeed (ST4) holds on each fixed finite tensor power by telescoping on simple tensors and density. The true tensor dilations $V_\lambda=D_\lambda^{\otimes d}$ and their squares go weakly to zero. This holds first between functions supported in bounded annuli away from the origin, by disjointness under dilation, then by density. The imaginary part of $V_\lambda$ has square $\tfrac12 I-(V_{2\lambda}+V_{-2\lambda})/4$. On a fixed vector, changing its imaginary part to (ST5) changes the squared norm of the output by $o(1)$ by (ST4). This proves the second weak limit by polarization, without applying (ST4) to moving vectors. Both weak limits can be tested against any fixed trace-class density by uniform boundedness. They hold with spectator identity by partial trace.

## 3. Symbols and ordinary restrictions

Use finite diagonal events $F_i$ of the two types in [sequence_trace.md](sequence_trace.md), §2. They use disjoint finite sites or disjoint balanced occupation intervals on one site. An elementary selector is a sum of an even number of consecutive Hermite level projections with lowest level at least one. Its symbol vanishes at the omitted zero since an individual level has symbol value $2(-1)^l$ there. Complements and Boolean combinations on independent sites implement the same operations after omission, with the elementary selector replaced by zero. Require each event to be false on vacuum, including after any omissions. This holds in the construction below. Set

$$
       E_i=F_i\prod_{k<i}(I-F_k).
$$

On the repeated site use $E_i=F_i$ directly. Choose disjoint auxiliary blocks $D_i$ disjoint from every event site. Write $d_i=|D_i|$, $X_i=X_{\lambda_i,d_i}$ on this block, $e_i$ the finite Weyl symbol of $E_i$, and put

$$
  f=\sum_{i\ {\rm even}} e_i\,
           \operatorname{Im}\prod_{j\in D_i} a_{\lambda_i}(x_j,p'_j),
           \qquad
  H=\sum_{i\ {\rm even}} E_i X_i .
                    \tag{ST7}
$$

The summands act on orthogonal event spaces, since the $E_i$ are orthogonal and commute with all tags. Thus the operator sum converges strongly and is a self-adjoint contraction. For every finite restriction the modified events retain orthogonality and the same commutations. Only terms with at least one retained auxiliary site can contribute, by (ST5), so there are only finitely many terms. Their operators are contractions on the respective orthogonal spaces. The finite sums are genuinely finite Schwartz cylinders, allowing the identity on untouched modes.

Given a desired initial derivative order $M\ge0$, take

$$
                       d_i>4(i+M+1).
                       \tag{ST8}
$$

Crucially, the block and its size can be fixed **before selecting the state index**. After choosing all the finite sites of $E_i$ and the state index, increase $\lambda_i$ as much as necessary. For each fixed $k$ the product in (ST7) has a bound for derivatives through order $k$ of the form

$$
                 C_{i,k}\exp\big((-d_i/2+2k)\lambda_i\big)
$$

by (ST3) and the product rule. The constants can include every finite head factor, all coordinate changes of fixed sites, and the finitely many norms needed at this step in [tagged_chart.md](tagged_chart.md), §§2–5. These constants can be very large but are independent of $\lambda_i$. The head has only finite Hermite projections and their complements, so its angular wall extension has the stated uniform bounds there as well. The tag sites are radiative, with no angular-identification wall. Use $k\le i+M+1$ for the scalar derivatives, including the extra derivative for Hamiltonian vector fields. By (ST8) make the bounds at most $\gamma 2^{-i}$ for any fixed $\gamma>0$, including the smooth output norms through order $i+M$. The series has summable derivative bounds in every fixed order. This is the same smooth extension and complete flow argument as for the bounded-derivative tags of that note. In particular it does not use the undamped dilation as the classical tag.

On a finite occupation vector all events outside the occupied labels vanish even after omissions. In the single-site case at most one interval can act. Once the finitely many relevant events, predecessors and their auxiliary sites are present, the action is exact. Density and the common contraction bound give strong convergence under arbitrary finite exhaustion. Pointwise convergence of the restricted classical functions follows from termwise eventual inclusion and the uniform summable bounds. This gives the same Gaussian Weyl pairing as (T6) by dominated convergence against finite occupation polynomials. The strong limit is therefore uniquely fixed by those bounded matrix elements.

## 4. Selecting states and event sites in the required order

Write $\mathbb P_n$ for the occupation law of the embedded state $\rho_n$. Uniform tightness on the countable discrete set of finite occupation strings is equivalent to trace-norm relative compactness. Indeed projections onto finite lists of strings exhaust identity strongly, uniformly in expectation on trace-norm compact sets by a finite net. Conversely $\|\rho-P\rho P\|_1\le2\sqrt{\operatorname{Tr}\rho(I-P)}$ for a density and a projection, and finite-dimensional compressions are totally bounded.

We choose a constant $0<\beta\le1$, put $e=\beta/1000$, and inductively select $n_i$, events and tags as in (ST7). The construction will ensure

$$
 \begin{aligned}
       \mathbb P_{n_i}(F_i)&\ge\beta-2e,\qquad
       \mathbb P_{n_i}\big(\textstyle\bigcup_{k<i}F_k\big)\le e,\qquad
       \mathbb P_{n_i}\big(\textstyle\bigcup_{k>i}F_k\big)\le e .
 \end{aligned}                                                       \tag{ST9}
$$

Each $S_{n_i}$ includes all earlier event and auxiliary sites and the current $D_i$. Future auxiliary blocks are completely omitted there. The restricted $F_i$ agrees with the full event on the occupied support of $\rho_{n_i}$. Unlike a fresh-vacuum argument there is no condition on the occupations in the current auxiliary block.

### Escape on one mode

If one site's laws fail uniform tightness, use the subsequence and even thresholds of [sequence_trace.md](sequence_trace.md), §4.1. Explicitly take a sequence with probability at least $\beta$ above thresholds tending to infinity and individual point probabilities converging to a subprobability law. Choose an even $a_0$ with mass above it under that law less than $e/2$. After fixing $a_{i-1}$, first choose $D_i$ satisfying (ST8) on fresh radiative sites beyond every earlier $S_{n_k}$, avoiding the tested site. Then choose $n_i$ sufficiently late to include all required labels and the tested site, and to have probability at least $\beta$ above $a_{i-1}$ and at most $e$ in $(a_0,a_{i-1}]$. Take an even $a_i>a_{i-1}$ with remaining probability above $a_i$ at most $e$ in this state. Use the event of occupation in $(a_{i-1},a_i]$. These choices give (ST9) and the inclusion conditions.

### Escape despite tightness at each mode

Assume the single-site laws are uniformly tight for each site. Write $A_{a,b}$ for some positive occupation on labels $a<j\le b$ and $A_a=A_{a,\infty}$. As in §4.2 of the fixed-operator note we can take a subsequence with $\mathbb P_n(A_{b_n})\ge\beta>0$ for $b_n\to\infty$, and all finite-prefix laws converging on all their events to consistent laws $\mathbb P_*$. Otherwise uniform tail control together with finite-prefix tightness would give uniform tightness on finite strings. The extraction uses countably many finite-string probabilities and the union bound for finite-prefix tightness. Set

$$
         r_a=\lim_{c\to\infty}\mathbb P_*(A_{a,c}),\qquad
         r_\infty=\lim_{a\to\infty}r_a.
$$

Both limits exist by monotonicity and $r_\infty$ need not vanish.

At step $i$, choose $D_i$ on fresh radiative sites beyond all previously used labels, including all earlier $S_{n_k}$, with (ST8). Put $\eta_i=e\,2^{-i-2}$. Choose $a$ beyond all these labels, **including** $D_i$, with $r_a-r_\infty<\eta_i$. Choose $n_i$ sufficiently late along the subsequence that

$$
     \{1,\dots,a\}\subset S_{n_i},\quad
     \mathbb P_{n_i}(A_a)\ge\beta,\quad
     \mathbb P_{n_i}\big(\textstyle\bigcup_{k<i}F_k\big)\le e .
$$

The last condition is possible because the limiting probabilities of earlier $F_k$ will be at most $3\eta_k$ each.

Take $b=\max S_{n_i}$. Then $b>a$ and $A_b$ has probability zero in this embedded state. On $(a,b]$ let $B_i$ test whether some site has level in $\{1,\ldots,2m\}$, with $m$ large enough that this misses at most $e$ of the probability of $A_{a,b}$ in the selected state. On $(b,c]$, to be chosen next, use the event

$$
           C_i=\prod_{b<j\le c}
                   \left(I-\sum_{l=1}^{2m'}P_{l,j}\right).
                   \tag{ST10}
$$

Here $P_{l,j}$ is the level-$l$ projection on site $j$. This event admits both vacuum and levels above $2m'$. Most importantly **each omitted site becomes identity**, since the even excitation sum has symbol zero at the origin.

Choose $c>b$ large enough that

$$
  \mathbb P_*(A_{a,b}\cap A_{b,c}^{\,c})
       =\mathbb P_*(A_{a,c})-\mathbb P_*(A_{b,c})<2\eta_i,
$$

which is possible since the difference tends to $r_a-r_b\le r_a-r_\infty$. The superscript denotes event complement. Choose $m'$ so large that the limiting probability of any site above $2m'$ in this finite block is less than $\eta_i$. Then $F_i=B_i C_i$ has limiting probability at most $3\eta_i$, proving the induction condition. Its probability in the selected state is at least $\beta-e$, since the entire second block is in vacuum.

At cutoff $S_{n_i}$ all of (ST10) becomes identity. Every omitted site in $B_i$ has excitation selector replaced by zero, just as on its embedded vacuum. All future events require an excitation beyond $b$, so their probability in the selected state is zero. These choices prove (ST9) with the needed inclusion conditions. In particular $C_i$ distinguishes finite strings from a possible limiting law supported on infinite strings, without requiring that any of its sites be present at the selected cutoff.

## 5. One probability works for both prescriptions

After the events through $i$ and the state $\rho_{n_i}$ have been chosen, the positive compression by $E_i$ gives a fixed subnormalized state on $D_i$ by partial trace. Here $E_i$ is independent of those auxiliary sites. Its mass in the selected state is at least $\beta-3e$. For even $i$ take $\lambda_i$ sufficiently large for all the symbol estimates in §3 and, by (ST6), for

$$
 \begin{aligned}
  |\operatorname{Tr}\rho_{n_i} E_i X_i|&\le e,\\
  \left|\operatorname{Tr}\rho_{n_i} E_i X_i^2
                 -\tfrac12\operatorname{Tr}\rho_{n_i} E_i\right|&\le e.
 \end{aligned}                                                        \tag{ST11}
$$

The current term gives exactly these same two expectations at $S_{n_i}$. The tags are fully present and the current event and all predecessors give identical tests on the embedded state for the two prescriptions.

Write $L$ for either $H$ or $H_{S_{n_i}}$. Earlier even terms act on event spaces with total probability at most $e$. Future terms have total event probability at most $e$ for the full operator and vanish at the finite cutoff by absence of their tags. Orthogonality and commutation with the events bound the absolute expectations of these remaining terms and their squares by $2e$. Thus in the selected states,

$$
  \begin{array}{ll}
    i\text{ odd}:&\operatorname{Tr}\rho_{n_i} L^2\le2e,\\[2pt]
    i\text{ even}:&|\operatorname{Tr}\rho_{n_i}L|\le3e,\quad
              \operatorname{Tr}\rho_{n_i}L^2\ge(\beta-3e)/2-e .
  \end{array}                                                         \tag{ST12}
$$

For a self-adjoint contraction $L$ and any state $\rho$,

$$
      \operatorname{Var}_\rho L
        \ \le\ 1-|\operatorname{Tr}\rho e^{i\pi L/2}|^2
        \ \le\ (\pi^2/4)\operatorname{Var}_\rho L .
        \tag{ST13}
$$

Indeed integrate $1-\cos(\pi(x-y)/2)$ against two independent copies of the spectral law and use $2u^2/\pi^2\le1-\cos u\le u^2/2$ on $[-\pi,\pi]$. In (ST12) the defect in (ST13) is at most $5e$ on odd indices and at least $\beta/2-3e$ on even indices, proving (ST1).

All data in the pulse are fixed as a single classical symbol after the construction. The choices of $\lambda_i$ are made in separate finite blocks after the corresponding state indices have been selected. Each escaping sequence thus has a **fixed witness**, so simultaneous pointwise convergence on the entire indicated class rules out escape. The [one-parameter version](simultaneous_curve.md) puts such tests into a single family independent of all states and cutoffs.

## 6. What this adds to the physical comparison

The smoothness of the classical probe does not by itself prove a norm-continuous quantization rule. Here the Gaussian matrix elements and the ordinary zero-coordinate restrictions give a specific bounded operator and its simultaneous tests. The order used in (ST1) is the exponential of that full finite-mode generator before taking the matrix element, with no replacement by an exponential of a compression to accepted states. An unbounded sequence of normalized ranks on this same full Fock factor with the bounded upper and lower weights of (5.30d), (5.32), (5.34) and (D.22) contradicts convergence of all these probabilities, as in [sequence_trace.md](sequence_trace.md), §6. If there are uncontrolled spectator multiplicities, the test instead yields tightness on the tested factor.

The theorem is sequential, for ordinary centered coordinate omissions and a specified Fock prescription. Equation (C.7) permits the scalar time evolution once this bounded generator is identified. No assertion that all the sources in (ST7) are among the required closed gluing tests, that the physical closed clock is represented by the finite symbols, or that a nonzero surviving state exists follows from these constructions.
