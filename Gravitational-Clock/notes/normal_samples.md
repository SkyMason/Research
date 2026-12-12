# A countable continuity test for normalized returns

The [Borel test](normal_curve.md) uses only a regularity class of a scalar function on a full interval. This note trades that weak regularity for **continuity at zero**, or just convergence to one on an explicit sequence of source parameters. The new test gives a quantitative bound on the probability missed by finite-rank projections and on the ranks of weighted cut states. It has a different hypothesis from pointwise convergence of probabilities in a sequence of states.

## 1. A single entire shape family

Work on the countable centered Gaussian Fock space $\mathcal K$ of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4), §4.3. Use the normalization, radiation auxiliary pool and smooth chart assumptions in [vacuum_pulse.md](vacuum_pulse.md) and [normal_curve.md](normal_curve.md). Let $P_{l,n}$ denote level $n$ at site $l$. Let $R_d$ be the projection onto occupation strings with levels at most $2d$ on the first $d$ sites and the vacuum on all remaining sites. Then

$$
       \operatorname{rank}R_d=(2d+1)^d,\qquad R_d\uparrow I .
 \tag{CT1}
$$

Write $P_d=I-R_d$.

For each $d\ge1$ enumerate the following elementary events once each in any fixed order,

$$
       P_{l,2a-1}+P_{l,2a},\qquad
       l,a\ge1,\quad l>d\ \text{or}\ a>d .
$$

With this enumeration $F_i$ use $E_i=F_i\prod_{k<i}(I-F_k)$, reducing products on any repeated site by orthogonality before taking symbols. The $E_i$ are disjoint projections and sum strongly to $P_d$. For each $E_i$ use the pair of self-adjoint exchanges of [normal_curve.md](normal_curve.md), §2. Briefly, on successive finite blocks of fresh auxiliary sites outside the support of the event, use the first block on which each occupation is either $0$ or $81$. Exchange these levels on all its sites. For the second choice insert phases $i,-i$ on opposite directions of the exchange at the first site. A first such block always exists on a finite occupation string. The two choices square to the first-success projection there and anticommute. Orthogonal sums over the blocks and events give two self-adjoint contractions $J_{2d-1},J_{2d}$ such that

$$
   J_{2d-1}^2=J_{2d}^2=P_d,\qquad
   J_{2d-1}J_{2d}+J_{2d}J_{2d-1}=0.
 \tag{CT2}
$$

No commutation for distinct $d$ is needed.

Take integers $m_j=2^{j^2}$ for $j\ge1$ and define

$$
 \begin{split}
    a_j(t)&=\frac{\sin(m_j\pi t)}{m_j\sin(\pi t)},\qquad
    w_j(t)=a_j(t)^2-a_{j+1}(t)^2,\\
    L(t)&=\sum_{j\ge1} w_j(t)J_j,\qquad
    U(t)=e^{i\pi L(t)/2},\qquad t_j=1/m_{j+1}.
 \end{split}
 \tag{CT3}
$$

The removable quotients are entire by the finite geometric sum formula. On the real line $a_j^2\le1$ and $a_{j+1}^2\le a_j^2$ by $m_j\mid m_{j+1}$ and $|\sin(kx)|\le k|\sin x|$ for integers $k\ge1$. Thus $w_j\ge0$ with $\sum_j w_j\le1$. The series for each real $t$ converges in norm to a self-adjoint contraction. At integer $t$ all weights vanish, in particular $U(0)=I$.

These are genuine shape controls of a bounded generator, with the following prescription. Give each exchange symbol the weight $w_j(t)$ and sum over all events, indices and blocks. Enumerate the trial blocks so that at each step all predecessors within the same event have been chosen, for example by increasing sum of the three indices with a fixed tie order, using the same trial for both members in (CT2). The head of each new term is a finite event and finitely many earlier failures on this event. All its constants are fixed at that step. The remaining exchange symbol has bound $0.843^b$ on $b$ fresh sites with fixed-order derivative losses at most polynomial in $b$, by (V2) of the vacuum construction and [the chart bounds](tagged_chart.md). Since the two weights have finite suprema on each complex disk, choose the block at step $n$ so large that the combined bounds through order $n$ on $|t|\le n$ are at most $2^{-n}$, including the chart estimates for smooth output and one more derivative for the Hamiltonian vector fields. The same bounds can be imposed for the real line and centered omissions. Thus the scalar symbol is bounded, smooth with the angular extension and complete real flow in those charts, and entire in this parameter in every indicated symbol norm. The physical time variable of (C.7) is separate. One can use a profile of integral $\pi\hbar/2$ at fixed $t$.

Every omitted site sends its elementary pair to zero at the symbol level, and any omitted trial site kills its exchange and its success projection. These statements follow from the odd exchange and the vacuum and level-$81$ symbols at zero. The first-event and first-success projections stay disjoint at every restriction to a finite set $\Lambda$ of modes. Only finitely many trial blocks survive since the auxiliary blocks can all be chosen mutually disjoint. The resulting Weyl operator is $L_\Lambda(t)=\sum_j w_j(t)J_{j,\Lambda}$, with each restricted $J_{j,\Lambda}$ a contraction. For fixed $j$ the action stabilizes on every finite occupation string under arbitrary finite exhaustion. Indeed a first event and a first success stabilize once their sites and their finitely many predecessors are present. Omissions cannot create a true event on a string that had none. Density gives strong convergence of each $J_{j,\Lambda}$. Summability at each fixed $t$ gives strong convergence of $L_\Lambda(t)$ and the pulse exponential. Pairing the uniformly summable classical symbols against finite Gaussian Wigner polynomials identifies the same full generator by (T6) of [sequence_trace.md](sequence_trace.md).

