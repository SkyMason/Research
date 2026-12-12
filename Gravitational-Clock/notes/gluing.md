# When a linear shear test can decide the bounded boost experiment

Numbered equations refer to V. Chandrasekaran, *An algebraic quantization of gravity from the null cone*, [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), 9 December 2026. The single-letter labels (A)–(K) are local. The diamond, $G_N>0$, $\hbar>0$, packets and rapidity stay fixed.

**Finding.** Suppose the raw linear response of (F.9b) is finite in the precise sense below and growing cuts reproduce the quadratic change of the bounded sine experiment in (F.17f). Then the right shear second moments on the cuts must diverge. A uniform bound would prove finiteness. An infinite example shows that even exact limiting Gaussian statistics at both settings can hide this divergence. Sections 4–6 give independent tests of raw closure and the replica estimate. Sections 7–8 test the flux ordering and damped shear estimate. None of the results constructs the nonlinear clock or establishes (5.48c) unconditionally.

## 1. Which closing operation is tested?

Write $H=H_D$, $S=\hat A/(4G_N\hbar)$, $U=e^{i\eta S/(2\pi)}$ on $H$, and $C_b=V\sqrt W$ in polar form. Assume the bounds of (5.30), (5.32), (5.34) and (5.39),

$$
 0\le S\le s_* I,\qquad W=e^{-S}f_b(S),\qquad 0<mI\le W\le MI.
$$

The letter $Q$ denotes a finite cut projection in $H$, $n=\operatorname{rank}Q>0$, $Z=\operatorname{Tr}(QW)$ and $\rho=QWQ/Z$. Thus $Z\ge mn$ and $\rho\ge mQ/Z$. For an ambient self-adjoint right shear $\Sigma$ and the orthogonal projection $P$ to the accepted space, define

$$
 T_j=P\sin(j\Sigma)|_H,\qquad Y_j=T_j-UT_jU^*,\qquad
 X_j=C_b^* L_j C_b,\qquad
 \delta_Q(j)=Z^{-1}\operatorname{Tr}(QX_jQY_j).
$$

Here $L_j$ is any self-adjoint contraction on the left, so $\|X_j\|\le M$. Conjugating back the right leg of (D.22) transposes the right matrix in (5.40), giving this trace for a product probe. We use the unboosted minus boosted convention, absorbing the other sign into $L_j$. There is no intermediate clock projection inside the sine, in agreement with (C.22). A change of rapidity convention merely exchanges $U$ and $U^*$.

Three different limits matter.

* Equations (4.52)–(4.54) on pp. 41–42 have fixed external vectors. The unnormalized vector in (D.22) instead has squared norm $Z\ge mn$. Neither absolute convergence in (4.53) nor strong convergence of the cut controls all these vectors together.
* The overlap in (4.22) and (F.8d) uses the same incoming $\chi$ for the two sources. Equations (F.9a,b) on p. 105 pair the **linear** insertion with its reflection on area transitions. The subsequent argument estimates changes with mode resolution and says it leads the author to *expect* convergence. Increasing the number of modes can change both the states and the transition amplitudes. A sum over a fixed limiting operator and a fixed increasing family of cut subspaces requires justification.
* The finite second moments invoked in (F.17f) on p. 107 refer to the uncut preparation. The estimate for a nonzero mixed coefficient uses the saddle expansion (F.17b–e). The proof below asks for explicit matching on growing normalized cuts. These are additional inputs. The stronger rule that every raw closed amplitude is finite, including the identity, would already give $\dim H<\infty$ from $Z\ge mn$. Equation (E.17) on p. 102 invokes (5.48c) for that rule.

## 2. A finite family of source strengths

Let $U_0=I$, $U_1=U$ and let $\mu_{Q,a}$ be the two probability measures of the **ambient** shear on the right,

$$
 \mu_{Q,a}(B)=\operatorname{Tr}\left(\rho U_a P\,1_B(\Sigma)|_H U_a^*\right),\qquad a=0,1 .
$$

Assume finite first absolute moments for each of these cut laws. This places $U_a^*QH$ in $D(|\Sigma|^{1/2})$ by the lower bound on $\rho$. Define $K_Q$ on $QH$ by subtracting the two finite matrices of the linear form of $\Sigma$ there,

$$
 \langle x,K_Q y\rangle
  =\sum_{a=0,1}(-1)^a
    \langle |\Sigma|^{1/2}U_a^*x,\operatorname{sgn}(\Sigma)|\Sigma|^{1/2}U_a^*y\rangle .
$$

Use $\|\cdot\|_1$ for trace norm and $\|\cdot\|_2$ for Hilbert–Schmidt norm. The relevant smallness condition on a sequence of growing cuts is

$$
                      \|K_Q\|_1/n \longrightarrow 0. \tag{A}
$$

A compact representative for the linear form difference suffices, by approximation with finite-rank operators. More concretely, suppose $Q$ spans area eigenvectors, $w_i=\sqrt{W(s_i)}$, and the same matrix elements $\Sigma_{ij}$ occur in (F.9b). The raw boost difference with the sign chosen positive is

$$
 D_{\rm lin}(Q)=\sum_{i,j\in Q}w_iw_j|\Sigma_{ij}|^2
            (1-\cos(\eta(s_i-s_j)/(2\pi)))\ \ge\ \frac m2\|K_Q\|_2^2 .
$$

Thus even $D_{\rm lin}(Q)=o(n)$ suffices by $\|K_Q\|_1\le\sqrt n\|K_Q\|_2$. A finite total positive sum gives the Hilbert–Schmidt matrix of the difference in such a basis. Its agreement on other form vectors needs a core or an independent domain argument. This area-basis example is a sufficient condition only. The next inequality uses no area eigenbasis.

