# Chiral Abelian source and admissibility

## Convention

Consider a compact \(U(1)_k\) gauge theory with \(n\) chiral multiplets of charge \(+1\), no superpotential unless specified, and \(k+n/2\in\mathbb Z\). Fix the localization convention

\[
Z_{n,k}(r,\eta)=\int_{\mathcal C}d\sigma\,
e^{-i\pi k\sigma^2+2\pi\eta\sigma}
e^{n\ell(1-r+i\sigma)}.
\]

Here \(\eta\) is the coefficient of an imaginary FI parameter; its sign need not equal another source's topological R-mixing variable. The common elementary charge \(r\) is gauge dependent. The change of variable \(u=\sigma+ir\), with admissible contour deformation, gives

\[
Z_{n,k}(r,\eta)=e^{i\pi kr^2-2\pi i\eta r}
Z_{n,k}(0,\eta-kr).
\]

Thus the physical real mixing coordinate is \(a=\eta-kr\). One should fix \(r\) and vary \(\eta\), or fix \(a\); varying both independently double counts a gauge redundancy. Contact terms must transform with the convention when background masses or fluxes are present.

For squashing, \(e^{2\pi\eta\omega\sigma}\), \(\omega=(b+b^{-1})/2\), contributes \(-4\eta\sigma/\pi\) to the \(\tau_{RR}\) insertion. This term remains necessary away from the extremum of \(F\).

## Smallest level

