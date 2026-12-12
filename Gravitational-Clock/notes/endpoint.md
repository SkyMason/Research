# What a bare outer cut would require

Equation numbers refer to V. Chandrasekaran, *An algebraic quantization of gravity from the null cone*, [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). We hold $0<\epsilon<1$, $A>0$, $G_N>0$ and $\hbar>0$ fixed. Inner products are linear in the second entry.

**Main finding.** A weak endpoint rule on just one common vector already leads to a contradiction. The rule needs only one imaginary matrix element per finite translation. With angular locality of the capped forms in a regular fixed corner fiber, a finite reading forces a common vector if the interior fields exist as ordinary point operators. The weak endpoint rule itself remains an extra hypothesis. A separate regulator example shows exactly why convergence on a dense set of fixed tests cannot replace it.

## 1. A finite-translation obstruction

For one angular harmonic of the first polarization, the single-cone prescription after (A.47) and the cosine representation of §4.4 give the truncated endpoint

$$
 Q_M=\sum_{j\le M} a_j q_j,\qquad
 a_0=D^{-1/2},\quad a_j=(2/D)^{1/2}\ (j>0),\qquad D=(1-\epsilon)/2 .
$$

For the centered state with widths $\Delta_j$ used near (4.19), $s=A/(4G_N\hbar)$ and

$$
 \sigma_M^2=\sum_{j\le M}a_j^2\Delta_j^2
 =\Delta_0^2/D+\sum_{j=1}^M 1/(sDj)\longrightarrow\infty .
$$

Only divergence is needed in this section. The same argument works for other nested finite cutoffs and any increasing subset of modes with divergent total contribution to the variance.

On modes $0,\ldots,n$ translate positions by

$$
 d_{nj}=a_j\Delta_j^2/\sigma_n^2,\qquad
 W_n=\exp(-i\sum_{j\le n} d_{nj}p_j/\hbar),\quad
 A_n=(W_n-W_n^*)/(2i).
$$

Use centered momenta, or remove the scalar phase from their means. For $M\ge n$, $W_n^*Q_M W_n=Q_M+I$ exactly. Yet $\sum d_{nj}^2/\Delta_j^2=1/\sigma_n^2$, so $W_n\to I$ strongly. Indeed the vacuum overlap is $\exp(-1/(8\sigma_n^2))$ by (4.9). For a product with finitely many excited labels, the translations on those labels converge strongly to the identity and the remaining Gaussian overlap also tends to one. Use density and unitarity. In particular $A_n\to0$ strongly.

For $\psi\in D(Q_M)$ the Weyl relation now implies

$$
 2\,\operatorname{Im}\langle A_n\psi,Q_M\psi\rangle
 =\operatorname{Re}\langle\psi,W_n\psi\rangle.
 \tag{1}
$$

This test even has a canonical bounded regularization on **every** vector. For $f_k(x)=k\arctan(x/k)$, first replace $Q_M$ in the left side by $f_k(Q_M)$ and then let $k\to\infty$ with $M,n$ fixed. The commutators use $f_k(x+1)-f_k(x)$ and $f_k(x)-f_k(x-1)$, both bounded by one and converging pointwise to one. Bounded convergence in the spectral representation gives exactly the right side of (1). Denote this regularized real number by $L_{M,n}(\psi)$.

**Theorem 1.** No nonzero vector $\psi$ admits a vector $u$ in the Hilbert space with

$$
 2\,\operatorname{Im}\langle A_n\psi,u\rangle
    =\lim_{M\to\infty} L_{M,n}(\psi)+o_{n\to\infty}(1).
 \tag{2}
$$

The left side tends to zero. The right side tends to $\|\psi\|^2$. In fact the signed discrepancy, bare value minus represented value, tends to $\|\psi\|^2$. The proof makes no demand that $A_n\psi$ belong to the domain of any interacting field.

The result also applies to an endpoint at one angular point $y$. In the full point expansion keep just the $n_{\rm radial}=0$ angular harmonics of degree at most $L$ for the translations. Their variance contribution is

$$
 \frac{\Delta_0^2}{D}\sum_{\ell\le L,m}Y_{\ell m}(y)^2
 =\frac{\Delta_0^2(L+1)^2}{4\pi D}.
$$

Here the uniform angular widths of §4.4 suffice, independently of the high radial widths. Additional modes in $Q_M$ commute with the translations. The two cutoffs need only exhaust the modes used by each fixed translation.

### Interpretation for the interior field