**Theorem 1.** For $j_0>0$, $j_r=2^{-r}j_0$ and every positive integer $k$,

$$
 \boxed{\quad
 \sum_{r=0}^{k-1}\frac{|\delta_Q(j_r)|}{j_r^2}
 \le\frac M m
 \left[\frac{2^k-1}{j_0 n}\|K_Q\|_1+
 2\sum_{a=0,1}\int x^2\,d\mu_{Q,a}(x)\right]. \quad} \tag{B}
$$

**Proof.** For $f_j(x)=\sin(jx)-jx$, split $Y_j$ in the finite matrices into its linear term $jK_Q$ and the two signed remainders. Each remainder has trace norm at most the trace of the compression of $|f_j(\Sigma)|$, by separating the positive and negative parts. Use $\|QX_jQ\|\le M$ and $\rho\ge m Q/Z$ to obtain

$$
 |\delta_Q(j)|\ \le\
 \frac M m\left[ |j|\frac{\|K_Q\|_1}{n}
       +\sum_{a=0,1}\int |f_j(x)|\,d\mu_{Q,a}(x)\right]. \tag{C}
$$

At fixed $x\ne0$, put $t_r=j_r|x|$. Then $|f_{j_r}(x)|/j_r^2$ equals $x^2|\sin t_r-t_r|/t_r^2$. Where $t_r\le3$, the latter dimensionless factor is at most $t_r/6$ by Taylor's formula, summing to at most one. Where $t_r>3$, use $1/t_r+1/t_r^2$, summing to at most $2/3+4/27<1$ by reversing the finite geometric progression. At $x=0$ the residual vanishes. Summing (C) proves (B). $\square$

**Conditional finiteness.** Suppose that if $H$ is infinite, there is one sequence $Q$ with $n\to\infty$ satisfying (A) and

$$
 \liminf_{n\to\infty}|\delta_Q(j_r)|\ge c j_r^2\qquad(c>0)
 \quad\text{for every fixed }r\ge0. \tag{D}
$$

For example (D) would follow from matching the uncut responses along this sequence and a nonzero exact coefficient in (F.17f), taking $j_0$ sufficiently small. For each fixed $k$, (B) forces

$$
 \liminf_{n\to\infty}\sum_{a=0,1}\int x^2\,d\mu_{Q,a}
                   \ \ge\ \frac{m}{2M}k c .
$$

The sum must tend to infinity. A bounded subsequence of total second moments therefore rules out infinite dimension under these hypotheses. This argument never interchanges the cut limit and the derivative. It needs only one right source and no estimate on a left derivative. The coefficient in (D) is a physical hypothesis at fixed coupling. A chosen $k$ uses only finitely many strengths.

**Where a bound could come from.** If $H\subset D(\Sigma)$, the closed graph theorem gives $\|\Sigma|_H\|<\infty$, which controls both moments for all cuts. One possible test uses the positive forms (4.16), (5.5). On an incoming sector where they hold as written put $B_y=\hat\varrho_S(y)\hat a^{-1/2}$ and $D_{s,y}=(\partial_s\hat z^1,e^{\hat z^1}\partial_s\hat z^2)^{\mathsf T}$. For accepted $\psi$ there,

$$
 \int d\epsilon_0(y)\int_\epsilon^1 s(1-s)\|D_{s,y}B_y\psi\|^2\,ds
 \le 4\ell(D)\|\psi\|^2 .
$$

This follows from $e^\Xi\ge\Xi$ in spectral calculus followed by integrating over $v\ge s$. If the right shear were represented on the relevant cut vectors by $\int M_{s,y}D_{s,y}B_y\psi\,ds\,d\epsilon_0(y)$ with $\int\|M_{s,y}\|^2/[s(1-s)]\,ds\,d\epsilon_0(y)<\infty$, Cauchy–Schwarz would give the needed bound. Such a representation on the full cut is an extra assumption. In particular the source in §4.5 can change area, while (4.16) is defined on incoming data at fixed area. The ordering and the behavior near $s=1$ matter.

**A weaker moment hypothesis.** Suppose the two marginal laws converge weakly along a common subsequence to measures with finite second moments, and their first absolute moments are uniformly integrable, meaning that $\sup_Q\int_{|x|>R}|x|\,d\mu_{Q,a}\to0$ for each $a$. Then (A) and (D) are already incompatible. At each fixed $j$, the integrals in (C) converge by truncation since $|f_j(x)|\le 1+|j||x|$. In the limiting laws, $|f_j(x)|/j^2\to0$ pointwise and is dominated by $x^2/2$ by the second-order Taylor bound. This contradicts (D) as $j_r\to0$. A mere bound on the first moments fails, even for exact limiting Gaussian statistics.

## 3. An infinite model with the exact two limiting Gaussian laws

This example tests the preceding inference about moments and does **not** implement (4.16), (5.5) or the full gravitational source algebra.

Fix $\eta>0$, e.g. $\log 3$, $0<\kappa,r<1$, e.g. $r=3/4$, and set

$$
 a=\sqrt{(1+r)/2},\qquad b=\sqrt{(1-r)/2},\qquad
 \Delta=2\pi^2/\eta .
$$

In each block $d=2,3,\ldots$ take $d^2$ labels $(p,q)$ with $1\le p,q\le d$. Write $u_p=\Phi^{-1}((p-1/2)/d)$ for standard normal quantiles and

$$
 t_{pq}=\sqrt\kappa(a u_p+b u_q),\qquad
 \varepsilon_d=1/d,\qquad
 \nu_{pq}=(1-\varepsilon_d)\,\mathcal N(t_{pq},1-\kappa)
           +\varepsilon_d\,\delta_{-(d-1)t_{pq}}.
$$

