# A source derivative test at the interior reflection

This note gives a bounded-word test for the half-interval identity in [the midpoint calculation](midpoint_parity.md), (1)–(5). It is a test of **continuum differentiation**, including one possible route from the Schwinger–Dyson and contact rules of [v4](https://arxiv.org/pdf/2611.34924v4), (4.2d,e), (C.8)–(C.9). It uses the true nonlinear first profile and its radial reflection. No equality of the individual bare Weyl matrix entries to continuum values is assumed.

The test uses one scalar for each fixed finite shift. If it holds, a small-strength quadratic bound on the unshifted return of one word is impossible. There is also a version with only smooth interior smearings in the profile variable. For this version the extra continuity needed is on a family passing through the **zero classical source**. The history time of (4.1) is distinct from the affine or area parameter along the spatial null data.

## 1. A finite plateau and one closed word

Take the kinetic reference action (4.4), with the shift and factorization rules as in [the history calculation](incoming_admissibility.md), §1. Work at fixed positive area and use a real smooth angular test $\phi$ with nonzero component $\beta=\int\phi Y_i\,d\Omega$ along one fixed real harmonic. Put

$$
     D=(1-\epsilon)/2,\qquad v_*=\epsilon+D,\qquad
     A=\int\phi(y)\int_\epsilon^{v_*}\partial_v z_R^1(v,y)\,dv\,d\Omega .
$$

Here $A$ denotes the observable, and we write $A_{\rm area}$ for total area. Let $\mathcal R$ change the signs of all odd radial cosine coefficients of both polarizations, positions and momenta. Write $A^{\mathcal R}=A\circ\mathcal R$ and use superscript $s$ for translation of the first-polarization initial position by a smooth finite cosine and harmonic sum $s$. The classical identity is

$$
    A-A^{\mathcal R}=B,\qquad
    B(Q)=\int\phi(y)\big(Q^1(D,y)-Q^1(0,y)\big)\,d\Omega ,
    \qquad A^s-(A^{\mathcal R})^s-A+A^{\mathcal R}=B(s).          \tag{PSr1}
$$

It holds on the smooth reflected cosine data by the subtriangle argument. The last expression is independent of the fields. For $s$ with coefficients $s_n$ on odd indices along $Y_i$ alone it is $-2\sqrt{2/D}\,\beta\sum_n s_n$.

Use a common real interior history bump of integral one for all the observables below. Put $W_s=\exp(-i\sum_n s_n\widehat p_{ni}/\hbar)$ on the incoming representation, using the corresponding finite negative-strength pulse also in any enlargement. A shift ramped up before the history and back down afterwards gives

$$
                 S(\lambda F^s)=W_s^*S(\lambda F)W_s .              \tag{PSr2}
$$

In fact $\Delta_s I_0$ consists of the positive pulse before and the negative pulse after. Thus $W_s S(\lambda F^s)W_s^*=S(\lambda F)$ by (4.2d,e). This uses the indicated histories and shifts only when admitted. The sign agrees with $W_s^*\widehat q W_s=\widehat q+s$.

For the moment use any two real source profiles $F,G$ with unitaries

$$
       U(\lambda)=S(\lambda F),\quad V(\lambda)=S(\lambda G),\quad
       T(\lambda)=U(\lambda)V(\lambda)^* .
$$

For a real number $b$ form the word

$$
 \begin{split}
       \mathcal L_s(\lambda)
          &=e^{-i\lambda b/\hbar}W_s^*T(\lambda)W_s T(\lambda)^*\\
          &=e^{-i\lambda b/\hbar}S(\lambda F^s)
                   S(\lambda G^s)^* S(\lambda G) S(\lambda F)^* .
 \end{split}                                                       \tag{PSr3}
$$

The scalar phase is the constant-action rule. Take a unit input $f$ and write

$$
         \mu_s=\langle f,W_s f\rangle,\qquad
         K=\limsup_{\lambda\to0}
                       \frac{\|(T(\lambda)^*-I)f\|}{|\lambda|} .
$$

The square of the numerator is $2-2\operatorname{Re}\langle f,T(\lambda)f\rangle$. Let $d(s)$ be the derivative at zero of the **mixed** amplitude $\langle W_s^* f,\mathcal L_s(\lambda) f\rangle$, if it exists. Then

$$
             \boxed{\displaystyle
          |d(s)+i b\mu_s/\hbar|\le 2K\sqrt{1-|\mu_s|^2}.}           \tag{PSr4}
$$

For the assertion assume $K<\infty$. Indeed the amplitude equals $e^{-i\lambda b/\hbar}\langle v_\lambda,W_s v_\lambda\rangle$, where $v_\lambda=T(\lambda)^* f$ is a unit vector. In the difference of expectations of $W_s$, replace it by $W_s-\mu_s I$. The two cross terms against $v_\lambda-f$ have modulus at most $\sqrt{1-|\mu_s|^2}\|v_\lambda-f\|$ each, and the quadratic remainder is at most $2\|v_\lambda-f\|^2$. Division by $|\lambda|$ proves (PSr4). The argument applies to the limsup of the absolute adjusted difference quotients even without differentiability. No derivative is taken on a displaced ket and no graph stability under $W_s$ is required.

## 2. The half-step and the exact loss in a return bound

Take $F=A$, $G=A^{\mathcal R}$ and $b=B(s)$. Suppose the first source insertion in the word (PSr3) respects the linear relation (PSr1) on the stated mixed amplitude. Precisely the test asks for $d(s)=0$ there. It would follow by differentiating each factor at the identity with a linear first insertion on these profiles and the same mixed matrix elements, including the minus signs for adjoints. It does not assert equality of the finite-strength noncommuting factors to a single exponential.

For fixed $f$ in the incoming Fock space, there are finite shifts with $B(s)=1$ and $W_s\to I$ strongly. To see this set $s_A=A_{\rm area}/(4G_N\hbar)$, use $\Delta q_{1,n}^2=(2s_A n)^{-1}$ and take any growing list of fresh odd indices with $H_m=\sum_{n\text{ on list}}1/n\to\infty$. For real $a$ set

$$
             s_n=-\frac{a\sqrt D}{2\sqrt2\,\beta H_m n}
                      \quad(n\text{ on list}),\qquad B(s)=a.       \tag{PSr5}
$$

On the vacuum, also on any input vacuum on those sites, the overlap is

$$
          \mu_s=\exp\!\left(-\sum_n\frac{s_n^2}{8\Delta q_{1,n}^2}\right)
                =\exp\!\left(-\frac{a^2 D s_A}{32\beta^2 H_m}\right).
                                                                    \tag{PSr6}
$$

This follows by overlapping translated real Gaussian wavefunctions. Strong convergence for each fixed $a$ holds on all incoming vectors by the vanishing one-particle displacement norm, or by commuting the Weyls past finite Weyl products on the vacuum and then using density.

With $a=1$, (PSr4) contradicts $K<\infty$ already if $|d(s)|$ stays strictly below $1/\hbar$ by a fixed margin on an infinite subsequence. On each **fixed** list, if $d(s)=0$ for arbitrarily small nonzero $a$, (PSr4) and (PSr6) imply the sharp bound

$$
                   K\ge\frac{2|\beta|\sqrt{H_m}}
                                     {\hbar\sqrt{D s_A}} .          \tag{PSr7}
$$

Indeed divide by $|a|$ and let it tend to zero. This is exactly the vacuum norm of the indicated oscillator part of $B/\hbar$. It is attained for the finite linear source on that list with $T(\lambda)=\exp(i\lambda\widehat B_{\rm list}/\hbar)$ and inputs vacuum on the list. Its plateau commutator contributes $e^{i\lambda B(s)/\hbar}$.

There is a simpler obstruction if $B$ itself is admitted. Then (PSr2) gives $W_s^* S(\lambda B)W_s=e^{i\lambda B(s)/\hbar} S(\lambda B)$. For each $\lambda\ne0$ take fixed $a$ with nontrivial phase and pass to the limit in the matrix elements between any two incoming vectors. The entire compression of $S(\lambda B)$ to the original incoming space must be zero. Thus it cannot be an incoming unitary there. Even on an enlargement its vacuum return is discontinuous at zero. Neither this argument nor (PSr4) requires continuity of the shift action outside the incoming copy. In general $B$ is a radial endpoint evaluation with a distributional variational derivative. Its admission is a separate premise, and the word test does not require that premise.

## 3. Smooth interior probes and a family through the zero source

Fix a real smooth $0\le\theta\le1$ on $\mathbb R$, zero on $(-\infty,1/4]$ and one on $[1,\infty)$. For $0<h<D/2$ put

$$
      \chi_h(v)=\theta((v-\epsilon)/h)\theta((v_*-v)/h),
      \qquad
      A_h=\int\phi(y)\int_\epsilon^{v_*}
                       \chi_h(v)\,\partial_v z_R^1(v,y)\,dv\,d\Omega .
$$

For $\delta\ne0$ sufficiently small take $h=\delta^2$ and form the profile

$$
 \begin{split}
       G_{\delta,s}
          &= A_h^s-(A_h^{\mathcal R})^s-A_h+A_h^{\mathcal R}-B(s),\\
       G_{0,s}&=0 .
 \end{split}                                                       \tag{PSr8}
$$

No pulse at an endpoint and no pulse of the field-dependent $B$ is used in (PSr8). For each fixed finite shift this is a smooth family of **scalar classical functionals** along smooth data, including at $\delta=0$. Indeed, with $D_v=\partial_v z_R^1(v,y)$,

$$
 A_h-A=-h\int\phi(y)\int_0^1 (1-\theta(t))
                    \big(D_{\epsilon+ht}+D_{v_*-ht}\big)\,dt\,d\Omega .
                                                                    \tag{PSr9}
$$

Substitute (PSr9) in all four terms and apply (PSr1). The result is $\delta^2$ times a smooth expression. This statement uses smooth solutions with smooth dependence on the data being varied. For example on smooth finite-parameter families of reflected diagonal data at regular positive corners, the usual characteristic integral equations give this dependence directly. In coordinates write $U=Z_r,V=Z_l$ and $U_l=V_r=H(Z,U,V;r+l)$ from (A.44). The right side is smooth on a tube about any given smooth solution since $1-r-l\ge\epsilon$. Integrate $U$ in $l$ and $V$ in $r$ from the diagonal, and recover $Z$ by integrating $V$ from the diagonal. The integral part is a contraction for the sup norm weighted by $e^{-k(2D-r-l)}$ with $k$ large, after a smooth cutoff of the right side outside the tube. Each line integral of a difference costs at most $1/k$ in this norm. Differentiation in the data parameters solves linear integral equations with the same invertible linearization, and repeated differentiation gives smooth dependence. Spatial derivatives follow by differentiating the equations, with $U_l,V_r$ already specified and $U_r,V_l$ obtained from the differentiated line integrals with diagonal boundary terms. At each order the pure derivatives satisfy linear Volterra equations with lower orders and diagonal derivatives prescribed. This applies also with angular coordinates as parameters locally. The argument proves scalar smoothness in (PSr9). It does not imply convergence of the smearing functions in the smooth test-function topology, or uniform control of their Hamiltonian vector fields.

Take (PSr3) at $F=A_h$, $G=A_h^{\mathcal R}$, $b=B(s)$ and write $K_h,d_h(s)$ for its return constant and derivative. Two specific requirements would give the continuum test.

1. For $\delta\ne0$ differentiation of the word gives

$$
        d_h(s)=
          \left.\partial_\lambda\right|_0
             \langle W_s^* f,S(\lambda G_{\delta,s}) f\rangle .
                                                                    \tag{PSr10}
$$

2. The right side is continuous in $\delta$ at zero, separately for each indicated fixed $s$. Existence of its ordinary derivative in $\delta$ at zero would suffice.

Since $S(0)=I$, the second requirement gives $d_h(s)\to0$ for every fixed shift tested. It would suffice to impose this directly without admitting the single history $G_{\delta,s}$. Taking $h\to0$ in (PSr4) **first**, then using (PSr5) with $a=1$ and $m\to\infty$, proves

$$
                         \liminf_{h\downarrow0}K_h=\infty .        \tag{PSr11}
$$

In fact the argument applies along any sequence of widths tending to zero on which the derivative comparisons hold. Conversely if $K_h\le K_0$ stays bounded, (PSr4) shows that on the shifts (PSr5) with $a=1$ one has $d_h(s)\to-i/\hbar$ as $m\to\infty$, uniformly in those $h$ where the derivatives exist and the bound holds. For each sufficiently large **fixed** $m$ this forces a nonvanishing discrepancy at the zero-source limit. No differentiation of a mode limit is hidden in this argument.

## 4. Link to the first column and scope in v4

A direct sufficient condition for bounded $K_h$ comes from the actual ordered first column on $f$. Suppose it has finite cost $E$ as in [the continuum test](parity_continuum.md), (PC2), on the support of $\phi$. Assume the norm derivative of $S(\lambda A_h)f$ at zero equals $i/\hbar$ times the same smeared velocity applied to $f$. Then by Cauchy–Schwarz its norm is at most

$$
              2\hbar^{-1}\|\phi\|_2
                   \sqrt{\log(v_*/\epsilon)}\,\sqrt E .
$$

It suffices even to bound the limsup difference quotient by this quantity. If the reflected profiles have the same type of bound, then $K_h$ is bounded by the sum, by unitarity and the triangle inequality for $T(\lambda)^*f-f$. For example on a definite-parity input, equality of the real parts of the **two scalar returns** at small strength gives the same norm bounds. The reflection premise is on the actual source responses. It does not follow just from the sign change of the classical cosines. On an arbitrary input a finite first column alone gives no such bound for the reflected source.

The algebraic parts of (PSr2)–(PSr4) require only the indicated shift and factorization rules and unitarity. With all products acting on a common representation, these are precisely mixed amplitudes with order as displayed, without any intermediate spectral restriction. A linear first insertion and continuous differentiation along the specified family would be natural tests of an extension of (4.1)–(4.2) and (C.8)–(C.9). Equation (C.7) explicitly treats bounded strongly continuous norm-integrable quantum generators. For an unbounded first velocity these properties and parameter dependence are not supplied. In particular the cutoff in (PSr8) varies its spatial derivatives on a shrinking scale. Smoothness of the scalar classical family does not establish (PSr10) or continuity of the quantum derivative.

Equation (4.22) and (F.8d) concern the ordered reflected preparations with the stated area resolution. They do not identify the above additional family of incoming responses with derivatives uniform in the smoothing, nor is the spatial reversal $\mathcal R$ the reflection across the gluing corner there. The fixed-strength continuum question for those overlaps is separate from continuity of a first derivative on (PSr8). Thus (PSr11) is a conditional obstruction even with smooth interior probes. It does not establish a missing continuum trace, or on its own decide survival or the rank in (5.48c).
