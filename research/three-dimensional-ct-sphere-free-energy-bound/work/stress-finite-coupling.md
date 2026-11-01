# Common finite-coupling self-energy prescription

Status, 2026-11-01: three flat-space self-energy submasters have now been evaluated in the same finite-\(u\) local scalar completion. This fixes their relative logarithm and finite-part conventions without switching between unrelated analytic exponent regulators. It does not yet evaluate their second metric response or the complete \(c_2\).

## Setup

Use the action and normalization of [stress-next-order.md](stress-next-order.md):

\[
S=\int d^3x\left[\frac12(\partial\phi_i)^2+
\frac{u}{4N}(\phi_i\phi_i)^2\right],
\qquad G(p)=\frac1{p^2}.
\]

Retaining the local auxiliary quadratic term gives

\[
H_u(p)=\frac1{16|p|}+\frac1{2u},
\qquad
D_u(p)=\frac{16u|p|}{u+8|p|}
=\frac{16M|p|}{M+|p|},\qquad M=\frac u8.
\tag{1}
\]

The infrared CFT is approached by \(|p|/M\to0\). At high momentum \(D_u\) tends to the constant \(2u\), so the two auxiliary self-energy integrals below are ultraviolet convergent. The scalar self-energy needs the explicit mass subtraction \(K_u(p)-K_u(0)\); that difference is convergent. All Fourier integrals use \(d^3k/(2\pi)^3\).

The three calculations use (1), not three separate shifted-exponent schemes. A covariant ultraviolet regulator can still be imposed on the underlying local scalar theory when computing vacuum or metric diagrams; the finite nonlocal subintegrals below are independent of that additional regulator after the displayed mass subtraction.

## Prism

The scalar triangle is \(V(p,k,-p-k)=1/(8|p||k||p+k|)\). Thus

\[
S_{{\rm pr},u}(p)
=\int_k V^2D_u(k)D_u(p+k)
=\frac{4M^2}{p^2}\int_k f_M(k)f_M(p+k),
\qquad
f_M(k)=\frac1{|k|(|k|+M)}.
\tag{2}
\]

The angular integral is elementary. With \(t=|p|/M\),

\[
\int_k f_M(k)f_M(p+k)
=\frac{J(t)}{4\pi^2Mt},
\tag{3}
\]

\[
J(t)=\int_0^\infty\frac{dx}{x+1}
\log\frac{x+t+1}{|x-t|+1}.
\]

Splitting at \(x=t\), or differentiating the resulting dilogarithms, gives the particularly simple identity

\[
J'(t)=\frac{4\log(1+t)}{t(t+2)},\qquad J(0)=0,
\tag{4}
\]

and hence

\[
\begin{aligned}
J(t)={}&-2\operatorname{Li}_2(-t)
-\log(2+t)\log(1+t)\\
&+\operatorname{Li}_2\!\left(\frac{1+t}{2+t}\right)
-\operatorname{Li}_2\!\left(\frac1{2+t}\right).
\end{aligned}
\]

The small-\(t\) expansion is

\[
J(t)=2t-t^2+\frac59t^3-\frac13t^4+O(t^5).
\]

Therefore the convergent finite-\(u\) answer has the explicit infrared expansion

\[
\boxed{
S_{{\rm pr},u}(p)
=\frac{u}{4\pi^2p^2}
-\frac1{\pi^2|p|}
+\frac{40}{9\pi^2u}
-\frac{64|p|}{3\pi^2u^2}
+O(p^2/u^3).}
\tag{5}
\]

The universal nonanalytic term agrees with the Riesz/analytic-regulator calculation in [stress-selfenergy.md](stress-selfenergy.md). Its coefficient is now obtained as a limit of an ordinary convergent integral.

The leading \(u/p^2\) term is not the CFT auxiliary normalization correction. It has the scalar-coincidence/mass-insertion structure: for a scalar propagator with positive mass \(m_\phi\),

\[
H_{m_\phi}(p)=\frac1{8\pi|p|}
\arctan\frac{|p|}{2m_\phi}
=\frac1{16|p|}-\frac{m_\phi}{4\pi p^2}
+O(m_\phi^3/p^4).
\tag{6}
\]

Equivalently, the finite scalar coincidence \(w=-m_\phi/(4\pi)\) appears as \(w/p^2\). Critical mass matching must remove that sector before extracting the CFT term in (5). Equation (5) identifies its coefficient explicitly; it does not silently drop the term by declaring the original integral scaleless.

The cubic symmetry factor gives \(\Sigma_{\rm pr}=\frac12S_{\rm pr}\). After the coincidence subtraction, \(\Sigma_{\rm pr}/H=-8/\pi^2\), in the auxiliary normalization used here.

## Tetrahedron

The scalar box encountered after varying one auxiliary diagonal of \(Q_{\rm x}\) is a parallelogram box. For nonzero \(p\cdot q\),

\[
\begin{aligned}
I_{\square}(p,q)
&=\int_k\frac1{k^2(k+p)^2(k+p+q)^2(k+q)^2}\\
&=\frac1{8|p||q|\,p\cdot q}
\left(\frac1{|p-q|}-\frac1{|p+q|}\right).
\end{aligned}
\tag{7}
\]

