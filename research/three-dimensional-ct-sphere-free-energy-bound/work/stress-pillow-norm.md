# Finite pillow norm

Status, 2026-11-01: one finite contribution to the pillow stress response is evaluated as \(+0.0141607656663\) in the \(c_2\) normalization. This is not the complete pillow contribution. The remaining term is reduced to a derivative of an auxiliary determinant for an explicitly defined family of scalar kernels.

## Operator reduction

Let \(L=L_g\) be the conformal scalar operator, \(G=L^{-1}\), \(H=G\odot G/2\), \(D=H^{-1}\), and \(K=G\odot D\), where \(\odot\) is pointwise multiplication of kernels. Then

\[
Q_{\rm a}=\operatorname{Tr}(KG)^2.
\]

The exact common-regulator identity \(\operatorname{Tr}(KG)=2\operatorname{Tr}1\) permits a wavefunction subtraction \(K\mapsto K-aL\) without changing the nonlocal stress response, as derived in [stress-pillow-prism.md](stress-pillow-prism.md).

The flat position-space kernel is \(K(x)=-4/(\pi^3|x|^5)\). Its conformal finite part can be written

\[
K_{\rm ren}(k)=\kappa k^2\log(k^2/\mu^2),\qquad
\kappa=-\frac4{3\pi^2},
\]

after the removable finite multiple of \(L\) is subtracted. Define the selfadjoint operator

\[
A=G^{1/2}K_{\rm ren}G^{1/2},\qquad A_0=\kappa\ell,\qquad
\ell=\log(L/\mu^2).
\]

Introduce the specific family

\[
G_s=\mu^{-2s}L^{-1+s},\qquad
H_s=\frac12G_s\odot G_s,\qquad
\mathcal F_1(s,g)=\frac12\operatorname{Tr}\log H_s.
\]

Differentiation at \(s=0\) gives the exact functional relation

\[
\operatorname{Tr}(\ell A)=2\,\partial_s\mathcal F_1(0,g).
\tag{1}
\]

All terms in (1) must use the same subtraction. Expanding the second metric variation and completing a square gives

