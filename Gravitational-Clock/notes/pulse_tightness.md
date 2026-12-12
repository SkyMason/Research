# Recovering regular oscillator laws from bounded pulse probabilities

The [one-mode test](one_pulse.md) excludes point spectrum of a translation from probabilities at a total set of preparations. Here is a stronger conclusion if one may use one more preparation per input. Testing both quadratures permits a single input instead. No limiting matrix element, even for a displacement, is needed to infer **tightness**. We first work at finite resolution and then give consequences for sequential matching in [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4).

## 1. Two inputs

Use unit vectors $\psi_j$, position observables $Q_j$ and translations $T_j$ with

$$
             T_j^*Q_j T_j=Q_j+a,\qquad a>0.
$$

Write $C_j=(T_j+T_j^*)/2$, and take just one additional sequence

$$
              \eta_j=e^{i\pi C_j/4}\psi_j .
 \tag{T1}
$$

In the regular one-mode representation this is the bounded momentum-cosine pulse. Use the same displacement through all resolutions. Fix $b>0$ and let $\mathcal F_b$ consist of real-valued functions on the line bounded in modulus by one, extending to entire functions with distributional Fourier support in $[-b,b]$ and bounded derivatives of every order on the line. The bandwidth can be arbitrarily small at any fixed displacement.

**Theorem 1.** Suppose for some fixed $0<|\tau|\le\pi/2$ the probabilities

$$
       \left|\langle u_j,e^{i\tau f(Q_j)}u_j\rangle\right|^2
             \qquad(u_j=\psi_j,\eta_j)                               \tag{T2}
$$

converge for each $f\in\mathcal F_b$. Then the laws of $Q_j$ in the original $\psi_j$ are tight. In particular this conclusion uses no convergence of the phases of those amplitudes. Conversely ordinary weak convergence of the two position laws to probability measures implies convergence of all these tests. Tightness alone gives this converse on a subsequence.

### An escaping subsequence

Put $\mu_j(B)=\|1_B(Q_j)\psi_j\|^2$. Suppose tightness fails. Select a subsequence converging on the one-point compactification, with lost mass $d>0$ at infinity. Indeed choose intervals of radii tending to infinity with a common lower bound on the tails, then pass to a further subsequence. Let $\mu$ be the finite part, of mass $1-d$.

Fix any $0<\omega<b$. We will use the following observation for $r(x)=1,\cos(\omega x),\sin(\omega x)$. If $0<d<1$ then (T2) on $\psi_j$ fails using the carrier $r=1$. If $d=1$ then (T2) on $\psi_j$ implies

$$
             \operatorname{Var}_{\mu_j} r\longrightarrow0
 \tag{T3}
$$

along that subsequence for both trigonometric carriers.

To see this, in the second case suppose the variance has a positive lower bound on a further subsequence. In either case use the shell construction of [the one-pulse note](one_pulse.md), §3. Take a small tolerance $\varepsilon>0$, a central interval of continuity radius $R$ with $\mu$ mass within $\varepsilon$ of $1-d$, and a nonnegative Schwartz kernel $K$ of integral one with Fourier support in $[-(b-\omega),b-\omega]$. Take $H$ with kernel tail outside $[-H,H]$ below $\varepsilon$. Along a further subsequence choose individual shells $l_s<|x|\le u_s$ separated from all previous shells and the center by more than $4H$, such that the mass outside the union of the central interval and the current shell is at most $3\varepsilon$. This follows by taking $l_s$ a continuity radius, then selecting a late index and finally $u_s$ by finiteness, as in that note. Require also that the central mass differ from $1-d$ by at most $2\varepsilon$.

Use

$$
   f(x)=r(x)\big(K*1_E\big)(x),\qquad
   E=\bigcup_{s\ {\rm even}}\{l_s-H\le |x|\le u_s+H\}.
$$

This is in $\mathcal F_b$. On odd indices its variance is $O(\varepsilon)$ since $|f|\le\varepsilon$ on the center and the current shell. On even indices it differs by at most $\varepsilon$ from zero on the center and from $r$ on the current shell. Its variance therefore differs by $O(\varepsilon)$ from $d(1-d)$ in the first case and from $\operatorname{Var}_{\mu_j} r$ in the second. These error estimates follow immediately by comparing both moments of variables bounded by one. Taking the tolerance small relative to the strictly positive gap contradicts (T2) by (P8) of the one-pulse note. This proves the observation.

### A fixed pulse prevents escape to one point

We have reduced the failure to $d=1$, with (T3). Write

$$
         V_j=e^{i\pi Q_j/(2a)},\qquad Y_j=V_j^2.
$$

