# A consistency test using two choices at each radial frequency

Keep $A,G_N,\hbar$ fixed and positive, with $0<\epsilon<1$. All comparisons use the ordinary cosine and spherical harmonic cutoffs of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), §4.4. In particular, the Gaussian widths at a given radial mode are equal across all its angular labels. The general product in (4.9) and the particular variance chosen just before (4.19) play different roles here.

**Result.** Suppose the terminal focusing operator has a genuine mode limit for the reference widths and their finite radial modifications. If its scalar function depends nontrivially on the local density, one can choose widths at the remaining radial frequencies, each within a fixed small factor of the reference width, for which a single bounded vacuum observable fails to converge. In fact the failure occurs on a dense countable intersection of open sets of choices. Conversely, mild convergence across the binary choices forces a constant terminal focus, which suffices for a nonzero infinite-rank incoming window. The precise assumptions on the limits are part of the statement. They have not been derived from v4.

## 1. The data

Write $r_0=A/(4\pi)$, $x=\log(\rho_y^2/r_0)$, $N$ for the highest cosine and $k=L+1$ for the angular cutoff parameter. At any fixed angle the active system has two oscillators per radial frequency $n=0,\ldots,N$. Suppose the positive self-adjoint terminal operators on this system, $X_{N,k}(x)$, use the same prescription for all widths, are measurable in $x$, act with identity on the other radiation modes and obey

$$
 X_{N,tk}(x+2\log t)=U_t^*X_{N,k}(x)U_t,\qquad
 (U_t f)(q)=t^{-(N+1)}f(q/t)
 \tag{1}
$$

when the two cutoffs are used. This is [the finite squeeze identity](squeeze_transfer.md), §1. It follows from the dependence on $kq,kp/\rho_y^2$ in (A.44)–(A.45b), provided that the chosen domains and ordering preserve the unitary substitution. Width independence concerns the **finite operators**. The infinite products for different widths can yield inequivalent representations.

Let $J_{N,k}=(1+X_{N,k})^{-1}$. Use fixed reference widths $\sigma_{\alpha n}>0$ for the two polarizations. For $w=(w_n)_{n\ge0}$ positive let $\Omega_{N,w}$ be the centered active Gaussian with widths $w_n\sigma_{\alpha n}$, and define

$$
 m_{N,k}^w(x)=\langle J_{N,k}(x)\rangle_{N,w},\qquad
 V_{N,k}^w(x)=\|(J_{N,k}(x)-m_{N,k}^w(x))\Omega_{N,w}\|^2 .
 \tag{2}
$$

These are bounded by one. The covariance implies, for the reference $\mathbf1=(1,1,\ldots)$,

$$
 m_{N,k}^{t\mathbf1}(x)=m_{N,tk}^{\mathbf1}(x+2\log t),\qquad
 V_{N,k}^{t\mathbf1}(x)=V_{N,tk}^{\mathbf1}(x+2\log t).
 \tag{3}
$$

Fix two rational multipliers $t_1,t_2>1$ with irrational log ratio. For example take $3/2,4/3$. They can be arbitrarily close to one. For even $d\ge2$, use $(d+1)/d,(d+2)/(d+1)$. Equality of positive powers with exponents $a,b$ would give $(d+1)^{a+b}=d^a(d+2)^b$, impossible by parity. Choose $N_j\to\infty$ and $k_j\to\infty$, with $k_j$ divisible by the two denominators. In the example $3/2,4/3$ one can take $N_j+1=k_j=6j$.

For each multiplier consider the separate space $\mathcal W_t=\{1,t\}^{\mathbb N_0}$ with product topology. A cylinder fixes finitely many entries. An eventually constant sequence has all entries equal to the same value from some index on.

## 2. A precise alternative

Suppose the following statements hold.

* For the reference widths and each of the three angular paths $k_j,t_1k_j,t_2k_j$ the means converge to a common measurable $m$ in $L^1$ on compact $x$ intervals, $m>0$ almost everywhere, and the variances converge to zero there in $L^1$.
* On the single path $k_j$ the variances converge to zero in local $L^1$ for each **eventually constant** choice from either binary space. No limits for the other means or variances are assumed.

