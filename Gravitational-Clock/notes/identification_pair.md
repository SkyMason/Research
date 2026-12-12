# A full canonical pair missing from the incoming clock

Consider the single incoming null cone of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (4.9)–(4.16), (5.1)–(5.7) and Appendix A.4. This note concerns the angular **identification** $Y$ of (A.12) and (A.48b). The log density $h$ of (A.48a) is a different variable.

There is a stronger rank test than invariance under one translation. It uses two noncommuting unitaries and needs no continuity of the represented Weyl operators, no angular cutoff comparison, no commutation with a varying area, and no separability of the full representation. We give an averaged version in which the clock may even change under the two operations. The main difficulties in applying the test are the domain of the closed operators and the meaning of angular operations after the extension (4.27). The companion [copy construction](angular_copies.md) uses bounded operations which extend smoothly through the coordinate walls. A [sequential test](angular_compact.md) uses bounded operations alone.

## 1. Which coordinates enter the symbol?

Use the common generator labels $y$ at the corner. Fix the conformal metric frame in those labels. In Appendix A.4 the diagonal data are $Q^\alpha,P_\alpha$, the density is $r(y)=\rho_y^2$ and $w=1-r_{\rm tr}-l_{\rm tr}$ on the auxiliary triangle. In the notation of (A.44) and (A.45b) the diagonal gives

$$
  Z=Q,\qquad Z_r-Z_l=Q',\qquad
  Z_r+Z_l=\frac{16\pi G_N}{\epsilon^2 r(y)}g(Q)^{-1}P.
  \tag{I1}
$$

Subscripts on $Z$ here are triangle derivatives. The equation $\nabla_r Z_l=(Z_r+Z_l)/w$ has no angular derivative or external $Y$ in these variables. The two recovered boundary profiles are restrictions to the axes. The symmetry of the reflected diagonal data selects one incoming cone. Thus holding the canonical radiative data and $h,A$ fixed holds both profiles fixed. Varying $Y$ at fixed pulled-back data can change the original unpulled fields. The Lie derivative in (A.13) accounts for such changes in comparing variations. It supplies no extra coefficient of $Y$ in (I1).

The momentum shift near the end of p. 77 matters. There one first reconstructs the profiles and **then** inverts the shift of the momenta conjugate to the corner variables. It is the independent shifted momentum conjugate to $\xi_i$ in (A.48b) that can be varied at fixed $Q,P,h,\xi$, which need not be an unshifted surface charge. Write this canonical pair as $(\xi_i,\pi_i)$. Equations (5.1)–(5.3) only need $A,h$. All three classical functions entering the squares of (4.16), the other factors of (5.4), and the initial area expression therefore omit **both** $\xi_i$ and $\pi_i$. This assertion holds at every ordinary cosine and harmonic truncation in these labels, including when the remaining variables fluctuate. It makes no use of a linearization, a vanishing second polarization or a constant angular density.

The assertion is about the functions in a particular reconstruction. In particular it does not use (E.16). Conjugating a clock and its spectral projector together when changing boundary identifications leaves their ranks unchanged and need not leave either operator fixed.

## 2. Consequence on the incoming space

On $K_A=L^2(\mathbb R,d\xi_i)\otimes K'$ every bounded spectral effect of an operator on $K'$ tensored with identity commutes with both translations and position phases in $\xi_i$. The finite weak Weyl identity here is exact. With an arbitrary pair of test functions $g,h$ in that mode and test vectors $u,v$ in the rest, a symbol $F$ independent of that pair gives

$$
   \langle g\otimes u,Q(F)(h\otimes v)\rangle
       =\langle g,h\rangle\langle u,Q'(F)v\rangle .
   \tag{I2}
$$

Integrate the pair's Wigner factor, or Fourier transform the constant momentum dependence to the diagonal delta distribution. Use test spaces on which the remaining weak pairing is defined. The formula includes the unmodified reconstruction in §1 wherever these integrals exist.

Here are precise sufficient operator hypotheses for carrying this calculation through the clock.

* One can construct the three closed fields on $K'$ and lift them with identity on the pair. Closure from algebraic tensor products with a dense spectator test space gives exactly these lifts. To see this use an orthonormal basis in the spectator test space and first truncate the expansion in that basis in the sum of the component graph norms. Approximate the retained components on a core. This gives the same assertion for closed columns.
* Alternatively it suffices that the unitary of interest and its inverse carry each actual factor domain to itself and commute there, with spectral commutation for the self-adjoint factors. This formulation also works off the incoming space. It suffices to start directly at the closed focusing operator and the area weights.

