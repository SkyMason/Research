# A check of the Mehler–Hardy obstruction and a proof for the whole sine truncation

The source reviewed here is I. M. Zhuk, *A Mehler–Hardy Domain Obstruction for the Null-Cone Gravitational Clock and a Log-Berezin–Toeplitz Regularization*, 29 November 2026, DOI [10.5281/zenodo.24653684](https://doi.org/10.5281/zenodo.24653684), abbreviated Z. The [PDF](https://zenodo.org/records/24653684) has SHA-256 `296b10e98c708d2668afbd2a123e5cea12afa0828e9cba91bdb4e9aa64c12374`. The target is [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4).

**Results.** Z's strict two-quadratic obstruction is valid after correcting the kernel calculation. Z's tests of isolated high pairs leave a gap for the complete growing sine truncation. Section 3 below fills it using the collective estimate in [quadrature.md](quadrature.md). For any fixed $0<\epsilon<1$, the model in Z (14)–(16) has zero uncapped clock domain when $K/s_{\rm cell}$ exceeds a fixed constant. This proves an eventual threshold without determining its optimal value. It concerns a one-polarization Dirichlet model. Section 5 gives a counterexample to a possible transfer to nonlinear ordered squares. The dimension in v4 (5.48c) remains undetermined by these arguments.

## 1. What is being quantized

At fixed angular density and identification, v4 (A.14) contains the radiative two-form. Its single-polarization, single-side, fixed-cut restriction yields the integrand $v^2[(\partial_v h)g-(\partial_v g)h]$ up to sign and normalization. With $x=vh$ and $y=vg$ this becomes $x'y-y'x$. The angular cell convention $A_{\rm cell}=4G_N\hbar s_{\rm cell}$ gives the magnitude $s_{\rm cell}/(4\pi)$ after division by $\hbar$. Orientation has no effect on the estimates below. For $d=1-\epsilon$ and $x_n(v)=\sqrt{2/d}\sin(n\pi(v-\epsilon)/d)$ direct integration gives

$$
 \int_\epsilon^1(x_m'x_n-x_n'x_m)\,dv
  =\frac{8mn}{d(n^2-m^2)}\,\mathbf 1_{m+n\ {\rm odd}},
$$

with zero diagonal. The focusing Hessian in the raw coefficient basis of $z=\sum b_n x_n/v$ is $\int_\epsilon^v w z'_m(w)z'_n(w)\,dw/2$ as in Z (16).

The citation to (D.88) in Z §2.3 does not match arXiv versions v1–v4. The relevant v4 (D.42a)–(D.44) uses Dirichlet perturbations and a Poincaré inequality on the complement of the low sine modes in the one-loop count. The cited (A.26) concerns the variation of a null profile. The clock insertion in v4 uses (4.14)–(4.16), with canonical **cosine** modes of $(Q^\alpha,P_\alpha)$ on the diagonal of the auxiliary triangle, as stated below (4.17d). One reconstructs the axis profiles by (A.43)–(A.47). Appendix C.4 uses reflection about $D=(1-\epsilon)/2$. These different bases implement different truncations of the clock. The ordered two-polarization problem in v4 includes the full nonlinear reconstruction.

At the classical level the vertical boost field pairs only with the density in (A.14). With $\iota_X\Omega=\delta F$ and the displayed $\delta\lambda\wedge\delta(\varrho_S^2)$ in Z (3), the sign of $X_F$ is positive for the indicated smearing, opposite to Z's proof of Proposition 2.1. The vanishing brackets with boost-independent observables still follow wherever this chart applies. Commutation of the quantum spectral measures requires a realization respecting the density decomposition, for example an actual direct integral. Also, at finite harmonic cutoff two different angular evaluations can have a nonzero CCR kernel. Decoupling the density alone does not decouple all the radiative angles.

## 2. Checking the strict quadratic theorem

Use Z's convention $[Q_j,P_k]=i\delta_{jk}$ and $X_r=\widehat\xi^T H_r\widehat\xi/2$, $H_r>0$. The Mehler kernel in Z §2.2 has the correct Gaussian exponent. Its row norm is

$$
 \|K_\tau(Q,\cdot)\|_2
 = (4\pi\sinh\tau\cosh\tau)^{-1/4}
     e^{-Q^2\tanh(\tau)/2}.
$$

In particular the printed constant after (10) omits $\sinh\tau$. Only finiteness for fixed $\tau>0$ is needed.

There is also an inverse-matrix issue. In the notation of Z Step 2, if $M^{-1}=\left(\begin{smallmatrix} A&B_0\\C&D\end{smallmatrix}\right)$, then the transform from $\psi_1$ to $\widehat\psi_2$ covers

$$
 M=\begin{pmatrix}D^T&-B_0^T\\-C^T&A^T\end{pmatrix}
    =\begin{pmatrix}a&b\\c&d_0\end{pmatrix}.
$$

When $b$ is invertible the Fresnel phase with output $P'$ and input $Q$ is

$$
 \tfrac12(P')^T d_0 b^{-1}P'-Q^Tb^{-1}P'+\tfrac12 Q^T b^{-1}aQ
$$

up to the phase of the metaplectic lift. The Fourier argument is $k=b^{-1}P'$. Thus $b=-B_0^T=B^T$ yields precisely the quadratic weight $B A_2 B^T$ on $k$ after the output bound, where $A_2=\operatorname{diag}(\tanh(\omega_{2j}/2))$. The printed phase with the blocks of $M^{-1}$ and the subsequent transposed change of variables do not agree with each other. The corrected weight gives the claimed (8). The slice step is then valid by Gaussian integrability and the one-dimensional Hardy theorem. With $Q=A_1^{-1/2}x$ the Fourier variable is $\eta=A_1^{-1/2}k$.

An independent argument in [quadrature.md §1](quadrature.md) avoids the Fresnel chart, works with multiplicities and includes the equality case. In particular, strict inequality persists on an open rectangle of cuts by continuity of its matrix criterion. This observation handles a second cut initially at $v=1$, as in the tables. For a positive weight and a vector in the domain of the integrated form, the two exponential-domain conditions hold for almost every pair in the rectangle. In a direct integral this conclusion is fiberwise. To force the whole domain to vanish, one needs an offending cell of positive weight or a positive-measure set of offending angles for almost every allowed density. A single exceptional density or a measure-zero angular direction would not suffice. If an equality holds only at a single pair of cuts, continuity alone does not give such a rectangle.

For comparison with Z's angular optimization, any real quadrature can be rotated into the position span in one Williamson frame and a second quadrature into the momentum span of another. This uses the independent plane rotations of (7). After maximizing in these spans the squared ratio is (8). Even if the maximizing $B$ is singular, a strict inequality survives a small common change of the second-frame phases making $B$ invertible. Indeed, if the top blocks are $X,Y$, then $X+iY$ is invertible since $(X+iY)(X+iY)^*=XX^T+YY^T>0$ by symplecticity. Thus $\det(X+tY)$ is a nonzero polynomial.

## 3. A uniform theorem for Z's complete coupled sine model

**Theorem.** For fixed $0<\epsilon<1$ there is $W_0<\infty$ such that for every integer $K\ge1$ and $s=s_{\rm cell}>0$ with $K/s\ge W_0$, the positive quadratic Hamiltonians Z (14)–(16) on **all** $2K$ sine coefficients have exponential domains intersecting only at zero at two cuts. This persists on an open rectangle of interior cuts. Hence the uncapped integrated one-cell form with positive weight has domain $\{0\}$. All constants in the proof may depend on $\epsilon$.

The proof uses the collective result of [quadrature.md §2](quadrature.md). For clarity its hypotheses here are a unit terminal quadratic matrix, a decrement $E=\int_0^\delta g(t)g(t)^Tdt$, $\|g(t)\|\le C\sqrt K$, $\|g'(t)\|\le CK^{3/2}$ and squared mass $\ge cK$ of $g(0)$ on rotation planes of the terminal commutator with frequencies in $[cW,CW]$ for $W=K/s$. It is the mass claim that requires controlling the coupled system. Tables of isolated pairs do not establish it.

### 3.1. Derivative-normalized coordinates

Set $k_n=n\pi/d$ and parameterize $u(v)=\sum_{n=1}^{2K}a_n x_n(v)/k_n$, $z(v)=u(v)/v$. Then $\|u'\|_2=\|a\|$. Let the column $\ell(v)$ satisfy $\ell(v)^Ta=\sqrt{v/2}\,(u(v)/v)'$. Write

$$
 H=\int_\epsilon^1\ell(v)\ell(v)^Tdv,\qquad
 \Omega_{mn}=\frac{2sd}{\pi^3}\,
          \frac{\mathbf 1_{m+n\ {\rm odd}}}{n^2-m^2}
 \quad (\Omega_{mm}=0).
 \tag{1}
$$

The quadratic operator is $a^THa/2$ in these variables. The dimensionless form $\Omega$ is invertible. The even-odd block is a scaled Cauchy matrix with distinct nodes and disjoint pole set. Alternatively a rational function with these $K$ simple poles and numerator degree less than $K$ that vanishes on the other $K$ nodes must vanish identically.

We have $cI\le H\le CI$. Indeed $\|(u/v)'\|_2\le C\|u'\|_2$ by the Dirichlet condition and Poincaré. Conversely $u'=v(u/v)'+u/v$ gives the reverse inequality in the same way. The normalized terminal quadratures $Y=H^{1/2}a$ have commutator matrix, up to sign,

$$
 A=H^{1/2}\Omega^{-1}H^{1/2},\qquad
 B=A^{-1}=H^{-1/2}\Omega H^{-1/2}.
$$

Thus each plane of frequency $\omega$ for $A$ has norm $1/\omega$ for $B$. The normalized decrement from $v=1$ to $1-\delta$ is as above with $g(t)=H^{-1/2}\ell(1-t)$. The direct trigonometric estimates $|\ell_n(v)|\le C$, $|\ell_n'(v)|\le C n$ give the two uniform norm bounds. In particular

$$
 l:=\ell(1),\qquad l_n=(-1)^n/\sqrt d,\qquad
 g:=g(0)=H^{-1/2}l,\qquad \|g\|^2\asymp K.
 \tag{2}
$$

Write $P_{\ge M}$ for the coordinate projection retaining raw indices $n\ge M$. Then

$$
                \|P_{\ge M}\Omega\|\le Cs/M.
 \tag{3}
$$

To verify this, take unit derivative-norm test functions $u,w$ with $u$ restricted to these high modes. In the bilinear pairing integrate by parts to put the single derivative on $w$. The remaining undifferentiated $u$ has $L^2$ norm at most $1/k_M$.

### 3.2. Terminal evaluation and its image under the two-form

The useful approximation is

$$
                          H^{-1}l=2l+O(1)
 \tag{4}
$$

in Euclidean norm, uniformly in $K$. For the Dirichlet functions $u,w$, integration by parts gives the bilinear form

$$
 a_u^T H a_w=\tfrac12\int_\epsilon^1
           (v^{-1}u'w'-v^{-3}u w)\,dv .
$$

For $u=u_l$ with coefficients $l$, $\|u_l\|_2\le C$ by $\sum n^{-2}<\infty$. Its derivative is a constant times $\sum_{n=1}^{2K}\cos(n\pi(1-v)/d)$, so $|(1-v)u_l'(v)|\le C$ by the geometric sum. Consequently $\|(H-I/2)l\|\le C$, proving (4) by the inverse bound.

We claim

$$
                   \|P_{\ge K}\Omega H^{-1}l\|
                       \ge c s/\sqrt K .
 \tag{5}
$$

By (3)–(4) the error from replacing $H^{-1}l$ by $2l$ is $O(s/K)$. For $K\le m\le 3K/2$, the signs of $l_n$ on the participating indices $n$ are all the same. The finite parity sum is

$$
 \sum_{\substack{1\le n\le 2K\\m+n\ {\rm odd}}}
        \frac1{m^2-n^2}
  =\frac1{2m}
    \sum_{\substack{2K-m<r\le 2K+m\\ r\ {\rm odd}}}\frac1r
       -\frac{\mathbf 1_{m\ {\rm odd}}}{2m^2}.
 \tag{6}
$$

In fact split $1/(m^2-n^2)$ into $[1/(m-n)+1/(m+n)]/(2m)$, pair opposite odd denominators and remove the extra $n=0$ term. There are $m$ surviving positive odd integers on the right before the correction. Thus (6) is at least $1/(7K)-1/(2K^2)$. Taking the norm over these $m$ proves (5) for all sufficiently large $K$.

### 3.3. Excluding frequencies far below or above $K/s$

Let $P_-$ denote the spectral subspace projection of $|A|$ for $\omega<aK/s$, with $a\in(0,1)$ fixed temporarily. We have

$$
                        \|P_- g\|\le C(1+a^{1/3}\sqrt K).
 \tag{7}
$$

Indeed, for any unit $w$ in that subspace, $w=BAw$ gives by (3)

$$
 \|P_{\ge M}H^{1/2}w\|
 =\|P_{\ge M}\Omega H^{-1/2}Aw\|\le C aK/M.
$$

In $g^Tw=(H^{-1}l)^T H^{1/2}w$ use (4) and split $l$ at $M=\lceil a^{2/3}K\rceil$. The low part costs $C\sqrt M$, the high part at most $C\sqrt K\, aK/M$ and the error $C$. This proves (7).

Let $P_+$ denote the spectral projection for $\omega>b K/s$, $b>1$. In the lower bound (5), use $\Omega H^{-1}l=H^{1/2}Bg$. The contribution from $P_-g$ is bounded by (3) and (7),

$$
 \|P_{\ge K}H^{1/2}BP_-g\|
     \le CsK^{-1}(1+a^{1/3}\sqrt K).
$$

That from $P_+g$ is at most $Cs/(b\sqrt K)$ by the norm of $B$ on that range and (2). First choose $a$ small and $b$ large, then $K_0$ large. By (5) the remaining projection $P_0=I-P_--P_+$ satisfies

$$
 c s/\sqrt K
 \le \|P_{\ge K}H^{1/2}B P_0g\|
 \le C (s/K)\|P_0g\|.
$$

The last inequality uses (3) once more. This proves the required $\|P_0g\|^2\ge c'K$ on $[aK/s,bK/s]$ for $K\ge K_0$. For each of the finitely many smaller $K$, all the numbers $s\omega_j/K$ are positive, finite and independent of $s$ by (1). Enlarge the interval $[a,b]$ to include them. Now (2) proves the same lower bound for these $K$ as well, after reducing $c'$ if necessary. The collective quadratic estimate and the positive-measure argument in §2 finish the theorem. $\square$

For directly integrated cell models at fixed total area, $s_{\rm cell}$ is bounded above by the total area in the same units. Consequently a single uniform sufficiently large $K$ works for every cell of positive weight under these hypotheses. The cuts themselves can depend on the density since the almost-everywhere condition is available fiberwise. This assertion assumes the one-polarization quadratic cell representation in each fiber.

## 4. Independent checks on the two-mode numbers

Run `python3 checks/check_sine.py` from the Gravitational-Clock directory. The [script](../checks/check_sine.py) uses only the Python standard library. For two raw modes $m,m+1$ let $H_1,H_2$ be the Hessians and $o=|\Omega_{m,m+1}|$ in the **raw** coordinates of Z (15). Then

$$
 \omega_j=\frac{\sqrt{\det H_j}}{o},\qquad
 T=\frac{\operatorname{tr}(\operatorname{adj}(H_1) H_2)}
          {\sqrt{\det H_1\det H_2}},\qquad
 r=\frac{T+\sqrt{T^2-4}}2 .
$$

The two eigenvalues of $H_1^{-1}H_2$ divided by their geometric mean are $r$ and $1/r$. Hence $r=\sqrt{d_{\max}/d_{\min}}$ in Z (13) and $\Delta_1=r\tanh(\omega_1/2)\tanh(\omega_2/2)$.

**Rational certificate.** For $m=1$, $\epsilon=1/5$, $v_1=3/5$, $v_2=1$ and $s\le2$ the script proves

$$
                           \Delta_1>567/400>1.
$$

Here are the error bounds behind the exact comparisons. Each matrix entry integrates $v f_m f_n/d$, with $f_n=(\sin(k_n(v-\epsilon))/v)'$. Use composite Simpson on 128 and 256 subintervals respectively. If $h$ is the spacing and $b$ the length, the error is at most $bh^4\sup|(v f_m f_n/d)^{(4)}|/180$. Apply the product rule with

$$
 |f_n^{(r)}|\le
    \sum_{j=0}^{r+1}\binom{r+1}{j}(4n)^j(r+1-j)!5^{r+2-j}.
$$

Machin's identity and alternating series give $0<\pi-3.141592653589793<10^{-15}$. The trigonometric arguments change by at most $2\cdot10^{-15}$ on replacing $\pi$ by this rational value. The degree 50 Taylor errors are below $7^{51}/51!<10^{-20}$. It follows from $v\ge1/5$ and $k_n<8$ that the resulting error in each $f_n$ before rounding is below $10^{-12}$. Rounding down on the grid $10^{-10}$ therefore costs less than $2\cdot10^{-10}$ in total per $f_n$. Since $|f_n|\le65$, the entrywise propagated quadrature error from this approximation is below $10^{-7}$.

The script checks all entries positive and bounds the determinants and mixed trace in rational arithmetic. Since $o\le 10/(3\pi)<10/9$, it obtains $\omega_j>4$ and $T>7/4+4/7$, hence $r>7/4$. The remaining estimate uses $e^4>19$, so $\tanh(\omega_j/2)>9/10$.

**Floating-point check.** At the same cuts and $s=50$, the independent composite Simpson evaluation on 32,768 and 65,536 subintervals gives the following values. The meshes agree within $2\cdot10^{-7}$ in each displayed quantity. This comparison supplies a reproducibility check without a certified rounding bound.

| $m$ | $\omega_1$ | $\omega_2$ | $r$ | $\Delta_1$ |
|---:|---:|---:|---:|---:|
| 1 | 0.4277172 | 1.0214791 | 1.8281007 | 0.1811986 |
| 9 | 3.5635214 | 7.0318052 | 1.7540604 | 1.6544585 |
| 39 | 14.5870433 | 29.3069496 | 1.8044095 | 1.8044079 |
| 79 | 29.2595058 | 58.9914211 | 1.8134191 | 1.8134191 |
| 159 | 58.5992848 | 118.3570963 | 1.8179889 | 1.8179889 |

These agree with Z Table 2 to its displayed precision. At $m=1$, $s=0.5,2,25$ the respective $\Delta_1$ estimates are $1.82810070,1.82801769,0.56820295$. Z Table 1 prints $1.8280$ for the first entry, differing in the last displayed digit. Its many-pair entries are not used in the proof above.

For an analytic check on the isolated-pair trend, put $\theta(v)=\pi(v-\epsilon)/d$, $L_j=\int_\epsilon^{v_j}dv/v$ and $C_j=\int_\epsilon^{v_j}\cos\theta(v)\,dv/v$. After division by $k_m^2/(2d)$ the Hessian tends to $\left(\begin{smallmatrix}L_j&C_j\\ C_j&L_j\end{smallmatrix}\right)$ by the trigonometric product formulas and Riemann–Lebesgue. Thus both frequencies grow on the scale $m/s$ at fixed cuts and

$$
 r\longrightarrow\sqrt{\frac{(1+C_1/L_1)(1-C_2/L_2)}
                                {(1-C_1/L_1)(1+C_2/L_2)}}>1 .
$$

Indeed $C_j/L_j$ is a weighted average of a strictly decreasing function and decreases with the cut. This isolated-pair calculation alone does not imply a common-domain theorem in the coupled space. The missing control is the band estimate of §3.

## 5. Why an accurate quadratic approximation can still fail

The comparison in [quadrature.md §4](quadrature.md) addresses form dominance. Even arbitrarily small bounded perturbations of a positive family can change the conclusion, including perturbations arising from an ordered square of a real Weyl symbol.

Let $[q,p]=i$, $P=|0\rangle\langle0|$ the ground-state projection of $(q^2+p^2)/2$, and

$$
 H_1=\tfrac\omega2(q^2+p^2),\quad
 H_2=H_1+\alpha q^2,\qquad
 \lambda=1+e^{-\omega/2},\qquad
 \alpha=\tfrac\omega2(\lambda^4-1).
$$

On $[0,1]$ use $H(t)=tH_1$, and on $[1,2]$ use $H(t)=H_1+(t-1)\alpha q^2$. The first Hamiltonian has the Gaussian width $\coth(\omega/2)$ in $p$, and the second has width $\lambda^{-2}\coth(\omega\lambda^2/2)$ in $q$. The product is strictly below one for large $\omega$, since the two coth factors have product $1+O(e^{-\omega})$ whereas $\lambda^2\ge 1+2e^{-\omega/2}$. The strict test persists near $(1,2)$, so the uncapped integral has zero domain.

Now replace only the $q$ in the later square by

$$
                         \widetilde q=(I-P)q(I-P).
$$

This is self-adjoint on $D(q)$ by a bounded symmetric perturbation. Both $\widetilde q-q$ and $\widetilde q^2-q^2$ extend to bounded finite-rank operators with Hermite kernels, hence have real Schwartz Weyl symbols. The second identity follows on $D(q^2)$ by expansion, using that the range of the first correction is in a finite Hermite span and that its adjoint has the same property. The positive family with the replacement differs by $O(\omega e^{-\omega/2})$ in the uniform norm of the bounded differences. Even the change of the individual velocity $\sqrt\alpha\,q$ tends to zero in that sense. Yet $|0\rangle$ is now an eigenvector for the whole family and has finite integrated exponential cost.

One can also enforce dominance of each increment. For $t\ge1$ replace $q^2$ by

$$
 P q^2P+(I-P)q^2(I-P)+\|P q^2(I-P)+(I-P)q^2P\|I .
$$

This is a sum of positive squares, dominates $q^2$, and the change after multiplication by $\alpha$ is still bounded by $C\omega e^{-\omega/2}$. The vacuum stays an eigenvector. The example is independent of the gravitational reconstruction. Its purpose is to exclude any transfer based only on small bounded errors and monotone increments.

## 6. Necessary conditions on a nonlinear use of the method

For a nonnegative self-adjoint focusing operator $X$ and a linear quadrature $Y$, a usable hypothesis is

$$
            \|\exp(b Y^2/2)\exp(-X/2)\|<\infty
            \qquad (b>0)
 \tag{8}
$$

with the composition everywhere defined. For two cuts a strict product $b_1 b_2 |[Y_1,Y_2]/i|^2>1$ in scalar CCR units would suffice. For example, apply a scalar functional in the multiplicity space of a canonical realization of $Y_1,Y_2$, then the weighted $L^2$ Hardy uncertainty theorem. Equivalently one can obtain the strict version from the pointwise Hardy theorem by ordinary Gaussian smoothing and multiplication with arbitrarily small losses in the two exponents. Condition (8) is equivalent by the closed graph theorem and the range of $e^{-X/2}$ to $D(e^{X/2})\subset D(e^{bY^2/2})$. If $X$ acts only on a closed support space, the composition is taken from that space into the full quadrature space.

There is a restriction for the actual nonlinear symbols. At a fixed angle the affine target isometry

$$
 Q^1\mapsto Q^1+u,\qquad Q^2\mapsto e^{-u}Q^2,\qquad
 P_1\mapsto P_1,\qquad P_2\mapsto e^uP_2
$$

preserves the finite cosine spaces and is canonical. By (A.44)–(A.45b) its action on the reconstructed axis is $z^1\mapsto z^1+u$, $z^2\mapsto e^{-u}z^2$. Weyl quantization intertwines affine canonical transformations on the defining pairings. Thus the two factors $e^{\widehat z^1}$ and $\partial_v\widehat z^2$ acquire opposite scalar factors. **Assume** the realization of the ordered products and their domains preserves this covariance, so the implementing unitaries $U_u$ commute with the spectral calculus of $X$. This is additional operator-domain information for unspecified extensions.

If the support of $X$ is nonzero, (8) then implies that $Y$ has **no** second-polarization coefficients and **no** first-polarization constant position coefficient. Indeed take nonzero $f=e^{-X/2}w$ in its range. The norms $\|Y U_u f\|$ are uniformly bounded by (8), since $|x|e^{-b x^2/2}$ is bounded. As distributions on Schrödinger tests,

$$
 U_u^*YU_u f=(Y_1+cu)f+e^{-u}Y_{Q^2}f+e^uY_{P_2}f ,
$$

where $c$ is a nonzero normalization times the first constant position coefficient. Multiply by $e^{-u}$ as $u\to+\infty$ or by $e^u$ as $u\to-\infty$. Uniform boundedness forces $Y_{P_2}f=Y_{Q^2}f=0$. No nonzero real linear momentum or position quadrature in these regular variables has an $L^2$ zero eigenvector, including with spectators. Hence these coefficients vanish. Dividing by $u$ then gives $c=0$. The same reasoning with unrestricted spectator displacements removes spectator coefficients when $X$ acts trivially there. The remaining candidates involve first nonconstant positions and first momenta. The symmetry does not supply (8) for any of them.

Thus the all-mode sine calculation and the separate [cosine calculation](quadrature.md) test exact quadratic models. They provide no spectral Gaussian bound for the original nonlinear two-polarization fields. In particular, $z^2=0$ is a classical reduction. A simultaneous restriction of both members of a noncommuting second pair to zero is unavailable in the regular Hilbert space. Also, replacing the family by the single-generator log-Berezin–Toeplitz prescription of Z §3 changes the clock. Z's coherent-state expansion there estimates $\exp\langle G\rangle$, which alone does not estimate $\langle e^G\rangle$. Neither prescription establishes a claim about the nonlinear v4 uncapped domain. Finally (C.14) removes a focusing cap for an already defined family. Passing through mode limits at fixed cap, establishing survival in (5.5)–(5.7) and controlling the full GNS space in (5.48c) are separate questions.
