# What reflection fixes at the midpoint

Take [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), fixed positive area $A$, $G_N,\hbar>0$ and $0<\epsilon<1$. Put $D=(1-\epsilon)/2$, $v_*=\epsilon+D$, $s_A=A/(4G_N\hbar)$. Write $R$ for reversal of **all** odd radial cosines, positions and momenta in both polarizations. It is a unitary involution of the centered incoming Fock space. Use real harmonics orthonormal for $d\Omega$ and cosines orthonormal on $[0,D]$.

**Exact result.** At every ordinary cosine and harmonic cutoff, as a matrix on finite Hermites, the integrated first velocity $A_y=\int_\epsilon^{v_*}\partial_v\widehat z_R^1(v,y)\,dv$ satisfies

$$
 A_y-RA_yR
    =\widehat Q^1(D,y)-\widehat Q^1(0,y)
    =-2\sqrt{2/D}\sum_{\substack{n\le N\\n\ {\rm odd}}}
                   \sum_{\ell_i\le L}Y_i(y)\widehat q^1_{ni}.
$$

The subscript $R$ on $z_R$ denotes the right profile. On the initial diagonal the transformation reverses $0\le r\le D$. In the subtriangle $l\ge D$, the map $(r,l)\mapsto(l-D,r+D)$ preserves the nonlinear equation (A.44) and fixes $(0,D)$. The value of the first position there cancels in the difference. The remaining diagonal values are linear. Finite Weyl covariance gives the matrix identity with no Moyal expansion. See [the derivation and domain tests](notes/midpoint_parity.md).

## One fixed angular harmonic already poses a problem

For a centered vacuum ket and the bra obtained by adding one first-polarization quantum at $(n,i)$ with $n$ odd, the two parities are opposite. The matrix of $A_y$ is therefore half the right side. After angular smearing with $\phi$, put $\beta=\int\overline\phi Y_i\,d\Omega\ne0$. For every fixed included index the result is independent of all other cutoffs and of the regular corner,

$$
                  -\frac{\beta}{\sqrt{D s_A n}} .
$$

These amplitudes cannot belong to any Hilbert-space vector. Their squared sum through $N$ is $|\beta|^2\log N/(2Ds_A)+O(1)$. A finite first square in (4.16) would supply exactly such a vector **if** it kept the half-interval matrices. The [continuum calculation](notes/parity_continuum.md) quantifies the loss required, gives a displacement test, and identifies the two traces that would suffice. A limit only on smooth interior tests can miss both traces. There is a separate [test using derivatives of products of source unitaries](notes/parity_source.md). It needs no derivative on the displaced input, but does need the stated insertion identities and limits.

The first-square problem applies to a single ket. A domain could exclude that ket. For a pointwise limit of the local resolvents preserving the exact spectator modes, the same calculation is much more restrictive. At a fixed angle those modes have dense span. The limit must be multiplication in the corner, with identity on radiation. **Any nonzero resolvent then admits a corner-restricted vacuum.** Retaining the specified amplitudes on that vector is impossible. See [§2](notes/parity_continuum.md#2-testing-a-resolvent-on-one-late-cut) for the domain, measurability and mask qualifications.

## What this means for spectral projections

| Hypotheses in addition to the finite matrix identity | Consequence |
|---|---|
| The measured identity on the tested inputs, regular corner weights, uncapped form $U$ | Low projections of $U+RUR$ tend strongly to zero. The projection onto the intersection of the two low spaces does too. A surviving $U$ projection forces exponentially large reflected cost. |
| The indicated measured pairings, ordinary harmonics, a bounded-cost sequence with nonzero weak limit | The normalized odd one-particle test loses its local weight through all focus levels $o((L+1)^2\log(N+1))$ in angular mean. See [the angular estimate](notes/parity_transfer.md). |
| A specific smooth dual basis, the original Gaussian and the tested graph and tensor actions | Every finite uncapped window escapes along selected ranks for any radial schedule $N\ge1$. The angular basis change can be arbitrarily small in operator norm. See [the construction](notes/angular_thermal.md). |

A large cost of a reflected state need not give a lower bound on its norm outside a window. A dual-basis result does not establish the same conclusion for usual orthogonal projections. The order of the focusing cap and mode limits also matters. Even a zero incoming space leaves open the rest of $H_\omega$ in (5.6).

## A separate source-algebra test

[Small shifts](notes/small_shifts.md) constructs smooth classical histories using only radial-zero momenta of the second polarization. Translations approaching the identity in the incoming one-particle norm shift a locally finite sum by exactly one. Under (4.2) and the linear Gaussian rules, admitting this history forces mutually orthogonal copies of the incoming space. A bounded cosine of the sum has generator norm at most one at every finite cutoff. The ordinary pulse unitaries converge weakly to $J_0(t)I$, a strict contraction at every nonzero strength. A smooth path through the constant source tests whether classical differentiation commutes with quantization.

If uncountably many of the orthogonal outputs have **any** component in the clock domain closure, one finite window must be nonseparable. The source rules alone do not show that the clock detects those outputs. The [Lean proofs](formal/README.md#shifts-and-columns) check the separation, countability and Hilbert-space arguments independently of the analytic hypotheses.

## Independent finite controls

In [the check script](checks/check_midpoint.py) a nonconstant geodesic in the target runs through both coordinates,

$$
            (z^1,z^2)=(\log\cosh u,\tanh u).
$$

It has unit speed in $u$ by (4.15c) and zero covariant acceleration. For $w=1-r-l$, (A.44) reduces to $(wu)_{rl}=0$. Write $h(r)=u(r,2D-r)$ and $k(r)=(\partial_r+\partial_l)u(r,2D-r)$. On the right profile at $v=\epsilon+x$,

$$
 u(0,2D-x)=\frac{1}{\epsilon+x}
 \left(\frac{\epsilon}2(h(0)+h(x))+
             \int_0^x(h(r)-\epsilon k(r)/2)\,dr\right).
$$

Indeed $(wu)_l$ on the diagonal equals $(\epsilon k-2h-\epsilon h')/2$. Integrate from $2D$ to $2D-x$ along $r=0$ using its independence of $r$. The check integrates both component velocities numerically and compares the reflected differences to the initial positions. This special smooth family is a check on the geometry. The general nonlinear proof does not assume geodesic data. The script also tests finite cosine signs, coherent-state normalization, dyadic sums, the shift construction and the spectator sampling estimate.

Run `python3 -I checks/check_midpoint.py` or the complete [offline suite](README.md#reproduce).
