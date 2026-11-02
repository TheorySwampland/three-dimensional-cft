# Stress metric prescription and dependency map

Status, 2026-11-01: checkpoint for the remaining critical-vector \(c_2\) calculation. The finite prism and pillow terms and the common finite-\(u\) flat self-energy submasters are documented. No bound on the complete \(c_2\) follows yet. This note specifies a concrete covariant metric completion for continuing the calculation and separates each remaining dependency.

## Common metric prescription

Use the local action with quartic coupling \(u/(4N)\), keep \(u\) finite during the calculation, and take the hierarchy

\[
|q|\ll u\ll\Lambda
\]

only after combining the relevant diagrams and critical mass subtraction. Here \(\Lambda\) is an ultraviolet regulator scale.

For an explicit TT source, take

\[
ds^2=dx_1^2+dx_2^2+2h(z)\,dx_1dx_2+dz^2.
\]

The scalar curvature is exactly

\[
R_g=
\frac{2hh''}{1-h^2}
+\frac{3+h^2}{2(1-h^2)^2}(h')^2.
\tag{1}
\]

This follows immediately after rotating \(x_1,x_2\) to obtain the diagonal scale factors \(\sqrt{1+h}\) and \(\sqrt{1-h}\).

Conjugate the conformal scalar operator to a fixed coordinate measure by using the scalar half-density \(\varphi=g^{1/4}\phi\). With \(\xi=1/8\), its expansion through second order is

\[
\begin{aligned}
\mathcal L_g={}&-\partial^2+r
+2h\,\partial_1\partial_2
-h^2(\partial_1^2+\partial_2^2)\\
&-\frac5{16}(h')^2-\frac14hh''+O(h^3).
\end{aligned}
\tag{2}
\]

The last two terms include both the density conjugation and the conformal curvature coupling. Consequently, with \(q=(0,0,Q)\), the ordered first vertex and the mixed second vertex are

\[
\boxed{
\mathcal L'_q(k+q,k)=-2k_1k_2,\qquad
\mathcal L''_{q,-q}(k,k)
=2(k_1^2+k_2^2)-\frac{Q^2}{8}.}
\tag{3}
\]

The coefficient \(-Q^2/8\) is a metric seagull. It must not be discarded merely because the first improvement vertex vanishes in this TT channel.

For example, before adding a UV regulator, the corresponding scalar second variation is

\[
\begin{aligned}
G''_{q,-q}(k,k)
={}&\frac{4k_1^2k_2^2}{k^4}
\left[\frac1{(k+q)^2}+\frac1{(k-q)^2}\right]\\
&-\frac{2(k_1^2+k_2^2)-Q^2/8}{k^4}.
\end{aligned}
\tag{4}
\]

An explicit covariant higher-derivative regulator is

\[
\mathcal L_{\Lambda,g}
=\mathcal L_g+\frac{\mathcal L_g^2}{\Lambda^2}.
\tag{5}
\]

At zero mass and flat metric, its propagator is \(1/k^2-1/(k^2+\Lambda^2)\). The regulator's first and second vertices are fixed by differentiating (5), including both ordered products of \(\mathcal L'_q\) and \(\mathcal L'_{-q}\). Thus the metric response of the regulator is specified rather than chosen after evaluating flat diagrams.

In the same fixed coordinate measure, the auxiliary kernel is

\[
\mathcal H_{u,\Lambda,g}(x,y)
=\frac12G_{\Lambda,g}(x,y)^2+
\frac{\sqrt{g(x)}}{2u}\delta(x-y),
\qquad
\mathcal D=\mathcal H^{-1}.
\tag{6}
\]

The local auxiliary term has zero first TT variation and the second variation

\[
\boxed{\mathcal H''_{\rm local}=-\frac1{2u}\delta(x-y).}
\tag{7}
\]

Equations (3), (5), and (7) specify the seagull contributions in this prescription. The inverse-kernel rules are

\[
G'_a=-G\mathcal L'_aG,
\]

\[
G''_{ab}
=G\mathcal L'_aG\mathcal L'_bG
+G\mathcal L'_bG\mathcal L'_aG
-G\mathcal L''_{ab}G,
\]

\[
\mathcal D''_{ab}
=\mathcal D\mathcal H'_a\mathcal D\mathcal H'_b\mathcal D
+\mathcal D\mathcal H'_b\mathcal D\mathcal H'_a\mathcal D
-\mathcal D\mathcal H''_{ab}\mathcal D.
\tag{8}
\]

The critical scalar mass counterterm must be fixed in the same finite-\(u,\Lambda\) theory. Local vacuum and Einstein counterterms remove the polynomial momentum terms. They cannot supply the nonlocal \(|q|^3\) coefficient. The evaluation of (8) and the critical mass matching has not yet been completed for the full two-loop auxiliary functional.

## Dependency map

The common starting functional is

\[
F_2=-\frac14Q_{\rm a}-\frac18Q_{\rm x}
+\frac1{12}P+\frac18B+F_{2,\rm ct},
\qquad c_2=\mathcal C[F_2].
\]

| Term | Result already obtained | Remaining finite calculation or identity | Consequence of its known sign |
| --- | --- | --- | --- |
| Prism \(P/12\) | The first-variation norm is an explicit convergent integral, \(c_{2,R}\approx-0.0049\). The algebraic \(J\) term is \(-1024/(45\pi^4)\). | Match the algebraic decomposition to (5)–(8), including the second scalar-coincidence response and overlapping tadpole regions. The conditional combination is \(-1024/(45\pi^4)+c_{2,R}\). | The finite norm can be omitted in an upper bound. The sign of the complete prism remains conditional until matching is done. |
| Pillow \(-Q_{\rm a}/4\) | A finite positive norm contributes \(+0.0141607656663\), with analytic upper bound \(64/(3\sqrt{15}\pi^4)\). The flat scalar log-squared Hessian is now exact. | Evaluate the consistently subtracted \(4\kappa\,\partial_s\mathcal F_1''(0)\); its scale dependence must cancel the known scalar log-squared term. | The isolated norm has a positive sign and an analytic upper bound. The auxiliary determinant response has no established sign. |
| Tetrahedron \(-Q_{\rm x}/8\) | An exact completion isolates a finite nonpositive quadratic term built from \(R'\). The self-energy logarithm is known in the same finite-\(u\) prescription. | Evaluate \(B_0''+C_0''\) in the completion \(Q_{\rm x}=A+B_0+C_0\), including its regulator matching. These terms retain second metric variations and a term linear in the defect. | The finite \(A\) contribution can be omitted in an upper bound. The remaining terms have no established sign. |
| Dumbbell and critical counterterm | The first scalar–TT mixed variation vanishes. The common finite-\(u\) linear counterterm is now exact: \(\rho_1=u/(16\pi^2)\), with \(r_1=u\rho_1-K(0)\) and spectral-power derivative \(\rho_1'(0)=6\rho_1\log[u/(8\mu)]\). | Combine these counterterms with the second saddle/coincidence variation at finite \(u,\Lambda\), including overlapping regions and metric Ward normalization. | No separate universal sign is established; finite allocations between diagrams can depend on the intermediate prescription. |

Here

\[
\kappa=-\frac4{3\pi^2},\quad
G_s=\mu^{-2s}L^{-1+s},\quad
H_s=\frac12G_s\odot G_s,\quad
\mathcal F_1(s,g)=\frac12\operatorname{Tr}\log H_s.
\]

The parameter \(s\) varies a spectral power of the fixed three-dimensional operator. Its derivative is not the derivative with respect to dimension of the known leading \(C_T(d)\) result.

The definitions and derivations for the table are in [the prism continuation](stress-prism-continuation.md), [the pillow norm](stress-pillow-norm.md), [the self-energy and tetrahedron reduction](stress-selfenergy.md), and [the prism coincidence analysis](stress-prism-saddle.md).

The new critical counterterm and its power derivative are derived in [stress-critical-linear.md](stress-critical-linear.md), with [a reproducible script](stress-critical-linear.py). The distinction between the infinite-volume critical subtraction and a finite-volume scalar saddle is essential. A raw finite-volume weighted self-energy \(K_{\rm avg}\) is not the critical subtraction.

## What a sign bound could bypass

An upper bound on \(c_2\) need not evaluate either of the finite negative quadratic terms exactly. It may replace each by zero. The positive pillow norm now has the analytic upper bound \(64/(3\sqrt{15}\pi^4)=0.0565475247002\ldots\), proved in [the flat pillow residual note](stress-pillow-residual.md).

Even after those simplifications, the remaining pillow determinant derivative, the tetrahedron linear-defect response, and the common-regulator mass/evanescent completion have no established upper bound. Hence there is presently no route from the signs of the isolated norms to

\[
c_2\le0.7057469950982659\ldots.
\]

If the prism matching were completed and the quoted pillow norm were enclosed, the sum of the still unresolved contributions would need to be bounded above by

\[
\frac4{9\pi^2F_s}+\frac{1024}{45\pi^4}
-c_{2,\rm a,norm}
\approx0.92519436,
\]

after omitting the negative norm terms. This is a target for the remaining calculation, not an established inequality.

Using the analytic upper bound on the positive norm instead of a numerical enclosure gives the stricter but fully explicit target

\[
\frac4{9\pi^2F_s}+\frac{1024}{45\pi^4}
-\frac{64}{3\sqrt{15}\pi^4}
=0.8828075999268469\ldots.
\]

The same unresolved prism matching and remaining-response bound are still required. This number is not a bound on \(c_2\).

## Stable checkpoint

The completed numerical records linked in the notes are [prism seed 3](stress-prism-integral-3.json), [prism seed 5](stress-prism-integral-5.json), [pillow quadrature](stress-pillow-norm.json), and [finite-coupling radial data](stress-finite-coupling.json). Their scripts and the derivations are part of the same checkpoint. No numerical file estimates the complete \(c_2\), and none supplies a finite-\(N\) remainder bound.

The post-checkpoint scalar residual and its analytic norm bound are in [stress-pillow-residual.md](stress-pillow-residual.md), with [code](stress-pillow-residual.py) and [output](stress-pillow-residual.json). The separate [Berger spectral calculation](stress-pillow-spectral-scalar.md), [code](stress-pillow-spectral-scalar.py), and [output](stress-pillow-spectral-scalar.json) are geometry-specific. Their isolated Hessian is not converted to flat \(C_T\).

The [FFT prototype record](stress-auxiliary-flat-grid.md) preserves the implementation and its raw diagnostics. Free-scalar normalization can be calibrated, but the interacting leading coefficient has not yet reproduced \(-40/(9\pi^2)\) in a controlled continuum subtraction. No derivative of that prototype is used as \(c_2\) data.

The subsequent [constant-metric Ward derivation](stress-ward-matching.md) and [direct lattice evaluation](stress-lattice-ward-direct.md) compute the finite metric mismatch without fitting it to the known stress coefficient. Fixed-mass mesh convergence is demonstrated; the extrapolated mismatch is approximately \(-0.113\), with a still ansatz-dependent zero-mass limit. The direct-evaluation note links its code, raw records, and extrapolation diagnostic. The continuum reference contribution is subtracted and added consistently, including its surface term. This identifies a concrete normalization correction, but it has not completed the interacting \(c_1\) validation or yielded \(c_2\).
