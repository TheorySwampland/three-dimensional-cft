# Scalar logarithmic trace in the tetrahedron response

Status, 2026-11-15: the first-vertex trace \(P_S=\operatorname{Tr}(SS'S')\), \(S=G^3\), is reduced to a one-dimensional vertex and an explicitly subtracted two-dimensional outer integral. In the fixed contact and symmetric momentum-Mellin prescription below, its finite part is approximately \(9.4180\times10^{-10}Q^3\) at \(Q=\mu\). The double pole is exact. This is an evaluated meromorphic subgraph, not a physical tetrahedron coefficient; the common subtraction and completion-residue problem remains with the parent tetrahedron calculation.

## Contact convention and first vertex

Use \(G(x)=1/(4\pi|x|)\), \(q=(0,0,Q)\), and the metric source \(g_{12}=g_{21}=h\). The scalar first vertex is
\[
G'(k,k+q)=\frac{2k_1k_2}{k^2(k+q)^2}.
\]
The scalar composite kernel and its contact convention are
\[
S=G^3,\qquad
S(p)=-\frac1{32\pi^2}\log\frac{p^2}{\mu^2}.
\tag{1}
\]
A finite scalar contact term in \(S\) is therefore fixed, not discarded silently. Its first TT variation vanishes; the nonlocal first vertex is unambiguously \(S'=3G^2G'\).

The Fourier transform of \(G^2\) is \(1/(8|p|)\). Feynman parametrization gives
\[
S'(p,p+q)=\frac{3p_1p_2}{32\pi^2}
\int_0^1dt\int_0^1dx\,
\frac{x^{3/2}}{xA+n},
\]
\[
A=|p+(1-t)q|^2,\qquad n=t(1-t)Q^2.
\tag{2}
\]
The metric numerator is transverse to \(q\), so its shift generates only \(p_1p_2\); the isotropic tensor term vanishes. Equation (2) is ultraviolet convergent in this TT channel.

Integrating \(x\) gives the single-parameter expression
\[
\boxed{
S'(p,p+q)=\frac{p_1p_2}{16\pi^2}J(p,q),\qquad
J=\int_0^1dt\left[
\frac1A-\frac{3n}{A^2}
+\frac{3n^{3/2}}{A^{5/2}}\arctan\sqrt{\frac A n}
\right].}
\tag{3}
\]
The apparent singularities as \(A\to0\) cancel. For numerical work put \(y=n/A\) and use
\[
1-3y+3y^{3/2}\arctan(y^{-1/2})
=\sum_{j=0}^{\infty}\frac{3(-1)^j}{2j+5}y^{-j-1}
\]
at large \(y\). The constant-metric limit is \(J(p,0)=1/p^2\), reproducing the derivative of (1).

## Positive symmetric representation

