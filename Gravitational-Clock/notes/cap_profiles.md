# Exact tests using the vacuum mean at a bounded focusing cap

Fix the physical parameters of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), including area $A>0$, $G_N$, $\hbar$ and $0<\epsilon<1$. This note combines angular concentration with the local-density criterion of [the scalar analysis](scalar.md), §6. It gives a necessary and sufficient condition using finite vacuum expectations. It requires neither a separate limiting focusing operator at each angle nor a rate in the mode cutoff. We distinguish iterated limits, arbitrary growth of the cap, and identification with the physical clock in (5.5).

## 1. Assumptions and the quantity to compute

Use $d\sigma=d\Omega/(4\pi)$, $\Delta=1-\epsilon$, $r_0=A/(4\pi)$ and the real centered log-area Gaussian of (4.9), (A.48a). Assume independent positive widths in all nonconstant real harmonics with $\mathbb E\|h\|_{H^4(S^2)}^2<\infty$. Put

$$
 r_h(y)=r_0 e^{h(y)}/\int e^h d\sigma,\qquad
 x_h(y)=\log(r_h(y)/r_0),\qquad
 a(h)=\int\sqrt{r_h(y)}\,d\Omega(y).
$$

At resolution $j$ use $h_j=h$ or any corner approximation with $h_j\to h$ almost surely in $C^1$. The full successive harmonic truncations satisfy this by the summable $H^4$ variances and Sobolev embedding. We work in the same corner coordinate representation throughout, and with the radiation Fock representation of §4.4. The angular cutoff $L_j\to\infty$. The retained radial cutoffs may grow at any relative rate.

Assume the bounded factors $e^{\min(X_j(x,v),R)}$ of the focus use the angular evaluation direction in each retained radiation channel, with identity on its orthogonal complement, and after rotation use the corner and angle only through $x=x_{h_j}(y)$. The direction is the vector of real harmonics $\sqrt{4\pi}\,Y_{\ell m}(y)/(L_j+1)$. The equal angular widths give the same centered active Gaussian $\Omega_j$ at each angle. The spectral factors are measurable, nested in the cap $R$, and between $I$ and $e^R I$. The active-space and corner assumptions apply to the bounded operators resulting from the chosen domain prescription. They have classical motivation in (A.44)–(A.45b), but Weyl ordering on a core by itself would not imply them. Corner mixing is outside this note.

For each finite resolution and positive integer $R$ compute the **one-dimensional profile**

$$
 F_{j,R}(x)=\int_\epsilon^1
       \langle\Omega_j,e^{\min(X_j(x,v),R)}\Omega_j\rangle\,dv,
 \qquad
 I_{j,R}(\eta)=\int_{-\eta}^{\eta}F_{j,R}(x)\,dx .
 \tag{1}
$$

The expectation is taken after the bounded spectral calculus. These numbers satisfy $\Delta\le F_{j,R}\le\Delta e^R$. Let $T_{j,R}$ be the resulting capped clock with the weights of (5.5), using $h_j$. Write $B_{j,R}(p)=p(p+T_{j,R})^{-1}$ for $p>0$. For an uncapped form use the resolvent on the closure of the form domain and zero elsewhere, as in (C.14). All powers of $\rho$ and $a$ act by multiplication here.

**Theorem 1.** For any fixed $R$, the following three statements are equivalent.

1. $B_{j,R}(p)$ has a weak operator limit at one $p>0$.
2. $F_{j,R}$ has a weak-* limit $F_R$ in $L^\infty(\mathbb R,dx)$.
3. At every $p>0$, $B_{j,R}(p)$ converges strongly to multiplication on corners by $p/(p+b_R(h))$, tensored with radiation identity, where

$$
 b_R(h)=\frac{1}{a(h)}\int r_h(y) F_R(x_h(y))\,d\Omega(y).
 \tag{2}
$$

From any sequence of resolutions one can extract a common subsequence for all integer caps on which these statements hold.

