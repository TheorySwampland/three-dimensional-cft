# Sphere sewing homogeneity

Status: 2026-11-01. A new obstruction for the global proof route. The calculation below tracks the *actual*, fixed sphere normalization through ordinary spherical-boundary sewing. It shows why the higher-dimensional genus-two bootstrap, including its mapping-class relation and reflection positivity, does not by itself compare that normalization to \(C_T\). This is not an admissible rescaling of a full CFT and is not a counterexample. The derivation awaits independent review.

## Setup

Write \(s=|Z(S^3)|=e^{-F}>0\). Work in a reflection-compatible phase convention, so the sphere obtained as a reflected double has amplitude \(s\). Fixed invertible phases can be restored separately and do not affect the positive scaling discussed here. Use the full theory's matched regulator and sewing prescription throughout.

For a local operator basis, take normalized sphere two-point functions to define the radial inner product. In an orthonormal basis, the state prepared by a ball with the corresponding operator is \(\sqrt{s}\,|i\rangle\), since gluing it to its reflected conjugate gives the unnormalized sphere correlator \(s\delta_{ij}\). The empty ball therefore prepares \(\sqrt{s}\,|0\rangle\), rather than a unit vacuum vector.

Let \(P_n\) be a sphere with \(n\) disjoint balls removed, with conformal collar coordinates fixed. Let \(G_n(i_1,\ldots,i_n)\) denote the corresponding normalized sphere correlator, including the position, radius, spin-rotation and descendant factors specified by those coordinates. Filling every hole with an operator-preparing ball gives

\[
 s^{n/2} A_n(i_1,\ldots,i_n)
 =s G_n(i_1,\ldots,i_n).
\]

Consequently the tensor assigned to the punctured sphere in the orthonormal Hilbert-space basis is

\[
\boxed{A_n=s^{1-n/2}G_n.} \tag{1}
\]

In particular the cap is \(s^{1/2}\), the cylinder has no sphere factor, and the three-boundary amplitude is \(s^{-1/2}\) times the normalized three-point tensor. These are compatible with the identity cylinder and the unit OPE coefficient: gluing a cap to a three-boundary amplitude cancels \(s^{1/2}s^{-1/2}\).

