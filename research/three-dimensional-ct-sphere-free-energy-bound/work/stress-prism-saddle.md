# Prism convergence and critical saddle

Status, 2026-11-01: the pair-collision cancellation and the dangerous scalar-coincidence term are derived below. Momentum power counting supports a finite sewn first variation. The final matching of this finite quantity to the full regulated prism contribution remains conditional on a covariant critical-saddle subtraction; the final locality step has not been completed in an explicit regulator.

## Kernel and first variation

Use the normalization of [stress-next-order.md](stress-next-order.md):

\[
G_0(x,y)=\frac{C}{|x-y|},\quad C=\frac1{4\pi},\qquad
H_0=\frac{G_0^2}{2},\qquad D_0(p)=16|p|,
\]

\[
R_g(x_1,x_2,x_3)
=G_{12}G_{23}G_{31}
-512\int_g dz\,H_{1z}H_{2z}H_{3z}.
\]

The unperturbed star–triangle identity gives \(R_0=0\). Primes denote derivatives with respect to a transverse-traceless metric perturbation with fixed nonzero momentum \(p\).

There is also a useful first-variation identity:

\[
D'_h(x,y)=-16384\pi^2G_0(x,y)^3G'_h(x,y).
\tag{1}
\]

It holds at separated points. Both \(D_0=-4096\pi^2G_0^4\) and \(G_0^4\) are scalar two-point kernels of dimension two, and their first metric variation is the unique conformal scalar–scalar–stress three-point structure. Matching the two-point normalization fixes its Ward coefficient. Endpoint trace and longitudinal terms vanish in the TT projection. Equation (1) does not extend to the second metric variation: the four-point function with two stress insertions contains additional data.

## Pair collision

Set \(x_1=X+r/2\), \(x_2=X-r/2\), and keep \(x_3=y\) separated. Let \(h_{nn}=h_{\mu\nu}(X)n^\mu n^\nu\), where \(n=r/|r|\). The singular part of the cubic vertex variation is

\[
V'_h(x_1,x_2,y)
=\frac{C}{|r|}
\left[
2G_0(X,y)G'_h(X,y)
-\frac12h_{nn}G_0(X,y)^2
\right]+O(|r|^0).
\tag{2}
\]

The short-distance convolution is explicit:

\[
(H_0*H_0)(r)
=\frac1{1024\pi|r|}
=\frac{G_0(r)}{256}.
\tag{3}
\]

The long-leg variation of the second term in \(R\) gives

\[
512(H_0*H_0)(r)H'_h(X,y)
=\frac{2C}{|r|}G_0(X,y)G'_h(X,y).
\]

The short-leg variation is the constant-metric variation of (3), multiplied by \(512H_0(X,y)\), and gives

\[
-\frac{C}{2|r|}h_{nn}G_0(X,y)^2.
\]

Thus both \(1/|r|\) terms in (2) cancel. This cancellation includes the nonlocal response of the long scalar line; it is not just a cancellation of a local metric-distance term.

At linear order, the regular coincidence response vanishes:

\[
w'_h(X)=\left[G'_h(X,X)\right]_{\rm ren}=0,
\]

because it is a two-point function of the scalar \(\phi^2\) and the stress tensor. With conformal coincidence subtraction and smooth \(h\), the next nonanalytic pair term starts at \(O(|r|)\). Pair exchange forbids a term linear in the signed relative vector. Consequently the Fourier transform at fixed pair-total momentum satisfies

\[
R'_h(k,-k+q,p-q)=O(|k|^{-4}).
\tag{4}
\]

For convergence, the weaker bound \(O(|k|^{-3}\log^m|k|)\) would already suffice.

## Ultraviolet and infrared estimate

The first-variation sewing has the form

\[
\mathcal I_h=
\int_{k,q}
D_0(k)D_0(q)D_0(p-k-q)
|R'_h(k,q,p-k-q)|^2.
\tag{5}
\]