In the second formulation the natural product domain is invariant by applying the condition to each factor in succession. Intersection domains are invariant, and a graph closure retains both directions of invariance. The positive square of a closed column is then equivariant, as are its spectral functions. Apply this to the integrated column in (4.16) or use its invariant form. For the clock itself a preserving unitary $U$ satisfies $q[U\psi]=q[\psi]$ with both values allowed to be infinite. It preserves the domain closure $M$. Uniqueness of the variational minimizer (C.13) implies commutation with the capped resolvents, or directly with $(1+D)^{-1}P_M$ for the clock $D$ on $M$. Spectral calculus on this bounded operator gives commutation with every extended finite window, since its zero eigenvalue represents $M^\perp$ and a finite threshold corresponds to an interval bounded away from zero. The same conclusion holds for weak operator limits of commuting bounded resolvents. These statements require no density of the final clock domain on the whole space.

For these lifts, $P_\ell|_{K_A}=I\otimes P'_\ell$ by the elementary commutant of one regular Weyl pair. Every nonzero $P'_\ell$ gives a countably infinite orthonormal family, for instance the Hermite functions of $\xi_i$ times a unit vector in that range. This is also immediate from a single nonzero matrix element of a one-pair compact as in §5. The equality of weak entries (I2) on its own does not impose these properties on an arbitrary extension.

## 3. Rank on any representation

Let $U,V$ be unitaries on a complex Hilbert space $\mathcal H$ such that

$$
              UV=\zeta VU,\qquad |\zeta|=1,\qquad
              \zeta^n\ne1\quad(n=1,2,\ldots).
              \tag{I3}
$$

If a projection $P$ commutes with both and has finite rank $d>0$, the restrictions are unitary matrices. Taking determinants gives $\zeta^d=1$. Thus the rank is zero or infinite. This applies equally to a nonregular representation of the Weyl relations. One can replace (I3) by a product of finitely many multiplicative commutators equal to $\zeta I$ if each factor unitary preserves and maps the range onto itself.

A version using only positive contractions is useful when the same operation need not preserve a clock. For a fixed vector $\psi$ set

$$
   \psi_{mn}=U^m V^n\psi,\qquad
   B_N(\psi)=\frac1{N^2}\sum_{0\le m,n<N}
                   |\psi_{mn}\rangle\langle\psi_{mn}|.
$$

**Theorem 1.** For (I3), $\|B_N(\psi)\|_2\to0$ in the Hilbert–Schmidt norm for every $\psi$. In particular every compact effect $K$ has

$$
   \lim_{N\to\infty}\frac1{N^2}
        \sum_{0\le m,n<N}\langle\psi_{mn},K\psi_{mn}\rangle=0 .
   \tag{I4}
$$

For a finite-rank projection of rank $d$ the absolute average is at most $\sqrt d\,\|B_N(\psi)\|_2$.

**Proof.** Conjugation by $U$ and $V$ gives two commuting unitaries on the Hilbert space of Hilbert–Schmidt operators. The scalar in (I3) cancels in conjugation. The Cesàro averages of a unitary converge strongly to the orthogonal projection onto its fixed vectors. Indeed they fix those vectors and telescope to zero on the range of $I-W$, which spans the orthogonal complement after closure for a unitary $W$. The two limiting projections commute, so the double average converges in Hilbert–Schmidt norm to the joint fixed component. Any nonzero fixed Hilbert–Schmidt operator $T$ would give a nonzero compact $T^*T$ in the same commutant. Its top spectral subspace contradicts the determinant calculation. This proves the norm limit. Cauchy–Schwarz gives the finite-rank bound, and norm approximation works for compact $K$ since $\operatorname{Tr} B_N=\|\psi\|^2$. $\square$

Only one finite window with a positive upper limit of the average in (I4) would disprove universal finiteness. For example, for unit $\psi$ if the average extended form cost of the $\psi_{mn}$ is at most $B<\infty$ along a subsequence, the average for $P_\ell$ is at least $1-B/\ell$ there whenever $\ell>B$. This is Markov's inequality on $M$ and the specified costs put the tested vectors in $M$. More generally the same argument works if at least a fixed positive fraction of the grid has individual cost at most $B$ along a subsequence. A test with no domain vectors uses $K=(1+D)^{-1}P_M$. If its average has a positive upper limit $a$, choose $\ell$ with $(1+\ell)^{-1}<a$. Then $K\le P_\ell+(1+\ell)^{-1}I$, so the same conclusion follows. Condition (I4) concerns **fixed** probes and arbitrary large powers. Relations for powers of bounded size alone would need a separate error estimate.


## 4. What produces the two unitaries?

At fixed area in the coordinate space of (4.9), use translation by $a$ and multiplication by $e^{ib\xi_i/\hbar}$. The commutator phase is $e^{\pm iab/\hbar}$. Taking $ab/(2\pi\hbar)$ irrational suffices. In a full representation **if** the canonical translations used below are admitted as global operations, the same phase follows algebraically. For this observation the translated coordinate may be any independent real coordinate $q$ with conjugate $p$ in the reference action (4.4).

Choose a smooth shift $s_q=a u(t)$ rising from zero to $a$, constant through the support of a real central source $B$ and returning to zero. All these changes have compact interior time support. Then $\Delta_s I_0=\int a p\dot u\,dt$ is the sum of early and late pulses $G_-$ and $G_+$. Equations (4.2d,e) in the reference action give

