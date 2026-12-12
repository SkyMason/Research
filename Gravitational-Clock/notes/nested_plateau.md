# A nested choice of smooth modes in the same Fock representation

This note tests stability under a change of finite-dimensional subspaces. It uses both polarizations and the exact reconstruction (A.44) on projected data. The projected data differ from the literal finite cosines in §4.4 of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). The projection difference goes to zero even as an operator from radially square-integrable profiles to continuously differentiable radial profiles, with angular regularity measured on both sides. The infinite canonical change is implementable in the Fock representation of §4.4.

## 1. Claim

Keep $D=(1-\epsilon)/2$ and let $e_n$ be the real orthonormal cosine basis on $[0,D]$, with $e_0=D^{-1/2}$. Use normalized real spherical harmonics $Y_{\ell m}$, once for each polarization. There is a fixed complete real orthonormal basis

$$
 h_{n,\ell}(r)Y_{\ell m}(y),\qquad n,\ell\ge0,\quad |m|\le\ell ,
$$

with the following properties. Use the same basis in both members of each canonical pair and both polarizations.

* Each $h_{n,\ell}$ is smooth, equals a constant near $0$ and has smooth even reflection at $D$. Every cutoff is an orthogonal projection onto a subset of this one basis. The infinite orthogonal coordinate change $U$ can be made arbitrarily close to the identity in the weighted Hilbert–Schmidt norms below.
* Let $P_M,\widetilde P_M$ project to $n,\ell\le M$ for cosines and for these modes, respectively. For every fixed $b\ge0$,

$$
 \|\widetilde P_M-P_M\|_{H^b(S^2;L^2_r)\to H^b(S^2;H^\sigma_r)}
 \longrightarrow0,\qquad \sigma=25/16>3/2.
 \tag{P1}
$$

In particular with $b>1$ the output and its radial derivative converge uniformly to zero on the input unit ball. The inclusion into continuous functions of $y$ uses Sobolev embedding on the sphere. The ordinary cosine projections themselves converge strongly in this output topology on the corresponding input Sobolev space with Neumann boundary conditions.

* At every sufficiently large finite $M$, the simultaneous almost-everywhere integrated derivative requirement of Theorem 5 in [the domain note](uncertainty.md) has only the zero solution for the modified projections, even if one uses only an initial segment of length tending to zero. The hypotheses concerning weak products and the implications for the clock are the same as in that theorem. In particular this does not establish existence of a densely defined self-adjoint clock at those cutoffs.
* If a regulator-independent bounded incoming projection is required to be a weak operator limit common to these projections and the cosines, with the domain convention above, it must be zero. This is a conditional statement about a choice of limiting rule. The source gives no such independence theorem for (4.16).

## 2. Constructing nested orthonormal modes

Take $0<\eta<1/10$ to be chosen sufficiently small. Use a fixed smooth real $\chi$ equal to one on $[0,1]$ and zero for arguments at least two. Set

$$
 d_{n,\ell}=\eta D(1+n+\ell)^{-11/4},\qquad
 g_{n,\ell}=e_n+\chi(r/d_{n,\ell})[e_n(0)-e_n(r)] .
 \tag{P2}
$$

The constant mode is unchanged. For fixed $\ell$ think of the differences $g_{n,\ell}-e_n$ as columns of a real matrix $E_\ell$ in cosine coordinates. Write $W$ for the diagonal matrix with entries $1+n$. With $d=d_{n,\ell}$, for $0\le s\le2$,

$$
 \|W^s E_\ell \mathbf e_n\|_2\le C_s n^2 d^{5/2-s}.
 \tag{P3}
$$

Here $\mathbf e_n$ is the coordinate unit vector. For $s=0,2$ use $|e_n(r)-e_n(0)|\le C n^2 r^2$, $|e_n'(r)|\le Cn^2r$, $|e_n''(r)|\le C n^2$ on the support and the same bounds after differentiating (P2) with the appropriate powers of $d$. The Neumann boundary derivatives vanish, so the weighted norm for $s=2$ is controlled by the function and its second derivative. Interpolate by Hölder on the sequence of squared Fourier coefficients. Multiplication by $W^s$ on the right gives the same upper bound up to constants since $(1+n)d$ stays bounded.

For a fixed $\ell$ use the norm

$$
 \|K\|_{s,*}=\|W^s K\|_{\rm HS}+\|K W^s\|_{\rm HS}.
$$

It controls the operator norm, is invariant under adjoint, is submultiplicative and is complete on its space of finite-norm matrices. The operation $\mathcal T$ keeping the strict upper triangle and half the diagonal has norm at most one in it. By (P3),

$$
 \|E_\ell\|_{\sigma,*}^2
 \le C\,\eta^{5-2\sigma}\sum_{n\ge1} n^4(1+n+\ell)^{-(11/4)(5-2\sigma)} .
 \tag{P4}
$$

The exponent $165/32>5$ gives uniform smallness for small $\eta$ and convergence to zero as $\ell\to\infty$. In addition

$$
 \sum_{\ell\ge0}(2\ell+1)\|E_\ell\|_{1,*}^2<\infty ,
 \tag{P5}
$$

since $(11/4)\cdot3>7$ and, grouping by $k=n+\ell$, the numerator sums to $O(k^6)$. The sum tends to zero with $\eta$.

Here is an explicit justification that orthonormalization preserves these estimates. In each block put $S=E_\ell+E_\ell^*+E_\ell^*E_\ell$. Solve

$$
 R=\mathcal T(S-R^*R)
$$