**Theorem 2.** On any such common sequence put $F=\sup_R F_R$, taking increasing representatives up to null sets. Let $b$ be given by (2) with $F$ in place of $F_R$. The iterated limit of the bounded resolvents as $R\to\infty$ is multiplication by $p/(p+b)$, zero on $\{b=\infty\}$. Every finite window then has rank zero or infinity. Some fixed finite window survives **if and only if**

$$
 \exists\eta>0:\qquad
            \sup_{R\in\mathbb N}\lim_{j\to\infty} I_{j,R}(\eta)<\infty .
 \tag{3}
$$

The limiting form has dense domain if and only if the bound holds for every $\eta>0$. The limits in (3) are along the common sequence. If the bounded resolvent limits at each cap agree with the physical capped clock and the cap removal is (C.14), (3) is an exact survival test for (5.6)–(5.7). In that case a positive result in (3) disproves (5.48c) at some fixed threshold. A zero incoming window does not decide the remaining GNS sectors.

**Theorem 3.** Without assuming convergence at any cap, the following condition is necessary and sufficient for strong loss of every fixed finite window along **every** simultaneous cap schedule $R_j\to\infty$:

$$
 \boxed{\displaystyle
 \text{For every }\eta>0,\qquad
          \sup_{R\in\mathbb N}\liminf_{j\to\infty} I_{j,R}(\eta)=\infty .}
 \tag{4}
$$

The sufficiency includes uncapped finite forms with the convention above. Failure of (4) gives an increasing schedule as slow as desired along a subsequence, with a nonzero limiting resolvent and diverging ranks at some fixed finite threshold on that subsequence. This direction does not promise survival along the uncapped sequence. The distinction between the two orders of limits is essential.

## 2. Why a bounded profile gives a strong limit

First fix $h$ such that $h_j\to h$ in $C^1$. Put $w_j(y)=4\pi r_{h_j}(y)/a(h_j)$. These weights are uniformly bounded at this corner. Let

$$
 b_{j,R}(h)=\int w_j(y)F_{j,R}(x_{h_j}(y))\,d\sigma(y).
$$

For every fixed radiation vector $\Phi$ and fixed $R$ one has

$$
 \|(T_{j,R}(h)-b_{j,R}(h)I)\Phi\|\longrightarrow0 .
 \tag{5}
$$

This is the fixed-cap version of [angular averaging](angular_average.md), proved here for clarity. Take a unit finite-label vector of degree $m$. Its norm outside the active vacuum is $O_\Phi((L_j+1)^{-1})$ uniformly in $y$, since that probability is bounded by the expected active particle count and each fixed harmonic label has squared overlap $O((L_j+1)^{-2})$. The time-integrated capped operator and its vacuum mean have norm at most $\Delta e^R$. On the active-vacuum part their difference gives an active vector with only positive occupations tensored with the spectator contraction of $\Phi$ of norm at most one and degree $m$. Write $v_{y,n}$ for its degree-$n$ active component, $n\ge1$, so $\sum_n\|v_{y,n}\|^2\le\Delta^2 e^{2R}$.

Against a unit vector of total degree $m+n$, first project the test to active count $n$. The mean squared norm of that projection in $d\sigma$ is at most $(m+n)/(n(L_j+1)^2)$, because the count projection is bounded by the count divided by $n$ and the mean one-particle projection is at most $(L_j+1)^{-2} I$. The latter is just harmonic orthogonality. Cauchy–Schwarz thus bounds the squared norm of the integrated degree-$(m+n)$ output by

$$
 \frac{m+1}{(L_j+1)^2}\int |w_j(y)|^2\|v_{y,n}\|^2d\sigma(y).
$$

Sum over orthogonal total degrees and pass by density using the uniform fiber bound. This proves (5).

### Angular pushforwards are stable in total variation

Almost surely the critical set of $x_h$ has sphere area zero. At each point the two components of its gradient have a nondegenerate Gaussian law already from the dipoles, and Fubini applies. Fix such an $h$. Then

$$
 \mu_h=(x_h)_*\big(r_h\,d\Omega/a(h)\big)
