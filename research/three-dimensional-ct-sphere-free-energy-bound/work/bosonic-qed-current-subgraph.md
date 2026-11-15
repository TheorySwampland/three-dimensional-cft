# Gauge self-energy insertion in the bosonic current

Status, 2026-11-15: a direct Riesz calculation of the disputed gauge-self-energy insertion agrees with the general-dimensional appendix of the new scalar-QED current paper. It also identifies a sign typo in that paper's displayed three-dimensional comparison equation. The corrected sign accounts quantitatively for the full reported difference from the older current result, if the other diagrams are matched as stated by the new source. This is a focused subgraph calculation, not an independent audit of every current or stress diagram. The sphere coefficient inferred from those current data retains that source dependence.

## Conflict to isolate

[Guo–Li, arXiv:2606.26623v1](https://arxiv.org/html/2606.26623v1), equation (55), compares its Landau-gauge self-energy insertion $D'_1$ with the cutoff calculation of [Huh–Strack–Sachdev, arXiv:1307.6863v2](https://arxiv.org/html/1307.6863v2). The general-dimensional expression in the former's Appendix F, equation (89), and its displayed equation (55) disagree in the finite sign when specialized to $d=3$.

Write

\[
P_{\mu\nu}=\delta_{\mu\nu}-\frac{p_\mu p_\nu}{p^2},
\qquad L_{\mu\nu}=\frac{p_\mu p_\nu}{p^2},
\qquad Q_{\mu\nu}=-P_{\mu\nu}.
\]

The old paper's Table 2 or Table 3 gives gauge self-energy graph 3 with multiplicity $a_3=2$. With the common flavor trace suppressed, its listed transverse finite term is $|p|/(3\pi^2N)$ per insertion, hence $2|p|/(3\pi^2N)$ after multiplying by $a_3$. Its longitudinal term similarly totals $-4|p|/(3\pi^2N)$. Its logarithmic term totals $-8|p|\log(\Lambda/|p|)/(3\pi^2N)=-4|p|\log(\Lambda^2/p^2)/(3\pi^2N)$. The new appendix instead implies the finite transverse term $-26|p|/(9\pi^2N)$. The direct calculation below establishes the latter value in the explicitly specified analytic prescription.

## One-loop scalar insertion

Use the momentum measure $\int_q=\int d^3q/(2\pi)^3$ and the independently regulated photon propagator

\[
D_{ab}(q)=\frac{16\mu^{2\epsilon}}{N(q^2)^{1/2+\epsilon}}
\left(\delta_{ab}-\frac{q_aq_b}{q^2}\right).
\tag{1}
\]

The zero-momentum mass sector is removed by critical tuning. Transverse contraction of the two scalar-photon vertices gives

\[
\Sigma_A(k)=\frac{64\mu^{2\epsilon}}N
\int_q\frac{k^2-(k\cdot q)^2/q^2}
{(q^2)^{1/2+\epsilon}(q+k)^2}.
\tag{2}
\]

For arbitrary $a$, define the scalar Riesz bubble

\[
\int_q\frac1{(q^2)^a(q+k)^2}
=c(a)(k^2)^{1/2-a},
\]

\[
c(a)=\frac{\Gamma(a-1/2)\Gamma(3/2-a)\Gamma(1/2)}
{(4\pi)^{3/2}\Gamma(a)\Gamma(2-a)}.
\tag{3}
\]

Set $a=1/2+\epsilon$. The identity $2k\cdot q=(q+k)^2-q^2-k^2$ reduces (2), with the usual scaleless terms removed, to

\[
\Sigma_A(k)=\frac{64\mu^{2\epsilon}}N
c(a)f(\epsilon)(k^2)^{1-\epsilon},
\]

\[
\boxed{
f(\epsilon)=\frac12
-\frac{1/2-\epsilon}{4(3/2-\epsilon)}
+\frac{1/2-\epsilon}{4(1/2+\epsilon)}
=-\frac2{(2\epsilon-3)(2\epsilon+1)}.}
\tag{4}
\]

No finite current normalization has been selected to obtain this expression; it follows from the regulated propagator and elementary gamma recurrences.

## Outer current bubble

The self-energy can be inserted on either scalar line of the current bubble. Including both positions gives

\[
D'_{1,\mu\nu}(p)
=\frac{128\mu^{2\epsilon}}N c(a)f(\epsilon)
\int_k\frac{(2k+p)_\mu(2k+p)_\nu}
{(k^2)^{1+\epsilon}(k+p)^2}.
\tag{5}
\]

For a transverse component, Feynman parametrization gives the coefficient

\[
j_T(\epsilon)=
\frac2{(4\pi)^{3/2}}
\frac{\Gamma(\epsilon-1/2)\Gamma(3/2)\Gamma(3/2-\epsilon)}
{\Gamma(1+\epsilon)\Gamma(3-\epsilon)}.
\tag{6}
\]

It multiplies $(p^2)^{1/2-\epsilon}$. The original transverse integrals have a common convergence region $1/2<\operatorname{Re}\epsilon<1$, and the resulting gamma expression defines their continuation to zero. The longitudinal projection is obtained meromorphically from $p\cdot(2k+p)=(k+p)^2-k^2$, equivalently by a second analytic regulator before continuation.

All gamma factors cancel in the product $128c(a)f j_T$. Thus

\[
\boxed{
D'_{1,\mu\nu}(p)=
\frac{\mu^{2\epsilon}(p^2)^{1/2-\epsilon}}N
\left[d_T(\epsilon)P_{\mu\nu}
+d_L(\epsilon)L_{\mu\nu}\right],}
\tag{7}
\]

\[
\boxed{
d_T(\epsilon)=
\frac{2f(\epsilon)}
{\pi^2\epsilon(\epsilon-1/2)(2-\epsilon)(1-\epsilon)},
\qquad
d_L(\epsilon)=
\frac{2f(\epsilon)}{\pi^2(\epsilon-1/2)(2-\epsilon)}.}
\tag{8}
\]

The Laurent coefficients are

\[
d_T=-\frac4{3\pi^2\epsilon}-\frac{26}{9\pi^2}+O(\epsilon),
\qquad d_L=-\frac4{3\pi^2}+O(\epsilon).
\tag{9}
\]

Equivalently, in the $Q,\delta$ basis used by the new paper,

\[
\boxed{
D'_{1,\mu\nu}(p)=\frac{|p|}N
\left\{\left[
\frac4{3\pi^2}\left(\frac1\epsilon-\log\frac{p^2}{\mu^2}\right)
+\frac{14}{9\pi^2}\right]Q_{\mu\nu}
-\frac4{3\pi^2}\delta_{\mu\nu}\right\}+O(\epsilon).}
\tag{10}
\]

The sign before $14/(9\pi^2)$ is positive. Appendix F, equation (89), gives the same result: at $d=3$, $\gamma^{\rm Scalar\ QED}=-16/\pi^2$, $\mathcal N_{JJ}=1/16$, and $\Psi(3)=0$. The negative sign printed in the first line of equation (55) is therefore inconsistent with both its own appendix and (10).

## Magnitude and scheme meaning

After matching the pole to the cutoff logarithm, the old and new transverse finite pieces differ by

\[
-\frac{26}{9\pi^2}-\frac2{3\pi^2}
=-\frac{32}{9\pi^2}.
\]

The leading current bubble is $-|p|P/(16)$, so the difference in its relative $1/N$ coefficient is

\[
\boxed{\Delta c_J=\frac{512}{9\pi^2}=5.764\ldots .}
\tag{11}
\]

This explains why the final current discrepancy is large even though the incorrectly printed equation (55) appears to show a much smaller difference. Replacing the disputed old table entry by (9), while keeping its other entries, produces the shift (11). The new source states that the remaining diagrams agree; this focused note does not recompute them all or determine how the older cutoff prescription produced its finite value.

More explicitly, the unevaluated source inputs for the flavor current are the new paper's Figure 7 terms $D_1,D_2,D'_2,D_3,D_4$ in Appendix F, equation (89): the density-auxiliary insertion and exchange, photon exchange, and current seagull contributions. For the topological endpoint, the analogous remaining two-loop terms and all three-loop contributions in Figure 11 remain source inputs; the latter include the distinct Figure 11 terms $D_3,D_5,D_7$ given in equation (92). In the old paper's notation, Table 2 rows $1,2,4,5,6$ and Table 3 rows $1,2,4,5,6,7,8,9$, with their stated multiplicities, have not been independently recalculated here. In particular, numerical agreement of the total shift is not a new evaluation of the old Table 3 photon-exchange value $-0.110$ or its three-loop values.

An individual diagram's finite part can change with analytic-regulator normalization or finite field counterterms. Such changes must be accompanied by the corresponding vertex and seagull terms. Their sum cannot arbitrarily change the nonlocal coefficient of a current with fixed charge normalization. In particular, a finite rescaling of a compact unit-charge current changes its charge generator and is not a scheme change of the same observable. Local background counterterms produce contact terms, not the separated $|p|$ coefficient.

Thus the completed normalized current discrepancy cannot be dismissed solely as a freely adjustable current renormalization. The calculation above supports the new appendix's subgraph and identifies its main-text sign typo. A full prescription-level comparison of the remaining old and new diagrams would be needed to declare their entire disagreement independently settled.

## Sphere implication retained parametrically

Let $P=\Pi_1(1)$ be the properly matched critical scalar-QED polarization correction. The [boundary free-energy derivation](bosonic-qed-boundary-free-energy.md) gives, without choosing between endpoint source values,

\[
\boxed{F_1=\frac P4-\frac2{3\pi^2}.}
\tag{12}
\]

Using the new source's $P=272/(3\pi^2)-4$ gives $F_1=22/\pi^2-1$. The affine interpolation and the differential identity remain useful separately from that numerical input. The unknown next stress coefficient and finite-rank remainder remain independent limitations.
