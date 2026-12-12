# A sharp phase volume for the radial constants

The nonconstant radial modes alone do not account for the leading logarithmic cost of a small two-copy reading when the radial resolution $N$ stays fixed. This note proves the extra bound for [the paired measurement](paired_rank.md) by controlling the nonconstant angular part of the first radial-zero position. Use the same area, widths and positive corner band as in that note. The estimate is uniform in the two cutoffs and the reading threshold.

## 1. A determinant inequality

Let $P$ be a rank $M$ orthogonal projection on a complex Hilbert space with infinite-dimensional complement, $Q=I-P$, and $a$ bounded self-adjoint. All compressed determinants use the range of $P$. We claim

$$
   \log\det(Pe^{2a}P)+\log\det(Pe^{-2a}P)
             \ \ge\ 4\|Q aP\|_1-2M\log 2 .                         \tag{AV1}
$$

Here the subscript denotes trace norm. This requires no smallness of the multiplier.

Put $J=2P-I$, $B(t)=e^{t a}J e^{-t a}$ and let $\wedge^M$ denote the action on the antisymmetric $M$-fold tensor product. The function

$$
                  t\longmapsto\log\|\wedge^M B(t)\|
$$

is convex by the three-lines theorem, applied to scalar matrix elements on each strip. The norms along each vertical boundary are constant by unitarity and the analytic family is bounded on each closed vertical strip. At zero the logarithm vanishes. Since

$$
        B(t)J=I+t(a-JaJ)+O(t^2),\qquad
              a-JaJ=2(QaP+PaQ),
$$

its right slope at zero is at least $2\|QaP\|_1$. Indeed take a unit wedge of eigenvectors for all positive eigenvalues of $a-JaJ$, padded to $M$ by null vectors. The expectation of $\wedge^M(B(t)J)$ there has first derivative equal to the sum of those eigenvalues. The positive eigenvalues are precisely twice the nonzero singular values of $QaP$. Convexity now gives $\|\wedge^M B(1)\|\ge\exp(2\|QaP\|_1)$.

In fact the same argument for $\wedge^m$ shows that the first $m$ log singular norms of $B(1)$ have sum at least $2\sum_{j=1}^m\sigma_j$ for every $m\le M$, where $\sigma_j$ are the singular values of $QaP$ in decreasing order, padded by zeros. Take the largest $m$ eigenvalues in the slope calculation.

Put $E=e^a P e^{-a}$, an idempotent of rank $M$. On its range and orthogonal complement it has block form $\left(\begin{smallmatrix}I&K_0\\0&0\end{smallmatrix}\right)$. A singular value decomposition of $K_0$ reduces $E$ to two-dimensional blocks and zeros. For each of the $M$ singular values $k_j$ of $K_0$ padded by zeros, the corresponding nonzero singular value of $E$ is $s_j=\sqrt{1+k_j^2}$ and the two singular values of $2E-I$ are $s_j\pm k_j$. Additional directions contribute ones to the latter. Thus the $M$ largest log singular norms of $B(1)$ are $l_j=\log(s_j+k_j)$ and $\cosh l_j=s_j$.

The partial-sum inequalities give $\sum(l_j-t)_+\ge\sum(2\sigma_j-t)_+$ for every $t\ge0$, by maximizing the corresponding prefix sum minus its length times $t$. Integrating against $1/\cosh^2 t$ and using the nonzero spectrum of $E^*E=e^{-a} P e^{2a}P e^{-a}$ gives

$$
   \begin{split}
     \log\det(Pe^{2a}P)+\log\det(Pe^{-2a}P)
        &=2\sum_j\log s_j=2\sum_j\log\cosh l_j\\
        &\ge 2\sum_j\log\cosh(2\sigma_j)
         \ge 4\|Q aP\|_1-2M\log 2.
   \end{split}
$$

This proves (AV1). For purely off-diagonal $a$ one has $JaJ=-a$ and $B(1)J=e^{2a}$, giving equality in the first inequality. Scaling an off-diagonal example of full off-diagonal rank shows sharpness of the additive constant in (AV1).

## 2. Integration over the nonconstant angular harmonics

Use probability measure $d\sigma=d\Omega/(4\pi)$ on the sphere. Take $P$ to project onto all harmonics through degree $L$, of dimension $M=(L+1)^2$. Write $K(y,z)$ for its integral kernel and define

