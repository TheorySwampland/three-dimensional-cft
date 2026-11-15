# Enhanced tetrahedral stabilization

Status: partial analytic exploration, 2026-11-15. The batch ended before a full equal-rank enhanced-limit analysis. There is no counterexample. The useful new result is a controlled rectangular limit in which a real, bounded tetrahedral perturbation is irrelevant, together with its leading sphere and stress count. The equal-rank enhanced-coupling problem remains open beyond the observations below.

## Equal-rank obstruction to a simple decoupling argument

Use the invariant and coupling conventions of [melonic-quartic-stability.md](melonic-quartic-stability.md). That note established why stabilizing a fixed nonzero real tetrahedral coupling at equal ranks requires a pillow coefficient growing as $\sqrt N$ or a double-trace coefficient growing as $N^{3/2}$. Its witness is not repeated here.

It is incorrect to infer that these large positive stabilizers make the tetrahedral perturbation irrelevant at the familiar equal-rank bubble fixed points. [Jepsen–Oz, arXiv:2311.09039v1](https://arxiv.org/html/2311.09039v1), section 2.2.4, explicitly states that the fixed point containing all three traceless symmetric matrix auxiliary fields and the singlet auxiliary field is still unstable under the tetrahedral operator; its coupling must be tuned. The sixteen bubble fixed points therefore do not provide an automatic endpoint for the requested enhancement. Their equation (26) has no leading term linear in both the tetrahedral coupling and a pillow coupling, consistently with a relevant tetrahedral direction at small $\epsilon$.

For the double-trace-only endpoint this has a direct three-dimensional explanation: it is the critical $O(N^3)$ vector model, and a nonzero harmonic quartic anisotropy has dimension $2+o(1)$, rather than the dimension-four singlet auxiliary square. A pure tetrahedral invariant includes such an anisotropic component. A proof of the corresponding exact-$d=3$ statement at every equal-rank pillow fixed point was not completed in this batch; the published perturbative statement must not be silently upgraded to it.

In a Hubbard–Stratonovich description, making a positive bare quartic large suppresses an auxiliary quadratic term. It does not increase the number of auxiliary components. Thus a large bare coefficient alone does not establish a new leading conformal graph expansion. A bubble resummation and a check of the tetrahedral direction are required before assigning an enhanced fixed point an $F$ or $C_T$.

## Rectangular family

A distinct limit does permit an explicit answer. Take a real tensor

\[
\phi_{abc},\qquad a=1,\ldots,L,\quad b,c=1,\ldots,n,
\qquad M=n^2,
\]

with the $L$ index much larger than the combined flavor index. At fixed $n$, take $L\to\infty$. A simultaneous $M/L\to0$ limit has the same formal matrix-loop counting, described below.

Write $I=(b,c)$ and define the symmetric flavor Gram matrix

\[
Q_{bc,b'c'}=\sum_a\phi_{abc}\phi_{ab'c'}.
\]

The pillow for the $L$ index and the tetrahedron are

\[
P_a=\operatorname{tr}Q^2,
\qquad
T=\sum_{bb'cc'}Q_{bc,b'c'}Q_{bc',b'c}.
\]

On $\operatorname{Sym}^2(\mathbb R^n\otimes\mathbb R^n)$ define the orthogonal involution

\[
(RQ)_{bc,b'c'}=Q_{bc',b'c},\qquad
Q_\pm=\tfrac12(Q\pm RQ).
\]

It exchanges the two $c$ indices, preserves the symmetric-matrix subspace, and satisfies $R^2=1$. Therefore

\[
P_a=\|Q_+\|^2+\|Q_-\|^2,
\qquad
T=\|Q_+\|^2-\|Q_-\|^2.
\]

The eigenspaces and dimensions are

\[
\mathcal H_+=\operatorname{Sym}^2\mathbb R^n\otimes\operatorname{Sym}^2\mathbb R^n,
\quad r_+=\left[\frac{n(n+1)}2\right]^2,
\]

\[
\mathcal H_-=\Lambda^2\mathbb R^n\otimes\Lambda^2\mathbb R^n,
\quad r_-=\left[\frac{n(n-1)}2\right]^2,
\quad r=r_++r_-=\frac{M(M+1)}2.
\]

Consequently the local potential

\[
V=\frac1{4L}(uP_a+tT)
=\frac1{4L}\left[(u+t)\|Q_+\|^2+(u-t)\|Q_-\|^2\right]
\tag{1}
\]

is positive and coercive whenever $u>|t|$. Indeed $P_a=\operatorname{tr}Q^2\ge(\operatorname{tr}Q)^2/M$, so $V\ge(u-|t|)(\phi^2)^2/(4LM)$. This is a deterministic finite-rank local scalar action, with no disorder averaging or imaginary tetrahedral coupling. The auxiliary contour used to represent its positive quartic does not change that underlying real action.

The model is vector-like with $L$ copies of an $M$-component flavor vector. Both eigenvalues $u\pm t$ of its bilinear coupling are positive. They therefore flow, at leading large $L$, to the critical quantization of all $r$ real symmetric flavor bilinears. This endpoint has enhanced $O(L)\times O(M)$ symmetry.

The primary perturbative anchor is [Benedetti–Gurau–Harribey, arXiv:2011.11276v1](https://arxiv.org/html/2011.11276v1), section 2.4, equations (2.22)–(2.36). With their normalization, the two combinations obey

\[
\beta_S=-\epsilon\bar g_S+2\bar g_S^2,
\qquad
\beta_D=-\epsilon\bar g_D-2\bar g_D^2.
\]

The unique fixed point stable in all five quartic invariant directions has $\bar g_{p,1}=\epsilon/2$ and vanishing tetrahedral and other quartic couplings. Their $D$ combination is the negative of the positive coupling in the minus sector of (1), explaining the sign of its quadratic beta-function term. This source treats the vector limit with the two small ranks fixed; the joint-rank statement below is an additional counting argument, not a quotation of a proven uniform theorem.

## Tetrahedral irrelevance in three dimensions

This conclusion need not use $\epsilon=1$ extrapolation. Introduce one auxiliary $s_A$ for every orthonormal symmetric flavor matrix $E_A$, with $\operatorname{tr}(E_AE_B)=\delta_{AB}$. The normalized bilinears are

\[
O_A=L^{-1/2}\sum_a\phi_{aI}(E_A)_{IJ}\phi_{aJ}.
\]

Their free connected two-point function is proportional to $\delta_{AB}G_\phi^2$, hence in three dimensions to $\delta_{AB}/|x|^2$. At criticality every auxiliary has the inverse bubble propagator and scaling dimension $\Delta_s=2$ at leading large $L$.

Changing the positive numbers $u+t$ and $u-t$ changes the coefficients of the two auxiliary quadratic forms $\sum_{A\in\mathcal H_\pm}s_A^2$. These have dimension four at $L=\infty$. Their RG eigenvalue is

\[
\omega=4-d=1\qquad(d=3).
\]

Thus the original tetrahedral anisotropy is irrelevant at this fully critical rectangular endpoint. The key difference from the equal-rank problem is that the full space of symmetric $M$-flavor bilinears has been critically quantized. No uncritical bilinear sector is left in which this perturbation retains its free quartic dimension.

This identifies a bounded real tetrahedral deformation in a controlled family, but its limiting fixed point is the chiral vector fixed point rather than a CFT with a nonzero tetrahedral coupling. It therefore does not evade the sphere–stress bound through an interacting tetrahedral leading saddle.

## Sphere and stress order

At fixed $M$ and large $L$, the scalar determinant contributes $LM$ free scalars and the $r=M(M+1)/2$ critical auxiliary modes have identical inverse bubble kernels. The round-sphere determinant therefore gives

\[
F=LM F_s-r\frac{\zeta(3)}{8\pi^2}+O_M(L^{-1}).
\]

For the total Ward-normalized stress tensor, every free scalar loop with two normalized bilinear insertions and any stress insertions has flavor factor $\operatorname{tr}(E_AE_B)=\delta_{AB}$. Both the one-auxiliary-exchange class and the two-loop Aslamazov–Larkin class therefore give the same multiplicity $r$. With critically tuned tadpoles, the standard one-channel result yields

\[
\frac{C_T}{C_{T,s}}=LM-r\frac{40}{9\pi^2}+O_M(L^{-1}).
\]

The one-channel stress integral and Ward completion are from [Diab–Fei–Giombi–Klebanov–Tarnopolsky, arXiv:1601.07198v2](https://arxiv.org/html/1601.07198v2), equations (1.9) and (2.19)–(2.26); the same metric and tadpole qualification is recorded in [mixed-vector.md](mixed-vector.md). Here the bilinears include off-diagonal flavor matrices, so the explicit orthonormal matrix trace replaces the diagonal species projector used in that note.

Hence

\[
F-k_s C_T
=r\left[\frac{40F_s}{9\pi^2}-\frac{\zeta(3)}{8\pi^2}\right]+O_M(L^{-1})
=0.013509132869274\ldots\,r+O_M(L^{-1}).
\]

For fixed $n$, the controlled leading gap is positive. No finite-rank threshold follows.

There is also a useful formal joint-rank organization. Integrating out the $L$ vectors gives vertices $L^{1-k/2}\operatorname{tr}s^k$ after normalizing the auxiliary quadratic kernel. A connected orientable auxiliary ribbon vacuum graph with $V$ vertices and $E$ edges carries at most

\[
L^{V-E}M^{2-V+E}=M^2(M/L)^{E-V}.
\]

The Gaussian auxiliary determinant is order $M^2$; the first interacting auxiliary vacuum correction is order $M^3/L$. Nonorientable contractions reduce the power of $M$. Metric differentiation preserves this index counting. This suggests

\[
F-k_sC_T=\frac{M(M+1)}2\,0.013509132869274\ldots+O(M^3/L)
\]

on a controlled massless branch with $M/L\to0$. This is a formal diagrammatic estimate, not a demonstrated uniform bound on renormalized remainders or a proof of finite-rank CFT existence. The fixed-$M$ conclusion is the established asymptotic use of the expansion.

## Boundary of the result

The rectangular construction changes the ranks; it is not obtained simply by rescaling a coupling of an equal-rank $O(N)^3$ theory. At fixed equal ranks, the required enhanced pillow/double-trace coefficients lie outside the conventional perturbative large-$N$ scaling. This batch did not derive a replacement all-order graph expansion, an admissible new equal-rank fixed point, or its $F/C_T$.

[Flodgren, arXiv:2408.13004v1](https://arxiv.org/html/2408.13004v1), section 3.1, identifies a distinct transition at $L\sim n^2$ for $O(n)^2\times O(L)$: for $L\gg n^2$ the optimal scaling is vector-like, whereas $L/n^2$ fixed produces a matrix-vector algebra richer than the ordinary vector or melonic limits. Its conclusions are based on one-loop scaling algebras; the paper explicitly leaves higher-loop exploration open. That transition is the natural remaining route if a non-vector controlled bounded endpoint is sought. It does not supply exact-three-dimensional sphere or stress data.

The remaining issue is therefore precise: obtain a controlled local fixed point in the $L/n^2=O(1)$ matrix-vector regime, or an independently resummed equal-rank enhanced regime. The rectangular vector endpoint above already has a positive leading gap and cannot itself provide the desired violation.

## Final handoff and uncompleted check

The rectangular sphere/stress multiplicity argument above was written down during this batch, but its normalization was not independently checked before the stop instruction. Treat the off-diagonal symmetric-flavor channel normalization, its stress Ward completion, and the simultaneous-rank remainder as pending checks; do not promote the displayed rectangular coefficient to a separately validated new certificate. The fixed-point mechanism and the positive-channel decomposition are the substantive structural result.

A stopped parallel calculation supplied a sharper equal-rank double-trace statement. With $D=(\phi^2)^2$, the exact $O(N^3)$ harmonic projection is

\[
H_4=T-\frac{3N}{N^3+2}D,
\qquad \partial_\phi^2 T=12N\phi^2.
\]

The rank-four traceless operator dimension is

\[
\Delta_{H_4}=2+\frac{160}{3\pi^2N^3}+O(N^{-6}),
\]

using the large-vector-rank formula in [Antipin et al., Physical Review D 104, 085002, equation (7)](https://journals.aps.org/prd/pdf/10.1103/PhysRevD.104.085002). Thus this endpoint has a relevant tetrahedral component directly at $d=3$.

For the all-three-pillow endpoint, the parallel calculation found the algebraic projection

\[
H=T-\frac{2(N^2+N+1)}{Q}(P_a+P_b+P_c)+\frac{3(N+1)}Q D,
\qquad Q=N^3+3N^2+6N+2,
\]

which is annihilated by each pair-contraction operator $\sum_{bc}\partial_{\phi_{abc}}\partial_{\phi_{a'bc}}$. This identifies a quartic sector surviving the auxiliary-channel constraints. The inference $\Delta_H=2+O(1/N)$ is consistent with the source's instability result, but the all-order leading index proof was not finished. No stronger exact-three-dimensional claim is made for this endpoint.

The parallel worker stopped; no running calculation remains. Temporary primary-source downloads are `/tmp/2311.09039.pdf` and `/tmp/2311.09039.txt`. This note is the sole persistent file created in this continuation.