For each label the ambient space is $L^2(\nu_{pq})$, $\Sigma$ acts by multiplication by the real variable, and the accepted space is the line spanned by the normalized constant function. Take orthogonal direct sums. The direct-sum multiplication operator is self-adjoint on its natural domain. The accepted linear matrix is exactly zero in each such block since the rare tail cancels the mean. All finite-label accepted vectors belong to the operator domain.

On accepted labels let $R(p,q)=(p,d+1-q)$ denote the unitary permutation. Set $S=s_0 I+\Delta(I-R)/2$ with $s_0>0$ and $s_*\ge s_0+\Delta$. Then $U$ is $R$ up to phase. With the Gaussian in (5.34) take $s_b=s_0+\Delta/2+\sigma_s^2$. Completing the square gives $W=wI$ for some $w>0$ on both area levels. Take $V$ to be inclusion into a copy of the ambient space on the left. Measure $-\Sigma$ there and $\Sigma$ on the conjugate right. The two insertions can act outside the accepted lines. In the doubled state of (D.22), the joint measurement in a complete block is the uniform mixture over labels of independent draws on the two legs conditional on the label, with that label reflected on the right after the boost. Indeed both measured operators are block diagonal by label, annihilating cross terms of the pure doubled state.

**Limiting law.** Without the rare tails the joint law is a mixture of Gaussians of fixed covariance $(1-\kappa)I_2$ and mean $(-t_{pq},t_{pq})$ or $(-t_{pq},t_{p,d+1-q})$. Couple the two quantiles to independent standard normals by using the same uniform variables as for the inverse CDF. The centers converge almost surely to $(-\sqrt\kappa(aX+bY),\sqrt\kappa(aX\pm bY))$ for independent standard normals $X,Y$. Translation of a fixed Gaussian density is continuous in $L^1$, so bounded convergence gives convergence of the joint laws in total variation. Reinstating the tails costs at most $2/d$ in total variation distance since either draw might use its tail. The limiting pair is centered Gaussian with unit variances and covariance $-\kappa$ before or $-\kappa r$ after the boost.

Take increasing cuts consisting of complete blocks through $d$ and the fixed head described next. These cuts commute with area and converge strongly to the identity on $H$. Weighted averaging by block size preserves the total variation limits, and the head has vanishing normalized mass. In particular all bounded functions of the two measurements converge in expectation, uniformly over functions of norm at most one. With the sign for the positive response the limit of the boosted minus original sine product is

$$
  e^{-j^2}\,[\,\sinh(\kappa j^2)-\sinh(\kappa r j^2)\,],
$$

so the limiting coefficient of $j^2$ is $\kappa(1-r)>0$. The Gaussian formula is exact in the limit at these two settings for arbitrary strengths. This construction makes no claim about a continuum of rapidities.

**A finite raw linear head.** Adjoin two fully accepted levels with the same $s_0,s_0+\Delta$, hence the same weight $w$. In the area eigenbasis put $\Sigma=h\sigma_z+k\sigma_x$ there, with $\sigma_z=\operatorname{diag}(1,-1)$ and $\sigma_x$ the swap. This keeps the head mean zero. The reflected raw sums with the sign of (F.9b) are $-2w(h^2+k^2)$ and $-2w(h^2-k^2)$. For any scale $c_0>0$, set

$$
 h^2=\frac{c_0\kappa(1+r)}{4w},\qquad
 k^2=\frac{c_0\kappa(1-r)}{4w}.
$$

Every tail entry of the compressed linear shear is zero, also in the area eigenbasis. The raw sums are thus $-c_0\kappa$ and $-c_0\kappa r$ on every cut. Condition (A) holds. Differentiating first at finite cut gives the normalized coefficient $c_0\kappa(1-r)/Z\to0$, despite the positive coefficient obtained by differentiating the limiting bounded response. Tuning the scale conveys no equality of raw and normalized amplitudes.

**Lost moments.** The midpoint quantile average of $u_p^2$ is at most one by Jensen's inequality on each bin for the convex function $(\Phi^{-1})^2$, and tends to one by the coupling and Fatou's lemma. By symmetry the average of $t_{pq}^2$ therefore tends to $\kappa$. The conditional second moment of $\nu_{pq}$ is

$$
 (1-1/d)(1-\kappa)+(d-1)t_{pq}^2.
$$

Both marginal second moments diverge on the full cuts. Yet the conditional first absolute moments are at most $2|t_{pq}|+\sqrt{1-\kappa}$, bounded on average uniformly in $d$. Their tails are not uniformly integrable. On any fixed band $0<c<|t_{pq}|<2c$ the exceptional value eventually exceeds any fixed magnitude, contributing at least $(1-1/d)c$ per such label to the first absolute moment. The fraction of those labels has a strictly positive limit. This example isolates an obstruction even when every bounded joint statistic for the chosen pair has the desired limit.

## 4. An exact characterization of stability under one-state additions

This section treats any bounded self-adjoint $X,Y$ on infinite-dimensional $H$. Define $D(Q)=\operatorname{Tr}(QXQY)$ and for rank-one $p=|x\rangle\langle x|$ with unit $x\perp FH$ put $d_F(x)=D(F+p)-D(F)$. All $F$ here are finite-rank orthogonal projections. Define the set of limiting tail values

$$
 E=\bigcap_F\overline{\{(X_x,Y_x,W_x):x\perp FH,\ \|x\|=1\}},\qquad
 A_x=\langle x,Ax\rangle.
$$

It is compact and nonempty by the finite-intersection property. In particular for a continuous scalar function of the three coordinates, the infimum over $F$ of the corresponding suprema is its maximum on $E$. No separability hypothesis is used.

**Theorem 2.** In this notation,

