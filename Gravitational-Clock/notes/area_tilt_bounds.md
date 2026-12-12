# Repeated overlap for noncommuting area densities

This extends [area_tilt.md](area_tilt.md), §7 to positive self-adjoint density square roots which need not commute. The estimate is weaker than the power sum for commuting densities. It gives a uniform bound on the number of large overlaps on an arbitrary set of translation times, even if the clock does not commute with the translation.

## 1. Conditions and result

Use $g=e^{c y_3}$, $c\ne0$, with range $[m,M]$ and $\nu=d\Omega/(4\pi)$. The law of $g$ under $\nu$ has density at most $1/(2|c|m)$. More generally a bounded density on $0<m\le g\le M<\infty$ suffices.

Write $W_y=\sqrt{4\pi}\,B_y$ in the notation of (D3), and suppose $W_y$ are positive self-adjoint on the given Hilbert space, with

$$
       Vx=(W_y x)_y,\qquad \|Vx\|_{L^2(d\nu)}=\|x\|.
$$

In particular, each given vector lies in the point domains for almost every $y$, with the exception allowed to depend on that vector. Set

$$
   b=\int W_y\,d\nu,\quad Z=V^* M_g V,\quad Z_2=V^* M_{g^2}V,
   \qquad S Z S^*=Z^{-1/2}Z_2 Z^{-1/2}.
   \tag{N1}
$$

The last equation for a unitary $S$ is a hypothesis, the single bounded comparison (D4). We have $0\le b\le I$ by Cauchy–Schwarz, with the integral defined on every vector. At area $A'>0$ with (D7), $b=\hat a/\sqrt{4\pi A'}$ as in §7 of that note. No covariance of $b$ is required.

**Theorem.** There is a constant $C$ depending only on the displayed bounds on $g$ and its density such that, for every unit vector $x$ and $0<\lambda\le1$,

$$
 \boxed{\displaystyle
     \#\{n\in\mathbb Z:\|b S^n x\|>\lambda\}
                    \le C\exp(C/\lambda^2).}
 \tag{N2}
$$

In particular $b S^n\to0$ strongly as $|n|\to\infty$. For an orthogonal projection $P$ with $d_0\|b^{-1/2}u\|^2\le\ell\|u\|^2$ on its range in the positive support of $b$, this gives

$$
     \#\{n\in\mathbb Z:\|P S^n x\|>\lambda\}
              \le C\exp\!\left(C(\ell/d_0)^2/\lambda^4\right).
 \tag{N3}
$$

Indeed duality gives $\|Pv\|^2\le(\ell/d_0)\langle v,bv\rangle$, and on unit vectors $\langle v,bv\rangle\le\|bv\|$. When $P$ commutes with $b$ one has $\|Pv\|\le(\ell/d_0)\|bv\|$ by spectral order on the range. Then one can replace $\lambda^4$ in (N3) by $\lambda^2$. For nonzero $P$ the hypotheses imply $\ell\ge d_0$.

