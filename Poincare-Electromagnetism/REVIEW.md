# Seven problems in the preprint

Anonymous, *The Intrinsic Geometry of Electromagnetism is the Poincaré Homology Sphere*, Zenodo, 28 November 2026, [10.5281/zenodo.24616012](https://doi.org/10.5281/zenodo.24616012). The Maxwell field, its closed energy paths, and the stress of the page 3 fluid are in [the derivation](DERIVATION.md). This note checks seven further claims on pages 1, 2, 3, 4, 16, 19, 22, and 25. Short quotes are from that preprint under CC BY 4.0.

## Verdicts

| # | Claim | Page | Verdict |
|---|---|---|---|
| 1 | Null source-free field on $S^3/I^*$, frequency $2c/R$ | 1 | Correct, and not new |
| 2 | That space is physical space | 1, 3 | Does not follow |
| 3 | The energies $E_n$ are derived | 1, 2 | The amplitude is chosen |
| 4 | Particle masses from $E(x)=E_*(1+1/x)$ | 2 | One chosen input per mass |
| 5 | Bounce cosmology | 3, 4 | Consistent for the assumed fluid. Not a Maxwell stress |
| 6 | CMB temperature from zeta zeros | 16 | The kelvin number is assigned by definition |
| 7 | A Riemann-hypothesis criterion | 22, 25 | Correct, and classical |

## 1. The field

[Section 1](DERIVATION.md#1-the-field-on-the-quotient) and [section 3](DERIVATION.md#3-what-the-construction-selects) show that the same null solution lives on $S^3$ and on $\mathbb{RP}^3$, and that every positive energy is available by scaling the amplitude. [check_model.py](checks/check_model.py) tests the curl equations, the null stress, and the page 2 scales $E_*$, $R$, $\omega$, and the volume.

Bär (J. Math. Phys. 60, 031501, 2019; [arXiv:1702.02044](https://arxiv.org/abs/1702.02044)) identifies curl eigenvalues on a closed 3-manifold with vacuum electromagnetic frequencies, and computes that spectrum for round spheres and spherical space forms. $S^3/I^*$ is one of those forms. The frame is left-invariant, so the same field exists for every finite left quotient, not only the binary icosahedral group. Kedia, Bialynicki-Birula, Peralta-Salas, and Irvine (Phys. Rev. Lett. 111, 150404, 2013; [arXiv:1302.0342](https://arxiv.org/abs/1302.0342)) build null fields on $S^3$ by a different route. That paper does not select this quotient.

Page 1 sets $E_n=E_*\,n/(n-1)$. The page 2 constants give $\hbar\omega=E_*$, so $E_n/(\hbar\omega)$ is $2$, $3/2$, $4/3$, $5/4$, $6/5$ for $n=2,\ldots,6$. For $n\ge 3$ this is not an integer, and it is not a photon number of this mode. [check_masses.py](checks/check_masses.py) prints the fractions.

## 2. Physical space

A solution that exists on every left quotient does not choose one quotient. The radius fixed by the page 2 constants is $0.46353260$ fm, from the same scale check, not a cosmological radius.

Planck 2013 XXVI ([arXiv:1303.5086](https://arxiv.org/abs/1303.5086)) states, for positive curvature, the dodecahedral limit $R_i>1.0\,\chi_r$. Planck 2015 XVIII ([arXiv:1502.01593](https://arxiv.org/abs/1502.01593)) reports searches for flat toroidal and slab spaces. It does not report that dodecahedral limit. Planck 2018 VI ([arXiv:1807.06209](https://arxiv.org/abs/1807.06209)) reports consistency with spatially flat $\Lambda$CDM. Cornish, Spergel, Starkman, and Komatsu (Phys. Rev. Lett. 92, 201302, 2004; [arXiv:astro-ph/0310233](https://arxiv.org/abs/astro-ph/0310233)) found no matched circles of radius above 25 degrees in WMAP. Luminet, Weeks, Riazuelo, and Lehoucq (Nature 425, 593, 2003; [arXiv:astro-ph/0310253](https://arxiv.org/abs/astro-ph/0310253)) had proposed this topology and $\Omega_0$ about $1.013$.

In the sign used by those Planck papers, a closed universe has $\Omega_K<0$. A testable repair would state that sign, a curvature radius, and the quadrupole and octopole before comparing with data.

## 3. Energies

The source-free equations are linear. [Section 3](DERIVATION.md#3-what-the-construction-selects) shows that $E_n$ is fixed by the choice of amplitude, not by the Maxwell equation. The sequence $n/(n-1)$ is an extra rule.

## 4. Masses

Page 2 lists 60 masses from $E(x)=E_*(1+1/x)$, with $E_*=120 m_e c^2/(\alpha\pi^2)$. [check_masses.py](checks/check_masses.py) reproduces every printed energy. The largest relative difference is $7.34\times 10^{-7}$, on the electron row, whose printed value $0.510895$ has 6 significant digits. The three neutrino rows sit within about $10^{-12}$ of $x=-1$; the check forms $1+1/x$ before rounding. Their reproduced values agree with the printed digits.

The table uses 57 distinct inputs. One input is an integer, the only case covered by $E_n$. Rows 1 through 15 have $x<-1$, outside the stated domain $x>0$.

The 60 inputs fall into seven classes: 12 rationals; 36 single-term values $r\pi^k$ or $-1-r\pi^k$ with $k\in\{-3,-2,-1,1,2,3\}$; 3 neutrino values $-1-(\pi^2/60)^m$ for $m=13,14,15$; one two-term value, $\pi^2-2/(3\pi)$, the neutron; 4 square roots; 3 named constants (Glaisher's constant, the second zeta zero, and $\zeta(5)$); and one integer. For a shifted power $-1-r/\pi^k$, the exponent is $-k$. Cancelling $\pi^k$ in the numerator and the denominator would report $0$ and merge the neutrino and neutron rows into the same class.

A menu $x=(p/q)\pi^k$ or $x=-1-(p/q)\pi^k$, with $k$ from $-3$ to $3$ and coprime $p,q\le 100$, has 85218 positive energies. Its median absolute error on the 57 comparison masses in rows 4 to 60 is $0.00279\%$. On 2280 fake masses, each comparison mass times a fixed sample from $[0.95,1.05]$, the median is $0.00264\%$. Of those fake masses, $87.1\%$ land inside the table's own median error, $0.0141\%$. With $p,q\le 30$ the real masses fit somewhat better than the fakes ($0.01612\%$ against $0.02831\%$). Recorded lines are in [results/masses.txt](results/masses.txt).

The three neutrino comparison values are not a conflict with KATRIN (Science 388, 180, 2025; [arXiv:2406.13516](https://arxiv.org/abs/2406.13516)). That measurement gives an upper limit $m<0.45\,\mathrm{eV}$ ($90\%$ CL), not a central mass at $10^{-3}\,\mathrm{eV}$.

## 5. The bounce

[Section 4](DERIVATION.md#4-the-gravitational-source-test) starts from the assumed energy $\mathcal{E}=\beta a^2$, obtains $p=-2u/3$ and the printed bounce, and shows that the Maxwell stress is not that fluid. [check_model.py](checks/check_model.py) tests the constraint $\dot a^2+c^2=Ka$ and the ratio $p/u=-2/3$.

For $a(t)=c^2/K+Kt^2/4$, set $u=Kt/(2c)$. Then $c\,dt/a(t)=2\,du/(1+u^2)$, so the integral over the real line is $2\pi$. The geometry is closed, so the curvature density in the Planck sign is $\Omega_K<0$. Adding matter does not change that sign.

## 6. CMB temperature

Page 16 defines $T_{\mathrm{CMB}}/\mathrm{K}:=(\gamma_3-\gamma_1)/(\gamma_3-\gamma_2)$. [check_cmb.py](checks/check_cmb.py) locates the first ten ordinates of $\zeta(1/2+it)$ and gets

$$
\frac{\gamma_3-\gamma_1}{\gamma_3-\gamma_2}=2.72665551506.
$$

Fixsen (ApJ 707, 916, 2009; [arXiv:0911.1955](https://arxiv.org/abs/0911.1955)) gives $2.72548\pm 0.00057\,\mathrm{K}$ from the combined measurements, a difference of $+2.06$ standard deviations, and $2.7260\pm 0.0013\,\mathrm{K}$ for the FIRAS recalibration, a difference of $+0.50$ standard deviations. The same temperature is $4.90586$ degrees Rankine and $k_B T=234.8637$ micro-eV. The definition selects the kelvin number.

The check forms every positive ratio $(\gamma_a-\gamma_b)/(\gamma_c-\gamma_d)$ from these ten ordinates, allows a shared index, and drops a zero denominator. There are 4050 ordered tuples. Identifying $(a,b,c,d)$ with $(b,a,d,c)$ leaves 2025 ratios, which is why the paper's ratio appears twice. None of the 4050 is within 2 standard deviations of $2.72548\,\mathrm{K}$. The only tuples inside the paper's own distance are $(3,1,3,2)$ and $(1,3,2,3)$. The CMB temperature scales as $1/a$, so one fixed number is not the temperature at every epoch. Recorded lines are in [results/cmb.txt](results/cmb.txt).

## 7. Riemann hypothesis

Page 22 states that $\log D_N-N=O(N^{1/2}(\log N)^2)$ if and only if the Riemann hypothesis, and if and only if $2^{Z(\Xi)}$ lies on the unit circle, with $D_N=\mathrm{lcm}\{d:d\mid 0,\ d\le N\}$ and $\Xi(z)=\xi(1/2+z)$. Every positive integer divides $0$, so $D_N=\mathrm{lcm}(1,\ldots,N)$, and $\log D_N=\psi(N)$, Chebyshev's second function. The paper calls the first equivalence the classical criterion and cites von Koch (Acta Math. 24, 1901, 159-182) and Schoenfeld (Math. Comp. 30, 1976, 337-360). It does not claim a proof. Since $|2^z|=2^{\operatorname{Re} z}$, the second equivalence says that the zeros of $\Xi$ are pure imaginary, which is the hypothesis itself.

## Reproduce

From the repository root, with Python 3.10 or newer. These checks use only the standard library.

```sh
python3 -I Poincare-Electromagnetism/checks/check_model.py
python3 -I Poincare-Electromagnetism/checks/check_masses.py
python3 -I Poincare-Electromagnetism/checks/check_cmb.py
```

`check_model.py` is the field, the stress, the bounce constraint, and the page 2 scales. `check_masses.py` is the mass table. `check_cmb.py` is the zeta-zero ratio.

## Sources

* Anonymous. Zenodo, 28 November 2026. [10.5281/zenodo.24616012](https://doi.org/10.5281/zenodo.24616012).
* C. Bär. J. Math. Phys. 60, 031501 (2019). [arXiv:1702.02044](https://arxiv.org/abs/1702.02044).
* H. Kedia, I. Bialynicki-Birula, D. Peralta-Salas, and W. T. M. Irvine. Phys. Rev. Lett. 111, 150404 (2013). [arXiv:1302.0342](https://arxiv.org/abs/1302.0342).
* Planck Collaboration (P. A. R. Ade et al.). Planck 2013 results. XXVI. [arXiv:1303.5086](https://arxiv.org/abs/1303.5086).
* Planck Collaboration (P. A. R. Ade et al.). Planck 2015 results. XVIII. A&A 594, A18 (2016). [arXiv:1502.01593](https://arxiv.org/abs/1502.01593).
* Planck Collaboration (N. Aghanim et al.). Planck 2018 results. VI. A&A 641, A6 (2020). [arXiv:1807.06209](https://arxiv.org/abs/1807.06209).
* J.-P. Luminet, J. Weeks, A. Riazuelo, and R. Lehoucq. Nature 425, 593 (2003). [arXiv:astro-ph/0310253](https://arxiv.org/abs/astro-ph/0310253).
* N. J. Cornish, D. N. Spergel, G. D. Starkman, and E. Komatsu. Phys. Rev. Lett. 92, 201302 (2004). [arXiv:astro-ph/0310233](https://arxiv.org/abs/astro-ph/0310233).
* D. J. Fixsen. ApJ 707, 916 (2009). [arXiv:0911.1955](https://arxiv.org/abs/0911.1955).
* KATRIN Collaboration (M. Aker et al.). Science 388, 180 (2025). [arXiv:2406.13516](https://arxiv.org/abs/2406.13516).
* H. von Koch. Acta Math. 24, 159 (1901).
* L. Schoenfeld. Math. Comp. 30, 337 (1976).
