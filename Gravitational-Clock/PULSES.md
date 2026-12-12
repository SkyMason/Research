# Two probability tests for a finite clock window

[Equation (5.48c)](https://arxiv.org/pdf/2611.34924v4#page=53) concerns every preparation in the chosen representation. The proof would have to cover states reached by area-changing insertions as well as the incoming Gaussian sector. There are two questions we can now separate using bounded measurements.

1. Can one translation of a radiation mode have a normalizable eigenvector in the **full** representation?
2. Does an incoming state retain **any** probability at finite clock readings after (C.14)?

The first test constrains the rank if the physical clock respects that translation. The second measures survival on a given family of ordered operators. The mathematical tests are proved below. Their outcomes for the specified nonlinear theory are still unknown.

## Testing the translation across all preparations

Add a constant to the second polarization of the incoming metric data. The hyperbolic target metric and all derivatives in (4.16) are unchanged. At finite resolution the translation acts on a single canonical position $q$. Suppose the same translation preserves the physical clock window. If that window were finite dimensional and nonzero, it would contain an eigenvector of the translation.

[The one-pulse theorem](notes/one_pulse.md) shows what this would cost. Use a set of normalized preparations whose linear span is dense in $H_\omega$. Assume each one's return probabilities under integer repetitions of the translation are the limits of the ordinary oscillator probabilities at increasing resolutions. An eigenvector would imply there is **one preparation and one fixed bounded real analytic function $f(q)$** for which

$$
          |\langle\psi_j,e^{i\tau f(q_j)}\psi_j\rangle|^2
$$

fails to converge as the resolution $j$ increases. The same pulse works at every $0<|\tau|\le\pi/2$. Its frequency support can be arbitrarily narrow. No unbounded source derivative is used. The [two-input proof](notes/pulse_tightness.md) also shows how convergence of return probabilities can ensure that the probability in any fixed finite set of oscillators remains concentrated in a bounded region, to any prescribed accuracy.

Thus with the translation symmetry and the indicated convergence on all those preparations, **the only possible finite rank is zero**. The case of rank zero makes the normalizing denominator in (5.48a) vanish. The prediction of a positive denominator cannot serve as a proof of survival.

There are two real limitations.

* Invariance of the full spectral projection needs a proof on the chosen domain. Section 5 of the one-pulse theorem gives an alternative test involving only bounded filters in matrix elements.
* The entire pulse used in the proof need not decay in position. The finite Schwartz sources in (C.19) and the matching of specific dressed insertions in (F.8d) are weaker than a demonstration of all the required limits. In [a comparison with two areas](notes/one_pulse.md#6-why-even-a-pure-limiting-representation-can-fail-the-pulse-test), every fixed word in Weyl and compact insertions and the additional preparation converges. The limit is pure with a rank-one clock window. One explicit extra pulse has return probabilities approaching zero and one on two subsequences. The construction changes the dynamics and the focus.

## Measuring survival as the cap rises

Take $D_j$ to be the physical clock at integer focusing cap $j$ in (C.12), **after** specifying its mode limit. For a unit incoming vector $\phi$ let $\delta$ be the part of its probability outside $\mathcal M$, the closure of the domain of (5.5). For each bounded scalar sequence write $\operatorname{osc}$ for the limiting diameter of its tails. Then

$$
        \delta=\max_f\operatorname{osc}_j
                 \langle\phi,f(D_j)\phi\rangle .
$$

[The spectral theorem and construction](notes/spectral_pulses.md) use functions $0\le f\le1$ with arbitrarily small fixed bandwidth. Their derivatives of order $m\ge1$ decay faster than $|x|^{-m}$. One function attains the maximum simultaneously for every incoming vector. It can depend on the capped family. The note also gives a return-probability test using one mode, with an exact formula at two readout ports and quantitative bounds at one. These use spectral operations on the actual capped clock. Applying a function to the classical clock first and Weyl quantizing the result is a separate calculation, treated in §6.

When $\delta<1$, there is a finite reading with positive probability. With the incoming [symmetry test](formal/README.md) this gives infinitely many orthogonal accepted states. With [local density dependence](CORNER.md) it suffices to test the Gaussian vacuum. Complete loss there still leaves the other sectors of $H_\omega$ to analyze.

## Can we prescribe the probe in advance?

[One slowly varying probe](notes/countable_detector.md) does the job for commuting capped operators if the oscillation is calculated **inside** their joint spectral representation. In the local density class one can instead use it on a countable sequence of nearly round, deterministic corners. The limiting procedure in §2 of that note uses ordinary normalized preparations concentrating at each selected corner before removing the cap.

Taking a countable list of probes and testing each for ordinary strong convergence can miss complete loss. Sections 3–4 give two examples that work along every real cap. One preserves locality in the corner density, including a finite terminal focus at each density. The other defeats even an arbitrary prescribed countable list of bounded Borel probes. Both use different fields from the nonlinear reconstruction.

The [finite checks](checks/check_pulses.py) cover the translation bounds, probability identities, the shrinking momentum interval in the two-area example, the order of projection and spectral operations, and the finite-threshold inequalities.
