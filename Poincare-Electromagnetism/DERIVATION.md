# What follows from the field equations?

We check the [preprint](https://doi.org/10.5281/zenodo.24616012), pages 1–4 and 26. The first calculation uses a fixed spacetime. The last asks which stress tensor could generate the proposed expansion. We use SI units, signature $(-,+,+,+)$ and $u$ for energy per unit volume.

## 1. The field on the quotient

Identify the unit three-sphere with the unit quaternions. Give it the round metric of radius $R>0$ by multiplying the unit metric by $R^2$. Divide by the left action of the binary icosahedral group $I^{\ast}$ of order 120. Left multiplication is an isometry, and $hq=q$ implies $h=1$. The quotient $M=I^{\ast}\backslash S^3$ is the Poincaré homology sphere.

Let $(e_1,e_2,e_3)=(i,j,k)$ and orient the space by the orthonormal frame

$$
X_a(q)=q e_a/R.
$$

Since $X_a(hq)=hX_a(q)$, the frame descends. Its brackets follow from the quaternion commutator. For the dual coframe $\theta^a$ and cyclic $(a,b,c)$,

$$
[X_b,X_c]=2X_a/R,\qquad
d\theta^a=-\frac{2}{R}\theta^b\wedge\theta^c.
$$

Indeed $d\theta^a(X_b,X_c)=-\theta^a([X_b,X_c])$. Taking the spatial Hodge star gives $\operatorname{curl} X_a=-2X_a/R$, and $d{*}\theta^a=0$ gives zero divergence. The orientation fixes the sign.

Use the product spacetime $ds^2=-c^2dt^2+g_R$ with this spatial metric. Write $\mathbf C=c\mathbf B$, $\tau=\omega t$, $\omega=2c/R$ and $A>0$. Page 1 gives

$$
\mathbf E=A(\cos\tau\,X_1+\sin\tau\,X_2),\qquad
\mathbf C=A(\sin\tau\,X_1-\cos\tau\,X_2).
$$

Both divergences vanish. Differentiation gives $\partial_t\mathbf E=-\omega\mathbf C$ and $\partial_t\mathbf C=\omega\mathbf E$. Consequently

$$
\operatorname{curl}\mathbf E=-\frac{2}{R}\mathbf E=-\partial_t\mathbf B,
\qquad
\operatorname{curl}\mathbf B=-\frac{2}{R}\mathbf B=c^{-2}\partial_t\mathbf E.
$$

These are the four source-free Maxwell equations on this static product. Orthonormality gives $|\mathbf E|=|\mathbf C|=A$ and $\mathbf E\cdot\mathbf C=0$. The two electromagnetic invariants vanish everywhere while the field stays nonzero.

## 2. Energy and closed paths

The volume is $V=2\pi^2 R^3/120$. The energy density and Poynting vector are

$$
u=\frac{\epsilon_0}{2}(|\mathbf E|^2+|\mathbf C|^2)=\epsilon_0 A^2,
\qquad
\mathbf S=\epsilon_0 c\,\mathbf E\times\mathbf C=-cu X_3.
$$

The energy-flow velocity $\mathbf S/u$ integrates to $q(t)=q(0)\exp(-e_3ct/R)$. This path reaches $-q(0)$ at $T=\pi R/c$. Since $-1\in I^{\ast}$, the projected path closes. The field's oscillation period is also $2\pi/\omega=T$. A path closes earlier exactly when $q(0)\exp(-e_3ct/R)q(0)^{-1}$ belongs to $I^{\ast}$ for some $0<t<T$. Page 26 discusses these exceptional paths.

This establishes indefinitely repeating energy flow in the prescribed, time-independent geometry. It is a mathematical solution of a classical field equation. It supplies no measurement of an individual photon trajectory.

## 3. What the construction selects

**Topology.** On the covering three-sphere the same fields solve the equations, with energy paths closing at $2\pi R/c$. On $\mathbb{RP}^3$ the subgroup $\lbrace 1,-1\rbrace$ alone gives the same return time $\pi R/c$. The three spaces have fundamental groups of orders 1, 2 and 120. Thus even knowing the Maxwell equations and the stated common return time leaves a choice of topology.

**Energy.** The paper sets the scale using the electron mass $m_e$ and the fine-structure constant $\alpha$. It chooses

$$
E_{\ast}=\frac{120m_e c^2}{\alpha\pi^2},\qquad
R=\frac{2\hbar c}{E_{\ast}},\qquad
E_n=E_{\ast}\frac{n}{n-1},\qquad n=2,3,\ldots
$$

The spatial integral is $\mathcal E=\epsilon_0 A^2 V$. Choosing $A=\sqrt{E_n/(\epsilon_0 V)}$ gives precisely the energy $E_n$ specified on page 1. Every positive real energy can be obtained in this way. Scaling both fields by $k>0$ preserves all four equations, nullness and the period, while multiplying the energy by $k^2$. The integer rule therefore needs independent justification as a physical selection rule. The page 2 table also allows continuous inputs.

## 4. The gravitational source test

Page 3 introduces a different metric $ds^2=-c^2dt^2+a(t)^2h$, with $h$ the unit round quotient metric. It assumes a conserved, homogeneous, isotropic perfect fluid, zero cosmological constant and total energy $\mathcal E(a)=\beta a^2$ for $\beta>0$. With $V(a)=\pi^2 a^3/60$ the density and pressure are

$$
u=\frac{60\beta}{\pi^2 a},\qquad
p=-\frac{d\mathcal E}{dV}=-\frac{2}{3}u.
$$

This is the conservation law $d(uV)=-p\,dV$ along the evolving branches, extended continuously to the bounce. Inserting this $u$ into the closed Friedmann equation gives

$$
\dot a^2+c^2=\frac{8\pi G}{3c^2}u a^2=K a,
\qquad K=\frac{160G\beta}{\pi c^2}.
$$

The stated $a(t)=c^2/K+Kt^2/4$ satisfies this constraint and $\ddot a=K/2$, consistent with the acceleration equation $\ddot a/a=-4\pi G(u+3p)/(3c^2)$. The calculation depends on the assumed energy law.

**Test the proposed source.** In four spacetime dimensions the classical Maxwell tensor is traceless. In a local orthonormal frame its energy density is $u$ and its spatial components are

$$
T^{ij}=u\delta^{ij}-\epsilon_0(E_i E_j+C_i C_j).
$$

Summing the three diagonal entries gives $3u-2u=u$, so the spacetime trace is $-u+u=0$. For the field of §1 the spatial stress is $\operatorname{diag}(0,0,u)$ and the flux is nonzero. This already prevents identifying it with a comoving isotropic fluid. Averaging classical Maxwell stresses in a common local frame preserves zero trace. If that average is isotropic it has $p=u/3$.

The page 3 fluid has trace $-u+3p=-3u$, nonzero at every positive density. **A classical Maxwell field alone cannot provide that stress tensor.** This excludes one proposed identification. A separate fluid or modified dynamics would require its own physical justification. The fixed-metric Maxwell solution in §1 remains valid.