$$
 \begin{split}
       (Tf)(y)&=\frac1M\int |K(y,z)|^2 f(z)\,d\sigma(z),\\
       F(a)&=\log\det(Pe^{2a}P)+\log\det(Pe^{-2a}P).
 \end{split}
$$

Here $a$ is a real angular polynomial acting by multiplication, with degree at most $L$. The addition theorem gives $K(y,y)=M$, so $T1=1$. For any multiplier $\psi$ of modulus at most one,

$$
         \operatorname{Tr}(P\psi Q aP)=
                        M\int \psi(y)(I-T)a(y)\,d\sigma(y).
$$

Use the sign of $(I-T)a$ and trace-norm duality in (AV1). This gives

$$
                  F(a)\ge4M\|(I-T)a\|_{L^1(d\sigma)}
                                           -2M\log 2 .
 \tag{AV2}
$$

The multiplier $1-\lambda_\ell$ of $I-T$ at degree $1\le\ell\le L$ satisfies

$$
          1-\lambda_\ell\ge c\,\ell^2/M,\qquad
          \det\big((I-T)|_{\operatorname{ran}P\ominus\mathbf 1}\big)
                                                        \ge e^{-CM}.
 \tag{AV3}
$$

To see this let $P_j$ denote the Legendre polynomial with $P_j(1)=1$. By the addition theorem and orthogonality of the Legendre polynomials, writing $u=y\cdot z$,

$$
    K(y,z)=\sum_{j=0}^L(2j+1)P_j(u),\qquad
    1-\lambda_\ell=\frac1M\int |K(y,z)|^2(1-P_\ell(u))\,d\sigma(z).
$$

Indeed one may expand the zonal polynomial $|K|^2$ in the same basis and apply each projection separately. The integrand is nonnegative by $|P_\ell|\le1$. For $t=(1-u)/2$ the expansion

$$
        P_j(1-2t)=\sum_{h=0}^j
             (-1)^h\frac{(j+h)!}{(j-h)!(h!)^2}t^h
$$

follows from Rodrigues' formula. The terms of order $h\ge2$ sum in absolute value to at most $C(j^2t)^2$ when $j^2t$ is sufficiently small, by bounding the factorial ratio by $(2j)^{2h}$. Thus on $\delta/M\le t\le2\delta/M$ for a small fixed $\delta>0$, $P_j\ge1/2$ for $0\le j\le L$ and $1-P_\ell\ge c\ell^2/M$. Here $K\ge M/2$ and the annulus has probability $\delta/M$, giving the first bound. For the second use multiplicity $2\ell+1$ and

$$
       \sum_{\ell=1}^L(2\ell+1)\log((L+1)/\ell)\le C M,
$$

obtained by grouping $\ell/(L+1)$ into dyadic intervals.

Let $d_0=M-1$ and let $e(y)$ be the vector of an orthonormal real basis of the nonconstant harmonic subspace in $L^2(d\sigma)$. For $d_0>0$ and $\beta>0$,

$$
 \int_{\mathbb R^{d_0}}
        \exp\!\left(-\beta M\int |e(y)\cdot z|\,d\sigma(y)\right)dz
        \le\frac{(2d_0/(\beta M))^{d_0}}{\sqrt{d_0!}}
        \le\left(\frac{C}{\beta\sqrt M}\right)^{d_0}.
 \tag{AV4}
$$

For the proof use a probability law on $d_0$ points $y_i$ with density $(\det V)^2/d_0!$ relative to the product law, where $V$ has rows $e(y_i)^\top$. Expansion of the determinant and orthonormality give normalization. Integrating out all but one point gives marginal density $|e(y_i)|^2/d_0=1$ by the same argument. Jensen therefore bounds the integrand in (AV4) by the mean of $\exp(-(\beta M/d_0)\sum_i |(Vz)_i|)$. For each invertible $V$ its integral in $z$ is $(2d_0/(\beta M))^{d_0}/|\det V|$. The mean of the reciprocal determinant in this law is at most $1/\sqrt{d_0!}$ by Cauchy–Schwarz in the product law. This proves (AV4).

Write the first radial-zero position as

$$
       a(y)=D^{-1/2}\sum_{\ell m}q^1_{0\ell m}Y_{\ell m}(y)
            = a_{\rm const}+(4\pi D)^{-1/2}e(y)\cdot q_0',
$$

with $Y_{\ell m}$ orthonormal for $d\Omega$, $q_0'$ the list with the monopole omitted, and $D=(1-\epsilon)/2$. For every $N\ge1$,

