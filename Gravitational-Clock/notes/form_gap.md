# A common family of caps with a different form limit

This example tests the hypothesis (A9) in [the angular average note](angular_average.md). Even **norm resolvent convergence at every cap** to one consistent family of capped clocks need not give the matrix elements of the limiting forms on a form core. The example keeps the corner weight in (5.5) and the bounds (C.12) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), with arbitrary corner mixing allowed. The focusing fields here are auxiliary. They ignore radiation, so the example agrees with the radiation identity in [the product theorem](angular_products.md).

Use $d\mu=d\Omega/(4\pi)$, $\Delta=1-\epsilon$, $r_0=A/(4\pi)$ and the Gaussian corner representation of (A.48a) with positive variances and finite expected $H^4$ norm squared. Write

$$
 J_y=\rho_y/\sqrt{r_0},\qquad
 \int J_y^2 d\mu=I,\qquad
 D=\Delta A/a_c,\qquad
 D^{-1}=\frac{1}{\Delta\sqrt{r_0}}\int J_y\,d\mu .
$$

All four corner quantities act by multiplication. In particular $D\ge\Delta\sqrt{r_0}I$. The form of a capped clock is $D^{1/2}S_R D^{1/2}$, where

$$
 S_R=\int d\mu(y)\int_0^1 J_y e^{\min(X_y(\epsilon+\Delta s),R)} J_y\,ds .
$$

Thus $I\le S_R\le e^R I$. Only this fixed corner space is needed. All operators extend by radiation identity.

## 1. High-cost corner vectors

Fix a unit vector $\alpha$ supported where $J_y$ stays between $1/2$ and $2$ for all $y$. This is a positive-probability event. Put

$$
 a_y=J_y\alpha,\qquad K=\int |a_y\rangle\langle a_y|\,d\mu(y).
$$

Then $K$ is positive of trace one. For $m=4^n$ partition the sphere into $m$ equal cells $E_i$ by dyadic subdivisions of longitude and of $z=\cos\theta$. Take the corner events

$$
 H_i=\left\{\|J-\sqrt m\,1_{E_i}\|_{L^2(d\mu)}<m^{-2}\right\}.
$$

Each has positive probability. Approximate the indicated step by smooth strictly positive functions normalized in $L^2(d\mu)$, take twice their logarithm with mean removed, and use Gaussian support in the uniform topology. The events are disjoint for large $m$, also disjoint from the support of $\alpha$. Choose a unit $\beta_i$ supported in $H_i$ and let $Q_n$ multiply by the indicator of their union. By the integral for $D^{-1}$,

$$
 \|D^{-1}Q_n\|=O(m^{-1/2}),\qquad Q_n\to0\quad\text{strongly}.
$$

The second assertion follows since $D^{-1}>0$ almost everywhere.

## 2. A family of positive squares

For $y\in E_i$ take $X_{n,y}(\epsilon+\Delta s)=sP_i$ where $P_i$ projects onto $(\alpha+\beta_i)/\sqrt2$. This is a cumulative positive square as in (4.16), with $\partial_v\widehat z^1=2P_i/\sqrt{\Delta v}$ and the second velocity zero. Define

$$
 t=t_R=\tfrac12\int_0^1(e^{\min(s,R)}-1)ds,\qquad
 P_n'=\sum_i|\beta_i\rangle\langle\beta_i|,\qquad
 V_n=\sum_i\left|\sqrt m\int_{E_i}a_y\,d\mu\right\rangle\langle\beta_i|.
$$

Then, in operator norm for each cap,

$$
 S_{n,R}=I+t(K+P_n'+V_n+V_n^*)+o(1),\qquad
 V_nV_n^*\longrightarrow K .
 \tag{F1}
$$

Indeed in the integrated rank-one expression replace $J_y\beta_i$ on $E_i$ by $\sqrt m\,\beta_i$. The total squared $L^2$ error is at most $m\cdot m^{-4}$ by the support choice, while each of the two vector families has $L^2$ norm $O(\sqrt m)$. Cauchy–Schwarz bounds the operator error by $O(m^{-1})$. The second assertion uses the same argument on $a_y$ and its cell averages, which converge in $L^2$ by density of continuous functions and shrinking mesh. In particular the $V_n$ are uniformly bounded.

Since $P_n'\le Q_n$ and $V_n=V_nQ_n$, (F1) gives $S_{n,R}\rightharpoonup I+tK$ in matrix elements. Thus the form limits on the entire common form domain $D(D^{1/2})$ are those of $D^{1/2}(I+tK)D^{1/2}$.

## 3. The norm resolvent and the simultaneous cap law

Write $T_{n,R}$ for the self-adjoint capped clock. For $p>0$ the form equation yields

$$
 (T_{n,R}+p)^{-1}
   =D^{-1/2}(S_{n,R}+pD^{-1})^{-1}D^{-1/2}.
$$

Delete $Q_n$ from both exterior factors and replace $D^{-1}$ inside by $D^{-1}(I-Q_n)$. The norm error tends to zero by §1 and positivity of the middle denominator. The replacement of $S_{n,R}$ by the leading terms in (F1) also costs $o(1)$ in norm. On $Q_n$ the resulting diagonal block is $I+tP_n'$. Its inverse on $\operatorname{Ran}P_n'$ equals $(1+t)^{-1}I$. Thus the compressed inverse on $I-Q_n$ uses the Schur complement

$$
      I+pD^{-1}+tK-\frac{t^2}{1+t}V_nV_n^* .
$$

By (F1) and restoring the exterior factors, the norm limit is therefore

$$
      D^{-1/2}\left(I+pD^{-1}+\frac{t}{1+t}K\right)^{-1}D^{-1/2}.
 \tag{F2}
$$

The deleted exterior part stays negligible because the limiting denominator is at least identity and commutes with $Q_n$.

The entire family (F2) comes from a **single** cumulative positive focus. Choose a nondecreasing function $b:[0,1]\to[0,1]$ by its tail law for uniform $s$,

$$
             \Pr(b(s)>R)=\frac{1-R}{2(1+t_R)^2}
              \qquad(0\le R\le1).
$$

The right side decreases from $1/2$ to zero with derivative bounded away from zero in magnitude. Its increasing quantile has an initial zero plateau and is Lipschitz. Differentiate in $R$ to obtain

$$
        \int_0^1(e^{\min(b(s),R)}-1)\,ds=\frac{t_R}{1+t_R}
$$

using $t_R'=e^R(1-R)/2$ in $(0,1)$, agreement at zero and constancy after one. Hence take $X_y(\epsilon+\Delta s)=b(s)|\alpha\rangle\langle\alpha|$ at every angle. The first velocity $2\sqrt{b'(s)/(\Delta v)}\,|\alpha\rangle\langle\alpha|$ realizes the square almost everywhere.

For every $R>0$ the two form coefficients $t_R$ and $t_R/(1+t_R)$ differ, and $K\ne0$. By continuity in the common form norm, equality on a core would imply equality everywhere. This proves the failure of (A9) despite the simultaneous resolvent result. The discrepancy uses mixing with corners of arbitrarily large $D$. It makes no claim about the unmodified nonlinear reconstruction or about the survival of its clock.
