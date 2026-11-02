# Critical linear counterterm at finite coupling

Status, 2026-11-01: the remaining flat auxiliary tadpole after scalar mass subtraction is evaluated exactly in the same finite-\(u\) regulator as the prism self-energy. This supplies a counterterm needed for a geometric-saddle metric response. It does not determine the full next-order stress coefficient.

## Finite integral

Use

\[
G(p)=p^{-2},\qquad
D_u(p)=\frac{16M|p|}{M+|p|},\qquad M=\frac u8,
\]

and let \(K_u=G\odot D_u\). The scalar mass subtraction is \(K_u(p)-K_u(0)\). The finite-coupling reduction gives

\[
K_u(p)-K_u(0)
=\frac{4M|p|}{\pi^2}
\int_0^\infty dt\,\frac{t}{M/|p|+t}\,g(t),
\]

\[
g(t)=t\log\frac{t+1}{|t-1|}-2.
\tag{1}
\]

The auxiliary linear counterterm left after this scalar mass subtraction is governed by

\[
\rho_1=
\int_p\frac{K_u(p)-K_u(0)}{p^4}
=\frac1{2\pi^2}\int_0^\infty dp\,\frac{K_u(p)-K_u(0)}{p^2}.
\tag{2}
\]

This integral converges at both ends. A radial cutoff \(\Lambda\), followed by substitution of (1), gives

\[
\rho_1(\Lambda)=
\frac{2M}{\pi^4}
\int_0^\infty dt\,g(t)\log\left(1+\frac{\Lambda t}{M}\right).
\]

The constant term in the large-\(\Lambda\) logarithm disappears because \(\int_0^\infty g(t)\,dt=0\).

The Mellin integral can be evaluated by splitting the range at one and expanding the logarithm:

\[
\mathcal G(s)=\int_0^\infty dt\,t^{s-1}g(t)
=-\frac{\pi\cot(\pi s/2)}{s+1},
\qquad 0<\operatorname{Re}s<2.
\tag{3}
\]

In particular,

\[
\mathcal G(1)=0,\qquad
\mathcal G'(1)=\int_0^\infty g(t)\log t\,dt=\frac{\pi^2}{4}.
\]

Therefore

\[
\boxed{\rho_1=\frac{M}{2\pi^2}=\frac{u}{16\pi^2}.}
\tag{4}
\]

Unlike the divergent quantity \(K_u(0)\), (4) is finite with \(u\) held fixed.

## Role in the critical saddle

Write the real saddle potential as \(\sigma\), with leading action

\[
S_0[\sigma,g]
=\frac12\operatorname{Tr}\log(L_g+\sigma)
-\frac1{4u}\int_g(\sigma-r)^2.
\]

The leading gap equation is

\[
\operatorname{tr}G_\sigma(x,x)-\frac{\sigma-r}{u}=0.
\]

At the next order, the auxiliary determinant obeys

\[
\frac{\delta F_1}{\delta\sigma}
=-\frac12\operatorname{Tr}(K_uG^2)
\]

for a constant saddle variation. The scalar propagator has self-energy \(K_u/N\). Requiring its infinite-volume critical pole to stay at zero gives the saddle correction \(\sigma_1=-K_u(0)\).

Inserting this into the next-order gap equation fixes the original scalar mass parameter:

\[
\boxed{r_1=u\rho_1-K_u(0).}
\tag{5}
\]

Equivalently, after shifting the auxiliary variable to absorb \(\sigma_1\), the corrected order-\(N^0\) metric functional contains

\[
F_{1,\mathrm{crit}}
=F_1-\frac{K_u(0)}2\operatorname{Tr}G
+\frac{\rho_1}{2}\int_g\sigma_0[g],
\tag{6}
\]

up to local constants and the same finite-\(u\) gap prescription.

The first subtraction in (6) removes the scalar mass insertion. The last term removes the remaining auxiliary linear tadpole. Keeping the first while omitting the last does not implement the complete geometry-dependent critical saddle.

## Finite-volume response

At a finite-volume leading saddle, the first TT scalar response vanishes. Suppressing density terms whose momentum dependence is local, the second saddle variation is