$$
              \int_{\mathbb R^{d_0}} e^{-NF(a)/2}\,dq_0'
                  \le e^{C NM}\left(\frac{C}{N\sqrt M}\right)^{d_0}.
 \tag{AV5}
$$

Indeed apply (AV2), change the nonconstant coefficients by the multiplier $I-T$ using (AV3), then apply (AV4). The bound is independent of the constant. At $M=1$ use the empty determinant and the integral over no variables, both equal to one.

## 3. Radial determinants with an integrable logarithmic weight

The following argument keeps uniform constants in both cutoffs. Let $\omega(r)>0$ almost everywhere on $[0,D]$, with $\omega$ and $\log\omega$ integrable. It includes both $\omega=1$ and $\omega(r)=\sqrt r$. Put

$$
                    c_\omega=\tfrac12
               \exp\!\left(D^{-1}\int_0^D\log\omega(r)\,dr\right)>0 .
$$

Use either list of normalized sines or cosines of frequencies $1,\ldots,N$ in $L^2([0,D],dr)$, with variable $x=\pi r/D$. The cosine list may also start at the normalized constant $D^{-1/2}$. For any bounded real $g$ of radial mean zero, the Gram matrix of a list of length $k$ with weight $\omega e^{2g}$ has determinant at least

$$
                                  c_\omega^k .
 \tag{AV6}
$$

In fact the successive factors in the Gram determinant are squared norms after subtraction of combinations of earlier entries. Each residual $u$ with highest frequency $j\ge1$ satisfies

$$
                       \frac1D\int_0^D\log|u(r)|\,dr
                                          \ge-\tfrac12\log(2D).
$$

Its modulus is even in $x$, so the average equals the full circle average. Multiplying by $e^{ijx}$ gives an ordinary polynomial in $e^{ix}$ with leading coefficient of modulus $1/\sqrt{2D}$. For each root $z$ the circle average of $\log|e^{ix}-z|$ is $\log\max(1,|z|)$, by the power series of the logarithm and the integrable unit-circle limit. This proves the estimate, also valid for the normalized constant. Jensen and the zero mean of $g$ now give

$$
        \int_0^D \omega e^{2g}|u|^2\,dr
             \ge D\exp\!\left(\frac1D\int_0^D
                               (\log\omega+2g+2\log|u|)\,dr\right)
             \ge c_\omega .
$$

Multiplication proves (AV6).

Take $Q^1(r,y)=a(y)+g(r,y)$ with the radial mean $a$ from §2. Let $R_+$ be the full product Gram matrix of the normalized positive-frequency sines times the angular harmonics in $dr\,d\Omega$ with weight $\omega e^{2Q^1}$. Let $R_-$ use the positive-frequency cosines and weight $\omega e^{-2Q^1}$. Then

$$
               \det R_+\det R_-\ge c_\omega^{2NM}\, e^{N F(a)} .
 \tag{AV7}
$$

To verify this for each sign, first at angle $y$ form the $N\times N$ radial matrix $A_y$ with weight $\omega e^{\pm2g(\cdot,y)}$. By (AV6) its log determinant is at least $N\log c_\omega$. Next orthonormalize the angular list $e^{\pm a}Y_{\ell m}$ using its Gram matrix $G_\pm$ representing $Pe^{\pm2a}P$. For the resulting angular isometry $V:\mathbb C^M\to L^2(d\Omega)$, write $\mathcal V=V\otimes I_N$. The full determinant is

$$
            (\det G_\pm)^N
                  \det(\mathcal V^* M_A\mathcal V),
$$

where $M_A$ multiplies by $A_y$ on $N$-component functions. On an orthonormal eigenbasis of the compressed matrix use scalar Jensen for $\log$ in the spectral measures of $M_A$. This gives

$$
   \log\det(\mathcal V^* M_A\mathcal V)
     \ge \operatorname{Tr}(\mathcal V^* M_{\log A}\mathcal V)
     =\int\left(\sum_{i=1}^M |V_i(y)|^2\right)
                              \log\det A_y\,d\Omega(y)
     \ge MN\log c_\omega ,
$$

where $V_i$ are the orthonormalized columns. At each finite cutoff $g$ is bounded, so all radial matrices are bounded above and below by positive multiples of the fixed radial Gram matrix with weight $\omega$, justifying these logarithms. Combining the two signs proves (AV7). In particular the radial nonconstant data cannot remove the angular determinant cost by concentrating the exponential weights.