The perpendicular configuration is its smooth limit. Equation (7) follows from the three-dimensional box-to-triangle identity in [stress-prism-continuation.md](stress-prism-continuation.md): the opposite pairs of Cayley weights are \(+1/(2p\cdot q)\) and \(-1/(2p\cdot q)\).

The finite-\(u\) self-energy is

\[
S_{{\rm x},u}(p)=\int_qD_u(q)I_\square(p,q).
\]

The angular integration reduces it to

\[
\frac{S_{{\rm x},u}(p)}{H(p)}
=\frac{32m}{\pi^2}\int_0^\infty dt\,
\frac{t}{(m+t)\sqrt{1+t^2}}\,L(t),
\qquad
m=\frac M{|p|},
\tag{8}
\]

\[
L(t)=
\begin{cases}
\operatorname{arsinh}t,&0<t<1,\\
\operatorname{arsinh}(1/t),&t>1.
\end{cases}
\]

For example, before this simplification the angular logarithm is

\[
\log\frac{\sqrt{1+t^2}+1+t}
{\sqrt{1+t^2}+|1-t|}.
\]

Set \(g(t)=tL(t)/\sqrt{1+t^2}\). Since \(g(t)\sim1/t\), the constant after subtracting \(\log m\) is

\[
\int_0^1g(t)\,dt+\int_1^\infty\left[g(t)-\frac1t\right]dt.
\]

Both integrals are elementary:

\[
\int_0^1g(t)\,dt=\sqrt2\,\operatorname{arsinh}1-1,
\]

\[
\int_1^\infty\left[g(t)-\frac1t\right]dt
=1-\sqrt2\,\operatorname{arsinh}1.
\]

They cancel exactly. Thus the common finite-\(u\) prescription fixes

\[
\boxed{
\frac{S_{{\rm x},u}(p)}{H(p)}
=\frac{32}{\pi^2}\log\frac{u}{8|p|}+o(1).}
\tag{9}
\]

The auxiliary inverse-propagator insertion is \(\Sigma_{\rm x}=-S_{\rm x}/2\). The logarithmic coefficient agrees with the tetrahedral pole in the analytic scheme. The zero constant in (9) belongs to the scale \(M=u/8\); changing the subtraction scale changes that finite convention in the usual way.

## Scalar self-energy

The pillow contains the scalar self-energy kernel \(K=G\odot D\). At finite \(u\),

\[
K_u(p)=\int_q\frac{D_u(q)}{(q+p)^2}.
\]

Its mass-subtracted version has the convergent radial representation

\[
K_u(p)-K_u(0)
=\frac{4M|p|}{\pi^2}
\int_0^\infty dt\,\frac{t}{m+t}
\left[t\log\frac{t+1}{|t-1|}-2\right].
\tag{10}
\]

Define \(g_K(t)=t^2\log((t+1)/|t-1|)-2t\). Its large-\(t\) tail is \(2/(3t)\), and a primitive is

\[
\mathcal F(t)=
\frac{t^3}{3}\log\frac{t+1}{|t-1|}
-\frac{2t^2}{3}
+\frac13\log|t^2-1|.
\]

The limit at \(t=1\) is finite, \(\mathcal F(1)=(2\log2-2)/3\), while

\[
\mathcal F(t)-\frac23\log t\longrightarrow\frac29
\quad(t\to\infty).
\]

Consequently

\[
\boxed{
K_u(p)-K_u(0)
=\frac{8p^2}{3\pi^2}
\left[\log\frac{u}{8|p|}+\frac13\right]+o(p^2).}
\tag{11}
\]

The logarithm is the same \(-\gamma_{\phi,1}p^2\log p^2\) with \(\gamma_{\phi,1}=4/(3\pi^2)\) that appears in the analytically regulated kernel. The constant \(p^2\) term is a local wavefunction subtraction. The exact pillow trace identity recorded by the parallel calculation shows that changing this local term alone changes only a local trace contribution when \(H,D,G\) retain their common-kernel relation.

## Reproduction and limitation

[stress-finite-coupling.py](stress-finite-coupling.py) evaluates the convergent one-dimensional formulas and writes [stress-finite-coupling.json](stress-finite-coupling.json). It was run with uv and mpmath. At \(M/|p|=10^4\), the mass-subtracted prism approaches \(-1/\pi^2\), the tetrahedron bracket after subtracting \(\log m\) is \(0.000136621957692\ldots\), and the scalar bracket after subtracting \((2/3)\log m\) is \(0.222222259864\ldots\), approaching \(2/9\).

These calculations remove an ambiguity in comparing flat self-energy subtractions: all three use the same local coupling \(u\). They do not determine the finite curvature response from flat functions alone. To obtain \(c_2\), the finite-\(u\) action, its metric seagull, and its critical mass counterterm still have to be differentiated before the infrared limit. The finite \(-1/(\pi^2|p|)\) term in (5), the logarithm in (9), and the logarithm/local term in (11) are the explicit inputs available for that continuation.
