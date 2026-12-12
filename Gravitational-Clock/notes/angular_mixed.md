# A single dual angular basis tests the integrated clock

Fix one centered reference Gaussian with equal widths across angular labels within each radial and polarization channel. Use the ordinary radial cosines. The [two-resolution test](split_cutoffs.md) allows different angular cutoffs in position and momentum. Here we retain the **same number of canonical pairs** in both lists at every step. We use one fixed smooth dual angular basis in the sense of §4.3 of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). Every basis vector in both lists is a finite harmonic sum. The angular change of basis can be arbitrarily close to identity in operator norm. It need not be unitarily implementable on the infinite Fock space. We calculate finite smeared observables in the given representation. The Gaussian remains a product in the original harmonic labels, so its new dual coordinates can be correlated. Taking a fresh product in the new basis would change this experiment.

**Theorem.** For each $\eta>0$ there is a dual angular basis with the following property. Suppose the finite operators obey the canonical prescription below. At each positive rational focusing cap, suppose the capped clock resolvents along the indicated subsequence of this basis converge weakly at one positive parameter. Then every limiting capped clock has form

$$
                 c_R A/a(h)
 \tag{1}
$$

with $c_R$ a constant. No separate comparison of limiting operators, time subintervals or radiation widths is required. The substages include ordinary harmonic projections and oblique projections of the same respective ranks. The operators at the ordinary substages need only converge as part of this one sequence.

If the limits are identified with the physical capped clocks of a common family, under the local density and cumulative order assumptions of [the two-resolution test](split_cutoffs.md), §3, including its finite terminal form condition, the full clock is $c A/a(h)$ with $\Delta\le c<\infty$, $\Delta=1-\epsilon$. Thus for any fixed $A,G_N,\hbar,\epsilon$ there are infinitely many orthogonal accepted states at each fixed $\ell>c\sqrt{A/(4\pi)}$. Equation (5.6) would contradict (5.48c) at every such threshold. This is conditional. V4 does not establish convergence or identification for this basis.

## 1. Prescription and mechanism

Keep the definitions $D_k,u_k,K,x_h,r_h,a(h)$ and the same nondegenerate log-area law as in [the two-resolution test](split_cutoffs.md). Here $N=k-1$ is the highest cosine and $k^2$ the number of retained angular pairs in each channel. Fixed corners in intermediate formulas mean the log-area field is held fixed, so the angular multipliers are ordinary numbers. Full and harmonically truncated corners are both allowed.

For the new basis, let the projection on the momentum field be $P_k$ and that on the position field be $P_k^*$. At each angle write

$$
       \zeta=P_k\delta_y,\qquad \xi=P_k^*\delta_y,\qquad
       d=\langle\zeta,\xi\rangle/K^2 .
$$

These finite kernel evaluations are the **coefficient vectors** on position and momentum, respectively. When $d>0$ set

$$
              \alpha=\zeta/K,\qquad \beta=\xi/(K d).
$$

The inputs of (A.45b) now have the form $K q(\alpha)$ and $K p(\beta)/(r_0 e^{x-\log d})$ with $x=\log(r/r_0)$. The vectors $\alpha,\beta$ have inner product one. Require the finite prescription, including domains, to realize the same positive active operator $X_{N,k}(x-\log d,v)$ on these standard canonical pairs as in the ordinary experiment at the shifted density. It acts as identity on spectators. Assume measurability. There is no smoothness assumption on its dependence on $x$. We will have $d$ bounded above and away from zero.

Our construction makes the **normalized** two-vector Gram matrix at a given stage nearly constant over the whole sphere. The resulting common Gaussian state of the active pairs generally has correlations with spectators. Its vacuum expectation of the time-integrated bounded cap will be an unknown function $m_j(x)$. We do not compare this state with a pure vacuum. Instead $d$ oscillates rapidly and has prescribed, different distributions in four latitude bands. Each band probes a different average of translates of the **same** $m_j$. Equality of the limiting integrated clocks with the ordinary substages forces all four averages to match. Their differences force two independent periods.

