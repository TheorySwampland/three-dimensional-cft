# Elementary N=2 squashing insertion

## Result

The chiral squashing Hessian needed for finite-rank \(\mathcal N=2\) localization has an elementary closed form. It removes the inner integral in the representation of Nishioka–Yonekura, [arXiv:1303.1522v1](https://arxiv.org/abs/1303.1522v1), equations (3.4)–(3.6).

Use a Coulomb variable \(\sigma\) held fixed as \(b\) changes, with chiral determinant

\[
Z_{\rm ch}(b;r,\sigma)=\Gamma_h\bigl(\sigma+i\omega r;ib,i/b\bigr),
\qquad \omega=(b+b^{-1})/2.
\]

Thus \(Z_{\rm ch}(1;r,\sigma)=\exp\ell(w)\), where \(y=1-r\) and \(w=y+i\sigma\). Define the stress insertion \(t=-(2/\pi^2)\partial_b^2\log Z_{\rm ch}|_{b=1}\). Then

\[
\boxed{
t(r,\sigma)=\frac{2}{3\pi}(3yw-1)\cot(\pi w)
+\frac23w(1-w^2)\csc^2(\pi w).
}
\]

The desired log-determinant Hessian is \(h_{\rm ch}=-(\pi^2/2)t\). The formula is holomorphic in complex \(\sigma\) away from its poles, making it suitable for a justified contour rotation of an oscillatory Chern–Simons integral.

## Derivation

The source integral is

\[
t(r,\sigma)=\frac{2}{\pi^2}\int_0^\infty dx\left[
\frac y{x^2}-\frac{y\cosh(2wx)}{\sinh^2x}
+\frac{(\sinh2x-2x)\sinh(2wx)}{2\sinh^4x}\right].
\]

Let \(t_0(w)\) be the same function with \(y=w\), analytically continued from real \(w\). The integral identity

\[
\int_0^\infty\left[\frac1{x^2}-\frac{\cosh(2wx)}{\sinh^2x}\right]dx
=\pi w\cot(\pi w)
\]

gives

\[
t(r,\sigma)=t_0(w)+\frac{2}{\pi^2}(y-w)\pi w\cot(\pi w).
\]

The convergent series established in [the Wess–Zumino derivation](wess-zumino.md) is

\[
t_0(w)=\left(\frac49+\frac{4}{3\pi^2}\right)w
-\frac8{3\pi^2}\sum_{n\geq1}(n+1)
\bigl[\zeta(2n)-\zeta(2n+2)\bigr]w^{2n+1}.
\]

Summing with \(\sum_{n\geq1}\zeta(2n)w^{2n}=[1-\pi w\cot(\pi w)]/2\) yields

\[
t_0(w)=\frac{2}{3\pi}(3w^2-1)\cot(\pi w)
+\frac23w(1-w^2)\csc^2(\pi w).
\]

Substitution gives the boxed result. The integral derivation is valid initially for \(|\operatorname{Re}w|<1\); analytic continuation supplies the meromorphic expression elsewhere.

## Vector and full integral

For each positive root \(\alpha\), put \(u=\pi\alpha(\sigma)\). The vector determinant is \(4\sinh(bu)\sinh(u/b)\), with

\[
h_{\rm vec}(u)=2u\coth u-2u^2\operatorname{csch}^2u,
\qquad t_{\rm vec}(u)=-\frac2{\pi^2}h_{\rm vec}(u).
\]

For \(SU(2)\), choosing fundamental eigenvalues \((x,-x)\) gives \(\alpha(x)=2x\), and an adjoint chiral has masses \(0,2x,-2x\). Hence

\[
I_r(x)=t(r,0)+t(r,2x)+t(r,-2x)+t_{\rm vec}(2\pi x).
\]

In this variable convention, the classical Chern–Simons exponential and the Cartan measure have no \(b\) dependence. With the sign convention of the source, the round integrand has a factor \(e^{-2\pi i kx^2}\). Every determinant is invariant under \(b\leftrightarrow b^{-1}\), so its first derivative vanishes pointwise at \(b=1\). Consequently

\[
\tau_{RR}=\operatorname{Re}\frac{\int_{\mathcal C} dx\,W_r(x)I_r(x)}
{\int_{\mathcal C} dx\,W_r(x)},
\qquad C_T=\frac3{2\pi^2}\tau_{RR},
\]

where

\[
W_r(x)=e^{-2\pi i kx^2}\,4\sinh^2(2\pi x)
\exp\bigl[\ell(1-r)+\ell(1-r+2ix)+\ell(1-r-2ix)\bigr].
\]

The Weyl factor and the global normalization cancel from this stress ratio but **must be retained when evaluating \(F=-\log|Z|\)**. The contour \(\mathcal C\), any residue terms, and the absence of crossed determinant poles require justification in the particular calculation. The real part is taken after the complex numerator has been divided by the complex partition function.

The physical R charge is determined at the round sphere and held fixed while differentiating with respect to \(b\). One must not re-extremize \(r\) along the squashing deformation. In the alternative convention with \(\sigma\) rescaled by \(\omega\), extra measure and Chern–Simons derivatives appear; mixing the two conventions would give an incorrect insertion.

## Numerical use

At \(w=0\), apparent poles cancel and \(t(r,\sigma)=2y/\pi^2\). A short series should be used nearby to avoid loss of precision. At \(u=0\), \(h_{\rm vec}=0\), with

\[
h_{\rm vec}(u)=\frac43u^2-\frac8{45}u^4+\frac8{315}u^6+O(u^8).
\]

For real \(\sigma\) and \(r=1/2\), the sum over opposite masses simplifies to

\[
t(1/2,\sigma)+t(1/2,-\sigma)
=\frac{2\sigma}{\pi}\tanh(\pi\sigma)
+\left(\frac12+2\sigma^2\right)\operatorname{sech}^2(\pi\sigma).
\]

The companion [program](n2-squashing.py) implements the insertion and its removable limits, and compares representative real and complex masses with the source integral. This supplies an efficient tool for a search; it is not evidence that any specific gauge theory violates the universal bound.
