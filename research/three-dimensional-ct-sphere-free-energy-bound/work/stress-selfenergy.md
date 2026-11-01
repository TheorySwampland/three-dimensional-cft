# Stress self-energy reduction

Status, 2026-11-01: two auxiliary self-energy subintegrals are reduced to Gamma functions, including the finite nonlocal prism subintegral. These are subintegrals of the stress computation, not the full transverse-traceless response. A separate algebraic reduction isolates a finite quadratic contribution to the tetrahedron response.

## Convention

Use the Fourier measure \(\int_k=d^3k/(2\pi)^3\), with

\[
G(x)=\frac1{4\pi|x|},\qquad
H(x)=\frac1{32\pi^2|x|^2},\qquad
H(k)=\frac1{16|k|},\qquad D(k)=16|k|.
\]

As a Riesz distribution,

\[
D(x)=-\frac{16}{\pi^2|x|^4}.
\]

All amplitudes below use these normalizations. The general chain integral needed here is

\[
\int_k\frac1{(k^2)^\alpha((k+p)^2)^\beta}
=\frac1{(4\pi)^{3/2}}
\frac{\Gamma(\frac32-\alpha)\Gamma(\frac32-\beta)
\Gamma(\alpha+\beta-\frac32)}
{\Gamma(\alpha)\Gamma(\beta)\Gamma(3-\alpha-\beta)}
(p^2)^{\frac32-\alpha-\beta},
\tag{1}
\]

defined first in its convergence domain and then by meromorphic continuation.

## Finite prism subintegral

The flat scalar triangle is

\[
V(p,k,-p-k)=\frac1{8|p||k||p+k|}.
\]

With the momentum-normalized analytic regulator

\[
D_\delta(k)=16\mu^{2\delta}|k|^{1-2\delta},
\]

the two-bridge self-energy subintegral is exactly

\[
\begin{aligned}
S_{{\rm pr},\delta}(p)
&=\int_k V(p,k,-p-k)^2D_\delta(k)D_\delta(p+k)\\
&=
\frac{\mu^{4\delta}|p|^{-1-4\delta}}{2\pi^{3/2}}
\frac{\Gamma(1-\delta)^2\Gamma(-\frac12+2\delta)}
{\Gamma(\frac12+\delta)^2\Gamma(2-2\delta)}.
\end{aligned}
\tag{2}
\]

There is no pole at \(\delta=0\). The expansion is

\[
\boxed{
S_{{\rm pr},\delta}(p)=
-\frac1{\pi^2|p|}
\left[1+\delta\left(6+4\log\frac{\mu}{|p|}\right)+O(\delta^2)\right].}
\tag{3}
\]

The constant six follows without a numerical fit:

\[
-2\psi(1)+2\psi(-\tfrac12)-2\psi(\tfrac12)+2\psi(2)=6.
\]

Equivalently,

\[
\operatorname{FP}\int_k\frac1{|k||p+k|}
=-\frac{|p|}{4\pi^2}.
\]

The real-auxiliary cubic symmetry factor is one half, so the inverse-propagator insertion and corresponding propagator correction are

\[
\frac{\Sigma_{\rm pr}(p)}{H(p)}=-\frac8{\pi^2},
\qquad
\frac{\delta D_{\rm pr}(p)}{D(p)}=\frac8{\pi^2N}.
\tag{4}
\]

The finite part in (3) is fixed by the stated kernel normalization and Riesz prescription. It is a genuine nonlocal subintegral, but it is not by itself an observable \(C_T\) coefficient: a finite auxiliary-field normalization changes its allocation among diagrams and vertices.

The first regulator derivative depends on which amplitude is held fixed. If instead

\[
D_\delta(x)=-\frac{16\mu^{2\delta}}{\pi^2|x|^{4-2\delta}},
\]

then

\[
D_\delta(k)=16a_\delta\mu^{2\delta}|k|^{1-2\delta},
\quad
a_\delta=
-\frac{2^{-1+2\delta}\pi^{3/2}\Gamma(-\frac12+\delta)}
{\pi^2\Gamma(2-\delta)},
\quad a_0=1.
\]

Thus \(\partial_\delta\log a_\delta|_0=3-2\gamma_{\rm E}\), and the constant six in (3) becomes \(12-4\gamma_{\rm E}\). A regulator derivative should therefore never be quoted without its normalization convention.

## Tetrahedron subintegral

Varying one diagonal \(D_{13}\) in \(Q_{\rm x}\) leaves

\[
S_{\rm x}(x_1,x_3)
=\int_{x_2,x_4}G_{12}G_{23}G_{34}G_{41}D_{24}.
\]

A useful meromorphic deformation is

\[
S_{{\rm x},\delta}(r)=
-\frac{\mu^{2\delta}}{16\pi^6}
\int d^3x_2d^3x_4
\frac1{
r_{12}^{1+2\delta}r_{23}
r_{34}r_{41}^{1-2\delta}r_{24}^{4-2\delta}},
\qquad r=|x_{13}|.
\tag{5}
\]

