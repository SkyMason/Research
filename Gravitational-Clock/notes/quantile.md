# Rigidity of ordered operator paths with a scalar spectral average

## 1. The theorem

Let $0\le T_t\le I$ for $0<t<1$ be a measurable family of self-adjoint operators on a nonzero separable Hilbert space, nondecreasing in operator order. Suppose a probability measure $\mu$ on $[0,1]$ satisfies

$$
       \int_0^1 f(T_t)\,dt=\left(\int f\,d\mu\right) I
       \qquad(f\in C[0,1]).
 \tag{Q1}
$$

The integral is weak. Equivalently, all unit vectors have the same spectral law after averaging over time. It is enough that each integral is scalar, since one fixed vector then determines $\mu$.

**Theorem.** Almost everywhere,

$$
       T_t=q_\mu(t) I,\qquad
       q_\mu(t)=\inf\{\lambda:\mu([0,\lambda])\ge t\}.
 \tag{Q2}
$$

The theorem requires neither a trace nor eigenvectors at the spectral edges. The set of times with a nonscalar operator in an ordered representative is at most countable.

The distinction between operator order and increasing spectral projections matters. No commutativity is assumed. In the application below $T_t=I-(1+X_t)^{-1}$ for a cumulative positive quadratic form $X_t$. Inverse order gives the required monotonicity, while the projections $1_{\{X_t>R\}}$ need not be increasing a priori.

If the order holds only for almost every pair of times, use a nondecreasing representative. Indeed, for each vector in a countable dense rational linear space the scalar quadratic values are ordered on their Lebesgue points by averaging over disjoint ordered intervals. On the intersection of these full-measure sets the operators are ordered by density. Fill gaps by one-sided strong limits, which exist for bounded monotone families by the inequality $\|Du\|^2\le\langle u,Du\rangle$ for $0\le D\le I$.

## 2. The conditional operator inequalities

Fix a cut $0<c<1$ and write $T=T_c$. By testing (Q1) on vectors and uniqueness of finite measures, for every Borel set $E$,

$$
 P_s(E)=1_E(T_s),\qquad
 \int_0^1 P_s(E)\,ds=\mu(E)I.
$$

There are weakly measurable positive contractions $F(\lambda)$ with

$$
        \int_0^c P_s(E)\,ds=\int_E F(\lambda)\,d\mu(\lambda),
        \qquad \int F\,d\mu=cI .
 \tag{Q3}
$$

For the construction take scalar Radon–Nikodym derivatives of the matrix elements on a countable dense rational complex linear space. The operator measure lies between zero and $\mu(E)I$. Thus on one common full-measure set these derivatives are sesquilinear over the rational complex numbers and their quadratic values lie between zero and the squared vector norm. Extension by continuity gives the claimed operators.

Write $Q(\lambda)=I-F(\lambda)$. The key inequalities are

$$
 F(\lambda)(T-\lambda I)F(\lambda)\ge0,\qquad
 Q(\lambda)(T-\lambda I)Q(\lambda)\le0
 \qquad (\mu\text{-a.e. }\lambda).
 \tag{Q4}
$$

These are assertions about compressions by positive contractions, before any conclusion about projections.

**Proof.** For an interval $E$ of length $\delta$ with $p=\mu(E)>0$ and any $\lambda\in E$, put

$$
       M_t=p^{-1}\int_0^t P_s(E)\,ds .
$$

Then $0\le M_t\le I$, $M_0=0$, $M_1=I$. For a unit vector $u$ let $z(t)=M_tu$. It is absolutely continuous with derivative $P_t(E)u/p$ almost everywhere. Integration by parts with the monotone family $T_t$ gives

$$
 \langle z(c),(T-\lambda I)z(c)\rangle
 \ \ge\ 2\operatorname{Re}\int_0^c
                \langle z'(s),(T_s-\lambda I)z(s)\rangle\,ds
 \ \ge\ -2\delta/\sqrt p .
 \tag{Q5}