$$
 \mathcal I:=\inf_F\sup_{x\perp FH,\ \|x\|=1}|d_F(x)|=\max_{(a,b,w)\in E}|ab|,
 \quad
 \lim_{n\to\infty}\sup_{\operatorname{rank}Q=n}\frac{|D(Q)|}{Z}
      =\max_{(a,b,w)\in E}\frac{|ab|}{w}. \tag{E}
$$

Consequently the second limit lies in $[\mathcal I/M,\mathcal I/m]$. These suprema optimize over all rank-$n$ projections, with no assertion that a given physical ordering attains them.

**Proof.** The increment is $X_xY_x+2\operatorname{Re}\langle x,XFYx\rangle$. Choosing $x$ perpendicular also to $XFH$ kills the second term, giving the lower bound for $\mathcal I$. For an upper bound, start with a finite $F_0$ giving a tail supremum of $|X_xY_x|$ within $\varepsilon$ of the maximum on $E$. Approximate $X$ in norm within $\varepsilon$ by a finite spectral step function. Let $FH$ be the sum of the images of $F_0H$ under its spectral bin projections. This finite space contains $F_0H$ and reduces the step function, so $\|(I-F)XF\|\le\varepsilon$. The extra increment is at most $2\varepsilon\|Y\|$ in absolute value.

For the second identity choose a fixed finite $F$ giving a tail supremum of $|X_xY_x|/W_x$ within $\varepsilon$ of the maximum on $E$. Replacing $Q$ by the projection onto $QH\cap(FH)^\perp$ changes $D$ by at most $2\operatorname{rank}(F)\|X\|\|Y\|$ by splitting the two factors of $Q$, and decreases $Z$. In a basis diagonalizing the smaller compression of $X$, its numerator is a sum of $X_xY_x$ and the denominator a sum of $W_x$. Divide the finite error by $mn$. Conversely choose $n$ unit vectors with all three coordinates arbitrarily close to the same maximizing triple, each orthogonal to previous vectors and their images under $X$. This is possible by the definition of $E$. Their span gives a diagonal compression of $X$ and a ratio arbitrarily close to the maximum. $\square$

**Sharp compactness test.** For the essential norm $\|A\|_{\rm e}$, the distance to compact operators,

$$
 (3-2\sqrt2)\|X\|_{\rm e}\|Y\|_{\rm e}\le \mathcal I\le
 \|X\|_{\rm e}\|Y\|_{\rm e}. \tag{F}
$$

The tail maximum of $|A_x|$ for self-adjoint $A$ is its essential norm. Indeed compression to the complement of a finite space differs from $A$ by finite rank, and any compact perturbation can be made small on such a complement. This gives the upper bound. For the other bound with both norms positive, divide by them and independently choose signs so that $(1,b)$ and $(a,1)$ occur in the first two coordinates of $E$. Their midpoint also occurs. Outside any fixed finite space take approximating unit vectors, choosing the second orthogonal to the first and its $X,Y,W$ images. Their sum divided by $\sqrt2$ realizes the midpoint to arbitrary accuracy. If $|a|$ or $|b|$ is at least $c=3-2\sqrt2$, the result follows. Otherwise the midpoint product is at least $(1-c)^2/4=c$. Sharpness follows by taking scalar pairs $(1,-c)$ and $(-c,1)$ on two infinite summands. Their segment is the joint range and has maximal absolute product $c$.

Thus the condition $\mathcal I=0$ on a single added state holds **exactly when $X$ or $Y$ is compact**. In particular, for a reflected compression $X=\sqrt W T\sqrt W$ and $Y=T-UTU^*$ with $T=T^*$ bounded, it is equivalent to compactness of $[U,T]$. Indeed $\sqrt W$ has a bounded inverse and compact $T$ already makes $Y$ compact. The reflection identification here is an additional assumption for the bounded insertion.

If $|\eta|s_*<4\pi^2$ and $\eta\ne0$, this is equivalent to compactness of every $E_S(I)T E_S(J)$ with separated area intervals $I,J$. The exponential is injective on the spectral interval, so $S$ is a continuous function of $U$. Compactness of $[U,T]$ passes to continuous functions by uniform approximation with Laurent polynomials, then to the separated block by choosing a continuous function of $S$ equal to one on $I$ and zero on $J$. Conversely bin $S$ into intervals of width $h$. The blocks of $[S,T]$ off the central three block diagonals are compact. Each remaining block has norm at most $2h\|T\|$ after subtracting the same scalar from the two copies of $S$. Each block diagonal has norm bounded by its largest block, giving a compact approximation with error at most $6h\|T\|$. Pass to $U$ by continuous calculus. If the exponential wraps around the circle, separated levels can have equal phase and the reverse recovery of $S$ from $U$ fails.

### A version requiring only upper increments at opposite boosts

Keep $B=\sqrt W$, $X=BTB$, $Y_+=T-UTU^*$ and $Y_-=T-U^*TU$. Let $I_\pm$ be defined as in (E) with the positive part of the corresponding increment instead of its absolute value. Then

$$
                  I_+ + I_- \ge m\|[U,T]\|_{\rm e}^2. \tag{G}
$$

To see this, suppose $\lambda=\|Y_+\|_{\rm e}>0$. Simultaneously negating $T,X,Y_\pm$ if needed, choose weakly null unit vectors $u_i$ with $(Y_+-\lambda I)u_i\to0$. Such vectors follow from the spectral theorem. The spectral space above $\lambda+\epsilon$ in absolute value has finite dimension for each $\epsilon>0$, while one of the two edge points has an infinite-dimensional spectral space in every neighborhood. Choose successively orthogonal vectors near that edge. Clipping $Y_+$ to $[-\lambda,\lambda]$ changes it by a compact operator.