$$
 S(G_+)S(G_-)=I,\qquad S(G_+)S(B^s)S(G_-)=S(B).
 \tag{I5}
$$

For $B=\int b j(t)q(t)\,dt$ with $\int j=1$ the shifted central source gains the constant $ab$. Thus with $U=S(G_-), V=S(B)$ one gets (I3) with $\zeta=e^{iab/\hbar}$. For a central source invariant under $q$ translations the same equation gives commutation with $U$. Also shift $p$ through a plateau, choosing the early ramp with derivative $-b j$. Integration by parts gives an early pulse $B$ and a compensating late pulse in $q$. Sources supported **after** $j$ and before the compensation, invariant under $p$ shifts, commute with $V$. Arrange both early pulses before the field sources, with the $q$ plateau already constant during $j$. No outer boundary variation is used. The change of reference (C.4) preserves the algebraic conclusions if these deformations are admissible.

Consequently bounded operators generated by such invariant central sources, including their weak limits, commute with the two unitaries. For a self-adjoint field it suffices that one nonreal resolvent is so obtained. The adjoint resolvent is then included, and spectral commutation follows. Alternatively one can identify the bounded capped clock resolvents or the window directly. Agreement of formal polynomial coefficients does not replace an operator identification. In particular (C.10)–(C.11) discuss an order-by-order operation for the focusing exponential.

There is a chart difficulty with applying (I5) directly to $\xi_i$ on all of $H_\omega$. In (A.48b) $\eta_i=\xi_i/\sqrt{1+(\xi_i/b_i)^2}$ has $|\eta_i|<b_i$. In the surrounding angular chart the inverse $\xi_i$ diverges at the two endpoints. Its translation vector field in $\eta_i$ has coefficient $(1-\eta_i^2/b_i^2)^{3/2}$, which does not extend as a smooth function there. The Schwartz functions in (C.19) have very different endpoint behavior. The [finite word construction](identification_commutator.md) avoids this difficulty with the bounded sources in its equation (H1). An alternative using just the original chart is next.

## 5. Reflections and a single compact measurement

Let $R(u)$ stand for one of the represented unitaries for the rank-one reflection

$$
          I-2|u\rangle\langle u|\otimes I_{\rm rest},
          \qquad u\in\mathcal U,\quad \|u\|=1.
$$

Here $\mathcal U$ is the union of nested finite complex spans of a countable orthonormal basis of Schwartz functions for one angular oscillator. For example use Hermite functions. The strength in (C.20c) gives this reflection. On $K_A$ these are ordinary reflections. On a possibly different $\mathcal H$ suppose $R(u)$ are unitaries whose matrix elements on a dense linear subspace are common limits from finite resolutions. More precisely, each vector there has finite-resolution representatives with Gram inner products converging to the specified ones. The reflection matrices between them converge to the matrices of $R(u)$ for every fixed $u$. No product of reflections is required.

Put $E(u)=(I-R(u))/2$. Then $R(u)=R(u)^*$ by the matrix limits. Since $R(u)$ is unitary, $E(u)$ is a projection. By the finite-resolution inequalities and density,

$$
      \|E(u)-E(v)\|\le 2\|u-v\|,\qquad
      \sum_{u\in B} E(u)\le I
      \quad\text{for every finite orthonormal list }B .
      \tag{I6}
$$

**Proposition 2.** If $P$ is a finite-rank projection reducing these unitaries, then $PE(u)=0$ for all $u$ as above.

Indeed the compressed projections have integer traces on $\operatorname{ran} P$, continuous on the unit sphere of each finite span by (I6). These spheres are connected, so all ranks are equal. The sums in (I6) show that their common value must be zero. One may use a countable dense set of rays in each span, containing the basis, by the same norm estimate and extension. In particular this inference does not use an identity for the products of limiting compact probes.

The spectral consequence needs just **one** compact measurement with nonzero compression. Even commutation with each reflection can be weakened. If merely

$$
                     \operatorname{Tr}\big(PE(u)P\big)
$$

is constant on all the tested rays, it is zero for finite $P$ by (I6) alone. Positivity then gives $PE(u)=0$. For the external test of (5.32), the positive bounded weight $e^{-\widehat A/(4G_N\hbar)}$ is bounded below on $P_D$ by (5.30d). Thus $C_D E(u)$ is nonzero exactly when $P_D E(u)$ is nonzero. This is an external amplitude. Inserting the clock projector between arbitrary internal operations would change (C.22).

The [one-pair sequence test](angular_compact.md) gives a sufficient condition using bounded smooth probes for the ranges of $E(u)$ to span all of $\mathcal H$. With that condition and reducing reflections, every nonzero window on the whole space is infinite-dimensional. Neither that result nor (I3) rules out a zero window. If **every** finite window were zero, the formula $\widehat\rho_D=e^{-\widehat A/(4G_N\hbar)}/Z_{D,1}$ on it would have zero denominator. This matters for the literal collection (5.48a–c), but dimension zero still satisfies the finiteness inequality taken separately.