## 2. Four positive laws

Choose rational $t_1,t_2>1$ with irrational log ratio sufficiently close to one that $|t_i^n-1|<\min(\eta/4,1/4)$ for $n=-1,0,1,2$. Such choices are given in [the two-resolution test](split_cutoffs.md), §2. For each $t$ use four values $d_n=t^n$. Take an initial probability law with masses

$$
 p_1=p_2=s,\quad p_{-1}=t(t+2)s,\qquad p_0=1-p_{-1}-2s .
$$

Its mean is one. Its variance is $s$ times the strictly positive number

$$
              t(t+2)(1-1/t)^2+(t-1)^2+(t^2-1)^2 .
$$

Choose a common small variance $c>0$ and solve for $s$ in each law so that all masses remain positive. Introduce the coefficients

$$
 \sum_{n=-1}^{2} a_n z^{n+1}=(z-1)(z-t)(z-t^2)
 \tag{2}
$$

and change the masses to $p_n^\pm=p_n\pm\theta a_n$ with a sufficiently small $\theta>0$. The three roots preserve normalization and the first two moments. There are four laws altogether, one for each $(t_i,\pm)$. They are fixed before choosing any mode counts.

Partition $[-1,1]$ into four intervals of positive length and hence the sphere into four latitude bands using $z=y_3$. Associate one of the laws with each band. In that band take the periodic step function $g_i$ on a unit interval with successive values $t^n$ on intervals of lengths $p_n^\pm$, periodically extended. Its period mean and second moment are $1,1+c$. Here $i$ indexes the four bands.

## 3. One finite-band change of basis

Choose integers $k=k_j$ growing rapidly, for example $k_{j+1}=k_j^{104}$ starting at a large $k_1$. In one block put

$$
 E=D_k,\quad F=D_k-D_{\lfloor\sqrt k\rfloor},\quad B=k^8,\qquad
      \rho_*(y)=g_i(B y_3)-1
                   \quad\text{in band }i .
$$

There are $O(k^8)$ jumps in the height coordinate. There exists a real polynomial $\rho$ in $y_3$ of degree at most $k^{48}$ satisfying

$$
 \|\rho\|_\infty\le \max_{i,n}|t_i^n-1|,\qquad
 \|\rho-\rho_*\|_{L^1(d\Omega)}=O(k^{-8}).
 \tag{3}
$$

For example extend by constants past the endpoints and convolve in the height variable at scale $k^{-16}$ with a smooth positive compactly supported unit mass. The $L^1$ error is $O(k^{-8})$ by the number of jumps, and the Lipschitz bound is $O(k^{16})$. Take its Bernstein polynomial of degree $k^{48}$ in $(1+y_3)/2$. Positivity preserves the sup bound, and the uniform approximation error is $O(k^{-8})$ by the binomial standard deviation.

The first two compressed moments are

$$
         \|E\rho E\|+\|E(\rho^2-c)E\|=O(k^{-5}).
 \tag{4}
$$

Indeed on each band the mean-zero oscillations $\rho_*$ and $\rho_*^2-c$ have primitives of size $O(k^{-8})$. For a unit $f\in\operatorname{ran}E$, $\|f\|_\infty=O(k)$ and $\|\nabla f\|_\infty=O(k^2)$ by the addition theorem and the sum of gradient squares. For the latter use rotational invariance and integrate the Laplacian eigenvalue relation. The height derivative of $|f|^2$ at fixed longitude is bounded by $C k^3(1-y_3^2)^{-1/2}$. Integration by parts on each band against $d\Omega=dy_3\,d\varphi$, including the boundary terms, gives $O(k^{-5})$. Replacing $\rho_*$ by $\rho$ in both moments costs $O(k^{-6})$ by (3).

Set

$$
 H_j=(I-E)\rho F,\quad S=\sum_j H_j,\quad U=I+S.
$$