## 4. The phase volume and the probability bound

Suppose the measured low event implies, for some $t\ge1$,

$$
 \int_{S^2}\int_0^D\omega(r)
     \left(|(Q^1)'|^2+P_1^2+
                    e^{2Q^1}|(Q^2)'|^2+e^{-2Q^1}P_2^2\right)
                         \,dr\,d\Omega\le C t .
 \tag{AV8}
$$

For the classical reading $U_b\le R$, [the weighted energy estimate](weighted_energy.md) (WE1) gives this with $\omega=\sqrt r$ and $t=\log(e+R)$. Alternatively [the original unweighted bound](symbol_nonlinear.md) (SN4) gives this with $\omega=1$ and $t=\log(e(N+1)(1+R))$. Constants in the volume bound may depend on the fixed weight and the constant in (AV8).

Drop the $M$ second radial-zero positions, absent from (AV8), and hold all second radial-zero momenta fixed. In the first polarization hold just the radial and angular constant position fixed. Minimize the first momentum term over the corresponding single constant momentum. The resulting enlarged event involves

$$
                       d'=2NM+M-1
$$

remaining canonical pairs, with the fixed data as parameters. Its ordinary Lebesgue phase volume on those pairs is bounded uniformly by

$$
                             \left(\frac{C t}{N^2 M}\right)^{d'} .
 \tag{AV9}
$$

To prove the bound, majorize the indicator by $\exp(C\lambda t)$ times the exponential of minus $\lambda$ times the minimized energy, with $\lambda>0$. At fixed first positions integrate the nonconstant second pairs, completing the momentum square at the fixed zero momenta and discarding its nonnegative minimum. Just as in (SR1) of [the rank estimate](symbol_rank.md), the two Gram matrices enter with determinant power $-1/2$, with the derivative of the second positions giving the radial frequency product. By (AV7) the result for this part is at most

$$
       \left(\frac{\pi}{\lambda}\right)^{NM}
       \left(\frac{D^N}{\pi^N N!}\right)^M
                         c_\omega^{-NM} e^{-N F(a)/2}.
$$

The remaining angular determinant no longer depends on the nonconstant radial coordinates. Integrate the first positive-frequency positions by (AV6) at $g=0$, obtaining the same frequency product and a factor at most $(C/\lambda)^{NM/2}$. Integrate their radial-zero nonconstant angular positions using (AV5).

For all first momenta the Gram determinant with weight $\omega$ is at least $c_\omega^{(N+1)M}$ by (AV6) for the full cosine basis and angular orthogonality. Minimizing over the single constant momentum replaces this matrix by its Schur complement, dividing the determinant by the constant entry $D^{-1}\int_0^D\omega$. Its Gaussian integral therefore costs at most $e^{C NM}\lambda^{-(NM+d_0)/2}$. This argument also works when the weight mixes the constant and positive radial frequencies.

Combining the factors gives the bound

$$
      e^{C\lambda t+C NM}\,
           \lambda^{-2NM-d_0/2}(N!)^{-2M}
                                  (N\sqrt M)^{-d_0}.
$$

Use $\lambda=NM/t$ and $N!\ge(N/e)^N$. Apart from $e^{C NM}$ this is at most

$$
         \left(\frac{t}{N^2 M}\right)^{2NM}
                    \left(\frac{\sqrt t}{N^{3/2} M}\right)^{d_0}.
$$

Since $(N/t)^{d_0/2}\le e^{C NM}$, this proves (AV9).

For the commuting paired measurement the held variables can be obtained by measuring **individual** second zero momenta and one first zero position on each leg. They live on distinct labels. The missing conjugates do not occur in the enlarged test. Thus conditional product inputs remain product on the $d'$ pairs, exactly as in the proof of (PR6). Its density bound $(2/(\pi\hbar))^{d'}$ and the Schmidt triangle inequality give for every vector $\Phi$ of unit norm and Schmidt rank at most $r$,

$$
                 \|D_b\Phi\|^2
                      \le r\left(\frac{C t}{N^2 M}\right)^{(2N+1)M-1}.
 \tag{AV10}
$$

In particular at fixed $R$ and $NM\to\infty$ (WE1) allows a constant $t$. This yields the leading logarithmic cost $(2N+1)M\log(N^2 M)$ also when $N$ stays bounded, matching (PR15) in [the paired construction](paired_rank.md).
