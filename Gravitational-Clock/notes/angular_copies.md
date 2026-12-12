# Two orthogonal copies from a finite set of bounded angular sources

This note concerns [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), especially (4.22), (5.5)–(5.7), (5.32), (5.48), (A.48), (C.7) and (F.8d). At one fixed angular-identification coordinate we construct two **finite linear combinations of source unitaries** $S_0,S_1$ satisfying

$$
             S_i^*S_j=\delta_{ij} I,\qquad i,j=0,1.
             \tag{B1}
$$

Each combination uses twelve terms, with no limiting strengths, displacements through a chart wall, products at coincident times, or infinite product of operators. The real classical symbols are smooth and bounded, extend by zero through the angular coordinate walls at finite conjugate momentum, and have complete Hamiltonian flows in the chart. The corresponding bounded Weyl generators are computed in the original coordinates of (4.9). The functions are outside the Schwartz class of (C.19). They use the bounded-generator prescription of (C.7).

Equation (B1) holds on every ordinary Schrödinger realization of this pair with arbitrary other factors. This includes the fixed-area space $K_A$. It even holds on any common limit that reproduces just the four relations on a total set. Whether the clock respects these operations on $H_\omega$ is a separate question. Sections 4–7 give explicit tests of the extension and a dimension-independent lower bound on a failure of the identities if the clock admits positive finite rank.

## 1. The angular oscillator

In the common generator labels of Appendix A.4 a single mode $\xi_i$ of $Y$ and its independent shifted conjugate momentum are absent from (I1) of [the pair analysis](identification_pair.md) and from the density in (5.1). This concerns varying the identification at fixed canonical radiative variables, $A,h$. In particular an ordinary cutoff reconstruction uses **exactly the same angular spectator pair at every angle**. This is different from a radiation spectator that depends on the evaluation point.

Use units $Q=\xi_i$, $P=-i\,d/dQ$ so the physical momentum is $\hbar P$. For classical variables write $q,p$ and use $\pi$ for the momentum of the bounded coordinate divided by $\hbar$. For $b=b_i>0$,

$$
      \eta=\frac{q}{\sqrt{1+q^2/b^2}},\qquad
      D(\eta)=\frac{d\eta}{dq}=(1-\eta^2/b^2)^{3/2},\qquad
      p=D(\eta)\pi .
      \tag{B2}
$$

One may use any fixed oscillator units and scale the conjugate variables reciprocally. In particular the choice $[Q,P]=iI$ leaves the physical coupling and Planck constant fixed. Operators in the proof are on $L^2(\mathbb R,dq)$, tensored with identities wherever needed.

## 2. Transferring momentum intervals

Let $r=1/5$ and take a real smooth $h_0$ supported in $[-r,r]$ and strictly positive on its interior. For example use $\exp[-1/(r^2-p^2)]$ there. Define

$$
         g(p)=h_0(p)\left(\sum_{s\in\mathbb Z} h_0(p-s/3)^2\right)^{-1/2}.
$$

The denominator is positive, smooth and $1/3$-periodic since $r>1/6$. Thus $0\le g\le1$ and

$$
         \sum_{l=0}^2\sum_{k\in\mathbb Z} g(p-k-c_l)^2=1,
                   \qquad c_l=l/3 .
         \tag{B3}
$$

Let $i=0,1$, $l=0,1,2$, $k\in\mathbb Z$. Write

$$
 \begin{aligned}
     n_{il}&=1+2(3i+l), & a_{ilk}&=15k+n_{il}+1/2,\\
     s_{lk}&=k+c_l,& t_{ilk}&=16k+c_l+n_{il}+1/2.
 \end{aligned}
 \tag{B4}
$$

Think of $s$ as an input center, $a$ as a shift and $t=s+a$ as an output center. For smooth complex $f$ supported in $[-r,r]$ put