For a smooth radial $b$ supported in $(\epsilon,v_0)$ with integral one and a normalized real angular harmonic $f$, let $B$ denote the interior $z^1$ smeared with $bf$. Write $g(t)=\int_t^{v_0} b(v)\,dv$ and let $D_g$ denote the first derivative smeared with $gf$. The bare smooth identity is $B-D_g=Q^1_f(0)$. Alternatively, at one point take $B=z^1(v_0,y)$ and $D_g=\int_\epsilon^{v_0}\partial_t z^1(t,y)\,dt$. In either case apply (2) to $u=B\psi-D_g\psi$. Only the indicated imaginary parts of the bare identity are required. A nonzero common vector is impossible if these tests survive quantization.

This distinguishes a statement about a **single** vector from a requirement that an endpoint exist as a self-adjoint operator. It also identifies the correction required if a prescription changes the bare rule. It must change the real numbers in (1) by an amount tending in magnitude to $\|\psi\|^2$ on that vector. Subtracting real multiples of the identity from $Q_M$ leaves (1) unchanged.

### A test before taking any closure

Suppose one constructs (4.16) at a fixed angular point by starting with ordinary vector-valued profiles $u(t)=z^1(t,y)\psi$ locally absolutely continuous for $\epsilon<t<v_*$ on a nonzero test vector $\psi$. If $\int_\epsilon^{v_*} t\|u'(t)\|^2dt<\infty$, the profile extends in norm to $t=\epsilon$ by Cauchy–Schwarz and $\epsilon>0$. Thus

$$
 \lim_{n\to\infty}\lim_{t\downarrow\epsilon}
 2\,\operatorname{Im}\langle A_n\psi,u(t)\rangle=0 .
$$

The canonical endpoint value in (1) instead gives $\|\psi\|^2$ for these successive limits. Averaging $u(t)$ over shrinking endpoint intervals gives the same contradiction. It suffices here that the scalar pairings be locally absolutely continuous with derivatives represented by a common $L^2(t\,dt)$ vector field, and that $u(t)$ be a Hilbert vector at one interior time. The fundamental theorem of calculus then produces the same candidate endpoint vector in (2).

Hence a pre-form built this way with the weak bare trace has no nonzero starting vector, even before choosing an extension and without an angular locality hypothesis. This does not exclude quantizing the derivative separately or taking an operator-valued distribution without that trace.

## 2. When does the clock force a common vector?

Work in a regular fixed corner fiber. The density $\rho(y)$ is positive and continuous, $a=\int\rho\,d\Omega$, $w(y)=\rho(y)^2/a$, and the radiative Hilbert space is the angular Fock space over $L^2(S^2,d\Omega)\otimes K$ with radial and polarization labels in $K$. This is a conditional fiber calculation. Applying it to fluctuating corners requires a compatible direct integral or another argument.

Assume positive self-adjoint $\Xi_y(v)$ with the first-square inequality of (4.16) on the actual form domain. More precisely, for the vectors where the right side is finite, require the derivative action as an $L^2$ vector field with

$$
 \int_\epsilon^{v}t\|\partial_t z^1(t,y)\psi\|^2dt
 \le 4\|\Xi_y(v)^{1/2}\psi\|^2.
 \tag{3}
$$

Assume measurability for the integrals and the natural domain in (5.5). Write $q(E)$ for the form restricted to angular set $E$ and $q=q(S^2)$. Then for any $v_0<1$,

$$
 \int w(y)\,d\Omega\int_\epsilon^{v_0}t\|\partial_t z^1(t,y)\psi\|^2dt
 \le \frac{4}{1-v_0} q[\psi].
 \tag{4}
$$

Integrate (3) over $v\ge v_0$ and use $x\le e^x$ on $[0,\infty)$. Hence on every finite-cost vector the smeared derivative in Section 1 exists and

$$
 \|D_g\psi\|^2
 \le \frac{4q[\psi]}{1-v_0}
 \int |f(y)|^2/w(y)\,d\Omega
 \int_\epsilon^{v_0}|g(t)|^2\,dt/t .
$$

Thus an interior smeared operator and the clock form have trivial domain intersection if (2) holds on their intersection. Density of two domains alone does not imply that they intersect nontrivially.

### A sufficient condition for overlap from the bounded patch effects

Suppose for every positive integer cap $R$ the bounded operators representing $q_R(E)$ with $\Xi_y(v)$ replaced by $\min(\Xi_y(v),R)$ act as the identity on the complementary radiation factor, meaning that they have the form $B_{R,E}\otimes I_{E^c}$. It suffices to impose this for cells of nested finite partitions of shrinking mesh generating the angular Borel sets. This is an extra locality premise. It concerns the actual capped operators.

