# A cutoff-independent weighted energy bound

This note removes a radial logarithm in the phase-volume estimate for the classical clock in [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), (5.13), (A.44)–(A.47). It requires no cosine or harmonic cutoff. In particular it works for every smooth reflected diagonal datum on a fixed positive corner band. Use [the definitions of $U$, $w(y)=\rho_y^2$, $D$ and the energy](clock-filter.md).

**Claim.** For every fixed $0<\alpha<1$ one has

$$
    \int d\Omega\int_0^D r^\alpha
      \left(|\partial_r Q|_g^2+|P|_{g^{-1}}^2\right)dr
                   \le C_\alpha\log(e+U).                          \tag{WE1}
$$

All constants may depend on the fixed geometry, the positive couplings and the bounds on $w$. This treats both polarizations including the exact exponential metric. The weight vanishes at the end of the diagonal adjacent to the terminal point of one characteristic axis.

## 1. Axis energy

Fix $y$, put $\Delta=1-\epsilon=2D$ and write

$$
  X(v)=\tfrac14\int_\epsilon^v s\,|z'(s)|_g^2\,ds,\qquad
  I=\int_\epsilon^1 e^{X(v)}\,dv,\qquad f(t)=|z'(1-t)|_g.
$$

Since $X$ is increasing, $X(1-t)\le\log(I/t)$ for $0<t\le\Delta$. Integration by parts gives

$$
 \begin{split}
     \int_0^\Delta t^\alpha f(t)^2\,dt
       &\le \frac{4\alpha}{\epsilon}
                       \int_0^\Delta t^{\alpha-1}X(1-t)\,dt\\
       &\le \frac{4\Delta^\alpha}{\epsilon}
                           (\log(I/\Delta)+1/\alpha).
 \end{split}                                                       \tag{WE2}
$$

The boundary terms vanish by $X(\epsilon)=0$ and the logarithmic bound. In particular, $H=\int_0^\Delta f(t)\,dt$ has square bounded by a constant times the left side, by Cauchy–Schwarz with $t^{-\alpha}$. This step uses $\alpha<1$.

## 2. Transfer to the reflected diagonal

Write $s=r+l$ inside the characteristic triangle. Define $B_r=(1-s)|\partial_r Z|_g$, $B_l=(1-s)|\partial_l Z|_g$. By (A.46) and parallel transport along the characteristic,

$$
             B_r(r,l)\le f(r)+\int_0^l
                                  \frac{B_l(r,t)}{1-r-t}\,dt
$$

and likewise with $r,l$ interchanged. The initial profiles on both axes are identical. Let $m(s)$ be the maximum of zero and both remainders $B_r-f(r)$ and $B_l-f(l)$ over the subtriangle $r+l\le s$. Then

$$
                  m(s)\le H/\epsilon+\int_0^s m(t)\frac{dt}{1-t}
                              \le \frac{H}{\epsilon(1-s)}
$$

where the last bound follows by Grönwall's inequality. Thus at $l=\Delta-r$ the squared magnitudes of the two derivatives are bounded in sum by $C(f(r)^2+f(\Delta-r)^2+H^2)$. The diagonal relations (A.45b) recover the derivative of $Q$ and the metric dual of $P$ by a difference and a bounded multiple of a sum. For $0\le r\le D$ we have $r^\alpha\le(\Delta-r)^\alpha$. Therefore

$$
       \int_0^D r^\alpha (|\partial_r Q|_g^2+|P|_{g^{-1}}^2)\,dr
                   \le C_\alpha(1+\log(I/\Delta)).
$$

Integrate over angles. The band bounds imply $\int I\,d\Omega\le C U$, so concavity of the logarithm gives (WE1). In particular $\alpha=1/2$ supplies the weight in [the radial and angular determinant estimate](angular_volume.md). No estimate on a point value of the terminal speed was used.
## 3. Exactly which radial weights work?

There is a sharp version even for a weight that is not monotone. Let $\omega\ge0$ be bounded and measurable on $(0,D)$, and put

$$
       \omega^\uparrow(t)=\operatorname*{ess\,sup}_{0<r<t}\omega(r).
$$

The bound (WE1) with $\omega$ in place of $r^\alpha$ holds with some finite constant independent of the data **if and only if**

$$
                   \int_0^D\omega^\uparrow(t)\,\frac{dt}{t}<\infty .
                                                                    \tag{WE3}
$$

Failure already gives unbounded weighted diagonal energy on every fixed sublevel $U\le R$ with $R>U_0$ at a round corner, using just first-polarization cosine polynomials independent of angle. Here $U_0=\Delta A/\int\sqrt w\,d\Omega$ is the shear-free value. For a nondecreasing weight one can use $\omega$ itself in (WE3). For example powers $(1+\log(D/r))^{-p}$ work precisely for $p>1$.

**Sufficiency.** Use $s=\log(\Delta/t)$ and $J(s)=X(1-\Delta e^{-s})$. Then $J(0)=0$, $J$ is nondecreasing and $J(s)\le\log(I/\Delta)+s$. The measure $dJ(s)$ is the image of $(1-t) f(t)^2\,dt/4$ by this change. Put $v(s)=\omega^\uparrow(\Delta e^{-s})$ for $s>\log 2$ and extend backwards by $\|\omega\|_\infty$. This is a nonincreasing majorant almost everywhere and has finite integral by (WE3). By integrating the initial-interval bound on $dJ$ over the level sets of $v$, we obtain

$$
                \int v\,dJ\le
                    \|\omega\|_\infty\log(I/\Delta)+\int_0^\infty v(s)\,ds .