$$

To see the first inequality, telescope on a partition, using the operator at the right endpoint on each interval for the change in $z$ and dropping the nonnegative change in the operator at the previous vector. As the mesh shrinks the right endpoint operators converge strongly at almost every $s$. Indeed bounded monotonicity gives strong one-sided limits, and a countable dense set of scalar quadratic values detects all jumps. Use dominated convergence with $\|z'\|$ integrable. The second inequality uses

$$
  \|(T_s-\lambda I)P_s(E)u\|\le\delta\|P_s(E)u\|,\qquad
  \int_0^1\|P_s(E)u\|^2 ds=p .
$$

The same calculation for $z(t)=(I-M_t)u$ on $[c,1]$, where $z(1)=0$, gives the upper bound $2\delta/\sqrt p$ for the second compression in (Q4) with $F$ replaced by $M_c$.

Use dyadic bins of length $\delta=2^{-n}$, assigning endpoints to one bin. The squared error $4\delta^2/p$ has $\mu$-integral at most $4\delta$ over the positive-mass bins, so it tends to zero almost everywhere. Also $M_c u$ on each bin is the bin average of $F(\lambda)u$. This latter function is strongly measurable by separability. Its averages converge in $L^2(d\mu;\mathcal H)$ by approximation by dyadic step functions and contractivity of averaging. Along one subsequence there is pointwise norm convergence almost everywhere simultaneously for a countable dense set of $u$, hence strong operator convergence by the contraction bound. Thus the products in (Q5) pass to the limit, proving (Q4). $\square$

## 3. A comparison at the two spectral edges

Let $a=\sup\sigma(T)$ and $b=\inf\sigma(T)$, and assume $a>b$. Take unit approximate eigenvectors $u_n,w_n$ at $a,b$ respectively, so

$$
 \|(T-aI)u_n\|+\|(T-bI)w_n\|\longrightarrow0.
$$

At $\lambda<b$, (Q4) implies $F=I$. At $\lambda>a$ it implies $F=0$. For $b<\lambda<a$, subtract the second compression in (Q4) from the first to obtain

$$
          F(T-\lambda I)+(T-\lambda I)F-(T-\lambda I)\ \ge\ 0 .
$$

Testing at $u_n,w_n$ gives

$$
 \liminf_n\langle u_n,Fu_n\rangle\ge\tfrac12,\qquad
 \limsup_n\langle w_n,Fw_n\rangle\le\tfrac12 .
 \tag{Q6}
$$

There is a second pair of bounds on this interval. As operators,

$$
 \begin{aligned}
 T&\ge bI+(a-b)|u_n\rangle\langle u_n|-o(1)I,\\
 T&\le aI-(a-b)|w_n\rangle\langle w_n|+o(1)I .
 \end{aligned}
$$

For example decompose along $u_n$ and its orthogonal complement. The off-diagonal block and the error in the top diagonal entry tend to zero, and the complementary compression is at least $bI$. Inserting the first bound in $Q(T-\lambda I)Q\le0$ at $u_n$ gives

$$
 (a-b)\langle u_n,Q u_n\rangle^2
       \le (\lambda-b+o(1))\|Q u_n\|^2
       \le (\lambda-b+o(1))\langle u_n,Q u_n\rangle .
$$

Use the other bound for $F(T-\lambda I)F\ge0$ at $w_n$. We find

$$
 \liminf_n\langle u_n,Fu_n\rangle\ge\frac{a-\lambda}{a-b},
 \qquad
 \limsup_n\langle w_n,Fw_n\rangle\le\frac{a-\lambda}{a-b}.
 \tag{Q7}
$$

In particular the liminf of the difference is **strictly positive** in the interior except possibly at its midpoint, by combining (Q6) and (Q7).

