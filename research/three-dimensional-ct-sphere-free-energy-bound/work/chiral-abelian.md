# Chiral Abelian search

## Result

The smallest-level compact \(U(1)\) theories with two or three charge-one chiral multiplets give positive numerical gaps after the physical topological R mixing is extremized. This is a finite candidate calculation beyond the previously proved \(\mathcal N=4\) Abelian Yang–Mills family; it is not an all-theory inequality or a certified numerical enclosure.

The two-chiral zero-level case is the genuinely \(\mathcal N=2\) figure-eight theory, with enhanced \(SU(3)\) flavor symmetry and literature evidence for a single conformal vacuum at the origin. The other low-level theories have interacting magnetic descriptions. Their primary source, global-form and operator qualifications are collected in [the source note](chiral-abelian-source.md).

## One physical mixing parameter

Use the full compact \(U(1)\) localization normalization

\[
Z_{n,k}(r,\eta)=\int_{\mathbb R}d\sigma\,
e^{-i\pi k\sigma^2+2\pi\eta\sigma}
e^{n\ell(1-r+i\sigma)},\qquad k+n/2\in\mathbb Z.
\]

The common elementary R charge is gauge dependent. An admissible contour shift gives

\[
Z_{n,k}(r+\delta,\eta)
=e^{i\pi(k\delta^2-2\eta\delta)}Z_{n,k}(r,\eta-k\delta).
\]

Thus only \(a=\eta-kr\) is physical. The calculation fixes \(r=1/2\) as a gauge convention and maximizes \(F=-\log|Z|\) over \(\eta\); it does not vary both parameters independently.

For squashing, the imaginary FI parameter is proportional to \(\omega=(b+b^{-1})/2\). Hence the closed one-chiral insertion \(t(r,\sigma)\) in [the squashing derivation](n2-squashing.md) enters as

\[
\tau_{RR}=\operatorname{Re}\left\langle
nt(r,\sigma)-\frac{4\eta\sigma}{\pi}
\right\rangle,
\qquad C_T=\frac3{2\pi^2}\tau_{RR}.
\]

The imaginary-FI contribution vanishes in the real expectation value at an unconstrained F maximum because \(\partial_\eta F=-2\pi\operatorname{Re}\langle\sigma\rangle=0\). It must still be retained when a superpotential fixes the mixing away from that maximum.

## Contour and computation

For positive and negative real \(\sigma\), the asymptotic quadratic phases have effective levels \(k+n/2\) and \(k-n/2\), respectively. Each half-line is rotated separately by

\[
\alpha_\pm=\exp\left[-\frac{i\pi}{4}\operatorname{sign}(k\pm n/2)\right],
\quad \sigma=\alpha_+s\ \text{or}\ -\alpha_-s,\quad s\geq0.
\]

The resulting tails are Gaussian whenever the effective level is nonzero. A zero-effective-level tail is kept on the real line and decays exponentially at the evaluated parameters. With \(r=1/2\), determinant poles are on the negative imaginary axis; none lies in these half-line deformation wedges.

The program caches Gauss–Legendre nodes, the round integrand and the elementary stress insertion. It then solves \(\partial_\eta F=0\) using the cached first moment. Every unconstrained stationary point below has \(\partial_\eta^2F<0\): the curvatures are approximately \(-2.844,-2.719,-2.050,-1.862\), in table order.

## Numerical finding

All entries use \(r=1/2\), \(W=0\), and the explicit Gaussian sign fixed above.

| \(n\) | \(k\) | \(\eta_*\) | \(F\) | \(C_T\) | \(F-k_sC_T\) |
| --- | --- | --- | --- | --- | --- |
| 2 | 0 | 0 | 0.968722622842 | 0.077019069815 | 0.451359538589 |
| 2 | 1 | 0.268931131183 | 1.022773910654 | 0.077845255214 | 0.499861060255 |
| 3 | 1/2 | 0.109598479024 | 1.512547656115 | 0.116105551616 | 0.732627482744 |
| 3 | 3/2 | 0.275966130278 | 1.565676904254 | 0.116656317502 | 0.782057050556 |

The figure-eight and three-chiral half-level sphere values and mixing agree with the published numerical anchors in [Benini–Closset–Cremonesi, arXiv:1108.5373v4](https://arxiv.org/abs/1108.5373v4), Section 6, Tables 4–5, after matching the parity convention. At the two threshold levels the gauge-invariant scalar monopole dimensions are \(0.768931131183\ldots\) and \(1.025966130278\ldots\), above the free-field threshold; no free-monopole correction is indicated by this test.

At \((n,k)=(3,3/2)\), a monopole superpotential instead fixes \(\eta=5/4\). The resulting calculation gives

\[
F=0.96872262284175234946\ldots,\qquad
\tau_{RR}=0.50676516694277922774\ldots,
\]

matching the two-chiral zero-level theory. This reproduces the duality in [Fazzi–Lanir–Razamat–Sela, arXiv:1808.04173v2](https://arxiv.org/abs/1808.04173v2), Appendix A, including the stress response. Its nonzero \(\partial_\eta F=-1.01646\ldots\) makes this a useful check that the FI squashing term has been included correctly.

The same batch evaluated quadrature degrees 40 and 56 at 45-digit arithmetic. The largest change among the reported \(\eta,F,\tau_{RR},C_T\), and gaps was \(1.75\times10^{-37}\). This measures quadrature convergence, not a mathematically certified tail, truncation, or infrared-theory error bound.

## Global-form implication

These presentations contain charge-one matter, so their electric Wilson charge lattice is screened and supplies no surviving electric one-form symmetry for a gap-reducing quotient. At the threshold levels, the Abelian mirror construction uses the connected kernel of the primitive charge map \((1,\ldots,1)\). An auxiliary lattice torsion factor is not an extra \(\mathbb Z_n\) gauge theory. In particular, subtracting \(\log n\) from the computed free energy by hand would invent a different normalization.

The calculations therefore provide no low-free-energy quotient counterexample. They narrow the next search toward theories with a genuine unscreened one-form symmetry or a different interacting mechanism, rather than additional checks of these four models.

## Reproduction

From the repository root:

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/chiral-abelian.py --compare-degree 56
```

The command was executed successfully. It prints the mixing extrema, second derivatives, stress coefficients, gaps, superpotential-constrained duality point, and quadrature comparison. The program imports the previously derived [elementary squashing insertion](n2-squashing.py).
