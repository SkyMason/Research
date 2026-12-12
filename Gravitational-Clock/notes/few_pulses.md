# One-state comparisons with two or three angular pulses

Consider the single angular-identification oscillator and the two orthogonal isometries $S_0,S_1$ of [the copy construction](angular_copies.md), §§1–3. Its conventions are $Q=\xi_k$, $[Q,P]=iI$, with the physical momentum $\hbar P$, and the density and radial data are left unchanged. The equation numbers from the paper refer to [v4](https://arxiv.org/pdf/2611.34924v4).

We give three tests of a proposed **positive finite-dimensional** clock window on the full representation.

* Three fixed ordinary pulses already force a discrepancy greater than $1/144$ in at least one complex diagonal expectation, with a bound independent of dimension. For the third pulse just one real component is needed.
* Two fixed ordinary pulses suffice for exact matching. In dimension $n$ the discrepancy is at least $(18n^2)^{-4}$. A single pulse cannot give such an obstruction from the numerical range alone.
* The strongest version in §6 uses two fixed pulses and a fixed positive discrepancy independent of dimension. The two tests above give simpler arguments or larger tolerances.

The comparison uses only the possible tuples of individual expectation values on the **same state**. There are no measured products of the pulses, their generators, or source derivatives. Ordinary representatives for different limiting vectors need not respect their linear combinations or their mutual overlaps. We need neither a common approximating sequence nor a regular oscillator on the limiting space.

## 1. The hypothesis being tested

For an ordinary tuple $\mathbf U=(U_j)$ on the oscillator, write

$$
     \mathcal W(\mathbf U)=
     \overline{\{(\operatorname{Tr}(\rho U_j))_j:
          \rho\ge0,\ \operatorname{Tr}\rho=1\}} .
     \tag{T1}
$$

This is the closed convex hull of the joint numerical range. Arbitrary spectators and normalized pure or mixed states in an ordinary realization are allowed. For a tuple $\mathbf B=(B_j)$ on a proposed window of dimension $n>0$ set

$$
   \delta=\sup_{\|\psi\|=1}\ \inf_{z\in\mathcal W(\mathbf U)}
              \max_j|\langle\psi,B_j\psi\rangle-z_j| .
   \tag{T2}
$$

In particular $\delta=0$ follows if the indicated individual observations on each window vector can be matched to any precision in one ordinary state for that vector and tolerance. The matched state can depend on the vector, the tolerance and the resolution. It suffices to have the comparisons on a dense subset of the unit sphere of the ambient space, with the $B_j$ obtained by compression. This follows by continuity of expectations and distance to a closed set. In the proofs one needs only certain eigenvectors in the window.

The requirements on the $B_j$ will include unitarity of certain compressions. For a unitary source this follows if the window is invariant, since a finite-dimensional invariant subspace is reducing. An arbitrary compression of a unitary need not be unitary, as is important in (C.22).

## 2. The range of an isometry from one phase

Let $S^*S=I$, $X=S+S^*$, $U=e^{i\pi X/4}$ and $\Pi=SS^*$. For any normal state $\rho$ write $\langle\cdot\rangle=\operatorname{Tr}(\rho\,\cdot)$. Then

$$
 \boxed{\displaystyle
      \langle I-\Pi\rangle\le 2\sqrt{\operatorname{Var}X}
                 \le 4\sqrt{1-|\langle U\rangle|^2}.}
 \tag{T3}
$$

The first bound follows from

$$
              [X,S]=I-\Pi
$$

by subtracting $\langle X\rangle$ from $X$ and using Cauchy–Schwarz on each term, since $\|S\|=1$. For the second, on $[-2,2]$ the chord inequality

$$
                  |x-y|\le2|e^{i\pi x/4}-e^{i\pi y/4}|
$$

follows from $\sin t\ge2t/\pi$ on $[0,\pi/2]$. Square it and integrate against two independent draws from the law of $X$. In particular, if the phase expectation is within $\delta\le1$ of a complex number of modulus one then

$$
                    d=\langle I-\Pi\rangle\le4\sqrt{2\delta}.
                    \tag{T4}
$$

All ensuing estimates extend to the closure in (T1) by approximation. The commutator is used only to verify this ordinary oscillator inequality.

## 3. A bound independent of dimension

Let $X_i=S_i+S_i^*$, $U_i=e^{i\pi X_i/4}$ for $i=0,1$. The real symbols of the $X_i$ are twice the real part of the sum of the three symbols (B8) in [the copy construction](angular_copies.md), now using $g$ in place of $\arcsin(g/2)$. The proof of (B8)–(B9) there applies directly. The norm bound is $\|X_i\|\le2$.

All output intervals of $S_0$ and $S_1$ are mutually disjoint with a uniform gap. They are centered at

$$
  16k+\{3/2,23/6,37/6\},\qquad
  16k+\{15/2,59/6,73/6\}
$$

respectively, of radius $1/5$. Use a real smooth $16$-periodic $c$ with $|c|\le1$, equal to $+1$ on the former intervals, $-1$ on the latter and zero on $[-1/2,1/2]$. For example use disjoint translated smooth bumps of radius $1/3$ with flat central plateaus. Put

$$
                 V=e^{i\pi c(P)/2},\qquad C=\operatorname{Im}V .
$$

Then $C$ has norm at most one and $C S_i=(-1)^i S_i$. In particular the range of $S_i$ reduces $C$, so for any ordinary state

$$
             |\langle C\rangle-(-1)^i|
                       \le 2\langle I-S_iS_i^*\rangle .
             \tag{T5}
$$

**Three-pulse theorem.** In (T2) take $(U_0,U_1,V)$. Require the first two comparison operators $B_0,B_1$ to be unitary. The third $B_V$ can be any bounded compression. Only the imaginary part of its expectation needs to be compared. Then

$$
                   \boxed{\displaystyle \delta>1/144 .}
                   \tag{T6}
$$

Indeed if $\delta\le1$, in each member of an eigenbasis of $B_i$ the tests (T4)–(T5) imply

$$
          |\langle\psi,\operatorname{Im}B_V\,\psi\rangle-(-1)^i|
                              \le 8\sqrt{2\delta}+\delta .
$$

Average over that basis. The same normalized trace is within this error of both $+1$ and $-1$, so $1\le8\sqrt{2\delta}+\delta$. At $\delta=1/144$ the right side is strictly smaller than one. This proves (T6). In fact the ordinary comparisons can be made separately for the two pairs $(U_i,V)$ on their respective eigenbases.

## 4. Just two pulses

Fix

$$
   \gamma=(\sqrt5-1)/2,\qquad
   S=\sqrt\gamma\,S_0+\sqrt{1-\gamma}\,S_1,\qquad E=S_0 S_0^* .
$$

Orthogonality gives $S^*S=I$, $E^2=E=E^*$ and $S^* E S=\gamma I$. Write

$$
            U=e^{i\pi(S+S^*)/4},\qquad V=e^{i\pi E}=I-2E .
            \tag{T7}
$$

The first generator again uses a finite sum of the smooth symbols in §3. Although $E$ was defined by a product, it too is the Weyl quantization of a **single** smooth angular symbol, verified in §5.

**Two-pulse theorem.** With (T7), suppose $B_U,B_V$ are both unitary on the proposed window. Then

$$
           \boxed{\displaystyle \delta\ge(18n^2)^{-4}.}
           \tag{T8}
$$

For an ordinary state write $\Pi=SS^*$ and $d=\langle I-\Pi\rangle$. Since $\Pi E\Pi=\gamma\Pi$, splitting the state into its two components gives

$$
             |\langle E\rangle-\gamma|
                    \le d+\sqrt{d(1-d)}\le2\sqrt d .
                    \tag{T9}
$$

In fact the complementary diagonal error is at most $d$. For the two cross terms use Cauchy–Schwarz and $\|\Pi E(I-\Pi)\|^2=\gamma(1-\gamma)\le1/4$, obtained using $E^2=E$.

If $\delta<1$, apply (T2) to each eigenvector of $B_V$. Ordinary expectations of $V$ are real, so every eigenvalue of $B_V$ has imaginary part at most $\delta$ in modulus. The self-adjoint unitary $R=\operatorname{sign}(\operatorname{Re}B_V)$ therefore satisfies

$$
      \|R-\operatorname{Re}B_V\|\le1-\sqrt{1-\delta^2}\le\delta^2 .
$$

Let $F=(I-R)/2$. In each unit eigenvector $\psi$ of $B_U$, (T2), (T4) and (T9) yield

$$
        |\langle\psi,F\psi\rangle-\gamma|
            \le (\delta^2+\delta)/2 + 4(2\delta)^{1/4}
            \le6\delta^{1/4}.
$$

Averaging over that basis gives $|m/n-\gamma|\le6\delta^{1/4}$, where $m=\operatorname{rank} F$. But

$$
  |m/n-\gamma|=
   \frac{|m^2+mn-n^2|}{n^2(m/n+\gamma+1)}
                       \ge\frac{1}{3n^2}
$$

by irrationality and $\gamma^2+\gamma=1$. This proves (T8). At exact matching the contradiction simply says a projection on the proposed window would have irrational normalized rank.

### One pulse alone

For any one ordinary unitary its nonempty spectrum consists of approximate eigenvalues, by the spectral theorem. Each such phase therefore belongs to its closed numerical range. A scalar unitary with that phase on a one-dimensional window satisfies (T2) with zero discrepancy for this one test. This observation concerns the numerical-range criterion alone and makes no assertion that the scalar example is a gravitational representation.

## 5. The symbol of the second generator

Use the shifts and centers of (B4) in [the copy construction](angular_copies.md) with $i=0$. Abbreviate a pair $(l,k)$ by $\alpha$, so $a_\alpha=15k+1+2l+1/2$, $s_\alpha=k+l/3$, $t_\alpha=s_\alpha+a_\alpha$. Write $g_\alpha(p)=g(p-s_\alpha)$. Then

$$
  E=\sum_{\alpha,\beta}
              e^{ia_\alpha Q}\,(g_\alpha g_\beta)(P)\,e^{-ia_\beta Q}.
              \tag{T10}
$$

Only overlapping input intervals contribute. The corresponding real Weyl symbol is

$$
  e(q,p)=\sum_{\alpha,\beta} e^{i(a_\alpha-a_\beta)q}
                   (g_\alpha g_\beta)(p-(a_\alpha+a_\beta)/2) .
              \tag{T11}
$$

Indeed a single term has that midpoint kernel, and transposing the indices gives the complex conjugate. Using finite partial sums for $S_0$ and its adjoint gives strong convergence of their products by the disjoint-band estimates of (B5). For the symbols, nonzero terms have

$$
 |s_\alpha-s_\beta|\le 2/5,\qquad
 \left|p-\tfrac12(t_\alpha+t_\beta)\right|\le1/5 .
$$

The input centers form a lattice of spacing $1/3$, so the pair must be equal or nearest neighbors. The frequencies $a_\alpha-a_\beta$ are uniformly bounded. In a common cell $k$ the output midpoints belong to $16k+[3/2,37/6]$. Across adjacent cells the only midpoint is $16k+71/6$ because the adjacent input labels are $(2,k),(0,k+1)$. Thus the symbol has uniformly bounded overlap, vanishes for $|p|\le1/2$ and has all derivatives bounded. Dominated convergence against Schwartz mixed Wigner functions identifies its Weyl operator with the strong limit in (T10).

## 6. A dimension-independent bound with only two pulses

A different pair works at a single fixed precision in **every** positive finite dimension. In the preceding construction an irrational rank fraction could be approximated by rational fractions. We now test two trace identities with opposite signs.

### Three output ranges and two source symbols

Use the same $g$, $s_{lk}=k+l/3$ and radius $1/5$ as in §5, now with three copies. Put

$$
 \begin{gathered}
 a_{ilk}=23k+1+2(3i+l)+1/2,\qquad
 t_{ilk}=24k+6i+3/2+7l/3,\\
 T_i=\sum_{l=0}^2\sum_{k\in\mathbb Z}
                e^{ia_{ilk}Q}g(P-s_{lk})\qquad(i=0,1,2).
 \end{gathered}
 \tag{T12}
$$

Thus $T_i^*T_j=\delta_{ij}I$. Indeed all output centers $t_{ilk}$ have mutual separation at least $4/3$ and the squared weights add to one on the inputs. With $r=1/100$ set

$$
 \begin{aligned}
 E_i&=T_iT_i^*\quad(i=0,1), & Z&=E_0-E_1,\\
 S&=\sqrt r(T_0+T_1)+\sqrt{1-2r}\,T_2,
      &D&=I-SS^*,\\
 B&=\tfrac12 D Z D,  & X&=S+S^*+B .
 \end{aligned}
 \tag{T13}
$$

Here $S$ is an isometry, $E_0,E_1$ are orthogonal projections, and $S^*E_iS=rI$ for $i=0,1$. The two fixed pulses are

$$
                       U=e^{iX/4},\qquad V=e^{2\pi iZ/3}.
                       \tag{T14}
$$

Both $X$ and $Z$ are quantizations of single real smooth symbols as before. For the terms $T_i$ the input-output midpoints are $25k/2+3i+3/4+4l/3$. Their distance from zero is at least $3/4$. For the other terms, $S^*Z S=0$ implies

$$
     2B=Z-\sqrt r\big(S(T_0^*-T_1^*)+(T_0-T_1)S^*\big).
$$

Each product $T_iT_j^*$ is handled by (T11), allowing different output copies. The input centers must again be the same or nearest neighbors. Frequencies of these terms are uniformly bounded. In one cell $k$ the midpoints belong to $24k+[3/2,109/6]$. For inputs across adjacent cells their midpoint on the output side is $24k+95/6+3(i+j)$ up to exchanging the two indices. Its smallest distance from zero is $5/6$. These bounds leave the strip $|p|\le1/2$ free even after subtracting the interval radius. All sums have bounded overlap on the momentum line, so the strong and weak-kernel justification of §5 applies. The terms $T_i$ have the first-derivative bounds (B9) and the product terms even have all derivatives bounded.

### Two complementary estimates

For the ordinary state $\rho$ let $d=\langle D\rangle$ and $x=\langle X\rangle$. Then $|x|\le 2\sqrt{1-d}+d/2\le2$, since $\langle SS^*\rangle=1-d$ and $|B|\le D/2$. Thus $\|X\|\le2$. We have

$$
        d\le 10\sqrt{\operatorname{Var}X}
                    \le50\sqrt{1-|\langle U\rangle|^2}.
        \tag{T15}
$$

Indeed $BS=0$ yields $[X,S]=D-SB$. Since $DS^*=DX-B$, also $SB=XB-B^2$ by taking adjoints and multiplying by $B$. Consequently

$$
   D-xB+B^2=[X,S]+(X-xI)B.
$$

On $D$ the left side is at least $1/4$ by $|x|\le2$ and $\|B\|\le1/2$, and it vanishes on $I-D$. The expectation on the right has modulus at most $(2+1/2)\sqrt{\operatorname{Var}X}$ as in (T3). For $u,v\in[-2,2]$ one has $|u-v|\le5|e^{iu/4}-e^{iv/4}|$, since the ratio is at most $2/\sin(1/2)<5$. This proves (T15). As in (T9), for $i=0,1$,

$$
        |\langle E_i\rangle-r|
                    \le d+2\sqrt{r(1-r)d(1-d)}
                    \le d+\tfrac15\sqrt d .
        \tag{T16}
$$

The other estimate concerns states in the separate ranges of $E_0,E_1$. In either range $\|E_i S\|=\sqrt r$, while $E_iSS^*E_i=rE_i$. Thus

$$
 \begin{split}
       E_i B E_i&=(-1)^i(1-2r) E_i/2,\\
       (-1)^i E_i X E_i&\ge\big((1-2r)/2-2\sqrt r\big)E_i
                                  =0.29\,E_i .
 \end{split}
$$

For $H=\operatorname{Im}U=\sin(X/4)$, $\|H-X/4\|\le1/48$. Therefore

$$
                   (-1)^i E_i H E_i\ge E_i/20 .
                   \tag{T17}
$$

The term $B$ is crucial. It separates the two compressed expectations in (T17) while (T15) still forces approximate eigenvectors to concentrate in the range of $S$.

### The trace contradiction

**Uniform two-pulse theorem.** For (T14) and any unitaries $B_U,B_V$ in a common positive finite dimension, the discrepancy (T2) satisfies

$$
                          \boxed{\delta>10^{-16}.}
                          \tag{T18}
$$

This deliberately conservative constant is independent of the rank and of all other oscillators. Only the two individual expectations on eigenbases of $B_U$ and $B_V$ are needed.

Suppose instead $\delta\le10^{-16}$. Let $\lambda_0=e^{2\pi i/3}$, $\lambda_1=e^{-2\pi i/3}$, $\lambda_2=1$. Then $V$ has these phases on the ranges of $E_0,E_1,I-E_0-E_1$ respectively. The three probabilities are the affine functions

$$
            p_i(z)=\frac{1+2\operatorname{Re}(\bar\lambda_i z)}3,
                     \qquad z=\langle V\rangle .
            \tag{T19}
$$

In particular $p_0(z),p_1(z)$ are exactly $\langle E_0\rangle,\langle E_1\rangle$.

For an eigenvalue $\zeta$ of $B_V$, applying (T2) to a corresponding eigenvector gives a matched $z$ in the triangle with $|z-\zeta|\le\delta$. Then $\sum_i p_i(z)|\zeta-\lambda_i|^2=2-2\operatorname{Re}(\bar\zeta z)\le2\delta$. Thus every eigenvalue is within $\sqrt{2\delta}$ of one of the three vertices. Round to the nearest vertex, obtaining a unitary $\widetilde V$ at norm distance at most $\sqrt{2\delta}$ from $B_V$. Denote its projections at $\lambda_0,\lambda_1$ by $F_0,F_1$. For each compared unit vector $\psi$, its matching ordinary probabilities satisfy

$$
     |\langle\psi,F_i\psi\rangle-p_i(z)|
        \le\tfrac23(\sqrt{2\delta}+\delta)<10^{-8}
        \qquad(i=0,1).
        \tag{T20}
$$

Here the same affine formula applies to $\langle\psi,\widetilde V\psi\rangle$.

In an eigenbasis of $B_U$, the matched expectation of $U$ has modulus at least $1-\delta$. Equations (T15)–(T16) apply with $d\le50\sqrt{2\delta}<7.1\cdot10^{-7}$. By (T20), each diagonal entry of either $F_i$ in this basis differs from $r$ by less than $\eta=1/5000$. With $\operatorname{tr}$ the normalized trace and $H'=\operatorname{Im} B_U$, we conclude

$$
           \operatorname{tr}F_i\ge r-\eta,\qquad
           |\operatorname{tr}(F_i H')-r\operatorname{tr}H'|
                      \le\eta .                                  \tag{T21}
$$

Only diagonal entries are used since $H'$ is diagonal in this basis.

On the other hand, take an eigenbasis of $B_V$. For every member in $F_i$ the matched probability $p_i(z)$ is at least $1-10^{-8}$. In a state of mass at least $1-e$ on $E_i$, (T17) and Cauchy–Schwarz yield

$$
            (-1)^i \langle H\rangle\ge(1-e)/20-e-2\sqrt e .
$$

This uses only $\|H\|\le1$ on the remaining terms and holds also for limits in (T1). With $e=10^{-8}$ and the extra comparison error $\delta$ this is still greater than $1/25$ for $(-1)^i\langle\psi,H'\psi\rangle$. Therefore

$$
      \operatorname{tr}(F_0H')-\operatorname{tr}(F_1H')
          \ \ge\ 2(r-\eta)/25\ >\ 2\eta ,
$$

contradicting (T21). This proves (T18). The projection and multiplication calculations took place on the ordinary oscillator, and the trace calculation used only the two proposed finite-dimensional unitaries. In particular no identification of their products with ordinary products has entered.

## 7. Relation to the clock

For each generator above the symbol vanishes on $|p|\le1/2$, has bounded $p$ derivative and has $q$ derivative bounded by $C|p|$. By (B2) and (B9) the symbols extend smoothly by zero through both angular walls and have complete classical flows, with the angular chart cutoff of Appendix C.3. The ambient $H^3$ angular configuration need not carry an unbounded centering function. The ordinary operator prescriptions are bounded and self-adjoint on the original chart. Multiplying by $\hbar$ times a smooth compact time profile of integral one realizes the stated phases, with the displayed numerical strengths, under (C.7). This uses a larger symbol class than the Schwartz sources explicitly constructed in (C.19).

In the pulled-back coordinates of Appendix A.4 the reconstructed focusing data and the area factors omit this angular pair. A proof that the actual closed clock on the full GNS space respects the indicated individual source actions would imply that their compressions to a finite clock window are unitary. With this property, any of (T6), (T8) and (T18) rules out positive finite rank **if** the corresponding scalar comparisons hold. The comparison may be in any ordinary realizations with this angular oscillator, including finite resolutions with arbitrary other degrees of freedom. For (T6) and (T18) the error can even be fixed below the stated dimension-independent bounds. One must justify the relevant comparisons on the needed vectors, in particular any angular and area resolution assumptions. Neither the operator symmetry on all of $H_\omega$ nor such matching follows here just from ordinary computations in $K_A$. The results do not prove that any finite window survives.
