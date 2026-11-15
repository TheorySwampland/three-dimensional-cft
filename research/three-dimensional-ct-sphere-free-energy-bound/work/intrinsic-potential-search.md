# Symmetric scalar potential and the intrinsic candidate

Status, 2026-11-15: the scalar-potential issue in the proposed \(SU(10)_2\) critical theory can be specified more sharply. No phase-breaking polynomial of degree below ten exists, even if conjugate fields are included. A determinant term can nevertheless produce the desired unique Higgs vacuum without a tenfold vacuum multiplicity. Its relevance at the proposed critical point remains unknown. A nearby ungauged renormalization-group calculation supplies a controlled comparison, not a construction or exclusion of the level-two CFT.

## Minimal phase-breaking degree

Let \(\Phi\) be one complex symmetric \(N\times N\) matrix, transforming as \(\Phi\mapsto g\Phi g^T\), \(g\in SU(N)\). Every \(SU(N)\)-invariant polynomial potential is invariant under

\[
\Phi\mapsto e^{2\pi i/N}\Phi.
\]

This follows from the Takagi decomposition \(\Phi=UDU^T\), with \(D\) nonnegative diagonal and \(U\) unitary. Choose \(O=\operatorname{diag}(-1,1,\ldots,1)\) and

\[
g_D=e^{i\pi/N}O\in SU(N).
\]

Then \(g_DDg_D^T=e^{2\pi i/N}D\). Conjugating \(g_D\) by \(U\) gives an \(SU(N)\) transformation taking the original \(\Phi\) to its phase-rotated value. The transformation may depend on \(\Phi\); that suffices because an invariant polynomial is constant on every gauge orbit.

A nonzero component homogeneous of degree \(p\) in \(\Phi\) and \(q\) in \(\Phi^\dagger\) therefore has

\[
p-q\in N\mathbb Z.
\]

Every phase-breaking component has \(p\ne q\), so its total degree is at least \(N\). At \(N=10\), all polynomial scalar potentials through sextic order preserve the continuous phase symmetry. This strengthens the quartic observation in [the intrinsic-condensation note](intrinsic-condensation.md): adding arbitrary mixed scalar terms of degree six or eight cannot remove the Goldstone mode. The determinant reaches the minimal allowed degree.

This statement concerns local polynomial potentials of one symmetric scalar. It is not a classification of disorder-operator deformations, additional fields, or derivative interactions.

The subsequent [monopole dressing calculation](intrinsic-monopole-dressing.md) finds allowed spin-zero, scalar-phase-charge-five disorder quantum numbers in an integer flux of the full \(SU(10)\) theory. Its explicit dressing uses seven scalar and two conjugate modes. This does not contradict the polynomial statement and does not determine the disorder operator's infrared dimension or relevance.

## A unique Higgs vacuum is possible

Consider the bounded polynomial family

\[
\begin{split}
V(\Phi)={}&m^2\operatorname{tr}X+\lambda(\operatorname{tr}X)^2
+v\left[\operatorname{tr}X^2-\frac1N(\operatorname{tr}X)^2\right]
+\eta(\operatorname{tr}X)^N\\
&-\kappa(\det\Phi+\det\Phi^\dagger),
\qquad X=\Phi^\dagger\Phi,
\end{split}
\]

with \(v,\lambda,\eta,\kappa>0\). The last positive term dominates the determinant at large field. At fixed \(t=\operatorname{tr}X\), the inequalities

\[
\operatorname{tr}X^2\geq t^2/N,\qquad
|\det\Phi|\leq(t/N)^{N/2}
\]

show that both the anisotropy term and determinant term favor equal singular values. The determinant phase is fixed by \(\det\Phi>0\). For sufficiently large stabilizing \(\eta\), the radial polynomial at \(m^2=0\) has no lower nonzero minimum; for example this follows by bounding the negative degree-\(N\) term by an arbitrarily small part of the positive degree-four term plus a sufficiently large degree-\(2N\) term. A small negative mass then gives the classical equal-singular-value branch.

