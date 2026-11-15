# Finite coupling matching of tetrahedron logarithmic traces

Status, 2026-11-15: the two fixed-vertex logarithmic traces in the strict tetrahedron reduction are matched to a common finite quartic coupling. Their finite constants differ substantially from their separate meromorphic finite parts. This removes that specific ambiguity; it does not finish the tetrahedron because the \(P_S\) and opposite-edge sewings, and the quadratic completion, must use the same subtraction.

## Independent auxiliary deformation

Fix \(Q=\mu\), strip \(Q^3\), and hold the physical critical first vertices \(G'\) and \(H'\) fixed. Introduce an independent deformation of the flat auxiliary propagator:
\[
D_\tau(p)=16\mu^{4\tau}|p|^{a},\qquad a=1-4\tau,
\]
\[
D_{\tau,u}(p)=\left[D_\tau(p)^{-1}+\frac1{2u}\right]^{-1},
\qquad M_\tau^a=\frac u8\mu^{-4\tau}.
\tag{1}
\]
At zero, \(M_0=u/8\) and \(\dot D=-2D\log(p^2/\mu^2)\). This agrees to first order with the scalar spectral family's flat auxiliary deformation because \(h_s'(0)=0\). No change of the metric vertices accompanies (1).

Define
\[
T_{\tau,u}=\operatorname{Tr}[D_{\tau,u}(G'\odot G')],
\quad
N_{\tau,u}=\operatorname{Tr}(D_{\tau,u}H'D_{\tau,u}H').
\]
Then
\[
\partial_\tau T_{\tau,u}|_0=(T_d)_u,\qquad
\tfrac12\partial_\tau N_{\tau,u}|_0=M_u.
\tag{2}
\]
For the momentum regulator used in [the first-vertex note](stress-tetrahedron-response.md), the critical families are \(T^{\rm mom}_{2\tau}\) and \(N^{\rm mom}_{2\tau}\). In particular,
\[
(T_d)_{\rm mom}\simeq-0.000605615468660745,\qquad
M_{\rm mom}=\frac1{90}+\frac{253}{27000\pi^2}.
\tag{3}
\]

## Quadratic norm

The fixed-vertex nonlocal tail is \(c_Np^{-1-8\tau}\), where \(c_N=1/(60\pi^2)\). Applying the actual finite-coupling weight \([1+(p/M_\tau)^a]^{-2}\) gives
\[
N_{\tau,u}-N^{\rm mom}_{2\tau}
=(\mu/M_\tau)^{8\tau}F_N(\tau)+o(1),
\]
\[
F_N(\tau)=\frac1{60\pi^2a}
\Gamma\left(-\frac{8\tau}{a}\right)
\Gamma\left(2+\frac{8\tau}{a}\right).
\tag{4}
\]
This is the same Mellin matching mechanism as [the pillow calculation](stress-spectral-matching.md), with the source vertex held fixed. Its expansion is
\[
F_N(\tau)=-\frac1{480\pi^2\tau}
-\frac1{60\pi^2}
-\left(\frac1{15\pi^2}+\frac1{45}\right)\tau+O(\tau^2).
\tag{5}
\]
Put \(L=\log(M_0/\mu)\). Equation (1) implies
\[
(\mu/M_\tau)^{8\tau}
=1-8L\tau+(32L^2-32L)\tau^2+O(\tau^3).
\]
Consequently
\[
\boxed{
M_u=M_{\rm mom}-\frac1{90}-\frac1{30\pi^2}
+\frac{L}{10\pi^2}-\frac{L^2}{30\pi^2}+o(1).}
\tag{6}
\]
The finite constant after the displayed logarithms are removed is therefore
\[
\boxed{M_*=-\frac{647}{27000\pi^2}
=-0.0024279557709849088\ldots.}
\tag{7}
\]
The subtraction in (6) is derived from finite \(u\); it is not an arbitrary replacement of the positive meromorphic number in (3).

## Crossed logarithmic trace