$$

has an $L^1(dx)$ density of compact support. Moreover $\|\mu_{h_j}-\mu_h\|_{\rm TV}\to0$. The latter conclusion only requires that the limiting profile have a null critical set.

Here are the details. Cover the regular part by relatively compact coordinate rectangles on each of which a partial derivative of $x_h$ is bounded away from zero, with fixed sign. On a finite collection covering all but an arbitrarily small area choose smooth subordinate weights with sum between zero and one and equal to one off a set of comparably small area. This follows by first covering a compact subset of the regular part. In each rectangle use coordinates $(t,z)$ with $|\partial_t x_h|\ge c>0$. The bound holds with $c/2$ for $x_{h_j}$ eventually. For fixed $z$ substitute $s=x_{h_j}(t,z)$. The weighted integrand divided by $|\partial_t x_{h_j}|$, evaluated at the inverse and extended by zero outside the image interval, gives a density in $(s,z)$. These densities have a common compact bound on their supports and converge almost everywhere by $C^1$ convergence and convergence of the inverse maps in the interiors. The image endpoints are null in $(s,z)$. Dominated convergence gives $L^1$ convergence there and after integration in $z$. The omitted measures have arbitrarily small total mass uniformly for large $j$, proving the claim. Absolute continuity of $\mu_h$ follows by the same local change of variables on the regular part.

Now suppose $F_{j,R}\to F_R$ weak-*. Since the profiles are uniformly bounded,

$$
 b_{j,R}(h)=\int F_{j,R}\,d\mu_{h_j}
              =\int F_{j,R}\,d\mu_h+o(1)\longrightarrow b_R(h).
 \tag{6}
$$

The $o(1)$ holds even for highly oscillatory profiles. Equations (5)–(6) give strong convergence of the capped fiber operators to the scalar, hence of their bounded resolvents. Domination by one gives strong convergence over the full corner space, with no global upper bound on $1/a(h)$. This proves implication 2 to 3 in Theorem 1, and 3 implies 1.

## 3. A scalar clock determines the entire bounded profile

We prove the injectivity needed for the converse. Suppose bounded functions $F_1,F_2$ give the same multiplier (2) at almost every corner. Write

$$
 g(r)=r\big(F_1(\log(r/r_0))-F_2(\log(r/r_0))\big),\qquad r>0 .
$$

Then $\int g(r_h(y))d\sigma(y)=0$ almost surely. This holds at **every smooth mean-free $h$ with null critical set**. In fact the argument for (6) proves continuity of the integral at each such profile in the $C^1$ topology. Every $C^1$ neighborhood of a smooth mean-free profile has positive Gaussian probability, by finite harmonic approximation, positivity of the finite Gaussian densities, and independent tail control in $H^4$. Hence such a profile is a $C^1$ limit of profiles satisfying the identity.

Take any $0<a<r_0<b<\infty$. Let $w$ be any smooth strictly positive density on $[a,b]$ of integral one and mean $r_0$. These exist by varying an exponential tilt from concentration at $a$ to concentration at $b$. If $W$ is its cumulative distribution function, set

$$
 r_*(y)=W^{-1}\big((1+y_3)/2\big),\qquad
 h_*(y)=\log r_*(y)-\int\log r_*\,d\sigma .
$$

Then $r_{h_*}=r_*$ by the mean constraint. The function $h_*$ is smooth with critical set contained in the two poles. It follows that $\int_a^b g(r)w(r)\,dr=0$. At one fixed such $w$ perturb by small multiples of every smooth compactly supported function with zero integral and zero first moment. Both signs remain admissible. Thus $g$ annihilates these test functions and is affine almost everywhere on $(a,b)$. Explicitly, subtract a linear combination of two fixed bumps with independent moment vectors from any test to reduce to zero moments. The original mean constraint now gives $g(r)=d(r-r_0)$. By nested exhaustion the same constant $d$ works on $(0,\infty)$.

