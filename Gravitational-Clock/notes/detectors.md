# What a finite clock window costs in Weyl symbols

The source is V. Chandrasekaran, *An algebraic quantization of gravity from the null cone*, [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), 9 December 2026. The incoming space here is the fixed-area Fock space $K_A$ of (4.9)–(4.12), with $A,G_N,\hbar>0$ fixed. No corner-phase symmetry, angular locality, area eigenbasis for the full theory or Gaussian approximation to the clock dynamics is assumed.

**Result.** Suppose the actual incoming clock projection is obtained as a weak limit of finite-mode Weyl operators whose symbols are uniformly integrable under the vacuum Gaussian laws. Then its rank is zero or infinite. For the positive resolvent filter alone, every window strictly above the bottom of a nonempty clock has infinite rank under this hypothesis. A nonzero finite-rank outcome instead requires concentration of the symbols on very rare sets. For a finite-mode approximation with subexponential trace norm and nonzero weak limit, the required growth of the Gaussian $L^2$ norm is at least $(2/\sqrt3)^{N-o(N)}$ in $N$ oscillator pairs. The exponential rate is sharp.

**Scope.** The missing physical input is a bound on the *quantum* symbols in a limit realizing the actual operator. Positivity or contraction of an operator does not give that bound. In (C.10)–(C.16) ordinary functions of the classical clock and symbols of functions of the quantized clock differ through star products and operator limits. Section 5 exhibits a separate compact test of normalized closure, with an explicit admissibility condition.

## 1. Common notation and one-mode formulas

Choose the dimensionless variables $x=(q-q^0)/(\sqrt2\Delta q)$ and $\xi=\sqrt2\Delta q(p-p^0)/\hbar$ of one oscillator. They obey $[x,\xi]=i$ as operators. Put $s=x^2+\xi^2$, using $s$ only as a one-mode phase-space variable in this note. The centered vacuum Wigner measure is $d\mu=\pi^{-1}e^{-s}\,dx\,d\xi$ by (C.16a), so $s$ has density $e^{-s}$ on the positive half-line. Denote by $\mu_N$ the product on the first $N$ pairs. Write $u_n$ for the number basis of one mode, $\hat n$ for the number operator, $\Omega$ for the total vacuum and $\Pi_0$ for one-mode vacuum projection.

For real $|z|<1$, ordinary Weyl quantization gives

$$
 g_z(s)=\frac{2}{1+z}\exp\!\left[-\frac{1-z}{1+z}s\right],
 \qquad \operatorname{Op}^{W}(g_z)=z^{\hat n}.
 \tag{1}
$$

For verification the Weyl kernel is

$$
 \frac{1}{\sqrt{\pi(1-z^2)}}\exp\!\left[
 -\frac{1-z}{4(1+z)}(x+y)^2-\frac{1+z}{4(1-z)}(x-y)^2\right].
$$

Integrating it against $\pi^{-1/4}\exp(-y^2/2+\sqrt2 t y-t^2/2)$ yields the same generating function in $x$ with $t$ replaced by $zt$. Comparing Hermite coefficients proves (1). The Wigner function of this operator divided by the vacuum density is $g_z/g_0$. In particular for $0<r<1$ the signed trace-class test $(-r)^{\hat n}$ has bounded Wigner ratio

$$
 Y_r(s)=\frac{1}{1-r}\exp\!\left[-\frac{2r}{1-r}s\right],
 \qquad \mathbb E_\mu Y_r=\frac1{1+r}.
 \tag{2}
$$

Differentiating $g_z/g_0$ at $z=0$ gives the Wigner ratio $2s-1$ of $|u_1\rangle\langle u_1|$, of mean one and variance four. More generally the Wigner ratio of any finite superposition of finite occupations on a finite head of modes is a polynomial times its normalization, by (C.20a) and the Hermite functions. It belongs to every finite Gaussian $L^p$.

Hereafter $F_N$ acts on the first $N$ pairs and is extended by identity on the unused modes for weak convergence. Its Weyl symbol is $f_N$. Assume $\sup_N\|F_N\|<\infty$ and convergence of matrix elements on finite occupation tests to a bounded $F$. These hypotheses give weak operator convergence by density. Symbols are understood with the standard Weyl trace pairing against Schwartz kernels. Whenever a function symbol is used, the indicated absolutely convergent integrals must implement that pairing. For a tempered Weyl symbol represented by a locally integrable function with the indicated Gaussian integrability this follows by multiplying Schwartz test functions by smooth large compact cutoffs and passing to the limit. No pointwise positivity of $f_N$ is required.