The first statement identifies the candidate terminal operator $(m^{-1}-1)I_{\rm rad}$ on each local density fiber. See §4 for sufficient operator hypotheses.

**Theorem.** Either $m$ is constant almost everywhere or for at least one of the two multipliers there is a **single bounded interval $I$ with rational endpoints** on which

$$
 b_j(w)=\frac1{|I|}\int_I m_{N_j,k_j}^w(x)\,dx
 \tag{4}
$$

fails to converge on a dense countable intersection of open sets in $\mathcal W_t$. For such $w$, along two subsequences even the weak operator limits of these terminal resolvents cannot agree in the corresponding corner and radiation representation. The conclusion about weak limits means incompatible subsequential data, whether or not a subsequential limit is itself a resolvent.

Thus convergence of (4) for all rational intervals on a nonmeager set of width choices in **each** binary space suffices for constancy. The nonmeager set may depend on the interval. A countable list consisting only of eventually constant choices does not suffice.

**Proof.** Two width sequences $w,w'$ that agree after finitely many entries have active Gaussian overlap, for all large $j$,

$$
 a(w,w')=\prod_{\{n:w_n\ne w'_n\}}\frac{2w_n w'_n}{w_n^2+(w'_n)^2}>0 .
$$

There are two active oscillators at each $n$, irrespective of the count $k_j^2$ of angular labels. The overlap of the **global** vacuum vectors could vanish. Take the single matrix element of $J$ between the active vacua in both orders to get