**Theorem 2.** Under this premise, if $q$ is finite on even one nonzero vector, then $q$ is a finite scalar times the squared norm on the whole radiative fiber. Moreover, for almost every $y$ the radial integral of the derivative in Section 1 exists on **all** vectors. Consequently a nonzero interior operator domain at such $y$ forces an overlap, and (2) cannot hold there on every common vector.

Here are details of the pointwise part and the order of quantifiers. Use the following patch argument on each parent cell. For a unit vector $\phi$ and local vacuum projector $P_E$,

$$
 \left|q_R(E)[\phi]-q_R(E)[\Omega]\right|
 \le 3(1-\epsilon)e^R\left(\int_E w\,d\Omega\right)\|(I-P_E)\phi\|.
$$

The local vacuum block is scalar by the tensor assumption, and the other three blocks give the bound. For a fixed finite-particle vector the maximum squared norm on the right is bounded by the largest integral over a cell of its integrable one-particle density. It tends to zero, and approximation extends the statement to any fixed vector. Sum over subcells, then refine. Thus every parent cell has a scalar capped form. These cells determine the finite measures, giving equality on Borel sets.

Let $R\uparrow\infty$. Finiteness on one nonzero vector gives $q[\Omega]<\infty$ by the scalar conclusion on the full sphere. For every $\phi$,

$$
 q(E)[\phi]=\|\phi\|^2 q(E)[\Omega].
$$

Set $h_y[\phi]=\int_\epsilon^1\|e^{\Xi_y(v)/2}\phi\|^2dv$, allowing infinity. Equality of the integrals on all cells and $w>0$ give $h_y[\phi]=\|\phi\|^2 h_y[\Omega]$ almost everywhere for each fixed vector. First take a countable dense set of vectors and discard the union of their null sets, together with the null set where $h_y[\Omega]=\infty$. For every remaining $y$, $h_y$ is lower semicontinuous by bounded spectral truncation followed by monotone convergence. Approximation from the countable set therefore gives $h_y[\phi]\le h_y[\Omega]\|\phi\|^2$ **simultaneously** for all $\phi$. For the same $y$, (3) and Cauchy–Schwarz give

$$
 \left\|\int_\epsilon^{v_0}\partial_t z^1(t,y)\phi\,dt\right\|^2
 \le \frac{4\log(v_0/\epsilon)}{1-v_0}h_y[\Omega]\|\phi\|^2.
$$

This step uses (3) as a form inequality for almost every $(y,v)$ with the inequality valid there on its entire indicated domain. This avoids substituting a vector depending on $y$ into an exceptional set valid only for a fixed vector. Now choose an interior point field with any nonzero domain vector at such a $y$. The first-square bound supplies the other term on the same vector. Theorem 1 applies if the weak trace rule holds. The same conclusion follows using a single nonzero smeared-field domain instead of a point domain, by (4) and the radial variance divergence.

**Consequence.** In this fiber, retaining all the assumptions, including the weak trace relation on the overlap, forces the finite-cost domain to be $\{0\}$. With the zero extension of (C.14) this gives empty finite windows. It would defeat the proposed nonzero preparation. Dimension zero still satisfies a finite upper bound. This gives no unconditional rank statement about (5.48c).

## 3. A separate spectral test for cutoff sequences

This section uses cutoff operators on a common Hilbert space. No angular locality or continuum trace rule is needed. Take the first harmonic example of Section 1, with centered Gaussian widths and $\sigma_N\to\infty$. Suppose $B_N$ is a self-adjoint interior smear and $\psi_N\in D(B_N)\cap D(Q_N)$ is bounded, $\psi_N\rightharpoonup\psi$, with

$$
 \|(B_N-Q_N)\psi_N\|=O(1).
 \tag{5}
$$

For example, (4) gives (5) from uniform uncapped clock cost, the finite-resolution bare identity and fixed regular weights. A bounded cap alone does not give (5).

Take $b_N\to\infty$ with $b_N=o(\sigma_N)$ and assume $E_N=1_{[-b_N,b_N]}(B_N)\to I$ strongly. This follows from strong resolvent convergence to any genuine self-adjoint operator on the full space by using continuous compactly supported spectral cutoffs. Put

$$
 X_N=Q_N/\sigma_N,\qquad
 \delta_N=\sqrt{b_N/\sigma_N},\qquad
 \eta_N=\frac{X_N}{X_N^2+\delta_N^2}\phi
$$