$$
              W_{il}[f]=\sum_{k\in\mathbb Z}
                         e^{ia_{ilk} Q}\, f(P-s_{lk}).
              \tag{B5}
$$

The modulus of a momentum wavefunction is first weighted on the input interval, then translated by $a_{ilk}$. Intervals in this proof have radius $r$.

* For each fixed $(i,l)$ the input intervals are disjoint, with spacing one.
* All output intervals, for all three indices, are disjoint. In one period of length 16 the centers are $3/2,23/6,37/6,15/2,59/6,73/6$. The smallest circular gap is $4/3$.
* At each fixed $(i,l)$ the input and output sets are disjoint, since their centers differ by $1/2$ modulo one, greater than $2r$. This last property is only used within one fixed pair of indices.

It follows that the series converges strongly, with norm at most $\|f\|_\infty$, using disjoint outputs and the sum of squared input norms. The adjoint series converges by the reverse argument. Each $W_{il}[f]$ has square zero and maps its whole input band into the disjoint output band. Define

$$
                         S_i=\sum_{l=0}^2 W_{il}[g].
$$

All cross terms in $S_i^* S_j$ with different output intervals vanish. The diagonal terms give (B3). This proves (B1) without any condition on the momentum distribution. We use no assertion that the two ranges exhaust the whole space.

## 3. Realizing each copy by fixed bounded pulses

The countable sum in (B5) is a formula for one generator's kernel. To realize $S_i$ by finitely many operations set

$$
 \begin{aligned}
       u(p)&=\arcsin(g(p)/2),\qquad T=W_{il}[u],\\
       X_{il}&=T+T^*,\qquad Y_{il}=-i(T-T^*).
 \end{aligned}
 \tag{B6}
$$

On each pair of input and output intervals, identify the latter by translation with the former. In this two-component space $X_{il}$ and $Y_{il}$ are multiplication by $u$ times two off-diagonal Pauli matrices. Both vanish off the paired subspaces and have norm at most $\pi/6$. Their odd powers or this matrix description give

$$
 \begin{aligned}
       W_{il}[g]&=\sin X_{il}+i\sin Y_{il}\\
          &=\frac{e^{iX_{il}}-e^{-iX_{il}}}{2i}
                       +\frac{e^{iY_{il}}-e^{-iY_{il}}}{2}.
 \end{aligned}
 \tag{B7}
$$

Indeed the sum maps the input to the output with coefficient $2\sin u=g$ and has zero reverse coefficient. Thus both copies use **twelve fixed real generators in total**, each at two signs of the strength. The coefficients in each $S_i$ have absolute sum six. The linear combinations are allowed as elements of the linear span of source words in §4.1. No claim is made that a single copy is itself a unitary.

### The symbols and their extensions

In midpoint Weyl ordering the symbol of $T$ is

$$
 \begin{aligned}
       z_{il}(q,p)&=\sum_{k\in\mathbb Z}e^{ia_{ilk}q}u(p-m_{ilk}),\\
       m_{ilk}&=(s_{lk}+t_{ilk})/2
                 =17k/2+c_l+n_{il}/2+1/4.
 \end{aligned}
 \tag{B8}
$$

To see the half-shift, insert the factor $e^{ia q_{\rm out}}$ into the Fourier kernel of $u(P-s)$. At the midpoint it gives $e^{ia q}$, with the remaining half-phase translating the momentum symbol by $a/2$. For the sums, at most one summand is nonzero at each $(q,p)$ for fixed $i,l$. Pair the uniformly bounded partial sums against Schwartz mixed Wigner densities and use dominated convergence and the strong convergence in (B5). This identifies the bounded extension of the Weyl operator. The real symbols for the two generators are $2\operatorname{Re}z_{il}$ and $2\operatorname{Im}z_{il}$.