Take $\omega=\pi/(2ma)<b$ with an integer $m\ge1$. The two variance limits first give $\|(e^{i\omega Q_j}-z_j)\psi_j\|\to0$ for some unimodular $z_j$, since $1-|\langle e^{i\omega Q_j}\rangle|^2$ is their sum. Taking the fixed $m$th power by telescoping gives $\|(V_j-\lambda_j)\psi_j\|\to0$ for $\lambda_j=z_j^m$. The same conclusion holds for $Y_j$ with $\lambda_j^2$. By translation covariance $V_j T_j V_j^*=i T_j$, so the matrix elements of $T_j$ and $T_j^2$ in $\psi_j$ tend to zero. For instance for any uniformly bounded $B_j$, conjugation by $V_j$ changes its expectation by $o(1)$ on these vectors. It follows that

$$
         \langle C_j\rangle_{\psi_j}\to0,\qquad
         \langle C_j^2\rangle_{\psi_j}\to1/2 .
 \tag{T4}
$$

Conjugation by $Y_j$ sends $C_j$ to $-C_j$. Thus

$$
 |\langle\eta_j,Y_j\eta_j\rangle|
       = |\langle\psi_j,e^{-i\pi C_j/2}\psi_j\rangle|+o(1).
$$

The squared term on the right has upper limit at most $1/2$ by (T4) and the independent-pair estimate (P8) applied to the law of $C_j$ at $\pi/2$.

On the other hand the $Q_j$ laws in $\eta_j$ still escape every compact set. Indeed approximate $e^{i\pi C_j/4}$ uniformly in norm by a fixed polynomial of $T_j,T_j^*$ using its Taylor series. Each translate of $\psi_j$ escapes every compact interval and so does each finite linear combination. Apply (T3) to $\eta_j$ by the second input assumption of (T2). This gives approximate eigenvectors of $V_j$, hence of $Y_j$, and $|\langle\eta_j,Y_j\eta_j\rangle|\to1$. The contradiction proves Theorem 1. $\square$

Both input tests have a role. Packets with supports shrinking to a point whose location tends to infinity have return probabilities tending to one for every fixed function with bounded derivative, by the vanishing diameter of the phase on the packet. They need not be tight. The second input enforces the conjugate measurement.

### Both quadratures on just the original input

**Theorem 2.** Suppose at each resolution $(Q_j,P_j)$ is an ordinary Weyl pair with fixed $\hbar>0$ and possible spectator multiplicity. Assume convergence of (T2) on $\psi_j$ alone for both position and momentum, with any two positive bandwidths. Both laws are tight.

Indeed if position is not tight, take the escaping subsequence above. The constant-carrier test excludes partial escape. By (T3), for every $0<\omega<b$,

$$
             |\langle\psi_j,e^{i\omega Q_j}\psi_j\rangle|\to1.
$$

For each fixed $s\ne0$ choose such an $\omega$ with $\hbar\omega s\notin2\pi\mathbb Z$. The approximate eigenvector property for $e^{i\omega Q_j}$ and the Weyl relation imply $\langle\psi_j,e^{isP_j}\psi_j\rangle\to0$. Fourier inversion of compact smooth tests in momentum and dominated convergence now show that the momentum laws escape every bounded interval along this same subsequence. Applying (T3) to momentum then forces the modulus of the last characteristic function to approach one at each positive frequency below the momentum bandwidth, a contradiction. Exchange the two quadratures to prove momentum tightness. $\square$

## 2. What follows on the full representation

Suppose the translation-covariant pair at finite resolution is an ordinary oscillator, possibly with arbitrary spectator multiplicity. Suppose (T2) holds for each member of a total set of limiting unit preparations with the stated representatives and extra pulse. Additionally suppose $W(t)$ are unitary position displacements in the represented space and

$$
   \langle\psi,W(t)\psi\rangle
      =\lim_j\langle\psi_j,e^{itQ_j}\psi_j\rangle\qquad(t\in\mathbb R).
 \tag{T5}
$$

Theorem 1 gives strong continuity of $W(t)$ at the identity. Indeed outside $[-R,R]$ the phase difference from one is bounded by two and the probabilities are uniformly small for large $R$. Inside the difference is bounded by $R|t|$. Pass to the limit and use
$\|(W(t)-I)\psi\|^2=2-2\operatorname{Re}\langle\psi,W(t)\psi\rangle$,
then totality and the uniform operator norm bound. The Weyl group law now gives strong continuity everywhere. Even a conjugate single translation $T$ satisfying $T^*W(t)T=e^{iat}W(t)$ cannot have an eigenvector, since the characteristic function of such a vector would vanish for every $t$ with $at\notin2\pi\mathbb Z$.

