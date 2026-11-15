# Bessel master for the crossed stress vertex

Status, 2026-11-15: the radial Bessel product and its transverse angular average reduce to a one-dimensional hypergeometric integral with explicit endpoint poles. The finite part and first Laurent coefficient are given in one stated meromorphic prescription. Keeping the Bessel order and Mellin exponent independent also exposes the distinction between a physical spectral-power variation and an ultraviolet regulator. This evaluates an analytic master; it does not determine the complete critical-vector \(c_2\).

## Independent Mellin parameter

For \(a,b>0\), real \(d\), and complex \(\lambda,\nu\), define
\[
\mathcal J_{\lambda,\nu}(a,b,d)=
\int_0^\infty dr\,r^{\lambda-1}K_\nu(ar)K_\nu(br)
\int_{-1}^1dc\,(1-c^2)^2\cos(dcr).
\tag{1}
\]
The integral converges at zero when \(\operatorname{Re}\lambda>2|\operatorname{Re}\nu|\); positive \(a,b\) control infinity. Derive the following identity in that domain and continue meromorphically afterwards. Set
\[
A=\frac\lambda2+\nu,\quad B=\frac\lambda2-\nu,\quad
D(x)=a^2(1-x)+b^2x,\quad
z(x)=\frac{d^2x(1-x)}{D(x)}.
\]
Then
\[
\boxed{
\begin{aligned}
\mathcal J_{\lambda,\nu}
={}&\frac{16}{15}\,2^{\lambda-3}(ab)^\nu
\Gamma(A)\Gamma(B)\\
&\times\int_0^1dx\,[x(1-x)]^{\lambda/2-1}
D(x)^{-A}\,
{}_2F_1\!\left(A,B;\frac72;-z(x)\right).
\end{aligned}}
\tag{2}
\]

Use the Schwinger representation
\[
K_\nu(ar)=\frac12\left(\frac{ar}{2}\right)^\nu
\int_0^\infty du\,u^{-\nu-1}
e^{-u-a^2r^2/(4u)}
\]
for each Bessel function. The Gaussian radial cosine integral produces
\[
\frac12 C^{-A}\Gamma(A)\,
{}_1F_1\!\left(A;\frac12;-\frac{d^2c^2}{4C}\right),
\qquad C=\frac{a^2v+b^2u}{4uv}.
\]
Writing \(u+v=T\) and \(u/T=x\), the \(T\) integral turns \({}_1F_1\) into \({}_2F_1(A,B;1/2;-z c^2)\). Finally,
\[
\int_{-1}^1dc\,(1-c^2)^2c^{2n}
=\frac{16}{15}\frac{(1/2)_n}{(7/2)_n}.
\]
This cancels the hypergeometric denominator \((1/2)_n\) and gives (2). The angular integration therefore requires no separate numerical quadrature.

## Spectral line

For the crossed-vertex family with
\[
\lambda=2s,\qquad \nu=\frac32+s,
\]
equation (2) becomes
\[
\mathcal J_s=P_s\int_0^1dx\,[x(1-x)]^{s-1}f_s(x),
\tag{3}
\]
\[
P_s=\frac{2^{2s+1}}{15}(ab)^{3/2+s}
\Gamma\!\left(\frac32+2s\right)\Gamma\!\left(-\frac32\right),
\]
\[
f_s(x)=D(x)^{-3/2-2s}
{}_2F_1\!\left(\frac32+2s,-\frac32;\frac72;-z(x)\right).
\]
The original radial integral is not convergent anywhere on this entire line: \(\lambda-2\nu=-3\) is fixed. Equation (3) is the continuation of the independently defined master (2), not an assertion of ordinary radial convergence.

Only endpoint singularities remain in the \(x\) representation. Define
\[
E_s=a^{-3-4s}+b^{-3-4s},\qquad
e_s(x)=(1-x)a^{-3-4s}+xb^{-3-4s},
\]
\[
R_s=\int_0^1dx\,[x(1-x)]^{s-1}[f_s(x)-e_s(x)].
\tag{4}
\]
The subtracted bracket vanishes linearly at each endpoint, so \(R_s\) is analytic near \(s=0\). The exact split is
\[
\boxed{\mathcal J_s=P_s\left[\frac12B(s,s)E_s+R_s\right].}
\tag{5}
\]
In particular,
\[
\boxed{
\operatorname*{Res}_{s=0}\mathcal J_s
=\frac{4\pi}{45}
\left[\left(\frac ab\right)^{3/2}
+\left(\frac ba\right)^{3/2}\right].}
\tag{6}
\]

## Laurent coefficient

Write \(E_j=\partial_s^jE_s|_0\), \(R_j=\partial_s^jR_s|_0\), and
\[
P_0=\frac{4\pi}{45}(ab)^{3/2},
\]
\[
p_1=\partial_s\log P_s|_0
=\log(ab)+4-2\gamma_{\rm E}-2\log2,
\qquad
p_2=\partial_s^2\log P_s|_0=2\pi^2-16.
\]
The elementary endpoint derivatives are
\[
E_0=a^{-3}+b^{-3},
\quad E_1=-4(a^{-3}\log a+b^{-3}\log b),
\]
\[
E_2=16(a^{-3}\log^2a+b^{-3}\log^2b).
\]
Using \(\tfrac12B(s,s)=s^{-1}-\zeta(2)s+O(s^2)\), one obtains
\[
\mathcal J_s=\frac{P_0E_0}{s}+J_{\rm fin}+sJ_{\rm lin}+O(s^2),
\]
\[
\boxed{J_{\rm fin}=P_0[E_1+R_0+p_1E_0],}
\tag{7}
\]
\[
\boxed{
J_{\rm lin}=P_0\left[
\frac{E_2}{2}-\zeta(2)E_0+R_1
+p_1(E_1+R_0)+\frac{p_1^2+p_2}{2}E_0
\right].}
\tag{8}
\]
Both remaining integrals converge:
\[
R_0=\int_0^1\frac{f_0-e_0}{x(1-x)}\,dx,
\]
\[
R_1=\int_0^1\frac{
\partial_sf_s|_0-\partial_se_s|_0
+(f_0-e_0)\log[x(1-x)]}{x(1-x)}\,dx.
\tag{9}
\]

