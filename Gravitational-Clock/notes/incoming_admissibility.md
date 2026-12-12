# Which area-preserving histories can act on the incoming Fock space?

[ArXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4) imposes relations (4.2d,e) on source histories, then describes a Fock representation of the incoming subalgebra in §§4.3–4.5. There is a distinction between a deformation that is smooth, complete and area-preserving on the classical phase space and one that can act within the **same** incoming Hilbert space.

**Main result.** We give a smooth real action history on the kinetic reference chart (4.4). It preserves the area, is bounded with all fixed derivatives bounded and has a complete classical flow on smooth data. Its nonzero time slices are ordinary finite-coordinate Schwartz symbols of (C.19). The exact shift and composition rules with the prescribed finite histories **preclude a unitary for the full history on $K_A$**. In any representation containing $K_A$ and such history unitaries for all strengths there are uncountably many mutually orthogonal copies of $K_A$ at the same area. The proof uses no continuity axiom on the infinite history and no nonlinear point fields.

A second example in §4 preserves the **classical clock itself**, including every ordinary finite cutoff. It gives a test for the full-space clock with a single fixed family of bounded operators. A third example in §5 uses a single time profile and a quadratic canonical deformation, without infinitely many separated pulses.

**Scope.** The examples distinguish two readings of the source class. Including every smooth deformation of the stated classical type in the incoming representation is inconsistent with the finite source rules. With a smaller admissible class or a larger representation for the extra histories there is no such implication. Neither the bounded-generator hypothesis of (C.7) for the whole history nor preservation of the *spectral* clock is inferred. This is an obstruction to one choice of assumptions in the setup, separate from a proof or counterexample to (5.48c).

## 1. The algebraic test

Use the action $I_0=\int p\,\dot q\,dt$ for independent canonical pairs. We use (4.2d,e) for the histories and compact interior shifts below, with $S=S_{I_0}$. We require just the following rules.

* Finite linear pulses realize the Weyl unitaries on the incoming space $K_A$ of (4.9)–(4.14), and finite smooth Schwartz pulses there obey the bounded evolution of (C.7), (C.19)–(C.20). We use centered oscillators, a fixed positive area $A$ and fixed positive couplings. Support intervals may be chosen inside the time interval.
* In a larger space $H_\omega$ we require the same action on $K_A$, reducing for these finite operations as in (4.27). For conclusions about sharp area assume the represented uniform boost is $e^{it\hat A/(8\pi G_N\hbar)}$ with $\hat A=A$ on $K_A$. The histories considered are independent of the canonical variable conjugate to total area.
* The additional requirement under test is that the **whole history** and the tails specified below are represented by unitaries satisfying the shift and factorization rules. This is automatic if they are included as generators with those relations. In this test we do not assume a representation on $K_A$ for all area-changing histories.

A linear pulse $\int j(t)p_i\,dt$ depends only on $\int j$, because a change by the derivative of a compactly supported function is precisely an interior shift in $q_i$ for $I_0$. The same holds for $q_i$ using $p_i$ shifts and integration by parts. Ordered disjoint representatives give addition of strengths and inverse unitaries. In particular a pulse of total strength zero gives identity.

If $G$ is independent of $q_i$, take a shift of that coordinate from zero to $a$ in a gap before $G$, constant through it, and back to zero in a gap afterwards. Then $G^s=G$ and $\Delta_s I_0$ is a pair of opposite $p_i$ pulses. The rules give

$$
          S(G)=T_i(-a) S(G) T_i(a),\qquad
          T_i(a)=S\left(\int j(t)p_i\,dt\right),\quad \int j=a .
                                                               \tag{IA1}
$$

Similarly independence of $p_i$ gives commutation with $q_i$ pulses. Independence of the uniform angle gives boost commutation by the same calculation using the canonical corner charge. Only the shifts just used are required. No differentiation of unbounded operators is involved.

Now let $F=G_n+F_n$ consist of a finite head followed, after a gap, by a tail $G_n$ independent of its modes. For any product or linear combination $D$ of Weyl operators on the head, (IA1) and factorization give

$$
         S(F)^*D S(F)= S(F_n)^*D S(F_n).                         \tag{IA2}
$$

