# Critical vector collider source continuation

Status, 2026-11-15: the newly available Guo–Li calculation agrees exactly with the critical-scalar coefficient obtained in this unit and supplies the previously unused Gross–Neveu scalar weight. It strengthens an asymptotic test of the free-reference inequality. It neither gives the next stress two-point coefficient nor controls a finite-rank remainder.

## Source and convention

[Guo–Li, arXiv:2611.07394v1](https://arxiv.org/abs/2611.07394v1), submitted 2026-11-05, uses one real scalar and one two-component Majorana fermion as the stress three-point reference structures. Both have $C_{T,s}=3/(32\pi^2)$, exactly the convention of [the free-reference note](collider-free-reference.md). Its version-locked [author source](../input/arxiv-2611.07394v1/source/main.tex), subsection `Summary of results`, gives

\[
b_{\rm B}=\frac{20320}{9\pi^2}-\frac{686}{3},\qquad
b_{\rm F}=\frac{20344}{9\pi^2}-\frac{686}{3}.
\]

The critical scalar has $n_M=b_{\rm B}+O(N^{-1})$, agreeing with [the inclusive-cut calculation](collider-vector-cut.md). The Gross–Neveu model has

\[
n_s=b_{\rm F}+O(N^{-1}),\qquad
n_M=N+\frac8{9\pi^2}-b_{\rm F}+O(N^{-1}).
\tag{1}
\]

Numerically $b_{\rm B}=0.094050179144835\ldots$ and $b_{\rm F}=0.364240002191069\ldots$. The source includes a separate sphere-response method, useful for continuing the metric calculation; this note does not rederive its diagrams.

## Stronger Gross Neveu gap

Use the previously sourced sphere expansion

\[
F_{\rm GN}=NF_M+\frac{\zeta(3)}{8\pi^2}+O(N^{-1}),
\qquad F_M-F_s=\frac{3\zeta(3)}{8\pi^2}.
\]

Substituting (1) into $F_{\rm ref}=n_sF_s+n_MF_M$ gives the explicit improvement over the earlier structure-independent lower estimate:

\[
\boxed{
F_{\rm GN}-F_{\rm ref}
=\frac{\zeta(3)}{8\pi^2}
-\frac{8F_M}{9\pi^2}
+\frac{3\zeta(3)}{8\pi^2}b_{\rm F}
+O(N^{-1})
=0.0219999437356792\ldots+O(N^{-1}).}
\tag{2}
\]

The positivity is analytic: the first two terms are already positive by the earlier Gross–Neveu argument, and $b_{\rm F}>0$. This does not warrant extrapolating (2) to $N=1$ or any other specified rank.

## Complementary cancellation

The two coefficients satisfy the exact identity

\[
b_{\rm F}-b_{\rm B}=\frac8{3\pi^2}.
\tag{3}
\]

Adding the critical scalar and Gross–Neveu changes relative to their free parents therefore changes each parity-even stress weight by the same amount:

\[
\delta n_s=\delta n_M=-\frac{16}{9\pi^2},
\qquad
\delta(C_T/C_{T,s})=-\frac{32}{9\pi^2},
\qquad \delta F=0.
\tag{4}
\]

Their stronger gaps add to

\[
d_{{\rm ref},{\rm B}}+d_{{\rm ref},{\rm F}}
=\frac{16}{9\pi^2}(F_s+F_M)
=\frac{4\log2}{9\pi^2}
=0.0312135523434146\ldots.
\tag{5}
\]

Equation (4) is more informative than two unrelated positive checks: it supplies the endpoint for the complementary-dimension double-trace interpolation in [the mixed boson–fermion note](complementary-double-trace.md). The sphere constants cancel while the stress response decreases. Neither (4) nor the interpolation establishes a universal relation between sphere normalization and stress response.