There is no need to differentiate a Bessel function with respect to its order. Let
\[
F(z)={}_2F_1\!\left(\frac32,-\frac32;\frac72;-z\right).
\]
An Euler integral gives
\[
F(z)=\frac{15}{4}\int_0^1du\,
\sqrt u(1-u)(1+zu)^{3/2},
\]
\[
\left.\partial_A{}_2F_1(A,-3/2;7/2;-z)\right|_{A=3/2}
=\frac{15}{4}\int_0^1du\,
\sqrt u(1-u)(1+zu)^{3/2}
\left[\log\frac u{1-u}+2\log2-1\right].
\tag{10}
\]
Thus
\[
\partial_sf_s|_0
=2D^{-3/2}\left[
\left.\partial_A{}_2F_1(A,-3/2;7/2;-z)\right|_{3/2}
-\log D\,F(z)\right].
\tag{11}
\]
For independent parameter derivatives in (2), the derivative with respect to \(B\) inserts \(-\log(1+zu)\) in the corresponding Euler integrand. These elementary logarithmic insertions are also suitable for numerical evaluation.

## Prescription distinction

Equations (7)–(8) are Laurent coefficients of the meromorphic continuation specified by (1)–(3). They are not automatically a renormalized spectral-family derivative in another subtraction prescription.

The small-\(r\) cross term responsible for the logarithmic pole is
\[
q_s r^{-1+2s},\qquad
q_s=\frac4{15}\Gamma(3/2+s)\Gamma(-3/2-s)
\left[\left(\frac ab\right)^{3/2+s}
+\left(\frac ba\right)^{3/2+s}\right].
\tag{12}
\]
For a sharp radial split at \(r_0\), its continued integral is \(q_s r_0^{2s}/(2s)\). Subtracting the complete \(s\)-dependent expression differs from subtracting only its residue divided by \(s\), through both a finite term and a first-derivative term. The accompanying power subtractions likewise need the same fixed convention as the other diagrams. A local wavefunction counterterm in the full stress functional is not determined by this master alone.

To separate the physical family parameter from a radial analytic regulator, retain
\[
\nu=\frac32+s,\qquad \lambda=2s+2\epsilon
\tag{13}
\]
in (2). Then
\[
A=\frac32+2s+\epsilon,\quad B=-\frac32+\epsilon,\quad
[x(1-x)]^{\lambda/2-1}=[x(1-x)]^{s+\epsilon-1}.
\]
The endpoint pole lies at \(s+\epsilon=0\). Differentiating in \(s\) at fixed \(\epsilon\), and restricting to \(\epsilon=0\) before differentiating, are therefore different unrenormalized operations. Formula (2) permits the counterterm prescription to be imposed with both parameters still independent. Only after matching that prescription may \(J_{\rm lin}\) be identified with the desired contribution to a physical derivative.

All formulas above assume \(a,b>0\). Limits in which a Feynman-parameter endpoint sends a mass to zero require their own dominated-convergence or subtraction argument before integrating over that parameter.

## Check

On the diagonal \(a=b=M\), \(d=0\), the endpoint subtraction is exact: \(R_s=0\). Put
\[
p=4-2\gamma_{\rm E}-2\log2-2\log M.
\]
Equations (5), (7), and (8) give
\[
\boxed{
\mathcal J_s(M,M,0)
=\frac{8\pi}{45}\left[
\frac1s+p+s\left(\frac{p^2}{2}
+\frac{5\pi^2}{6}-8\right)
\right]+O(s^2).}
\tag{14}
\]
This is a useful exact benchmark for the finite part and spectral-line Laurent coefficient.

A separate check stays in the ordinary convergence domain: \(\lambda=6\), \(\nu=3/2\), \(a=0.4\), \(b=0.7\), \(d=0.3\). Direct radial quadrature, using the exact angular function \((16/15){}_0F_1(;7/2;-d^2r^2/4)\), and the one-dimensional representation (2) both give
\[
\mathcal J_{6,3/2}(0.4,0.7,0.3)
=102.42382281432707822716636496909\ldots,
\]
with an observed difference below \(10^{-33}\) at 35-digit arithmetic. This checks the normalization of (2), not the full-QFT subtraction choice.

## Physical parameter identity

For \(a^2=t(1-t)\), \(b^2=v(1-v)\), \(d=t-v\), let \(T=(1-x)t+xv\). Then
\[
D(x)+d^2x(1-x)=T(1-T).
\tag{15}
\]
A Pfaff transformation may therefore replace the hypergeometric argument \(-z\) by
\[
\frac{z}{1+z}=1-\frac{D(x)}{T(1-T)}\in[0,1].
\]
This bounded argument can help with the remaining Feynman-parameter integration. It does not remove the endpoint qualification following (13).
