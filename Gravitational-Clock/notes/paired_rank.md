# How much Schmidt rank buys a small two-copy reading?

We give a dimension test for [arXiv:2611.34924v4, (5.48c)](https://arxiv.org/pdf/2611.34924v4) on the **full represented space**. It uses normalized finite cuts of the form (D.22), operations acting separately on the two copies, and one commuting measurement built from the classical nonlinear reconstruction. The test gives a necessary and sufficient criterion with explicit rank costs. It does not assume convergence to any uncut amplitude. Determining the value of the test from the gravitational dynamics is a separate problem.

A small reading of this particular measurement certifies entanglement between the copies. Each finite Schmidt rank has a universal probability bound, even when the two legs are arbitrarily entangled within themselves. As the number of modes grows the bound is sharp in leading logarithmic order, and flat Schmidt coefficients suffice. This uses the unmodified two-polarization classical clock.

## 1. The measurement and the finite cuts

Use the incoming inclusion of (4.27) and the clock space $H_D=P_D H_\omega$ of (5.6). Keep the physical diamond and couplings fixed. Take an incoming radiation space in $H_\omega$ by fixing one normalized vector of the corner and other spectator factors of $K_A$. This identifies a closed subspace $Y$ with the radiation Fock space. No assumption is made about $Y\cap H_D$. In fact for the abstract result any fixed such copy in the ambient space suffices.

Use the notation and finite transform of [the two-copy measurement](symbol_window.md), with $M=(L+1)^2$, $B=NM$, $b=2(N+1)M$ and $N\ge1$. The new measurement on $H_\omega\otimes\overline{H_\omega}$ is the projection $D_b$ given by (SW3) on $Y\otimes\bar Y$ and zero on the orthogonal complement. Use the **minus** sign, i.e. the full nonlinear classical clock on

$$
             q=(q_{\rm left}-q_{\rm right})/2,\qquad
             p=(p_{\rm left}+p_{\rm right})/2 ,
                                                                    \tag{PR1}
$$

where the right momentum is the ordinary coordinate momentum as in (SW1). These combinations commute. Use one fixed regular reference density $w$ on a positive bounded band of total area $A_{\rm area}$. Test the event $U_b\le R$ for a fixed

$$
                   R>U_0=(1-\epsilon)
                        A_{\rm area}\Big/\int\sqrt{w}\,d\Omega .
$$

For example take a round profile. $R$ is the threshold of this probe. It need not be the size parameter of $H_D$. Neither copy individually is required to keep a small clock reading after the operations below.

For the preparation $C$ denoted $C_b$ in (5.34), assume the lower weight estimate of (5.39c),

$$
              c I\le T=C^*C\le I\quad\text{on }H_D,\qquad c>0 .
                                                                    \tag{PR2}
$$

There is no limit in the background radius appearing in that source notation. Here $b$ always counts oscillators. For any nonempty finite-rank cut $F\le P_D$ and orthonormal basis $(e_i)_{i=1}^r$ of its range, remove the fixed isometric part of $C$ on the left of (D.22). This gives the unit vector

$$
       \Phi_F=\frac{\sum_{i=1}^r T^{1/2}e_i\otimes\bar e_i}
                                {\sqrt{\operatorname{Tr}(F T)}} .
                                                                    \tag{PR3}
$$

The removal is the inverse on the range of the isometry $C T^{-1/2}$. Equivalently define (PR3) directly from the weight. All statements remain true for the flat preparation $T=I$. This variant needs no physical weight assumption.

Take the optimized probability

$$
 \begin{split}
       p_b(F)&=\sup_{V,W}
            \|D_b(V\otimes\bar W)\Phi_F\|^2,\\
       p_b&=\sup_{0\ne F\le P_D,\ \operatorname{rank}F<\infty} p_b(F),
                         \qquad \sup\varnothing=0 .
 \end{split}                                                       \tag{PR4}
$$

Here $V,W$ are unitaries of $H_\omega$ chosen **separately**. With (4.28), it suffices to take exponentials of self-adjoint elements from the represented source algebra, as detailed in §5. Their choice may depend on $F$ and on the resolution. This is a test of state access after selection and does not posit that these operations preserve the clock window.

**Theorem.** The following conclusions hold.

* If $\dim H_D<\infty$, then $p_b\to0$ as $NM\to\infty$. This includes the empty space.
* If $\dim H_D=\infty$, then $p_b=1$ at every finite resolution. In fact for fixed $b$, $p_b(F)\to1$ as $\operatorname{rank}F\to\infty$ along **any** such family. No adapted cycle or area basis is needed.
* For $NM\to\infty$ put $d=(2N+1)M$. There is a sharp transition. At each fixed $0<\delta<1$,

$$
 \begin{array}{ll}
    \log r\le(1-\delta)d\log(N^2M)&\Longrightarrow\quad p_b(F)\to0,\\
    \log r\ge(1+\delta)d\log(N^2M)&\Longrightarrow\quad p_b(F)\to1 .
 \end{array}                                                       \tag{PR5}
$$

  This last comparison is uniform in finite cuts with the specified ranks and common weight bounds. It also applies to varying input spaces and weights under the stated assumptions.

We prove a bound on arbitrary states and a construction for a normalized identity section. Then we reduce (PR3) to this construction.

## 2. A universal upper bound on the probability

For any unit vector $\Phi$ of Schmidt rank at most $r$ across the two copies, we claim

$$
       \|D_b\Phi\|^2 \le
        r\left(\frac{C\log(e(N+1)(1+R))}{N^2 M}\right)^{2NM}.
                                                                    \tag{PR6}
$$

The constant is independent of $N,M,r,R$ on the fixed band. It suffices to prove this for product vectors and then apply the triangle inequality to the Schmidt decomposition, since the sum of Schmidt coefficients is at most $\sqrt r$. The initial projections of each leg onto $Y$ are contractions. Discarded radiation labels are spectators, so the product estimate on retained modes also works for product inputs entangled with omitted labels within either leg, by taking the two partial traces and expanding each reduced state into pure states.

The low-reading event imposes the initial energy bound

$$
          \int E(y)\,d\Omega\le C t,\qquad
                        t=\log(e(N+1)(1+R)),
$$

where $E$ is (SN4) of [the nonlinear estimate](symbol_nonlinear.md). The energy is independent of the radial-zero positions of polarization two. Drop the nonnegative contribution of the radial-zero momenta of polarization one, which separate by radial orthogonality in the unweighted $P_1^2$ term. Denote the resulting enlarged event by $\mathcal E'\le C t$. The only remaining zero variables are the first positions and the second momenta.

**Why conditioning is legitimate.** In the enlarged event these last variables of (PR1) can be obtained by measuring the **individual** first zero positions and second zero momenta separately on each leg. They are on distinct labels and commute with the nonzero modes. Thus conditional on their individual values a product vector remains a product on the nonzero modes, almost everywhere, by Fubini in the mixed position and momentum representation. Conditioning instead on both joint quadratures of the same zero modes could create entanglement between the remaining legs. A uniform phase volume for fixed zero variables alone would then be insufficient.

For each set of individual values, put $d_1=2NM$. The joint density of (PR1) for two normalized product factors on the $d_1$ nonconstant pairs is bounded by

$$
                              (2/(\pi\hbar))^{d_1} .
$$

Indeed (SW2) and Cauchy–Schwarz bound the amplitude by $(2\pi\hbar)^{-d_1/2}2^{d_1}$, using $da=2^{d_1}\,d(q+a/2)$ at fixed $q$. This calculation uses physical $q,p$ units.

The Lebesgue phase volume in the nonconstant pairs with $\mathcal E'\le C t$ is at most $(C' t/(N^2 M))^{2NM}$. This is the volume calculation in [SR1](symbol_rank.md), before inserting the Gaussian density. Explicitly majorize the indicator by $\exp(C\lambda t-\lambda\mathcal E')$ and integrate the second polarization at fixed first positions. The $NM$ nonconstant second positions give the sine derivative frequency factor $(D^N/(\pi^N N!))^M$ and the weighted sine Gram determinant to power $-1/2$. The second momenta give the weighted cosine Gram determinant to power $-1/2$ after completing the square at the fixed radial-zero momenta. The two inverse determinant factors together are at most $4^{NM}$ by the weighted overlap in (SR1), uniformly in all first positions. Integrating the first pairs gives the other frequency factor. Thus the volume is at most

$$
                    e^{C\lambda t}
                       \frac{C_1^{NM}}{\lambda^{2NM}(N!)^{2M}} .
$$

Use $\lambda=NM/t$ and $N!\ge(N/e)^N$. Combining this with the density bound and integrating out the individual zero data proves (PR6).

Local unitaries preserve Schmidt rank, so (PR6) gives the finite-dimensional conclusion and, for $N\to\infty$, the first line of (PR5). For this last implication use $2NM/d\to1$ and $\log\log(e(N+1)(1+R))=o(\log(N^2M))$ for fixed $R$.

**Sharp bound for all paths.** [The weighted energy bound](weighted_energy.md) followed by [the angular and radial determinants](angular_volume.md) gives the stronger result

$$
             \|D_b\Phi\|^2\le
                    r\left(\frac{C\log(e+R)}{N^2M}\right)^{d-1}.
                                                                    \tag{PR6a}
$$

This retains the nonconstant angular harmonics of the radial-zero first position and momentum. Only the single constant first position and the $M$ second zero momenta are measured separately on each leg. It proves the low-rank line of (PR5) for every path, with a lower bound $d\log(N^2M)-O(d)$ on log rank at any fixed positive probability.

## 3. Concentration of a finite identity section

For the construction discard only the $M$ radial-zero oscillators of the second polarization, retaining

$$
             d=(2N+1)M
$$

oscillators for entanglement. The discarded positions never enter the classical clock. A constant shift of $Q^2$ at a fixed angle is a target isometry, so only the discarded momenta matter. On those pairs use identical product Gaussians of arbitrarily small momentum width. At each finite cutoff the probability of $U_b<R$ for the limit with these momenta set to zero is a lower bound on the limit inferior of the probabilities for the true test. This follows by continuity in the smooth finite data, or directly from the sufficient energy estimate below with a strict margin. All modes outside the cutoff may be assigned one common unit spectator on the two legs.

On the $d$ oscillators write $(x_i,\xi_i)=(q_i/(\sqrt2\,\Delta q_i),\sqrt2\,\Delta q_i\,p_i/\hbar)$ for the standardized variables of (SN1) and $\widehat x_i,\widehat\xi_i$ for the corresponding single-copy operators, with commutator $i$ in each pair. The variables of the joint measurement are the standardized differences and sums of (PR1). Put $S=\sum_{i=1}^d (x_i^2+\xi_i^2)$ for their squared radius. For total oscillator number $\mathcal N$ and $K\ge1$ take

$$
    P_K=1_{[0,K]}(\mathcal N),\qquad s_K=\binom{K+d}{d},\qquad
    \Psi_K=\frac{1}{\sqrt{s_K}}\sum_{|\mathbf n|\le K}
                     |\mathbf n\rangle\otimes\overline{|\mathbf n\rangle}.
                                                                   \tag{PR7}
$$

The joint law of the standardized variables in this vector is radial in $2d$ real dimensions. In the plus transform the reflected operator is $P_K(-1)^{\mathcal N}/\sqrt{s_K}$. It is invariant under all passive unitary changes of oscillator labels, since the changes preserve total number and the vacuum. Weyl covariance under these changes follows immediately by conjugating the exponentials of real linear combinations of position and momentum. The group $U(d)$ acts transitively on each sphere in $\mathbb C^d$, proving the assertion. In particular conditional on $S$, the direction is uniform.

We need concentration near the origin even as $d$ grows. For $a>0$ choose $2d$ independent centered real Gaussians $t$ of variance $2/a$ and set

$$
       W(t)=\exp\!\left(\tfrac i2
                         (t_q\cdot\widehat x+t_p\cdot\widehat\xi)\right).
$$

The joint characteristic function in (PR1) is the expectation of $W(t)\otimes\overline{W(t)}$. The minus on the conjugate momentum in (SW1) ensures the sum of ordinary momenta here. Consequently

$$
       \mathbb E_{\Psi_K} e^{-S/a}=
          \mathbb E_t\,\frac{\operatorname{Tr}(P_K W(t)P_K W(t)^*)}{s_K}.
                                                                   \tag{PR8}
$$

In the oscillator displacement convention put $z=(i t_q-t_p)/(2\sqrt2)$ and $Z=\sum_i |z_i|^2$. The displaced number operator is $\mathcal N$ plus a linear combination of creation and annihilation operators with coefficients $z_i,\bar z_i$, plus $Z$. Orthogonality of the number vectors for different increments gives, at $n=|\mathbf n|$,

$$
 \begin{split}
   \|(\mathcal N-n)W(t)|\mathbf n\rangle\|^2
               &= Z^2+\sum_i(2 n_i+1)|z_i|^2,\\
   \mathbb E_t\|(\mathcal N-n)W(t)|\mathbf n\rangle\|^2
               &=\frac{d(d+1)}{4a^2}+\frac{2n+d}{2a}.
 \end{split}                                                       \tag{PR9}
$$

For any integer $1\le h\le K$, count the last $h$ shells at full loss. Their fraction is $1-\prod_{j=1}^d(1-h/(K+j))\le dh/(K+1)$. On the remaining levels, loss past $K$ requires a change by at least $h$. Apply the spectral second-moment bound (PR9) to the loss in (PR8). This gives

$$
 \begin{split}
 (1-e^{-1})\Pr_{\Psi_K}\{S>a\}
        &\le 1-\mathbb E_{\Psi_K} e^{-S/a}\\
        &\le\frac{dh}{K+1}
             +\frac{d(d+1)/(4a^2)+(2K+d)/(2a)}{h^2}.
 \end{split}                                                       \tag{PR10}
$$

At fixed resolution take $h=\lfloor K^{3/4}\rfloor$. Then $S\to0$ in probability as $K\to\infty$, so $U_b<R$ with probability tending to one for the zero-momentum limit above.

For simultaneous cutoffs take fixed small $\eta>0$ and

$$
     a=\frac{\eta}{N\log b},\qquad
     K=\lceil d^2 N(\log b)^5\rceil,\qquad
     h=\left\lfloor\frac{K}{d\log b}\right\rfloor .
                                                                   \tag{PR11}
$$

Both terms on the right of (PR10) tend to zero as $NM\to\infty$. We next show why this small radius suffices even for the exponential coupling.

At each angle $y$ write $u_y$ for the vector of real harmonics through $L$, divided by $\sqrt{M/(4\pi)}$. This is a unit vector by the addition formula. For each fixed polarization, radial index and kind of coordinate ($x$ or $\xi$), the scalar product of $u_y$ with the associated $M$ coordinates is bounded in absolute value by

$$
                          C\sqrt{S\log b/d}                         \tag{PR12}
$$

simultaneously at all angles with conditional probability $1-o(1)$ given $S$. To see this, for a given unit direction the squared projection of a uniform unit vector on a containing real two-plane has upper tail $(1-t)^{d-1}$ at $t\in[0,1]$, by normalizing independent Gaussians. Take a spherical net of mesh $c/M$ and cardinality $O(M^2)$. Values on the net control the supremum of a band-limited function within a factor two for small enough $c$. Indeed its restriction to each great circle is a trigonometric polynomial of degree $\le L$, whose derivative is bounded by $L(L+1)$ times its supremum by summing its Fourier coefficients in absolute value with frequency weights. The union bound over the net and all $O(N+1)$ coordinate groups proves (PR12).

Write $Q^\alpha_j(y),P_{\alpha j}(y)$ for the radial coefficients evaluated at that angle in physical units. For each $j$ the position width is comparable to $(1+j)^{-1/2}$, the momentum width to $(1+j)^{1/2}$, with common widths over angular labels in a channel. Using (PR12) and putting the discarded momenta at zero gives

$$
 \begin{split}
    \sup_y \sum_{\alpha,j}
      (j^2 |Q^\alpha_j(y)|^2+|P_{\alpha j}(y)|^2)
                &\le C M N^2 S\log b/d\le C N S\log b,\\
    \sup_{r',y}|Q^1(r',y)|
                &\le C\sqrt{M S\log b/d}\sum_{j=0}^N(1+j)^{-1/2}
                     \le C\sqrt{S\log b}.
 \end{split}                                                       \tag{PR13}
$$

The coordinate $r'\in[0,D]$ here is radial. Parseval and the classical upper bound (4) in [the energy estimates](clock-filter.md) now give on $S\le a$

$$
                 U_b\le U_0\exp(C\eta e^{C\sqrt{\eta}})< R
                                                                   \tag{PR14}
$$

by choosing $\eta$ small. Slight momentum errors are harmless at each fixed resolution since the estimates are strict and the momentum error can be made arbitrarily small uniformly in angle in probability. In particular this argument does not require tightness in the unused positions.

Thus there exist choices of the discarded Gaussian factors for which the probability tends to one. The Schmidt rank is only $s_K$ and

$$
          \log s_K\le d\log(e(K+d)/d)
                         =(1+o(1))d\log(N^2 M).                    \tag{PR15}
$$

For $N\to\infty$ this already gives the desired scale, and for fixed $N$ it saves $M$ entangled oscillators compared with using all retained pairs.
## 4. Passing from flat spectra to all cut weights

The Schmidt coefficients in (PR3) are $\lambda_i/(\sum_j\lambda_j^2)^{1/2}$, where $\lambda_i$ are the singular values of $T^{1/2}$ on $F H_\omega$. They lie before normalization in $[\sqrt c,1]$. Put them in decreasing order and split into consecutive blocks of size $s_K$ plus a remainder. Replace every full block by its smallest coefficient and the remainder by zero, retaining the original denominator for now. The squared norm error is bounded by

$$
        \frac{s_K}{c r}
             \left(1+\sum_{\rm blocks}
                      (\max\lambda_i-\min\lambda_i)^2\right)
                        \le \frac{2s_K}{c r}.                      \tag{PR16}
$$

Indeed the ordered disjoint oscillations sum to at most one. Renormalization costs at most the original norm error again, provided a full block exists.

Choose the two unitaries on the left and right Schmidt bases to send each full block to the number strings of (PR7), with the same squeezed factors as above, using a fresh orthogonal tag on the omitted modes for each block. There are infinitely many available tags at each fixed resolution. The unused list, if any, is sent to any orthogonal positions, and the two finite frame maps extend to unitaries. The measurement acts as the identity on the tags inside the selected radiation subspace. Consequently the corrected unit vector has exactly the same probability as one block. The square root of the probability on the original vector differs by at most $2\sqrt{2s_K/(c r)}$.

At fixed cutoff first choose $K$ and the squeezing to make the probability arbitrarily close to one, then let $r\to\infty$. For the upper-rank line of (PR5), use (PR11) and (PR15) so that $s_K/r\to0$. This proves the claim uniformly over the stated cut weights.

## 5. Represented operations

Only actions on finitely many vectors enter the optimization at fixed cut. By (4.28) the represented source algebra has bicommutant $B(H_\omega)$. For a unitary $V$ take a bounded self-adjoint logarithm $H$ with $V=e^{iH}$ using the bounded Borel argument function. Kaplansky density gives a uniformly bounded net of self-adjoint elements from the represented algebra converging strongly to $H$. Polynomial approximation on a common compact interval gives strong convergence of the exponentials. Norm approximation by self-adjoint polynomials in the generating histories and their adjoints also suffices in this argument when they generate the norm closure. Do this for both legs. Thus the supremum in (PR4) is unchanged under that restriction. No separability hypothesis is needed.

The projection used in the test belongs a priori to the spatial von Neumann tensor product of the two full algebras. At any fixed cut and fixed choice of operations it too can be approximated strongly by positive contractions in the represented tensor product, for instance by squaring self-adjoint contractive approximants. These assertions concern matrix elements in the representation. They give no uniform bound on the complexity of implementing a test by a prescribed collection of sources, nor an exchange of the cut limit with a strong approximation. In particular (PR4) is an additional experiment on normalized sections. It is not an assertion that the original closed amplitude independently evaluates this probability.