$$

This controls the weighted axis integral. The reflected term $f(\Delta-r)$ for $0<r<D$ needs only $\|\omega\|_\infty$ and the mass of $dJ$ through $\log 2$. The error term uses the bound on $H$ from (WE2) at $\alpha=1/2$. Now use §2 and integrate in angle as before.

**Necessity.** Suppose (WE3) fails and keep the round corner fixed. Take a number $0<a<1$ small enough that $U_0/(1-a)<R$. For any integer $m>0$ choose nonnegative smooth functions $b_j$, $1\le j\le m$, supported on disjoint compact subintervals of $s>j$, with

$$
           \int b_j^2\,ds=1,\qquad
           \int \omega(\Delta e^{-s}) b_j(s)^2\,ds\ge v(j)/2 .
$$

Here $v(j)$ is the essential supremum on $s>j$. Choose distinct Lebesgue points above $3v(j)/4$ and scale a smooth bump about each, possible when $v(j)>0$. Where the target is zero the choice is arbitrary. The series $\sum_{j\ge1}v(j)$ diverges by monotonicity and (WE3).

Specify the same profile on the two axes, in the target geodesic $z^2=0$, by prescribing the first speed

$$
           f(t)=\frac{2\sqrt a\sum_{j=1}^m b_j(\log(\Delta/t))}
                               {\sqrt{t(1-t)}}.
$$

It is smooth, supported away from both endpoints for each $m$. The primitive with the same initial value on the two axes determines a smooth solution in this geodesic by (A.44)–(A.47). Then $dJ=a\sum b_j^2\,ds$, so $J(s)\le as$ since only indices $j<s$ can contribute. Consequently $I\le\Delta/(1-a)$ and $H$ is uniformly bounded. On the other hand

$$
               \int_0^D \omega(t) f(t)^2\,dt
                           \ge 2a\sum_{j=1}^m v(j)\longrightarrow\infty .
$$

The reverse triangle inequality in (A.46) gives $B_r(r,\Delta-r)\ge (1-r)f(r)-C H$, using the same bound on $B_l$ as in §2. Since the difference and the sum at the diagonal jointly control $\partial_r Z$, the weighted diagonal energy diverges too. Indeed $(1-r)^2 f(r)^2\le2 B_r^2+2C^2H^2$, and the second term costs a bounded amount.

For each such solution approximate the first position in $H^1([0,D])$ and the first momentum in $L^2([0,D])$ by cosine polynomials. This approximation follows by even reflection and Fourier truncation. The weighted diagonal energy converges because the weight is bounded. On this geodesic the reconstruction is linear, so applying the upper estimate in (4) of [the energy estimates](clock-filter.md) to differences gives convergence of the axis derivatives in $L^2$. This gives uniform convergence of their cumulative integrals $X$ and hence convergence of $U$. The strict margin in $R$ permits the polynomial replacement separately for each $m$. Thus the counterexamples use precisely the reflected radial labels. They are classical data, without a corresponding assertion about the spectral projectors of (5.5).
## 4. Sharpness of the unweighted logarithm in the cosine basis

At fixed round corner, fixed $R>U_0$ and $L=0$, the supremum of the **unweighted** integrated energy under $U\le R$ grows as $\Theta(\log N)$ as $N\to\infty$. The upper estimate is (5) of [the direct energy argument](clock-filter.md). Here is a matching lower construction with one shrinking pulse.

In the first geodesic take $Z^2=0$ and put

$$
     Z^1(r,l)=\frac{F(r)+F(l)}{1-r-l},\qquad
     F(r)=\kappa\sqrt{\delta\log(1/\delta)}\,\chi(r/\delta),
     \qquad \delta=N^{-1/2},
$$

for a fixed nonzero smooth real $\chi$ supported inside $(1,2)$, and fixed small $\kappa>0$. This solves (A.44) since $\partial_r\partial_l((1-r-l)Z^1)=0$. On the axis the derivative is supported at $\delta<t<2\delta$ and has squared integral bounded by $C\kappa^2\log(1/\delta)$. Thus $X(1)\le C\kappa^2\log(1/\delta)$, and $I\le\Delta+2\delta^{1-C\kappa^2}\to\Delta$ if $\kappa$ is small.

On the half diagonal $F(\Delta-r)$ vanishes for large $N$. By (A.45b), writing $w$ for the round area density, the nonzero polarization has

$$
          Q^1=F/\epsilon,\qquad
          P_1=\frac{w}{16\pi G_N}(\epsilon F'+2F).
$$

In particular the unweighted energy is at least $c\kappa^2\log(1/\delta)$ from the position derivative alone. Let $Q_N^1,P_{1,N}$ be their orthogonal cosine projections. There are no endpoint errors because the data are compactly supported in $(0,D)$. By Parseval, the sum of the derivative error norm of $Q^1$ and the momentum error norm is bounded by

$$
   \frac C N(\|(Q^1)''\|_2+\|P_1'\|_2)
          \le \frac{C\kappa\sqrt{\log(1/\delta)}}{N\delta}.
$$

As in §3 this controls the axis derivative error in $L^2$. The original axis derivative has norm $O(\sqrt{\log N})$, so the cumulative integrals change uniformly by $O(\log N/\sqrt N)=o(1)$ by Cauchy–Schwarz. Hence $U_N\to U_0$ while the projected energy retains order $\log N$. This demonstrates the benefit of an integrable logarithm of the weight in the phase-volume argument. Using only uniform unweighted energy on a fixed sublevel would be false.