Write its representative as \(\Phi=\rho e^{i\theta}\mathbf1\). The determinant condition appears to permit \(N\) choices \(\theta=2\pi j/N\), but these are all gauge equivalent by the explicit \(g_D\) above. There is one Higgs vacuum modulo gauge transformations, with unbroken group \(SO(N)\). Thus a determinant completion need not introduce an additional discrete vacuum sector. For \(N=10\), this is compatible with the desired gauge breaking \(SU(10)\to SO(10)\), although it does not establish a continuous transition.

## Critical limit and phase mass

The determinant completion introduces a dynamical question that cannot be answered by the gapped endpoint category. Around the equal-singular-value branch, the phase kinetic term and potential are

\[
\mathcal L_{\theta,\mathrm{kin}}=N\rho^2(\partial\theta)^2,
\qquad V_\theta=-2\kappa\rho^N\cos(N\theta).
\]

At tree level the canonically normalized phase mass is

\[
\boxed{m_\theta^2=N\kappa\rho^{N-2};
\qquad m_\theta^2=10\kappa\rho^8\quad(N=10).}
\]

The mode is massive for every fixed nonzero \(\kappa,\rho\), while its gap vanishes as \(\kappa\to0\). These are classical Higgs-branch formulas, not critical exponents at level two.

If the determinant operator is irrelevant at a putative critical fixed point and its fixed-point coupling vanishes, that exact CFT has an emergent continuous phase symmetry. Its mass deformation alone preserves that symmetry and has a Goldstone mode on the Higgs side. A microscopic flow with nonzero determinant coupling may instead reach the pure topological endpoint after a much longer crossover. That is the precise dangerously-irrelevant possibility: the deep-infrared and zero-anisotropy limits cannot be interchanged without additional control.

Consequently, a pure \(SO(10)_4\) microscopic negative-mass phase would not by itself establish the claimed mass-flow diagram of the exact CFT. One must either identify a fixed point with the phase symmetry already broken, or track the dangerously irrelevant coupling through the flow and explain which sphere and sewing limits are being used. This narrows the missing dynamical datum to the scaling and flow of a specified operator, \(\det\Phi\), rather than an unspecified change of scalar potential.

## Ungauged renormalization-group comparison

[Basile–Pelissetto–Vicari, hep-th/0412026, Sections 2–4](https://arxiv.org/html/hep-th/0412026) analyze the same complex symmetric-matrix quartic invariants with global, rather than gauged, \(U(N)\) symmetry. Their minimal-subtraction beta functions begin

\[
\beta_u=-\epsilon u+\frac{N^2+N+8}{4}u^2+(N+1)uv+\frac34v^2+\cdots,
\]

\[
\beta_v=-\epsilon v+3uv+\frac{2N+5}{4}v^2+\cdots.
\]

For \(N=10\), a putative one-loop fixed point with \(v\ne0\) obeys

\[
u=\frac{\epsilon-(25/4)v}{3},\qquad
848\epsilon^2-10144\epsilon v+30491v^2=0.
\]

The discriminant is negative. Thus the only real one-loop fixed points are Gaussian and the \(O(110)\) point \((u_*,v_*)=(2\epsilon/59,0)\). The quartic anisotropy eigenvalue there is

\[
\left.\partial_v\beta_v\right|_*=-\frac{53}{59}\epsilon<0,
\]

so that point is unstable under the generic symmetric-matrix quartic interaction. This is a controlled small-\(\epsilon\) statement about the ungauged model.

The same primary paper finds a three-dimensional \(SU(4)/SO(4)\) fixed point, including a quartic determinant interaction, which the small-\(\epsilon\) analysis misses. It therefore supplies its own warning against extrapolating the preceding absence result to three dimensions. Nor does its ungauged calculation control a finite Chern–Simons level. No beta-function computation, determinant dimension, or scalar duality establishing the required \(SU(10)_2\) branch was located in this focused search.

## Consequence for the search

The classical potential can be completed so that the intended gapped phase has no Goldstone boson and no extra discrete vacuum multiplicity. The existence of that completion does not establish its conformal endpoint. The required new physical input remains a controlled fixed point with specified determinant coupling, its scaling dimension and crossover, or a dual description that fixes these data. The gauge-line endpoint sector identified in the earlier note is an additional independent requirement.
