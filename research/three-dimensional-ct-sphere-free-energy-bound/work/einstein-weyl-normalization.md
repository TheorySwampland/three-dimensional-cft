# Einstein Weyl sphere normalization

Status: exploration, 2026-11-15. A Weyl-squared interaction provides a concrete apparent violation by increasing the stress coefficient while leaving the round AdS action unchanged. The untruncated theory is not unitary. Restricting to its Einstein saddle sector reduces the apparent violation exactly to the previously identified Euler-weight problem. The source's explicit action, which retains a compensating Euler term, instead has the Einstein ratio. These deductions await independent review; they do not establish a universal bound on higher-curvature completions.

## Fixed sphere value

An exactly marginal deformation is an attractive counterexample mechanism because the real sphere free energy is constant along a smooth conformal manifold with the fixed full normalization. The sphere one-point function of the marginal primary vanishes, so its integrated first variation vanishes at every point. This statement, including the absence of a finite real counterterm in odd dimensions, is established in the supplied [Gerchkovitz–Gomis–Komargodski source](../input/arxiv-1405.7271v2/source/main.tex), section 1. It does not force the separated-point stress two-point coefficient to be constant without additional input.

The bulk family below tests the simpler idea of varying a local graviton coefficient at fixed round action. A parameter in a gravitational action is not, by itself, a constructed exactly marginal operator of a boundary CFT.

Take the Lorentzian bulk Lagrangian

\[
\mathcal L_{\rm EW}=\frac{\sqrt{-g}}{16\pi G}
\left(R-2\Lambda+\frac\alpha2 W_{\mu\nu\rho\sigma}W^{\mu\nu\rho\sigma}\right),
\qquad \Lambda=-\frac3{L^2},\qquad a=\frac\alpha{L^2}.
\tag{1}
\]

Here (1) specifies the Euler coefficient as well: no Euler subtraction is implicit. Use the usual holographic renormalization and the boundary completions of the displayed bulk terms. On the Euclidean AdS ball, \(W=0\), giving the classical value

\[
F_{\rm EW}=F_0:=\frac{\pi L^2}{2G}.
\tag{2}
\]

The local massless-graviton coefficient is

\[
C_{T,\rm EW}=(1+2a)C_{T,0},
\qquad C_{T,0}=\frac{3L^2}{\pi^3G}.
\tag{3}
\]

Equation (3) also follows directly from the Einstein-filling identity below. Thus the formal ratio is

\[
\frac{F_{\rm EW}}{C_{T,\rm EW}}
=\frac{\pi^4}{6(1+2a)}.
\tag{4}
\]

With positive massless-graviton norm, a violation of the research target would occur for

\[
a>a_v:=\frac12\left(\frac{\pi^4}{6k_s}-1\right)
=0.708428827407238\ldots .
\tag{5}
\]

These are classical saddle formulas, not finite-observable data of an admissible CFT.

## Extra spin two mode

