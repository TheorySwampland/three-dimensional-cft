# Scalar theory near saturation

Status: exploratory calculation, 2026-11-01. No counterexample is established. The numerical Ising comparison is evidence only. The coupled-vector argument below records the original sphere-saddle gap; the later [flat-space derivation](mixed-vector.md) obtains the rank-counted physical stress coefficient under explicit critical-branch assumptions, without assuming that the bare sphere tadpole vanishes.

## Normalization

Write the gap as \(D=F-k_sC_T\). The scalar values are

\[
F_s=\frac{\log2}{8}-\frac{3\zeta(3)}{16\pi^2}
=0.0638070547761982\ldots,
\quad C_{T,s}=\frac{3}{32\pi^2},
\quad k_s=6.71733747882363\ldots.
\]

For any theory whose stress coefficient is quoted as \(c=C_T/C_{T,s}\), the desired inequality is simply \(F\ge cF_s\). This is preferable to comparing rounded values of \(C_T/F\).

## Ising precision

[Hu–Zhu–He, arXiv:2401.17362v1](https://arxiv.org/html/2401.17362v1) report the fuzzy-sphere estimate \(F_{\mathrm{Ising}}=0.0612(5)\). Using the supplied [2026 reference](../input/arxiv-2604.01436v1/source/main.tex), equation labelled `eq:CTO1`, \(C_T/C_{T,s}\simeq0.947\), gives

\[
F_{\mathrm{required}}\simeq0.0604253,
\qquad D_{\mathrm{central}}\simeq0.0007747.
\]

The published estimate lies above the conjectured threshold, including its quoted single error interval. That interval is not a rigorous enclosure of all extrapolation and regulator errors, so this does not prove the bound. The much more precise stress-tensor value is available in [Chang et al., arXiv:2411.15300](https://arxiv.org/abs/2411.15300); improving \(C_T\) alone cannot remove the dominant uncertainty in \(F\). There is no numerical violation in this comparison. The entropic extraction must be interpreted in the standard ungauged Ising completion, with no omitted topological contribution.

[Bason et al., arXiv:2512.18392v1, §V.1](https://arxiv.org/html/2512.18392v1#S5.SS1) obtain other Ising free-energy inequalities from a conjectured boundary-flow monotonicity in massive AdS. Their proof is in AdS dimension two, not the AdS dimension relevant here. This does not supply a proven replacement for the present conjecture. Long-range models themselves generally lack the required local stress tensor and cannot be used as direct counterexamples.

## Critical vector model

The supplied 2026 reference, equations labelled `eq:CTOlargeN` and the adjacent free-energy formula, gives

\[
F_{O(N)}=NF_s-\frac{\zeta(3)}{8\pi^2}+O(N^{-1}),
\qquad
C_{T,O(N)}=C_{T,s}\left(N-\frac{40}{9\pi^2}\right)+O(N^{-1}).
\]

Therefore

\[
D_{O(N)}=d_0+O(N^{-1}),
\quad
d_0=\frac{40F_s}{9\pi^2}-\frac{\zeta(3)}{8\pi^2}
=0.013509132869274\ldots>0.
\]

The leading sign favors the bound. It is not legitimate to infer a sign for a specified small \(N\) without controlling the remainder. The source's finite-small-\(N\) extrapolations are not error bounds. A relevant additional calculation is [Fraser-Taliente, arXiv:2507.16896](https://arxiv.org/abs/2507.16896), which determines the sphere free energy through order \(1/N\); it does not by itself control the finite-\(N\) remainder or supply the stress coefficient to matching accuracy.

## Coupled vector extension

Consider finitely many free scalar vectors \(\phi_i\), with ranks \(N_i\to\infty\) at fixed positive ratios, and normalized singlets \(O_i=\phi_i^2/\sqrt{N_i}\), with a common normalization factor understood. Their leading connected two-point kernels in the common background metric are identical:

\[
\langle O_i(x)O_j(y)\rangle_c=\delta_{ij}K_g(x,y).
\]

Suppose a quartic deformation reaches a stable conformal saddle that changes the quantization of \(r\) orthonormal singlet combinations. Let the corresponding auxiliary fields couple through an \(m\times r\) matrix \(Q\) with \(Q^TQ=1_r\). The quadratic auxiliary kernel is

\[
(Q^TQ)_{ab}K_g=\delta_{ab}K_g.
\]

Consequently the Gaussian determinant contributes \(r\) copies of the usual one-channel correction. On the round sphere this directly gives

\[
F=N_{\mathrm{tot}}F_s-r\frac{\zeta(3)}{8\pi^2}+O(N_{\min}^{-1}).
\]

If the same conformally renormalized Gaussian generating functional gives the full order-one quadratic metric response, then it also gives

\[
C_T=C_{T,s}\left(N_{\mathrm{tot}}-r\frac{40}{9\pi^2}\right)
+O(N_{\min}^{-1}),
\quad
D=r d_0+O(N_{\min}^{-1}).
\]

This would rule out a new leading-order violation obtained merely by mixing identical scalar double-trace channels. For \(r>0\) its limiting gap is strictly positive. The diagonal case reduces to a product of critical vector theories and already follows from additivity.

**Sphere-saddle gap.** One must ensure that the conformal saddle, auxiliary tadpole subtraction, and stress-tensor improvement do not add a mixing-dependent order-one quadratic metric term. The round-sphere determinant alone does not establish this. In particular, the auxiliary saddle can move at second order in a metric deformation; its contribution must be treated consistently with the one-loop tadpole. The free theory has \(\langle O_iT\rangle=0\), which removes a first-order saddle shift, but that is not by itself a complete proof of the order-one Hessian statement. The subsequent [mixed-vector calculation](mixed-vector.md) resolves the physical \(C_T\) question through flat-space transverse-traceless correlators and critical tadpole subtraction. It also demonstrates why the bare sphere shortcut is unsafe. Finite-rank existence, stability, lifting of large-rank fixed manifolds, and higher corrections remain conditions on its application.

## Next calculation

The nearest useful scalar tests are the finite-rank Ising free energy with controlled extrapolation and higher corrections on actual interacting branches. The [mixed-vector](mixed-vector.md) and [sextic-vector](sextic-vector.md) continuations now obtain positive leading large-rank gaps under their stated physical assumptions. A finite-order expansion alone is insufficient for a specified finite rank: the comparison requires both observables in the same admissible theory and a sign that survives the remainder.