The position-space normalization of \(D_\tau\), relative to \(D_0\), is
\[
r_D(\tau)=4^{-2\tau}
\frac{\Gamma(2-2\tau)\Gamma(-1/2)}
{\Gamma(-1/2+2\tau)}.
\]
The crossed soft coefficient is \(c_T(\tau)=-r_D(\tau)/(240\pi^2)\). The finite-coupling Stieltjes kernel gives
\[
T_{\tau,u}-T^{\rm mom}_{2\tau}
=(\mu/M_\tau)^{4\tau}F_T(\tau)+o(1),
\]
\[
F_T(\tau)=c_T(\tau)\left[
-\frac\pi a\frac{\Gamma(3)}{\Gamma(a+2)}
\frac1{\cos(2\pi\tau)\sin(4\pi\tau/a)}
\right].
\tag{8}
\]
The numerator simplifies because the source vertex is fixed: the Mellin exponent is \(4\tau\), while \(a+4\tau=1\).

The exact expansion is
\[
F_T(\tau)=\frac1{960\pi^2\tau}
+\frac{\tau}{360}+O(\tau^2).
\tag{9}
\]
Its finite constant is zero. Since
\[
(\mu/M_\tau)^{4\tau}
=1-4L\tau+(8L^2-16L)\tau^2+O(\tau^3),
\]
one obtains
\[
\boxed{
(T_d)_u=(T_d)_{\rm mom}+\frac1{360}
+\frac{L^2-2L}{120\pi^2}+o(1).}
\tag{10}
\]
Thus
\[
\boxed{
(T_d)_*=(T_d)_{\rm mom}+\frac1{360}
\simeq0.00217216230911703.}
\tag{11}
\]
Equations (6) and (10) include the Fourier-normalization residues before continuation. Mixing the position-normalized insertion from the old note with the momentum-normalized norm would not give these constants.

The power tails of the marked first vertices have local coefficients. Their first nonlocal soft tail is the one included in (4) or (8), and higher tails are suppressed by a positive power of \(Q/M_0\). This simple two-vertex matching does not imply that the more complicated opposite-edge graph has no additional soft region: its mixed reference/residual term has a separate nonlocal logarithm, as recorded in [the opposite-reference note](stress-opposite-reference.md).

## Unweighted trace

The scalar-weighted trace needed in the same reduction can be evaluated without quadrature. With \(K_{\rm ren}=\kappa L\log(L/\mu^2)\), the tensor chain integral gives
\[
J(t):=\operatorname{Tr}[\mu^{-2t}L^{1+t}G'']
=\frac{2\Gamma(-3/2-t)\Gamma(5/2)\Gamma(5/2+t)}
{(4\pi)^{3/2}\Gamma(1-t)\Gamma(5+t)}
Q^3(Q/\mu)^{2t}.
\tag{12}
\]
The scalar seagull contributes only local polynomials. Therefore
\[
J(0)=\frac{Q^3}{128},\qquad
J'(0)=\frac{Q^3}{128}\left[2\log\frac Q\mu-\frac{25}{12}\right].
\]
At \(Q=\mu\),
\[
A_{\rm ren}=\operatorname{Tr}(K_{\rm ren}G'')
=\frac{25Q^3}{1152\pi^2}.
\tag{13}
\]
The finite-\(u\) wavefunction term is already known from the mass-subtracted scalar self-energy. It yields
\[
\frac{A_u}{Q^3}=\frac{L}{48\pi^2}+\frac{11}{384\pi^2}+o(1),
\]
\[
\frac{N_u}{Q^3}=\frac{L}{60\pi^2}+\frac1{144\pi^2}+o(1),
\]
\[
\frac{T_u}{Q^3}=-\frac{L}{240\pi^2}
+\operatorname{FP}T_\epsilon^{\rm mom}+o(1).
\tag{14}
\]
The logarithms cancel in \(2\mathcal F_1''=A_u+T_u-N_u\). Using the independently established leading stress coefficient fixes \(\operatorname{FP}T_\epsilon^{\rm mom}=-5/(1152\pi^2)\), consistent with the explicit crossed quadrature. This last equality is a calibration using the known leading coefficient, not a new independent evaluation of that integral.

## Scope

The finite constants in (7), (11), and (14) are components of one common finite-coupling prescription. They must be combined with the matched endpoint convention for \(S=G^3\), the inner-star matching, and the opposite-edge reference/cross subtractions. They are not separately physical observables, and their signs do not establish a tetrahedron bound.

The [companion calculation](stress-tetrahedron-trace-matching.py) reproduces the exact Mellin expansions and scalar-chain derivative:

~~~sh
uv run --with sympy --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/stress-tetrahedron-trace-matching.py
~~~