## 2. An obstruction from one unused oscillator at a time

Fix a normalized finite superposition $\psi$ on a finite head, tensor vacuum elsewhere. Let $\psi_{j,n}$ replace the vacuum on an unused site $j$ by $u_n$.

**Theorem 1.** If the functions $f_N$ are uniformly integrable under $\mu_N$, then for each fixed $n$,

$$
 \lim_{j\to\infty}\langle\psi_{j,n},F\psi_{j,n}\rangle
                          =\langle\psi,F\psi\rangle. \tag{3}
$$

Uniform integrability means $\sup_N\int_{|f_N|>R}|f_N|\,d\mu_N\to0$ as $R\to\infty$. It suffices to have $\sup_N\|f_N\|_p<\infty$ for any $p>1$. A uniform $L^1$ bound alone can fail.

**Direct proof for the first excitation and $L^2$.** Write $P_\psi$ for the Wigner ratio of the head density. For $j$ beyond the head and $j\le N$ the difference of the finite-mode diagonals equals

$$
       2\int f_N P_\psi\cdot(s_j-1)\,d\mu_N.
$$

For different $j$ the products $P_\psi\cdot(s_j-1)$ are orthogonal, each with norm $\|P_\psi\|_2$. Bessel's inequality bounds the sum of squared differences over any finite list of sites by $4\|P_\psi\|_2^2\sup_N\|f_N\|_2^2$ after taking the weak limit. This proves (3) for $n=1$.

**Proof for uniform integrability.** First replace the density of $\psi$ on the head by a trace-class test $T$ with bounded Wigner ratio $q$. For an unused site $j$, insert $(-r)^{\hat n}$ there, with vacuum projections on every other unused site. Subtract $1/(1+r)$ times the expectation with the original vacuum tail. At finite $N\ge j$ the result is

$$
           \int f_N\,q\,[Y_r(s_j)-1/(1+r)]\,d\mu_N .
$$

For the part of $f_N$ bounded in absolute value by $R$, Bessel bounds the sum of squared results over any finite set of unused sites by $R^2\|q\|_2^2\operatorname{Var}(Y_r)$. For the remaining part each absolute result is at most $\|q\|_\infty\|Y_r-1/(1+r)\|_\infty\sup_N\int_{|f_N|>R}|f_N|\,d\mu_N$. The full expressions converge at each fixed $j$ since the inserted tests have finite trace norm and $F_N$ are uniformly bounded. These limits tend to zero as $j\to\infty$. Indeed if their moduli exceeded a positive threshold on infinitely many sites, choose $R$ so the remainder is below a quarter of that threshold and take an arbitrarily long finite list of those sites. At sufficiently large $N$ the bounded parts would violate the squared-sum bound.

To recover the desired head density, multiply its Wigner function by $\exp(-d\sum_{\rm head}s_i)$ for $d>0$. This gives bounded ratios since $P_\psi$ is polynomial. The kernels tend in Schwartz topology to the original kernel as $d\downarrow0$, hence in trace norm. For the latter implication apply a sufficiently large power of one plus the head number operator on the left. The resulting kernel differences tend to zero in Hilbert–Schmidt norm and the inverse power is Hilbert–Schmidt by summing over the finite-dimensional oscillator labels. The trace errors in testing $F$ are uniform in $j$, because $\|(-r)^{\hat n}\|_1=1/(1-r)$. Thus

$$
 \sum_{n\ge0}(-r)^n \langle\psi_{j,n},F\psi_{j,n}\rangle
           \longrightarrow \frac{\langle\psi,F\psi\rangle}{1+r}
          \qquad(0<r<1).
$$

Every subsequence has a further subsequence on which each bounded coefficient converges. Absolute domination by a geometric series passes that limit to the generating function. Uniqueness of power series gives the claimed value for every coefficient and proves (3). $\square$

### Consequences for the clock

If $F=F^*$ then $\|F\|_{\rm e}=\|F\|$, where the essential norm is the distance to compact operators. For $n=1$ the vectors in (3) are orthonormal in $j$, hence every compact perturbation has vanishing diagonals there. Apply (3) and take the supremum of the absolute value of the head expectation over the dense finite tests. If $F$ is a nonzero projection, this rules out finite rank. If $F=F_L=L(L+T)^{-1}P_M$ is the positive filter of (C.14) on the closure $M$ of the clock form domain, $M\ne0$, then $\|F_L\|=L/(L+\inf\sigma(T))$. For $\ell>\inf\sigma(T)$, a finite-rank window $P_\ell$ would give