Set \(Q=1\), \(r=|p|\), \(r'=|p+q|\), \(u=r+r'\geq1\), and \(v=r-r'\in[-1,1]\). There are two useful positive representations:
\[
\boxed{
J(u,v)=3\int_{L_0}^{\infty}
\frac{L\,dL}{[1+2rr'(\cosh L-\cosh L_0)]^{5/2}},
\qquad L_0=\left|\log\frac{r'}r\right|,
\tag{4}
\]
and
\[
\boxed{
J(u,v)=6\int_0^1dt\,
\frac{(1-t)^{3/2}}{B(t)}
\frac{\operatorname{atanh}\sqrt{A(t)/B(t)}}{\sqrt{A(t)/B(t)}},}
\]
\[
A(t)=t+v^2(1-t),\qquad B(t)=t+u^2(1-t).
\tag{5}
\]
The quotient is interpreted as one when its argument vanishes. These formulas avoid cancellation between the three terms in (3).

For a derivation, integrate \(t\) first in (2). With
\[
\Delta=[1+(u^2-1)x][1-(1-v^2)x],\qquad
E=1+\frac{u^2+v^2-2}{2}x,
\]
the integral is \(2L(x)/\sqrt\Delta\), where
\[
L(x)=\log\frac{E+\sqrt\Delta}{2xrr'},\qquad
L'(x)=-\frac1{x\sqrt\Delta}.
\]
The identity \(E^2-\Delta=4x^2r^2r'^2\) gives
\(x=[1+2rr'(\cosh L-\cosh L_0)]^{-1}\), proving (4). Substituting
\(z=2rr'(\cosh L-\cosh L_0)\) and then \(t=z/(1+z)\) gives (5).

An exact benchmark is
\[
\boxed{J(1,0)=9\,\mathrm{Catalan}-\frac{11}{2}
=2.74369034759497113549\ldots.}
\tag{6}
\]
Here (4) reduces to \(12\int_0^\infty x\,\operatorname{sech}^5x\,dx\); integration by parts reduces it to the standard Catalan integral.

The positive representation also gives pointwise estimates. If
\[
I(u)=\int_0^1\frac{w^{3/2}\,dw}{1+(u^2-1)w},
\]
then
\[
6I(u)\leq J(u,v)
\leq4I(u)+\frac4{3(u^2-v^2)}
\leq\frac4{u^2-v^2}=\frac1{rr'}.
\tag{7}
\]
The first two inequalities use \(1\leq\operatorname{atanh}k/k\leq1+k^2/[3(1-k^2)]\). They are vertex bounds, not bounds on the subtracted logarithmic trace.

## Independent outer regulator

Keep the first vertex fixed and introduce a separate symmetric momentum regulator:
\[
\mathcal N_S(\epsilon;\rho)
=\int_p\left(\frac{rr'}{\rho^2}\right)^{-\epsilon}
|S'(p,p+q)|^2.
\tag{8}
\]
The regulator scale \(\rho\) is logically distinct from the contact scale \(\mu\) in (1). At \(\rho=\mu\), symmetry under \(p\mapsto-p-q\) gives
\[
P_{S,\epsilon}=\frac1{32\pi^2}\partial_\epsilon\mathcal N_S(\epsilon;\mu).
\tag{9}
\]
For \(\rho\ne\mu\), the right-hand side is instead
\[
\frac1{32\pi^2}
\left[\partial_\epsilon\mathcal N_S(\epsilon;\rho)
-2\log(\rho/\mu)\mathcal N_S(\epsilon;\rho)\right].
\]
Thus the finite contact normalization and the outer continuation are specified separately. The numerical value below takes \(Q=\rho=\mu=1\).

Prolate coordinates and azimuthal averaging give
\[
\mathcal N_S(\epsilon;1)=4^\epsilon
\int_1^\infty du\int_{-1}^{1}dv\,
(u^2-v^2)^{-\epsilon}\mathcal K(u,v),
\]
\[
\mathcal K(u,v)=
\frac{(u^2-v^2)(u^2-1)^2(1-v^2)^2}{4096\pi^2}
\left[\frac{J(u,v)}{16\pi^2}\right]^2.
\tag{10}
\]
The family is defined first where the outer integral converges and then continued. The TT factors make the two soft external endpoints integrable in a strip overlapping ultraviolet convergence.

## Ultraviolet subtraction

Write \(\chi=1/(256\pi^6)\). The integrated density has
\[
\int_{-1}^1dv\,\mathcal K(u,v)
=a_0u^2+a_2+\frac{a_3}{u}
+\frac{a_4}{u^2}+\frac{a_5}{u^3}+O(u^{-4}),
\]
\[
a_0=\frac{\chi}{240},\qquad
a_2=-\frac{11\chi}{560},\qquad
a_3=\frac{9\pi^2}{16}a_0=\frac3{327680\pi^4},
\]
\[
a_4=-\frac{11\chi}{11340},\qquad a_5=-\frac97a_3.
\tag{11}
\]
In particular, the logarithmic divergence is nonzero.

One way to obtain these coefficients is to write (2) as an expectation with \(x\sim\mathrm{Beta}(3/2,1)\). For \(c=p_z/r\),
\[
r^2J
=1-\frac c r+\frac{-5/6+4c^2/3}{r^2}
+\frac{9\pi^2}{256r^3}+\cdots.
\]
The last displayed term is the soft-\(x\) contribution. It follows from the beta connection coefficient \(B(5/2,-3/2)B(5/2,5/2)/B(3/2,1)\), and cannot be obtained by a fixed-\(x\) Taylor expansion. The higher hard coefficients in (11) are obtained after this soft term is separated.

Define the convergent remainder
\[
\begin{aligned}
R(\epsilon)=\int_1^\infty du\bigg[
&\int_{-1}^1dv\,(u^2-v^2)^{-\epsilon}\mathcal K(u,v)\\
&-a_0u^{2-2\epsilon}
-\left(a_2+\frac{\epsilon a_0}{7}\right)u^{-2\epsilon}
-a_3u^{-1-2\epsilon}\bigg].
\end{aligned}
\]
Then the complete meromorphic family is
\[
\boxed{
\mathcal N_S(\epsilon;1)=4^\epsilon
\left[R(\epsilon)+\frac{a_0}{2\epsilon-3}
+\frac{a_2+\epsilon a_0/7}{2\epsilon-1}
+\frac{a_3}{2\epsilon}\right].}
\tag{12}
\]
The \(\epsilon a_0/7\) term comes from expanding the outer momentum weight; dropping it changes the finite logarithmic trace.

If \(R_0=R(0)\), \(R_1=R'(0)\), define
\[
C_0=R_0-\frac{a_0}{3}-a_2,\qquad
C_1=R_1-\frac{2a_0}{9}-2a_2-\frac{a_0}{7}.
\]
The Laurent coefficients are
\[
\boxed{
\mathcal N_S(\epsilon;1)
=\frac{a_3}{2\epsilon}
+\left(C_0+\frac{a_3\log4}{2}\right)
+\epsilon\left(C_1+C_0\log4+\frac{a_3\log^24}{4}\right)
+O(\epsilon^2).}
\tag{13}
\]
Therefore
\[
\boxed{
P_{S,\epsilon}
=-\frac3{20971520\pi^6\epsilon^2}
+\frac{C_1+C_0\log4+a_3\log^24/4}{32\pi^2}
+O(\epsilon).}
\tag{14}
\]
There is no simple pole when the two scales are equal. This cancellation follows from differentiating the complete Laurent family, not from subtracting a logarithmic insertion pointwise.

## Convergent numerical integral

The code evaluates (3) with its stable large-\(n/A\) series. It uses (5) as an independent positive vertex implementation. The derivative of the remainder is evaluated directly, avoiding a small-\(\epsilon\) difference.

For tail control, the integrands of \(R_0\) and \(R_1\) obey
\[
R_0:\quad \frac{a_4}{u^2}+\frac{a_5}{u^3}+O(u^{-4}),
\]
\[
R_1:\quad
\frac{-2a_4\log u+\ell_2}{u^2}
+\frac{-2a_5\log u+a_3/7}{u^3}
+O(u^{-4}\log u),
\qquad \ell_2=-\frac{83\chi}{30240}.
\tag{15}
\]
The program adds the integrals of these terms beyond its outer cutoff. They are asymptotic corrections, not an interval certificate.

| Outer cutoff | Finite \(P_S\), stable arctangent vertex |
| --- | --- |
| 16 | \(9.4210163\times10^{-10}\) |
| 32 | \(9.4185012\times10^{-10}\) |
| 64 | \(9.4180776\times10^{-10}\) |
| 128 | \(9.4180112\times10^{-10}\) |
| 256 | \(9.4180014\times10^{-10}\) |

At cutoff 256 the norm Laurent coefficients are approximately
\[
\mathcal N_S(\epsilon;1)=
\frac{4.6993937323078933\times10^{-8}}{\epsilon}
+1.13568676\times10^{-7}
+2.97446233\times10^{-7}\epsilon+\cdots.
\]
The reported trace value is accordingly
\[
\boxed{\operatorname{FP}P_S\simeq9.4180\times10^{-10}
\quad(Q=\rho=\mu=1).}
\tag{16}
\]

At cutoff 64 the positive symmetric vertex (5), using 1024 Jacobi nodes, gives \(9.41807855\times10^{-10}\), compared with \(9.41807757\times10^{-10}\) from (3). The outer tail is larger than this vertex-representation difference. No precision beyond the displayed convergence evidence is asserted.

## Explicit endpoint contact shift

The finite-coupling endpoint matching may instead specify
\[
S_{+2}(p)=\frac{2-\log(p^2/\mu^2)}{32\pi^2}
=S(p)+\frac1{16\pi^2}I.
\tag{17}
\]
With the same TT first vertex and the same outer regulator retained, this change is exactly
\[
P_{S,+2,\epsilon}
=P_{S,\epsilon}+\frac1{16\pi^2}\mathcal N_S(\epsilon;1).
\]
It is a contact insertion, not a new derivative of a regulator normalization. Thus the double pole in (14) is unchanged and the simple pole becomes
\[
\frac3{10485760\pi^6\epsilon}.
\]
Using the same finite coefficients as above gives
\[
\boxed{
\operatorname{FP}P_{S,+2}\simeq1.66098218\times10^{-9},\qquad
\operatorname{FP}(P_{S,+2}-P_S)\simeq7.19182044\times10^{-10}.}
\tag{18}
\]
Equations (16) and (18) are deliberately kept separate. If an outer regulator normalization is also changed, its residue-induced finite term must be added separately; it is not part of the fixed-regulator contact shift (17).

Reproduction:

~~~sh
uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-tetrahedron-scalar-trace.py --cutoff 256 --nt 512 --nv 128 --nu 48
~~~

Changing the finite contact in \(S\), the outer regulator normalization, or the order of subgraph continuation can shift this individual finite part. Equations (1), (8), and (12) fix those choices explicitly. Combining (16) with the other tetrahedron terms still requires the common matching addressed in [the tetrahedron response](stress-tetrahedron-response.md). No sign of the complete tetrahedron or bound on physical \(c_2\) is inferred from this isolated positive finite value.