These smooth functions vanish identically for $|p|\le1/2$. Indeed for $k\ge0$ the smallest center is $3/4$, and for $k\le-1$ the largest is $-25/12$. Subtracting the radius leaves a strict gap. This is the reason for the interval placement. Whenever a summand is present, $|a_{ilk}|\le C|p|$, since the affine centers grow linearly with $k$ and $|p|>1/2$. We therefore have uniform bounds

$$
       |z_{il}|+|\partial_p z_{il}|\le C,\qquad
       |\partial_q z_{il}|\le C |p|.
       \tag{B9}
$$

In particular (B8) is a single smooth symbol, independent of any mode count. Its support extends to arbitrarily high momentum. Derivatives with respect to $q$ need not be uniformly bounded.

Under (B2) and at any bounded $\pi$, the symbols vanish in neighborhoods of $\eta=\pm b$, uniformly for $\pi$ in that bounded set. Thus extension by zero through both walls is smooth to all orders. The Hamiltonian flow is complete. In the bounded chart the chain rule gives

$$
     |\partial_\pi z_{il}|\le C,\qquad
     |\partial_\eta z_{il}|
       \le D^{-1} C|p|+C |D'(\eta)\pi|
       \le C'|\pi|.
$$

Outside the walls the extension is zero. Momentum grows at most exponentially in elapsed time, and position velocity is bounded. Uniqueness at a stationary boundary point prevents crossing it. In the original unbounded variables (B9) gives the same completeness directly. For the rest of the angular chart one may multiply by a smooth position cutoff supported in the chart and one on a neighborhood of the Gaussian box of (A.48b), as in (C.19). Only this coordinate moves among the positions. The other momenta change by the integral of a bounded function times the position derivatives of the cutoff. A smooth cutoff in squared $H^3$ norm has smooth variational derivatives on smooth data by integration by parts, bounded along each such finite orbit. The symbol may then be extended by zero outside the chart. These are classical statements about admissibility. The quantum calculation uses $(q,p)$ throughout, so no coordinate-invariance premise such as (7.3) is used.

For a smooth compact time pulse $j(t)$ of integral one and the prescribed sign, (C.7) gives the exponential of the corresponding bounded fixed generator, with $\hbar$ absorbed into the strength. On the Gaussian chart the surrounding cutoff is identically one. The generators act on a single angular pair and do not change $Q^\alpha,P_\alpha,h,A$. The deformation in the reference action is in canonical variables with the same boundary data, subject to the source class used in the theory. Equations (C.19b,c) explain the change to the interacting algebra. Identifying the indicated pulses after arbitrary preparations in the full representation is a further test, considered next.


## 4. Which identities need to pass to the represented space?

Use the same source expressions (B7) in a representation of the full algebra. Keep the symbols fixed, including all strengths. Denote the resulting bounded linear combinations by $S_i$ again, without yet assuming (B1). Put

$$
                    D_{ij}=S_i^*S_j-\delta_{ij}I .
$$

There are several ways to test the identities.

**A null-amplitude test.** For any total family of preparation words $a$, the following condition suffices, with $v_a=\pi_\omega(a)\Omega_A$ in (4.27),

$$
                   \sum_{i,j=0}^1\langle v_a,D_{ij}^*D_{ij}v_a\rangle=0.
                   \tag{B10}
$$

Every summand is a squared norm. Thus (B1) follows on a total set and then everywhere by boundedness. The left side is one finite combination of ordinary source overlaps for each $a$. When the final angular operations act by the ordinary pair on the right side of (4.22) or (F.8d), this combination is exactly zero at every resolution containing the pair, even after an arbitrary earlier operation. The identity holds for each other factor, hence also under a common positive averaging over area. No convergence of individual high-frequency corrections is needed to calculate this zero. Its transfer to the same words in $\omega$ is needed. In particular an unspecified tolerance on different matrix entries need not preserve a cancellation.