The lower form bound in [v4](https://arxiv.org/pdf/2611.34924v4), (5.3)–(5.5), (C.12), supplies the condition for the fixed-area clock window with $d_0=(1-\epsilon)\sqrt{A'/(4\pi)}$, whenever the factors have the stated operator realization on that space. In particular the last test of [area_tilt.md](area_tilt.md), §7 using $P R P$ applies unchanged. These assumptions concern the full space where the comparison is made. Mere positivity of the area density does not imply the ordered covariance (N1).

## 2. A square sum for real resolvents

Let

$$
      L=M_g V-VZ,\qquad D=S Z S^*-Z=Z^{-1/2} L^* L Z^{-1/2}\ge0.
$$

Here $L$ is bounded into the section space and

$$
                 (L u)_y=W_y(g(y)-Z)u
 \tag{N4}
$$

for each $u$ almost everywhere. For $t\ge0$ put $R(t)=(Z+tI)^{-1}$. We claim

$$
    \sum_{n\in\mathbb Z}\|L Z^{-1/2}R(t) S^n x\|^2\le C\|x\|^2
 \tag{N5}
$$

uniformly in $t$. In fact let $Z_n=S^{-n}ZS^n$, $R_n=(Z_n+tI)^{-1}$ and $D_n=Z_{n-1}-Z_n=S^{-n}D S^n$. The squared norm is $\langle x,R_n D_n R_n x\rangle$. For $H=R_n^{1/2}D_n R_n^{1/2}$,

$$
 \begin{aligned}
     R_n-R_{n-1}&=R_n^{1/2} H(I+H)^{-1} R_n^{1/2},\\
     R_n D_n R_n&\le (1+\|H\|)(R_n-R_{n-1}).
 \end{aligned}
$$

Now $\|H\|\le(M-m)/m$, and summing the resolvent differences on any finite interval gives an upper bound $I/m$. This proves (N5).

## 3. Approximate inversion with bounded coefficients

The following scalar construction localizes near $g=z$ while using only the functions of $Z$ in (N5). For each integer $N\ge1$ there are finitely many real $t_j\ge0$ and real continuous functions $c_j$ on $[m,M]$ with

$$
 \begin{aligned}
       h_N(g,z)&=z^{-1/2}\sum_j c_j(g)(z+t_j)^{-1},\\
       \sum_j\|c_j\|_\infty&\le C e^{CN},\\
       \sup_{m\le z\le M}
        \int |1-(g(y)-z)h_N(g(y),z)|^2d\nu(y)&\le C/N .
 \end{aligned}
 \tag{N6}
$$

Here and below $C$ may increase depending only on the specified scalar bounds.

**Polynomial localization.** Fix $T=32$, $u=(T+z)^{-1}$ and $\xi(z)=z/(T+z)$. Use the ordinary Chebyshev polynomial $T_k(\cos\theta)=\cos(k\theta)$ and set

$$
  F_N(v)=\frac{(-1)^N T_{2N+1}(v)}{(2N+1)v},
             \qquad F_N(0)=1,\qquad v=\xi(g)-\xi(z).
$$

This is a polynomial with $|F_N(v)|\le\min(1,1/((2N+1)|v|))$ on $[-1,1]$, by the sine formula and $|\sin(k\theta)|\le k|\sin\theta|$. As $\xi'$ is bounded below on $[m,M]$, $v$ has a uniformly bounded density for each $z$, giving $\int|F_N(v)|^2d\nu\le C/N$.

Since $v=T u(g-z)/(T+g)$, write

$$
              1-F_N(v)=(g-z)P_g(u),
$$

where $P_g$ is a polynomial of degree at most $2N$ with zero constant term. Its coefficient absolute sum, taking the supremum over $g$ on each coefficient, is at most $C e^{CN}$. Indeed the Chebyshev recurrence gives an exponential bound for the coefficient sum, removing a factor $v$ does not enlarge it, and substituting an affine function of $u$ with bounded coefficients preserves such a bound.

**Square root factor.** On the interval of possible $u$ the function $z^{1/2}=(1/u-T)^{1/2}$ is holomorphic on a disk centered at the midpoint of this interval with radius strictly larger than its half-length. One may take any such radius smaller than the distances to zero and $1/T$. Its degree-$N$ Taylor polynomial $Q_N(u)$ there approximates $z^{1/2}$ uniformly to $C\theta^N$ for some $\theta<1$ by the geometric series bound on the coefficients on a slightly smaller disk. The coefficient sum in powers of $u$ is at most $C e^{CN}$ by the binomial formula. Thus $P_g Q_N$ is of degree at most $3N$ with zero constant term and the same type of coefficient bound. Replacing $P_g$ in the residual by $z^{-1/2}P_g Q_N$ costs only $C\theta^N$, since $|(g-z)P_g|\le2$.

**Conversion to real resolvents.** For an integer $J\ge3N$, interpolate the values of $(z+T+\beta)^{-1}$ at $\beta=j/J$, $0\le j\le J$, by a polynomial in $\beta$ of degree at most $J$. The sum over all Lagrange basis polynomials of their coefficient absolute sums is at most

$$
          \sum_{j=0}^J\frac{2^J J^J}{j!(J-j)!}
                          =4^J J^J/J!\le(4e)^J .
$$

The Taylor polynomial through degree $J$ at zero has coefficients $(-1)^k u^{k+1}$. At all nodes the error is at most $C\,32^{-J}$ by the geometric series. Interpolating this error shows that each $u^{k+1}$ for $k\le J$ is recovered up to $C(4e/32)^J$ uniformly in $z$ by a real linear combination of $(z+T+j/J)^{-1}$, with coefficient sum at most $(4e)^J$. Apply this to $P_g Q_N$, with $J$ a sufficiently large fixed multiple of $N$ so the uniform error after the coefficient bound is at most $C\,2^{-N}$. This gives (N6), with continuous coefficients as all preceding operations preserve that dependence on $g$.

## 4. Testing the column

Fix vectors $u,v$. By (N6) and the spectral theorem the section

$$
             y\mapsto [I-(g(y)-Z)h_N(g(y),Z)]u
$$

has $L^2(d\nu)$ norm at most $C\|u\|/\sqrt N$. Pair it with $W_y v$ and integrate. In the remaining term move $W_y$ to the other vector by self-adjointness and use (N4). This gives

$$
     \|bu\|\le \frac C{\sqrt N}\|u\|
          +\sum_j\|c_j\|_\infty
                    \|L Z^{-1/2}R(t_j)u\|.
 \tag{N7}
$$

For clarity, the remaining term before taking the supremum over unit $v$ is

$$
        \int \Big\langle v,\sum_j c_j(g(y))
                     \big(L Z^{-1/2}R(t_j)u\big)_y\Big\rangle d\nu(y).
$$

Only finitely many domain conditions were used. At almost every $y$, the vectors $v,u$, the finitely many $Z^{-1/2}R(t_j)u$ and their images under $Z$ are in the domain of $W_y$. Thus the $y$-dependent linear combinations used here are allowed by linearity. The exceptional set may depend on $u,v,N$.

Apply (N7) to $u=S^n x$ for unit $x$, and take the $\ell^2$ norm in $n$ using (N5). It follows that

$$
           \sum_{n\in\mathbb Z}
            \left(\|bS^n x\|-\frac C{\sqrt N}\right)_+^2
                    \le C e^{CN}.
$$

Choose $N$ of order $\lambda^{-2}$ sufficiently large that $C/\sqrt N\le\lambda/2$. Each overlap larger than $\lambda$ then contributes at least $\lambda^2/4$. This proves (N2) after adjusting constants.

The argument bounds the repeated overlaps directly, without interchanging a spectral limit of the clock with an angular integral. It supplies no evidence that the unmodified clock has a nonzero window.