The linearized spectrum and relative kinetic signs are given by [Lü–Pang–Pope, arXiv:1106.4657v3](https://arxiv.org/html/1106.4657v3), equations (2.9)–(2.12). Besides the massless graviton there is a spin-two mode with

\[
M^2L^2=-2-\frac1a,
\qquad
\Delta_+=\frac32+\sqrt{\frac94+M^2L^2}.
\tag{6}
\]

Its kinetic sign is opposite to the massless mode. For the entire positive-\(a\) range relevant to (5):

* If \(0<a<4\), then \(M^2L^2<-9/4\), so \(\Delta_+\) is complex and the AdS vacuum is unstable.
* If \(a\geq4\), then \(-9/4\leq M^2L^2<-2\), so \(3/2\leq\Delta_+<2\). The mode is ghostlike and violates the unitary three-dimensional spin-two bound \(\Delta\geq3\).

Consequently the full higher-derivative spectrum cannot be admitted. Section 3 of the same source proposes eliminating the slower-falling massive mode by boundary conditions for \(a\geq4\). Removing the linearized mode does not alone specify a complete boundary CFT or its compact-manifold partition functions.

## Einstein filling identity

For any four-dimensional Einstein metric with \(R_{\mu\nu}=\Lambda g_{\mu\nu}\),

\[
R=4\Lambda,\qquad
W^2=E_4-\frac83\Lambda^2,
\qquad
E_4=R_{\mu\nu\rho\sigma}^2-4R_{\mu\nu}^2+R^2.
\tag{7}
\]

Substitution into (1) gives the algebraic equality

\[
\left(R-2\Lambda+\frac\alpha2W^2\right)_{\rm Einstein}
=\left(1-\frac23\alpha\Lambda\right)(R-2\Lambda)
+\frac\alpha2 E_4.
\tag{8}
\]

Including the Euler boundary completion, \(\int E_4+\int_{\partial}B_3=32\pi^2\chi(X)\), and the Euclidean action sign, this becomes

\[
\boxed{
I_{\rm EW}^{\rm ren}(X)
=(1+2a)I_{\rm EH}^{\rm ren}(X)-\frac{\pi\alpha}{G}\chi(X)
}
\tag{9}
\]

on the Einstein saddle sector. The ball has \(\chi=1\), so the two \(a\)-dependent pieces cancel and reproduce (2). Variations of the boundary metric at fixed topology eliminate the Euler term, giving (3) and the corresponding rescaling of every Einstein-sector connected stress response.

Equivalently, (9) is Einstein gravity with

\[
G_{\rm eff}=\frac{G}{1+2a},
\qquad
\lambda_{\rm eff}=\frac{a}{1+2a},
\tag{10}
\]

in the convention of [the Euler-weight analysis](generalized-global-structure.md#canonical-trace-obstruction): its topological action is \(-\pi\lambda_{\rm eff}L^2\chi/G_{\rm eff}\). Equation (5) maps exactly to \(\lambda_{\rm eff}>0.293119797931012\ldots\), the earlier formal violation threshold.

The identity (9) concerns the Einstein saddles. It does not establish that a nonlinear boundary truncation contains only those saddles.

## Thermal consequence

Under the earlier explicit hypothesis that the leading spherical canonical trace is exhausted by thermal AdS and the usual stable Schwarzschild–AdS branch, continuity of the limiting convex \(\log Z\) requires \(\lambda_{\rm eff}\leq1/18\). Equation (10) then gives

\[
\boxed{a\leq\frac1{16}.}
\tag{11}
\]

This excludes the formal violating range (5) under that saddle hypothesis. The weaker compact-hyperbolic entropy condition, assuming the corresponding black hole remains the physical phase to extremality, gives \(\lambda_{\rm eff}\leq1/6\), equivalently \(a\leq1/4\), which also excludes (5).

Thus a putative unitary completion in the ghost-truncation window \(a\geq4\) must change the leading thermal phase structure if it retains the pure-\(W^2\) normalization (1). Eliminating a slow radial mode does not remove this absolute-partition-function condition. Additional leading saddles could change that conclusion; neither saddle hypothesis is asserted for all completions.

## Source action distinction

The explicit higher-curvature term in equation (2.4) of Lü–Pang–Pope is

\[
\frac\alpha2(W^2-E_4),
\tag{12}
\]

rather than the pure \(W^2\) term in (1). The two choices have the same local equations and linearized modes. With the global Euler normalization retained, (8) instead makes the action (12) on every Einstein saddle exactly \((1+2a)I_{\rm EH}\). Its sphere ratio is therefore

\[
F=(1+2a)F_0,
\qquad C_T=(1+2a)C_{T,0},
\qquad \frac F{C_T}=\frac{\pi^4}{6}>k_s.
\tag{13}
\]

Discarding a term described as topological while importing the same local graviton normalization changes the target observable. It cannot be treated as an allowed three-dimensional finite scheme change. The pure-\(W^2\) attempt remains a globally different proposal, subject to (6) and, in the Einstein sector, (9)–(11).