All conformal kinematic factors in (1) are retained in \(G_n\). There is no bulk Weyl anomaly in three dimensions. A piecewise flat/cylindrical conformal presentation still needs its junction prescription: it is incorrect to omit the finite cap factor simply because the bulk Weyl anomaly vanishes. In the standard matched prescription the closed junction factor is precisely \(s^{1/2}\), with the open junction its inverse. This agrees with Simmons-Duffin–Xu, [arXiv:2511.07569, equations (13), (17), (29), and (39)](https://arxiv.org/html/2511.07569v1), where the sunrise and dumbbell expressions both have overall factor \(s^{-1}\). The earlier construction and explicit gluing analysis are in Benjamin et al., [arXiv:2306.08031, Section 5.3 and Appendix F](https://arxiv.org/html/2306.08031v3).

## Graph identity

Build a connected cobordism by sewing \(V\) punctured-sphere pieces along \(E\) paired spherical boundaries, leaving \(B\) external spherical boundaries. The total valence is

\[
\sum_{v=1}^{V}n_v=2E+B.
\]

Orthonormal state contractions and cylinder propagators contain no further \(s\). Equation (1) therefore gives the exact common factor

\[
\prod_v s^{1-n_v/2}
 =s^{V-E-B/2}
 =s^{1-g-B/2},
\qquad g=E-V+1. \tag{2}
\]

The topology is a connected sum of \(g\) copies of \(S^2\times S^1\), with \(B\) balls removed. To see this, first glue along a spanning tree: joining two punctured three-spheres along a boundary produces another punctured three-sphere. Each remaining graph edge identifies two boundary spheres of the same connected component and adds one \(S^2\times S^1\) handle. Angular twists and allowed spin structures affect the reduced amplitude, not the exponent in (2).

For a closed manifold \(M_g=\#^g(S^2\times S^1)\), equation (2) reads

\[
\boxed{Z(M_g)=s^{1-g}\,\widehat Z(M_g).} \tag{3}
\]

Here \(\widehat Z\) is determined by the normalized local correlator tensors, radial propagators, geometry and spin structure within this spherical sewing presentation. The familiar cases are

\[
 Z(S^3)=s,
\qquad
 Z(S^2\times S^1)=\operatorname{Tr}_{\mathcal H(S^2)}e^{-\beta D},
\qquad
 Z(M_2)=s^{-1}\widehat Z(M_2).
\]

For a disconnected graph, the exponent is \(c-g-B/2\), where \(c\) is the number of connected components and \(g\) is the sum of their graph cycle ranks. This supplies the disjoint-union rule.

## Crossing consequence

Every spherical sewing decomposition of the same \(M_g\) has the same factor \(s^{1-g}\). Equating decompositions cancels it. In particular, writing the two genus-two channels schematically as

\[
 Z(M_2)=s^{-1}\sum_{i,j,k}C_{ijk}^{*}\,B_{ijk}\,C_{ijk}
\]

and

\[
 Z(M_2)=s^{-1}Z(S^2\times S^1)_L Z(S^2\times S^1)_R
 \sum_i \langle O_i\rangle_L\,K_i\,\langle O_i\rangle_R
\]

produces a crossing equation solely among the reduced sums. The second expression retains the ordinary unnormalized thermal trace; a trace is already fixed by the spectrum and cannot be assigned an extra sphere multiplier. This does not remove the common \(s^{-1}\) factor.

The genus-two mapping-class action likewise preserves \(g=2\), so it does not change that conclusion. Stress insertions, or derivatives with respect to conformal moduli, act inside the reduced tensors and propagators. The separated-point coefficient \(C_T\) remains part of the normalized local data. Differentiating \(\log Z(M_g)=(1-g)\log s+\log\widehat Z(M_g)\) with respect to those moduli eliminates the absolute constant.

## Positivity consequence

The cancellation is not limited to crossing at a fixed topology. Consider connected state-preparing cobordisms \(X_i\), each with the same \(B\geq1\) external spheres but possibly different handle numbers \(g_i\). Their tensors have the form

\[
 |X_i\rangle=s^{1-g_i-B/2}|\widehat X_i\rangle.
\]

Hence the entire reflection Gram matrix obeys

\[
 G_{ij}=\langle X_i|X_j\rangle
 =d_i\widehat G_{ij}d_j,
\qquad d_i=s^{1-g_i-B/2}>0. \tag{4}
\]

Equivalently, the glued closed manifold has handle number \(g_i+g_j+B-1\), reproducing the same factor via (3). Positivity of \(G\) is exactly equivalent to positivity of \(\widehat G\), since (4) is positive diagonal congruence. This includes every finite determinant, Cauchy–Schwarz inequality, and Gram positivity test formed from these states. The disconnected version follows by the additive exponent above.

Thus all these spherical-sewing constraints are homogeneous under a formal change in \(s>0\) accompanied by the powers in (1)–(3). This statement concerns the restricted equations only. It does **not** assert that the formal change extends to a local QFT on arbitrary smooth three-manifolds, or respects sewing through a torus or another surface of positive genus. The target's global contract explicitly requires that further extension; an independent sphere rescaling is prohibited.

## Missing datum

A proof that uses global sewing must introduce a relation that is not contained in this spherical-boundary subcategory. One concrete option is an absolutely normalized amplitude or state pairing for a positive-genus spatial surface, together with compatibility between that presentation and a spherical sewing presentation of the same smooth three-manifold. Another is a controlled topology-changing degeneration that connects different \(g\) with an independently fixed finite coefficient. Merely supplying more local OPE coefficients, stress insertions, all genus-two crossing equations, or positive Gram matrices from sphere-boundary states cannot supply that coefficient.

This precisely localizes a missing datum. It does not establish the required positive-genus estimate, and the existing torus-seam obstruction remains relevant to attempts to obtain one by reflecting a cut of the round sphere. The sphere-boundary route cannot bypass that obstruction by appealing only to the higher-dimensional genus-two bootstrap.

## Vacuum inequality

For a reflection-symmetric sunrise geometry with positive cylinder lengths \(t_a>0\) and no angular twists, write the tensor of one three-boundary component as \(s^{-1/2}\widehat P_{ijk}\), in a complete orthonormal energy basis. Its reflected double gives

\[
 Z(M_2)=s^{-1}\sum_{i,j,k}
 e^{-t_1\Delta_i-t_2\Delta_j-t_3\Delta_k}
 |\widehat P_{ijk}|^2. \tag{5}
\]

The identity OPE and vacuum propagation give \(\widehat P_{000}=1\), so

\[
\boxed{Z(M_2)\geq e^F,
\qquad F\leq\log Z(M_2).} \tag{6}
\]

Any alternate collar convention simply retains its explicitly known positive vacuum geometric factor on the right of the first inequality. In the conformal matched convention used above it is one. Equation (6) is an *upper* bound on \(F\) in terms of an independently known genus-two amplitude. Without such an independent absolute amplitude estimate, it is only the statement that the reduced positive sum in (5) exceeds its vacuum term. Keeping a finite number of stress channels strengthens the positive reduced sum but does not reverse the inequality or determine its overall normalization.

## Thermal limit

The hot-spot prescription of Benjamin et al., [arXiv:2306.08031, Section 5.4–5.6](https://arxiv.org/html/2306.08031v3#S5.SS4), predicts the *singular* high-temperature part of the genus-two partition function from thermal effective-action coefficients. The authors explicitly leave nonsingular contributions from the rest of the geometry outside that approximation. The factor \(s^{-1}=e^F\) adds \(F\) to \(\log Z(M_2)\); it is therefore exactly of the finite order not fixed by a singular hot-spot asymptotic. Measuring the genus-one thermal coefficients does not, within that prescription, eliminate this unknown constant.

The thermal-flat limit in Simmons-Duffin–Xu makes the remaining normalization especially explicit: their equations (48)–(52) give

\[
\lim_{r\to\infty}
\frac{Z(M_2)}{Z(S^1_{\beta_L}\times S^2_r)
 Z(S^1_{\beta_R}\times S^2_r)}
 =s^{-1}h(z),
\qquad z=\frac{e^{-\beta}}{\beta_L\beta_R}, \tag{7}
\]

where \(h(z)\) is built from squared normalized thermal one-point coefficients and \(h(0)=1\). Thus even after the two ordinary thermal partition functions divide out all divergent volumes, the finite answer retains \(e^F\). An independent *absolute finite remainder* for the left-hand side of (7), rather than a leading thermodynamic coefficient or another channel decomposition, is the concrete additional datum required to make this limit sensitive to the target.