At $\lambda=b$ the range of $Q$ lies in $\ker(T-bI)$ by (Q4), hence $Qu_n\to0$. At $\lambda=a$ the range of $F$ lies in $\ker(T-aI)$, hence $Fw_n\to0$. The liminf of the same difference is therefore nonnegative everywhere up to the null set of (Q4). Its integral is at most zero by Fatou and (Q3). It follows that

$$
          \mu\big((b,a)\setminus\{(a+b)/2\}\big)=0 .
$$

If $\mu\{b\}>0$, take any unit bottom eigenvector as the constant sequence $w_n$, when such vectors exist. The same zero integral of the liminf implies $\langle w_n,F(b)w_n\rangle=1$ at that atom. Together with the range statement for $Q(b)$ this gives $F(b)=I$, also true directly if the kernel is zero. Likewise $F(a)=0$ whenever $\mu\{a\}>0$. Thus if the midpoint had positive mass, (Q3) would make its $F$ scalar, since all other terms in that integral are scalar. No scalar positive contraction can satisfy both inequalities in (Q4) at an interior point when $a>b$. We conclude

$$
        \mu((b,a))=0,\qquad c=\mu([0,b]) .
 \tag{Q8}
$$

For any rational $r\in(b,a)$ we then have $c=\mu([0,r])$. Only countably many cuts can have $a>b$. At the other cuts the scalar values are nondecreasing and have law $\mu$ by (Q1). They equal the quantile almost everywhere, proving (Q2). $\square$

The result extends to arbitrary Hilbert spaces if (Q1) holds weakly for an ordered path. At any fixed nonscalar cut $c$, choose two unit vectors distinguishing quadratic values of $T_c$. Generate their closed separable reducing space for $T_c$ and the countably many operators at rational times. The rational strong limits from below and above agree on this space away from a countable set, by the scalar jump argument on a countable dense set. The operator $T_s$ is between these two limits, so positivity forces its action on the space to agree with both there. Thus this subspace reduces the path almost everywhere. Apply (Q8) on it, retaining the cut $c$. The possible exceptional cuts are still in the same countable set determined by $\mu$.

**Nonseparable extension.** The result for an everywhere-ordered path holds on any Hilbert space, with the same exceptional countable set in (Q8). For a nonscalar cut $c$, start with two unit vectors whose expectations there differ and take the closed span generated by applying finite words in $T_c$ and the operators at rational times. This is a separable reducing subspace for those operators. The left and right limits along rational cuts restricted to this space agree except at countably many times, as can be checked on a countable dense set. At those times of agreement the full operators also preserve the subspace. Indeed the strong limits along rationals on the full space trap $T_t$ in order, so the positive difference from the lower limit has zero quadratic value and hence zero action on the subspace. Fill the remaining times on the subspace by monotone limits, retaining $T_c$ at the distinguished cut. The restricted path satisfies (Q1) since the original operators agree there almost everywhere with that restriction, including their continuous functional calculi. Apply (Q8) in that subspace. The possible values of $c$ depend only on $\mu$, regardless of the choice of subspace.

## 4. What ordinary full-time caps determine at one choice of widths

Use the notation and finite angular and corner hypotheses of [the concentration test](width_concentration.md), §§1–3. In this section **one** fixed width choice and **one** resolution path suffice. Neither comparisons of widths nor any squeeze is used. Write

$$
     t=(v-\epsilon)/\Delta,\qquad \Delta=1-\epsilon,\qquad
     r_h(y)=\rho_y^2,\qquad x_h(y)=\log(r_h(y)/r_0).
$$

Assume that for every positive rational cap $s$, the full-time capped clock resolvents converge weakly at one positive parameter to the corresponding physical capped clocks of a common ordered family $X_y(v)$. Assume that its bounded spectral functions act within the incoming space and are measurable local functions of $(y,x_h(y),v)$ in the corner position representation as in Lemma 2 of that test. This permits arbitrary action on radiation. The physical family is nondecreasing in form order in each fiber. These hypotheses concern the ordinary mode limit, beyond the removal of a cap at a fixed realization in (C.14) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4).