For each $u_i$, choose $\beta_i\in[\sqrt m,\sqrt M]$ so the normalization $x_i$ of $(\beta_i+B)^{-1}u_i$ obeys $\|Bx_i\|=\beta_i$. This follows by continuity and the two endpoint bounds. Put $v_i=Bx_i/\beta_i$ and $c_i=\langle x_i,v_i\rangle>0$. Both sequences are weakly null, by compactness of the parameter interval and norm continuity of the resolvent there. The vector $u_i$ is in the direction of $x_i+v_i$. Decompose each of $x_i,v_i$ along $u_i$ and its orthogonal complement. The squared parallel coefficient is $(1+c_i)/2$, the perpendicular part is weakly null, and the cross term in the $Y_+$ form is $o(1)$ by the approximate eigenvector property. The clipping bound therefore gives

$$
 (Y_+)_{x_i},\ (Y_+)_{v_i}\ \ge\ \lambda c_i-o(1).
$$

The sum of the two tail products for $+\eta$ at $x_i$ and $-\eta$ at $U^*x_i$ is

$$
  (X_{x_i}-X_{U^*x_i})(Y_+)_{x_i}
  =\beta_i^2(Y_+)_{v_i}(Y_+)_{x_i}
  \ \ge\ \lambda^2\langle x_i,Bx_i\rangle^2-o(1)
  \ \ge\ m\lambda^2-o(1).
$$

Here $[U,B]=0$. Project either weakly null sequence away from any prescribed finite space and normalize, changing the products by $o(1)$. The finite-space cross terms in the increments also tend to zero. Taking positive parts, suprema and then independent infima proves (G). It is sharp for infinite repetitions of a two-level system with $W=mI$, $U$ the sign flip and $T$ the swap. Each positive defect is $2m$ and $\|[U,T]\|_{\rm e}=2$.

## 5. One exhaustion for a reflected bounded insertion

There is also a sufficient condition that never varies the probe or adds arbitrary states to a partial sum. Keep $X=\sqrt W T\sqrt W$, $Y=T-UTU^*$ and put $C=W^{1/4}$, $A=CTC$. Then for every finite $Q$,

$$
 \left|D(Q)-\tfrac12\|Q C Y C Q\|_2^2\right|
 \le \|T\|^2
 \left(4\|C\|^3\|[Q,C]\|_1+\|C\|^4\|[Q,U]\|_1\right). \tag{H}
$$

Indeed in $\operatorname{Tr}(Q C A C Q Y)$ move each outer $C$ past its adjacent $Q$, giving $\operatorname{Tr}(QAQ(A-UAU^*))$ with the first stated error by trace duality and $\|Y\|\le2\|T\|$. Twice the latter trace equals

$$
 \|Q C Y C Q\|_2^2+\|QAQ\|_2^2-\|(U^*QU)A(U^*QU)\|_2^2 .
$$

Writing each squared norm as a trace with two projection factors bounds the difference of the last two terms by $2\|A\|^2\|Q-U^*QU\|_1$.

Consequently if a single exhaustion $Q\to I$ strongly has bounded commutator trace norms as in (H) and $D(Q)$ bounded **above**, then $CYC$ is Hilbert–Schmidt. This follows by testing arbitrary finite arrays of matrix entries and passing to their limits. The inverse of $C$ is bounded, hence $Y$ is Hilbert–Schmidt too. For the Gaussian weight both commutator bounds follow from a uniform bound on $\|[Q,S]\|_1$. Indeed $C$ is an exponential of a quadratic polynomial in bounded $S$, and the power-series commutator expansion is absolutely summable in trace norm. The same applies to $U$. In the pure point case one may use area eigenvectors, making both errors zero. For arbitrary area spectra existence of a trace-norm controlled exhaustion is an extra requirement. With $Y$ Hilbert–Schmidt, any other bounded left probe $X'$ on the same accepted space gives

$$
  |\operatorname{Tr}(Q'X'Q'Y)|/\operatorname{Tr}(Q'W)
       \le \|X'\|\|Y\|_2/(m\sqrt{\operatorname{rank}Q'}).
$$

A nonzero matched normalized response on any sequence of unbounded rank would be impossible.

**Why even vanishing Hilbert–Schmidt leakage alone can fail.** Repeat two-level blocks with the equal $W=wI$ and opposite boost phases of §3. Use $T=-I/2+\sigma_x/4$ in the area basis. A full block contributes $w/4$ to $D$. A single vector $(\cos\theta,\sin\theta)$ in a new block contributes $w(-2t+t^2)/8$ with $t=\sin(2\theta)$. At a stage with $b\ge2$ complete blocks take $l=b^3$ additional one-vector blocks and choose $t=1-\sqrt{1-2b/l}$. This gives $D=0$ exactly. Next complete those partial blocks and repeat with $b$ replaced by $b+l$. The projections increase strongly to $I$, yet

$$
 \|[Q,S]\|_2^2=l\Delta^2 t^2/2\to0,\qquad
 \|[Q,S]\|_1=l\Delta t\to\infty .
$$

The exhaustion by complete blocks alone has normalized response $1/8$ at every stage. This illustrates the role of the trace norm in (H) for raw sums.

## 6. A consistency check on the one-loop replica argument

For any normal density matrix $\rho$ on the cut and bounded $S$, write $\mu$ for its spectral probability law of $S$. For every $h>0$,

$$
 \operatorname{Tr}\rho^2\ \le\
 (\mu\otimes\mu)\{|s-t|\le h\}+\|[S,\rho]\|_2^2/h^2. \tag{I}
$$