$$
 a(w,w')|m^w_{N_j,k_j}-m^{w'}_{N_j,k_j}|
       \le \sqrt{V^w_{N_j,k_j}}+\sqrt{V^{w'}_{N_j,k_j}} .
 \tag{5}
$$

For each fixed finite modification of either constant sequence the right side tends to zero locally in $L^1$. Thus the eventually-one means converge to $m$ and the eventually-$t$ means to $m(\cdot+2\log t)$ by (3). Each such class is dense in $\mathcal W_t$.

If $m$ equals both translates almost everywhere, the translations generate a dense subgroup of the real line. Translation continuity in local $L^1$ gives invariance under all translations. Convolution with approximate identities shows $m$ is constant almost everywhere. Otherwise fix a multiplier for which the two limit functions differ. Some bounded rational interval $I$ distinguishes their integrals, by the fundamental theorem of calculus for the indefinite integral. Denote the two different means on $I$ by $b,b'$.

Each function $b_j$ depends on a finite prefix. For each $z\in\{b,b'\}$ and positive integer $d$, the set

$$
 \bigcup_{j\ge d}\{w:|b_j(w)-z|<1/d\}
 \tag{6}
$$

is open and dense, since it contains the dense class with limit $z$. Their intersection is dense by completeness of the compact product space. On that intersection there are subsequences approaching both values. One can also build a single bad sequence by alternately extending a prefix with ones and with $t$ until the two tests hold to successively higher accuracy. Each chosen prefix need only extend beyond the largest radial frequency yet tested.

For the weak operator assertion fix $y$ and use the full centered corner measure $\mu$ of [the scalar analysis](scalar.md), §6. The pushforward of $x_y$ has a density $p_y$ strictly positive and finite almost everywhere on the real line by conditioning on the dipole in direction $y$. Test on the vector with corner factor

$$
    \frac{1_I(x_y)}{\sqrt{|I|p_y(x_y)}}
$$

and radiation vacuum in the representation of $w$. Its norm is one and its expectation is (4). Null sets of the density can be ignored. If harmonic corner truncations are used at finite stages, the same expectation differs by $o(1)$ by the conditional change of variables in [the scalar analysis](scalar.md), §6. This gives incompatible subsequential values for a single fixed vector. $\square$

## 3. Consequences for the incoming clock

If $m$ is constant, the first hypothesis gives a finite terminal bound $M=m^{-1}-1$ for the reference widths, provided that this is the physical terminal operator. Assume the cumulative positive square in (4.16) is realized in form order up to this terminal cut. Earlier operators then lie between $0$ and $M I$. In (5.5), with $\Delta=1-\epsilon$, the clock form satisfies

$$
 \Delta A\|\hat a^{-1/2}\psi\|^2
 \le q[\psi]\le \Delta A e^M\|\hat a^{-1/2}\psi\|^2.
 \tag{7}
$$

For any fixed $\ell>\Delta e^M\sqrt{r_0}$ choose $a_*$ with $\Delta A e^M/\ell<a_*<\sqrt{4\pi A}$. The corner event $a>a_*$ has positive probability near the zero log-area field. Its indicator times arbitrary radiation vectors gives an infinite-dimensional space with Rayleigh quotients strictly below $\ell$. By the spectral theorem the projection onto $[0,\ell]$ has infinite rank, also in the full representation if (5.6) holds. This uses one fixed $A,G_N,\hbar,\ell$. When a particular smaller threshold is prescribed, (7) alone need not determine its rank.

As a contrapositive, if all fixed finite windows have finite rank and the reference limit and order hold, then the terminal focus cannot satisfy the stated consistency tests. Either some eventually constant choice violates concentration, or on a dense countable intersection of open sets of one of the two binary spaces a fixed bounded test has no limit. This conclusion concerns the proposed **mode construction** and acknowledges the other possibilities, including failure of the reference limit itself.

## 4. When operator convergence supplies (2)

It suffices for the terminal resolvents at parameters $1$ and $2$ to converge weakly to those of the **same** positive self-adjoint operator for almost every fixed angle on the needed paths and eventually constant choices, in the Fock space of that choice with full or harmonically truncated corners. In fact, any countable set of positive parameters with an interior accumulation point and a common resolvent limit also suffices.

For $J=(1+X)^{-1}$, $(2+X)^{-1}=J(1+J)^{-1}$. Set $B_j=1+J_j$ and $B=1+J$. Weak convergence gives both $B_j\to B$ and $B_j^{-1}\to B^{-1}$. For any $\phi$,

$$
 \langle (B_j-B)\phi,B_j^{-1}(B_j-B)\phi\rangle
 =\langle\phi,(B_j-2B+BB_j^{-1}B)\phi\rangle\to0 .
$$

Since $B_j^{-1}\ge I/2$, the convergence of $J_j$ is strong. The same proof works with any two distinct parameters after rescaling and replacing the coefficient of $J_j$. For the accumulation point version one may alternatively use the resolvent identity theorem on the right half-plane and local uniform boundedness of scalar matrix elements.

For the active and local-density prescription, at each angle any weak limit along such a sequence is a scalar function of $x_y$ on radiation. The probability of an active particle tends to zero on each fixed-label finite string by the bound $O(k_j^{-2})$ per occupied label. Vacuum compression therefore determines all matrix elements. A bounded weak-* subsequential limit of the mean functions gives multiplication by that function of $x_y$ on the full corner and radiation space, using the change of variables above. The strictly positive density $p_y$ makes the function unique almost everywhere. The same finite means are used at every angle, so common operator convergence on different paths gives the same function. A genuine resolvent has zero kernel, hence its multiplier is strictly positive almost everywhere.

Strong convergence on the full Gaussian gives

$$
 \int_{\mathbb R}\big(V^w_{N_j,k_j}(x)+|m^w_{N_j,k_j}(x)-m^w(x)|^2\big)p_y(x)\,dx\to0 .
$$

For truncated corners one first compares the limit function evaluated at the truncated and full coordinates. Approximate it by bounded continuous functions on compact intervals and use total variation convergence of the laws and almost sure convergence of the coordinates. The uniformly bounded finite integrands can then be tested against $p_y$ in place of the truncated law. Strict positivity of $p_y$ and boundedness imply the local Lebesgue estimates in §2. For general Fock spaces at distinct widths this calculation occurs separately in each space.

The bounded test (4) concerns the **terminal pointwise** resolvent. V4's (C.14) raises a cap on an integrated form. It does not impose the convergence in this section on one choice of widths, much less on the binary mixtures. Nor does agreement of all angularly integrated clocks automatically establish the two pointwise resolvent limits. This is the scope of the alternative.