By [the profile theorem](cap_profiles.md), Theorem 1, there is a weak-* limit $F_s(x)$ of the finite vacuum means of $\int_\epsilon^1 e^{\min(X_j(x,v),s)}dv$. Its proof works for each positive real cap. The angularly integrated physical operator is the corresponding scalar multiplier. Cancel the common area denominator and apply [the local density lemma](width_concentration.md), Lemma 2. For almost every $(y,x)$, simultaneously at every rational cap,

$$
    \int_0^1 e^{\min(X(y,x,\epsilon+\Delta t),s)}dt
                      =\Delta^{-1} F_s(x) I .
 \tag{Q9}
$$

Here $X(y,x,v)$ denotes the physical representative. On the compactified interval $0\le u\le+\infty$, the linear span of the constant and the cap functions is dense in the continuous functions. In the variable $e^u$ it includes piecewise linear interpolants with knots $e^s$ and a final constant tail. Include the knot $s=0$ at the left endpoint. Taking a large final knot and then refining on the compact part proves the claim.

Thus (Q9) gives (Q1) for $T_t=I-(I+X(y,x,\epsilon+\Delta t))^{-1}$. It also determines a unique probability law $\nu_x$ on $[0,+\infty]$ before the compactifying change of variable, independent of $y$. The law is measurable in $x$, by the countable cap tests and uniform approximation, followed by monotone approximation of interval indicators. For ordinary positive self-adjoint $X$ it has no mass at $+\infty$, by the spectral theorem and time integration. The theorem now gives

$$
 X(y,x,\epsilon+\Delta t)=q_x(t) I,\qquad
 q_x(t)=\inf\{u:\nu_x([0,u])\ge t\}
 \tag{Q10}
$$

almost everywhere. This conclusion uses **all** the rational cap levels. A single rational interval of levels allows the same proof for a clipped observable if that clipped family is itself ordered. Form order of $X$ alone does not imply operator order after a sharp spectral clipping.

The limiting scalar clock therefore uses the profile

$$
       F(x)=\Delta\int_0^1 e^{q_x(t)}dt .
$$

By [the profile theorem](cap_profiles.md), Theorem 2, some finite window has infinite rank exactly when $F$ is integrable on a neighborhood of zero, provided (5.6) and (C.14) hold. The single-width assertion (Q10) alone does not settle this. For example $q_x(t)=s(t)f(x)$ with $s$ a smooth cumulative square increasing from zero to one and equal to one on a terminal interval, and $f(x)=\log(1/|x|)$ near zero with a smooth cutoff away from zero and any finite nonnegative value at zero, has a genuine finite terminal multiplier almost everywhere. Nevertheless $F$ is nonintegrable at zero. This comparison changes the interior fields.

## 5. One additional time moment tests the finite laws

Conclusion (Q10) concerns the physical operator. It does **not** state that a finite active vacuum at each $(x,t)$ concentrates on $q_x(t)$. The example (C10) of [the concentration test](width_concentration.md) has all the full-time identifications, but retains positive variance. Here is a replacement for the partial-time convergence tests in that note.

Put

$$
 z(u)=1-e^{-u},\qquad z_x(t)=z(q_x(t)),\qquad
 m_j(x,t)=\langle z(X_j(x,\epsilon+\Delta t))\rangle_{\rm active}.
$$

Include the value $z(+\infty)=1$. Use the positive angular weight $\rho_y=\sqrt{r_h(y)}$ from (4.44), its finite version $\rho_{j,y}=\sqrt{r_{h_j}(y)}$, and the corner measure $\mathbb P(dh)$ of §4. Define