**A clock test.** Suppose (B1) holds and $P=P_D$ projects to the fixed interval in (5.7). If $S_i$ sends $\operatorname{ran} P$ into itself for both $i$, any unit vector there produces two orthogonal unit vectors there, and repeating the construction produces $2^k$ orthonormal vectors there for every $k$. Only $S_i^*S_j=\delta_{ij}I$ **on the window** is needed in this argument. One may replace this premise by the four tests $P D_{ij}P=0$. Equivalently it suffices to test the Gram entries on the window. Invariance under the single-source unitaries and their adjoints in (B7) suffices for the mapping property. The [operator hypotheses](identification_pair.md), §2, explain why natural spectator lifts of the factors or common weak limits of their commuting bounded clock resolvents give this invariance.

**Even one preparation.** Suppose $P\psi\ne0$, $P$ commutes with $S_i$, and (B10) holds on the vectors $v_a=S_\alpha\psi$ for all words $\alpha$ of length at most $k-1$, including the empty word. Products are $S_\alpha=S_{\alpha_1}\cdots S_{\alpha_j}$. Commutation also holds with adjoints, hence $D_{ij} S_\alpha P\psi=0$ on those same words. Consecutive use of these identities in inner products, starting at the leftmost letters, gives $2^k$ orthogonal descendants of equal norm $\|P\psi\|$. A proposed finite rank $d\ge1$ thus fails already at $k=\lfloor\log_2 d\rfloor+1$. No cyclicity of the reducing algebra on the window is required.

## 5. A uniform test with one normalized state

Take arbitrary bounded $S_i$ as in §4. On any nonzero finite-rank $P$ put $\rho=P/\operatorname{rank}P$, $\Phi(T)=\operatorname{Tr}(\rho T)$ and

$$
         B=\sum_{i=0}^1 S_iS_i^*,\qquad
         L=\sum_{i=0}^1 \Phi(S_i^*S_i-S_i S_i^*).
$$

In fact the following bound works for **any** positive trace-class $\rho$ of trace one,

$$
       \boxed{\quad
       L\ \ge\ 1+\sum_i \Phi(D_{ii})-\Phi(B^2-B).
       \quad}
       \tag{B11}
$$

Indeed $B=I+(B^2-B)-(I-B)^2$. In the ordinary model $D_{ii}=0$ and $B$ is a projection by (B1). Thus $L\ge1$ uniformly over all states, including all entangled preparations with the rest of the modes. For this single-state test there is no need for (B10). A lower bound greater than zero on $L$ suffices.

If $P$ reduces both $S_i$ and $\rho=P/d$, finite cyclicity gives $L=0$. With the same reduction this holds for any $\rho$ supported on $P$ commuting with both compressed operations. Dropping reduction while retaining the support and commutation conditions, (C.22) gives the exact identity

$$
 \begin{aligned}
 L=\sum_i\big(&\|(I-P)S_i\rho^{1/2}\|_2^2\\
              &-\|(I-P)S_i^*\rho^{1/2}\|_2^2\big)
 \end{aligned}
 \tag{B12}
$$

where $\|\cdot\|_2$ denotes Hilbert–Schmidt norm. Expand each trace by $P+(I-P)$ and cancel only the terms on the window. The support and compressed commutation assumptions include the hypothetical normalized thermal state in (5.48a) if the compressed $S_i$ commute with area. For $\rho=P/d$ they are automatic.

In particular, for $P\ne0$ finite and the exact ordinary relations, at least one $S_i$ ejects mean squared norm at least $1/2$ from the uniform state on $P$. More generally if the two individual defects $|\Phi(D_{ii})|$ are at most $a$ and $|\Phi(B^2-B)|\le b$, this lower bound is $(1-2a-b)/2$. If the window reduces the operations then $2a+b\ge1$. The discrepancy cannot go to zero merely because a sequence of finite dimensions tends to infinity. Equation (B11) uses a finite list of products of at most four angular unitaries at a time.