The input harmonics of $H_j$ have degrees from $\lfloor\sqrt k\rfloor$ through $k-1$. Its outputs have degrees from $k$ through $k^{48}+k-1$, strictly below $k^{50}$. The degree bound uses multiplication of restrictions of polynomials to the sphere. All these blocks have disjoint bands of degrees. The sum is a bounded direct sum, $S^2=0$, and $\|S\|<\eta/4$. Hence $U^{-1}=I-S$. Use $U$ on the momentum basis and $(U^{-1})^*$ on the position basis. For any angular cutoff $l$ the momentum projection is $P_l=U D_l U^{-1}$. We have $S D_l S=0$ by the supports, so $\|P_l-D_l\|\le 2\|S\|<\eta$. At the two chosen substages of each block,

$$
               P_{k_j}=D_{k_j}+H_j,\qquad P_{k_j^{50}}=D_{k_j^{50}} .
 \tag{5}
$$

These are initial sections of one basis. The changes and both inverses preserve $C^\infty$ continuously. Indeed in each block the output degrees are at most a fixed power of the smallest input degree, and the analogous bound holds for the adjoint. Squaring and summing over disjoint blocks bounds every Sobolev norm of $S f,S^*f$ by a constant times a higher Sobolev norm of $f$. Thus all angular partial sums converge on smooth inputs in $C^\infty$, including prefixes ending inside a multiplet. This concerns angular expansions and does not presume convergence of arbitrary radial cosine data in all endpoint derivatives.

## 4. Uniform comparison of the active states

At an oblique substage suppress $j$ and put $u=u_k$. Then

$$
 \zeta=u+H_j u,\qquad
 \xi=u+\rho(y)Fu-F\rho E u .
$$

The final term in $\xi$ has norm $O(k^{-5}K)$ by (4). Also

$$
        \|H_j^*H_j-c F\|=O(k^{-5})
$$

by expanding $F\rho(I-E)\rho F$. Since $\|Fu\|^2/K^2=1-\lfloor\sqrt k\rfloor^2/k^2$, the following estimates hold uniformly in $y$:

$$
 \begin{aligned}
 d&=1+\rho(y)+O(k^{-1}),\\
 \langle\alpha,\beta\rangle&=1,\quad
 \|\alpha\|^2=1+c+O(k^{-1}),\quad
 \|\beta\|^2=1+O(k^{-1}).
 \end{aligned}
 \tag{6}
$$

Here $\zeta-u$ is orthogonal to $\xi\in\operatorname{ran}E$. In particular $d>0$ for sufficiently large $k$ and the limiting Gram matrix has strictly positive determinant $c$.

Use the following fixed model of the mixed state in each channel, with indices $1,2$ denoting two orthogonal angular directions within that channel:

$$
              q'=q_1+\sqrt c\, q_2,\qquad p'=p_1 .
 \tag{7}
$$

Take the original product vacuum on the two directions. Let $m_j(x)$ be the expectation of the time integral of $f_R(X_{N,k}(x,v))$ on these pairs with spectator identity, for the cap $R$ under consideration. For the actual normalized pair of (6) rotate so $\beta=b e_1$ and $\alpha=b^{-1}e_1+a e_2$, with $b=\|\beta\|$ and $a=(\|\alpha\|^2-b^{-2})^{1/2}$. They differ from $b=1,a=\sqrt c$ by $O_c(k^{-1})$. The canonical change on the two directions has position matrix

$$
       M=\begin{pmatrix}b^{-1}&a\\0&1\end{pmatrix}
$$

and momentum matrix $M^{-\mathsf T}$. The first changed pair is exactly the one being tested.

The normalized transformed vacuum in these two coordinates is Lipschitz in $(a,b)$ in Hilbert norm on this compact parameter range. Indeed in position coordinates it is $|\det M|^{-1/2}\Omega(M^{-1}q)$, a Gaussian with the two derivatives bounded by a quadratic polynomial times a decaying Gaussian in coordinates scaled by the common position width. The bound is independent of the channel widths. Its overlap with the corresponding vector for (7) is real positive and at least $1-O_c(k^{-2})$. Multiplying over $2(N+1)=2k$ channels gives a joint vector error $O_c(k^{-1/2})$. This calculation compares two states on the same active algebra and involves no operator continuity in $x$.