Consequently $F_1(x)-F_2(x)=d(1-e^{-x})$ almost everywhere, forcing $d=0$ by boundedness on the whole line. The boundedness is a genuine use of the cap. On a restricted density band the one-dimensional ambiguity need not vanish.

At fixed $R$ every subsequence of the profiles has a weak-* convergent subsequence since the $L^\infty$ ball is weak-* compact metrizable with separable predual $L^1(\mathbb R)$. If statement 1 of Theorem 1 holds, any two such limits give the same resolvent multiplier by (6). Inverting the strictly decreasing scalar resolvent function recovers equal values of (2), and injectivity gives equal profiles. Thus the whole bounded sequence converges weak-*. Diagonal selection over positive integer caps proves the last assertion of Theorem 1.

## 4. Removing the cap and testing the limit

Cap monotonicity passes to the weak-* limits by testing against nonnegative $L^1$ functions. Modify on one null set to obtain increasing $F_R$. The absolute continuity just proved makes (2) independent of these choices almost surely. Monotone convergence gives $b_R\uparrow b$ and the resolvent convergence of Theorem 2. The finite-window projection multiplies by $1_{\{b\le\ell\}}$ tensored with the identity on radiation. Hence it is zero if the event is null, and has infinite rank otherwise. At every bounded interval $I$,

$$
 \int_I F\,dx=\sup_R\lim_j\int_I F_{j,R}\,dx .
 \tag{7}
$$

For completeness we recall both sides of the integrability argument from [the scalar analysis](scalar.md), §6. Almost surely the regular density is nonconstant with mean $r_0$, so $x_h$ takes values on both sides of zero. On each compact subinterval of the interior of its range the pushforward $\mu_h$ dominates a positive multiple of Lebesgue measure. Join points below and above the desired interval by an embedded smooth arc. On a narrow surrounding strip all parallel arcs still join values bracketing the interval. Along each arc the map $x_h$ is Lipschitz with a common finite constant $K$, so the preimage of any Borel subset of that interval has length at least its measure divided by $K$. The strip has a positive lower bound on the area Jacobian and on the density weight. This proves domination. A single such corner with $b<\infty$ therefore forces local integrability through zero. For the density assertion, every prescribed compact interval is bracketed by $x_h$ throughout an open neighborhood of a sufficiently large dipole $h(y)=t y_3$, since the endpoint values are $\pm t-\log(\sinh(t)/t)$. Each such event has positive probability. Almost sure finiteness of $b$ therefore requires local integrability on the whole line.

Conversely, on $\{\|h\|_\infty\le n\}$, one has $|x_h|\le2n$ and the density weights are bounded. At fixed $y$, condition on the complement of the single dipole coordinate in the direction $z\mapsto y\cdot z$. Its conditional Gaussian variance is bounded below uniformly in $y$. The derivative of $x_h(y)$ in this coordinate is

$$
 \frac1A\int(1-y\cdot z)\,r_h(z)\,d\Omega(z)\ge e^{-2n}
$$

on the event, and strictly positive everywhere. Change of variables gives a uniform finite upper bound on the restricted density of $x_h(y)$ there. Tonelli therefore implies $b<\infty$ almost surely on the event when $\int_{-2n}^{2n}F(x)dx<\infty$. For one sufficiently small positive $n$ the event has positive probability. For integer $n$ tending to infinity these events exhaust the corner law. Since the closure of the finite-cost domain is exactly the space supported on $b<\infty$ by spectral truncation, this and (7) prove Theorem 2. The threshold and equality tests (5)–(6) of the scalar analysis also apply using its radial function $r\mapsto F(\log(r/r_0))$.

## 5. All schedules and the order of the scalar limits

Assume (4). Start with any subsequence of resolutions and extract a further one as in Theorem 1 for every integer cap. By (7) the resulting $F$ fails (3) and $b=\infty$ almost surely. If $R_j\to\infty$, for every fixed $R$ eventually

$$
 0\le B_{j,R_j}(p)\le B_{j,R}(p).
$$