To exclude an eigenvector of $T$, even **modulus** matching in (T5) suffices. Then $|\langle\psi,W(t)\psi\rangle|\to1$ as $t\to0$ on the total set. Thus $W(t)^*\psi$ approaches $\psi$ up to a phase that can depend on $t$. If $T\chi=\lambda\chi$ for a unit vector $\chi$, choose $\psi$ in the total set with $\langle\chi,\psi\rangle\ne0$. Take $t_n\to0$ with distinct $e^{iat_n}$. The vectors $W(t_n)\chi$ are orthonormal by conjugation, while $|\langle W(t_n)\chi,\psi\rangle|\to|\langle\chi,\psi\rangle|>0$, violating Bessel's inequality. This argument makes no claim about continuity of arbitrary scalar phases.

### Finite sets of modes

Apply Theorem 2 to every member of a finite list of regular oscillator pairs in common Schrödinger coordinates. A uniform bound on any positive moment is unnecessary. The reduced density operators $\sigma_j$ on this finite list, for one fixed original input family, are precompact in trace norm.

Indeed use the position and momentum box projections $E_R,F_R$ in the common Schrödinger realization of the list. The union bound on the separate position tails, and separately on the momentum tails, makes $\|(I-E_R)\psi_j\|+\|(I-F_R)\psi_j\|$ uniformly small with identity on spectators. But $E_RF_R$ is compact on the finite list by the finite-volume Fourier kernel estimate. More explicitly $E_R$ times inverse Fourier transform restricted to the momentum box has Hilbert–Schmidt norm squared equal to the product of the box volumes divided by $(2\pi\hbar)^m$ for $m$ pairs. Approximate $E_RF_R$ by a finite-rank operator. Since

$$
    \|(I-E_RF_R)\psi_j\|
         \le\|(I-E_R)\psi_j\|+\|(I-F_R)\psi_j\|,
$$

there is a finite-rank projection $L$ on the list with $\operatorname{Tr}[(I-L)\sigma_j]$ uniformly small. The trace norm distance to $L\sigma_j L$ is bounded by twice the square root of this quantity by factoring through $\sigma_j^{1/2}$ and using the Hilbert–Schmidt Cauchy–Schwarz inequality. Finite-dimensional compactness proves the assertion.

If the matrix elements against all finite-pair Schwartz kernels have limits, the limiting state on this list is normal and the reduced operators converge in trace norm. Every cluster point is the same since the Hermite rank-one tests determine all its entries. This proves convergence of the expectations of **all** bounded operators of that finite list on the original input family. To identify a stipulated limiting representation of any further symbols one still needs matching for the observables in question. Regularity for every finite list need not imply normality in a common infinite product Gaussian representation.

## 3. Continuity in the profile

There is a useful extension when (T5) holds for every smearing in a space of profiles. Let $\mathcal E$ be a real complete metrizable topological vector space. Suppose $W(f+g)=W(f)W(g)$ for $f,g\in\mathcal E$. For every $\psi$ in a total set suppose the function $\langle\psi,W(f)\psi\rangle$ is Borel, for example as a pointwise limit of the continuous finite cutoff amplitudes. Suppose the one-dimensional test above applies on every line, giving $W(tf)\psi\to\psi$ as $t\to0$.

Then $W(f)$ is strongly continuous in the topology of $\mathcal E$. To see this fix $\psi$ in the total set. For every $\eta>0$ the Borel sets

$$
      B_m=\{f:\|(W(f/m)-I)\psi\|<\eta/2\}\qquad(m\ge1)
$$

cover $\mathcal E$. One is nonmeager by Baire. The difference $B_m-B_m$ contains a neighborhood of zero, since $B_m$ is comeager in some nonempty open set modulo restriction to that set, and two sufficiently close translates of it meet there by Baire. By the group law the orbit norm at $(f-g)/m$ for $f,g\in B_m$ is below $\eta$. Scalar dilation preserves neighborhoods, proving continuity first on the chosen vector, then everywhere by totality. This argument does not require a separable **target** Hilbert space. If only smooth angular profiles are tested it gives continuity for their Fréchet topology. An $L^2$ conclusion requires the hypotheses on the full $L^2$ parameter space or a separate extension argument.

## 4. Scope for the gravitational clock

For the constant second polarization pair of [the one-mode test](one_pulse.md), the pulse in (T1) is generated by a bounded smooth function of a single momentum. The other tests are bounded smooth functions of a single position. They are simpler than a quantum clock source. The constructions here are conditional on convergence of the specified fixed probes **after the same earlier preparations** at finite resolution. In particular (T5) alone does not supply (T2), and (T2) alone does not assert that a proposed abstract $W(t)$ agrees with the finite-resolution amplitudes. If these tests hold on the stated total set and the actual clock commutes with $T$, no nonzero window can have finite rank. The ordered operator domain and existence of a finite-cost trial vector still have to be addressed separately.
