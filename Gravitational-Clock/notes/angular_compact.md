# A smooth pulse on one angular pair detects every loss against compact operators

Fix one angular-identification pair $(\xi_k,p_k)$ in [v4](https://arxiv.org/pdf/2611.34924v4), (A.48b). The momentum is conjugate to $\xi_k$ after the corner shift on p. 77. In its ordinary Schrödinger factor write $Q=\xi_k$, $P=-i\hbar\,\partial_{\xi_k}$, with $\hbar>0$ fixed.

There is a one-pair test that does not require extending a linear $\xi_k$ shift through the edge of the angular chart. Every symbol used below is real, smooth and bounded together with all its derivatives in $(\xi_k,p_k)$. Each vanishes on some **whole strip** $|p_k|<c$, $c>0$, and its Weyl operator is a self-adjoint contraction. In particular the classical source extends smoothly by zero through both angular walls. The same is not generally true for a nonconstant function of $\xi_k$ alone.

The test works for arbitrary spectator multiplicity and arbitrary entanglement. Its application to (5.48c) requires sequential matching of the indicated probes and commutation of the clock window with the indicated reflections. These requirements on the full GNS space are separate from the incoming calculation on $K_A$.

## 1. Statement

Let $\rho_j$ be any sequence of positive trace-one operators on $L^2(\mathbb R)$, for instance the reduced states of vectors at ordinary resolutions. Suppose along a subsequence

$$
     \operatorname{Tr}(\rho_j K)\ \longrightarrow\
     \operatorname{Tr}(\rho K) \qquad(K\ \text{compact}),\qquad
     \alpha=1-\operatorname{Tr}\rho>0 .
     \tag{AC1}
$$

There is **one** fixed symbol $a$ of the above class, with $A=\operatorname{Op}^W(a)$, such that simultaneously for $0<|\tau|\le\pi/2$,

$$
 \boxed{\displaystyle
    \operatorname{osc}_j\,|\operatorname{Tr}(\rho_j e^{i\tau A})|^2
                     \ \ge\ \alpha\tau^2/50 .}
 \tag{AC2}
$$

Here the oscillation of a bounded real sequence is its upper limit minus its lower limit. The probe can depend on the sequence. It acts on just this one pair and is independent of the resolution once chosen.

Consequently, if the probabilities for all the specified probes converge at any one fixed strength in this range, the $\rho_j$ are relatively compact in trace norm. Indeed every subsequence admits a further limit on compact operators by separability of the compact operators and their trace-class duality. By (AC2) its mass is one. Convergence on compacts to a trace-one state implies trace-norm convergence. For a finite projection $E$, compress both states to $E$ and use ordinary finite-dimensional convergence. The discarded part has trace norm at most $2\sqrt{\operatorname{Tr}((I-E)\rho_j)}$ for $\rho_j$, by Hilbert–Schmidt Cauchy–Schwarz applied to the square roots, and likewise for $\rho$. Take $E$ with arbitrarily small limiting discarded mass.

## 2. Two elementary estimates

For any self-adjoint contraction $A$ and normal state $\sigma$,

$$
  \frac4{\pi^2}\tau^2\operatorname{Var}_\sigma A
  \ \le\ 1-|\operatorname{Tr}(\sigma e^{i\tau A})|^2
  \ \le\ \tau^2\operatorname{Var}_\sigma A,\qquad
  |\tau|\le\pi/2 .
  \tag{AC3}
$$

Apply $2x^2/\pi^2\le1-\cos x\le x^2/2$ on $[-\pi,\pi]$ to $\tau$ times the difference of two independent draws from the spectral law, as in [the one-mode test](one_pulse.md), §3.

We use the following selection of shells. Suppose positive measures $\lambda_j$ of mass at most one converge vaguely on $\mathbb R$ to $\lambda$ and their total masses tend to $\lambda(\mathbb R)+d$, $d>0$. Given $\delta>0$, a prescribed gap $G>0$ and any lower bound on the starting radius, there are a central interval $I_0=[-R_0,R_0]$, shells $I_n=\{l_n<|x|\le u_n\}$ and a subsequence $j_n$ with

$$
   l_1>R_0+G,\qquad l_{n+1}>u_n+G,\qquad
   \lambda_{j_n}(I_n)\ge d-\delta,\qquad
   \lambda_{j_n}\big((I_0\cup I_n)^c\big)\le\delta .
   \tag{AC4}
$$

Choose $R_0$ a continuity radius beyond the required bound with limiting tail less than $\delta/8$. Choose each next $l_n$ a continuity radius respecting the gap. For large $j_n$ the mass between $R_0$ and $l_n$ is below $\delta/4$ and that beyond $l_n$ is at least $d-\delta/4$ by total mass convergence. Then take $u_n$ so the remaining tail at this index is less than $\delta/4$.

## 3. Loss at large momentum

Restrict to the subsequence of (AC1). Extract a further subsequence with momentum laws $\nu_j$ converging vaguely to $\nu$. Put $\beta=1-\nu(\mathbb R)$. First consider $\beta\ge\alpha/2$. Use (AC4) for these laws with $d=\beta$ and $\delta=\beta/10^4$.

Use momentum units in which a fixed nonzero displacement has size one. The unitaries

$$
        U=e^{iQ/\hbar},\qquad V=e^{i\pi P}
$$

anticommute. For every state at least one of the four self-adjoint contractions

$$
                 \operatorname{Re}U,\quad \operatorname{Im}U,\quad
                 \operatorname{Re}V,\quad \operatorname{Im}V
                 \tag{AC5}
$$

has variance at least $1/4$. Indeed for $u=\langle U\rangle$, $v=\langle V\rangle$, the two differences $\langle UV\rangle-uv$ and $\langle VU\rangle-uv$ have modulus at most $\sqrt{(1-|u|^2)(1-|v|^2)}$ by Cauchy–Schwarz. Their sum is $-2uv$, hence $|u|^2+|v|^2\le1$. The four variances sum to $2-|u|^2-|v|^2$.

Take $G>10$ and $R_0>10$. Write $E_n=1_{I_n}(P)$ and $m_n=\operatorname{Tr}(\rho_{j_n}E_n)$ for $n\ge1$. Along infinitely many **even** $n$ one fixed $C$ in (AC5) has variance at least $1/4$ in $E_n\rho_{j_n}E_n/m_n$. Let $h$ be smooth with $0\le h\le1$, equal to one on the distance-one neighborhoods of all even shells, zero off their distance-three neighborhoods, and with all derivatives bounded. A positive smooth mollification of the indicator of their distance-two neighborhoods suffices. Set

$$
                           A=h(P) C h(P).
$$

This annihilates the central momentum interval and all odd shells. On the even input shells $AE_n=C E_n$ because $C$ shifts momentum by at most one. The Weyl symbol is $h(p)^2$ times the corresponding trigonometric function of $p$ for the two $V$ cases. For $U$ the product $h(P)U h(P)$ has symbol $h(p+1/2)h(p-1/2)e^{iq/\hbar}$ by its momentum kernel, so take the real or imaginary part. These symbols have all required bounds and vanish near $p=0$.

For the selected even indices, put $X=\rho_{j_n}^{1/2}$, with Hilbert–Schmidt norm one. For $-1\le z\le1$, the images of $E_0 X,E_n X$ under $A-zI$ are orthogonal in Hilbert–Schmidt norm. The central subspace reduces $A$ and is annihilated by it. Therefore

$$
 \|(A-zI)X\|_{\rm HS}
   \ge\|(C-zI)E_n X\|_{\rm HS}-2\sqrt\delta
   \ge\tfrac12\sqrt{\beta-\delta}-2\sqrt\delta
   \ge\sqrt{\beta}/3.
$$

Minimizing gives variance at least $\beta/9$. On odd indices the variance is at most $\delta$ by (AC4). Thus (AC3) gives oscillation at least $\beta\tau^2/25$, proving (AC2) in this case. This argument works even if the escaping momentum is concentrated in arbitrarily thin intervals.

## 4. Loss at bounded momentum

Suppose instead $\beta<\alpha/2$. Write $d=\nu(\mathbb R)-\operatorname{Tr}\rho=\alpha-\beta$ and $\delta=d/10^4$. Choose a real $0\le\chi\le1$ smooth and compactly supported in $[-L,L]$ such that $\int\chi^2d\nu\ge\nu(\mathbb R)-\delta$. For the **position** measures

$$
     \lambda_j(B)=
       \operatorname{Tr}\big(\rho_j\chi(P)1_B(Q)\chi(P)\big)
$$

there is vague convergence to the corresponding measure $\lambda$ for $\rho$. In fact $f(Q)\chi(P)$ is Hilbert–Schmidt for $f$ continuous of compact support, by its kernel and Plancherel. Thus (AC1) applies to the sandwiched operator. Total mass tends to $\int\chi^2d\nu$, so the loss in these measures is at least $d-\delta$.

Choose a nonnegative Schwartz kernel $K$ of integral one with Fourier support in $[-1/\hbar,1/\hbar]$, in the convention $e^{i\omega x}$. One may normalize the square of the inverse Fourier transform of a nonzero real even smooth function supported in half that interval. Take $H>1$ with $\int_{|x|>H}K(x)dx<\delta$. Apply (AC4) to the position measures with gap $G>6H$ and tolerance $\delta$. Let $\Theta$ be $K$ convolved with the indicator of the union of the distance-$2H$ neighborhoods of the even shells. Then

$$
 0\le\Theta\le1,\qquad \Theta\ge1-\delta\ \text{on even shells},
 \qquad \Theta\le\delta\ \text{on odd shells and on } I_0 .
$$

Its derivatives are bounded and it has the indicated Fourier support since the convolution multiplier has compact support.

Choose $M>4(L+1)$ so large that $O=[M-L-1,M+L+1]$ has $\nu(O)<\delta/2$. By vague convergence $\nu_j(O)\le\delta$ eventually. Define

$$
            W=e^{iM Q/\hbar}\Theta(Q)\chi(P),\qquad A=W+W^* .
            \tag{AC6}
$$

The initial band of $W$ lies in $[-L,L]$ and its output lies in $O$ by the Fourier support of $\Theta$. This support argument holds first on Schwartz inputs by convolution of compactly supported distributions with smooth test functions and then on all inputs by boundedness. In particular $W^2=0$, $\|A\|\le1$ and

$$
         A^2=\chi(P)\Theta(Q)^2\chi(P)+WW^*,
         \qquad 0\le WW^*\le1_O(P).
         \tag{AC7}
$$

The Weyl symbol of $A$ is twice the real part of

$$
  e^{iMq/\hbar}
   \int_{\mathbb R}e^{-i(p-M/2)z/\hbar}\,
       \Theta(q+z/2)\,\widetilde\chi(z)\,dz,\qquad
  \widetilde\chi(z)=\frac1{2\pi\hbar}\int_{\mathbb R}
                                   e^{ikz/\hbar}\chi(k)\,dk .
  \tag{AC8}
$$

This follows by taking the midpoint kernel of (AC6). The rapidly decreasing factor gives bounds on all derivatives. Its Fourier support in the displayed $z$ integral puts $p$ inside $[M/2-L-1/2,M/2+L+1/2]$ because the factor involving $\Theta$ has bandwidth at most $1/(2\hbar)$ in $z$. In particular the symbol vanishes near $p=0$ even though the operator tests input arbitrarily close to zero momentum.

By Cauchy–Schwarz $|\operatorname{Tr}(\rho_j A)|\le2\sqrt{\nu_j(O)}$. On the even subsequence (AC4) and (AC7) give variance at least

$$
                (1-\delta)^2(d-2\delta)-4\delta>d/2 .
$$

On the odd subsequence the second moment is at most $\delta+\delta^2+\delta\le3\delta$. This proves (AC2) by (AC3), since $d>\alpha/2$. The two cases exhaust (AC1). $\square$

## 5. Angular extension and source hypotheses

In the notation of (A.48b) write $b=b_k$, $\eta=\eta_k$, and $\pi$ for the shifted momentum conjugate to $\eta$. On $|\eta|<b$,

$$
     q=\frac{\eta}{\sqrt{1-(\eta/b)^2}},\qquad
     D(\eta)=\frac{d\eta}{dq}=(1-(\eta/b)^2)^{3/2},\qquad p=D(\eta)\pi .
$$

For each symbol above $a(q,p)=0$ at $|p|<c$ for some $c>0$. Its pullback thus vanishes in a neighborhood of every boundary point with $|\eta|=b$ and finite $\pi$. Extending by zero for $|\eta|\ge b$ is smooth. The first derivatives obey

$$
 |\partial_\pi a|\le C,\qquad
 |\partial_\eta a|
       \le C\big(D^{-1}+|D'|\,|\pi|\big)
       \le C'(1+|\pi|)
$$

on the possible derivative support, using $D^{-1}\le|\pi|/c$. The one-pair flow is complete. Equivalently in $(q,p)$ both velocities are bounded. As in Appendix C.3 multiply by a smooth angular chart cutoff equal to one on all Gaussian coordinates and zero outside a larger exponential chart. The cutoff depends on the angular configuration only. The other configurations then stay fixed. In smooth angular data the remaining momenta acquire a smooth bounded-time shift from the cutoff derivative, and the extra term in the one-pair momentum equation is bounded. For example use a cutoff in the squared $H^3$ norm in (A.48b), whose derivative on a smooth configuration has smooth density by integration by parts. The cutoff uses a margin inside the larger chart, so the deformation extends by zero there as well.

For clarity, the Weyl prescription here is in $(\xi_k,p_k)$ as in (4.9)–(4.14), not a second quantization after a nonlinear canonical coordinate change. All Gaussian configurations see the same symbol. With a real smooth compactly time-supported $j$ of integral one, the deformation $\hbar\tau j(t)a$ has a bounded strongly continuous generator of integrable norm on the ordinary angular factor, as in (C.7). The symbols are generally **outside** the Schwartz class in (C.19). The estimates above show that angular smooth extension and flow completeness do not themselves rule them out. Existence of the corresponding matched amplitudes in the full theory is an additional assumption.

## 6. A finite-dimensional window test

Here is one precise application requiring no prior normality of an angular representation. Let $P_\ell$ be a clock window in a Hilbert space $\mathcal H$. Suppose for each unit Schwartz function $u$ on this mode there is a unitary $R(u)$ on $\mathcal H$, reducing the window, corresponding to the ordinary reflection $I-2|u\rangle\langle u|$ of (C.20c). Suppose on a **dense set of unit vectors** $\psi$ the following two conditions hold for one sequence of ordinary reduced states $\rho_j$ per vector.

* For each such $u$ the complex reflection expectation in $\rho_j$ converges to $\langle\psi,R(u)\psi\rangle$.
* For every test in §§3–4 the probabilities in (AC2) converge at a fixed strength in $(0,\pi/2]$. No limiting value need be specified.

Then

$$
                      \operatorname{rank} P_\ell\in\{0,\infty\}.
                      \tag{AC9}
$$

Indeed $R(u)$ has real diagonal expectations on a dense set and is unitary, hence self-adjoint. Thus $E(u)=(I-R(u))/2$ is a projection. The same expectation comparison and density give

$$
    \|E(u)-E(v)\|\le 2\|u-v\|,\qquad
    \sum_i E(u_i)\le I
$$

for any finite orthonormal Schwartz list. The first assertion follows by testing the self-adjoint difference and using the ordinary rank-one bound. If the window has finite dimension, the restricted ranks are locally constant by norm continuity of projections, hence constant on the connected unit Schwartz sphere in the $L^2$ topology. Any two vectors can be joined in a finite-dimensional Schwartz subspace. The sum bound for arbitrarily long lists forces that constant rank to be zero.

For the Hermite basis $u_i$, the increasing partial sums $\sum_{i\le n}E(u_i)$ converge strongly to $I$. In fact each tested vector has a trace-norm subsequential limit of its reduced states by §§1–4. Its limit has trace one, so the expectations of the partial sums increase to one on that vector by the reflection matches. Positivity and density give the assertion on all of $\mathcal H$. A finite window on which every summand vanishes must therefore be zero. This proves (AC9). It suffices to match a countable collection of the reflections, using the Hermite basis and dense samples on fixed continuous Schwartz paths joining successive basis elements. The Lipschitz estimate on the samples extends the projections continuously along each path.

The same test applies to a total set if matches include its normalized finite linear combinations, or if the projection and finite-list inequalities are already supplied as operator identities. Approximation by a common directed net without a cofinal sequence does not support the extraction in (AC1)–(AC4). Finally (AC9) leaves open whether a state survives. On the incoming chart, (A.44)–(A.45b) in common angular labels recover the profiles before the corner momentum shift is inverted. The clock symbols in this description omit the angular pair. To invoke (AC9) on the full GNS space one must establish the asserted reduction of the actual closed clock window and the matched sequences there.