$$
 \|F_L\|_{\rm e}\le \|F_L(I-P_\ell)\|\le L/(L+\ell)<\|F_L\|.
$$

Thus that incoming window has infinite rank and so does the full cut by (5.6). In particular survival below a specified threshold, with room to spare, suffices. At the exact bottom, testing only the resolvent filter leaves open a finite-multiplicity eigenvalue at the edge of the essential spectrum.

The bounds must apply to an approximation of the desired limiting operator. Separate estimates at each fixed focusing cap need not be uniform as the cap is raised. Nor does a bound $0\le L/(L+u_{\rm classical})\le1$ bound the symbol of the corresponding quantum filter.

## 3. How much must concentrate on rare phase-space sets?

**Theorem 2.** Suppose $F$ is compact and $a=|\langle\Omega,F\Omega\rangle|>0$. For every cutoff $R>0$ one has

$$
        \liminf_{N\to\infty}\int_{|f_N|>R}|f_N|\,d\mu_N\ \ge\ a .
        \tag{4}
$$

This statement assumes the indicated Gaussian integrals exist but no uniform integrability. It applies, for example, if all finite clock windows have finite rank so that $F_L$ is compact and the vacuum has nonzero overlap with the finite-cost sector. Compactness follows by approximating $F_L$ by $F_LP_\ell$ in norm.

**Proof.** On $m$ selected modes use a smooth test $0\le q_m\le1$ equal to one when their mean $m^{-1}\sum s_i$ is at most $5/8$, vanishing at and above $3/4$. Write $T_m$ for the trace-class operator with Weyl symbol $q_m\prod_i g_0(s_i)$, so its Wigner ratio is $q_m$. Its vacuum matrix element is

$$
 d_m=\int q_m\prod_i 2e^{-s_i}\,d\mu_m .
$$

Under $\mu_m$ each $s_i$ is independent with mean one. Under the second product probability measure each has mean $1/2$. Hence $\int q_m\,d\mu_m\to0$ and $d_m\to1$ by the law of large numbers.

For fixed $m$, place the block after the first $j$ sites and use vacuum on all other sites. The resulting trace-class test converges weakly as $j\to\infty$ to $d_m|\Omega\rangle\langle\Omega|$. This is immediate on finite-label vectors and the trace norms are constant for fixed $m$. Against compact $F$ the trace pairing therefore converges too, by finite-rank approximation. For each fixed block location, test first against $F_N$ and let $N\to\infty$. Its absolute pairing is at most

$$
             R\int q_m\,d\mu_m
             +\int_{|f_N|>R}|f_N|\,d\mu_N .
$$

Take the lower limit in $N$, then $j\to\infty$, then $m\to\infty$ to get (4). No estimate uniform in the trace norm of $T_m$ as $m$ grows is used. $\square$

**Any nonzero compact limit.** Keep a test $T$ on a fixed head of $h$ modes while sending the $m$-block to infinity. Take $T$ to have smooth compactly supported Wigner ratio $q$ with $|q|\le1$. The same argument gives (4) with $a$ replaced by $|\operatorname{Tr}(F(T\otimes\Pi_{\rm tail}))|$, where $\Pi_{\rm tail}$ projects all sites beyond the head onto their vacuum. Indeed the weak limit of the new block tests is $d_m(T\otimes\Pi_{\rm tail})$ and $|q|\le1$ preserves the bound on the pairing. This quantity is positive for some $h,T$ whenever $F\ne0$, by approximating a head density with nonzero diagonal expectation by smooth cutoffs of its polynomial Wigner ratio and rescaling the cutoff ratio by a finite constant. The approximation in trace norm before rescaling follows as in Theorem 1.

For a compact $F$ whose vacuum-tail compressions on $h$ modes have Gaussian integrable symbols $c_h$, the supremum of these lower bounds at each $h$ is $\|c_h\|_1$ by duality with smooth compact tests. In particular if $f_N=c_N$ and $D=\sup_h\|c_h\|_1<\infty$, the integral in (4) tends to $D$ for every fixed $R$. Thus the integral over $|f_N|\le R$ tends to zero and $f_N\to0$ in Gaussian probability, since $\mu_N(|f_N|>R)\le D/R$. Here the convergence in probability is with respect to the common Gaussian product after extending the symbols as cylinder functions.

