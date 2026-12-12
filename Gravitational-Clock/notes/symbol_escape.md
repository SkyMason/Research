# Positive symbol weight above every fixed exponential clock scale

Work under the finite-mode assumptions of [the half-weight theorem](symbol_mass.md), including positivity and contractivity of the operator and the genuine nonlinear classical reading $U$ of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4). A signed Weyl symbol $f$ need not have uniformly bounded total variation under the vacuum Wigner probability $\mu$. Write $f_+=\max(f,0)$ and $p_0=\int f\,d\mu$.

**Consequence for the clock.** Fix $p>0$ and $\kappa<\infty$. If $NM\to\infty$, $p_0\ge p$ and $\log(1+R)\le\kappa NM$, then

$$
                 \liminf\int_{\{U>R\}} f_+\,d\mu>0 .
                 \tag{SE1}
$$

The lower bound is uniform on the fixed corner band. It may depend on $p,\kappa$. The [two-polarization construction](symbol_dual.md), §2, rules out keeping the full factor $1/2$ from (SM2) at any fixed $\kappa>0$. Here we exclude convergence of the positive high-reading weight to zero at **any** such fixed scale. This tests proposed symbols representing measurements. It does not identify the symbols of the spectral clock filters.

## 1. One oscillator suffices

In a single normalized direction put $s=x^2+\xi^2$. Define $\mathcal E(A,p)$ as the infimum of

$$
                         \int_{s>A} f_+\,d\mu
$$

over arbitrary finite numbers of standardized oscillators, positive contractions with vacuum probability at least $0<p\le1$ and real Weyl symbols satisfying the pairings of (SM3). Here $A\ge0$ is a squared phase radius, separate from the physical area. The direction may be any one oscillator after a vacuum-preserving canonical rotation. We prove

$$
 \begin{aligned}
  &\mathcal E(A,p)>0,\\
  &\lim_{p\downarrow0}\frac{\log\mathcal E(A,p)}{\log p}=1
                          &&\text{for fixed }A,\\
  &\limsup_{A\to\infty}\frac{-\log\mathcal E(A,p)}{A}
                          \le 7.411
                          &&\text{for fixed }p>0.
 \end{aligned}
 \tag{SE2}
$$

The first two claims use only elementary polynomial tests. The constant in the third is an upper bound on the exponential cost. Optimality of that constant is open here. The one-mode operator $p|\Omega\rangle\langle\Omega|$ has symbol $2p e^{-s}$ and gives $\mathcal E(A,p)\le p e^{-2A}$.

To get (SE1), choose a single radial index $\lceil N/2\rceil\le n\le N$ and any angular evaluation direction $u_y$ as in (SM8a). In that standardized direction (SM8b) gives

$$
     U\le R\quad\Longrightarrow\quad
       s\le C\log(e NM(1+R))/(NM)\le C\kappa+o(1).
$$

Use $A=C\kappa+1$ and the first claim of (SE2). No averaging over $y$ or common choice of a canonical direction at all cutoffs is needed.

### Trace-class tests

For a radial multiplier $P(s)$ write $B_P$ for the operator with one-site Weyl symbol $2e^{-s}P(s)$, tensored with the vacuum projections on the spectators. Then

$$
       \int f P(s)\,d\mu=\operatorname{Tr}(\operatorname{Op}^W(f) B_P).
$$

For the polynomials and smooth cutoffs below this is the Schwartz pairing. The one-site operator is diagonal in occupation, by rotation covariance. For a polynomial its eigenvalues are

$$
   b_k=2(-1)^k\int_0^\infty e^{-2s}L_k(2s)P(s)\,ds
       =\frac{2}{k!}\int_0^\infty e^{-2s}s^k P^{(k)}(s)\,ds .
       \tag{SE3}
$$

The first formula uses the Hermite Wigner functions as in (SR4). The second is Rodrigues' formula followed by $k$ integrations by parts. The terms at zero vanish because the differentiated factor starts with $s^k$.

Suppose all $b_k\ge0$, $0\le H\le K$ with $H=0$ on $s\le A$, and $\|B_P-B_H\|_1\le p b_0/2$. Then

$$
           \mathcal E(A,p)\ge p b_0/(2K).
           \tag{SE4}
$$

