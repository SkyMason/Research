# Small canonical shifts and bounded classical sources

On smooth incoming data there is a clock-preserving Hamiltonian $F$ such that an arbitrarily small change on one radiation site adds **exactly one** to $F$. The size is measured in the incoming one-particle norm. The changes can have finite support. There is no smallness claim in the topology of smooth data.

This gives three tests of the source prescription in [v4](https://arxiv.org/pdf/2611.34924v4), (4.1), (4.2d,e), (4.9)–(4.14), (4.27) and (C.7)–(C.10).

* For one smooth unbounded history, the **algebraic** source rules alone force a discontinuous return amplitude on $K_A$. There is no nonlinear operator postulate in this test.
* Taking a sine and a cosine gives two **bounded** smooth classical histories with bounded quantum generators of norm at most one in action units at **every** cutoff. They cannot both retain the ordinary momentum product rule on the incoming space. A single one of them has no unitary limit on that space under ordinary cutoff evolution.
* The bounded histories can be tested using just the return of finitely many unitary pulses, without any first or second source derivatives. Keeping the returns in a larger space forces uncountably many orthogonal states at one area. The distinction between the full space and the subspace allowed finite readings remains essential.

The hypotheses tested in the second and third results are deliberately different. For an infinite classical function the uniform bounds on the finite generators do not by themselves give an infinite generator on $K_A$. The actions are on the kinetic reference chart, with shifts away from the time boundary. The broader geometry and the distinction between a reduced classical deformation and an admissible incoming observable are discussed in [the history test](incoming_admissibility.md).

## 1. Smooth phase with a period up to an additive constant

Use the real spherical harmonics in order of degree of the second-polarization radial-zero channel at fixed $A>0$. Let $p_i$ be the canonical momenta there, in fixed units, and $q_i$ their positions. At these sites the Gaussian of §4.4 has a common positive width. Set $a_i=(1+i)^{-1}$. Choose a smooth, nonnegative, real function of period one, supported modulo integers inside $(1/4,3/4)$, of integral one over a period. Denote it by $k$. Define

$$
   \varphi(x)=\int_0^x k(s)\,ds,\qquad
   F_S(p)=\sum_{i\in S}\varphi(p_i/a_i),
               \qquad S\subset\{1,2,\ldots\}.                       \tag{SS1}
$$

Then $\varphi$ vanishes near zero and $\varphi(x+1)=\varphi(x)+1$. At smooth data the momenta are rapidly decreasing. For example, on a neighborhood bounded in the seminorm $\sup_i(1+i)^2|p_i|$ all sufficiently late summands vanish identically. This holds on a neighborhood of each smooth path on a compact time interval. Thus the sum is locally finite as a smooth functional on the classical phase space. It also makes sense on any weighted space of coefficients with $p_i/a_i\to0$ and continuous inclusion into that vanishing-sequence space.

The Hamiltonian evolution of $F_S$ fixes all momenta and changes only finitely many $q_i$ for any smooth initial datum. Those changes are translations with finite, constant-in-phase-time velocities along each trajectory. The same proof applies to any smooth real function of $F_S$. All these flows are complete. In (A.44)–(A.45b) they add a radially constant function of angle to $Z^2$, leaving $Z^1$, $w=\rho_S^2$, both derivatives and hence every classical reading unchanged. At a finite restriction by setting omitted labels to zero the same statements hold. The time profile below can be any one smooth real interior bump $h$ of integral one.

Let $W_i$ be the earlier ramp unitary for a plateau shift $p_i\mapsto p_i+a_i$. It is represented by $e^{-ia_i\hat q_i/\hbar}$ on $K_A$, with the sign chosen by integration by parts as in (IA1). Its adjoint can be used if the translation convention is reversed. For the displayed choice, $W_i^*\hat p_i W_i=\hat p_i-a_i$ in the usual Schrödinger convention. We state the conjugation with its sign explicitly below. Both $W_i$ and $W_i^*$ tend strongly to identity on $K_A$ by the equal widths. For the vacuum the overlap is $\exp[-a_i^2(\Delta q)^2/(2\hbar^2)]$. For a finite string all sufficiently late sites are in their vacuum. Density then proves the assertion.

For any admitted history $G$ on the central pulse, let $G^{(i)}$ be the history after the positive plateau shift. Integration by parts in the kinetic action gives $-a_i\hat q_i$ on the initial ramp and $+a_i\hat q_i$ on the final one in linear pulse notation. The source rules therefore give

$$
            S(G)=W_i^* S(G^{(i)}) W_i,\qquad
            W_i S(G) W_i^*=S(G^{(i)}).                             \tag{SS2}
$$

All ramps and all plateau changes use one classical site at a time. In particular a sequence of these changes need not converge in the classical smooth topology. No continuity of the shift action in that topology has been assumed.

## 2. Discontinuity with no assumption on the nonlinear generator

Take $S=\mathbb N$ in (SS1) and write $U(t)$ for the history unitary with source $\hbar t\int h F_S$. Assume this history, its shifts and the source phase for constants as in §4.1. Equation (SS2) yields

$$
                 W_i U(t) W_i^*=e^{it}U(t)
                         \qquad\text{for every }i.                   \tag{SS3}
$$

In any Hilbert space containing the incoming representation this implies

$$
                       U(t)K_A\perp U(s)K_A
                   \quad\text{if }t-s\notin 2\pi\mathbb Z.          \tag{SS4}
$$

Indeed conjugate $U(s)^*U(t)$, take matrix elements on $K_A$ and pass to the limit using strong convergence of the two shifts on the external vectors only. Each matrix element must equal itself times $e^{i(t-s)}$. This proof does not require a group law in $t$, a Weyl rule for the unbounded $F_S$, an infinite product limit, a finite-head factorization or any source derivative.

With the assumed linear boost and the same plateau argument on the conjugate angle, all these copies have sharp area $A$. Thus the vacuum return amplitude is one at zero and zero at every sufficiently small nonzero strength. A unitary assigned in a larger space by relations alone may have this behavior. Differentiability of the vacuum return as in the insertion argument following (4.1), even continuity there, would exclude this source. A single nonintegral multiple of $2\pi$ as strength already precludes action **within** the stated $K_A$. This example uses a smooth, generally unbounded classical function, distinct from the next tests.

## 3. Two bounded smooth functions on the same data

For infinite $S$ put

$$
       f_S=\cos(\pi F_S),\qquad g_S=\sin(\pi F_S).                   \tag{SS5}
$$

Both are bounded by one, and both change sign under the positive plateau shift at **every** site in $S$. The classical derivatives of arbitrary fixed order are bounded in norms appropriate to smooth data. Indeed

$$
     |D^m F_S(p)[u_1,\ldots,u_m]|
      \le C_m\sum_i (1+i)^m\prod_{j=1}^m |u_{j,i}|
      \le C'_m\prod_{j=1}^m\sup_i(1+i)^3|u_{j,i}|\quad (m\ge1)
$$

since the derivatives of the scalar $\varphi$ of positive order are periodic and bounded. The chain rule proves the assertion for (SS5), uniformly in the base data and in $S$. Completeness and preservation of the clock are as in §1.

Suppose $S(\hbar t\int h f_S)$ and $S(\hbar t\int h g_S)$ act within $K_A$. Then (SS2) and strong convergence there force each of these unitaries at strength $t$ to equal itself at $-t$. Any linear first insertion on those families must vanish. For instance if they are represented by (C.7) with bounded time-independent self-adjoint generators $C_S,D_S$ times the fixed bump, both generators are zero. This contradicts even the single scalar **commuting product test**

$$
             \|C_S\Omega_A\|^2+\|D_S\Omega_A\|^2=1.                  \tag{SS6}
$$

Thus one cannot impose this test, shift covariance and that bounded prescription simultaneously on $K_A$.

The scalar test holds on every finite momentum truncation by ordinary multiplication. It would also follow from any unital multiplicative quantization on the specified commuting momentum functions, since $f_S^2+g_S^2=1$. In the formal product (C.10) all nonconstant contraction terms for momentum functions are zero. Extending a product statement from finitely many smeared canonical variables to the functions (SS5) is a separate assumption. In particular the infinite series (SS1) need not converge on the Gaussian probability space.

## 4. Ordinary cutoffs give a strict contraction

For one choice, say $f_S$, retain the terms of (SS1) through any increasing angular cutoff, or any increasing exhaustion of the labels. Write $f_{S,j}$ for the finite cosine. With the momentum prescription of (C.7) the finite unitary is $\exp(it f_{S,j})$. These operators act by multiplication and are the identity on all omitted factors in the tensor convention. Let

$$
                 m(t)=\frac1{2\pi}\int_0^{2\pi}
                              e^{it\cos\alpha}\,d\alpha .
$$

Then

$$
                 e^{it f_{S,j}}\ \longrightarrow\
                                  m(t)I\quad\text{weakly on }K_A .  \tag{SS7}
$$

The sine gives the same result. The strict inequality $|m(t)|<1$ at every $t\ne0$ follows since its integrand is continuous, has modulus one and is nonconstant. In particular even at arbitrarily small fixed nonzero strength there is no strongly convergent subsequence, and no weak unitary limit, including after scalar rephasings.

To verify (SS7), test first on finite strings. For each nonzero integer $b$ consider one fresh site's Fourier coefficient

$$
     c_i(b)=\mathbb E\exp(i\pi b\varphi(p_i/a_i)).
$$

The function of $p_i/a_i$ in this average is smooth and periodic with period two. Its Fourier series is absolutely convergent, and each nonzero frequency in the Gaussian integral tends to zero as $a_i\to0$. Its constant coefficient has modulus strictly below one, since the derivative of $\varphi$ is positive on a nonempty open set. It is exactly zero for odd $b$. Thus the product over fresh retained sites of $S$ tends to zero at each nonzero frequency. The sites are independent. The finite matrix elements on the remaining labels are uniformly bounded. Trigonometric approximation on the circle and density of finite strings prove (SS7). This argument also proves

$$
      \|(e^{it f_{S,j}}-e^{-it f_{S,j}})\psi/2\|^2
                   \ \longrightarrow\ \tfrac12(1-m(2t))\|\psi\|^2 . \tag{SS8}
$$

The limit is positive for every $\psi\ne0$ and $t\ne0$. All finite quantum generators are bounded by one in the chosen units, strongly continuous in the pulse time, and uniformly norm integrable. These facts do not imply that one is entitled to commute time evolution with a weak operator limit of the generators.

## 5. One bounded return test on a larger representation

For a fixed $t\ne0$ denote the two actual pulse unitaries for $f_S$ at strengths $\pm t$ by $U_S(\pm t)$. Define the contraction

$$
          A_S=\frac{U_S(t)-U_S(-t)}{2i}.
$$

No group law is required. Then $W_i A_S W_i^*=(-1)^{1_{i\in S}}A_S$ by (SS2). Hence whenever the symmetric difference of $S$ and $T$ is infinite,

$$
                           A_S K_A\perp A_T K_A .                    \tag{SS9}
$$

Conjugate $A_S^*A_T$ along that difference just as in §2. There are uncountably many such choices, for example take the prefixes of each infinite binary string indexed by an enumeration of all finite binary strings. Two distinct strings share only finitely many prefixes.

For uncountably many of these choices, require just a nonzero norm for $A_S\Omega_A$. This is equivalent to requiring that $\operatorname{Re}\langle U_S(t)\Omega_A,U_S(-t)\Omega_A\rangle<1$. It follows, for example, by matching the single finite-cutoff value in (SS8) in each such experiment. It already forces a nonseparable space, and a nonseparable sharp-area eigenspace under the boost identification. More precisely, if (SS8) gives the norm on a dense set of incoming vectors for each choice, then each $A_S$ restricts to a positive constant times an isometry on $K_A$.

Finally let $P$ be a spectral window in the enlarged space. As in §4.3 of [the history test](incoming_admissibility.md), suppose it belongs to the von Neumann algebra generated by all the unmarked Weyls, all marked momentum phases and the boosts for which the plateau shift is admissible. Since the histories (SS5) only use marked momenta, (SS2) for the corresponding independent shifts gives $A_S P=P A_S$. Suppose $P K_A\subset K_A$ as in (5.6). For $0\ne\psi\in P K_A$, the **one** norm test $\|A_S\psi\|>0$ for uncountably many such choices now forces $P$ to have nonseparable range, by (SS9). Alternatively a response to the projected vacuum suffices when the norm comparisons hold on all incoming inputs. This conclusion has no explicit domain assumption on the unbounded current of §2. It still requires a nonzero accepted input, the specified commutations and a choice of representation for the additional histories.

The class of sources in (4.2) is described by classical admissibility, support and boundary conditions. Equation (4.27) stipulates a Gaussian restriction to the incoming subalgebra. Equation (C.7) gives a bounded operator prescription when its hypotheses hold for the actual generator. The three tests isolate distinct tensions among these statements. On their own the finite commuting products (SS6) and cutoff evolutions (SS7)–(SS8) do not establish the way v4 handles an infinite incoming deformation after arbitrary preparations.

## 6. A smooth curve tangent to the constant source

There is also a test of exchanging linearization with removal of the cutoff. Choose a smooth even function $\chi$ with $0\le\chi\le1$, zero on $[-1,1]$ and one for $|s|\ge2$. Define

$$
  H_u(p)=\cos\Big(\pi\sum_{i\ge1}\chi(ui)\varphi(p_i/a_i)\Big),
  \qquad G[j]=\hbar j\int h(t)H_j(p(t))\,dt .                     \tag{SS10}
$$

This is jointly smooth in the parameter and the data. On a neighborhood of any one smooth path the sum uses only finitely many terms, uniformly in $u$. On any set bounded in the seminorm used in §1, $H_u=1$ for all sufficiently small $|u|$ depending on the set. In particular $G[0]=0$ and $\partial_jG[0]=\hbar$ as a classical functional. At **every fixed cutoff**, for sufficiently small $|j|$ the actual pulse is exactly $e^{ij}I$.

For fixed $j\ne0$, all $i\ge2/|j|$ flip the sign of $H_j$ by the plateau shift. Since $H_j=H_{-j}$, (SS2) and the external shifts give

$$
     \langle f,S(G[j])g\rangle=\langle f,S(G[-j])g\rangle
         \quad (f,g\in K_A).                                      \tag{SS11}
$$

This works even for a representation on a larger Hilbert space. On a unit vector in $K_A$ the derivative at zero, if it exists, is zero. Differentiation by the classical tangent and the constant phase rule would give $i$. The rules alone therefore exclude that differentiation for this curve. Equation (C.8) differentiates the **quantum** Hamiltonian. Identifying this derivative with quantization of the classical derivative is an additional step.

There is a version with a linear source and smooth time dependence. Choose $t_*$ in an open interior time interval $I$ and use $\hbar\int j(t)H_{t-t_*}(p(t))\,dt$. Each real $j\in C_c^\infty(I\setminus\{t_*\})$ has support a positive distance from $t_*$. The same proof gives even incoming matrix elements when the overall strength of $j$ changes sign. Suppose the prescription for all these profiles uses a common bounded, strongly continuous instantaneous field $B(t)$ on $I$ with the first insertion $i\int j(t)B(t)\,dt$ at zero. Here one needs only local boundedness in norm. Its incoming matrix elements vanish on $I\setminus\{t_*\}$ by testing and hence on all of $I$ by continuity. But at $t_*$ the symbol is the constant one. This contradicts pointwise unital quantization $B(t_*)=I$. At every fixed cutoff the field is strongly continuous and equals $I$ on an open interval around $t_*$. Thus even for this linear source the continuity hypothesis of (C.7) needs a continuum check. An almost-everywhere assignment without continuity is outside this last argument.

## 7. Visibility in the finite windows

The shift argument also works without assuming that any one clock projection commutes with the history. Let $P_m$ be the windows for a sequence of finite thresholds increasing to infinity. Under (C.14) the closed span of their ranges is the space $M$ on which the clock acts. In particular a vector has nonzero projection to $M$ precisely when it has a nonzero overlap with at least one vector in one such range.

A separable subspace sees only countably many members of an orthonormal family. Indeed, take a countable dense set in the subspace. Each test sees only countably many members by Bessel's inequality. Use continuity and take the union. Apply this to the unit vectors $U(t)\Omega_A$ for distinct $0<t<2\pi$ in (SS4), or to the normalized nonzero outputs in (SS9). **If uncountably many of these vectors have nonzero projection to $M$, some finite window has nonseparable range.** No lower bound on the individual overlaps or common threshold for their detection is needed. Conversely if all finite windows are separable, all but countably many of this family are perpendicular to the entire clock domain. The [formal proof](../formal/ShiftWindows.lean) allows the shifts witnessing separation to depend on the pair.

This would refute (5.48c) if the corresponding visibility on the represented space were known. Equation (C.14) expressly allows a proper $M$. Even if an uncountable family must exist in an enlarged representation, it does not follow from the construction that the clock sees it.
