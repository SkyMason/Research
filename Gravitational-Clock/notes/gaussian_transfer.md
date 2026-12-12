# Transferring a reading between real Gaussian width choices

This supplements [the Gaussian sector construction](gaussian_sectors.md), §4. We give three variants of the test for a **common** clock.

* Each changed radial-zero width may be the same for every magnetic index of an angular degree. The mixture of the resulting momentum laws can be arbitrarily close to the original law in total variation, even though almost every pair of choices gives orthogonal sectors.
* One-sided tests suffice. At finite resolution we can compare bounded heat operators of the ordered focus on a dense list of vectors, without convergence of spectral projections or convergence in norm on the additional sectors.
* Alternatively a common countable presentation of a closed operator suffices. A core can be verified in just the original representation if the additional representations satisfy the indicated weak identities. This route does not involve an exchange of resolution and focusing limits.

We use the hypotheses on the finite canonical operations and the **additional histories in an enlarged space** in [the history test](incoming_admissibility.md), §1 and (IA2). None of these results places all the histories on the single incoming Fock space. Nor do we assume that the classical omission of one position coordinate determines an unbounded quantum domain.

## 1. Simultaneous changes within each multiplet

In the second-polarization radial-zero channel use standardized momenta $p_i$ of vacuum density $\pi^{-1/2}e^{-p_i^2}$. Denote their joint law by $\mu_0$. Leave any fixed initial set of angular degrees unchanged. For degrees $l\ge l_0\ge1$ put

$$
         m_l=2l+1,\qquad b_l=\frac{c}{l+1},\qquad 0<c\le1/2 .
$$

Independently choose fair signs $\sigma_l=\pm1$. On **all** $m_l$ sites of degree $l$ use the real momentum wavefunction in (GS1) with

$$
                    \tau_l^2=1+\sigma_l b_l .                       \tag{GT1}
$$

Use the same formula also for $\tau_l>1$. Both widths and reciprocal widths stay in compact positive intervals, so the preparation in §1 of the Gaussian sector construction applies. It uses the original widths in the coordinates of the pulses. The output has the prescribed widths. The product at each degree is invariant under orthogonal changes of the real harmonic basis there. This construction still permits variation **between** degrees at radial index zero. It does not require any change at positive radial frequency.

Write $\mu_\sigma$ for the new product momentum law, $\mathbb P$ for the sign law and $\nu_c=\int\mu_\sigma\,d\mathbb P(\sigma)$. Then

$$
           \nu_c\sim\mu_0,\qquad
           \left\|\frac{d\nu_c}{d\mu_0}-1\right\|_{L^2(\mu_0)}
                          \le C c^2 .                               \tag{GT2}
$$

Indeed the one-site density ratio at squared width $1+s$ is

$$
    h_s(p)=(1+s)^{-1/2}\exp\!\left(\frac{s p^2}{1+s}\right),\qquad
    \int h_sh_t\,d\mu_{0,i}=(1-st)^{-1/2}.
$$

The second moment of the sign-averaged density $Z_l$ on degree $l$ is

$$
       \tfrac12\big[(1-b_l^2)^{-m_l/2}+(1+b_l^2)^{-m_l/2}\big]
                      =1+O(m_l^2 b_l^4).
$$

This follows by Taylor's formula with bounded $m_l b_l^2$. The sum of the errors is $O(c^4)$. The products of the independent mean-one $Z_l$ therefore converge in $L^2$ by the martingale bound, with limiting variance at most $\exp(C c^4)-1$. Cylinder tests identify the density. Also $\sum_l(Z_l-1)$ converges almost surely by the summable variances and $\sum_l(Z_l-1)^2<\infty$ almost surely. All factors are positive, so expansion of the logarithm outside a finite prefix proves strict positivity of the limiting density.

For two choices at opposite signs the one-site vacuum overlap is $(1-b_l^2)^{1/4}$ by Gaussian integration. Thus the finite-Weyl cyclic spaces are orthogonal if