An equivalent use of the test under a finite-rank hypothesis is on the right marginal of the normalized vector corresponding to $C_D$ in (5.32). Its density is $C_D^*C_D/\|C_D\|_2^2$ on the input, with the conjugate-space convention on the second leg. This equals the weight in (5.48a) under (5.30)–(5.32). If this state matches the single ordinary angular inequality $L>0$ and the window and area commute with the indicated operations, positive finite rank is impossible. Neither fixed-vector gluing nor the mere existence of a trace of a finite-dimensional compression establishes this extra match.

## 6. A test without any commutation assumption

Let $u$ be any fixed preparation, and $u_n=S_0^n S_1 u$, $n\ge0$. In the ordinary model

$$
               \langle u_n,u_m\rangle=\delta_{nm}\|u\|^2 .
               \tag{B13}
$$

For $n<m$ a factor $S_1^*S_0$ remains after cancellation. Suppose this Gram law holds for these preparations in the physical representation. If $C$ is compact, $\|C u_n\|\to0$ by weak convergence to zero. For $C=C_D$ with (5.32) and $\operatorname{rank}P=d<\infty$, Bessel's inequality and $C_D^*C_D\le P_D$ by nonnegative area give

$$
                 \sum_{n=0}^{N-1}\|C_D u_n\|^2
                          \le d\,\|u\|^2 .
                 \tag{B14}
$$

Consequently even one fixed preparation with a positive upper limit of these individual probabilities disproves compactness. This formulation requires no pulse to preserve the physical window.

For example, in any ordinary calculation with clock effects acting as identity on the pair, the $n$th probability in (B14) is exactly the original $\|C_D u\|^2$ for every $n$. This remains true for an arbitrary nonnegative focusing prescription on the remaining variables, even if its form domain is nondense. A nonzero limit of the original probability, (B13) and matching of each of these diagonal probabilities separately suffice. One takes the limit for fixed $n$ before using many values of $n$. Only a single external clock filter occurs on each ket. No internal identity in a source word has been replaced by a clock projection.

## 7. Scope for (5.48c)

* Equations (A.43)–(A.48) and (5.1)–(5.5) give the classical omission in fixed labels. The finite Weyl kernel on the chosen pair, including all the real bounded pulses above, is unambiguous. The copy rule and (B11) on that representation are exact mathematical results. They do not depend on a conjectured distribution of focusing or a perturbation series.
* On $K_A$ the prescribed Gaussian gives a regular pair. For a clock constructed by spectral operations on the other factors, a single accepted vector suffices. Conversely, trivial domain for the incoming form is still possible at this stage of the argument. Equation (C.14) explicitly allows loss of norm.
* On $H_\omega$ there is real support in §7.1 and (F.8d) for testing ordered products and adjoints. The passage from a specified state of the quadratic algebra to another reference action in (C.6) is an isomorphism with pullback of the state. It does not specify that starting state on every history. The discussion surrounding (4.27) asks for agreement on the incoming subalgebra and reflected radiative overlaps to the resolution of the preparation. A general pure extension of an incoming state does not preserve every operator identity of its representation on the incoming cyclic subspace. The bounded evolution formula (C.7) is given on $K_A$. Additional work is required to establish the null transfers or the stated single-state comparisons after the full set of earlier histories.
* The second open identification is with the closed physical clock, including domains or directly its bounded filters. In particular (C.14) is a limit in focusing cap for a specified family. It says nothing by itself about the convergence of the mode cutoffs to that family. A [two-pulse estimate](angular_gap.md) bounds the mismatch even if one works solely with individual angular unitaries.

If the copy and clock tests hold, a **nonzero** finite-dimensional $H_D$ is impossible. This excludes a positive finite partition sum under (5.30) and (5.32). Zero dimension satisfies the bare inequality $\dim H_D<\infty$, while it makes the normalization in (5.48a) undefined. These are distinct assertions. A proof for the original nonlinear theory still needs to determine which identities and which nonvanishing statement are valid.