Every propagator \(D_0\) in (5) is nonnegative in Euclidean momentum space.

In a pair-hard region, two auxiliary momenta have magnitude \(K\), the third is fixed, and (4) gives a radial ultraviolet bound proportional to

\[
\int^\infty dK\,K^2K^2K^{-8}
=\int^\infty dK\,K^{-4}.
\]

In the all-hard region, a local constant metric perturbation is a coordinate change, and the first metric jet is likewise removable in normal coordinates. The leading local geometric defect is therefore at least of order curvature. Scaling the two relative coordinates by \(\rho\) gives at worst \(R'_h=O(p^2\rho^{-1})\), or \(O(p^2K^{-5})\) in six relative momentum dimensions. The radial bound is then

\[
\int^\infty dK\,K^5K^3K^{-10}
=\int^\infty dK\,K^{-2}.
\]

The momentum implementation in [stress-prism-momentum.py](stress-prism-momentum.py) finds the stronger all-hard falloff \(K^{-6}\) in tested generic directions. A conformal geometric interpretation is possible because \(R\) vanishes on conformally flat metrics and the first local three-dimensional conformal curvature tensor is the Cotton tensor. The weaker bound above is enough for ultraviolet integrability and does not require promoting that numerical observation to a theorem.

For the infrared estimate, take \(p=(0,0,p_3)\). Each differentiated cubic scalar loop is a box with TT numerator \(2\ell_1\ell_2\).

* With one soft auxiliary momentum \(k\), the strongest two-propagator pinch is \(O(|k|^{-1})\). Including \(D(k)\) and the measure gives at worst \(|k|\,d|k|\).
* When two auxiliary momenta scale together as \(\lambda\), three scalar propagators can pinch. The remaining hard momentum is \(p\); transversality forces the stress numerator to contribute \(\ell_1\ell_2=O(\lambda^2)\). The box therefore scales at worst as \(\lambda^{3-6+2}=\lambda^{-1}\). The two soft \(D\) factors and six-dimensional measure make this integrable.
* The differentiated \(H^{\otimes3}\) subtraction has the same soft counting. In particular, a tensor triangle with one soft scalar leg is \(O(\lambda)\), which compensates the two potentially soft factors \(H\sim\lambda^{-1}\).

These are sector power counts. They still require the usual treatment of nested soft limits and distributional contact terms for a complete proof. No infrared divergence appears in the identified pinch sectors.

## Scalar coincidence in the second variation

The cancellation needed for the first-variation norm is not enough to discard all regulator remnants in the full second variation. Write the locally subtracted Green function as

\[
G_g(X+r/2,X-r/2)
=\frac{C}{|r|_g}+w_g(X)+O(|r|_g).
\tag{6}
\]

Then

\[
H_g=\frac{C^2}{2|r|_g^2}+\frac{Cw_g(X)}{|r|_g}+\cdots.
\]

The logarithmic part of the convolution of the two displayed powers follows from

\[
\int d^3z\,\frac1{|z|^2|z-r|}
=-4\pi\log|r|+\text{constant},
\tag{7}
\]

where the constant depends on the infrared completion. The two cross terms in \(H*H\) combine with the factor \(512H(X,y)\). As a result,

\[
\boxed{
R_g(X+r/2,X-r/2,y)
\supset
\frac{16}{\pi^2}\,
w_g(X)G_g(X,y)^2\log|r|.}
\tag{8}
\]

At flat metric, \(w_0=0\), and TT symmetry gives \(w'_h=0\). It does not imply \(w''_{hh}=0\). Equation (8) yields

\[
R''_{hh}
\supset\frac{16}{\pi^2}w''_{hh}(X)G_0(X,y)^2\log|r|,
\]

which has a \(K^{-3}\) pair-hard tail.

If an analytic regulator produces \(R_{0,\delta}=O(\delta K^{-2})\) in that region, the contraction \(R_{0,\delta}D^{\otimes3}R''\) can contain

\[
\delta\int^\infty\frac{dK}{K}.
\]

A regulator pole can therefore leave a finite contribution before critical subtraction. This identifies a specific mechanism for an evanescent finite term. Flat and linear tadpole cancellation alone does not remove it.

For the two-point stress response, however, the residue has a more restrictive form. The two metric momenta are \(p,-p\), so the coincidence response \(w''_{hh}\) in (8) has zero total momentum. The soft long line in both \(R_{0,\delta}\) and the logarithmic part of \(R''\) is \(H_0(Q)\). Sewing that line produces

\[
H_0(Q)^2D_0(Q)=H_0(Q).
\]

Therefore the potentially dangerous residue factorizes as

\[
\text{coefficient}\times
w''_{hh}(p,-p)\int_Q H_0(Q).
\tag{11}
\]

The remaining integral is a scaleless quadratic tadpole, proportional to \(\int_0^\infty Q\,dQ\), with no external momentum in its integrand. Logarithms generated by the exponent regulator do not change this conclusion: they give derivatives of the same scaleless power tadpole. In a massless analytic subtraction it is zero; in a cutoff it has the form of a critical mass-counterterm insertion. In particular, its coefficient cannot acquire the external \(p^2\) needed to turn \(w''\sim |p|\) into a new finite \(|p|^3\) term unless one retains an untuned mass scale. The overlap where \(Q\) becomes hard belongs to the primitive local ultraviolet region.

Equation (11) narrows the matching problem substantially: the identified evanescent obstruction is a mass/tadpole subtraction, not an independently adjustable nonlocal stress counterterm. A complete claim still requires using the same subtraction and metric completion as in the original regulated functional.

## Critical saddle and remaining matching step

The natural cure is to expand around the geometry-dependent critical auxiliary saddle, with the renormalized gap condition

\[
w_g(X)=G_{g,\sigma_0[g]}(X,X)_{\rm ren}=0.
\tag{9}
\]

The first TT saddle variation vanishes, so \(R'_h\) in (5) is unchanged. The second saddle variation cancels \(w''_{hh}\) in (8). Formally, for a real potential variation \(s\),

\[
\delta w=-2H\,\delta s,\qquad
s''=\frac12D\,w''_{\text{fixed }s}.
\tag{10}
\]

The zero-momentum component of (10) requires an infrared prescription: on infinite massless flat space \(H(0)\) diverges and \(D(0)=0\). One should impose (9) at finite volume or with another consistent infrared regulator before taking the flat limit. Treating \(0\cdot\infty\) in (10) as an ordinary algebraic zero would miss precisely the coincidence response at issue.

After imposing (9), the pair-hard cross term would instead involve \(R''=O(K^{-4})\), giving a convergent \(\delta\int dK/K^2\) which vanishes as \(\delta\to0\). Primitive all-hard regulator differences are local Taylor polynomials in external metric momenta. In a parity-even three-dimensional scalar theory such local real terms cannot reproduce \(|p|^3\).

This is a plausible matching argument, strengthened by the explicit mass-residue factorization (11), not yet a completed regulator calculation. What remains is to exhibit one common covariant regulator and show that the saddle/tadpole subtraction removes this cross term with the coefficient in (8), including overlapping regions. The difference between a fixed-saddle expansion and the geometry-dependent saddle is a second saddle variation times a flat tadpole; that tadpole must be combined with its critical counterterm before taking either regulator limit.

If this matching is completed, the nonlocal part of the prism Hessian will be

\[
P''_{\rm nonlocal}
=2\mathcal I_h-32768J''_{\rm nonlocal},
\]

and positivity of (5) will imply a prism contribution no greater than \(-1024/(45\pi^4)\) in the normalization of [stress-next-order.md](stress-next-order.md). Until then, the finite negative sewn contribution is an evaluated part of the prism, and the inequality for the complete matched prism remains conditional.
