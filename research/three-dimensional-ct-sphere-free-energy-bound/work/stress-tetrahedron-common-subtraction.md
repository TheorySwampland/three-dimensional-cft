# Common finite coupling subtraction for the tetrahedron opening

Status, 2026-11-15: the finite-coupling scalar opening distinguishes two kernels that have the same separated critical power but different finite contacts. Keeping that distinction and the inner star-smearing subtraction gives the separated gradient \(48K/\pi^2\), agreeing with the strict \(B_0+C_0\) reduction. The apparent extra \(48K/\pi^2\) arose from replacing the outer \(D_u/G\) kernel by the endpoint vertex kernel. This mechanism supplies no additional theta-cograph coefficient. It does not yet complete the marked two-metric graph matching, including the logarithmic opposite-edge cross term.

## Two finite coupling kernels

Use
\[
G(r)=\frac1{4\pi r},\qquad
D_u(p)=\frac{16M|p|}{M+|p|},\qquad M=u/8,
\]
and \(\alpha=-4096\pi^2\). Define the two kernels
\[
S_{D,u}(r)=\frac{D_u(r)}{\alpha G(r)},\qquad
S_{\Gamma,u}(p)=\frac1{128}
\int_k\frac{D_u(k)}{k^2(k+p)^2}.
\tag{1}
\]
All ratios and contact contractions are first defined with the same finite regulator. Both kernels tend to \(G^3\) at separated critical points, but this does not identify their finite operator contacts.

The noncontact auxiliary kernel satisfies
\[
D_u(r)=D_0(r)W_1(Mr),\qquad
W_1(z)=\int_0^\infty dv\,\frac{v e^{-v}}{(1+v^2/z^2)^2}.
\]
Consequently
\[
S_{D,u}(r)=G(r)^3W_1(Mr).
\tag{2}
\]
Since \(D_u/k^2=16[1/|k|-1/(|k|+M)]\), the endpoint vertex instead has
\[
S_{\Gamma,u}(r)=G(r)^3W_\Gamma(Mr),\qquad
W_\Gamma(z)=1-\frac{2W_1(z)}{z^2}.
\tag{3}
\]

These profiles have exact Mellin transforms:
\[
\boxed{
\int_0^\infty dz\,z^{t-1}W_1(z)
=-\frac{\pi\Gamma(3+t)}{4\sin(\pi t/2)},}
\]
\[
\boxed{
\int_0^\infty dz\,z^{t-1}W_\Gamma(z)
=-\frac{\pi\Gamma(1+t)}{2\sin(\pi t/2)}.}
\tag{4}
\]
They are first obtained in their convergence strips and then continued. In particular,
\[
\int_0^\infty\frac{dz}{z}[W_1(z)-W_\Gamma(z)]=-\frac32.
\tag{5}
\]
The difference integral converges ordinarily. Multiplying by the angular measure and \(G^3\)'s coefficient gives the finite contact difference
\[
S_{D,u}(p)-S_{\Gamma,u}(p)
=-\frac3{32\pi^2}+o(1)\qquad(|p|/M\to0).
\]
Thus
\[
\boxed{
S_{\Gamma,u}(p)=\frac{2-\log(p^2/M^2)}{32\pi^2}+o(1),\qquad
S_{D,u}(p)=\frac{-1-\log(p^2/M^2)}{32\pi^2}+o(1).}
\tag{6}
\]

There is a useful independent check from the scalar self-energy. Pointwise multiplication gives \(D_u/G=16\pi^2r^2K_u\), so
\[
S_{D,u}(p)=\frac1{256}\Delta_pK_u(p).
\]
Inserting the established finite-coupling expansion
\[
K_u(p)-K_u(0)=\frac8{3\pi^2}p^2
\left[\log\frac M{|p|}+\frac13\right]+o(p^2)
\]
reproduces the second expression in (6), including its \(-1\).

## Inner star subtraction

Let
\[
F_{24}(x)=G_{2x}G_{4x},\qquad
B_{24}(x)=\frac{128}{G_{24}}G_{2x}^2G_{4x}^2.
\]
The critical star–triangle identity is \(D_0F_{24}=B_{24}\). Since
\[
D_uD_0^{-1}=W_u=\frac{M}{M+\sqrt{-\Delta}}
=I-cD_u,\qquad c=\frac1{2u},
\]
the finite-coupling identity is
\[
D_uF_{24}=W_uB_{24}=B_{24}-cD_uB_{24}.
\tag{7}
\]
It is not legitimate to replace \(W_u\) by \(I\) before the logarithmic endpoint subtraction.