An ordinary function $f$ integrable on the infinite Gaussian product cannot have consistent finite symbols $f_N=\mathbb E(f\mid\text{first }N)$ for such a compact operator. Conditional expectations of one integrable function are uniformly integrable, by truncating that function. Even a unit $L^1$ norm can hide concentration. The first-$N$ vacuum projector has symbol $2^N\exp(-\sum s_i)$ with Gaussian integral one. Those projectors tensored with identity on the tail decrease strongly to the rank-one vacuum projection, as in (C.21).

## 4. Sharp exponential cost for finite-mode traces

Here all trace norms are on the first $N$ modes **before** tensoring identity on the remaining ones. Let $F_N$ be trace class there, $D_N=\|F_N\|_1$ and $a_N=|\langle\Omega,F_N\Omega\rangle|>0$. No positivity or convergence is needed for the finite estimate. Write $\|f_N\|_p$ for the Gaussian norm.

**Theorem 3.** Suppose $\log D_N=o(N)$ and $\log a_N=o(N)$. Then

$$
 \boxed{\displaystyle
 \liminf_{N\to\infty}\|f_N\|_p^{1/N}
       \ \ge\ \frac{2}{(p+1)^{1/p}},\qquad 1<p<\infty .} \tag{5}
$$

The corresponding bound at $p=\infty$ is 2. Each base is attained by the vacuum projectors above. In particular a sequence of positive contractions with fixed rank bound and vacuum overlap bounded below has Gaussian $L^2$ cost with exponential base at least $2/\sqrt3$.

**Proof.** Write $\hat N=\sum_{i=1}^N\hat n_i$. The analytic function $p_N(z)=\operatorname{Tr}(F_N(-z)^{\hat N})$ on the unit disk is continuous on its closure, since the sum of absolute diagonal entries is bounded by $D_N$. In particular $|p_N(0)|=a_N$. By (2), for $q=p/(p-1)$,

$$
 |p_N(r)|\le \|f_N\|_p\|Y_r\|_q^N,\qquad
 \|Y_r\|_q^{-1}
  =(1-r)^{1/p}\left(1+\frac{p+1}{p-1}r\right)^{(p-1)/p}.
 \tag{6}
$$

This inverse norm is maximal at $r_*=(p-1)/(p+1)$, where it equals $2/(p+1)^{1/p}$. The trace at that single point might cancel. We control cancellation by a finite set of nearby probes.

Fix $0<u<v<1$ and $k\ge2$. Take $k$ equally spaced nodes $r_i$ in $[u,v]$ including endpoints. Put

$$
 B(z)=\prod_{i=1}^k\frac{z-r_i}{1-r_i z},\qquad C=\frac{2ev}{v-u}.
$$

Integrate $p_N(z)/(zB(z))$ around the unit circle, equivalently along circles with radii tending up to one. The residues at zero and the nodes, together with $|B(z)|=1$ on the circle, give

$$
 a_N\le v^k D_N+C^{k-1}\max_i|p_N(r_i)|.
 \tag{7}
$$

Indeed $|B(0)|\le v^k$ and the coefficient of $|p_N(r_i)|$ is bounded by