$$
 \begin{aligned}
 D_j&=\int \mathbb P(dh)\int d\Omega(y)\,\rho_{j,y}
                \int_0^1 t\,m_j(x_{h_j}(y),t)dt,\\
 D&=\int \mathbb P(dh)\int d\Omega(y)\,\rho_y
                \int_0^1 t\,z_{x_h(y)}(t)dt .
 \end{aligned}
 \tag{Q11}
$$

These numbers are bounded by $\sqrt{4\pi A}$. Under the full-time hypotheses of §4 one always has $\limsup_j D_j\le D$. If, in addition,

$$
                         \liminf_j D_j\ge D ,
 \tag{Q12}
$$

then for every continuous function $f$ on $[0,+\infty]$ and every bounded interval $K$,

$$
 \int_K\int_0^1
  \|(f(X_j(x,\epsilon+\Delta t))-f(q_x(t)))\Omega_j\|^2 dt\,dx
      \longrightarrow0 .
 \tag{Q13}
$$

In particular the variance of the time-integrated active cap increment in (C1) there tends to zero in local $L^1(dx)$, by Cauchy–Schwarz in time. No condition on the rate of convergence is used.

### Proof

From any subsequence extract a further subsequence of the active spectral laws of $z(X_j)$ with weak-* limits against continuous tests in $L^\infty(dx\,dt)$. More explicitly, take simultaneous limits on rational polynomials on $[0,1]$. The limits off a common null set are a positive functional of norm one by the corresponding bounds before passage to the limit. Extend by uniform approximation and represent by a measurable probability kernel $\pi_{x,t}(dz)$. The full-time tests in §4 imply that $\int_0^1\pi_{x,t}dt$ is the law of $z_x(t)$ at uniform time, for almost every $x$.

For fixed such $x$ let $H(s)=|\{t:z_x(t)\le s\}|$. The function $z_x$ is nondecreasing, so the set on the right is an initial interval up to null sets. For each $s$ the probabilities $\pi_{x,t}((s,1])$ and $1_{\{t>H(s)\}}$ have equal time integrals. Subtract the common multiple by $H(s)$ and integrate the threshold indicators over $s$. The result is

$$
 \begin{aligned}
 d(x)&=\int_0^1 t\left(z_x(t)-\int z\,d\pi_{x,t}\right)dt\\
 &=\int_0^1\int_0^1 |t-H(s)|
        \int \big|1_{\{t>H(s)\}}-1_{\{z>s\}}\big|\,d\pi_{x,t}\,dt\,ds
 \ \ge\ 0 .
 \end{aligned}
 \tag{Q14}
$$

Equality implies $\pi_{x,t}=\delta_{z_x(t)}$ for almost every $t$, since $t=H(s)$ is null in the time-threshold plane. Quantitatively,

$$
       \int_0^1\int|z-z_x(t)|\,d\pi_{x,t}\,dt\le 2\sqrt{d(x)} .
$$

At each threshold the error masses on the two sides of $H(s)$ are equal to a number $m$. Their densities are at most one, so their integral weighted by distance from $H(s)$ is at least $m^2$, by filling the adjacent intervals of length $m$ first. Integrate in $s$ and use Cauchy–Schwarz.

On the extracted subsequence the limit of $D-D_j$ is exactly the angular and corner average of $d(x_h(y))$ with weight $\rho_y$. Indeed the weighted angular laws of $x_{h_j}$ converge in total variation at almost every corner by [the profile theorem](cap_profiles.md), §2. Its proof applies to $\rho$ in place of $r/a$ by the same uniform convergence of the weights on each sphere. The uniform total bound passes the limit over corners. This proves the upper bound on $\limsup D_j$. By (Q12) the nonnegative defect vanishes. The law of $x_h(y)$ at every fixed angle is equivalent to Lebesgue measure by the dipole argument of [the concentration test](width_concentration.md), §3, and the weight is positive. Therefore $d(x)=0$ for almost every $x$.