**Proof.** The commuting operators of left and right multiplication by $S$ on Hilbert–Schmidt operators have a joint spectral measure. In the vector $\rho$ it gives a positive measure $\nu$ of mass $\|\rho\|_2^2$. On a rectangle $I\times J$ it equals $\|E_S(I)\rho E_S(J)\|_2^2\le\mu(I)\mu(J)$ by factoring $\rho=\sqrt\rho\sqrt\rho$ and using the Hilbert–Schmidt norm of each factor with its adjacent projection. The domination extends from finite disjoint rectangular unions to all Borel sets by the monotone class theorem. Also $\int(s-t)^2\,d\nu=\|[S,\rho]\|_2^2$. Split the integral of one at $|s-t|=h$ to get (I). $\square$

If the laws converge weakly to $\mu_\infty$ and the commutator norms tend to zero, the limsup of purity is at most $\sum_s\mu_\infty(\{s\})^2$. Apply weak convergence of product laws to the closed strip in (I), then let $h\downarrow0$. Thus a sequence of approximately area-commuting quantum densities with the atomless normalized saddle law of (D.48) as its exact weak limit cannot have a positive limiting purity as in (D.49). For the particular finite cuts in (D.47), if $n\to\infty$, (5.39) directly gives $\operatorname{Tr}\rho^2\le M/(mn)$.

For a single commuting $\rho$ the purity is bounded by the largest area atom. Any continuous cumulative distribution function approximating its area law has uniform error at least $\operatorname{Tr}\rho^2/2$, by considering the jump at that atom. Equal weights at the midpoints of equal bins on $[0,1]$ attain the bound for a maximally mixed state and a uniform reference law. This distinguishes an exact joint limit from a coarse one-loop fit. A fine but discrete spectrum can be compatible with a smooth approximation within its stated accuracy.

## 7. What the bounded flux does and does not imply

Equations (4.42)–(4.43) relate classical shear energy to focusing. The quantization in (4.44) uses the integrated expression. At one generator, suppressing the positive outside area factors, this is

$$
 F(v)=v e^{-A(v)}+\int_v^1 e^{-A(w)}\,dw-e^{-A(1)},\qquad A(w)=\hat\Xi_y(w).
$$

The bracket has $-I\le F(v)\le I$ by positivity of $A$ alone, as used in (4.45)–(4.46). There is no immediate bound on a positive shear square from an **absolute** bound on this bracket. The following results apply even with the extra ordering $0=A(\epsilon)\le A(v)\le A(w)$ for $v\le w$.

### A negative example for any interior starting point

Fix $\epsilon<v<1$. Take a smooth increasing path from zero to $A_0$ before $v$, keep it constant until $1-\delta>v$, then increase to $B$ with

$$
 A_0=(\log2)\operatorname{diag}(0,4),\qquad
 B=A_0+\tfrac32(\log2)\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$

Such paths obey the square prescription (4.16) in a model. Use $\hat z^2=0$ and $\partial_s\hat z^1=2\sqrt{A_0}\chi_1(s)+2\sqrt{B-A_0}\chi_2(s)$ with disjoint smooth real pulses normalized by $\int s\chi_i(s)^2ds=1$ in the indicated intervals. Since $B$ has eigenvalues $(1,6)\log 2$ and lower eigenvector $(3,1)/\sqrt{10}$,

$$
 e^{-A_0}-e^{-B}=\frac1{640}\begin{pmatrix}351&-93\\-93&-1\end{pmatrix}.
$$

Its expectation in $(1,4)/\sqrt{17}$ is $-409/10880$. The norm error in replacing $F(v)$ by this matrix is at most $\delta$ since the two exponentials differ only on the last interval and are positive contractions. Choose $\delta<1/100$. With constant spherical density $\varrho_S=b>0$ and the same matrices at all angles, (5.5) is $b\int_\epsilon^1 e^{A(s)}ds\le64 b(1-\epsilon)I$, so all vectors are accepted at a fixed finite threshold. These matrices isolate the inference from positivity, without imposing the nonlinear profile reconstruction.

### A sharp threshold for total flux

For $v=\epsilon$ the initial operator vanishes and the optimal universal threshold for $F(\epsilon)\ge0$ is

$$
 \epsilon_{\rm c}=\max_{a>0}\frac{(1+a)^{-1}-e^{-a}}{1-e^{-a}}
 \ \simeq\ 0.229836508.
$$

The unique positive maximizer satisfies $e^a=1+a+a^2$ by differentiation. Uniqueness follows because $(e^a-1-a)/a^2$ increases strictly from $1/2$ to infinity.

**Sufficiency.** Set $B=A(1)$. Spectral comparison on $A(w)$, the reversed order of positive resolvents and spectral comparison on $B$ give

$$
 I-e^{-A(w)}
 \le\frac{I-(I+A(w))^{-1}}{1-\epsilon_{\rm c}}
 \le\frac{I-(I+B)^{-1}}{1-\epsilon_{\rm c}}
 \le\frac{I-e^{-B}}{1-\epsilon_{\rm c}}.
$$

This proof allows form order for unbounded positive self-adjoint operators. The middle inequality also follows from the variational formula for the resolvent quadratic form, the supremum of $2\operatorname{Re}\langle x,u\rangle-\|u\|^2-\|A^{1/2}u\|^2$ over its form domain. Integration yields

$$
 F(\epsilon)\ \ge\ \frac{\epsilon-\epsilon_{\rm c}}{1-\epsilon_{\rm c}}(I-e^{-B}).
$$

