# Scalar spectral Hessian on the Berger sphere

Status, 2026-11-01: the spectral quantity \([\operatorname{Tr}\log^2(L/\mu^2)]''\) is evaluated below by analytic continuation. This is a geometry-specific result. It cannot be divided by the free-scalar sphere Hessian to obtain its isolated flat-space \(C_T\) contribution, because this spectral functional is not conformally invariant. The flat-space calculation should be used in the flat pillow decomposition.

## Spectral reduction

Take the radius-one Berger metric

\[
ds^2=\frac14\left(\sigma_1^2+\sigma_2^2+(1+\varepsilon)\sigma_3^2\right).
\]

For the conformal scalar operator \(L=-\nabla^2+R/8\), its eigenvalue is

\[
\lambda_{j,m}(\varepsilon)
=4j(j+1)+4\left[(1+\varepsilon)^{-1}-1\right]m^2
+\frac{3-\varepsilon}{4},
\]

with \(j=0,\frac12,1,\ldots\), \(m=-j,\ldots,j\), and left degeneracy \(2j+1\). Thus

\[
\lambda'=-4m^2-\frac14,\qquad \lambda''=8m^2.
\]

Set \(n=2j+1\), \(\lambda_n=n^2-\frac14\), and define the round spectral zeta function

\[
Z(t)=\sum_{n=1}^{\infty}n^2\lambda_n^{-t}.
\]

The elementary magnetic-index sums give

\[
A_n=n\sum_m(\lambda')^2
=n^2\left(\frac{n^4}{5}-\frac{n^2}{2}+\frac{29}{80}\right),
\qquad
B_n=n\sum_m\lambda''=\frac23n^2(n^2-1).
\]

Rewriting these polynomials in \(\lambda_n\) yields the exact meromorphic identity

\[
\boxed{
Z_{\varepsilon\varepsilon}(t)
=t\left[
\left(\frac t5-\frac7{15}\right)Z(t)
+\left(\frac1{10}-\frac{2t}5\right)Z(t+1)
+\left(\frac14+\frac t4\right)Z(t+2)
\right].}
\]

This expression is analytic at \(t=0\). There is no pole requiring an additional finite-part convention there. The required spectral definition is

\[
\mathcal B''=
\left.\partial_t^2Z_{\varepsilon\varepsilon}(t)\right|_{t=0}.
\]

The identities \(Z(0)=Z(1)=0\), \(Z(2)=\pi^2/4\) give

\[
\boxed{
\mathcal B''
=\frac{\pi^2}{8}
-\frac{14}{15}Z'(0)
+\frac15 Z'(1)
+\frac12 Z'(2).}
\]

As a normalization check, the first spectral derivative instead gives

\[
\frac12[\operatorname{Tr}\log L]''
=-\frac12Z'_{\varepsilon\varepsilon}(0)
=-\frac{\pi^2}{32}.
\]

## Convergent evaluation

Let \(H_k=\sum_{r=1}^k1/r\), \(q=1/4\), and define

\[
L_1=\sum_{k=0}^{\infty}q^k
\left[-2\zeta'(2k+2)-H_k\zeta(2k+2)\right],
\]

\[
L_2=\sum_{k=0}^{\infty}q^k
\left[-2(k+1)\zeta'(2k+4)
-((k+1)H_k-k)\zeta(2k+4)\right].
\]

These are the absolutely convergent sums
\(L_1=\sum_{n\ge1}\log\lambda_n/\lambda_n\) and
\(L_2=\sum_{n\ge1}\log\lambda_n/\lambda_n^2\), rewritten for geometric convergence. They give

\[
Z'(0)=-2F_s,\qquad
Z'(1)=-\log4-\frac14L_1,\qquad
Z'(2)=-L_1-\frac14L_2.
\]

The resulting value at \(\mu R=1\) is

\[
\boxed{
\mathcal B''
=0.2931854652870049281874840055311409490145932640273\ldots.}
\]

The intermediate values are

\[
Z'(1)=-1.7626310742479003954237864242557182143097770803737\ldots,
\]

\[
Z'(2)=-1.4141907444969762930408108738990509572322928670483\ldots.
\]

The [calculation](stress-pillow-spectral-scalar.py) uses 120 terms and 90 decimal digits. The [recorded output](stress-pillow-spectral-scalar.json) includes an analytic series-tail bound \(2.36\times10^{-69}\). That bound uses \(H_k\le k\), \(\zeta(2k+a)\le\zeta(2)\), and \(|\zeta'(2k+a)|\le|\zeta'(2)|\) for \(a\ge2\); it bounds truncation rather than arithmetic rounding.

The scale dependence follows directly from the same zeta function:

\[
\boxed{
\mathcal B''(\mu R)
=\mathcal B''(1)+\frac{\pi^2}{8}\log(\mu^2R^2).}
\]

## Geometry limitation

The flat pillow square completion uses \(A_0=\kappa\log(L/\mu^2)\), with \(\kappa=-4/(3\pi^2)\). This equality does not hold for the round-sphere kernel \(A=G^{1/2}K_{\rm ren}G^{1/2}\).

Indeed, the spherical Riesz eigenvalue formula gives, in the finite convention corresponding to the flat subtraction,

\[
A_{0,n}
=\kappa\left[
\psi(n+\tfrac32)+\psi(n-\tfrac12)-\log\mu^2
\right].
\]

The difference from \(\kappa\log(\lambda_n/\mu^2)\) begins at

\[
E_{0,n}=-\frac{2\kappa}{3n^2}+O(n^{-4}).
\]

Consequently the Berger Hessian of the square-completion identity contains an extra \(2\operatorname{Tr}(E_0E'')\). The numerical spectral result above must not be inserted into the flat pillow formula while omitting that term. A preliminary conversion of this number into an isolated flat \(c_2\) contribution was withdrawn for this reason.