The real family $L(t)$ is strongly continuous. Off the integers the tail from $j$ has norm at most $a_j(t)^2$, locally uniformly tending to zero. At an integer take a fixed vector $u$. All indices $j\ge2d-1$ have operators supported in $P_d$, so their combined output norm is at most $\|P_du\|$. The finitely many earlier weights tend to zero. Use (CT1) and then bounded functional calculus for strong continuity of $U(t)$.

## 2. How much mass escapes

Let $\omega$ be any state on $B(\mathcal K)$, with

$$
  r_d=\omega(R_d),\quad
  \delta=1-\lim_d r_d,\qquad
  p_\omega(t)=|\omega(U(t))|^2 .
$$

Here $\delta$ is precisely the weight missed by finite-rank projections. For each finite-rank projection $F$, $R_d F R_d\to F$ in norm and $R_d F R_d\le R_d$. Thus $1-\delta=\sup_F\omega(F)$. In particular $\delta=0$ is equivalent to normality. The implication to normality follows from

$$
        |\omega(B)-\omega(R_d B R_d)|
             \le2\sqrt{1-r_d},\qquad \|B\|\le1,
$$

by Cauchy–Schwarz and norm closure of the trace-class predual. The converse is monotone convergence for a density matrix.

Define

$$
  \eta_j=1-w_j(t_j),\qquad
  e_d=2\pi\max(\eta_{2d-1},\eta_{2d}),\qquad
  D_d(\omega)=\max_{j=2d-1,2d}\big(1-p_\omega(t_j)\big).
$$

The weights satisfy

$$
       0\le\eta_j\le(\pi^2/3)(m_j/m_{j+1})^2
                        =(\pi^2/3)2^{-4j-2}.
 \tag{CT4}
$$

In fact $a_{j+1}(t_j)=0$, and $a_j(t_j)\ge\sin x/x\ge1-x^2/6$ for $x=\pi m_j/m_{j+1}$. Since the other weights sum to at most $\eta_j$, the norm error in replacing $L(t_j)$ by $J_j$ is at most $2\eta_j$. The exponential error is at most $\pi\eta_j$ by integration of the product with complementary times. The error in the squared return is at most $2\pi\eta_j$.

For $j=2d-1,2d$ the ideal exponential is $R_d+iJ_j$. The two real numbers $\omega(J_j)$ satisfy

$$
                 \omega(J_{2d-1})^2+\omega(J_{2d})^2
                                  \le (1-r_d)^2 .
$$

Indeed every real unit linear combination of the two operators squares to $P_d$, so it lies between $-P_d$ and $P_d$. The smaller of the two ideal squared moduli is at most $r_d^2+(1-r_d)^2/2$ and at least $r_d^2$. This proves

$$
 \boxed{\quad
  2(1-r_d)-\tfrac32(1-r_d)^2-e_d
       \ \le\ D_d(\omega)\ \le\ 1-r_d^2+e_d .
       \quad} \tag{CT5}
$$

In particular $1-r_d\le 2(D_d(\omega)+e_d)$. A singular state killing every compact operator has $\liminf_d D_d\ge1/2$.

**The following three conditions are equivalent.**

1. $\omega$ is a normal state.
2. $p_\omega$ is continuous at zero.
3. $p_\omega(t_j)\to1$.

Normality gives continuity by strong continuity of the real pulse and finite-rank approximation of the density. The second implies the third since $U(0)=I$. The third gives normality by (CT5).

## 3. Families and cuts

For any family of densities $\rho_\alpha$ we obtain the following quantitative tightness test.

$$
   \{\rho_\alpha\}\text{ relatively compact in trace norm}
     \quad\Longleftrightarrow\quad
     \sup_\alpha\big(1-p_{\rho_\alpha}(t_j)\big)\to0 .
 \tag{CT6}
$$

Indeed trace-norm relative compactness implies uniform convergence of $\operatorname{Tr}(\rho_\alpha R_d)$ to one by a finite net. Conversely such uniform convergence permits simultaneous approximation by the finite-dimensional compressions in trace norm using the Cauchy–Schwarz estimate above. Equation (CT5) equates this condition to the right side of (CT6).

For normalized cut states

$$
 \rho_\alpha=Q_\alpha W_\alpha Q_\alpha/\operatorname{Tr}(Q_\alpha W_\alpha),
 \qquad m Q_\alpha\le Q_\alpha W_\alpha Q_\alpha\le M Q_\alpha
$$

on nonzero finite-rank projections with common $0<m\le M$, one obtains an explicit bound even from one pair of samples. Whenever the denominator is positive,

$$
      \operatorname{rank}Q_\alpha
       \le \frac{M}{m}
        \frac{(2d+1)^d}{1-2(D_d(\rho_\alpha)+e_d)} .
 \tag{CT7}
$$

This follows by bounding $\operatorname{Tr}(\rho_\alpha R_d)$ above by
$\|\rho_\alpha\|\operatorname{rank}R_d$. It applies also to a directed net if the measured probabilities have limits at all $t_j$ and those limits tend to one. Choose $d$ first so the limiting denominator has positive margin, then take a sufficiently late tail. An exhausting cut then has finite dimension.

The comparison uses the ambient exponential before compression, as in (C.22). The rank inference is for the space on which the test is applied, with the two-sided weight bounds motivated by (5.39c) and (D.22). A traced-out multiplicity is uncontrolled. A physical use would require identifying these generators and comparing the normalized returns on the relevant cut. A pointwise limit of continuous probabilities need not be continuous at zero. This is why the countable test does not replace the Borel test under mere pointwise sequential convergence. Also the estimates here concern the full ambient generators. Convergence of their finite restrictions on fixed vectors alone does not give (CT5) on moving states with simultaneous source cutoffs.
