# Direct constant-metric Ward matching

Status, 2026-11-01: a direct zero-external-momentum expression for the prototype's finite metric mismatch is derived. Its numerical evaluation is a new continuation, not a fit to the known \(c_1\). The continuum control below fixes the treatment of a potentially misleading surface term.

## Mismatch definition

Let \(K(p)\) be the one-loop scalar self-energy in the normalization of the preceding stress notes. A correctly normalized constant shear satisfies

\[
K'_h(p,p)=-2p_1p_2\frac{\partial K(p^2)}{\partial p^2}.
\]

A regulator-dependent bare lattice shear can instead have

\[
K'_h(p,p)
=-2p_1p_2\left[
\frac{\partial K(p^2)}{\partial p^2}+\delta_{\rm met}
\right]+o(p_1p_2).
\tag{1}
\]

The finite mismatch \(\delta_{\rm met}\) has to be obtained from (1), not chosen to reproduce a previously known stress coefficient. To first order in \(1/N\), the corresponding source matching would change the leading normalized stress correction by \(-2\delta_{\rm met}\).

For a gapped regulator, derivatives at \(p=0\) are well-defined. Since

\[
K=G*D,\qquad
K'_h=G'_h*D+G*D'_h,
\]

one obtains

\[
\boxed{
\delta_{\rm met}
=-\frac12\int_k
\left[
D\,\partial_1\partial_2G'_h
+D'_h\,\partial_1\partial_2G
+D\,\partial_1^2G
\right].}
\tag{2}
\]

This is a three-dimensional Brillouin-zone integral for the lattice prototype. The induced auxiliary first vertex is

\[
D'_h=-D^2H'_h,\qquad H'_h=G*G'_h.
\]

Equation (2) therefore needs only one convolution and known momentum derivatives, not an extrapolation from several nonzero external momenta.

For the smooth lattice symbol used in the prototype, set

\[
\lambda(k)=\frac4{a^2}\sum_i\sin^2\frac{ak_i}{2}+m^2,\quad
\nu_i=\frac{\sin(ak_i)}a,\quad c_i=\cos(ak_i),\quad G=\lambda^{-1}.
\]

Then

\[
G'_h=2\nu_1\nu_2G^2,\qquad
\partial_{12}G=8\nu_1\nu_2G^3,\qquad
\partial_{11}G=8\nu_1^2G^3-2c_1G^2,
\]

\[
\partial_{12}G'_h
=2c_1c_2G^2
-8(c_1\nu_2^2+c_2\nu_1^2)G^3
+48\nu_1^2\nu_2^2G^4.
\tag{3}
\]

The first variation of the metric measure vanishes for this TT shear. A covariant local wavefunction term \(a_{\rm w}L\) shifts both sides of (1) equally and cancels from \(\delta_{\rm met}\).

## Covariant continuum control

For a continuum covariant regulator, write

\[
G(k)=g(k^2),\qquad D(k)=d(k^2).
\]

Constant-metric covariance gives

\[
G'_h=-2k_1k_2g',\qquad D'_h=-2k_1k_2d',
\]

where primes on \(g,d\) are derivatives with respect to \(k^2\). The integrand of (2) becomes

\[
2d\,k_2^2g''
+4k_1^2k_2^2(dg'''+d'g'').
\tag{4}
\]

Its angular average is a radial total derivative:

\[
\boxed{
\delta_{\rm met}^{\rm cont}
=\frac1{15\pi^2}
\left[r^5d(r^2)g''(r^2)\right]_{r=0}^{r=\infty}.}
\tag{5}
\]

With a positive infrared mass, finite local coupling \(u\), and a covariant UV regulator, both boundaries vanish. Thus the control calculation gives exactly zero, as required by the Ward identity.

For instance, without needing a further UV regulator for this particular boundary test,

\[
g(r^2)=\frac1{r^2+m^2},\qquad
d_u(r)=
\left[
\frac1{8\pi r}\arctan\frac r{2m}
+\frac1{2u}
\right]^{-1}
\]

has both boundaries zero for \(m>0\) and finite \(u\).

## Surface term and infrared subtraction

The limits in (5) cannot be interchanged silently. If one first uses the critical auxiliary propagator with \(u=\infty\) and retains \(m>0\), then

\[
d_\infty(r)=\frac{8\pi r}{\arctan(r/(2m))},
\qquad
r^5d_\infty g''\longrightarrow32
\quad(r\to\infty),
\]

and (5) gives \(+32/(15\pi^2)\). This is the boundary of an unregulated logarithmic self-energy calculation. It is not a physical stress renormalization to be inserted by hand.

Conversely, at strictly zero mass but finite \(u\), the lower boundary equals 32 and the upper boundary vanishes. The raw zero-momentum derivative then gives \(-32/(15\pi^2)\). The massless self-energy is nonanalytic at zero momentum; its derivatives cannot be substituted for the gapped derivatives before matching the missing infrared contact contribution.

The safe numerical procedure is therefore subtraction and addition of the *same* reference integral. In the strict massless limit, the leading continuum angular integrand is

\[
\frac{64}{r^3}
\left(n_2^2-5n_1^2n_2^2\right),
\]

whose spherical average is zero. To resolve a small positive mass on a coarse FFT mesh, one can instead subtract the full massive continuum expression (4), multiplied by a smooth radial cutoff \(\chi(r)\) supported inside the Brillouin zone. Its analytic contribution must then be added back:

\[
I_\chi(m)=
\frac1{15\pi^2}\int_0^\infty dr\,
\chi(r)\frac{d}{dr}\left[r^5d_\infty(r)g''(r^2)\right].
\tag{6}
\]

For compact support this is equivalently the integral with \(-\chi'\) multiplying the bracket. It tends to \(+32/(15\pi^2)\) when \(m\to0\) with \(\chi(0)=1\). Setting this reference contribution to zero would change the prescription and can create an artificial finite metric correction.

The direct lattice integral, its finite-\(m\) limit, and a finite-nonzero-momentum Ward extraction should agree after this reference is handled consistently. Only then can the metric matching be used in the auxiliary-determinant prototype. No numerical value for \(\delta_{\rm met}\), \(c_1\), or \(c_2\) is asserted here.
