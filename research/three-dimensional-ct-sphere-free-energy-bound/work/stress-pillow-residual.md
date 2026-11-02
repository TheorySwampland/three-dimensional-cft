# Flat scalar part of the pillow residual

Status, 2026-11-01: the scalar log-squared determinant in the pillow residual is now evaluated exactly in the flat transverse-traceless channel. The auxiliary determinant derivative remains. Individual terms here are not conformal functionals, so their separate flat coefficients must not be replaced by a universal sphere-squashing conversion.

## Trace-power calculation

Use \(g_{12}=g_{21}=h\), \(q=(0,0,Q)\), and the fixed-measure scalar operator specified in [stress-metric-prescription.md](stress-metric-prescription.md). Define

\[
\mathcal Z(s,g)=\operatorname{Tr}(L_g/\mu^2)^s.
\]

Functional calculus gives its mixed TT Hessian

\[
\mathcal Z''=
\mu^{-2s}\operatorname{Tr}\left[sL^{s-1}L''\right]
+4s\mu^{-2s}\int_k k_1^2k_2^2
\frac{(k^2)^{s-1}-((k+q)^2)^{s-1}}
{k^2-(k+q)^2}.
\tag{1}
\]

The first term, including the seagull \(L''=2(k_1^2+k_2^2)-Q^2/8\), is a sum of scaleless local terms in dimensional regularization. It supplies no nonlocal momentum coefficient.

The divided difference in the second term is

\[
\frac{a^{s-1}-b^{s-1}}{a-b}
=(s-1)\int_0^1dt\,[ta+(1-t)b]^{s-2}.
\]

After shifting the loop momentum, its transverse numerator is unchanged. The tensor integral gives a factor \(1/4\), which cancels the explicit factor four in (1). The remaining parameter integral is a beta function. The result in arbitrary \(d\), continued meromorphically, is

\[
\mathcal Z''_{\rm nonlocal}(s)=
\frac{\Gamma(-d/2-s)\Gamma(1+d/2+s)^2}
{(4\pi)^{d/2}\Gamma(-s)\Gamma(2+d+2s)}
Q^d(Q^2/\mu^2)^s.
\tag{2}
\]

At \(d=3\),

\[
\boxed{
\mathcal Z''_{\rm nonlocal}(s)=
\frac{\Gamma(-3/2-s)\Gamma(5/2+s)^2}
{(4\pi)^{3/2}\Gamma(-s)\Gamma(5+2s)}
Q^3(Q^2/\mu^2)^s.}
\tag{3}
\]

Expanding at \(s=0\) gives

\[
\mathcal Z''_{\rm nonlocal}(s)
=-\frac{Q^3}{256}s
-\frac{Q^3}{256}
\left[2\log\frac{Q}{2\mu}-\frac32\right]s^2+O(s^3).
\]

In particular,

\[
\left[\operatorname{Tr}\log(L/\mu^2)\right]''
=-\frac{Q^3}{256}.
\]

Half this expression is the free-scalar free-energy Hessian, \(-Q^3/512\), reproducing the established Ward normalization.

The next derivative is the new result:

\[
\boxed{
\left[\operatorname{Tr}\log^2(L/\mu^2)\right]''
=\frac{Q^3}{256}
\left[3-4\log\frac{Q}{2\mu}\right].}
\tag{4}
\]

## Contribution to the pillow

The flat square completion in [stress-pillow-norm.md](stress-pillow-norm.md) leaves

\[
Q_{\rm a}''
=2\operatorname{Tr}E'^2
+4\kappa\,\partial_s\mathcal F_1''(0)
-\kappa^2\left[\operatorname{Tr}\log^2(L/\mu^2)\right]'',
\qquad\kappa=-\frac4{3\pi^2}.
\]

Since \(F_{2,\rm a}=-Q_{\rm a}/4\), the scalar term in (4) contributes

\[
\boxed{
c_{2,\rm a,scalar}(Q/\mu)
=-\frac{\kappa^2}{2}
\left[3-4\log\frac{Q}{2\mu}\right].}
\tag{5}
\]

This has explicit scale dependence and is not a physical stress coefficient by itself. At \(Q=\mu\), its value is \(-\kappa^2(3/2+2\log2)\). The scale-dependent term must cancel against the consistently subtracted auxiliary determinant derivative.