[Benini–Closset–Cremonesi, arXiv:1108.5373v4](https://arxiv.org/abs/1108.5373v4), Section 6, explicitly separates gauge R mixing from physical topological mixing. Its Tables 4–5 give useful numerical anchors:

| Matter and level in the source | Common R charge | Imaginary FI mixing \(\Delta_M\) | \(F\) |
| --- | --- | --- | --- |
| \(U(1)_0\), two charge-one chirals | arbitrary \(r\) | \(0\) | \(0.9687\) |
| \(U(1)_{-1/2}\), three fundamentals | arbitrary \(r\) | \(-r/2+0.1404\) | \(1.5126\) |

The displayed decimals are published numerical values, not certified intervals. Charge conjugation or parity changes the sign dictionary. In particular, the sign of a CS label should be matched to its explicit localization Gaussian before importing \(\Delta_M\).

For \(|k|<n/2\), the same paper's equations (3.51)–(3.53) give an interacting magnetic gauge group \(U(n-1)_{-k}\), with opposite-charge matter and no meson singlets in this one-sided matter case. Hence \(n=3,|k|=1/2\) is not reduced to a free chiral by this duality. At \(|k|=n/2\), Section 3.3 adds a monopole singlet and a monopole superpotential in the magnetic description; this must be retained.

## Figure-eight theory

The two-chiral \(k=0\) model is the \(\mathcal N=2\) figure-eight theory, often denoted \(T_x\). [Cremonesi–Mekareeya–Zaffaroni, arXiv:1607.05728v1](https://arxiv.org/abs/1607.05728v1), Section 2.5.5, computes a trivial zero-background chiral ring and explicitly identifies a single CFT vacuum at the origin. It also describes self-triality. This is stronger admissibility evidence than merely obtaining a finite sphere integral.

[Gang–Yonekura, arXiv:1803.04009](https://arxiv.org/abs/1803.04009), Section 3.2, constructs additional current multiplets supporting enhanced \(SU(3)\) flavor symmetry. Its convenient charge assignment is \(R(\Phi_a)=1/3\), \(R(V_\pm)=2/3\). The enhancement is a flavor enhancement, not an identification with an \(\mathcal N=4\) free or Yang–Mills model. In the symmetry-centered convention, the topological mixing is zero, consistent with parity and the published extremization.

The background-contact qualification is explicit in [Fazzi–Lanir–Razamat–Sela, arXiv:1808.04173v2](https://arxiv.org/abs/1808.04173v2), Section 2.2: changing the common R assignment requires a compensating R–topological contact term to preserve the enhanced symmetry in nonzero background flux. Equations (2.8)–(2.10) specify the shifted gauge flux lattice. The spectrum is center neutral, allowing either \(SU(3)\) or \(SU(3)/\mathbb Z_3\) flavor gauging with the appropriate global data.

## Threshold mirror

The general Abelian mirror construction in Section 2.6.3 of [1607.05728v1](https://arxiv.org/abs/1607.05728v1) supplies an efficient alternative description of the \(k=n/2\) threshold. For \(Q=(1,\ldots,1)\), take an integer basis \(\widehat Q\) for its kernel. The mirror has gauge group \(U(1)^{n-1}\) and CS matrix \(-\widehat Q\widehat Q^{T}/2\), together with the inherited background contact terms. Applying the construction gives

\[
\begin{array}{c|c|c}
n&\widehat Q&\widehat K\\ \hline
2&(1,-1)&-1\\[2mm]
3&\begin{pmatrix}1&-1&0\\0&1&-1\end{pmatrix}
&\begin{pmatrix}-1&1/2\\1/2&-1\end{pmatrix}.
\end{array}
\]

In particular, \(U(1)_{+1}\) with two same-sign chirals is related to vectorlike \(U(1)_{-1}\) SQED. This does not imply that the theory is free.

Because \(Q\) is primitive, \(\ker[U(1)^n\to U(1)]\) is connected. There is **no extra \(\mathbb Z_n\) gauge factor**. The auxiliary torsion appearing when gauge and flavor lattices are split is not an independent finite gauging; the source explains this explicitly for \(Q=(1,1)\). Dividing the sphere amplitude by such an invented factor would change the theory.

## Monopole deformation anchor

Appendix A, equation (A.6), of [1808.04173v2](https://arxiv.org/abs/1808.04173v2) gives a three-chiral description of \(T_x\) with a monopole superpotential. At zero flavor masses its integral, up to a phase, is

\[
\int_{\mathbb R}d\sigma\,
e^{-\frac32\pi i(\sigma+i\epsilon)^2+\pi(\sigma+i\epsilon)}
e^{3\ell(1+i(\sigma+i\epsilon))}.
\]

This is \((n,k,r,\eta)=(3,3/2,0,1/2)\) in the convention fixed above, equivalently \((3,3/2,1/2,5/4)\). The original text uses another sign for the CS label; the explicit Gaussian fixes the dictionary. The superpotential forces this mixing, so it must not be replaced by unrestricted F maximization of the theory with \(W=0\).

The parent calculation reproduced at this point

\[
F=0.96872262284175234946\ldots,\qquad
\tau_{RR}=0.50676516694277922774\ldots,
\]

equal to its two-chiral \(k=0\) result. These are numerical results reported by the parent calculation; this source note did not independently re-run them. Its \(\partial_\eta F\) is nonzero at the forced point, as expected for a superpotential-constrained R symmetry.

## Admissibility boundary

For a bare monopole of flux \(m\), the standard one-loop electric charge is \(-km-n|m|/2\). At nonzero flux, all charge-one scalars are massive in the chiral-ring monopole background, so they cannot be used as scalar chiral dressings. Thus there is a gauge-invariant scalar bare monopole only at \(k=\pm n/2\). In the localization convention above, the generator's trial R charge at \(k=n/2\) is \(n/2+a\), and at \(k=-n/2\) is \(n/2-a\). Its value must be at least \(1/2\), with accidental free-field treatment at equality.

Away from those thresholds, the elementary fields are gauge variant and the scalar chiral ring is trivial; imposing \(r\geq1/2\) on each elementary chiral would be incorrect. The absence of scalar chiral moduli supports an isolated origin under the usual SCFT assumptions, but does not by itself construct the full infrared QFT.

Unit-charge matter screens the electric Wilson charge lattice, so these presentations have no surviving electric one-form symmetry to gauge for an immediate negative \(\log|A|\) shift. New global quotients would need a separate construction and normalization argument.