For the scalar opening
\[
U_{G,u}(1,2)=
\int_{34}G_{23}G_{34}G_{41}D_{u,13}D_{u,24},
\]
equation (7) gives the exact decomposition
\[
U_{G,u}
=128G^2\left(S_{\rm bare}*\frac{D_u}{G}\right)
-128c\,\mathcal R_u,
\tag{8}
\]
\[
\mathcal R_u(1,2)=
\int_{34}D_{u,13}G_{41}
\frac{D_{u,24}}{G_{24}}G_{23}^2G_{34}^2.
\]

The unsuppressed hard cluster near external point \(1\) factors into \(K(r)=D(r)G(r)\) times
\[
J_u=\int_pD_u(p)G(p)\widehat{G^2}(p)
=\frac{M}{\pi^2}\int_0^\Lambda\frac{dk}{M+k},
\qquad \widehat{G^2}(p)=\frac1{8|p|}.
\]
Hence
\[
cJ_u=\frac1{16\pi^2}\log(1+\Lambda/M).
\tag{9}
\]
The same endpoint divergence in the first term of (8) is
\[
S_{\rm bare}(p)
=\frac1{16\pi^2}\left[1+\log\frac{\Lambda}{|p|}\right].
\tag{10}
\]
For example, the angular integral in
\(S_{\rm bare}(p)=\frac18\int_k[k^2|k-p|]^{-1}\)
is \(4\pi/\max(k,|p|)\). Subtract (9) from (10) before removing the common regulator:
\[
\boxed{
\lim_{\Lambda\to\infty}[S_{\rm bare}(p)-cJ_u]
=\frac{1+\log(M/|p|)}{16\pi^2}
=S_{\Gamma,\rm ren}(p).}
\tag{11}
\]
The sharp radial cutoff is used only to evaluate this convergent difference. Its two summands have the same ultraviolet asymptote, so the difference is unchanged by replacing it with the common covariant regulator.

Equation (11) is the origin of the endpoint \(+2\) convention. Once that endpoint forest has been taken, the inner-star hard cluster has no additional finite \(K(r)\) coefficient at subtraction scale \(M\). Subtracting (9) again after replacing the first term by \(S_{\Gamma,\rm ren}\) would count the same forest twice.

The other possible endpoint cluster, near point \(2\), reduces by
\[
G^2*G^2=\frac G{64}
\]
to
\[
\frac1{64}\int_x\frac{D_u(x)}{G(x)}G(x)
=\frac{D_u(p=0)}{64}=0.
\tag{12}
\]
This equality must be imposed before the contact limit: the product \((D_u/G)G\) is \(D_u\) in the common regulator, even though a contact term may disappear if \(D_u/G\) is first considered alone as a separated distribution. A small common infrared mass gives the same vanishing limit. Single-endpoint regions without the overlapping partner are suppressed by a positive inverse power of \(M\); the only internal pair collision left is integrable. This exhausts the nonlocal \(K\)-type matching for the flat scalar opening, not the two-marked metric graph.

## Separated functional gradient

After (11), the first term of (8) still contains the distinct outer kernel \(D_u/G\). Equation (6) implies
\[
\frac{D_u}{G}
\longrightarrow
\alpha\left(S_{\Gamma,\rm ren}
-\frac3{32\pi^2}I\right)
\]
inside its low-momentum cograph. With
\[
S_{\rm x}=\frac{128}{G}
(S_{\Gamma,\rm ren}*S_{\Gamma,\rm ren}),
\]
the scalar opening becomes
\[
\boxed{
U_G=\frac DG S_{\rm x}-\frac{12}{\pi^2}K}
\tag{13}
\]
at separated critical points, modulo the common local mass and wavefunction extension. The correction follows directly from
\(128\alpha G^2[-3S_{\Gamma,\rm ren}/(32\pi^2)]\)
and \(S_{\Gamma,\rm ren}(r)=G(r)^3\) away from the diagonal.