Now $f$ is a continuous function of $z$ on $[0,1]$. Expand the square in (Q13) using the tests $f,|f|^2$ and the bounded multiplier $f(q_x(t))$ on $K\times[0,1]$. Its limit is zero since the limiting kernel is a point mass. The argument works on every subsequence, proving (Q13). $\square$

## 6. A test using the bounded flux of (4.44)

For either realization write $h(v)=e^{-X(v)}$ in this paragraph only, with $X(\epsilon)=0$, and use the bracket in (4.44),

$$
        G(v)=v h(v)+\int_v^1 h(w)dw-h(1).
$$

By direct integration of bounded operators,

$$
   \int_\epsilon^1 G(v)dv-\Delta G(\epsilon)+\Delta\epsilon I
      =\int_\epsilon^1(2v-1)h(v)\,dv .
 \tag{Q15}
$$

In particular the terminal exponential cancels. Take the corner and angular expectation with the two exterior $\rho_y^{1/2}$ factors of (4.44), including its constant $1/(4\pi G_N)$ when using the energy itself. Let

$$
      L_j=\int_\epsilon^1\langle E^H_j(v)\rangle\,dv
                   -\Delta\langle E^H_j(\epsilon)\rangle ,
$$

and $L$ be the corresponding physical number. Use the full incoming vacuum for each. Since $2v-1=2\Delta t+2\epsilon-1$, the full-time means already identified in §4 give

$$
         4\pi G_N(L_j-L)=-2\Delta^2(D_j-D)+o(1).
 \tag{Q16}
$$

The convergence of the term with $h$ alone follows from uniform approximation by cap combinations and the weighted angular argument after (Q14). The term with $I$ uses convergence of the integrated area square root. Thus the extra condition (Q12) is exactly the upper comparison

$$
                             \limsup_j L_j\le L .
 \tag{Q17}
$$

This is a single real number for each path. It is not a bound on the absolute size of the flux, and the bound (4.45) by itself does not give (Q17). The comparison asks for the variable-cut realization of the same family as in the clock. It cannot be inferred simply by interpreting an unrelated Weyl quantization of a classical flux as its spectral version.

### Consequence across widths

Apply §§4–6 on the three paths of the reference width and the main path of each eventually constant choice of [the concentration test](width_concentration.md), §1. Keep the finite prescription and its squeeze there, and the same physical family on the three reference paths. Only the full-time integer cap convergence on nonmeagre sets of mixed choices in Proposition 1 of that note is additionally needed. Then (Q13) supplies the concentration hypotheses of that proposition. Each $H_R$ is constant. If it is positive for arbitrarily large integers $R$, the ordered scalar focus (Q10) exceeds each such level on a positive time interval for almost every $(y,x)$. This is incompatible with even one nonzero finite terminal form vector at a positive-measure set of angles in the reference representation, by the form order and Fatou argument of §4 there. Consequently under that terminal assumption $H_R=0$ at some finite level, and (C8) there gives infinite rank for every $\ell>\Delta e^R\sqrt{r_0}$ under (5.6).

The countably many comparisons (Q17) may be combined into one. Enumerate the tested paths with their width choices, use any strictly positive summable weights and impose (Q17) on the weighted sum. Every individual difference already has nonnegative lower limit by (Q14)–(Q16), and the numbers are uniformly bounded by (4.45) and the area normalization. Fatou on any subsequence with an individual positive gap would contradict the weighted upper comparison. This observation does not add the comparison to the assumptions of v4. It isolates the additional numerical test.

## 7. Finite errors and a comparison of two vacua

The time moment controls finite laws as well. For a fixed $x$ and resolution, let $Y_t=z(X_j(x,\epsilon+\Delta t))$ and $P_{t,s}=1_{\{Y_t>s\}}$. Take a unit active vector $u$ and any desired nondecreasing target $y(t)\in[0,1]$. Put

