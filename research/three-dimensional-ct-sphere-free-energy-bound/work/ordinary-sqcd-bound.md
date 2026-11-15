# Ordinary SQCD sphere bound

Status, 2026-11-15: the scalar sphere bound holds for standard \(\mathcal N=2\), compact \(U(N)_0\) SQCD with \(n\geq2N\) vectorlike fundamental flavors, zero masses and FI parameter, and no superpotential. The proof below establishes a stronger coefficient at every finite rank, including the physical R-charge interval. It uses the usual localization and infrared SCFT framework, with the full gauge measure; the new derivation awaits independent review.

## Result

Define

\[
L=\log2-\frac{\pi^2}{750(1-\pi^2/800)},\qquad
h=\log\frac{11}{10}.
\]

For every integer \(N\geq1\), \(n\geq2N\),

\[
\boxed{
F\geq c_{\rm SQCD}C_T+\log\frac\pi2,
\qquad
c_{\rm SQCD}
=\frac{\pi^4(L+h/2)}{3(1/2+3\pi^2/10)}
=6.825141269832\ldots>k_s.
}
\]

The underlying estimates are

\[
F\geq LnN+hN^2+\log(\pi/2),\qquad
C_T\leq\frac3{\pi^4}\left[N^2+\frac{3\pi^2}{10}nN\right].
\]

They also give the explicit target gap

\[
\boxed{F-k_sC_T>0.022981\,N^2+\log(\pi/2).}
\]

For the neighboring flavor count \(n=2N-1\), a sharpened version proves the target for every \(N\geq12\). Its finite-rank gap is displayed below. The small remaining ranks on that line and the full interval \(N<n<2N-1\) are not covered by this theorem.

The main new ingredient is a global comparison at the actual F extremum. Strict concavity follows from a center-of-mass Ward identity even though the determinant potential is not pointwise convex in the whole charge domain. A scaled determinant comparison then supplies a positive rank-squared gain beyond the trial charge \(r=1/2\).

## Localization input

Write \(a=1-r\), where \(r\) is the common quark charge, and put

\[
f(a)=-\ell(a),\qquad
V(a,x)=-\ell(a+ix)-\ell(a-ix).
\]

The full normalized integral is

\[
Z(a)=\frac1{N!}\int_{\mathbb R^N}d^Nx\,
\Delta_{\sinh}(x)^2
\exp\left[-n\sum_iV(a,x_i)\right],
\qquad
\Delta_{\sinh}(x)^2=\prod_{i<j}4\sinh^2\pi(x_i-x_j).
\]

