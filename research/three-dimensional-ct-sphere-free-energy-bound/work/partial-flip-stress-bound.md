# Stress bound for a partial-flip magnetic theory

## Result and scope

Consider the positive, convergent round-sphere localization integral of compact \(U(N)_0\) SQCD with \(n\) vectorlike pairs of common R charge \(s\in[1/2,1)\). The full normalization is the standard one used in [the SQCD record](nonabelian-localization.md). Write \(t(s)=\tau_{RR}^{\rm chiral}(s,0)\) in the normalization of [the elementary insertion](n2-squashing.md). Then

\[
\boxed{\tau_{RR}^{\rm gauge}
\leq\frac{2N^2}{\pi^2}+2nN\,t(s).}
\]

This is a bound on the stress response of the gauge integral at the specified trial charge. It does not by itself establish a sphere-free-energy inequality or replace the physical F-maximization requirement.

For the magnetic description of half-block meson flips, the remaining \(n^2/2\) meson singlets have charge \(2-2s\). If the two monopole singlets have decoupled, retaining their free contributions gives

\[
\boxed{C_T\leq\frac3{2\pi^2}
\left[\frac{2N^2}{\pi^2}+2nN\,t(s)
+\frac{n^2}{2}t(2-2s)+\frac12\right].}
\]

The negative electric flip determinants are not separate physical tensor factors; the magnetic formula is the dual description with all singlets retained. The proof below is analytic and awaits separate review.

## Dilation identity

Put \(y=1-s\), \(z=y+i\sigma\), and

\[
V_y(\sigma)=-\ell(y+i\sigma)-\ell(y-i\sigma),
\qquad D_y(\sigma)=\sigma V_y'(\sigma)
=-2\pi\sigma\operatorname{Im}[z\cot(\pi z)].
\]

The normalized gauge measure is proportional to

\[
\prod_{i<j}4\sinh^2\!\bigl(\pi(\sigma_i-\sigma_j)\bigr)
\exp\left[-n\sum_iV_y(\sigma_i)\right]\prod_i d\sigma_i.
\]

Scaling all Cartan variables and integrating by parts gives

\[
n\left\langle\sum_iD_y(\sigma_i)\right\rangle
=N+2\left\langle\sum_{i<j}u_{ij}\coth u_{ij}\right\rangle,
\qquad u_{ij}=\pi(\sigma_i-\sigma_j).
\]

Convergence, including the single-eigenvalue tail, is required for this integration by parts. In the usual flavor-symmetric domain a sufficient and sharp generic condition is \(n(1-s)>N-1\).

Using the elementary chiral insertion, separate the pair response as

\[
t(s,\sigma)+t(s,-\sigma)
=\frac2{\pi^2}D_y(\sigma)+R_y(\sigma),
\]

where

\[
R_y(\sigma)=\frac4{3\pi}(3|z|^2-1)
\operatorname{Re}\cot(\pi z)
+\frac43\operatorname{Re}\left[z(1-z^2)\csc^2(\pi z)\right].
\]

The linear root contribution cancels against the vector insertion under the dilation identity. Exactly,

\[
\boxed{\tau_{RR}^{\rm gauge}
=\frac{2N}{\pi^2}
+\frac4{\pi^2}\left\langle\sum_{i<j}
u_{ij}^2\operatorname{csch}^2u_{ij}\right\rangle
+n\left\langle\sum_iR_y(\sigma_i)\right\rangle.}
\]

No squashing variation of the optimized R charge is included: the physical round-sphere R charge is held fixed for the stress response.

## Positive Fourier transform of the residual insertion

For \(0<y\leq1/2\), define

\[
k_y(t)=\frac{
\sinh(2yt)\bigl(2\sinh t\cosh t-t\bigr)
-2y\cosh(2yt)\sinh^2t}{\sinh^4t}.
\]

Then

\[
\boxed{R_y(\sigma)=\frac4{\pi^2}
\int_0^\infty k_y(t)\cos(2\sigma t)\,dt.}
\]

The removable value is \(k_y(0)=2y-8y^3/3\); the kernel decays exponentially at infinity throughout the stated range.

To obtain the representation, use the source integral for the chiral insertion and the potential identity

\[
V_y(\sigma)-V_y(0)
=\int_0^\infty\frac{\sinh(2yt)}{t\sinh^2t}
\bigl[1-\cos(2\sigma t)\bigr]dt.
\]

Put \(q_y(t)=\sinh(2yt)/\sinh^2t\). Integration by parts gives

\[
D_y(\sigma)=\int_0^\infty
q_y'(t)\bigl[\cos(2\sigma t)-1\bigr]dt.
\]

Subtracting \(2D_y/\pi^2\) from the pair insertion produces the displayed kernel. The possible constant term vanishes, because

\[
\int_0^\infty\left[\frac y{t^2}+\frac12q_y'(t)\right]dt
=\left[-\frac yt+\frac12q_y(t)\right]_0^\infty=0.
\]

Positivity is particularly simple. Concavity of \(\tanh\) on the positive axis gives

\[
\tanh(2yt)\geq2y\tanh t
\qquad(0<2y\leq1).
\]

Consequently the numerator of \(k_y\), divided by \(\cosh(2yt)\), is at least

\[
2y\left[\tanh t\bigl(2\sinh t\cosh t-t\bigr)
-\sinh^2t\right]
=2y\tanh t\,[\sinh t\cosh t-t]\geq0.
\]

This proves \(k_y(t)\geq0\). Therefore

\[
R_y(\sigma)\leq R_y(0)=2t(s).
\]

At \(s=1/2\), the residual reduces to the familiar expression
\(R_{1/2}(\sigma)=(1/2+2\sigma^2)\operatorname{sech}^2(\pi\sigma)\).

## Finite-rank bound

Finally, \(u^2\operatorname{csch}^2u\leq1\) for real \(u\). Inserting this and the residual bound into the exact Ward expression gives

\[
\tau_{RR}^{\rm gauge}
\leq\frac{2N}{\pi^2}
+\frac{4}{\pi^2}\frac{N(N-1)}2
+2nN\,t(s)
=\frac{2N^2}{\pi^2}+2nN\,t(s).
\]

Adding the ordinary singlet insertions and using \(C_T=3\tau_{RR}/(2\pi^2)\) proves the result. The next missing ingredient for an analytic exclusion of the entire partial-flip family is a compatible lower bound on the physical maximized \(F\), sufficiently sharp in the middle of the Veneziano interval.


## Final batch synthesis

The subsequent [vectorlike charge-interval bound](vectorlike-charge-bound.md) supplies the previously missing sphere lower bound. Combined with the positive Fourier stress estimate, it proves the target on the strict-interior magnetic branch with 1/4 ≤ 1−s ≤ 1/2 and n(1−s) ≥ N. Earlier statements here leaving that middle interval unresolved describe the preceding saddle-only approach. The finite-rank convergence strip N−1 < n(1−s) < N and other infrared prescriptions remain outside the new proof. This update does not validate the explicitly unproved endpoint-optimizer scaling.