$$
 \begin{aligned}
 H(s)&=|\{t:y(t)\le s\}|,\qquad p_{t,s}=1_{\{t>H(s)\}},\\
 e(t,s)&=\|(P_{t,s}-p_{t,s})u\|^2,\\
 d_s&=\int_0^1 |t-H(s)|\,e(t,s)\,dt,\qquad
 d=\int_0^1 d_s\,ds .
 \end{aligned}
 \tag{Q18}
$$

There is no equality-of-marginals assumption at finite resolution. With $\phi(z)=\int_0^z H(s)ds$, the identity

$$
 d=\int_0^1\left[t(y(t)-\langle Y_t\rangle_u)
             -\phi(y(t))+\langle\phi(Y_t)\rangle_u\right]dt
 \tag{Q19}
$$

follows from $e(t,s)=|p_{t,s}-\langle P_{t,s}\rangle_u|$ and the sign of $t-H(s)$.

In the application take $y(t)=z_x(t)$ and $u=\Omega_j$. The integral of $d=d_j(x)$ against the **fixed** law of $x_h(y)$ weighted by $\rho_y\,d\Omega\,\mathbb P(dh)$ is $D-D_j+o(1)$. Indeed $\phi$ then depends measurably on $x$ and is uniformly 1-Lipschitz in $z$. Interpolation on a common finite $z$ mesh approximates it uniformly by fixed continuous functions of $z$ times bounded measurable coefficients of $x$. The integrated convergence in §4 therefore applies against the fixed weighted law, which has an $L^1(dx)$ density. Replacing the corner and weight by their finite versions for the first moment costs $o(1)$ by total variation and domination as after (Q14). Consequently (Q12) implies $d_j\to0$ in local $L^1(dx)$, by positivity almost everywhere of the density and boundedness of $d_j$.

For an $L$-Lipschitz test $f$ on $[0,1]$ the following estimate is for the operator **after** time integration:

$$
 \left\|\int_0^1(f(Y_t)-f(y(t)))u\,dt\right\|^2
             \le L^2 d\,[8+2\log(1/d)] .
 \tag{Q20}
$$

The right side is zero at $d=0$ by continuity. For each threshold split the integral of $\sqrt{e(t,s)}$ at distance $\sqrt{d_s}$ from $H(s)$. The inner portion is at most $2\sqrt{d_s}$. Outside, Cauchy–Schwarz with the weight $|t-H(s)|$ gives at most $\sqrt{d_s\log(1/d_s)}$. This also holds at $d_s=0$ by direct inspection. Use $f(Y_t)=f(0)I+\int_0^1 f'(s)P_{t,s}ds$, then Cauchy–Schwarz in $s$ and concavity of $r\log(1/r)$ to obtain (Q20). It bounds the variance as well since subtracting the true mean minimizes the squared error. In particular $g_R$ as a function of $z$ is Lipschitz at every fixed cap.

For the comparison of two active vacua the logarithm can be avoided. On the same operators take a second unit vector $u'$ and a possibly different target $y'(t)$ with the corresponding primed quantities. Write $a=|\langle u,u'\rangle|$. Then

$$
 \boxed{\displaystyle
 a^2\int_0^1|H(s)-H'(s)|^2 ds\le 8(d+d').}
 \tag{Q21}
$$

Indeed for $t$ strictly between $H(s)$ and $H'(s)$ the desired projections on the two vectors have opposite values. Splitting the inner product by $P_{t,s}$ and its complement gives $a\le\sqrt{e(t,s)}+\sqrt{e'(t,s)}$. Use $e+e'\ge a^2/2$ and integrate against the distance to the nearer endpoint, whose integral over this interval is its squared length divided by four. This proves (Q21). In particular each fixed finite modification of a width sequence has a fixed positive active vacuum overlap, so vanishing deficits for the two sequences imply identical target laws almost everywhere. These estimates concern the ordered spectral products only and assume no differentiation of unbounded fields.