For a position test only independence of the head momenta is needed. In a larger representation only the right side has to be evaluated on $K_A$. This is the reason the argument does not require an infinite tensor product theorem, a regular Weyl representation off $K_A$, or an assumed limit of finite-time evolutions.

## 2. One bounded classical history

Take disjoint finite blocks $B_j$ of $j$ angular harmonics, in order of increasing degree, of one fixed radial and polarization channel with the common positive oscillator width of §4.4. A positive fixed radial index suffices. The largest angular degree through block $j$ is $O(j)$. For each label write $x_i$ for the real Weyl symbol of

$$
            X_i=|81\rangle_i\langle0|+|0\rangle_i\langle81| .
$$

By (C.20a), or [the single-mode calculation](vacuum_pulse.md), this is a Schwartz function vanishing at the centered origin with

$$
       \|x_i\|_\infty\le c_*=\frac{4e^{-81/2}81^{81/2}}{\sqrt{81!}}
                                  <0.843<1.
                                                               \tag{IA3}
$$

Write $b_j=\prod_{i\in B_j}x_i$ and $X_{B_j}=\bigotimes_{i\in B_j}X_i$. The former has supremum at most $c_*^j$, the latter has norm one. The tensor equality for the quantization follows directly from the split midpoint integrals.

Use disjoint time intervals increasing to one time $t_*$ in the interior, of lengths proportional to $j^{-2}$, with gaps of comparable lengths. Let $h_j$ be a smooth nonnegative unit-integral bump on interval $j$, rescaled from a single bump supported in the interior. Take

$$
          F_\theta=\int f_{\theta,t}\,dt,\qquad
          f_{\theta,t}=\hbar\theta\sum_{j\ge1}h_j(t)b_j ,
              \qquad 0\le\theta\le\pi/2 .                        \tag{IA4}
$$

Set the integrand to zero at $t_*$ and outside these intervals. At any time at most one summand is nonzero. All time derivatives of order $a$ of the scalar bump are bounded by $C_a j^{2a+2}$. Differentiating the product in any $k$ canonical directions costs at most a polynomial in $j$ times $c_*^{j-k}$ for fixed $k$, since the single-site Schwartz seminorms are uniform. This also bounds the sum over coordinate choices for those derivatives, even after multiplying any fixed number of times by powers of the mode indices. Thus all such derivatives converge uniformly to zero at the accumulation time, and the integrand is smooth there by successive differentiation. Integrating in time gives the claimed bounded smooth action. The fields are radiative and no angular identification coordinate is used.

For completeness, on each block the Hamiltonian vector field is globally bounded and Lipschitz, with displacement in any one coordinate at most $C|\theta|c_*^{j-1}$ after the pulse. The blocks are disjoint. Thus for smooth initial coefficients the increments and all their fixed time derivatives decay faster than any angular power, by the same estimates and the chain rule. The concatenated flow and its inverse preserve smooth data through the accumulation time. Equivalently solve on each block separately and use the rapid tail estimates for smoothness. The flow is complete for any fixed finite strength. The other canonical coordinates, including the area, do not move. The construction uses the reduced reference chart where the incoming smooth profiles are reconstructed by (A.44)–(A.48) after changing these radiation data. This argument also applies to every tail. It supplies a classical action on this chart, without asserting extension through any further global gravitational chart not specified by these data.

The head of the first $n$ intervals has the prescribed unitary

$$
              V_n(\theta)=\prod_{j=1}^n e^{i\theta X_{B_j}}
                                               \quad\text{on } K_A .
                                                               \tag{IA5}
$$

In particular the finite head prescriptions involve just the Schwartz cylinders explicitly treated in (C.19). The time integral of the norm of the prescribed local quantum generator for the **entire** history would be $\hbar|\theta|\sum_j 1$, infinite at every nonzero strength. Even strong continuity through $t_*$ fails on the vacuum. The classical uniform bounds do not supply (C.7) there.

## 3. A fixed bounded test separates the sectors

Choose one distinguished label $i(j)$ in each block. On it use $D_j=\cos(\tau\hat q_{i(j)})$, a sum of two Weyl unitaries with norm at most one. Choose a common nonzero small $\tau$ so