The exponents at \(x_2\) add to three. Integrating that vertex by uniqueness gives

\[
U_\delta=
\pi^{3/2}
\frac{\Gamma(1-\delta)\Gamma(1)\Gamma(-\frac12+\delta)}
{\Gamma(\frac12+\delta)\Gamma(\frac12)\Gamma(2-\delta)}
=-\frac{2\pi}{(1-2\delta)(1-\delta)}.
\]

The remaining chain has both exponents \(3/2-\delta\), giving

\[
V_\delta=
\pi^{3/2}
\frac{\Gamma(\delta)^2\Gamma(\frac32-2\delta)}
{\Gamma(\frac32-\delta)^2\Gamma(2\delta)}.
\]

Consequently

\[
\boxed{
\frac{S_{{\rm x},\delta}(r)}{H(r)}
=
\frac{4}{\pi^{3/2}}
\frac{\Gamma(\delta)^2\Gamma(\frac32-2\delta)}
{(1-2\delta)(1-\delta)\Gamma(\frac32-\delta)^2\Gamma(2\delta)}
(\mu r)^{2\delta}.}
\tag{6}
\]

Its expansion is

\[
\frac{S_{{\rm x},\delta}(r)}{H(r)}
=\frac{16}{\pi^2}
\left[\frac1\delta+3+2\log(\mu r)\right]+O(\delta).
\tag{7}
\]

Since \(F_{2,{\rm x}}=-Q_{\rm x}/8\) contains two equivalent diagonal lines, the corresponding auxiliary inverse-propagator insertion is \(\Sigma_{\rm x}=-S_{\rm x}/2\). Its pole is

\[
\frac{\Sigma_{\rm x}}H\supset-\frac8{\pi^2\delta},
\]

which reproduces the tetrahedral pole coefficient quoted in [Fraser-Taliente, arXiv:2507.16896v2, equation (72)](https://arxiv.org/html/2507.16896v2). The finite constant three in (7) belongs to the specific asymmetric analytic deformation (5). The logarithmic coefficient is fixed by its residue. One cannot replace (5) by a metric-dependent regulator without also specifying its off-flat completion.

For example, subtracting the pole and imposing the finite convention \(S_{{\rm x},{\rm ren}}(r=1/\mu)=0\) gives

\[
S_{{\rm x},{\rm ren}}(r)
=\frac{32}{\pi^2}H(r)\log(\mu r).
\]

This is a renormalized self-energy kernel in a stated convention, not a numerical stress correction.

## Finite tetrahedron quadratic term

The same star–triangle defect \(R\) used in the prism also gives an exact algebraic completion of the tetrahedron. For fixed \(x_1,x_3\), define

\[
F_{13}(z)=G_{1z}G_{3z},\qquad
B_{13}(z)=\frac{512}{G_{13}}H_{1z}H_{3z}.
\]

Then

\[
R_{13z}=G_{13}(F_{13}-HB_{13})(z).
\]

Completing the quadratic form \(\langle F,DF\rangle\), and using the definition of \(R\) once more inside \(\langle B,HB\rangle\), gives

\[
Q_{\rm x}=A+B_0+C_0,
\tag{8}
\]

where

\[
\begin{aligned}
A&=\int_{13}\frac{D_{13}}{G_{13}^2}
\int_{zw}R_{13z}D_{zw}R_{13w},\\
B_0&=128\int_{13z}\frac{D_{13}}{G_{13}}G_{1z}^3G_{3z}^3,\\
C_0&=512\int_{13z}\frac{D_{13}}{G_{13}^2}H_{1z}H_{3z}R_{13z}.
\end{aligned}
\]

This identity uses \(D=H^{-1}\) and one common kernel prescription. At the unregulated flat point \(R_0=0\). The quadratic response of \(A\) is therefore

\[
\boxed{
A''=-16384\pi^2\,\mathcal N_{\rm x},\qquad
\mathcal N_{\rm x}
=\int_{13}H_{13}\int_{zw}R'_{13z}D_{zw}R'_{13w}\ge0.}
\tag{9}
\]

The sign follows because \(H_{13}>0\) pointwise and \(D\) is a positive Fourier multiplier. The pair-collision cancellation in [stress-prism-saddle.md](stress-prism-saddle.md) makes this quadratic form ultraviolet integrable; its remaining infrared estimates follow the same differentiated-box power counting.

In the stress-extraction convention \(\mathcal C\), the contribution of \(-A/8\) is

\[
\mathcal C[-A/8]=
-\frac{1048576\pi^2}{|p|^3}\mathcal N_{\rm x}\le0.
\tag{10}
\]

This isolates another finite nonpositive piece, but (8) also retains \(B_0''\), \(C_0''\), and regulator matching terms. Neither (9) nor (10) is a bound on the full tetrahedron or on \(c_2\).

The elementary numerical checks of the Gamma formulas are reproducible with [stress-selfenergy.py](stress-selfenergy.py).