by iteration from zero on the ball of radius $2\|S\|_{\sigma,*}$. For small $\eta$ this is a contraction by submultiplicativity. The same estimates at $s=1$ hold for the same iterates, with $\|R\|_{1,*}\le2\|S\|_{1,*}$. The real upper triangular $R$ obeys $(I+R)^*(I+R)=(I+E_\ell)^*(I+E_\ell)$. The two factors $I+E_\ell$ and $I+R$ are invertible by smallness. Thus

$$
 U_\ell=(I+E_\ell)(I+R)^{-1}
$$

is orthogonal, and $\|U_\ell-I\|_{s,*}\le C\|E_\ell\|_{s,*}$ for $s=1,\sigma$. Its columns are the coefficients of $h_{n,\ell}$. The inverse triangular factor preserves every initial coordinate space, so the first $n+1$ columns are finite combinations of $g_{j,\ell}$ for $j\le n$ and span that space of functions. This proves smoothness and the constant-segment property simultaneously. The target estimates (P4)–(P5) hold with $E_\ell$ replaced by $U_\ell-I$.

Put $U=\bigoplus_{\ell,m}U_\ell$. Then $\widetilde P_M=U P_M U^*$. For $\ell\le M$, let $P$ denote the radial cosine projection to $n\le M$ in that block. Write

$$
 U_\ell P U_\ell^*-P=(U_\ell-I)(P-I)U_\ell^*+(P-I)(U_\ell^*-I).
$$

After multiplication by $W^\sigma$ on the left, both terms tend to zero in operator norm on each fixed block by Hilbert–Schmidt tails. Uniformity follows since $\|U_\ell-I\|_{\sigma,*}\to0$ at large $\ell$. For $\ell>M$ the projection difference vanishes. The angular weights cancel between the input and output, and the weighted cosine norm controls the ordinary Sobolev norm by even extension. This gives (P1).

## 3. Compatibility with the Gaussian representation

In the centered representation of §4.4 take $\Delta q_{\alpha n}\asymp(1+n)^{-1/2}$, $\Delta p_{\alpha n}=\hbar/(2\Delta q_{\alpha n})$, constant over the angular labels for each $n,\alpha$. In dimensionless position and momentum the symplectic change has blocks

$$
 C U C^{-1},\qquad C^{-1} U C,\qquad C_{nn}=(\sqrt2\,\Delta q_{\alpha n})^{-1}.
$$

The changes of both blocks from the identity are Hilbert–Schmidt over all angular and radial indices by (P5), since $C^{-1}$ is bounded and $C W^{-1}$ is bounded. The same holds for their inverses. The canonical relation follows on finite sequences by orthogonality and extends by boundedness. The bosonic Shale implementability criterion therefore applies, since the antilinear part is Hilbert–Schmidt. This is a single change of coordinates with a unitary implementer. It need not preserve the vacuum vector. The vanishing-domain argument is independent of the state in every finite subsystem and also applies with extra tensor factors.

## 4. Why the domain obstruction persists

For $n,\ell\le M$ all modes are constant in $r$ on the common segment

$$
 0\le r\le d_M=\eta D(1+2M)^{-11/4}.
$$

For $\epsilon<v<\epsilon+d_M$ the characteristics from the right axis in (A.44) reach only $0\le r\le v-\epsilon$ on the initial side. By uniqueness, the solution on this smaller triangle equals that of the constant data, with the actual endpoint values of all retained modes. Equations (7), (U11) and the ordered operators from those symbols therefore apply on the full finite space, with one new evaluation vector at each angle. This argument uses equality of the projected symbols everywhere on that segment.

Write $w_\ell=\sum_{n=0}^M h_{n,\ell}(0)^2$. By (P3)–(P4) after orthonormalization, point evaluation is uniformly close to $e_n(0)$ for every $n,\ell$ when $\eta$ is small, by the one-dimensional Sobolev bound. Since $\inf_n e_n(0)>0$, choose $\eta$ so

$$
 \left|w_\ell/((2M+1)/D)-1\right|\le1/200 .
$$

The squared norm of the evaluation vector is independent of angle,

$$
 H_M^2=\frac1{4\pi}\sum_{\ell=0}^M (2\ell+1)w_\ell\asymp (M+1)^3 .
$$

The overlap of the unit evaluation vectors at any two angles is the ratio of the same weighted sum with $P_\ell(\cos\vartheta)$ inserted to the sum without it. It differs from (U8) with $L=M$ by at most $2/199$, using $|P_\ell|\le1$. The strict upper bound $-131/1000$ at the test separation in Lemma 3 of the domain note therefore still yields an open set of overlaps below $-1/10$. Lemma 4 applies with the same $a_0$ to the full vector of first positions and second momenta in this basis.

Finally

$$
 H_M^2\left(\frac1\epsilon-\frac1{\epsilon+d_M}\right)\gtrsim M^{1/4}.
$$

Thus (U14) holds for $v_0=\epsilon+d_M$ eventually at the fixed physical parameters. Theorem 5 gives the claimed trivial simultaneous domain. This is an example where a small change of the classical projections suffices to place a domain obstruction inside a shrinking interval. To infer the same for the finite cosines one needs control of the quantum products on that interval. Classical convergence in (P1) alone cannot supply it.

**Sharper local statement.** The [single-angle proof](pointwise.md) needs neither the first square nor Lemma 3. With $H=H_M$ above and $v_0=\epsilon+d_M$ the effective parameter $t_y(v_0)\hbar H_M^2$ exceeds $4$ on a positive-measure set of angles for each fixed corner when $M$ is large. The second ordered square alone then excludes all nonzero inputs with a common finite column. The [dual test](dual_column.md) gives strong escape of the bounded clock windows when the spectral regularizations of those factors and the focusing cap are removed at each such fixed $M$. It also gives a diagonal sequence, without asserting uniformity in the simultaneous limits.