$$
                 d_0=\langle0|D_j|0\rangle
                    \ne d_{81}=\langle81|D_j|81\rangle.
$$

Indeed the second derivatives at zero differ, since the position variances differ by a factor $163$. Equal widths on the chosen channel make the choice independent of $j$. Set

$$
       M_n=\frac1n\sum_{j=1}^n D_j,\qquad
       d(\theta)=d_0\cos^2\theta+d_{81}\sin^2\theta .
                                                               \tag{IA6}
$$

For $j\ge2$ the image of the block vacuum under (IA5) is the sum of $\cos\theta$ times the vacuum and $i\sin\theta$ times the all-$81$ string. The unmeasured labels in that block are orthogonal in the two terms. Thus the mean of $D_j$ is $d(\theta)$, and the variance is at most one.

For a vector $\psi$ with finitely many occupied labels, all sufficiently late blocks are in the vacuum and independent. Consequently

$$
       \|(M_n-d(\theta))V_n(\theta)\psi\|\longrightarrow0
                          \qquad(\psi\in K_A)                     \tag{IA7}
$$

by the variance bound $1/n$ on the late blocks and a norm error $O_\psi(1/n)$ from the finitely many early terms on a unit finite string. Extend by linearity and the common bound two. If $S(F_\theta)$ exists, (IA2) applies to the square of the centered mean, giving exactly

$$
       \|(M_n-d(\theta))S(F_\theta)\psi\|
           =\|(M_n-d(\theta))V_n(\theta)\psi\|\ \longrightarrow0 .
                                                               \tag{IA8}
$$