Write $b_j(y,x)$ for the actual finite time-integrated capped mean. Boundedness gives

$$
       b_j(y,x)=m_j(x-\log d(y))+O_{R,c}(k^{-1/2})
 \tag{8}
$$

uniformly up to null sets. For the angular fluctuation estimate note that

$$
 Q_y\le C_c K^{-2}\left(|\zeta\rangle\langle\zeta|+
                              |\xi\rangle\langle\xi|\right),
       \qquad \left\|\int Q_y\,d\Omega(y)\right\|=O_c(k^{-2}),
 \tag{9}
$$

where $Q_y$ projects on the span of the two directions. This follows from the Gram determinant and the uniform bounds on $P_k,P_k^*$. The integrals of the two rank-one operators are $P_k P_k^*$ and $P_k^*P_k$. Thus the full output estimate (6) of [the two-resolution test](split_cutoffs.md) applies to these angles as well.

## 5. Passing angular profiles through the random corner

We need a compactness fact that allows bounded profiles with **arbitrary** dependence on angle. If $b_j(y,x)\to b(y,x)$ weak-* in $L^\infty(d\Omega\,dx)$, then

$$
 \frac1A\int r_{h_j}(y)b_j(y,x_{h_j}(y))\,d\Omega(y)
 \longrightarrow
 \frac1A\int r_h(y)b(y,x_h(y))\,d\Omega(y)
 \quad\text{in }L^2(d\mu(h)),
 \tag{10}
$$

where $\mu$ is the corner law. As usual the sequence is uniformly bounded. The harmonic truncations $h_j$ include all three dipoles eventually.

