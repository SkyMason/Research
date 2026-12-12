# Four ultraviolet and cap papers checked against v4

The comparison target is Chandrasekaran, [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), especially (4.14)–(4.19), (5.5)–(5.7), (5.48c) and Appendix D.3. The four papers below are identified by their Zenodo DOIs. Equation numbers in the first and fourth papers refer to an earlier version of the proposal. The checks below concern the indicated mathematical arguments. They do not certify all numerical results or all cited existence theorems.

**Conclusion.** None of the four settles (5.48c). They distinguish three different questions. The linearized clock can lose its spectral windows. The positive radiative cost can have a finite count in a different representation. The cap can carry tangent directions invisible to the incoming radiation. None of these statements identifies a nonzero spectral window of the interacting (5.5) or bounds the rank of its projector on the full GNS space.

## 1. [Ultraviolet obstructions to gravitational clocks](https://doi.org/10.5281/zenodo.24563185)

**Local obstruction.** In §§2, 4–5, $x=vz$ is a linear chiral field pinned at both ends. The test $e_\psi=\sqrt v\,\psi'-\psi/\sqrt v$ gives $y(e_\psi)=-x(\psi'')/2$ by integration by parts, and $\int\psi''=0$ removes the ambiguity in the sign-kernel bracket. For a rescaled bump and its derivative the commutator before normalization is of order $r^{-2}$ and the product of the two test norms is of order $r^{-1}$. The normalized commutator thus has magnitude at least $c/r$. The covariance determinant bound then gives the Gaussian disk-probability estimate in Theorem A. For Proposition 5.1, disjoint test pairs and the two-variance inequality give a divergent sum of second moments in the unregulated form (24). An arbitrarily short interior bump already gives divergence of the supremum. These checks depend on the assumed smeared commutator. The probability argument uses Gaussianity, while the positive second-moment argument does not.

**Ordering.** In Theorem B the finite positive quadratic operator has ground value one quarter the trace norm of $M^{1/2}\eta M^{1/2}$ in doubled coordinates. The comparison with its number block costs $O(K^{7/4})$ since the pair matrix has trace norm $O(K^{3/2})$ and the square-root Hilbert–Schmidt comparison takes its square root. This is smaller than the $K^2$ Weyl constant. The resulting escape is a legitimate spectral lower bound in those pinned linear modes. Theorem D concerns a different form (26). Its two-particle coefficients proportional to $1/(\sqrt{nm}(n+m))$ have a normalization of order $1/\log K$. The number cost tends to zero, while the common cap contraction stays nonzero. Using pairs above the support of a fixed polynomial state makes the low-high contractions vanish, so the cancellation and the nonclosability conclusion apply to that Wick prescription. Neither the normal subtraction nor this Wick prescription is the positive ordered square in v4.

**Nonlinear step.** Proposition 8.1 explicitly requires a lower estimate (H) on expected commutators at shrinking scales. The implication by packing disjoint test pairs is sound. Smooth classical Poisson brackets do not establish (H) for Weyl-quantized nonlinear functions on an actual common or weak form domain. In particular an empty incoming space would itself have finite rank.

## 2. [Diagonalization of the null-cone radiation cost](https://doi.org/10.5281/zenodo.24905601)

This paper treats the pinned real Hilbert phase space of §9 of the first paper. Its all-radial implementability argument in §§3–5 does not interchange the angular limit with a fixed radial matrix estimate. Write the block form as $d+\lambda_j c$ with $\lambda_j=(j-1)(j+2)/2$. The nonoscillating term in its synthesis is $b(v)=v-2\epsilon$. The chosen test $u_n$ annihilates this term in $c(u_n,\cdot)$, leaving radial coefficients $O(r^{-3/2})$ by integration by parts. This is why the test is in the operator domain. Without that cancellation a general finite-support vector need only be in the form domain. In their notation

$$
 C_{qp}-B_p=-\tfrac12\int_\epsilon^1 v^{-2}
      \sin(2k_n(v-\epsilon))\,dv+O(k_n^{-2})
     =\frac{1-\epsilon^{-2}}{4k_n}+O(k_n^{-2}).
$$

Hence their $n^2R_n$ has the asserted nonzero negative limit. Exact form congruence implies $\langle Hx,SS^*Jx\rangle=0$ on $D(H)$. Applying this to copies of a fixed test in distinct harmonics contradicts compactness of $SS^*-I$ and therefore Shale implementability. Angular mixing of $S$ is allowed.

In §6 the weighted synthesis $TD^{-1/2}$ is Hilbert–Schmidt by $\sum n^{-2}<\infty$. This gives the relative Hilbert–Schmidt pairing and the fixed-block gap needed by the cited positive-form theorem. The statement invokes that theorem. It need not interpret the unweighted infinite pair matrix as an operator on all finite-support vectors. For §7 the product-vacuum overlap decays at least geometrically over new blocks, so the pure block restrictions cannot be represented by one vector in the original Fock space. The conclusion concerns the specified algebraic angular direct sum. It does not imply a physical spectrum for the gravitational clock.