The auxiliary opening retains the endpoint normalization already matched to its exact finite-coupling logarithm. Therefore the total separated gradient is
\[
\boxed{
4U_G-2G\odot(DS_{\rm x}D)
=\left(96-4\cdot12\right)\frac K{\pi^2}
=\frac{48}{\pi^2}K.}
\tag{14}
\]
It agrees with the strict \(B_0+C_0\) gradient. The apparent discrepancy was produced by using the endpoint \(+2\) kernel for the outer \(D_u/G\) kernel as well. Consequently this comparison does not require an additional \(48K/\pi^2\) completion residue, and it does not support the corresponding positive theta-cograph stress contribution.

A flat-gradient calculation does not determine every quadratic metric functional. Extending (14) to the complete tetrahedron Hessian still requires the marked endpoint regions to be matched before the finite and divergent first-vertex pieces are assembled. In particular, the logarithmic opposite-edge cross term is not an absolutely convergent remainder.

## Outer moment and common trace subtraction

The outer kernel itself has a particularly simple exact momentum Mellin transform:
\[
\boxed{
\int_0^\infty dp\,p^{t-1}S_{D,u}(p)
=M^t\frac{2-t}{128\sin^2(\pi t/2)},\qquad 0<\Re t<2.}
\tag{15}
\]
Fourier-transform (2), use
\(\int_0^\infty dx\,x^{t-1}\operatorname{sinc}x
=\Gamma(t-1)\sin[\pi(t-1)/2]\),
and then (4). Its Laurent series is
\[
M^t\left[
\frac1{16\pi^2t^2}-\frac1{32\pi^2t}
+\frac1{192}+O(t)\right].
\]
For comparison, the endpoint vertex has
\[
\int_0^\infty dp\,p^{t-1}S_{\Gamma,u}(p)
=\frac{M^t}{64(1-t)\sin^2(\pi t/2)}.
\tag{16}
\]
The different single-pole and finite coefficients are another explicit way to see why the profiles cannot be interchanged in an outer stress integral.

The critical norm of the two \(S'\) vertices has nonlocal radial tail
\[
c_SQ^3\frac{dp}{p},\qquad c_S=\frac3{327680\pi^4}.
\]
Thus (15) fixes the outer-line-only matching moment. Setting \(t=-2\epsilon\) gives the raw moment
\[
M^{-2\epsilon}\frac{1+\epsilon}{64\sin^2(\pi\epsilon)}
=M^{-2\epsilon}
\left[\frac1{64\pi^2\epsilon^2}
+\frac1{64\pi^2\epsilon}+\frac1{192}+\cdots\right].
\tag{17}
\]
The outer regulator contributes \(\mu^{2\epsilon}\), so the scale factor cancels at \(\mu=M\). This cancels the double and simple poles of the critical outer trace with the \(-1\) contact in (6), and supplies finite matching \(c_SQ^3/192\). It is only the outer-line sector of the original adjacent graph; the \(W_uB\) insertion in (7) remains part of that graph's marked-metric matching. It cannot be used to replace the entire adjacent graph by an independently regulated \(P_S\).

The endpoint \(+2\) trace and pure-log trace are both evaluated in [the scalar-trace note](stress-tetrahedron-scalar-trace.md), with their contact conversion explicitly retained. If a remaining outer family has
\[
X_\epsilon=\frac{A_{-2}}{\epsilon^2}
+\frac{A_{-1}}{\epsilon}+A_0+\cdots
\]
and its normalization changes by
\(\exp(b\epsilon+c\epsilon^2/2+\cdots)\), its finite part changes by
\[
bA_{-1}+\frac{b^2+c}{2}A_{-2}.
\tag{18}
\]
For a simple-pole cross term the shift is just \(bA_{-1}\). Therefore the double-pole scalar trace and logarithmic opposite-edge cross term must inherit the same marked-graph endpoint normalization; their finite parts cannot be adjusted separately. The shared counterterm is the logarithmic scalar–scalar–auxiliary endpoint vertex fixed by (11), with its theta cograph. The full marked-graph matching is still required to assign the combined finite coefficient.

Reproduction:

~~~sh
uv run --with sympy --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/stress-tetrahedron-common-subtraction.py
~~~

The script checks the exact Mellin coefficients and evaluates the convergent endpoint difference in (11). This continuation fixes the separated gradient and the relevant profiles. It does not provide a numerical physical tetrahedron coefficient or a bound on the complete \(c_2\).
