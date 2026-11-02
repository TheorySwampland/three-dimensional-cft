# Flat auxiliary determinant probe

Status, 2026-11-01: an FFT implementation of the finite-lattice metric Hessian has been constructed. It passes a useful free-scalar normalization check, but the interacting leading coefficient is not yet controlled. No auxiliary spectral-power derivative, full pillow value, or \(c_2\) is extracted from these data. This is a preserved computational prototype.

## Finite-lattice expression

The code [stress-auxiliary-flat-grid.py](stress-auxiliary-flat-grid.py) uses a smooth periodic lattice kinetic symbol, with physical momentum mesh spacing one and ultraviolet spacing \(a=2\pi/n\):

\[
\lambda(k)=m^2+\sum_i\left[\frac2a\sin\frac{ak_i}{2}\right]^2.
\]

The off-diagonal metric vertex is \(-2\widetilde k_1\widetilde k_2\), where \(\widetilde k_i=a^{-1}\sin(ak_i)\). The second variation is \(2(\widehat k_1^2+\widehat k_2^2)-\widehat p^2/8\). This is a smooth lattice prescription, not a manifestly diffeomorphism-covariant regulator.

For the family \(G_s=\lambda^{-1+s}\), divided differences of the spectral function give the first metric variation \(G'_p\) and the diagonal second variation \(G''_{p,-p}\). FFT convolution then computes

\[
H_s=\frac12(G_s*G_s),\qquad
H'_p=G_s*G'_p,
\]

\[
H''_{p,-p}
=G_s*G''_{p,-p}+G'_p*G'_{-p}
+\text{local density term}.
\]

The auxiliary determinant Hessian per physical volume is

\[
F_1''(p)=\frac12\int_k
\left[
\frac{H''_{p,-p}(k)}{H_s(k)}
-\frac{H'_p(k)^2}{H_s(k)H_s(k+p)}
\right].
\tag{1}
\]

All convolutions and traces use the same finite grid. The method costs \(O(n^3\log n)\), without diagonalizing a three-dimensional metric-dependent matrix.

## Critical subtraction

The raw response contains a large scalar-mass term. Subtracting

\[
\frac{K(0)}2\,(\operatorname{Tr}G)''
\]

removes this contribution exactly at the finite-grid level. A geometry-dependent finite-volume saddle instead requires the weighted coefficient \(\operatorname{Tr}(KG^2)/\operatorname{Tr}G^2\), together with the infinite-volume critical linear subtraction. Using that weighted coefficient alone leaves a further linear ultraviolet divergence.

The complete distinction is explained in [stress-critical-linear.md](stress-critical-linear.md). For the lattice prescription one needs its own infinite-volume value \(\rho_{1,\rm crit}\), not the continuum finite-\(u\) value \(u/(16\pi^2)\).

The leading finite-volume gap is imposed through the cubic-lattice Watson integral

\[
\int_0^\infty dt\,e^{-6t}I_0(2t)^3
=0.2527310098586635\ldots.
\]

It gives physical gap masses \(0.3093253\) and \(0.3094975\) on the \(64^3\) and \(128^3\) grids. These values correspond to a finite-volume saddle, not an inserted continuum scalar mass.

## Free normalization

The same code computes the scalar determinant Hessian. Its continuum nonlocal massive benchmark is minus

\[
\Pi_{12,12}(m,P)=
\frac{m(5m^2+3P^2/4)}{96\pi}
+\frac{(m^2+P^2/4)^2}{16\pi P}
\arctan\frac{P}{2m}.
\]

The massless limit is \(P^3/512\).

For the \(256^3\) grid, \(m=1\), and momenta \(6,8,\ldots,20\), fitting the exact massive shape together with local \(P^0,P^2\) terms and lattice corrections \(P^4,P^5,P^6\) gives amplitude \(1.000449\). This is a useful normalization check, not a certified continuum extrapolation. The raw data are in [stress-auxiliary-flat-grid-free-256-m1.json](stress-auxiliary-flat-grid-free-256-m1.json); the smaller-grid comparison is [stress-auxiliary-flat-grid-free-128.json](stress-auxiliary-flat-grid-free-128.json).

The corresponding interacting fits remain unstable. Fits of the \(256^3\), \(m=1\) mass-subtracted response give apparent leading coefficients ranging roughly from \(-0.49\) to \(-0.33\) as fit terms are changed, while the known value is \(-40/(9\pi^2)\). These fits are not measurements of \(C_T\).

## Lattice linear subtraction

The code [stress-lattice-counterterm.py](stress-lattice-counterterm.py) evaluates the finite-volume quantity

\[
\rho_{1,n}=\int_k[K(k)-K(0)]G(k)^2
\]

at the leading critical saddle, and rescales it to fixed lattice spacing. The measured values are:

| Mesh | \(a\rho_{1,n}\) |
| --- | --- |
| 32 | 0.10895114195702621 |
| 64 | 0.11283363510068273 |
| 128 | 0.11521665440151582 |
| 192 | 0.1161342507820283 |
| 256 | 0.11663091030909499 |

Fits including \((\log n)/n\), \(1/n\), and optional \(1/n^2\) terms suggest a limit near \(0.11849\). The spread of the tested extrapolations is several \(10^{-6}\), without a proven error bound. The data are in [stress-lattice-counterterm-small.json](stress-lattice-counterterm-small.json) and [stress-lattice-counterterm-large.json](stress-lattice-counterterm-large.json).

Using this tentative infinite-volume subtraction improves the ultraviolet consistency of the finite-volume saddle but does not recover the known stress coefficient: some fits stabilize near \(-0.706\). This identifies another necessary matching step.

## Constant-metric Ward response

A noncovariant lattice metric source can differ from the physical continuum metric by a finite renormalization. The constant-metric response tests this directly:

\[
K'_0=G'_0*D+G*D'_0,\qquad
D'_0=-D^2H'_0,\qquad H'_0=G*G'_0.
\]

The continuum Ward relation would require

\[
\frac{K'_0(k,k)}{-2k_1k_2}
=\frac{\partial K(k)}{\partial k^2}.
\]

After fitting the common logarithm, the \(128^3\) data show a finite discrepancy of approximately \(-0.11\) to \(-0.124\), depending on momentum range and correction terms. If the source is rescaled by \(h_{\rm phys}=(1+\delta_{\rm metric}/N)h_{\rm lattice}\), then the apparent leading coefficient shifts by \(2\delta_{\rm metric}\). Correcting an apparent value near \(-0.706\) by this discrepancy moves it toward the known value, roughly into the range \(-0.46\) to \(-0.49\), but does not yet establish a controlled match.

The raw Ward probe is [stress-auxiliary-flat-grid-ward-128.json](stress-auxiliary-flat-grid-ward-128.json). The counterterm code exposes the same calculation through its optional Ward output.

This evidence supports a finite normalization problem in the lattice metric source. It is not sufficient to declare that problem completely resolved. Further stress extraction should wait for a controlled Ward normalization and a stable reproduction of the known leading coefficient.

## Data disposition

The following additional data preserve the unsuccessful but diagnostic stages:

* [stress-auxiliary-flat-grid-64.json](stress-auxiliary-flat-grid-64.json) and [stress-auxiliary-flat-grid-128.json](stress-auxiliary-flat-grid-128.json): fixed mass \(m=1/2\), raw and scalar-mass-subtracted response.
* [stress-auxiliary-flat-grid-256-m1.json](stress-auxiliary-flat-grid-256-m1.json): fixed mass \(m=1\), raw and scalar-mass-subtracted response.
* [stress-auxiliary-flat-grid-gap-64.json](stress-auxiliary-flat-grid-gap-64.json) and [stress-auxiliary-flat-grid-gap-128.json](stress-auxiliary-flat-grid-gap-128.json): leading gap matched, with the unrenormalized weighted saddle subtraction also displayed.

The raw grid output must not be substituted for the unresolved auxiliary determinant derivative in [stress-pillow-norm.md](stress-pillow-norm.md).