### Two concrete cautions about the modes

* In (31) of the first paper the tensor harmonics have unit norm squared in $d\Omega$. In v4 (D.39) the measure is $d\Omega/(4\pi)$. At fixed metric variation the coefficient $h_I$ for v4 is smaller by $\sqrt{4\pi}$, so the bracket coefficient for $x_I=vh_I$ is smaller by $4\pi$. The divergence identity for tensor harmonics alone does not fix a common normalization of vector and tensor harmonics. Transfer of numerical frequency or counting constants requires applying the same convention to the quadratic cost.
* Matching radial variance orders alone does not identify the two Fock constructions. At a fixed round background, put $D=(1-\epsilon)/2$, $t=v-\epsilon$ and $b_0=8\pi G_N/(\epsilon^2\rho_S^2)$. The linearized reflected reconstruction gives

$$
 x(t)=v z_R(v)=\frac{\epsilon}{2}(Q(0)+Q(t))
              +\int_0^t(Q-\epsilon b_0P)\,dr .
$$

This follows from the ordinary wave equation for $vZ$ in (A.44), also derived in [the cosine calculation](quadrature.md), (7). For normalized cosine coefficients on $[0,D]$, pinning at $t=0,2D$ gives $Q_0=-\sqrt2\sum_{n\ge1}Q_n$ and $P_0=Q_0/(\epsilon b_0)$. Take $Q_n=1/(n H_M)$ for $1\le n\le M$, zero above, $H_M=\sum_{n=1}^M1/n$, and $P_n=Q_n/(\epsilon b_0)$ for all $n$. Then

$$
 x(t)=\frac{\epsilon}{\sqrt{2D}}\sum_{n=1}^M
            Q_n\big(\cos(\pi nt/D)-1\big).
$$

In the pinned chiral norm the squared displacement is proportional to $\sum nQ_n^2=1/H_M\to0$. With the widths used near (4.19), the nonconstant cosine and momentum components also tend to zero in the incoming displacement norm, but the two zero-mode entries remain a fixed nonzero pair. Thus in the incoming representation **retaining the zero mode**, these Weyl translations converge strongly to a nontrivial displacement. In the pinned representation they converge strongly to identity. A unitary identification intertwining these translations cannot hold. Fixed positive normalization factors and a fixed angular profile of unit norm do not change the argument. A reduction that first removes or quotients the zero mode is a different comparison. This observation does not invalidate the classical pinned estimate in (D.42c).

## 3. [Limits of control of gravitational degrees of freedom](https://doi.org/10.5281/zenodo.24890886)

The local construction assumes H1–H3, including the constraint solver, common smooth development and cut conventions. In §3 the axial divergence is $(C_r'+2C_r/r-2E_r/r^2)X_A=0$ and the trace vanishes. Rescaling the compact tensor into disjoint shells preserves its squared norm and multiplies its gradient energy by $a_j^{-2}$. The TT first variation solves the free wave equation and remains inside $r\le t+1/8$, separated from the incoming sheet $r=t+1/4$. This makes the incoming differential zero, while the cap pairing in (4a) has full rank $2n$. In (7a) the quadratic curvature integral on compact TT tensors is $-\|\partial h\|_2^2/4$, with the factor $1/4$ from the second Taylor coefficient. The area identity in (10) cancels the linear density term at fixed total area. A second-order change in the shear therefore gives at most fourth-order clock excess, enough to exclude $m_H\le K(\Delta T)^\alpha$ for $\alpha>1/2$.

These statements concern differentials for each fixed finite family. They do not produce exact equality of incoming data at finite amplitude, uniform neighborhoods as $n$ grows, or quantum states in a clock window. They rule out extending the same coercivity estimate to a variable cap by radiation data alone. The fixed-cap scope of (D.42c) is expressly retained.

## 4. [Records without a gravitational clock](https://doi.org/10.5281/zenodo.24706813)

In the cost vacuum, Proposition 2.1 factors the linear readout through $Ax=x/v-2v^{-2}\int_\epsilon^v x$. Integrating against $F_\psi=-v\psi''/2+\psi'-\psi/v$ gives $-x(\psi'')/2$. The two weighted quadrature sums of (2.4) then bound the variance by Cauchy–Schwarz. For Theorem 3.1 there are order $k^3$ cells, with $sQ$ cost $O(k)$ each at fixed signal amplitude. The sign errors need no independence by Markov's inequality for their count. Projection of a pure codeword with tail probability $\le(\delta/2)^2$ changes the trace distance by at most $\delta/2$. These steps justify the lower coding exponent at $k\asymp(sQ_*)^{1/4}$. The upper bound uses the cost-space count of the first paper. This is an asymptotic resource count in its prescribed representation. The later free-curvature modular comparison concerns a different algebra. For example the fourth axial derivative of $-1/(4\pi|z|)$ at separation $d$ is $-6/(\pi d^5)$, giving the nonzero separated term of (5.2) with the stated TT bracket. Neither the record projection nor the free modular generator is identified with (5.7).