$$
 \frac{|B(0)|}{r_i|B'(r_i)|}
   =(1-r_i^2)\prod_{j\ne i}\frac{r_j|1-r_i r_j|}{|r_i-r_j|}
   \le\frac{[v(k-1)/(v-u)]^{k-1}}{(i-1)!(k-i)!}.
$$

Sum and use $(k-1)!\ge((k-1)/e)^{k-1}$. This proves (7).

Choose $k=\max(2,\lceil\log(2D_N/a_N)/|\log v|\rceil)$. Combining (6) and (7) gives the finite estimate

$$
 \|f_N\|_p\ \ge\
 \frac{a_N}{2C^{k-1}}\left(\min_{r\in[u,v]}\|Y_r\|_q^{-1}\right)^N .
 \tag{8}
$$

By hypothesis $k=o(N)$ at fixed interval. Take $N$th roots, then shrink the interval about $r_*$. The $p=\infty$ case follows by taking $p$ arbitrarily large, since the Gaussian law has mass one. For the vacuum example $\int |f_N|^p d\mu_N=(2^p/(p+1))^N$ directly. $\square$

**Nonzero weak limits and the rate.** The vacuum overlap condition can be dropped when $F_N$ converges weakly to a nonzero $F$. By polarization and density there is a normalized finite superposition $\psi$ on the first $h$ modes, vacuum elsewhere, with $|\langle\psi,F\psi\rangle|>0$. Replace the probe in $p_N(z)$ by $|\psi_{\rm head}\rangle\langle\psi_{\rm head}|\otimes(-z)^{\hat N_{>h}}$, with $\hat N_{>h}$ counting the last $N-h$ modes. The bound on the circle is still $D_N$, the absolute value at zero now tends to $|\langle\psi,F\psi\rangle|$, and the factor $\|Y_r\|_q^N$ in (6) becomes $\|P_\psi\|_q\|Y_r\|_q^{N-h}$. The fixed head constant is finite, so the rate (5) holds unchanged if $\log D_N=o(N)$.

In particular take any nonzero trace-class $F$ on $K_A$ and its canonical finite-mode compressions obtained by taking the vacuum matrix element in the unused modes. They have $D_N\le\|F\|_1$ and converge weakly after extension by identity, as is immediate on finite occupation vectors. Thus (5) holds for their symbols, including every nonzero finite-rank projection. For arbitrary regulators converging weakly to a finite-rank operator, the finite-mode trace bounds do not follow from convergence. For example projecting only the first $\lfloor\sqrt N\rfloor$ modes onto vacuum gives a strong limit of rank one but exponential base one in $N$ and infinite trace on the first $N$ modes for $N>1$. Theorem 2 still applies when its premises hold.

## 5. A compact incoming source as a test of normalized closure

Consider a compact test for the normalized closure of a cut with infinitely many states. It has uniformly bounded operator norm, a smooth classical expression on the specified phase space and compact quantum action on $K_A$. Its finite-cylinder symbols evade the uniform-integrability condition in Theorem 1.

Use the centered dimensionless coordinates of §1. Assume for the classical discussion that the pair sequences decrease rapidly in the mode index, meaning $\sup_j j^k(|x_j|+|\xi_j|)<\infty$ for every $k$. This restriction is relevant since v4 leaves choices of widths and regularity for the corner data. Set $r_j=1-(j+1)^{-2}$ and $d_j=1-r_j^2$. Using the one-mode symbols (1), put

$$
 \begin{aligned}
 f_j^{\rm site}
  &=\alpha_j g_0+\beta_j g_{r_j}+\gamma_j g_{-r_j},\\
 \alpha_j&=1-d_j/(4r_j^2),\\
 \beta_j&=(d_j/8)(3/r_j+1/r_j^2),\\
 \gamma_j&=(d_j/8)(-3/r_j+1/r_j^2).
 \end{aligned}
 \tag{9}
$$

Then $f_j^{\rm site}(0)=1$. Its one-mode Weyl operator $B_j$ has eigenvalues

$$
 b_{j,0}=1,\qquad b_{j,2l-1}=\tfrac34 d_j r_j^{2l-2},\qquad
 b_{j,2l}=\tfrac14 d_j r_j^{2l-2}\quad(l\ge1).
 \tag{10}
$$

Both equalities follow by substitution. All eigenvalues are positive, and the largest excited eigenvalue tends to zero as $j$ grows.

**Classical function.** The product $f=\prod_{j\ge1}f_j^{\rm site}(s_j)$ is smooth on these rapidly decreasing sequences. Indeed the three Gaussian coefficients including the prefactors of (1) stay bounded. The derivative of order $l$ with respect to $s$ has modulus bounded by $C_l(j+1)^{2l}$ for $s\ge0$. Hence $\sum_j|f_j^{\rm site}(s_j)-1|\le C\sum_j(j+1)^2 s_j$ converges uniformly on bounded sets of rapid sequences. Derivatives in any fixed number of rapid directions converge there by the same product estimate, since every differentiated factor brings at most polynomial growth multiplied by rapidly decreasing coordinates or directions. These bounds give continuous iterated directional derivatives. Each factor is positive, since $\beta_j>0$, $\gamma_j<0$, and the negative term decays fastest. In fact $f_j^{\rm site}(s)\ge e^{-s}$ by its value at zero. The radial dependence makes the classical flow a rotation in each plane with speed proportional to $\partial_{s_j} f$, constant along the orbit. The speeds and their fixed derivatives grow at most polynomially in $j$ on bounded sets, giving a complete flow on this rapid-sequence space. The source need not be globally bounded in classical phase space.

**Quantum action by finite cylinders.** Each finite product is Schwartz in its finitely many pairs. Its quantization $B^{(N)}$ is $\bigotimes_{j\le N} B_j$ with identity on the unused modes. On each finite occupation string its eigenvalue eventually equals $\prod_j b_{j,n_j}$. Thus $B^{(N)}$ converges strongly by contraction and density to an injective positive contraction $B$ with these eigenvalues. The positive series over strings gives

$$
 \operatorname{Tr}B^2
   =\prod_{j\ge1}\left(1+\frac58\,\frac{1-r_j^2}{1+r_j^2}\right)<\infty .
$$

The factor follows by squaring (10) and summing a geometric series. Consequently $B$ is Hilbert–Schmidt and

$$
                        E=\sin^2(\pi B/2)
                         =\tfrac12(I-\cos(\pi B))
$$

is positive, injective and trace class. Its expectation is strictly positive on every nonzero vector. Any orthogonal compression has that same property on its range. Compression occurs only after evaluating $E$, consistently with (C.22).

The products of (9) have Gaussian $L^1$ norm one, since each factor is positive and has vacuum expectation one. They converge to zero almost surely under the product Gaussian law. To see this, for each $s>0$, $f_j^{\rm site}(s)\to2e^{-s}$ by (9), with the negative Gaussian concentrating at zero. Using $e^{-s}\le f_j^{\rm site}(s)\le C$ gives $\mathbb E\log f_j^{\rm site}\to\log2-1<0$ and bounded second moments for the logarithms. The strong law for independent centered variables with $\sum_j\operatorname{Var}(\log f_j^{\rm site})/j^2<\infty$ now gives the result. This is consistent with (4) since $B$ is compact with vacuum overlap one. Its first-$N$ mode trace is $2^N$, so Theorem 3 does not require the rate in (5) for this example.

**Closing test and its limits.** A real smooth time pulse of integral $\pi\hbar$ multiplying each finite product gives $\exp(i\pi B^{(N)})$ by (C.19). Its strong limit is $\exp(i\pi B)$. If this single infinite-mode source is admissible with the displayed limiting quantization, its generator satisfies the boundedness and time integrability hypotheses in (C.7). Then $E$ is a linear combination of that unitary, its adjoint and the identity. The strong-limit prescription and admissibility are additional inputs. The convergence is not in norm, since $B^{(N)}$ has eigenvalue one on vectors with one arbitrarily high-index excitation outside the first $N$ modes, whereas $B$ tends to zero on these vectors. The argument neither assumes nor establishes that all smooth classical sources are represented. Admission of an individual source requires a construction in the source algebra.

For a normalized finite cut on the accepted incoming sector use the right marginal $\rho_Q=QWQ/\operatorname{Tr}(QW)$ with $mI\le W\le MI$ from (5.39). The expectation obeys

$$
      0\le\operatorname{Tr}(\rho_Q E)
           \le\frac{M\,\operatorname{Tr}E}{m\,\operatorname{rank}Q}.
 \tag{11}
$$

Thus a matching rule demanding a strictly positive limiting probability for this one detector under any specified sequence of growing ranks excludes infinite dimension. For instance faithfulness of the normalized uncut functional on an algebra containing the nonzero compressed detector supplies positivity. Normality on that sector also suffices since the detector is injective there. The argument applies on the **full** cut if the detector extended by zero outside $K_A$ is an allowed test and positivity is known there, for example from a normal uncut state assigning nonzero mass to $K_A\cap H_D$. Without that extension or another global trace-class realization, a fixed-area detector controls only its sector. An algebra generated in strong topology as in (C.21)–(C.23) alone does not require interchanging a source limit and a normalized cut limit.

The physical status of (5.48c) therefore remains open. The results specify which operator estimates, or which additional admissible source and closure rule, would settle particular branches of the question.

## 6. Reproducible checks

Use Python 3.10 or newer with assertions enabled. All algebraic comparisons use rational arithmetic. The displays round the Gaussian norms. The last check uses the distinct-node residue bound behind (7), which applies even before choosing equally spaced nodes.

From the project directory run

```sh
python3 checks/check_detectors.py
```

See the [calculation](../checks/check_detectors.py) and [recorded output](../results/detectors.txt).