[stress-pillow-residual.py](stress-pillow-residual.py) reproduces the derivatives of (3), the free-scalar normalization, and (5). Its output is [stress-pillow-residual.json](stress-pillow-residual.json).

## Subtraction and geometry restriction

The identity

\[
\operatorname{Tr}(\ell A)=2\partial_s\mathcal F_1(0,g),
\qquad \ell=\log(L/\mu^2),
\]

requires the same subtraction on both sides. In particular, a local wavefunction subtraction \(K\mapsto K-aL\) changes \(A\mapsto A-aI\), so the right-hand derivative must change by

\[
-\frac a2\operatorname{Tr}\ell.
\]

This is a nonlocal metric functional, despite originating from a local subtraction in the self-energy kernel. Evaluating an unsubtracted spectral family and then inserting the renormalized flat \(A_0=\kappa\ell\) would miss this term.

The condition \(A_0=\kappa\log L\) used to eliminate the zeroth-order square-completion defect is a flat-background condition. It is not valid without modification on the round sphere. For example, the spherical kernel has digamma eigenvalues rather than logarithms of the scalar Laplacian eigenvalues. A round-sphere completion therefore contains an additional \(2\operatorname{Tr}(E_0E'')\) unless its reference operator is changed.

Moreover, \(\operatorname{Tr}\log^2L\) alone is not Weyl invariant. Its Berger-sphere Hessian is a well-defined geometry-specific spectral quantity, but it cannot by itself be converted to the flat \(|q|^3\) coefficient using a CFT squashing formula. The combined critical pillow functional must be treated before such a comparison is made.

The remaining flat calculation is the consistently renormalized \(\partial_s\mathcal F_1''(0)\), including the wavefunction subtraction just described. Equation (4) removes the scalar determinant from the list of unevaluated pieces; it does not determine that auxiliary response or the full \(c_2\).

## Rigorous bound on the positive norm

The finite positive pillow norm can be bounded without using its numerical quadrature. Let \(x=v^2\), and rewrite the positive representation of the vertex function as

\[
f(\sqrt x)
=x\int_0^1dz\,\frac{\rho(z)}{z+x},
\qquad
\rho(z)=\frac23z^{1/2}-\frac25z^{3/2}>0.
\tag{6}
\]

The two relevant moments are

\[
\int_0^1\rho(z)\,dz=\frac{64}{225},\qquad
\int_0^1\frac{\rho(z)}z\,dz=\frac{16}{15}.
\]

The function \(y/(1+xy)\) is concave for \(y>0\). Applying Jensen's inequality to \(y=1/z\), with probability measure proportional to \(\rho(z)\,dz\), gives

\[
\boxed{
f(v)\le
\frac{(16/15)v^2}{1+(15/4)v^2}.}
\tag{7}
\]

In the pillow vertex, put \(n=t(1-t)Q^2\). Its other denominator is exactly \(|k+(1-t)q|^2\). Cauchy–Schwarz on \(0<t<1\), followed by (7), gives

\[
\mathcal J^2
\le\left(\frac{16}{15}\right)^2
\int_0^1dt\,
\frac{n^2}
{\left[|k+(1-t)q|^2+(15/4)n\right]^2}.
\tag{8}
\]

The remaining vertex factor is bounded after azimuthal averaging:

\[
\left\langle
\frac{k_1^2k_2^2}{|k|^2|k+q|^2}
\right\rangle_{\rm azimuth}
=\frac{|k_\perp|^4}{8|k|^2|k+q|^2}
\le\frac18.
\]

Using

\[
\int\frac{d^3k}{(2\pi)^3}\frac1{(k^2+m^2)^2}
=\frac1{8\pi m},\qquad
\int_0^1[t(1-t)]^{3/2}dt=\frac{3\pi}{128},
\]

in the exact norm gives

\[
\operatorname{Tr}E'^2
\le\frac{Q^3}{12\sqrt{15}\pi^4}.
\]

Therefore

\[
\boxed{
0<c_{2,\rm a,norm}
\le\frac{64}{3\sqrt{15}\pi^4}.}
\tag{9}
\]

Unlike the decimal quadrature, (9) is an analytic upper bound on the isolated positive term. Together with the signs of the finite negative norms, it permits omitting their exact numerical evaluations in a prospective upper bound on the full \(c_2\). The unresolved determinant, linear-defect, and matching terms still need a separate bound; (9) alone gives no inequality for the physical \(c_2\).