This uses form order for the clocks and the variational formula for the resolvent. The same holds for the uncapped form by increasing caps, including a nondense limiting domain. On the selected subsequence take diagonal matrix elements, pass to the fixed-cap limit on the right, then send $R$ to infinity. Its limit is zero. Positive contractivity implies strong convergence to zero. Every subsequence has such a further subsequence, proving the full result. The spectral bound $1_{[0,\ell]}(T)\le(1+\ell/p)p(p+T)^{-1}$ gives strong loss of all fixed windows.

If (4) fails, there are $\eta>0$ and $M<\infty$ with $\liminf_j I_{j,R}(\eta)\le M$ for every fixed integer $R$. Recursively select increasing indices $j_n$ with $I_{j_n,n}(\eta)\le M+1$. All lower caps at $j_n$ have the same bound. Take a further subsequence giving limits for every fixed integer cap. Equation (7) now gives (3), so its iterated resolvent limit is nonzero. To turn this into a simultaneous schedule, take a countable dense set of unit tests and one $p>0$. Choose successively an index from that subsequence far enough out that the cap-$n$ resolvent acts within $1/n$ of its fixed-cap limit on the first $n$ tests. Along these indices use cap $n$, continuing with that cap until the next selected index. The selected indices may be arbitrarily far apart. The resulting resolvents converge strongly on the selected subsequence to the nonzero iterated limit by the triangle inequality and contractivity.

Choose a finite $\ell$ with $\Pr\{b<\ell\}>0$ and $\Pr\{b=\ell\}=0$. The spectral projection above or equal to $p/(p+\ell)$ for the bounded resolvent converges strongly to the corresponding projection of the limit by continuous approximation at this continuity point. This is precisely the clock window extended by zero where needed. Its limit has infinite rank. Applying the projections to arbitrarily many fixed orthonormal vectors in that range gives linearly independent images eventually, proving the rank assertion in Theorem 3.

## 6. What this leaves to the nonlinear fields

The test (4) contains the spectral caps of the original positive focus if that realization satisfies §1. In particular

$$
 F_{j,R}(x)=\Delta+\int_0^R e^t
     \int_\epsilon^1
        \|1_{(t,\infty)}(X_j(x,v))\Omega_j\|^2\,dv\,dt .
$$

Only finite vacuum spectral probabilities occur. The terminal and earlier comparison in [the squeeze analysis](squeeze_transfer.md), §§2 and 6, is one sufficient route to control (1). Large uncapped means, or lower bounds for a column compressed to finitely many input occupations, do not determine these probabilities. The v4 cap limit (C.14) is for a specified increasing family of closed forms. It does not by itself identify any sequence of mode limits with that family, or establish which side of (3) or (4) the full ordered nonlinear fields satisfy.

## 7. The same sequence with three limits

A scalar example isolates the order-of-limits issue. At step $j$ use focus $2j\log 2$ times the identity on the final interval of length $\Delta\,2^{-j}$ and zero earlier. It is positive and nondecreasing. A smooth nondecreasing transition of width at most $\Delta\,2^{-3j}$ changes every profile by at most $\Delta\,2^{-j}$, since the integrand is bounded by $2^{2j}$. For the step, at any cap $k\log 2$,

$$
 \Delta^{-1}F_{j,k\log 2}(x)=1+2^{-j}(2^{\min(k,2j)}-1).
$$

Every fixed cap gives the limiting profile $\Delta$. The schedules $k=\lfloor j/2\rfloor,j,2j$ give limiting profiles $\Delta,2\Delta,\infty$ respectively. With the full corner field at every step, the costs are exactly $A F_{j,k\log 2}/a(h)$. Thus for any single threshold strictly between $\Delta\sqrt{r_0}$ and $2\Delta\sqrt{r_0}$ the first limiting window has infinite rank and the other two have zero rank. The last schedule loses every finite window. The first two limits have dense form domain. This example replaces the dynamics and satisfies the local dependence and cap conditions of §1. It is a check on the logic of taking limits. The [finite controls](../checks/check_profile.py) verify the formulas with rational arithmetic.