for any fixed vector $\phi$. Then $\|\eta_N\|\le\|\phi\|/(2\delta_N)$ and $X_N\eta_N\to\phi$ in norm. Indeed the residual multiplier is $\delta_N^2/(X_N^2+\delta_N^2)$. For a finite-label vector the independent tail of $X_N$ has variance tending to one, so its density is uniformly bounded. Integration of the squared residual gives $O(\delta_N)$ times the squared vector norm. The multiplier bound one extends convergence by density.

**Theorem 3.** The following weak commutator defect has an exact limit,

$$
 \lim_N\frac{\langle E_N\eta_N,Q_N\psi_N\rangle-
             \langle E_N Q_N\eta_N,\psi_N\rangle}{\sigma_N}
 =-\langle\phi,\psi\rangle .
 \tag{6}
$$

To prove it, the absolute value of the first term after division is at most

$$
 \frac{\|\phi\|}{2\delta_N\sigma_N}
 \left(b_N\|\psi_N\|+\|(Q_N-B_N)\psi_N\|\right)\longrightarrow0.
$$

The second term converges by the strong convergence of $E_N X_N\eta_N$ and bounded weak convergence of $\psi_N$. No domain of $Q_N E_N$ is needed. Thus a zero defect on a dense set implies weak extinction. If the hypothesis holds for all bounded low-window sequences along every subsequence, the projections tend strongly to zero by testing $\psi_N=P_N\phi$ and extracting weakly convergent subsequences.

### Alternative sufficient condition using unitaries

Suppose (5) holds and the spectral tightness above holds. Assume for each fixed $T$ that $e^{itX_N}\psi_N\in D(B_N)$ along $|t|\le T$ with a continuous $B_N$ action there, and

$$
 \int_{-T}^T\|[B_N,e^{itX_N}]\psi_N\|\,dt=o(\sigma_N).
$$

Differentiating $e^{i(t-r)B_N/\sigma_N}e^{irX_N}\psi_N$ in $r$ and integrating shows $\|(e^{itX_N}-e^{itB_N/\sigma_N})\psi_N\|\to0$. The two error terms are $|t|\|(Q_N-B_N)\psi_N\|/\sigma_N$ and the displayed integral divided by $\sigma_N$. Since $e^{-itB_N/\sigma_N}\to I$ strongly on each fixed test by tightness, $e^{itX_N}\psi_N\rightharpoonup\psi$ for every fixed $t$. Average in $t$ against a centered Gaussian of variance $S^2$. Dominated convergence yields

$$
 \langle\phi,\psi\rangle
 =\lim_N\langle e^{-S^2X_N^2/2}\phi,\psi_N\rangle .
$$

For a finite-label $\phi$ the multiplier has squared norm tending to $\|\phi\|^2/\sqrt{1+2S^2}$ by independence of the Gaussian tail. Sending $S\to\infty$ gives $\psi=0$ by density. Neither commutator hypothesis is derived for the nonlinear reconstruction.

## 4. Counterexample to using interior convergence alone

This is an artificial radial model with the same endpoint, a positive first square and an exponential clock. It does not implement (A.44) or the two-polarization Einstein dynamics. It exhibits a failure even when the interior field vanishes eventually on each fixed finite-label test.

Use one sequence of Gaussian modes with the harmonic variances of Section 1. Work in the real Gaussian position representation complexified, with vacuum $\Omega=1$. Choose $K=K_N\to\infty$ slowly so $\sigma_K/\sigma_N\to0$, for instance $K_N=\lfloor\exp(\sqrt{\log N})\rfloor$ for large $N$. Put

$$
 \tau^2=\sigma_N^2-\sigma_K^2,\quad r=\sigma_K/\tau,\quad
 X=Q_K/\sigma_K,\quad Y=(Q_N-Q_K)/\tau .
$$

Then $X,Y$ are independent standard Gaussians, $r\to0$ and $Q_N=\tau(Y+rX)$. On modes $0,\ldots,N$ define

$$
 c=(1+r^2)^{-1/2},\quad e=-XY,\quad
 \psi_N=c(1+r e),\quad
 v_N=Q_N\psi_N=c\tau\big[(1-r^2X^2)Y+rX(1-Y^2)\big].
$$

Here $\psi_N,e$ are unit vectors, $v_N$ is orthogonal to both by parity, and both $e,v_N$ have zero conditional mean over $Y$. In particular they are orthogonal to any function of modes $0,\ldots,K$ alone. Define the bounded self-adjoint operator

$$
 B_N=\frac{|v_N\rangle\langle e|+|e\rangle\langle v_N|}{c r}
$$