**Necessity.** For $\epsilon<\epsilon_{\rm c}$ choose $a>0$ with $d=\epsilon+(1-\epsilon)e^{-a}<1/(1+a)$. Let $A_0=\operatorname{diag}(0,a)$ and $M=\epsilon I+(1-\epsilon)e^{-A_0}=\operatorname{diag}(1,d)$. Choose $0<t<a<c$, $q=t(c-a)/(a(c-t))$, and $B$ with eigenvalues $t,c$ and lower unit eigenvector $u=(\sqrt{1-q},\sqrt q)$. Then $(B^{-1})_{22}=q/t+(1-q)/c=1/a$, so $A_0\le B$ by conjugating the rank-one inequality by $B^{-1/2}$. Also

$$
 e^{-t}\langle u,M^{-1}u\rangle=e^{-t}[1+q(1/d-1)]>1
$$

for sufficiently large fixed $c$ and subsequently small $t>0$. The derivative at $t=0$ is $-1+(1/a-1/c)(1/d-1)>0$ for that choice. Since $e^{-B}\ge e^{-t}|u\rangle\langle u|$, the test vector $M^{-1}u$ has negative quadratic form in $M-e^{-B}$. Take the previous two pulses just after $\epsilon$ and just before $1$. As both pulse intervals shrink, $F(\epsilon)\to M-e^{-B}$ in norm, so the negative sign holds on a smooth finite model. Thus monotone focusing alone cannot identify the quantum total flux with a positive sum of squares for all allowed $\epsilon$.

## 8. A fixed smeared derivative need not have bounded second moments

This section tests a possible shortcut from (4.16), (4.44) and (5.5) to the uniform moments needed in §2. It gives a counterexample to the shortcut even with exponential damping of a smooth, Hermitian, one-polarization derivative. This is an abstract operator example. The physical source (3.59) uses affine parameter, transported frames and dressing. No equality of that source with the model below is assumed.

Fix any $0<\epsilon<1$, positive spherical density $b$, threshold $\ell>b(1-\epsilon)$ and nonzero nonnegative $f\in C_c^\infty((\epsilon,1))$. We construct smooth finite-dimensional Hermitian $D(s)=\partial_s\hat z^1$, with $\hat z^2=0$, and unit accepted vectors $\psi$ for which the second moment of

$$
 A(s)=\tfrac14\int_\epsilon^s wD(w)^2\,dw,\qquad
 T=b\int_\epsilon^1 e^{A(s)}ds,\qquad
 \Sigma_f=\tfrac12\int_\epsilon^1 f(s)
     \big[D(s)e^{-A(s)/2}+e^{-A(s)/2}D(s)\big]ds
$$

can be arbitrarily large. Here $T$ is the clock, acceptance means $1_{[0,\ell]}(T)\psi=\psi$, and the second moment is $\|\Sigma_f\psi\|^2$. All external parameters stay fixed.

### A bounded increasing family with a large damped derivative

Choose $\alpha>0$ with $b(1-\epsilon)e^{3\alpha}<\ell$. On $\mathcal K=L^2((-1,1),dx)$ let $X$ be multiplication by $x$, $v=1/\sqrt2$ the unit constant function, and $K$ the self-adjoint finite Hilbert transform with kernel $i/(\pi(x-y))$ in the principal-value sense. For clarity, the unitary change $Jp(t)=\operatorname{sech}(t)\,p(\tanh t)$ turns $K$ into convolution with $i/(\pi\sinh t)$. Under $\widehat g(k)=\int e^{-ikt}g(t)\,dt$ the multiplier is $\tanh(\pi k/2)$, so $-I\le K\le I$. These identities can first be applied to compactly supported smooth tests. The Fourier integrals follow by shifting the contour of $\operatorname{sech}(t)e^{-ikt}$ by $i\pi$ and by $i\pi/2$ respectively. The full shift gives $(1+e^{\pi k})\widehat{\operatorname{sech}}(k)=2\pi e^{\pi k/2}$. The half shift passing below the pole gives $\widehat{\operatorname{sech}}(k)=e^{\pi k/2}(\pi-i\widehat{\operatorname{pv}\operatorname{csch}}(k))$.

Put $A_*=\alpha(I+K)$, $A_\tau=e^{-i\tau X}A_*e^{i\tau X}$, $v_\tau=e^{-i\tau X}v$ and $\gamma=2\alpha/\pi$. Cancellation of the kernel denominator in $i[K,X]$ gives

$$
 0\le A_\tau\le2\alpha I,\qquad
 \frac{dA_\tau}{d\tau}=\gamma |v_\tau\rangle\langle v_\tau|. \tag{J}
$$

The vector $h=e^{-A_*/2}v$ is in $L^2$ but **not** in $L^\infty$. Indeed

$$
 \widehat{Jh}(k)=\frac{\pi}{\sqrt2}\operatorname{sech}(\pi k/2)
       \exp[-\alpha(1+\tanh(\pi k/2))/2].
$$

If $h$ were bounded, $|Jh(t)|\le2\|h\|_\infty e^{-|t|}$ would give an analytic transform on $|\operatorname{Im}k|<1$ bounded by $4\|h\|_\infty/(1-|\operatorname{Im}k|)$. The displayed expression would agree throughout that strip by analytic uniqueness. At $k=-d+i(1-d)$ as $d\downarrow0$, the real part of $\tanh(\pi k/2)$ is $-1/(\pi d)+O(d)$ by the Laurent expansion at the pole. The modulus of the displayed expression grows like a positive constant times $d^{-1}\exp(\alpha/(2\pi d))$, contradicting the bound.

Consequently for unit $\psi\in\mathcal K$ the quantities below have no common finite bound,

$$
 a_\psi(\tau)=\langle v_\tau,e^{-A_\tau/2}\psi\rangle
           =\langle h,e^{i\tau X}\psi\rangle,\qquad
 \int_{\mathbb R}|a_\psi(\tau)|^2\,d\tau
     =2\pi\int_{-1}^1 |h(x)|^2|\psi(x)|^2dx . \tag{K}