Indeed the positive diagonal terms contribute at least $p b_0$, while the change costs at most the trace-norm error. Scaling by $K$ gives a nonnegative bounded test supported on the required region.

A useful one-site estimate, with a universal constant, is

$$
       \|B_P-B_H\|_1
             \le C\sum_{j=0}^2
                \|(1+s)\partial_s^j[e^{-s}(P-H)]\|_{L^2(ds)} .
             \tag{SE5}
$$

Factor out $(1+\hat n)^{-1}$ on the left, which is Hilbert–Schmidt. By Weyl Plancherel the remaining Hilbert–Schmidt norm is bounded by the displayed terms. In fact $\hat n$ has symbol $(s-1)/2$, the first-order rotation term vanishes on radial functions, and the second-order term uses $\Delta_{x,\xi}g(s)=4(g'+s g'')$. The spectator vacuum projections have trace norm one.

## 2. Polynomial tests for arbitrarily small vacuum probabilities

Take $P=s^n/n!$. Then $b_k=2^{-n}\binom nk$ for $0\le k\le n$, zero otherwise, by (SE3). Choose smooth cutoffs multiplying $P$, with values in $[0,1]$, which rise from zero to one on $[A,A+1]$ and drop from one to zero on $[B-1,B]$, where $B>A+2$. Denote the result by $H$. Use translates of fixed smooth steps.

For fixed $A$ the cost of the low part in (SE5) is at most

$$
                C_A (n+1)^2 (A+1)^n/n!
                   =\exp[-n\log n+O_A(n)]
$$

for $n\ge2$. For $B\ge 2n+3$ the high part costs at most

$$
                C(1+B)e^{-(B-1)} B^n/n! .
$$

Indeed on $s\ge B-1$ the logarithmic derivative of $e^{-s}s^n$ is at most $-1/2$, and the first two derivatives are bounded by a constant times the function. The extra factor $1+s$ is integrated against this decaying tail.

At fixed $A,p$ take $n$ large and then $B$ large so the combined error is at most $p\,2^{-n-1}$. Now (SE4) with $K=B^n/n!$ gives a strictly positive lower bound, proving (SE1). For $p\downarrow0$ put $L=-\log p$, $n=\lceil 2 L/\log L\rceil$ and $B=2L$. Both costs above are $\exp(-2L+o(L))$, since $\log(B^n/n!)=O(L\log\log L/\log L)$. Thus

$$
       \mathcal E(A,p)\ \ge\
        p\,\exp[-O_A(L\log\log L/\log L)] .
$$

Together with the vacuum example in §1 this proves the small-$p$ limit in (SE2).

## 3. A sharper large-radius test

For $n$ a positive integer fix

$$
   a=0.44774,\qquad y=3.3181,\qquad
   P_n(s)=T_n(2s/(an)-1),
   \tag{SE6}
$$

where $T_n(\cos\theta)=\cos(n\theta)$ is the Chebyshev polynomial. All terminating decimals here denote exact rationals. The crucial property is that the **operator** $B_{P_n}$ is positive for all sufficiently large $n$, even though $P_n$ oscillates in sign on the entire interval to be removed.

### Positivity of all occupations

For $0\le k\le n$ write

$$
      D_{n,k}(v)=
        \frac{P_n^{(k)}(an(v+1)/2)}{P_n^{(k)}(an)}
        =\frac{T_n^{(k)}(v)}{T_n^{(k)}(1)} .
$$

The denominators are positive. For $k=0$ the function is $T_n$. For $k\ge1$ it has the integral formula

$$
    D_{n,k}(v)=
       \mathbb E\left(v+\sqrt{v^2-1}\,Z\right)^{n-k},
   \qquad
    \mathbb P(Z\in dz)=
       \frac{(1-z^2)^{k-1}1_{[-1,1]}(z)\,dz}
            {\int_{-1}^1(1-u^2)^{k-1}du}.
    \tag{SE7}
$$

To verify this, average $(1-t(v+\sqrt{v^2-1}\,Z))^{-2k}$ at small $t$. The even moments $\mathbb E Z^{2j}=(1/2)_j/(k+1/2)_j$ by beta integration, with rising factorials, give $(1-2vt+t^2)^{-k}$ by the binomial series. On the other hand differentiating $\sum_{n\ge1}T_n(v)t^n/n=-\frac12\log(1-2vt+t^2)$ in $v$ a total of $k$ times gives $2^{k-1}(k-1)!\,t^k(1-2vt+t^2)^{-k}$. Comparison at $v$ and $1$ proves (SE7) and positivity at $1$.

For $-1\le v\le1$ the factor in (SE7) has modulus at most one. For $v\ge1$ all the $D_{n,k}$ are positive and increasing in the weak sense, as follows also by expanding the powers and dropping odd moments. They are at least $v^{n-k}$ there, including $k=0$ by the explicit hyperbolic formula for $T_n$. Put

$$
       \Gamma_k(ds)=\frac{2^{k+1}}{k!}s^k e^{-2s}\,ds .
$$

This is a probability measure. By (SE3), positivity for degree $k$ reduces to a nonnegative integral of $D_{n,k}(2s/(an)-1)$ against $\Gamma_k$. The possible negative part on $s\le an$ is at most one. The other part will dominate it.

First suppose $1\le k\le0.55 n$, and put

$$
     q=k/n,\quad v=2.447,\quad b=2.23334<\sqrt{v^2-1},
     \quad z_0=1-4q/3 .
$$

Restrict (SE7) to $z\in[z_0-1/n,z_0]$, which lies in $[0,1]$ for $n$ large. The probability is at least $(1-z_0^2)^k/(2n)$. The loss from replacing $v+bz$ by its value at $z_0$ in a lower estimate is at most a fixed factor since $(1-1/n)^n$ is bounded away from zero for $n\ge2$. Therefore

$$
       D_{n,k}(v)\ge
            \frac{c}{n}(1-z_0^2)^k(v+bz_0)^{n-k}.
$$

Restrict the $\Gamma_k$ integral to the interval of length one starting at $s=an(v+1)/2$. Monotonicity and $k!\le C\sqrt k(k/e)^k$ give a lower bound $c n^{-3/2}e^{n G(q)}$ for the positive part, where

$$
 G(q)=-a(v+1)+(1-q)\log(v+b(1-4q/3))
          +q\left[1+\log\left(a(v+1)(8/3-16q/9)\right)\right].
     \tag{SE8}
$$

For $k=0$ the same lower bound follows from $T_n(v)\ge(v+\sqrt{v^2-1})^n/2$. In particular $b_0$ in (SE3) is then at least $c n^{-3/2}e^{nG(0)}-1$.

The function $G$ is concave on $[0,0.55]$. Indeed the linear arguments in the logarithms are proportional to $1-\alpha q$ and $1-\beta q$, with $\alpha=4b/(3(v+b))<\beta=2/3$. In the second derivative the terms $2\alpha/(1-\alpha q)-2\beta/(1-\beta q)$ are negative, and the remaining terms are nonpositive. We have $G(0)>10^{-5}$ and $G(0.55)>0.03$, checked by rational bounds in §5. The stated positive parts thus grow uniformly beyond one.

For $0.55\le q\le0.9$ take $v=1.6$ instead and use just $D_{n,k}(v)\ge v^{n-k}$. The same interval estimate gives at least $c n^{-1/2}e^{n J(q)}$, with

$$
        J(q)=-a(v+1)+(1-q)\log v
                        +q[1+\log(a(v+1)/q)] .
        \tag{SE9}
$$

This function is concave, and both endpoint values exceed $0.009$. Finally for $k\ge0.9 n$, $\Gamma_k$ has mean $(k+1)/2\ge0.45 n$ and variance $(k+1)/4$. Hence its mass on $s\le an$ is $O(1/n)$ by Chebyshev's inequality. On the complement $D_{n,k}\ge1$. This proves positivity uniformly for all $k\le n$ at large $n$. Above $n$ the eigenvalues vanish by (SE3).

### Removing both tails

Let $H_n$ be $P_n$ multiplied by smooth steps rising from zero to one on $[an,an+1/n]$ and dropping from one to zero on $[yn-1,yn]$. Use translates and rescalings of fixed smooth steps. Write

$$
       \phi(u)=\operatorname{arccosh}(2u/a-1)
                  \quad(u>a).
$$

One has $\phi(y)<y$ and $\phi'(u)=1/\sqrt{u(u-a)}<1/2$ for $u$ near $y$ and above. Thus $0\le H_n\le e^{ny}$ everywhere. Also

$$
                 \|B_{P_n}-B_{H_n}\|_1\le C n^C .
                 \tag{SE10}
$$

To see this, on $0\le s\le an+1/n$ the polynomial is uniformly bounded by the trigonometric formula and then the hyperbolic formula, since $\operatorname{arccosh}(1+2/(an^2))=O(1/n)$. Its first two derivatives are polynomially bounded by Markov's polynomial inequality on this interval, or directly by (SE7) and the derivative coefficients from its proof. The step derivatives are likewise polynomially bounded. Hence the low part of (SE5) costs a polynomial. For $s\ge yn-1$ use $P_n(s)=\cosh(n\phi(s/n))$. Its first two derivatives have absolute values bounded by $C\exp(n\phi(s/n))$ since the derivatives of $\phi$ used here are uniformly bounded. After multiplication by $e^{-s}$ the bound decays at least as $C\exp(-(s-yn)/2)$ on this tail. This proves (SE10).

For fixed $p>0$, the vacuum gain $p b_0$ grows exponentially by (SE8), so eventually exceeds twice the cost in (SE10). For large $A$ take $n=\lceil A/a\rceil$. Equation (SE4) gives $\mathcal E(A,p)\ge p b_0 e^{-ny}/2$. Since $y/a<7.411$, this proves the last assertion of (SE2).

## 4. A comparison by optimized squeezed Gaussian probes

A second argument for strict positivity uses the vacuum overlap of a single displaced squeezed state. It gives closed formulas over a range of joint $A,p$, although the polynomial probes give better endpoint rates in (SE2). We optimize the **ellipsoidal support and tail bound** of this Gaussian construction, with the squeeze axis parallel to the displacement. This is an optimization of one method.

Put $a_0=\sqrt A$, $L=-\log p$ and choose $L'=L+C\log(2+A+L)$ with a sufficiently large universal $C$. For $u>0,r>0$ the Wigner density

$$
         \pi^{-1}e^{-D^2},\qquad D^2=(x-r)^2/u+u\xi^2
$$

comes from the normalized wavefunction $(\pi u)^{-1/4}e^{-(x-r)^2/(2u)}$. Its squared vacuum overlap is $2\sqrt u\,e^{-r^2/(1+u)}/(1+u)$. Cut it off smoothly on $R^2-1\le D^2\le R^2$, retaining the interior and removing the exterior. Impose

$$
        r\ge a_0+\sqrt u\,R,\qquad R^2\ge r^2/(1+u)+L' .
        \tag{SE11}
$$

The retained part is supported on $s\ge A$, vanishing on $s\le A$. Before the cutoff, phase rotation averaging gives a positive diagonal operator of the same vacuum probability. Rotation averaging after the cutoff preserves the support condition and cannot increase the trace-norm cost of removing the tail. For $1/3\le u\le1/2$ this cost is bounded by

$$
                        C_1(1+r+R)^{C_1}e^{-R^2}.
$$

Indeed use the Hilbert–Schmidt factorization of (SE5) before radial averaging. The left oscillator multiplication acts on the symbol by at most two derivatives with coefficients of at most quadratic growth in $(x,\xi)$. In the shifted coordinates $((x-r)/\sqrt u,\sqrt u\,\xi)$ their action on the omitted Gaussian is bounded by $C_2(1+r+D)^{C_2}e^{-D^2}$ on $D^2\ge R^2-1$. Integration gives the bound.

Set

$$
        J_*=\max_{D=R} s,\qquad
         \max_{D\le R}(s-D^2)=J_*-R^2 .
$$

The second equality holds because the quadratic in the maximum has a positive direction if $u\ne1$, and is affine with nonzero gradient otherwise. Hence before and after averaging, the retained density divided by the vacuum density is at most $\exp(J_*-R^2)$. Take equality in both constraints (SE11), so

$$
       R=a_0\sqrt u+\sqrt{(1+u)(a_0^2+L')},
       \qquad r=a_0+\sqrt u\,R .
       \tag{SE12}
$$

For $1/3\le u\le1/2$ the trace-norm cost is now less than half $p$ times the original vacuum probability by choosing the universal $C$ sufficiently large. Indeed the relative cost is at most a fixed polynomial in $1+\sqrt A+\sqrt{L'}$ times $e^{-(L'-L)}$. Applying the comparison in (SE4) to the rotated probes gives

$$
                           \mathcal E(A,p)\ge c e^{-J_*}.
                           \tag{SE13}
$$

### Optimizing the Gaussian exponent

For fixed $u$ and given margin $L'$, taking equality in (SE11) minimizes $R,r$ simultaneously. It also minimizes $J_*$ since

$$
         J_*=\max_{0\le z\le1}
              \left((r+\sqrt u R z)^2+(R^2/u)(1-z^2)\right).
$$

The maximum need only use nonnegative cosines $z$ by the sign of $r$. For $u\ge1$ the maximum is at $z=1$. For $u<1$ the same holds unless the vertex

$$
                     z_*=\frac{u^{3/2}r}{(1-u^2)R}
$$

is below one. The numerator $u^{3/2}r/R=u^2+u a_0/(R/\sqrt u)$ is increasing with $u$ by (SE12), so the vertex region is an initial interval. On the endpoint region $J_*=(r+\sqrt u R)^2$ is increasing. In the vertex region $J_*=R^2/u+r^2/(1-u^2)$. If $a_0>0$, write $b_0'=\sqrt{a_0^2+L'}/a_0$. Substitution gives

$$
       J_*/a_0^2=
          \frac{(b_0')^2+2u+2b_0'\sqrt{u(1+u)}}{u(1-u)} .
$$

Its derivative times $u^2(1-u)^2$ is

$$
   (b_0'+\sqrt{u(1+u)})
            \left((2u-1)b_0'+2u^{3/2}/\sqrt{1+u}\right).
$$

There is a unique minimizer $1/3\le u<1/2$, determined by

$$
      b_0'=\frac{2u^{3/2}}{\sqrt{1+u}(1-2u)},\qquad
      J_*=\frac{2A}{(1+u)(1-2u)^2}.
      \tag{SE14}
$$

The right side of the equation for $b_0'$ increases from one to infinity on this interval. At the indicated value $R=a_0\sqrt u/(1-2u)$, $r=a_0(1-u)/(1-2u)$ and $z_*=u/(1+u)<1$, verifying the vertex condition. For $A=0$ the vertex formula reduces to $L'/(u(1-u))$, minimized at $u=1/2$ with $z_*<1$. Thus the uniform tail estimates above apply at the optimizer in all cases.

At fixed $p$ as $A\to\infty$ this method gives $J_*/A\to27/2$. At fixed $A$ as $p\downarrow0$ it gives $J_*/L\to4$. For comparison, with no squeezing the same constraints give $R=a_0+\sqrt{2(a_0^2+L')}$ and $J_*=(a_0+2R)^2$, with respective limits $(3+2\sqrt2)^2$ and $8$.

## 5. Exact arithmetic for §3

The following standard-library check uses the lower partial sum of $\log x=2\operatorname{arctanh}((x-1)/(x+1))$ for $x>1$, and a lower partial sum of $e^y$. All comparisons are rational.

~~~python
from fractions import Fraction as F
from math import factorial

def log_lower(x):
    assert x > 1
    z = (x-1)/(x+1)
    return 2*sum(z**(2*i+1)/(2*i+1) for i in range(60))

a, y = F("0.44774"), F("3.3181")
v, b = F("2.447"), F("2.23334")
assert b*b < v*v-1
for q, bound in [(F(0), F("0.00001")), (F("0.55"), F("0.03"))]:
    G = -a*(v+1)+(1-q)*log_lower(v+b*(1-4*q/3))
    G += q*(1+log_lower(a*(v+1)*(F(8,3)-16*q/9)))
    assert G > bound
v = F("1.6")
for q in [F("0.55"), F("0.9")]:
    J = -a*(v+1)+(1-q)*log_lower(v)+q*(1+log_lower(a*(v+1)/q))
    assert J > F("0.009")
x, upper = 2*y/a-1, F("27.6073")
assert upper > x and (upper-x)**2 > x*x-1
assert sum(y**j/factorial(j) for j in range(30)) > upper
assert y/a < F("7.411")
print("Chebyshev endpoint bounds verified")
~~~