on modes $0,\ldots,N$, tensored with the identity on the later modes. Extend test vectors by vacuum as needed. Thus $B_N\psi_N=Q_N\psi_N$, while $B_N$ annihilates every fixed finite-label vector for all large $N$. In particular $B_N\to0$ in strong resolvent sense by the resolvent norm bound and density. The self-adjoint $D_N=B_N-Q_N$ on $D(Q_N)$ satisfies $D_N\psi_N=0$ and $\psi_N\to\Omega$ in norm.

To build a clock choose a smooth step $F$ equal to zero near $0$, equal to one on $[1,\infty)$, and increasing between these regions. Set $F_N(v)=F(N(v-\epsilon))$, and on the common domain use

$$
 z_N(v)=Q_N+F_N(v)D_N,\quad
 \Xi_N(v)=\alpha_N(v)D_N^2,\quad
 \alpha_N(v)=\tfrac14\int_\epsilon^v t|F_N'(t)|^2dt,\quad
 T_N=\int_\epsilon^1 e^{\Xi_N(v)}\,dv.
$$

Use the self-adjoint closure of $z_N(v)$ at the plateau. The integral for $T_N$ is defined by the spectral calculus of $D_N$. Every fixed compactly supported interior smear of integral one equals $B_N$ for large $N$. Each finite-cutoff endpoint identity holds on $D(Q_N)$. Every $\psi_N$ has exact minimum reading $1-\epsilon$. For $v\ge\epsilon+1/N$ the coefficient $\alpha_N(v)$ is at least $c_0N$ for a constant $c_0>0$, using $\epsilon>0$.

**The limiting window can be identified exactly.** For each fixed $\ell\ge1-\epsilon$, $P_N=1_{[0,\ell]}(T_N)$ tends strongly to $|\Omega\rangle\langle\Omega|$ on this radial Fock space.

To see this, let $\Pi_N$ project onto the Fock space of the two normalized one-particle directions defining $X,Y$ together with all untouched modes above $N$, with the other directions in vacuum. Both directions converge weakly to zero in the one-particle space. For $X$ each fixed coefficient tends to zero as $\sigma_K\to\infty$, while $Y$ is entirely beyond $K$. The corresponding one-particle projection, including the untouched tail, tends strongly to zero. Its Fock lift therefore tends strongly to the vacuum projection, first on finite tensors and then by density.

The projection $\Pi_N$ reduces $Q_N$ and $B_N$. On its complement $D_N=-Q_N$, so the window there is bounded by $1_{\{|Q_N|\le C_\ell/\sqrt N\}}$ for large $N$. Indeed $T_N\ge(1-\epsilon-1/N)e^{c_0ND_N^2}$. The small interval projection tends strongly to zero by the independent Gaussian tail. Thus $P_N\phi\to0$ for each $\phi\perp\Omega$, since $\|\Pi_N\phi\|\to0$. Finally $P_N\psi_N=\psi_N$ gives $P_N\Omega\to\Omega$. Tensoring this example with an infinite-dimensional spectator gives an infinite-rank limiting window instead. For $\ell<1-\epsilon$ the window is identically zero in either version.

This also tests the order of limits. The interior field converges to zero on a fixed dense core. Nevertheless, on the moving vectors $\psi_N$ its action has norm $\|v_N\|=c\tau\sqrt{1+3r^4}$. The bare trace pairing fails in the continuum and (6) has a nonzero defect. There is no contradiction with Theorems 1–3.

## 5. What the original construction supplies

* Equations (4.9)–(4.14) and §4.4 supply the finite translations and Fock norm used in (1). The variances near (4.19) are a specified choice. The angular test uses only equality of angular widths at one fixed radial index.
* The statement following (A.47) explicitly concerns **smooth** recovered profiles. It identifies $z_R(\epsilon,y)=Q(0,y)$. It does not prescribe convergence of (1) to the integrated interior expression on a clock-form vector. Section 4.4 invokes Weyl ordering where smeared products are defined. A point evaluation with divergent variance is a domain issue.
* The first square in (4.16) and the integral in (5.5) motivate (3)–(4). Equation (C.14) raises a focusing cap for a specified monotone family. It does not establish convergence when one increases radial or angular mode count, or a commutator estimate as in (6). Section 7.2 expressly leaves the fixed-coupling density argument unfinished.
* The discussion after (C.27) uses a local angular combination for a specific source. This does not by itself establish angular locality for the closed capped spectral effects. The role of that premise in Theorem 2 is to supply overlap, not to derive the weak trace rule.

The decisive check for a proposed realization is to compute the imaginary pairing in (2) on one actual common vector, including any boundary subtraction. Failing that test identifies an additional prescription at the cut. It does not by itself settle the rank of the resulting gravitational clock.