$$

Use normalized indicators of positive-measure sets where $|h|$ lies between an arbitrarily large lower bound and a finite upper bound. Plancherel gives (K) for these tests. Thus one can first choose $\psi$ and then a finite $R$ as large as necessary so that $N=\int_{-R}^R|a_\psi|^2\,d\tau$ is arbitrarily large.

### A common output direction and a fixed test function

Adjoin one orthogonal unit vector $e$ to $\mathcal K$. Use a smooth pulse $2\chi(s)(\sqrt{A_{-R}}\oplus0)$ with $\int s\chi^2 ds=1$ before the support of $f$ to reach $A_{-R}\oplus0$. Inside a closed interval $J_0$ of length $L$ on which $f\ge f_0>0$, run $\tau$ from $-R$ to $R$, using the increasing change of variables

$$
 \frac{ds}{d\tau}=L\frac{|a_\psi(\tau)|^2+\zeta}{N+2R\zeta},
 \qquad \zeta=N/(2R).
$$

Use the phase $p(\tau)=\overline{a_\psi(\tau)}/|a_\psi(\tau)|$ where defined, choosing one at zeros. On $J_0$ set

$$
 D(s)=2\sqrt{\gamma\tau'(s)/s}\left[
 p(\tau)|e\rangle\langle v_\tau|+\overline{p(\tau)}|v_\tau\rangle\langle e|
 \right]
$$

and set $D=0$ outside the two specified pulses. Squaring and using (J) gives

$$
 A(s)= A_{\tau(s)}\oplus \gamma(\tau(s)+R)\quad\text{on }J_0.
$$

Throughout the construction $\mathcal K$ reduces the focusing operators and the clock, and its clock norm is at most $b(1-\epsilon)e^{2\alpha}$. In particular $\psi$ is accepted. The derivative can map it outside this sector.

In $\langle e,\Sigma_f\psi\rangle$ the contribution of $D e^{-A/2}$ including the factor $1/2$ is positive and at least

$$
 \sqrt\gamma f_0\int_{-R}^R |a_\psi(\tau)|\sqrt{ds/d\tau}\,d\tau
       \ \ge\ f_0\sqrt{\gamma L N/2}.
$$

We used $s\le1$. The other term has magnitude at most

$$
 \sqrt\gamma\,\|f/\sqrt{s}\|_{L^2(J_0)}
       \left(\int_{-R}^R e^{-\gamma(\tau+R)}\,d\tau\right)^{1/2}
 \le\|f/\sqrt{s}\|_{L^2(J_0)}
$$

by Cauchy–Schwarz and $|\langle v_\tau,\psi\rangle|\le1$. The net matrix element can therefore be arbitrarily large.

### Finite-dimensional and smooth realization

For each fixed test and finite $R$ take increasing finite-dimensional orthogonal projections $P_k\to I$ on $\mathcal K$ including $\psi$. In the first pulse use $\sqrt{P_k A_{-R}P_k}$ on its range. In the second replace $v_\tau$ by $P_kv_\tau$ without normalizing. The first focusing block then equals $P_k A_\tau P_k$ by (J), still with norm at most $2\alpha$, and the spectator block is $\gamma\int_{-R}^\tau\|P_kv_t\|^2dt$. It converges to $\gamma(\tau+R)$. Bounded continuous functional calculus for strongly convergent uniformly bounded self-adjoints and dominated convergence on the finite interval show convergence of the tested matrix element. Choose one large finite $k$.

Finally approximate the second pulse in $L^2(ds)$ in matrix norm by a smooth compactly supported pulse in the same interval, retaining the Hermitian off-diagonal block structure. This preserves the reducing decomposition for every square. Integrated squares converge uniformly by Cauchy–Schwarz applied to $D^2-\widetilde D^2=(D-\widetilde D)D+\widetilde D(D-\widetilde D)$. Thus the first focusing block can be kept below $3\alpha I$ and the smeared matrix element changes arbitrarily little by norm continuity. This proves the finite-dimensional claim.

Taking a countable direct sum of such examples produces self-adjoint direct-sum operators with a single fixed window and no uniform second-moment bound on accepted vectors. For example, take one accepted unit vector $\psi_j$ with $\|\Sigma_f\psi_j\|\ge j$ in the $j$th block and interleave those orthogonal tests with the rest of a blockwise accepted basis. The mean second moment on the resulting cuts diverges. The construction uses no gravitational equations beyond the displayed abstract square and clock formulas.

**Comparison with resolvent damping.** For a smooth finite model, $R_s=(I+A(s))^{-1}$ satisfies $-R'_s=R_s A'(s)R_s$ exactly. Therefore

$$
 vR_v+\int_v^1 R_s\,ds-R_1
    =\tfrac14\int_v^1 s^2 R_s D(s)^2 R_s\,ds\in[0,I].
$$

In particular $\int s^2\|D(s)R_s\psi\|^2ds\le4\|\psi\|^2$. The exponential ordering in the flux and clock is different. The point of §§7–8 is to locate where an actual operator estimate for the dressed shear must use more than this formal resemblance.

## 9. Reproducible finite checks

This standard-library calculation uses individual tail blocks of §3 without the head. They have $M/m=1$ and $K_Q=0$, so the right side of (B) is four times the displayed single marginal second moment. The second loop evaluates the §5 cancellation and commutator formulas for sample block counts. The remaining checks evaluate the exact two-by-two gap, the numerical threshold in §7 and the Fourier formula near the pole in §8. Apart from the rational gap, these values are floating-point illustrations. The exact results above do not rely on rounding.

From the project directory run

```sh
python3 checks/check_gluing.py
```

See the [calculation](../checks/check_gluing.py) and [recorded output](../results/gluing.txt).