\[
\sigma_0''=
\frac{\operatorname{Tr}G_{\rm metric}''}
{\operatorname{Tr}G^2+1/u}.
\]

Consequently the coefficient multiplying the scalar-coincidence Hessian is

\[
\boxed{
K_{\rm crit}
=
\frac{\operatorname{Tr}(K_uG^2)+K_u(0)/u-\rho_1}
{\operatorname{Tr}G^2+1/u}.}
\tag{7}
\]

Thus the saddle contribution is \(-K_{\rm crit}\operatorname{Tr}G_{\rm metric}''/2\), in addition to the direct determinant response.

At \(u=\infty\), the formal expression is \(K_{\rm avg}-\rho_1/\operatorname{Tr}G^2\), where \(K_{\rm avg}=\operatorname{Tr}(KG^2)/\operatorname{Tr}G^2\); the two terms must be taken in a common regulator before their difference is formed. The separate \(u=\infty\) quantity \(K_{\rm avg}-K(0)\) has a linear ultraviolet divergence. The finite-grid probe found precisely this growth, so it must not be interpreted as a finite stress correction.

Equation (4) applies to the specified finite-\(u\) continuum kernel. Its numerical coefficient cannot be copied unchanged to a different lattice ultraviolet regulator; the corresponding critical linear subtraction must be matched there.

## Spectral-power derivative

The pillow reduction also needs the derivative of the critical subtraction when the scalar kernel is deformed to

\[
G_s(p)=\mu^{-2s}(p^2)^{-1+s}.
\]

Here the auxiliary potential couples to \(\phi^2\), so it is added to the inverse fractional kinetic operator; it is not inserted inside \(L\) before taking the spectral power.

The flat bubble and auxiliary propagator are

\[
H_s(p)=\mu^{-4s}h_s|p|^{-1+4s},\qquad
D_s(p)=\frac{2u|p|^a}{|p|^a+M_s^a},
\quad a=1-4s,
\]

\[
h_s=
\frac1{2(4\pi)^{3/2}}
\frac{\Gamma(\frac12+s)^2\Gamma(\frac12-2s)}
{\Gamma(1-s)^2\Gamma(1+2s)},\qquad
M_s^a=2u\mu^{-4s}h_s.
\]

A second use of the Riesz chain integral yields

\[
\boxed{
\rho_1(s)=
\frac{u}{\pi}\,
\frac{c_s}{a}
\left(\frac{M_s}{\mu}\right)^{6s}
\csc\!\left(\frac{\pi(1+2s)}a\right),}
\tag{8}
\]

\[
c_s=
\frac1{(4\pi)^{3/2}}
\frac{\Gamma(-\frac12+2s)\Gamma(\frac12+s)\Gamma(\frac32-3s)}
{\Gamma(2-2s)\Gamma(1-s)\Gamma(3s)}.
\]

For example, one first performs

\[
\int_pG_s(p)^2G_s(p-q)
=\mu^{-6s}c_s|q|^{-3+6s},
\]

with the mass subtraction interpreted by continuation of the convergent difference. The remaining radial integral of \(D_s(q)\) gives the cosecant in (8).

There is a removable zero times pole at \(s=0\):

\[
c_s=-\frac{3s}{8}\,[1+O(s^2)],\qquad
\frac1a\csc\!\left(\frac{\pi(1+2s)}a\right)
=-\frac1{6\pi s}+O(s).
\]

The absence of a relative linear term in \(c_s\) follows from

\[
2\psi(-\tfrac12)+\psi(\tfrac12)-3\psi(\tfrac32)
+2\psi(2)+\psi(1)+3\gamma_{\rm E}=0.
\]

Consequently the needed derivative has no additional finite constant:

\[
\boxed{
\rho_1(s)=\frac{u}{16\pi^2}
\left[1+6s\log\frac{u}{8\mu}+O(s^2)\right],
\qquad
\rho_1'(0)=\frac{3u}{8\pi^2}\log\frac{u}{8\mu}.}
\tag{9}
\]

Equation (9) supplies the auxiliary linear-counterterm derivative for a common finite-\(u\) evaluation of the remaining pillow determinant response.

The Mellin constant in (3) is checked by [stress-critical-linear.py](stress-critical-linear.py).