The functions $d(\theta)$ are strictly monotone on the chosen interval. For vectors from two distinct images take the matrix element of $M_n$ and move the self-adjoint operator to the other side. The two limits differ by $(d(\theta)-d(\theta'))$ times their inner product, which must therefore vanish. We have proved

$$
       S(F_\theta)K_A\perp S(F_{\theta'})K_A\quad(\theta\ne\theta').
                                                               \tag{IA9}
$$

At zero strength $S(0)=I$. Even a single nonzero strength cannot act unitarily **within** $K_A$. With boost commutation every one of these orthogonal copies is in the same area eigenspace. No continuity, trace or moment assumption on a limiting state of closed cuts entered the argument.

There is a separate direct limit failure already in the finite operators. On testing between fixed finite strings the tail of (IA5) contributes a product of factors $\cos\theta$. Thus for nonzero strength $V_n(\theta)\to0$ weakly, with unit norms on every unit input. In any increasing centered finite-coordinate restrictions exhausting all sites, an incomplete block vanishes by (IA3) and the number of complete blocks tends to infinity, giving the same weak limit. No unitary on $K_A$ can be obtained that way even after scalar rephasings.

## 4. The obstruction for classical symmetries of the clock

Two features of the reconstruction are useful. In the common generator labels, (A.44)–(A.45b) at fixed $A,h$ use no angular identification pair $(\xi_i,\pi_i)$ in (A.48b). See [the coordinate calculation](identification_pair.md). Also the second polarization enters the target metric only through its differential. Adding an arbitrary angle-dependent, radially constant function to $Q^2$ adds the same function to $Z^2$ and leaves $Z^1$ and both velocities unchanged. This uses uniqueness in (A.44) and the lack of angular derivatives there. Consequently the clock data can depend on the second radial-zero **momenta** but do not depend on their conjugate positions.

### 4.1 A construction using only radiation

On disjoint second radial-zero harmonic labels let $p_j$ be the corresponding momenta and take a real $0\le g\le1$ smooth and supported inside $(1,2)$, not identically zero. Use the same time bumps as in §2, now with

$$
             f_{\theta,t}=\hbar\theta\sum_j h_j(t)g(p_j).
                                                               \tag{IA10}
$$

Moment and position units are fixed. This source is smooth and locally finite on smooth classical paths in a compact time interval. Indeed their momenta in this one radial channel tend uniformly to zero in the angular labels, as follows even by compactness of the time image in $L^2$ and convergence of angular projections there. On a neighborhood of each path only finitely many terms can act. The flow fixes all momenta and changes only the corresponding constant second positions. Thus it is complete and preserves the classical clock. Here no uniform global bound over all paths and times is claimed. Each nonzero time slice is bounded and diagonal in finitely many momenta.

Use the bounded momentum functional calculus of (C.7) on finite heads. Set $D_j=\cos(a\hat q_j/\hbar)$ for a fixed $a>2$. If $v(p)>0$ is the real normalized vacuum wavefunction of one such momentum, identical on all these labels, the mean on the acted-on site is

$$
        d_g(\theta)=\int_{\mathbb R} v(p)v(p-a)
                        \cos(\theta(g(p)-g(p-a)))\,dp .
                                                               \tag{IA11}
$$

This is the real part of the translation overlap. It is strictly decreasing on $[0,\pi/2]$ because the difference inside is bounded by one and nonzero on a set of positive measure. The independent-block proof (IA6)–(IA9) now applies verbatim with this mean. The entire history can use arbitrarily late angular labels.

### 4.2 A uniformly bounded smooth version

One can preserve the clock data and retain the uniform classical bounds of §2 at the cost of using the identification coordinates as well. Assume the angular chart with room for a smooth cutoff as in [the chart estimates](tagged_chart.md), §§2–5. First take polynomial bounds on the widths and reciprocal widths of the angular identification sites, for example constant widths. Use disjoint blocks $B_j$ of $j$ such sites and $b_j$ as in §2, now in the canonical $\xi,\pi$ coordinates of this chart. Replace the summands of (IA10) by $h_j(t)b_j g(p_j)$, retaining one fresh second radial-zero momentum per block as in (IA10). All the associated radiative labels and identification labels are distinct, and $p_j$ is a radiation momentum.

In the regular angular coordinates use the zero extension at the individual walls and one common smooth position cutoff for the angular chart, identically one on a neighborhood of the Gaussian box. In (TCa5)–(TCa6) each fixed derivative of a single-site factor is bounded by a polynomial in that site's index. Indeed negative powers of $1-t_i^2=1/(1+\xi_i^2/B_i^2)$ become polynomial weights on the Schwartz function with polynomial costs in the widths and the reciprocal wall scales $B_i^{-1}$. Undifferentiated factors still obey (IA3). Thus the product estimates of §2 apply with a polynomial change for any fixed number of derivatives. Multiplication by $g$ on the radiation momentum costs bounded derivatives. The common cutoff does not depend on the radiation marker. The same complete-flow proof as in (TCa8) and §5 of the chart estimates applies with the polynomial time derivative costs above. In the Gaussian chart the common cutoff and its derivatives exert no force. In the regular chart any extra force from that factor acts only on identification momenta. This proves the asserted uniform smoothness and classical invariance. On the canonical chart, setting any unused site of a block to centered zero deletes that summand. If the marker alone is omitted its summand is also deleted since $g(0)=0$.

If the identification widths are arbitrary, choose the level in each block after choosing its finite sites. To see why this works even at the angular walls, each order of raw or regular differentiation at a fixed site costs a fixed finite sum of Schwartz seminorms of the level symbol. In standardized variables the supremum of a monomial-weighted derivative of the single exchange symbol of degree $m$ is at most $C_{k,r}(1+m)^{(k+r)/2}\,4e^{-m/2}m^{m/2}/\sqrt{m!}$ for derivative order $k$ and weight degree $r$. This follows by the same radial maximum calculation as (TCa9), now increasing the radial power by $r$. Before choosing the sites fix the desired derivative orders through $j$, including the vector field estimates. The maximum total additional power of $1+m$ required for these derivatives is finite and independent of the block length, since only differentiated factors incur costs. Choose the block length larger than four times this power plus four, then the sites, then an odd level $m$ sufficiently large. The factor $O(m^{-1/4})$ on every site makes all desired bounds through order $j$ smaller than $2^{-j}$, absorbing all finite site constants and time factors. This variant uses the same marker and gives exactly the same observed means.

On a finite head use (C.7), with generator on each block the bounded product $X_{B_j}g(\hat p_j)$, in the original canonical variables. The single-site exchanges are given by (C.20), and $g(\hat p_j)$ by Fourier transformation of a momentum multiplier. Their product quantization follows by disjoint variables. Conditional on marker momentum $p$ the angular vacuum pair of strings is rotated by $\theta g(p)$. The overlap of those unit vectors at $p$ and $p-a$ is $\cos(\theta(g(p)-g(p-a)))$. Thus **the same** (IA11) holds. Tail commutation with the marker tests in (IA2) uses only shifts of radiation momenta. No shift through a wall of the angular chart is needed. This gives (IA9) for the uniformly bounded classical history. The whole time profile still fails the quantum norm-integrability assumption of (C.7).

### 4.3 A closed-operator test

Use the radiation-only history (IA10). Let $\mathcal B$ be the von Neumann algebra generated in the ambient representation by the finite canonical Weyl operations **other than** second radial-zero position phases, keeping all the corresponding momentum phases $T_i(a)=e^{ia\hat p_i/\hbar}$, which translate position. Include the uniform boosts when (IA1) applies. Then $S(F_\theta)\in\mathcal B'$ by the same plateau argument, assuming just these shifts and linear pulse identifications. For the version in §4.2 omit also all identification pairs from the generators of $\mathcal B$. In either case this contains the candidate operations on the remaining variables. The statement tests the kinetic representation, with any change of reference made on operators and states together.

Suppose an orthogonal projection $P$ on the full space belongs to $\mathcal B$ and $P K_A\ne0$. Choose a unit vector $\psi\in K_A$ with $\|P\psi\|>0$. All the vectors $S(F_\theta)\psi$ have the same positive projection norm, and (IA9) yields **uncountable dimension** of the range of $P$. Even the weaker condition

$$
                 \|P S(F_\theta)\psi\|>0
              \quad\text{for uncountably many }\theta              \tag{IA12}
$$

rules out separable range, since a separable range has an orthonormal basis of at most countably many vectors and each has at most countably many nonzero coefficients on this orthonormal family.

For example it suffices that $\|P\psi\|>0$ and the single probability $\theta\mapsto\|PS(F_\theta)\psi\|^2$ be lower semicontinuous from the right at zero. This is much weaker than continuity for all amplitudes. The latter is impossible here since $\langle\psi,S(F_\theta)\psi\rangle$ jumps from one to zero at zero. The same obstruction applies if a derivative is required there for this family of smooth classical sources.

Membership of the actual $P_D$ in this algebra would follow, for example, from weak convergence on the full represented space of bounded approximants from the indicated variables alone. The associated spectral calculus of affiliated operators also stays in the algebra. The omission in the classical symbol is exact. It does not alone prove an assertion about all domains of point fields, or identify an extension to additional sectors. No survival assumption is proved here. In using this test one has to choose a class of allowed sources admitting the histories **in an enlargement**, since (IA9) excludes keeping them in $K_A$.

## 5. A single quadratic target transformation

There is a version without a sequence of time intervals. It uses an unbounded classical Hamiltonian and a larger shift comparison with its deformation. Write $D=(1-\epsilon)/2$ and take

$$
       F=\int j(t)\int_{S^2}\int_0^D
                        (Q^2 P_2-P_1)\,dr\,d\Omega\,dt,
               \qquad J=\int j(t)\,dt ,
                                                               \tag{IA13}
$$

where $Q^2$ denotes the second position, not a square. Use the normalized canonical coefficients on the diagonal in (A.45b) and a smooth real pulse $j$ of compact interior support. In the kinetic action the Hamiltonian is the negative of the integrand. Its complete classical transformation is

$$
       Q^1\mapsto Q^1+J,\quad P_1\mapsto P_1,\qquad
       Q^2\mapsto e^{-J}Q^2,\quad P_2\mapsto e^{J}P_2.
$$

This is the cotangent lift of a target isometry in (4.15c). The affine change $Z^1\mapsto Z^1+J,\ Z^2\mapsto e^{-J}Z^2$ solves (A.44) with the new data, preserves the reflection and leaves the classical focus and reading unchanged. The calculation is in the given polarization chart. One can also localize $J$ by a smooth angular multiplier equal to one on a patch, using infinitely many smooth orthonormal angular smearings supported in that patch in a fixed radial channel of equal angular widths.

Take one second-mode position shift $s(t)=a\,d(t)\exp(-\int_{-\infty}^t j(t')dt')$ with $d$ ramped up before and down after the pulse, constant one on its support. Then $F^s-F+\Delta_s I_0$ equals the momentum pulse with coefficient $\dot s+js$, supported on the two ramps, of integrated strengths $a,-ae^{-J}$. Consequently the same relations (4.2d,e), if admitted for this action, imply

$$
           S(F)T_i(a)S(F)^*=T_i(ae^{-J}).                         \tag{IA14}
$$

This is the exact algebraic form of the infinite squeeze. No generator or continuity of $S(F)$ in $J$ is assumed.

In one fixed radial channel take $D_i=\operatorname{Re} T_i(a)$ with $a\ne0$. Average over the angular labels as in (IA6). By (IA14) its limiting mean on $S(F)K_A$ is

$$
                     \exp(-a^2 e^{2J}/(8\sigma^2)),
$$

where $\sigma$ is the common centered position width. This follows from the one-mode translation overlap in (4.9) and the same independent variance proof. All distinct $J$ give orthogonal sharp-area spaces. This recovers the usual obstruction to implementing infinitely many equal nontrivial oscillator squeezes in one Fock space, directly from the history relations. The bounded action (IA4) shows why merely requiring a good classical bound on the action and its derivatives would not eliminate a similar obstruction for more general histories.

## 6. A consequence for every densely defined clock in an enlargement

There is a conclusion that needs **no symmetry of the clock operator**. Suppose the histories giving (IA9) act in the larger representation. If a single nonnegative self-adjoint clock is densely defined on that entire space, some bounded interval of readings has nonseparable range. In particular (5.48c) cannot hold at all finite thresholds in this case. The statement also holds at a single fixed area if the clock reduces that area and is densely defined on its whole eigenspace.

Indeed take the projections $P_n$ for readings through the positive integers. The closed linear span of their ranges is the full space by the spectral theorem. A countable union of separable subspaces has separable closed linear span, contradicting (IA9). Equivalently the projection probabilities on a fixed translated unit vector tend to one for each strength. For any specified tolerance in $(0,1)$ some single $n$ has probability within that tolerance of one for uncountably many strengths.

If (C.14) gives only a self-adjoint clock on a closed subspace $\mathcal M$, extend its finite projections by zero. Then **all** the finite windows being separable would require

$$
          S(F_\theta)K_A\perp\mathcal M
                   \quad\text{for all but countably many }\theta .
                                                               \tag{IA15}
$$

In fact $\mathcal M$ would be separable. Each vector of a countable dense set in it has nonzero orthogonal projections onto at most countably many of the spaces in (IA9). This proves (IA15). It is enough to disprove that orthogonality, with any reading threshold allowed to depend on the strength, for uncountably many strengths. Conversely (IA15) alone is no contradiction. A self-adjoint operator on the original $K_A$ need not have a dense domain in this larger space.

The time evolution itself gives another test. For the history (IA4), evolutions up to times in the gaps before $t_*$ would take a fixed incoming vacuum to $V_n(\theta)\Omega_A$ for unbounded $n$. This sequence has no norm limit even in a larger representation, because all these unit vectors lie in the closed original space and converge weakly to zero. Thus requiring a strongly continuous propagator through $t_*$ would also exclude the complete history. Assignment of a single S-matrix by algebraic relations is a weaker requirement.

## 7. What fails and what remains open

These tests use the distinctions in §§4.1, 4.3 and Appendix C. The conditions in §4.1 concern deformations on the same reduced phase space, the boundary terms, the constraints, shifts and time order. Equations (4.9)–(4.13) and (4.27) describe the incoming Gaussian representation. The evolution formula in (C.7) assumes bounded, strongly continuous, norm-integrable **quantum** generators. A uniform smoothness estimate on classical data, even for an action that preserves every smooth incoming constraint, does not imply that hypothesis.

Thus taking all such classical histories as operators on the single incoming Fock space cannot furnish the proposed setup. Restricting the algebra to suitably implementable histories or placing extra histories in the full GNS space changes the question of how clock observables act there. Even in the latter case the selection of states in (5.5)–(5.7) requires an actual operator and a nonzero accepted vector for the conditional obstruction in §4.3. No failure of the abstract finite-dimensional trace identity in (5.48c) is inferred from failure of a representation assumption.
