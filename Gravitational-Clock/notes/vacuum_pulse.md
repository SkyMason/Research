# A single bounded pulse reflects the entire incoming vacuum

In (C.21) of [arXiv:2611.34924v4](https://arxiv.org/pdf/2611.34924v4) projections tested on increasing numbers of oscillators converge **strongly** to the full vacuum projection. A rank-one operator in this closure need not belong to the incoming norm algebra. Here a different construction gives the full vacuum reflection from a single time pulse, provided the bounded generator with the specified Weyl pairing is admitted. It does not replace strong convergence in (C.21) by norm convergence.

Use the centered modes, finite restrictions, Gaussian pairing and notation of [the sequence test](sequence_trace.md). Every classical symbol constructed here is bounded and smooth. The quantum generator on $K_A$ has norm one in the vacuum example. Each finite restriction of the symbol is a finite sum of Schwartz cylinders, yielding a self-adjoint contraction whose cube equals itself. In the vacuum example its strong limit is fixed by the finite occupation pairings (T6).

## 1. Two elementary exchanges

Fix the odd integer $m=81$. In one oscillator write

$$
 \begin{split}
 X&=|m\rangle\langle0|+|0\rangle\langle m|,\qquad
 Y=i(|m\rangle\langle0|-|0\rangle\langle m|),\\
 G&=P_0+P_m,\quad X^2=Y^2=G,\qquad XY+YX=0 .
 \end{split}                                                        \tag{V1}
$$

The two real symbols for $X,Y$ vanish at zero. By (C.20a) and the Hermite calculation in (T4), their absolute values are bounded by

$$
           c_m=\frac{4 e^{-m/2}m^{m/2}}{\sqrt{m!}}
               \le \frac4{(2\pi m)^{1/4}}<0.843                      \tag{V2}
$$

using the lower Stirling bound. The symbol of $G$ vanishes at zero by parity. The three operators all have norm one.

On an ordered, nonempty finite block $D$ of radiation sites, let $X_D$ be the tensor product of $X$ on its sites. Use $Y$ on the first site and $X$ on the others for $Y_D$. Let $G_D$ be the product of the $G$ projections. The same identities (V1) hold. Omitting any one of the sites when restricting the symbol to a smaller phase space kills all three terms. The first two symbols have sup norm at most $c_m^{|D|}$.

## 2. A projection realized by squaring

Consider mutually orthogonal diagonal projections $E_i$ indexed by $i\ge1$, each on a finite list of sites with identity elsewhere. Each is to have a symbol given by a finite linear combination of products of constants and single-site real Schwartz functions. Suppose that **every** finite restriction at centered zeros gives mutually orthogonal projections, allowing zero. We assume no convergence in operator norm. Examples include the first-event projections (T3). Write $P=\sum_i E_i$ strongly.

**Proposition.** There exist two real symbols with self-adjoint Weyl generators $H,K$ satisfying

$$
                H^2=K^2=P,\qquad HK+KH=0,\qquad H^3=H,\quad K^3=K .
                                                                    \tag{V3}
$$

Here $K$ denotes the second generator. No assumptions on the growth of the sizes of the finite lists are needed. For the separate assertion of strong convergence under restriction suppose also that on each finite occupation string outside $P$ all restricted rows vanish eventually, simultaneously.

**Construction.** For each $i$ use infinitely many blocks $D_{i,r}$, $r\ge1$. They can all be disjoint. Each avoids the sites of $E_i$, though it may be used by some other $E_j$. In the constant radial channel choose the blocks one at a time, for example in order of increasing $i+r$ with any fixed tie order. At step $(i,r)$ the earlier blocks in that row and the sites of $E_i$ are finite. Require $D_{i,r}$ to avoid them and all previously chosen blocks. Set

$$
  H=\sum_{i,r} E_i\left[\prod_{s<r}(I-G_{D_{i,s}})\right]X_{D_{i,r}},
  \qquad
  K=\sum_{i,r} E_i\left[\prod_{s<r}(I-G_{D_{i,s}})\right]Y_{D_{i,r}} .
                                                                    \tag{V4}
$$

Every summand is supported on both sides by

$$
          E_i\left[\prod_{s<r}(I-G_{D_{i,s}})\right]G_{D_{i,r}} .
                                                                    \tag{V5}
$$

These are orthogonal because either the row projections are orthogonal or the first successful blocks differ. In particular we never commute an exchange through the events of other rows. On a finite occupation string in $E_i$, all sufficiently late blocks of that row are in the vacuum, so some first block succeeds. Thus the sum of (V5) is $P$. Equations (V1) and (V3) now follow on each orthogonal summand, and the series converge strongly.

Use ordinary symbol multiplication within each summand in (V4), since the factors have disjoint sites. The part preceding the final exchange is a fixed finite sum of products before the size of the current block is chosen. By (V2) and [the derivative and flow estimates](tagged_chart.md) choose the block large enough for both classical summands at step $n$ and all their derivatives through order $n+M$ to be smaller than $\gamma 2^{-n}$ in the stated norms. The summands involving products of earlier $G$ symbols need no smallness until multiplied by the current exchange. Both symbols are bounded and smooth with bounded derivatives. For each prescribed $M$ the low derivatives and the symbols can thus be as small as desired.

On restricting to a finite set, only finitely many exchanges survive. The projections of earlier blocks in each row become either zero or their original operators. The restricted $E_i$ are orthogonal projections by assumption, so the same support argument gives self-adjoint contractions with cube themselves. On a finite occupation string in $E_i$, the relevant row and its first successful block stabilize. The action is exact once those sites and all earlier blocks of the row are included.

For a string outside $P$ a further point about restrictions is needed. In general, projections supported off a vector before restriction can include it after omitted coordinates are set to zero. We require here that **on each finite occupation string outside $P$, all restricted rows vanish eventually, simultaneously**. This holds in both applications below. Under this additional condition the finite operators converge strongly on the entire space. Equivalently one can work first with the unrestricted sum in (V4) and the Gaussian pairing. Uniform absolute convergence of the symbols permits integration term by term. Each term uses only a finite number of modes, so (T6) follows directly with no additional condition. This is enough for (V3) even for families without the stabilization property.

## 3. The vacuum reflection

Enumerate all pairs $(j,l)$ with $j\ge1$, $l\ge0$. At this pair use the event

$$
                         N_j\in\{2l+1,2l+2\}
$$

and take its first-event projection $E_i$ as in (T3). At any one site the earlier tested intervals are disjoint. A product of their complements is the identity minus the sum of the tested interval projections. On the site of the current interval, multiply the projections first, leaving just the current interval. Taking the Weyl symbol **after** this reduction ensures that omitting a site removes its tests by (T2). The first-event projections retain orthogonality and all vanish on the vacuum in every restriction. Every other finite string triggers some first event. Thus

$$
             P=I-|\Omega_A\rangle\langle\Omega_A|,\qquad
             e^{i\pi H}=2|\Omega_A\rangle\langle\Omega_A|-I .       \tag{V6}
$$

Each mode, including the corner modes, can be tested in this enumeration. No nonconstant angular identification coordinate is used as the auxiliary exchange. Its appearance in a finite event is by a Schwartz function or its complement, with the smooth extension described in the chart argument.

Consequently an incoming norm algebra on $K_A$ containing the one pulse in (V6) and the finite cylinders contains **every compact operator on $K_A$**. Indeed it contains the vacuum projection. Its products on the two sides by the finite cylinders and their linear combinations give rank-one maps on a dense set by (C.19)–(C.21). For instance finite occupation vectors can each be obtained by finite-site matrix units acting on the vacuum. The closure in operator norm contains the rank-one maps for arbitrary vectors and then all compacts.

This is consistent with the [obstruction for uniformly integrable symbols](detectors.md). A single generator $H$ here is noncompact. Its bounded ordinary symbol is not the Weyl symbol of its square or of its pulse. In particular (V6) uses the spectral exponential of $H$. The ordinary exponential of the classical function would be a different prescription.

## 4. Reading an event by return probabilities

For any probability density matrix $\rho$, put $p=\operatorname{Tr}\rho P$, $x=\operatorname{Tr}\rho H$, $y=\operatorname{Tr}\rho K$. Since every real unit linear combination of $H,K$ has square $P$, its absolute expectation is at most $p$. Hence $x^2+y^2\le p^2$. At strength $\pi/2$ the return probabilities are

$$
              (1-p)^2+x^2,\qquad (1-p)^2+y^2 .                     \tag{V7}
$$

Their sum is at most $2(1-p)^2+p^2\le2-p$ and at least $2(1-p)^2$. In particular a loss of weight to $P$ bounded below on one subsequence and negligible on another can be detected by one of two fixed pulses. No assumption on coherences is used.

For example, take the $E_i$ from the even indices in (T3) and (T7) of the sequence proof, retaining the earlier tests at both parities in defining each $E_i$. On each finite string, at most finitely many events can be true even under omissions, because events on a vacuum block always vanish and the mode sets are disjoint. In the alternative case of disjoint intervals on one oscillator the same statement holds. Hence the stabilization property in §2 holds here. In (T7) one can now omit the last requirement about the auxiliary block. The projection $P$ has probability at least $\beta-4e$ on the even subsequence and at most $2e$ on the odd one. The upper and lower bounds on the sum in (V7) separate these subsequences. In this version one chooses **all events first**, and the exchange blocks may use sites of other events.

## 5. Implications and limits

For a growing sequence of normalized finite cuts in the incoming sector, any one fixed compact operator has vanishing expectation by (T10). If a normalized limit matched a faithful state on the compressed algebra containing a nonzero compressed vacuum projection, this would contradict faithfulness. If the window kills the vacuum but contains another incoming vector, a compact rank-one projection on that vector gives the same obstruction when arbitrary norm limits in the incoming algebra are tested. The sequence result in (T1)–(T10) needs no faithfulness. The [one-parameter construction](normal_curve.md) can even be chosen independently of the sequence.

The existence of (V6) on $K_A$ under the bounded Weyl pairing does not assert a rank-one projection on $H_\omega$. Even a representation of the same pulse on a larger space can have additional components there. The scope of the closed matching rule, survival in the actual clock, and the possible multiplicity of the larger area sectors remain separate issues.
