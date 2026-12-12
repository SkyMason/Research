# One smooth change of angular basis forces escape under the midpoint graph identity

We use a single smooth dual angular basis, arbitrarily close in operator norm to the ordinary harmonics, and the original centered Gaussian representation. The first-half velocity identity in [midpoint_parity.md](midpoint_parity.md) forces **strong escape of every finite incoming window** along selected ranks of this basis, assuming the local graph identity below. This works for every growth of the radial cutoff, including $N=L$. It needs only the first square of the ordered focus. It gives a necessary test for any nonzero incoming limit asserted to be independent of such changes of basis. We do not assert that [v4](https://arxiv.org/pdf/2611.34924v4) proves this independence or the graph identity.

The construction uses real skew rotations of finite bands of harmonics. The evaluated canonical pairs are entangled with unused directions of the original Gaussian. A displacement in one unused direction commutes with the whole local column. Its pairing with the odd endpoint position is nonzero. This is detectable even when the local entanglement tends to zero. The quantitative angular estimate applies to projections onto the actual low spectral subspace of the **uncapped** form, with no occupation cutoff on its vectors.

## 1. Setting and result

Let $k=L+1$, $M=k^2$, $D=(1-\epsilon)/2$, $v_*=\epsilon+D$, $d\sigma=d\Omega/(4\pi)$, and $H_k=k/\sqrt{4\pi}$. Write $D_k$ for projection through angular degree $k-1$ and $u_y=D_k\delta_y/H_k$ for the unit evaluation vector with respect to $d\Omega$. Use the ordinary radial cosines through $N\ge1$ in both polarizations. Fix the radiation Gaussian of (4.9) centered with angularly uniform widths for each channel. In each channel put

$$
              x(v)=a^\dagger(v)+a(v),\qquad
              p(v)=i(a^\dagger(v)-a(v))
$$

on real vectors $v$ of the angular one-particle space. Both have unit variance for unit vectors, with $[x(v),p(w)]=2i\langle v,w\rangle I$. Physical widths are restored by multiplying by $\Delta q$ and $\hbar/(2\Delta q)$ respectively. Use the odd-mode coefficient

$$
         b_{N,k}=2H_k\sqrt{2/D}
                       \left(\sum_{\substack{1\le n\le N\\ n\ {\rm odd}}}
                                      (\Delta q_{1,n})^2\right)^{1/2}.
                                                                         \tag{T1}
$$

For fixed positive widths $b_{N,k}^2\ge c M$ uniformly in $N\ge1$, and for the widths near (4.19) it is comparable to $M\log(N+1)$.

Take a countable real dual pair of angular bases, used in all radial channels. Use the rank-$M$ projection $P$ on momenta and $P^*$ on positions, counting the same number of canonical pairs in each list. The evaluation coefficient vectors for positions and momenta are respectively $H_k\alpha_y=P\delta_y$ and $H_k\beta_y=P^*\delta_y$. Our construction at the selected ranks has $\langle\alpha_y,\beta_y\rangle=1$ exactly. Thus $x(\alpha_y),p(\beta_y)$ are standard canonical quadratures on a subspace of the original oscillators. We call these the evaluated pairs. The **raw** angular space $E_y$ below contains both coefficient vectors and has dimension three. Its Fock factor over all retained channels is formed using the original Gaussian oscillators, before resolving these canonical pairs from their commuting complement. The raw vacuum is the tensor factor of the original radiation vacuum. This convention is essential.

At a fixed regular corner use the following hypotheses.

* The local first column at $y$ through $v_*$ has squared cost $E_y^{\rm vel}$ and integrated first velocity $A_y$, acting on the evaluated pairs with spectator identity. Use the first square in (4.16) and (6) of [midpoint_parity.md](midpoint_parity.md), so

$$
                  \|A_y f\|\le c_*\sqrt{E_y^{\rm vel}[f]},\qquad
                      c_*=2\sqrt{\log(v_*/\epsilon)} .
                                                                         \tag{T2}
$$

  The column and its domain tensor with the identity also on the **commuting complement within the raw factor**. At the level of the classical evaluation this is the ordinary active reconstruction in the indicated canonical pairs. The tensor condition on domains is additional.
* In that raw factor let $R_y$ reverse the signs of all odd radial modes in both polarizations, on the whole raw angular space. Let $w$ be the real unit vector of odd first-polarization channels with coefficients $-\Delta q_{1,n}/(\sum_{n\ {\rm odd}}(\Delta q_{1,n})^2)^{1/2}$. With $\mathcal N_{\rm raw}$ the particle number in the raw factor, assume the weak identity

$$
 \begin{split}
      B_y&=b_{N,k}\,x(\alpha_y\otimes w),\\
      \langle R_y g,B_y f\rangle
        &=\langle R_y g,A_y f\rangle-\langle A_y g,R_y f\rangle
 \end{split}                                                            \tag{T3}
$$

  whenever $f,g$ have finite column cost and $f\in D(\mathcal N_{\rm raw}^{1/2})$. Section 3 gives a sufficient finite-Hermite graph condition. This is an identity of pairings and requires no domain invariance under $R_y$.
* The global nonnegative closed extended form $\mathcal Q$ under test satisfies

$$
                  \mathcal Q[\Psi]\ \ge\
      c_0\int (E_y^{\rm vel}\otimes I)[\Psi]\,d\sigma(y),\qquad c_0>0 .
                                                                         \tag{T4}
$$

  The outside tensor factor contains the spectators to the raw angular spaces. The fields are measurable, and $c_0$ is uniform along the selected subsequence at this corner. For the genuine uncapped (5.5), cumulative order in (4.16) for $v\ge v_*$ and $e^s\ge s$ give this bound with any uniform positive lower bound on $D\,4\pi\rho_y^2/a_c$. It holds for full smooth strictly positive corners and their uniformly convergent approximations. A spectral cap on the exponential need not give (T4).

**Theorem 1.** Given any $\eta>0$, there is one dual angular basis from $I+S,(I+S)^{-*}$ applied to the ordinary harmonics, with $S^2=0$, $\|S\|<\eta$, preserving smooth convergence for all prefixes of both expansions. Every basis vector is a finite harmonic sum. At the selected ranks $M=k^2\to\infty$ the following holds for any radial counts $N=N(k)\ge1$ and any realization satisfying (T2)–(T4). Write $\Pi_{\le K}$ for total occupation through $K$ in the original representation, and $P_\ell(\mathcal Q)$ for the spectral window through $\ell\ge0$, zero off the domain closure. There are parameters $t_k\to0$, $k t_k\to\infty$ in the construction such that

$$
 \boxed{\displaystyle
      \|P_\ell(\mathcal Q)\Pi_{\le K}\|^2
           \ \le\
       \frac{C}{t_k^2}\left(\frac{K+1}{M}
                          +\frac{\ell}{c_0 b_{N,k}^2}\right).}          \tag{T5}
$$

Here $C$ is independent of the radial count, angular rank and widths, and may depend on $\epsilon$. In particular at every fixed threshold the windows tend strongly to zero. Even the whole sector through $K=o(M t_k^2)$ escapes if $\ell=o(t_k^2 b_{N,k}^2)$ with $c_0$ fixed. For $t_k=(\log k)/k$ one can make $S$ arbitrarily small in any prescribed Schatten class of order $p>2$. One may also take $t_k$ a small constant, giving $K=o(M)$ in that version. All statements are along the specified ranks.

## 2. The dual basis

Take $k$ a large multiple of $16$, $q=k/8$, $F=D_k-D_q$. On $\operatorname{ran}F$ choose a real skew-symmetric orthogonal $J$ using quarter turns in any paired real orthonormal basis, possible since $k^2-q^2$ is even. Extend $J$ by zero on its orthogonal complement. For a real polynomial $\zeta$ of the height $y_3=\cos\theta$ define $H$ on angular functions by multiplication after rotation,

$$
          H f=\zeta J F f .
$$

We choose $\zeta$ with

$$
      D_{2k}\zeta=0,\qquad \|\zeta\|_\infty\le2,\qquad
                 \|F(\zeta^2-1)F\|=o(1),\qquad
                         \deg\zeta\le k^{20}.                          \tag{T6}
$$

Take $g(y)=\sqrt2\cos(k^{20}\theta)$ and $\zeta=g-D_{2k}g$. For a zonal harmonic of degree $j<2k$ the coefficient of $g$ has magnitude at most $C\sqrt{2j+1}(j+1)k^{-20}$. Indeed use integration by parts in $\theta$ on $\sin\theta\,P_j(\cos\theta)$ and the nonnegative Fourier coefficients of the Legendre polynomial in this variable, which sum to one and give derivative norm at most $j$. The other coefficients vanish. Thus $\|D_{2k}g\|_\infty=O(k^{-17})$ by summing the zonal bounds. The same holds for $D_{2k}(g^2-1)$ since $g^2-1=\cos(2k^{20}\theta)$. Products of harmonics through degree $k-1$ have degree at most $2k-2$. This proves (T6) and $D_kH=0$. In particular $H^* H$ differs from $F$ in norm by $o(1)$.

Use a sequence of these blocks, with $k_{j+1}$ a multiple of $16$ larger than $16 k_j^{21}$. The input degrees of each block are $q,\ldots,k-1$, the output degrees lie from $k$ through $k^{20}+k-1$, and these whole degree intervals are disjoint across blocks. Set

$$
               S=\sum_j t_{k_j} H_j,\qquad U=I+S.
$$

The sum is a bounded orthogonal block sum with $S^2=0$, so $U^{-1}=I-S$. For example take $t_k=(\log k)/k$ at all selected ranks. Then $\sum k^2(2t_k)^p$ can be made arbitrarily small for each prescribed $p>2$ by increasing the first rank. The operator norm is at most $2\sup t_k$. More generally we may use $0<t_k\le1/2$, $k t_k\to\infty$, taking the supremum sufficiently small. The change and both adjoints and inverses preserve $C^\infty$ continuously. Indeed within a block the highest harmonic degree is bounded by a fixed power of its least degree, the block norms are bounded, and the blocks are disjoint. Hence every fixed Sobolev norm of the output is bounded by a constant times a sufficiently high Sobolev norm of the input. All ordinary harmonic prefixes converge on smooth functions in every Sobolev norm, also within a multiplet. Conjugation by $U$ or $U^{-*}$ gives the assertion for the two expansions. Each prefix projection differs from its ordinary counterpart in norm by at most $2\|S\|$, since $S D S=0$ for an ordinary prefix $D$.

At the selected rank,

$$
       P=U D_k U^{-1}=D_k+t_k H,\qquad
       \alpha_y=u_y+t_k H u_y,\qquad
       \beta_y=u_y+t_k\zeta(y) J^*F u_y .                              \tag{T7}
$$

The identity follows by cancellation of every preceding block. By skew symmetry $\langle u_y,J^* F u_y\rangle=0$. Since $H u_y$ lies outside $D_k$, the canonical pairing is exactly one. The raw space is

$$
           E_y=\operatorname{span}\{u_y,J^*F u_y,H u_y\}.
$$

Its generating vectors are orthogonal with norms uniformly above zero and bounded, since $\|F u_y\|^2=1-q^2/k^2$ and $H^*H|_F=I+o(1)$. We have $\|\alpha_y\|\le2$ and the real unit vector

$$
                    e_y=H u_y/\|H u_y\|
$$

is perpendicular to $\beta_y$ with $\langle e_y,\alpha_y\rangle=t_k\|H u_y\|\ge c t_k$. This exact perpendicularity gives the required commuting quadrature without any comparison to a pure state in the evaluated variables.

## 3. The graph identity and the commuting displacement

A sufficient realization condition for (T3) is the following. On the evaluated pairs, finite Hermites belong to the domain of the measured first column and have the weak Weyl matrices of [midpoint_parity.md (4)](midpoint_parity.md) for its integral. Require that the inputs in use belong to the graph closure of this finite domain after including arbitrary complementary vectors. In particular this holds if the measured column is the closure on finite Hermites. This sufficient condition is conditional even at a fixed mode count since weak Weyl matrices alone do not ensure that these kets have finite measured cost.

Indeed the evaluated pairs are ordinary canonical pairs because of (T7). Complete their real angular coefficient vectors to dual position and momentum bases in $E_y$ and implement the resulting finite linear change of variables unitarily in each raw channel. The raw parity $R_y$ is then the evaluated parity times the parity on the remaining modes, since each reversed sign acts on a whole radial channel. The midpoint matrix identity on evaluated Hermites tensors with identity on the complement. It gives (T3) on the finite evaluated domain by symmetry of those matrices. If $g_i,f_j$ are finite evaluated approximants, first fix $g_i$ and move $B_y$ to $R_y g_i$ on the left. This is possible since $R_y g_i$ has finite evaluated degree, with no restriction on its complementary factor. Let $f_j\to f$ in the column graph. The right side passes by (T2) and the left side becomes $\langle B_y R_y g_i,f\rangle=\langle R_y g_i,B_y f\rangle$, since $f\in D(\mathcal N_{\rm raw}^{1/2})\subset D(B_y)$ by the linear ladder estimate. Now let $g_i\to g$ in its graph. This proves (T3) without requiring convergence in the graph of $B_y$ of the approximants. The same reasoning applies with a smaller set of admissible inputs provided the stated approximations exist for those used below.

Set

$$
         U_y=\exp\!\big(i x(e_y\otimes w)\big),\qquad
              g=U_y f .
$$

The unitary commutes with all the evaluated positions and momenta, because $\langle e_y,\beta_y\rangle=0$. In the dual completion above its generator acts on the complementary variables alone. Thus $E_y^{\rm vel}[g]=E_y^{\rm vel}[f]$ under the tensor-domain hypothesis, and graph approximation with arbitrary complementary vectors is preserved. In the original raw Fock coordinates, $U_y$ displaces the vacuum by $i e_y\otimes w$, with coefficient $e^{-1/2}$ on the unnormalized exponential vector. Parity reverses this displacement. In particular

$$
    |\langle R_y U_y\Omega, B_y\Omega\rangle|
           = e^{-1/2} b_{N,k}\,t_k\|H u_y\|
                         \ \ge\ c b_{N,k}\,t_k .                        \tag{T8}
$$

Here $\Omega$ denotes just the raw vacuum. The action of $B_y$ on it produces only degree one.

For every local $f$ with finite first-column cost and finite raw number form, (T3) for this one choice of $g$ implies

$$
    \boxed{\displaystyle
            t_k^2\|f\|^2
             \ \le\ C\left(
                 \|\mathcal N_{\rm raw}^{1/2} f\|^2+
                                b_{N,k}^{-2} E_y^{\rm vel}[f]\right).}   \tag{T9}
$$

To see this, put $z=\langle\Omega,f\rangle$, $f_+=f-z\Omega$, $d=\|\mathcal N_{\rm raw}^{1/2}f\|$. Then
$\|f_+\|\le\min(d,\|f\|)$ and the ladder bound gives $\|B_y f_+\|\le C b_{N,k} d$ since $\|\alpha_y\|\le2$. Thus

$$
  \big|\langle R_y U_y f,B_y f\rangle
                   -|z|^2\langle R_y U_y\Omega,B_y\Omega\rangle\big|
                        \le C b_{N,k} d\|f\|.
$$

The actual pairing is at most $2c_*\|f\|\sqrt{E_y^{\rm vel}[f]}$ by (T2)–(T3). In the resulting bound for $c b_{N,k}t_k |z|^2$, replace $|z|^2$ by $\|f\|^2$ by adding at most $C b_{N,k}d\|f\|$ on the right. Divide by $b_{N,k}\|f\|$ for nonzero $f$ and square to get (T9).

## 4. Spectral escape

We give the passage to the angular operator, using [parity_transfer.md (1)–(4)](parity_transfer.md). The subspaces $E_y$ of (T7) are exactly the three-direction case there since $J^*=-J$. Write $P_y^{\rm raw}$ for projection onto $E_y$ times the retained channel projection, and $N_y=d\Gamma(P_y^{\rm raw})$, $J_y=\mathcal N-N_y$ for the raw number and spectator number in the global Fock space. Then

$$
       \int P_y^{\rm raw}\,d\sigma\le C I/M,\qquad
       \int N_y\mathbf1_{\{J_y\le K\}}d\sigma\le C(K+1) I/M.            \tag{T10}
$$

The second estimate holds on all occupation sectors, however high. The low, middle and high angular shells in (T7) are used in its proof to control the norm of the overlap of the raw subspaces at two nearby angles.

Fix an arbitrary global unit test $\eta$ through degree $K$, and a unit $\Psi$ in the range of $P_\ell(\mathcal Q)$. At each angle let $\eta_y$ be the spectator tensor obtained by contracting $\eta$ against the raw vacuum and put $f_y=(I\otimes\langle\eta_y|)\Psi$ on the raw space. Set $c_\Psi=\langle\eta,\Psi\rangle$. By (T10),

$$
 \begin{split}
   \int\|\mathcal N_{\rm raw}^{1/2} f_y\|^2\,d\sigma
                  &\le C(K+1)/M,\\
   \int|\langle\Omega,f_y\rangle-c_\Psi|^2d\sigma
                  &\le C K/M .
 \end{split}                                                            \tag{T11}
$$

Indeed $|\eta_y\rangle\langle\eta_y|\le\mathbf1_{\{J_y\le K\}}$ on spectators, and the squared vacuum-coefficient error is at most $\langle\eta,N_y\eta\rangle$. Also $\int E_y^{\rm vel}[f_y]d\sigma\le\ell/c_0$ by the spectator contraction and (T4). For the form inequality this follows first on bounded spectral truncations of the local positive form, then by monotone convergence. Equivalently apply the column in a spectator orthonormal basis containing the normalized $\eta_y$ whenever it is nonzero. Thus (T9) applies almost everywhere. Integration gives

$$
      |c_\Psi|^2\le 2 C K/M +2\int\|f_y\|^2d\sigma
            \le \frac{C'}{t_k^2}
                      \left(\frac{K+1}M+\frac{\ell}{c_0 b_{N,k}^2}\right).
$$

Taking the supremum over both tests proves (T5). In particular the inputs to the local argument require only the number control (T11), which follows even when the global low-window vectors have infinite number expectation.

For the genuine uncapped form there is a stronger version. Suppose for $v\ge v_*$ the full positive focus form dominates $E_y^{\rm vel}\otimes I$ and $D\,4\pi\rho_y^2/a_c\ge c_0$. Then in (T5) one may replace

$$
                 \frac{\ell}{c_0}\quad\text{by}\quad
                           \log^+(\ell/c_0),                            \tag{T12}
$$

with zero used at $\ell=0$. Indeed Jensen on the unit vector $\Psi$ at each $(y,v)$ gives $\langle\Psi,e^{X_y(v)}\Psi\rangle\ge\exp((E_y^{\rm vel}\otimes I)[\Psi])$ with extended forms understood. Integration over the last interval of length $D$ and Jensen in angle give
$\ell\ge c_0\exp\big(\int(E_y^{\rm vel}\otimes I)[\Psi]\,d\sigma\big)$.
In particular if $\ell<c_0$ there is no such $\Psi$. Otherwise use this sharper first-square bound in (T11). Thus even $\log(1+\ell)=o(t_k^2 b_{N,k}^2)$ suffices for escape of all fixed inputs.

## 5. Scope for the incoming clock

The assertions are at fixed positive coupling and fixed area. If the corner representation is decomposable and the graph and geometric hypotheses hold almost surely with sample-dependent positive $c_0$, (T5) gives strong escape on the joint Hilbert space by dominated convergence. The same holds after tensoring by any further spectator space. No joint uniform lower bound over all corner samples is required. Since finite windows escape at every fixed threshold, every resolvent of $\mathcal Q$ tends strongly to zero along the selected ranks. This follows by splitting at a fixed large threshold and then increasing it.

There are three distinct issues for application.

1. A fixed smooth dual basis can be used to test the asserted mode limit in the original centered representation. Our finite smearing functions are finite harmonic sums. The Gaussian is **not reset** to a new product in the changed dual coordinates. The prescription needs the tensor action on the evaluated canonical pairs in this experiment. The change of basis need not give a unitary on the infinite Fock space. In particular the squared Hilbert–Schmidt norm of $S$ diverges in the examples above, since $H$ is bounded below on a space of dimension comparable to $M$ and $M t_k^2\to\infty$. Smooth convergence of the basis expansions does not imply equivalence of infinite products of newly chosen Gaussians.
2. The essential graph input is (T3) on the contractions $f_y$ and their commuting displacements. The finite matrix reflection identity is exact for the ordinary cosine data in the evaluated pairs. Its validity on those measured domains, and their tensor separation, need verification for any particular realization. A statement of weak Weyl ordering alone does not provide the graph approximation in §3. No translation invariance of the domain under a physical displacement in an evaluated pair was used.
3. The estimate concerns **uncapped finite forms** or other forms satisfying (T4). Under identification with their common limit for this basis, no nonzero incoming resolvent can survive. In particular an ordinary nonzero limiting incoming resolvent obeying these hypotheses cannot be independent of this choice of smooth dual cutoffs. If the physical rule takes a fixed focusing cap first and then increases it as in (C.14), identification with this uncapped path is an extra step. The ordinary harmonic basis with $t_k=0$ has no commuting displacement giving the signal (T8).

A vanishing incoming sector, if established for a specified limit, would not prove finiteness of all accepted sectors in (5.48c). The result here is a test of simultaneous domain, basis and limit assumptions for the actual first square.
