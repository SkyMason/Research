# Smooth symbols and complete flows for tagged oscillator sums

This note treats the **classical chart** and the ordinary zero-coordinate restrictions of the tagged sums. All estimates are at fixed positive parameters and use the centered Gaussian convention of [v4](https://arxiv.org/pdf/2611.34924v4), §§4.3–4.4, (A.45)–(A.48). The main tags are pairs of off-diagonal Hermite matrix units. They give a bounded smooth real symbol with **all derivatives bounded** in both the original canonical coordinates and the regular angular identification chart described below. The Hamiltonian flow is complete on smooth data. We also treat dilation tags, for which the Hamiltonian vector field has at most linear growth.

No modification of a symbol at a finite Gaussian coordinate is made. In particular there is no cutoff on the standardized amplitudes, no deletion of a small-probability event and no requirement of a special order of the exhausting finite sets. These regularity statements do not identify a quantum source prescription on an enlarged representation.

## 1. Heads and tags

Use countably many independent canonical pairs $(q_i,p_i)$, each with a fixed positive width $\sigma_i$, and write

$$
         x_i=q_i/(\sqrt2\sigma_i),\qquad
         y_i=\sqrt2\sigma_i p_i/\hbar .
 \tag{TCa1}
$$

The pairs may include the two radiative polarizations, the mean-removed logarithmic area density $h$, and the angular identification coordinates $\xi_i$ with their shifted conjugate momenta. All **head** widths can be arbitrary. At a fixed incoming area one may use those numerical widths as constants in the classical source.

For each $j\ge1$ fix a real head $e_j$ supported on a finite list of sites $H_j$. The lists can overlap. Each head can be **any finite real linear combination of tensor products of constants and real single-site Schwartz functions** $b_i(q_i,p_i)$. There is no uniform bound in $j$ on the number of terms, their coefficients or the individual Schwartz seminorms. Use

$$
           V=\sum_{j\ge1} e_j\,d_{I_j}.
 \tag{TCa2}
$$

This includes heads obtained from finite Boolean combinations of commuting oscillator level selectors, even with repeated use of the same site. Each finite level projection has a polynomial times a Gaussian as symbol, and one may first reduce products of its projections and their complements in the operator algebra. In particular one can use the symbols of disjoint finite occupation intervals on one fixed oscillator, or the symbols of $(\prod_{l<j}(I-F_l))F_j$ for such selectors $F_j$. In the convention of (C.20) a level $n$ has symbol value $2(-1)^n$ at zero by parity. Both the sum of levels $1,\ldots,2m$ and the sum of levels $0,2m+1$ have zero value there. If $F_j$ are supported on disjoint finite blocks with symbols $c_j$, the head is simply $(\prod_{l<j}(1-c_l))c_j$. For overlapping blocks we make no assumption that pointwise products represent products of operators.

Each $I_j$ is a set of $d_j$ radiative sites outside $H_1\cup\cdots\cup H_j$, taken from the radial constant mode in a fixed polarization. We can require them to be later than any finite prescribed prefix and to avoid earlier tags as well. Order this infinite pool by increasing angular degree. After the finite exclusions take the first $d_j$ available, so the largest pool index is at most $L_j+d_j$ for a finite $L_j$ determined before choosing $d_j$. In [v4 §4.4](https://arxiv.org/pdf/2611.34924v4) all angular harmonics in this pool have a common positive width. The same argument works on a pool with polynomial bounds on widths and reciprocals in its pool index. Section 4 gives a variant for arbitrary tag widths.

### First main choice

Use the symbol of $|3^{I_j}\rangle\langle0^{I_j}|+|0^{I_j}\rangle\langle3^{I_j}|$ on the tag sites. As in [sequence_trace.md (T4)](sequence_trace.md) it is

$$
        d_{I_j}=2\operatorname{Re}\prod_{i\in I_j} a_3(x_i,y_i),
         \qquad
         a_m(x,y)=2e^{-(x^2+y^2)}
                 \frac{[\sqrt2(x+iy)]^m}{\sqrt{m!}} ,
             \qquad \|a_3\|_\infty=\sqrt{18/e^3}<1 .
 \tag{TCa3}
$$

Indeed the Hermite generating function $e^{2(x-u/2)t-t^2}$ in the Gaussian relative-coordinate kernel integral (C.20a) gives $2e^{-x^2-y^2}e^{2(x+iy)t}$ after integration in $u$. Extracting the normalized degree $m$ coefficient gives $a_m$ for $|0\rangle\langle m|$ up to the sign of the Fourier variable, and the conjugate for its adjoint. The modulus is maximal at $x^2+y^2=m/2$. Both symbols vanish at zero for every $m>0$.

### Second main choice

On one site take a fixed odd $m=81$ and define

$$
  X_m=|m\rangle\langle0|+|0\rangle\langle m|,\qquad
  Y_m=i(|m\rangle\langle0|-|0\rangle\langle m|),\qquad
  G_m=P_0+P_m ,
$$

where $P_k=|k\rangle\langle k|$. Then $X_m^2=Y_m^2=G_m$ and $X_mY_m=-Y_mX_m=i(P_0-P_m)$. On $I_j$ use either

$$
            X_m^{\otimes d_j},\qquad
            Y_m\otimes X_m^{\otimes(d_j-1)}
 \tag{TCa3b}
$$

in a fixed order. These two operators anticommute and both square to $G_j=\prod_{i\in I_j}G_m^{(i)}$. Their symbols are products of the real single-site symbols of $X_m,Y_m$, namely $2\operatorname{Re}a_m$ and $2\operatorname{Im}a_m$ with the stated orientation for $a_m$. Each site contributes a factor of supremum at most

$$
              2c_m=\frac{4e^{-m/2}m^{m/2}}{\sqrt{m!}}
                        \le \frac{4}{(2\pi m)^{1/4}}<0.843
                       \qquad(m=81)
$$

by the factorial bound in Stirling's formula. In fact $2c_m<1$ for every $m\ge41$. Every omitted site kills either tag, and also kills the support selector at the symbol level since $m$ is odd.

For (TCa3b) all arguments using (TCa3) below hold with the product of real factors just described and geometric constant $c=2c_m$. In particular the two choices on **the same** block can be estimated at once, and finite linear combinations are allowed. The head at stage $j$ may include support selectors $G_l$ of any earlier tags, $l<j$, or other finite combinations involving those earlier sites. Their labels and symbols are fixed before choosing $d_j$. No uniform bound on these prior head costs is needed.

### Alternative choice

For fixed $0<c<1$, $\kappa\in\mathbb R$, allow

$$
                  d_{I_j}=c^{d_j}
                         \exp\!\left(i\kappa\sum_{i\in I_j}q_i p_i\right).
 \tag{TCa4}
$$

This includes the dilation amplitude $c=\operatorname{sech}(\lambda/2)$ at fixed nonzero strength with the corresponding phase coefficient. Use the real or imaginary part of the sum for a real Hamiltonian. The phase uses the raw product $q_i p_i=\hbar x_i y_i$, independent of widths.

## 2. The angular chart through its walls

Distinguish the angular wall parameters of (A.48b) from the symbols $b_i$ by writing the former as $B_i>0$. Use the smooth exponential chart of that equation,

$$
       Y(\eta)=\exp_{Y_0}\sum_i\eta_i e_i,\qquad
       \|\eta\|_3^2=\sum_i h_i^2\eta_i^2,\qquad h_i=\|e_i\|_{H^3}.
$$

Take a chart containing an $H^3$ ball of radius strictly larger than $B=(\sum_i h_i^2 B_i^2)^{1/2}$ as in the small-chart choice there. We use the smooth independent momenta after the corner shift in Appendix A.4 on this chart. As usual its use on a larger angular chart requires a smooth primitive of the mixed form there. The local homotopy of Appendix A.4 applies on a contractible ball where the data of that homotopy are smooth. The extension below needs only such a ball, with the remaining independent smooth coordinates in their indicated ranges.

With $\pi_i$ the shifted momentum conjugate to $\eta_i$, put $t_i=\eta_i/B_i$. On $|t_i|<1$, the angular canonical pair in a head is

$$
            q_i=\xi_i=\frac{B_i t_i}{\sqrt{1-t_i^2}},\qquad
            p_i=(1-t_i^2)^{3/2}\pi_i .
 \tag{TCa5}
$$

The momentum factor follows by preserving the one-form. Every finite real $\xi_i$ is interior. For **any** sequence of these finite positions, $\eta$ lies in the closed box $\mathcal B=\{|\eta_i|\le B_i\}$ of $H^3$ norm at most $B$.

Extend an angular $b_i$ by zero on $|t_i|\ge1$. This is smooth and all its derivatives in $\eta_i,\pi_i$ are bounded, including uniformly over the other variable. All jets vanish at the two walls. To see this, put $r=1-t_i^2$. Each differentiated term on the interior is bounded by a constant times

$$
             r^{-N}(1+|p_i|)^N
                        |\partial^\alpha b_i(\xi_i,p_i)|
 \tag{TCa6}
$$

for some $N,\alpha$, using $\pi_i=r^{-3/2}p_i$ whenever it occurs. Near either wall $|\xi_i|$ is comparable to $r^{-1/2}$ with site-dependent constants. Schwartz decay beats (TCa6) by every power of $r$. Away from the walls the derivative bounds follow directly from the same expression. Complements of the extended factors retain their constant parts. In particular a complement need not vanish at a wall. Its derivative in that site's momentum still vanishes there.

Choose a smooth function $\Theta(\|\eta\|_3^2)$ equal to one on a ball of radius larger than $B$, vanishing outside a slightly larger ball strictly inside the chart. Use this **one common factor** on the whole sum after the preceding extensions, and extend by zero off the chart. It and its derivatives are bounded in the angular Hilbert chart, since derivatives of the nonconstant part only occur on bounded radii. This factor equals one with all positive-order derivatives zero throughout a neighborhood of the entire Gaussian box. Thus it changes no canonical value or derivative at finite real $\xi_i$. In the original $\xi$ coordinates it is simply absent.

In the regular chart the norms meant below use the independent Darboux variables $(\eta,\pi)$. No invariance of derivative bounds under an arbitrary nonlinear change of cotangent trivialization is assumed.

## 3. Spaces, estimates and choice of tag lengths

Use the following Hilbert spaces for the estimates.

* In the original canonical coordinates use the direct sum of the two real $\ell^2$ lists of positions and momenta. In the regular chart use $H^3\oplus H^{-3}$ for $(\eta,\pi)$ with the dual weights $h_i,h_i^{-1}$, and ordinary $L^2$ for the other field data and their canonical momenta. Use the real orthonormal angular and cosine coefficients for those $L^2$ fields. Call the latter space $X$. The canonical Hamiltonian map from a differential to a vector is bounded in both settings by duality.
* Separately use the standardized sequence space

$$
                \|\phi\|_{\mathcal R}^2
                      =\sum_i \ell_i^{-2}(x_i^2+y_i^2),
                       \qquad \sum_i\ell_i^{-2}<\infty ,
   \tag{TCa7}
$$

  with $\ell_i\ge1$ growing at most polynomially on the tag pool in its pool order. For example number the pool and its complement separately and add one to each index. This space contains almost every independent Gaussian phase sample in the centered product Wigner law, since the expectation of the displayed sum is finite for every choice of widths. It is used for the ordinary coordinate equations $(\dot x_i,\dot y_i)=\hbar^{-1}(\partial_{y_i}V,-\partial_{x_i}V)$. No symplectic pairing on all pairs of arbitrary rough sequences is needed.

Each coordinate functional on these spaces is bounded, with norms allowed to depend on the label. Because each head is finite, §2 implies a finite bound for every derivative of $e_j$ in each space, independent of the phase point. On $X$ use the extended head before multiplying by $\Theta$. These bounds also hold after any projection onto a subset of sites, retaining both members of each pair, by contractivity of the coordinate projections. In $\mathcal R$ the conversion from a derivative in the dual to the coordinate vector field is bounded by $\hbar^{-1}$ since $\ell_i\ge1$.

We will also control the vector fields produced by the sum before the common factor $\Theta$ in every $C^l$ norm of the **output** fields on $X$. In the smooth angular chart use smooth dual densities for the momenta. The head uses finitely many smooth modes and their duals, so the loss for it in any one of these norms is finite. For the tags the corresponding norms of the individual angular harmonics grow at most polynomially in the pool index for each fixed $l$, by the Laplacian eigenvalue bounds and Sobolev embedding on the sphere. Their radial functions are constant. We only need smoothness of the *input* fields to conclude smoothness of the evolved data. The estimates on the right-hand sides use $L^2$ for the radial inputs. In particular they do not assume that every smooth radial profile has rapidly decreasing cosine coefficients at an endpoint.

For (TCa3), putting $c=\sqrt{18/e^3}$, a term of derivative order $k$ on the tag product differentiates at most $k$ factors. All other factors give $c$ each, and the derivatives of an individual factor are bounded in the standardized coordinates. There are at most $(2d_j)^k$ ordered choices of differentiated coordinates, with repetitions allowed. The operator norms of converting these coordinate derivatives to the indicated Hilbert differentials and to the output modes cost at most polynomial factors in $L_j+d_j+1$ for the fixed radial-width pool. In $\mathcal R$ this uses (TCa7). Consequently the $k$-th differential of a summand and the $k$-th differential of its Hamiltonian vector field, including the stated smooth output norms, are bounded by

$$
                 C_{j,k,l}(1+d_j)^{m_{k,l}} c^{d_j}
 \tag{TCa8}
$$

for finite constants independent of $d_j$ once the head and prior exclusions are fixed. All estimates are global on the indicated spaces. The vector estimate uses one extra scalar derivative. In the original and regular chart norms, each conversion uses just one of the bounded coordinate functionals or smooth output vectors just described, so no factor grows exponentially in $d_j$ from this conversion.

For (TCa4) the phase is a finite quadratic form. In the unweighted variables its first derivative has norm at most $C\|\phi\|$, its second derivative has norm at most $C$, and higher derivatives vanish. In $\mathcal R$ there is at most the additional polynomial factor from $\max_{i\in I_j}\ell_i^2$. Thus (TCa8) holds with $c$ from (TCa4) and an additional factor $(1+\|\phi\|)^{k+1}$ for the $k$-th differential of the vector field, or $(1+\|\phi\|)^k$ for the scalar. The norm here is the input norm of the respective space. In particular the vector field has at most linear growth, and the scalar itself remains bounded. A bound on all first derivatives independent of the phase point would generally be false for this tag.

At step $j$ impose (TCa8) with right side at most $2^{-j}$ simultaneously for all the spaces and $0\le k,l\le j$, before the possible phase-dependent factor for (TCa4). A sufficiently large $d_j\ge j$ achieves all these finitely many inequalities. Any additional finite lower bound on $d_j$ is allowed. In particular one can replace $j$ in the derivative limits by $j+M$ and $2^{-j}$ by $\gamma 2^{-j}$ for any prescribed integer $M\ge0$ and $\gamma>0$. For the main tag this gives arbitrarily small prescribed low derivatives, also after accounting for the fixed cutoff constants. This construction works even when the constants from the head grow faster than any given function of $j$. The head list and widths may be fixed beforehand. Any highly excited site of an old tag used later in a head is just a fixed finite site when that later step is reached.

For each derivative order there are only finitely many unconstrained early terms and an absolutely summable majorant on the tail. Hence the sums of all derivatives converge uniformly for (TCa3) and uniformly on bounded sets for (TCa4). Differentiation follows, for example, by the integral formula for increments applied to the partial sums, successively in each order. This proves smoothness with globally bounded derivatives for (TCa3) and the asserted bounds for (TCa4). Multiplication by $\Theta$ on $X$ preserves the scalar bounds. The same proof gives bounded derivatives in time and the phase variables after multiplication by a fixed smooth compact time profile for (TCa3).

## 4. If even the tag widths are arbitrary

The fixed level $3$ construction of §3 uses the equal-width pool available in v4. For a version in which even the radial zero widths can be arbitrary positive numbers, one can still obtain all the bounds, using a higher odd level $m_j$ in place of $3$ in each tag. First choose $d_j>2(j+1)$ and its finite set of labels. Then choose $m_j$ large. For (TCa3) with $m$ in place of $3$,

$$
         c_m=\|a_m\|_\infty
                =\frac{2e^{-m/2}m^{m/2}}{\sqrt{m!}}
                \le C m^{-1/4},\qquad
         \|\partial^\alpha a_m\|_\infty
                \le C_k(1+m)^{k/2}c_m,\quad |\alpha|=k.
 \tag{TCa9}
$$

The first identity maximizes at radius $\sqrt{m/2}$, followed by Stirling's bound. For the second, if $l$ derivatives hit the monomial, the terms have a factor at most $C_k(1+m)^l$ and a radius power $m-l+r$, $0\le r\le k-l$, times the original Gaussian and normalization. The ratio of the maxima of radius powers $m-l+r$ and $m$ times this Gaussian is at most $C_k(1+m)^{(r-l)/2}$ for $m\ge k+1$, by the same maximization. This proves (TCa9), enlarging constants for finitely many smaller $m$.

The product through derivative order $j+1$ therefore costs at most a constant, now depending on the chosen tag labels and widths, times

$$
                        (1+m_j)^{(j+1)/2}c_{m_j}^{d_j}.
$$

It tends to zero by the choice of $d_j$. This recovers the $2^{-j}$ estimates. For higher prescribed derivative orders increase the lower bound on $d_j$ accordingly. The first tag is still an exchange of the vacuum and one orthogonal product level. For (TCa3b) the same bound with $2c_{m_j}$ in place of $c_{m_j}$ works as well. Take the same large odd level throughout each block and in its later support selectors. The choice is optional under v4's widths. Without any width control on the pool one cannot assume uniform derivative estimates in raw coordinates just from the fixed-level single-site supremum. The dilation case already uses width-independent raw products.

## 5. Complete flow and preservation of the angular box

On each Hilbert space the Hamiltonian vector field is smooth, bounded on bounded sets with bounded first derivative there, and satisfies a global estimate $C(1+\|\phi\|)$. In the regular chart this includes the term from the derivative of $\Theta$, since the scalar sum is bounded and $d\Theta$ is bounded there. The ordinary local Lipschitz existence theorem and Grönwall's inequality extend the solution to every finite positive and negative time. More explicitly, an orbit on a finite interval has bounded norm, hence bounded speed, and a finite-time endpoint would have a limit at which the equation can be continued. For the regular chart there is a collar strictly inside the chart with zero field, so it joins the exterior zero field without an exit problem. Smooth compact time profiles preserve the same conclusion.

On $X$, smooth inputs give smooth outputs. Before the $\Theta$ factor, the vector field takes values in smooth fields with continuous dependence in each $C^l$ norm by (TCa8). The additional derivative of the cutoff affects only the $\pi$ equation and is a bounded scalar on bounded sets times the $H^3$ norm gradient of $\eta$, with coefficients $h_i^2\eta_i$. The $\eta$ equation already has smooth output, so $\eta(t)$ is the initial displacement plus an integral of smooth fields controlled in every smooth norm on compact times. Consequently the extra term is smooth on smooth inputs, since the $H^3$ Riesz map into the dual preserves smooth densities there. This proves preservation of smoothness for the momentum as well. Smooth dependence in the smooth topology follows by the same integral formulas, the smooth dependence of the Hilbert-space flow, and the derivative estimates in every output norm. The radiative finite modes and angular constant-radial tags preserve the reflected one-cone data of (A.45). The $h$ modes preserve zero mean and (A.48a) keeps the density positive with fixed total integral.

For each angular site the $\eta_i$ velocity is zero whenever $\eta_i=\pm B_i$. This follows from (TCa6), since the only dependence on $\pi_i$ is through extended factors, and the cutoff is independent of the momenta. Each such hyperplane is invariant by uniqueness, in both time directions. Thus $\mathcal B$ and its coordinatewise strict interior are invariant, including for countably many sites. A smooth point in that interior has $t_i\to0$ rapidly if the harmonics have the usual polynomial normalizations and $B_i^{-1}$ grows at most polynomially as in (A.48b). The change (TCa5) and its inverse then preserve smooth coefficient sequences on the angular tail. On compact time intervals of a smooth orbit the tail is uniformly small and the remaining finite coordinates stay off their walls by continuity. This verifies compatibility with the original angular canonical flow on smooth inputs.

The same single-site factors and tag formula define an absolutely convergent bounded scalar sum even on an arbitrary sequence of finite real canonical values. The tag phase in (TCa4) only uses finitely many coordinates per summand. One may apply the scalar tail bound to such a sequence by first evaluating each term on its finite coordinate support. Smoothness on the indicated Hilbert spaces, completeness of the coordinate equations on $\mathcal R$, and scalar evaluation on all sequences are distinct statements. No regular cotangent field for a general rough Gaussian sample is required.

### Arbitrarily sparse reserved tag pools

In the common-width setting of v4 one may reserve **any** infinite subset of the radial constant pool for the tags, for example to keep them disjoint from every event label. Even if its actual angular degrees grow faster than polynomially in the enumeration, the same scalar bounds and complete smooth flow hold for (TCa3) and (TCa4). Use the order within the reserved subset for (TCa7). In (TCa8) keep the estimates into the basic Hilbert spaces and the smooth output estimates for all terms obtained by differentiating the heads. These require no bound on the true degree of a tag site. Replace only the estimates of smooth output norms for terms obtained by differentiating a tag, as follows.

Let $Z_l$ be the $H^l$ norm of the two radiative lists of the chosen radial constant channel on the sphere. At a site $i\in I_j$, the first derivative of $a_3$ is zero at zero and its second derivatives are bounded, so its first derivative is bounded by $C(|q_i|+|p_i|)$ in the fixed-width pool. All other tag sites contribute at most $c$. Thus the $Z_l$ norm of the part of the Hamiltonian vector field arising from differentiation of the tag is at most $C\|e_j\|_\infty c^{d_j-1}Z_l$, by the diagonal Sobolev weights. The dilation tag has the same estimate directly from the derivative of $q_i p_i$. This suffices for linear growth in $Z_l$. For higher derivatives of this vector field, either the selected output site's factor has received no further derivative, giving the same estimate with additional variations bounded in the basic norm, or a derivative at that site contributes the corresponding coordinate of a variation. In the latter case use that variation's $Z_l$ norm on summing over output sites and the basic norms for the other variations. For dilations apply this argument to the explicit linear factor outside the exponential. Derivatives of the common phase cost only powers of the basic norm. The number of choices for the differentiated tag factors is polynomial in $d_j$ at each fixed order, absorbed as in (TCa8).

Equipping $X$ also with $Z_l$ consequently gives smooth local vector fields there with linear growth, and solutions remain in every such space in which they start. They agree by uniqueness. Sobolev embedding on the sphere gives smooth angular preservation, while the tagged output is radially constant. This replaces the smoothing estimate on the selected channel by propagation of its initial smoothness, with no loss of completeness.

## 6. Ordinary finite restrictions

For a finite set $S$ of pairs set all omitted canonical positions and momenta to their centered zeros. Each absent site of a partially retained head contributes its ordinary scalar symbol value at zero. An absent tag site in (TCa3) or (TCa3b) kills that entire term. Since $d_j\ge j$, **only finitely many terms remain** for either main choice, even if the same head site is used infinitely often. For the alternative (TCa4) the absent tag site keeps the scalar amplitude $c$ and contributes zero to the phase. In that case the restricted sum still converges by the estimates above, and is finite whenever the restricted heads vanish eventually. For example this holds for the disjoint-block formula with $c_j(0)=0$. All restrictions use the same formula (TCa2). On the angular box they agree with the regular extension since $\Theta=1$ and omitting $\xi_i,p_i$ corresponds to setting $\eta_i,\pi_i$ to zero.

The derivative bounds of §3 hold for the projected sums uniformly over finite $S$. Each fixed term agrees with its full version once all its sites are present. Therefore for any exhausting net of finite subsets, or a sequence eventually containing each finite subset, convergence in the canonical spaces holds with every fixed derivative globally for (TCa3) and on bounded sets for (TCa4). The same applies to extensions using the common factor $\Theta(\|\eta\|_3^2)$ on $X$, keeping its **full argument** while projecting the heads and tags. Only the extension outside the angular box needs this convention. In particular there is no requirement that the cutoff include an entire block before any part of the next block, or that radial and angular cutoffs increase at comparable speeds.

These arguments concern the classical restrictions, smoothness and existence of Hamiltonian flows. They establish no continuity in operator norm of infinite-dimensional Weyl quantization under those classical limits. That issue requires a separate operator calculation.