$$
                 \sum_{\sigma_l\ne\sigma'_l} m_l b_l^2=\infty .
                                                                    \tag{GT3}
$$

For clarity, on any finite block beyond the labels of two tested Weyl products, take the projection onto the first choice of product vector on that block. The two cyclic spaces reduce the finite Weyls there. The projection is available on their closed joint span by the ordinary finite Schrödinger calculus, or by a common bounded strong approximation of that projection by finite Weyl combinations in the Schrödinger representation. In the first space it fixes the tested unit vector. In the second the norm after projection is the product of the indicated overlaps. Enlarging the block proves zero inner product, then density gives the claim. This does not assume an infinite product representation on the full space.

For each fixed $\sigma'$ the sum in (GT3) diverges almost surely. Its expectation diverges and its centered independent summands have summable variances. Failure of (GT3) defines an equivalence relation by the triangle inequality for weighted symmetric difference. Every class is null. Hence any positive-measure set contains uncountably many pairwise orthogonal choices, by selecting representatives of the distinct classes. The same argument works with a fixed finite-label input on unchanged sites and the original vacuum elsewhere.

## 2. A one-sided scalar criterion

Let $C$ be a common positive contraction on the ambient Hilbert space. Let $s_\sigma=\langle\zeta_\sigma,C\zeta_\sigma\rangle$ on the unit preparations just described, possibly with the same finite input on the unchanged sites. We also use $s_0$ for the original response. For common Borel $0\le f_{m,n}(p)\le1$ define

$$
           h(\mu)=\limsup_m\limsup_n\int f_{m,n}\,d\mu .
$$

A single limit index is allowed. Suppose

$$
               h(\mu_0)>0,\qquad
               s_\sigma\ge h(\mu_\sigma)
                        \quad\text{for almost every }\sigma .       \tag{GT4}
$$

No measurability of the family of physical vectors or of $s_\sigma$ is required. The conclusion is that the closure of the range of $C$ is nonseparable. More quantitatively, for any $t\ge0$ with

$$
                   t<h(\mu_0)-\|\nu_c-\mu_0\|_{\rm TV},             \tag{GT5}
$$

where total variation is the supremum of the absolute difference on events, uncountably many orthogonal unit vectors have $s_\sigma>t$.

Indeed the prelimit probabilities are measurable in $\sigma$ by the product kernel, first on cylinders and then on Borel sets by the monotone class theorem. Twice applying reverse Fatou for bounded functions gives

$$
       \int h(\mu_\sigma)\,d\mathbb P(\sigma)
             \ \ge\ h(\nu_c)\ \ge\
                       h(\mu_0)-\|\nu_c-\mu_0\|_{\rm TV}.             \tag{GT6}
$$

Even if the last bound is negative, $h(\nu_c)>0$ by equivalence. For example, if $\int f\,d\mu_0\ge b>0$ for any of the tests, take $u>0$ so that $\mu_0\{d\nu_c/d\mu_0<u\}<b/2$. Then $\int f\,d\nu_c\ge ub/2$, uniformly in the indices. Apply this with $b<h(\mu_0)$. Thus some positive-measure family has strictly positive response, and (GT5) gives the specified stronger threshold when available. Use (GT3) and (IA12) for the projection onto the closure of the range. The argument applies equally to the sparse family in (GS4), using its mixture and its corresponding null classes.

For the clock let $C=L(L+\mathcal T)^{-1}P_{\mathcal M}$, $L>0$, with the zero extension in [v4](https://arxiv.org/pdf/2611.34924v4), (C.14). Then

$$
                 C\le P_R+\frac{L}{L+R}(I-P_R),\qquad
                 P_R=1_{[0,R]}(\mathcal T)P_{\mathcal M}.
                                                                    \tag{GT7}
$$

Consequently (GT5) with $t=L/(L+R)$ forces nonseparable range for this **specified** window. Even without (GT5), (GT4) forces nonseparable range at some finite integer threshold, since their ranges together span a dense subspace of $\mathcal M$.

One useful consequence assumes (GT4) with $h(\mu_0)\ge s_0$ for every fixed finite-label unit input having $s_0>0$, and arbitrarily small $c$ with the changed degrees starting beyond its support. If $K_A\cap\operatorname{ran}P_{R_0}\ne\{0\}$, then every $R>R_0$ gives a projection of nonseparable range. Approximate a unit vector of this kind by finite-label unit inputs within $K_A$. Its response is at least $L/(L+R_0)>L/(L+R)$, so a fixed approximation retains a strict margin, and (GT2) gives (GT5) for small $c$. In (5.6) the reduction of $K_A$ supplies the stated window condition whenever $P_{R_0}K_A\ne0$.

## 3. Testing the ordered focus in only one direction of comparison

Here are concrete hypotheses giving (GT4) for (GT7). They distinguish a prelimit of the ordered quantum focus from a cap on a classical symbol. In each sector under consideration, use an incoming Hilbert space $K$ and the lifted space $\mathcal G=L^2(d\Omega\,dv;K)$ with $\epsilon\le v\le1$. Write

$$
   \Delta=1-\epsilon,\qquad J u=(\rho_y u)_{y,v},\quad
   J^*J=\Delta A I,\qquad B=J a^{-1/2},\qquad a=\int\rho_y\,d\Omega .
$$

Thus $a$ is bounded positive with trivial kernel. Assume $X\ge0$ self-adjoint on $\mathcal G$ represents the ordered focus, using the direct integral in $(y,v)$ for (5.5). Put

$$
       q[u]=\|e^{X/2}Bu\|^2,\qquad
       s=\sup_u\{2\operatorname{Re}\langle\zeta,u\rangle
                              -\|u\|^2-q[u]/L\}.                    \tag{GT8}
$$

The cost is infinite outside the column domain. The column is closed since $B$ is closed and $e^{-X/2}$ is a bounded inverse on the range of $e^{X/2}$. The supremum is the response in (GT7), by completing the square on the closure of the domain as in (C.13)–(C.15). We require the resulting scalar response in each tested sector to be the ambient one, or a lower bound for it on the additional sectors. For example equality holds on reducing copies with the displayed clock forms.

Use prelimit data $J_n,a_n,X_n$ of the same type at resolution $n$. For the fixed cap $m$ put $X_{m,n}=\min(X_n,m)$, $X_m=\min(X,m)$, and denote the capped costs and responses by $q_{m,n},q_m,s_{m,n},s_m$. Assume the $s_{m,n}$ are the common scalar integrals in §2. This occurs for instance for an identical finite-mode effect in every sector acting diagonally in the changed momenta with all remaining inputs fixed.

**Original sector.** Suppose $J_n\to J$ and $a_n^{1/2}\to a^{1/2}$ strongly. For one $u$ with $q[u]<\infty$ and $\langle\zeta,u\rangle\ne0$, put $w=a^{-1/2}u$. Require at each positive integer $m$

$$
       \liminf_n\langle Jw,e^{X_{m,n}}Jw\rangle
                          \le \langle Jw,e^{X_m}Jw\rangle .          \tag{GT9}
$$

Take $u_n=a_n^{1/2}w\to u$. Replacing $Jw$ by $J_n w$ on the left costs $o(1)$ at fixed $m$. Hence $\limsup_n s_{m,n}$ is bounded below by the trial value in (GT8) with $q_m$, and even with $q$. Multiplying $u$ by one small scalar with the right phase makes this lower bound strictly positive uniformly in $m$. If (GT9) holds for the actual maximizer of (GT8), then $h(\mu_0)\ge s_0$.

**Additional sectors.** Assume $J_n,J_n^*,a_n^{1/2}$ converge strongly to their indicated limits, and for each $m$ require on a dense set of $g\in\mathcal G$

$$
          \limsup_n\langle g,e^{-X_{m,n}}g\rangle
                                 \le\langle g,e^{-X_m}g\rangle .    \tag{GT10}
$$

The tests can depend on the sector. By contractivity they extend to all $g$. The hypotheses here and the ambient comparison need hold only for almost every choice. They give

$$
        q_m[u]\le\liminf_n q_{m,n}[u_n]\quad(u_n\rightharpoonup u),
                \qquad \limsup_n s_{m,n}\le s_m.                   \tag{GT11}
$$

Indeed take a subsequence with bounded costs achieving a finite lower limit. Then $w_n=a_n^{-1/2}u_n$ is bounded by $J_n^*J_n=\Delta A I$ and positivity. Passing to a weakly converging subsequence gives $u=a^{1/2}w$ for its limit $w$, and $J_n w_n\rightharpoonup Jw=Bu$. Use the identity

$$
   \|e^{Y/2}z\|^2=
       \sup_{g\in\mathcal G}
          \{2\operatorname{Re}\langle g,z\rangle
                                     -\langle g,e^{-Y}g\rangle\}
$$

for $Y\ge0$. It follows by completing the square on bounded spectral intervals and exhaustion, with $+\infty$ permitted. Testing each fixed $g$ and using (GT10) proves the first assertion. For the second take the maximizing resolvent vectors along a subsequence approaching the upper limit. They have norm at most one and cost at most $L/4$ as in (C.15). Pass to a weakly convergent subsequence and apply the first assertion and weak lower semicontinuity of the norm. Finally $s_m\to s$ by (C.14), which gives (GT4).

These $J_n$ assumptions allow varying area cutoffs. In the Gaussian position representation of (5.1)–(5.3), almost sure uniform convergence of the cutoff $h_n$ to $h$ gives convergence of the functions $\rho_{n,\cdot}$ in angular $L^2$ at each such configuration. Their norms there equal $\sqrt A$. Thus $J_n,J_n^*$ converge strongly by dominated convergence and Cauchy–Schwarz in $(y,v)$, and $a_n^{1/2}$ does also by $a_n\le\sqrt{4\pi A}$. No uniform lower bound on $a_n$ is needed.

The additional-sector argument also works with a single growing-cap sequence or uncapped data. Use (GT10) directly with the corresponding $X_n$ and $X$ in place of the fixed caps. The original sector then needs a positive trial lower bound on the responses along that sequence. The fixed-cap replacement $Jw\mapsto J_n w$ in (GT9) is not automatic for unbounded exponentials.

## 4. A countable graph presentation with no resolution limit

There is another sufficient test, using actual rather than approximating fields. In each of the Gaussian cyclic spaces identify

$$
       K_\mu=L^2(\mu;\mathcal H),\qquad
       \mathcal G_\mu=L^2(\mu;\mathcal H_1),\qquad
       \mathcal H_1=L^2(d\Omega\,dv;\mathcal H).
$$

Here $p$ labels the changed momenta, $\mu=\mu_0$ or $\mu_\sigma$, and the remaining separable Hilbert space $\mathcal H$ is the same in every copy. In particular all designated product vectors are represented by the same constant unit vector of $\mathcal H$. A finite input on unchanged labels can also be taken constant in $p$. The area operators $J,a^{1/2}$ act on the remaining variables. More generally they can be common measurable bounded fields of $p$ with the properties in §3.

Let $X_\mu$ be the actual nonnegative self-adjoint focus on $\mathcal G_\mu$. Suppose given countably many bounded Borel sections $u_j,v_j$ of $\mathcal H_1$ over the momentum coordinates. Let $\chi$ run through the countable finite-coordinate characters $\exp(i t\cdot p)$ with rational entries of $t$, including the constant one. Require the following.

1. At $\mu_0$ the pairs $(\chi u_j,\chi v_j)$ belong to the graph of $X_{\mu_0}$, and their linear span is a graph core.
2. For almost every $\sigma$, at $\mu=\mu_\sigma$ require the weak identities (GT12) for all those pairs and for $g$ ranging over a graph core of $X_\mu$.

$$
                   \langle X_\mu g,\chi u_j\rangle
                             =\langle g,\chi v_j\rangle .           \tag{GT12}
$$

The cores for $g$ can differ from one sector to another. Equivalently the indicated pairs are contained in the actual graph there, by self-adjointness. No totality of their span is imposed there. Boundedness of the sections only simplifies integrability. For unbounded data one may instead specify the tests for both entries multiplied by the same positive measurable scalar making the resulting pairs bounded.

**Claim.** For almost every $\sigma$ the graph in condition 2 is forced by condition 1 and (GT12). Its resolvent and the clock resolvent of (GT8) are common measurable operator fields in $p$. In particular, assume the corresponding window probabilities on the copies agree with the ambient probabilities for one fixed threshold. Then (GS4) holds with one fixed $f$ whenever the original probability is positive. It suffices that the additional-sector probabilities dominate the copy probabilities, by (GT4). The same statements apply to the resolvent probabilities.

To prove the claim, let $F(p)$ be the closed linear span of the pairs $(u_j(p),v_j(p))$ in $\mathcal H_1\oplus\mathcal H_1$. Its orthogonal projection $P(p)$ is measurable by Gram–Schmidt, inserting a zero vector whenever the next residual vanishes. For each $\mu$ the closed linear span of the test pairs equals the space of square-integrable sections taking values in $F(p)$. Indeed a section orthogonal to the tests has pointwise inner products with each pair giving $L^1(\mu)$ densities whose finite-dimensional Fourier transforms vanish at rational frequencies. Continuity, Fourier uniqueness on each finite list and uniqueness from cylinder sets make these densities zero. Taking the countable intersection of the resulting full-measure sets proves the assertion by orthogonal complements.

For the unitary $U(x,y)=(-y,x)$, the orthogonal complement of a self-adjoint graph is its image under $U$. Thus condition 1 implies

$$
                         I-P(p)=U P(p)U^*
                               \qquad(\mu_0\text{-almost surely}). \tag{GT13}
$$

This follows as an equality of measurable fields by testing the equality of multiplication operators on a countable dense set of constant sections. The exceptional set is also null for $\mu_\sigma$ for almost every $\sigma$, by $\nu_c\ll\mu_0$. In any such sector let $F_\mu$ denote the closed test span and $G_\mu$ the actual graph. Then $F_\mu\subset G_\mu$, $F_\mu^\perp=U F_\mu$ and $G_\mu^\perp=U G_\mu$. Taking orthogonal complements and applying $U$ to the inclusion gives equality. This step avoids assuming that a core at the original width is automatically a core for an individually singular law.

The upper-left block of $P$ now acts as $(I+X_\mu^2)^{-1}$ on each such space by the formula for projection onto a graph. Thus $H_\mu=e^{-X_\mu/2}$ is a common bounded measurable field as well. Apply to that block the continuous function $\exp(-\sqrt{t^{-1}-1}/2)$ on $0<t\le1$, extended by zero at zero. Ordinary polynomial approximation suffices.

For clarity, the remaining unbounded area and exponential factors in the clock do not require another core assumption. With $\gamma=(\Delta A)^{-1}$ the graph of $D_\mu=e^{X_\mu/2}J a^{-1/2}$ consists exactly of

$$
        (u,w):\qquad
           u=a^{1/2}\gamma J^* H_\mu w,\qquad
                  (I-\gamma JJ^*)H_\mu w=0 .                       \tag{GT14}
$$

Indeed $H_\mu w=J a^{-1/2}u$ for every graph pair. Conversely the two bounded equations give $u=a^{1/2}z$ and $H_\mu w=Jz$ with $z=\gamma J^*H_\mu w$, so both unbounded domains and the required image follow. Replacing $w$ by $\sqrt L\,w$ in (GT14) gives the graph for $D_\mu/\sqrt L$. Its projection is again a common measurable field. Stack the two bounded equations into one operator $E$ and take the strong limit of $(I+n E^*E)^{-1}$ to project onto its kernel. These constructions are pointwise on the separable fibers.

The upper-left block of this last projection is exactly $C$ of (GT7) on the copy, by minimization of $\|u-\zeta\|^2+q[u]/L$ as in (GT8). This works for a nondense column domain. The finite-window effect in the copy is the spectral projection of this block on $[L/(L+R),1]$, so the zero extension causes no spurious acceptance. Taking the matrix element of either field at the constant unit test vector of $\mathcal H$ gives the required common measurable $f(p)\in[0,1]$. A Borel version suffices because the exceptional $\mu_0$-null sets are null for almost every additional law. This proves the claim.

In fact under this presentation a nonzero finite window on the original copy already has infinite rank on that copy. Its projection commutes with all multipliers in the changed momenta, which have a nonatomic joint law. Splitting the support of a nonzero accepted vector into disjoint positive-mass subsets gives orthogonal accepted vectors. The comparison across sectors adds **nonseparability**, with an enlargement and the specified ambient identification.

## 5. Status of the tests

The formulas (5.1)–(5.5) give the area normalization and the ordered column used above. The fixed-realization raising of the cap in (C.12)–(C.15) is exactly the last scalar limit in (GT11). It does not compare different resolutions. The one-sided hypotheses (GT9) and (GT10) are additional tests on the quantum focus, and the formal expansion (C.11) does not provide a graph core for (GT12). The graph proof would also need the indicated common weak identities on the other copies. Classical independence of the changed position coordinates motivates these tests but does not by itself verify them.

Finally (4.27) embeds the original incoming space. It does not by itself impose the same clock on Gaussian sectors from extra histories. The direct-sum example at the end of §4 of the Gaussian sector construction illustrates the freedom if the common-response test is removed. Thus these criteria do not prove a surviving state or settle (5.48c) for the unspecified extensions.