It converges for \(na>N-1\), with \(0<a<1\). Charge conjugation fixes topological R mixing to zero. The standard SQCD operator and accidental-symmetry interpretation is described in [Safdi–Klebanov–Lee, arXiv:1212.4502v3, Section 2](https://arxiv.org/html/1212.4502v3#S2); the localization extremization principle is [Jafferis, arXiv:1012.3210](https://arxiv.org/abs/1012.3210). The arguments below establish the required global maximum and charge interval within this framework instead of assuming that every local extremum is a global maximum.

The squashing response and target normalization remain those of [the elementary insertion](n2-squashing.md). The [extended Fourier positivity](gauge-charge-continuation.md) gives

\[
C_T(a)\leq\frac3{\pi^4}\left[N^2+\pi^2nN\,t_0(a)\right],
\qquad 0<a\leq3/4,
\]

where \(t_0(a)=\tau_{RR}^{\rm chiral}(1-a,0)\). The physical round-sphere R charge is held fixed when taking the squashing derivative.

## Global concavity

Let \(W_a\) be the unnormalized integrand and let

\[
\mathcal D=\sum_i\partial_{x_i}.
\]

The hyperbolic Vandermonde depends only on differences, so

\[
\mathcal D\log W_a=-n\sum_iV_x(a,x_i),\qquad
\mathcal D^2\log W_a=-n\sum_iV_{xx}(a,x_i).
\]

Integrating \(\mathcal D^2W_a\) gives

\[
n\left\langle\sum_iV_{xx}\right\rangle
=n^2\left\langle\left(\sum_iV_x\right)^2\right\rangle.
\]

The potential is harmonic, \(V_{aa}=-V_{xx}\). Consequently

\[
\boxed{
F''(a)
=-n^2\left\langle\left(\sum_iV_x\right)^2\right\rangle
-n^2\operatorname{Var}\!\left(\sum_iV_a\right)<0.
}
\]

All derivatives are integrable on compact subintervals of \((N-1)/n<a<1\). The center translation is tangent to eigenvalue-collision strata, and the Vandermonde vanishes there; there is no omitted collision boundary term. At infinity the strict convergence margin gives exponential decay. Strictness follows because the center-of-mass dependence is nonconstant on a set of positive measure.

Thus every interior stationary point of the raw SQCD functional is its unique global maximum on the entire connected convergence interval. This statement does not assume pointwise \(V_{xx}>0\), which in fact fails in the tails when \(a>1/2\).

## Physical charge interval

For every \(n\geq2N-1\), both \(a=1/2\) and \(a=3/4\) lie inside the convergence domain. At the first endpoint,

\[
F'(1/2)=2\pi n\left\langle\sum_i x_i\tanh\pi x_i\right\rangle>0.
\]

The second endpoint has a useful finite-rank Ward proof. In the remainder of this section set \(a=3/4\), and define

\[
s(x)=\operatorname{sech}(2\pi x),\qquad
t(x)=\tanh(2\pi x),\qquad
P(x)=V_a(a,x)=2\pi[xt(x)-a s(x)].
\]

Direct differentiation gives

\[
xV_x(a,x)=aP(x)+2\pi(a^2+x^2)s(x).
\]

For \(u_i=\tanh(\pi x_i)\), integration of \(\sum_i\partial_{x_i}(u_iW_a)\) gives exactly

\[
n\left\langle\sum_i u_iV_x(a,x_i)\right\rangle
=\pi\left[N^2-\left\langle\left(\sum_i u_i\right)^2\right\rangle\right].
\]

Here the root terms use \((u_i-u_j)\coth\pi(x_i-x_j)=1-u_iu_j\). Since

\[
\frac{uV_x}{\pi}=2a(1-s)+2xu s\geq2a(1-s),
\]

one obtains

\[
\left\langle\sum_i s_i\right\rangle
\geq N-\frac{N^2}{2an}.
\]

The ordinary dilation identity and \(v\coth v\leq1+|v|\) give

\[
n\left\langle\sum_i x_iV_x\right\rangle
\leq N^2+2\pi(N-1)\left\langle\sum_i|x_i|\right\rangle.
\]

Put \(c=1/(2\pi e)\). The elementary bound

\[
|x|\leq\frac{P(x)}{2\pi}+(a+c)s(x)
\]

follows from \(|x|(1-\tanh(2\pi|x|))/s(x)=|x|e^{-2\pi|x|}\leq c\). Combining the identities yields

\[
(na-N+1)\left\langle\sum_iP_i\right\rangle
\leq N^2-2\pi K\left\langle\sum_i s_i\right\rangle
-2\pi n\left\langle\sum_i x_i^2s_i\right\rangle,
\]

\[
K=na^2-(N-1)(a+c)>0\qquad(n\geq2N-1).
\]

The right side is strictly negative. For \(n\geq2N\), a simple explicit bound is

\[
N^2-2\pi K\left\langle\sum_i s_i\right\rangle
\leq\left(1-\frac\pi2+\frac2{3e}\right)N^2
-\left(\pi+\frac2{3e}\right)N<0.
\]

To include \(n=2N-1\), retain the exact lower estimate \(N-N^2/(2an)\). The product with \(K\) increases with \(n\); at its lowest allowed value, negativity is equivalent to

\[
Q(N)=
\left(3\pi-\frac4e-6\right)N^2
+\left(3-\frac{3\pi}{4}+\frac7e\right)N
-\frac{9\pi}{8}-\frac3e>0.
\]

Both nonconstant coefficients are positive, using \(3<\pi<4\) and \(e>2\), while \(Q(1)=9\pi/8-3>0\). Therefore \(F'(3/4)<0\) for every \(n\geq2N-1\).

Strict concavity and the endpoint signs prove

\[
\boxed{1/2<a_*<3/4\qquad(n\geq2N-1).}
\]

The mesons then have charge \(2r_*=2-2a_*>1/2\), and the monopoles have charge \(na_*-N+1>1/2\). These generators of the standard SQCD chiral ring therefore do not require a free-field correction on this branch. At \(n\geq2N\), the monopole charge is in fact greater than one. The usual localization/SCFT identification gives \(F_{\rm physical}=F(a_*)\), so every convergent trial charge supplies a legitimate lower bound on the physical sphere value.

## Scaled determinant comparison

The exact potential representation is

\[
V(a,x)-2f(a)
=\int_0^\infty\frac{\sinh(2at)}{t\sinh^2t}
[1-\cos(2xt)]\,dt.
\]

For every \(t>0\), the function \(g(u)=\log\sinh(te^u)\) is strictly convex:

\[
g''(u)=z\coth z-z^2\operatorname{csch}^2z>0,
\qquad z=te^u.
\]

Thus \(\sinh(bt)\sinh(t/b)\geq\sinh^2t\) for \(b>0\). Using \(b=2a\) inside the positive integral gives

\[
\boxed{V(a,x)\geq2f(a)+\log\cosh(2a\pi x),\qquad0<a<1.}
\]

For \(a\geq1/2\), set \(y_i=2ax_i\). The Cartan Jacobian and

\[
\left|\sinh\frac{u}{2a}\right|
\leq\frac1{2a}|\sinh u|
\]

give a total factor \((2a)^{-N^2}\). Therefore, whenever the comparison integral converges,

\[
Z(a)\leq (2a)^{-N^2}
e^{nN[\log2-2f(a)]}Z^{\rm sech}_{N,n}.
\]

Equivalently,

\[
\boxed{
F(a)\geq F(1/2)+N^2\log(2a)+nN[2f(a)-\log2].
}
\]

All normalization factors are retained. In particular, the rank-squared term includes the Cartan Jacobian as well as the root determinant; replacing it by a rank term would lose the useful gain.

## Uniform bound above twice the rank

At \(a_0=11/20\), write \(\epsilon=a_0-1/2=1/20\). Since

\[
f(a_0)=\frac{\log2}{2}
-\int_0^\epsilon\pi(1/2+u)\tan(\pi u)\,du,
\]

and \(\tan(\pi u)\leq\pi u/(1-\pi^2/800)\), one has \(2f(a_0)\geq L\). Combine the global maximum, scaled determinant estimate, and the [balanced Selberg bound](nonabelian-localization.md)

\[
F(1/2)=F^{\rm sech}_{N,n}\geq nN\log2+\log(\pi/2),\qquad n\geq2N.
\]

This proves \(F_{\rm physical}\geq LnN+hN^2+\log(\pi/2)\).

The one-chiral series has negative nonlinear coefficients, so \(t_0\) is concave on \((0,1)\). Its tangent at \(a=2/3\) has positive slope and bounds it from above. On \([1/2,3/4]\), the tangent's largest value is

\[
t_0(2/3)+\frac1{12}t_0'(2/3)
=\frac4{2187}\left[153+\sqrt3\left(10\pi-\frac{81}\pi\right)\right]
=0.297679634929\ldots<\frac3{10}.
\]

Thus the previously established stress estimate gives the bound at the beginning of this note. For \(z=N/n\leq1/2\), the ratio of the two homogeneous bounds is

\[
\frac{\pi^4(L+hz)}{3(z+3\pi^2/10)}.
\]

It decreases with \(z\), since \(L>3\pi^2h/10\); its minimum is the stated \(c_{\rm SQCD}\).

For the direct gap, the coefficient \(A=L-9k_s/(10\pi^2)\) is positive. Therefore

\[
D\geq A nN+\left(h-\frac{3k_s}{\pi^4}\right)N^2+\log(\pi/2)
\geq\delta N^2+\log(\pi/2),
\]

\[
\delta=2L+h-\frac{3k_s}{\pi^4}-\frac{9k_s}{5\pi^2}
=0.022981189287\ldots>0.022981.
\]

The [rational certificate](ordinary-sqcd-bound.py) proves the constant signs without numerical quadrature. It reuses the elementary \(\pi,\log2,\zeta(3)\) intervals from the previous charge continuation.

## Neighboring flavor count

For \(n=2N-1\), the [arcsine endpoint](gauge-charge-continuation.md) gives

\[
F(1/2)=[2N(N-1)+1]\log2.
\]

Use the trial value \(a_1=23/40\) and define

\[
L_1=\log2-
\frac{99\pi^2}{32000(1-9\pi^2/3200)},\qquad
h_1=\log\frac{23}{20}.
\]

The same tangent bound on \(\tan\) proves \(2f(a_1)\geq L_1\). The sphere comparison becomes

\[
F\geq L_1nN+h_1N^2-(N-1)\log2.
\]

A slightly sharper stress bound is \(t_0(a)<733/2500=0.2932\) on \([1/2,3/4]\). To certify it, use the increasing tangent at \(2/3\) for \(a\leq3549/5000\), and the decreasing tangent at \(3/4\) for \(a\geq3549/5000\). Both tangent values at the joining point are less than \(733/2500\); the exact trigonometric values and rational sign checks are in the companion program.

Putting \(A_1=L_1-3k_s(733/2500)/\pi^2\), the direct gap satisfies

\[
D\geq\left(2A_1+h_1-\frac{3k_s}{\pi^4}\right)N^2
-(A_1+\log2)N+\log2
>\frac{59037N^2-756226N+693147}{10^6}.
\]

At \(N=12\), the last polynomial equals \(119763/10^6>0\). Its forward difference is \((118074N-697189)/10^6>0\) for every larger rank. This proves the target for the entire stated neighboring-flavor sequence, without a rank scan.

## Magnetic continuation

The prior positive-charge theorem also has a direct ordinary-SQCD application below the range above. In an Aharony description, let the electric rank be \(N\), the magnetic rank be \(m=n-N>0\), and the electric quark charge be \(r\in[1/4,1/2]\). Magnetic quarks have charge \(1-r\), the \(n^2\) mesons have charge \(2r\), and the two electric monopole singlets have charge

\[
v=n(1-r)-N+1.
\]

The magnetic weighted flavor count is \(nr=m+1-v\). If \(1/2\leq v\leq1\), the [vectorlike interval theorem](vectorlike-charge-bound.md) applies to the gauge integral, and every singlet is in the positive Wess–Zumino interval. This proves the target on that physical branch at every magnetic rank. If the monopoles have instead decoupled as two free chirals, their coupling to the magnetic monopoles is irrelevant only when \(nr-m+1>3/2\). That condition also lies inside the proved positive-gauge regime, with the free contributions retained.

For \(1<v\leq3/2\), the singlets have negative localization contributions. The mesons compensate them at every rank, not just above the threshold of the gauge-only half-strip theorem. It suffices to consider \(n<2N\), since the main electric theorem covers the complementary range. Then \(n\geq2m+1\). Set

\[
\alpha=\log2-\frac{3k_s\beta}{2\pi^2},\quad
\beta=\frac54-\frac{13}{6\pi},\quad
B=\frac{3k_s}{\pi^4},\quad
z=\frac{3\zeta(3)}{2\pi^2},\quad
g=1-\frac{3k_s}{4\pi^2}.
\]

For a one-chiral gap \(d(y)=f(y)-[3k_s/(2\pi^2)]t_0(y)\), \(0\leq y\leq1/2\), the Wess–Zumino bound and \(t_0(y)\geq y/2\) imply \(d(y)\geq zy\). Conversely, \(f(y)\leq y\) implies \(d(y)\leq gy\). The meson parameter is \(y_M=1-2r\), while the reflected monopole-singlet parameter is \(v-1\). Thus

\[
D_{\rm meson}\geq zn[n-2m-2+2v],\qquad
D_{V_+,V_-}\geq-2g(v-1).
\]

The normalized half-strip estimate for the gauge sector, before imposing a rank threshold, now gives

\[
D_{\rm full}\geq
(2\alpha-B)m^2+[2\alpha(1-v)-\log2]m+\log2
+z(2m+1)(2v-1)-2g(v-1).
\]

The meson lower estimate increases with \(n\geq2m+1\), so the displayed replacement by its lowest allowed flavor number is valid. For \(m\geq2\), the right side increases with \(v\); its minimum at \(v=1\) exceeds

\[
\frac{35317m^2-327768m+875837}{10^6}>0.
\]

The quadratic has a positive leading coefficient and negative discriminant. For \(m=1\), the expression is affine in \(v\); its endpoint values exceed \(0.583387\) and \(0.520808\), respectively. The companion script certifies these inequalities by exact rational arithmetic. This proves the target on the matched branch \(1/2\leq v\leq3/2\), \(1/4\leq r\leq1/2\), at every rank, while retaining both monopole singlets.

These are conditional statements about the indicated physical charge or decoupling branch, with the full matched Aharony partition function. They do not select the branch at every intermediate flavor count and do not justify discarding a singlet when its monopole coupling is relevant.

## Reproduction and remaining scope

Run

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/ordinary-sqcd-bound.py
```

It certifies the constant inequalities, the sharper tangent bound, and the polynomial threshold using exact rational arithmetic. No trial-charge or flavor scan enters the proof. The unresolved ordinary-SQCD region requires a sharper normalized sphere estimate or a controlled magnetic branch; the universal CFT proposition remains open. Chern–Simons phases, other global gauge forms, superpotential deformations, and additional matter representations are outside the main theorem.