Here are details of the two-point smoothing in (10). Conditional on the remaining coordinates, write $h(z)=h_0(z)+a\cdot z$ for the three dipole coefficients $a$ in Cartesian normalization. Their Gaussian law is nonsingular. The derivatives of $(x_h(y),x_h(y'))$ in $a$ are the two rows

$$
   y-m_h,\quad y'-m_h,\qquad
   m_h=\int z\,r_h(z)\,d\Omega(z)/A.
$$

Since $|m_h|<1$, at fixed $h$ the rows are dependent only for a null set of angle pairs. For each $y$ the line through $m_h$ and $y$ meets the sphere in at most two points. Fubini gives rank two at almost every $a$ for almost every pair and residual profile. A change of variables in two coefficients gives absolute continuity of this joint density law. The same argument with one row handles a single angle.

We record the needed convergence of these laws. First restrict the corner probability to $\|h\|_{H^4}\le M$ for some finite $M$. All $r_{h_j}$ are then uniformly bounded by Sobolev embedding. For a fixed angle pair consider either or both arguments with $h_j$ replacing $h$. Conditional on almost every residual profile, the maps converge with their first derivatives on compact sets of dipole parameters. The weights $r_{h_j}(y)r_{h_j}(y')$ or the corresponding mixed products converge there as well. The resulting finite measures with these weights converge in total variation to the weighted two-point law. To justify the step, exhaust the full-rank region up to arbitrarily small conditional mass by finitely many smaller neighborhoods where the limit map completed by one unused coordinate is a diffeomorphism. They can be taken as balls on which its derivative is close to a fixed invertible matrix, giving uniform injectivity and bounded inverse derivatives also for the approximating maps. Localize the input density on these sets and approximate it in $L^1$ by continuous functions with compact support in the charts. The inverse substitutions converge uniformly on compact subsets of the chart images, with their Jacobians, giving $L^1$ convergence of the output densities. Projection onto the first two coordinates contracts total variation. This proof allows the cutoff on $\|h\|_{H^4}$ in the input density and does not require its indicator to be continuous. Integrate the errors over the residual variables and angles by dominated convergence.

Now expand the squared difference in (10). After the preceding replacements, each term is an integral of a product of two profiles, one at $(y,x)$ and one conjugated at $(y',x')$, against a fixed $L^1$ density on the two copies of the base. Weak-* convergence suffices by approximating that density by finite sums of products of $L^1$ functions. The terms cancel in the limit. Finally the discarded probability contributes at most four times the squared common sup bound times $\mu\{\|h\|_{H^4}>M\}$ by the normalization of $r_h$ and $r_{h_j}$. This proves (10).

Together with (9), (10) gives strong convergence of the capped clock resolvents to the resolvent of

$$
          \frac{1}{a(h)}\int r_h(y)b(y,x_h(y))\,d\Omega(y).
 \tag{11}
$$

For example the angular fluctuation estimate at a fixed corner applies first to normalized averages with weight $r_{h_j}/A$. These have operator norm at most $\Delta e^R$. The factors $A/a(h_j)$ tend almost surely to $A/a(h)<\infty$. From every subsequence extract a further one along which (10) holds almost surely. At each such corner the capped clocks converge strongly by the fluctuation estimate and density on the particle sectors. The resolvents converge strongly over the corner law by their uniform bound. Subsequence uniqueness gives the asserted result.

## 6. Identifying the four averages

Extract a subsequence of oblique substages on which $m_j\to m$ weak-* in $L^\infty(dx)$ at this fixed cap. In band $i=(t,\pm)$, (8) gives the weak-* limit

$$
                   b_i(x)=\sum_{n=-1}^{2}p_n^\pm m(x-n\log t).
 \tag{12}
$$

Indeed $\log d-\log(1+\rho_*)\to0$ in angular measure by (3) and (6), with all shifts bounded. For a product test $\phi(y)\psi(x)$ with integrable factors, moving the shifts onto $\psi$ costs $o(1)$ by translation continuity in $L^1(dx)$ and boundedness. For the step function shifts the integrals factor over the four values. Each oscillating indicator has weak-* limit equal to its period fraction on the band, first by integration over whole periods in the height coordinate and then by $L^1$ approximation. Product tests are dense, proving (12). There is no claim of norm continuity for translations of the varying $m_j$ themselves.

The ordinary substages in (5) have a bounded profile limit along a further subsequence which depends only on $x$. By (10)–(11), the assumed common resolvent limit and [Lemma 2 on local densities](width_concentration.md), the four $b_i$ agree almost everywhere with this one function $b_0(x)$. Indeed the difference between the piecewise profile and $b_0$ gives zero after integration with $r_h$ for almost every $h$. The factor $a(h)$ is nonzero. Lemma 2 allows arbitrary measurable dependence on $y$ in this comparison. Each band has positive area.

Let $T_t$ denote the isometric translation $(T_t f)(x)=f(x-\log t)$ on $L^\infty(dx)$. Subtracting the two signs in (12), multiplying by $T_t$ and using (2) gives

$$
                    (T_t-I)(T_t-tI)(T_t-t^2I)m=0 .
$$

Since $t>1$ the last two factors are invertible by the geometric series. Hence $m$ is invariant under $T_t$ for both $t_1,t_2$. The periods generate a dense subgroup, so $m$ is constant almost everywhere by translation continuity in local $L^1$. This proves that $b_0$ is constant. The argument applies to every fixed positive rational cap, proving (1). The clock conclusion stated at the beginning now follows from (8)–(11) of [the two-resolution test](split_cutoffs.md), including the separate use of [operator quantile rigidity](quantile.md). $\square$

## 7. The exact extra condition

The result concerns convergence along the angular counts $k_j,k_j^{50}$ in their natural order in a single fixed basis. It is sufficient to check these counts at $N=k-1$ only. If the ordinary substages in (5) are physically identified and their limits have a nonconstant profile, this one nearby dual basis must fail to converge at some bounded test. No assumption that its purported limit agrees with the original is needed, since the ordinary substages are present. Conversely, if a physical definition uses **only** the original harmonic expansion, this extra basis is a consistency test outside that prescription. The result does not supply the missing convergence from (4.14) or (C.14).