\[
\boxed{
Q_{\rm a}''
=2\operatorname{Tr}E'^2+
4\kappa\,\partial_s\mathcal F_1''(0)
-\kappa^2\left[\operatorname{Tr}\ell^2\right]'',
\qquad
E'=A'-\kappa\ell'.}
\tag{2}
\]

Local trace terms have been suppressed. The first term in (2) depends only on first metric variations. It is finite and is evaluated below. The last two terms retain the information from the second variation of the induced auxiliary kernel.

The parameter \(s\) changes a spectral power of the fixed three-dimensional operator \(L_g\). It is not the same operation as varying spacetime dimension in the known leading \(C_T(d)\) formula.

## Exact first vertex

Take \(p=(0,0,p_3)\), \(r=|k|\), \(s_k=|k+p|\), and let the source be \(g_{12}=g_{21}=h\). To avoid confusion, \(s_k\) is a momentum magnitude and is unrelated to the kernel-family parameter \(s\).

The first-variation identity for \(D\) gives, at separated points,

\[
K'_h=-20480\pi^2G_0^4G'_h.
\]

A conformal analytic extension of this kernel has the Fourier integral

\[
K'_\delta(k,k+p)
=c_\delta
\int_q\frac{q_1q_2\,|q-k|^{1-2\delta}}
{q^2(q+p)^2},
\qquad c_0=160.
\]

The pole is the same local wavefunction term as in \(K_\delta\), and cancels from \(E'\). Feynman parametrization reduces the tensor integral to

\[
\frac{k_1k_2}{(4\pi)^{3/2}}
\frac{\Gamma(\delta)}{\Gamma(\delta-\frac12)}
\int_{x+y+z=1}dx\,dy\,dz\,
z^{\delta+1/2}
\left[xy\,p^2+xz\,r^2+yz\,s_k^2\right]^{-\delta}.
\tag{3}
\]

After the pole and finite wavefunction term are removed, one parameter can be integrated explicitly. The result simplifies drastically in the combination \(E'\):

\[
\boxed{
E'_{12}(k,k+p)
=\frac{10}{\pi^2}\frac{k_1k_2}{r\,s_k}\,
\mathcal J(r,s_k,|p|),}
\tag{4}
\]

\[
\mathcal J(r,s_k,P)
=\int_0^1dt\,f\!\left(
\sqrt{\frac{t(1-t)P^2}
{tr^2+(1-t)s_k^2-t(1-t)P^2}}
\right),
\tag{5}
\]

\[
f(v)=\frac{16}{15}v^2+\frac45v^4
-\left(\frac43v^3+\frac45v^5\right)\arctan(1/v).
\tag{6}
\]

For transparency, before the last cancellation the renormalized self-energy vertex is

\[
\frac{K'_{\rm ren}(k,k+p)}{k_1k_2}
=\frac8{3\pi^2}
\frac{r^2\log(r^2/\mu^2)-s_k^2\log(s_k^2/\mu^2)}
{r^2-s_k^2}
+\frac{10}{\pi^2}\mathcal J.
\]

Inserting the derivatives of \(G^{1/2}\) into \(A'\) and subtracting \(\kappa\ell'\) cancels the displayed logarithmic term exactly. Equation (4) is independent of the finite wavefunction convention.

A positive integral representation avoids cancellation in (6):

\[
f(v)=\int_0^1dz\,z^{1/2}(1-z)
\log\frac{z+v^2}{z(1+v^2)}.
\tag{7}
\]

It gives \(0\le f(v)\le64/225\), \(f(v)=16v^2/15+O(v^3)\) near zero, and \(f(\infty)=64/225\). The code uses a convergent inverse-power series for large \(v\):

\[
f(v)=\sum_{m=0}^\infty
\frac{16(-1)^m(m+4)}
{15(2m+3)(2m+5)}\,v^{-2m}.
\]

## Norm and numerical value

Set \(|p|=1\) and \(c=\cos\theta\), so \(s_k=\sqrt{r^2+1+2rc}\). Averaging over the common azimuth gives

\[
\operatorname{Tr}E'^2
=\frac{25}{8\pi^6}
\int_0^\infty dr\int_{-1}^1dc\,
\frac{r^4(1-c^2)^2}{r^2+1+2rc}\,
\mathcal J(r,\sqrt{r^2+1+2rc},1)^2.
\tag{8}
\]

The ultraviolet behavior is \(E'=O(|p|^2/|k|^2)\). The two soft endpoints \(k=0\) and \(k=-p\) are also integrable. Thus (8) needs no ultraviolet or infrared QFT regulator.

Since \(F_{2,{\rm a}}=-Q_{\rm a}/4\), the first term of (2) contributes

\[
\boxed{
c_{2,{\rm a,norm}}=
\frac{256}{|p|^3}\operatorname{Tr}E'^2
=0.0141607656663\ldots.}
\tag{9}
\]

The deterministic quadrature in [stress-pillow-norm.py](stress-pillow-norm.py) uses \(r=x/(1-x)\) and Gauss–Legendre quadrature for \(x,c,t\). Equal quadrature orders give:

| Order | Contribution to \(c_2\) |
| --- | --- |
| 64 | 0.014160762167233247 |
| 128 | 0.014160765553375445 |
| 256 | 0.014160765662736888 |
| 512 | 0.014160765666199393 |
| 768 | 0.014160765666298827 |

The final run is saved in [stress-pillow-norm.json](stress-pillow-norm.json). The table is a convergence check, not a certified interval enclosure. The positivity of the isolated contribution follows analytically from (8), independently of its decimal estimate.

## Remaining term

Equation (2) leaves

\[
\mathcal R_{\rm a}
=4\kappa\,\partial_s\mathcal F_1''(0)
-\kappa^2\left[\operatorname{Tr}\log^2(L/\mu^2)\right]''.
\tag{10}
\]

The second term is a scalar spectral-determinant derivative. The first is a derivative of the one-loop auxiliary determinant for \(G_s=L^{-1+s}\), including its metric completion. Their scale-dependent pieces must cancel in the full critical pillow response.

The finite positive number (9) cannot replace (10), and it supplies no upper or lower bound on the complete pillow or on the final \(c_2\). A direct evaluation of (10), or its evaluation using a common finite-\(u\) regulator, is the next step.
