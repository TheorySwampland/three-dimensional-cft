# Endpoint forest in the tetrahedron completion

Status, 2026-11-15: **the proposed integrated-theta completion and the \(160/(3\pi^4)\) component upper bound are withdrawn.** The theta Mellin identity does not establish the weight supplied by the actual forest. The [common finite-coupling subtraction](stress-tetrahedron-common-subtraction.md) instead gives \(U_G=(D/G)S_{\rm x}-12K/\pi^2\), so the direct scalar gradient is \(48K/\pi^2\), matching the strict \(B_0+C_0\) gradient. This mechanism supplies no additional linear defect residue. The valid Riesz contact and theta Mellin identities below are retained with their limited scope. The remaining two-metric matching is unresolved.

## Dimension deformation

Work first in dimension \(d\), with
\[
G_a(r)=C_a r^{-2a},\qquad
C_a=\frac{\Gamma(a)}
{4^{d/2-a}\pi^{d/2}\Gamma(d/2-a)},
\qquad H_a=\frac12G_a^2.
\]
Write
\[
\mathcal R(\Delta)=
2^{d-2\Delta}\pi^{d/2}
\frac{\Gamma(d/2-\Delta)}{\Gamma(\Delta)}.
\]
The inverse auxiliary kernel is
\[
D_a(r)=d_a r^{-2b},\qquad
b=d-2a,\qquad
d_a=\frac2{C_a^2\mathcal R(2a)\mathcal R(d-2a)}.
\tag{1}
\]
The scalar–scalar–auxiliary vertex remains unique because \(a+a+b=d\). Its star coefficient is
\[
\mathcal U(\alpha_1,\alpha_2,\alpha_3)
=\pi^{d/2}\prod_{j=1}^3
\frac{\Gamma(d/2-\alpha_j)}{\Gamma(\alpha_j)},
\qquad \sum_j\alpha_j=d.
\]

Changing \(a=1/2+s\) in \(d=3\) does not by itself regulate the tetrahedron self-energy. After one unique integration, both remaining chain legs have exponent exactly \(d/2\), for every \(a\). The resulting logarithmic endpoint poles require an independent regulator.

## Common graph regulator

Label the scalar cycle \(12,23,34,41\) and the auxiliary diagonals \(13,24\). Assign exponents
\[
\begin{array}{c|cccccc}
\text{edge}&12&23&34&41&13&24\\ \hline
\text{exponent}&a&a&a-\delta&a-\delta&b+\delta&b.
\end{array}
\tag{2}
\]
Keep the undeformed amplitudes \(C_a,d_a\) and include the common factor \(\mu^{2\delta}\). Vertices \(1,2,3\) remain unique; vertex \(4\) has total exponent \(d-2\delta\). Averaging the same construction over the exceptional vertex restores graph symmetry.

Define
\[
U_A=\mathcal U(a-\delta,a,b+\delta),\qquad
U_B=\mathcal U(a,a,b),
\]
\[
V_\delta=
\pi^{d/2}
\frac{\Gamma(\delta)^2\Gamma(d/2-2\delta)}
{\Gamma(d/2-\delta)^2\Gamma(2\delta)}.
\]
The contact chain is
\[
\mathcal K_\delta=
\mathcal R(d/2+\delta)\mathcal R(d/2-\delta)
\,\delta^{(d)}(x-y).
\tag{3}
\]
A star integration followed by a chain integration gives all six openings. Every row below retains the common \(\mu^{2\delta}\). The last column is the multiplier from varying the deformed edge with respect to its undeformed kernel.

| Opened edge | Raw opening | Gradient multiplier |
| --- | --- | --- |
| \(12,23\) | \(C_a^3d_a^2U_AV_\delta\,r^{-2(d-a-\delta)}\) | \(1\) |
| \(13\) | \(C_a^4d_aU_BV_\delta\,r^{-2(2a-2\delta)}\) | \(r^{-2\delta}\) |
| \(14,34\) | \(C_a^3d_a^2U_Br^{-2(d/2-a)}\mathcal K_\delta\) | \(r^{2\delta}\) |
| \(24\) | \(C_a^4d_aU_Ar^{-2(2a-d/2-\delta)}\mathcal K_\delta\) | \(1\) |

The three openings incident on vertex \(4\) are contact distributions, not zero diagrams. Their remaining chain has complementary exponents \(d/2+\delta,d/2-\delta\). Setting \(1/\Gamma(0)=0\) in a separated-point chain formula would discard those distributions.

For example, the two noncontact scalar openings have the expansion
\[
R_U(a)r^{-2(d-a)}
\left[\frac1\delta-\kappa_S(a)+2\log(\mu r)+O(\delta)\right],
\]
whereas the weighted noncontact auxiliary opening, divided by \(H_a\), is
\[
R_S(a)\left[\frac1\delta+2\log(\mu r)+O(\delta)\right].
\]
Here
\[
R_S(a)=
\frac{8\Gamma(d/2-a)^2\Gamma(2a)}
{\Gamma(d/2)\Gamma(a)^2\Gamma(d/2-2a)},
\qquad
R_U(a)=R_S(a)
\frac{\mathcal R(a)}
{\mathcal R(2a)\mathcal R(d-2a)},
\]
\[
\kappa_S(a)=
-\psi(d/2-a)+\psi(2a-d/2)-\psi(a)+\psi(d-2a).
\tag{4}
\]
At \(d=3,a=1/2\), these are \(R_S=16/\pi^2\), \(R_U=-32/\pi^5\), and \(\kappa_S=3\). These raw constants are not yet endpoint-subtracted finite answers.

## Subtraction before the contact limit

The mechanism can be shown directly in three dimensions. Let
\[
u_\delta(r)=\mu^{2\delta}r^{-3+2\delta}.
\]
Its Fourier transform has a local pole,
\[
\widehat u_\delta(p)
=2\pi\left[
\frac1\delta+2-2\gamma_{\rm E}
-\log\frac{p^2}{\mu^2}+O(\delta)\right].
\tag{5}
\]
Both signs of \(\delta\) have the same finite nonlocal limit after their own endpoint pole is removed. A shared finite contact term fixes the same subtraction convention on both.

Before subtraction, \(u_\delta*u_{-\delta}\) is exactly contact: its Fourier transform is independent of \(p\). Nevertheless its endpoint-subtracted limit is not contact. At separated points the subtraction terms include
\[
\frac{2\pi}{\delta}(u_\delta-u_{-\delta})
\longrightarrow
8\pi r^{-3}\log(\mu r).
\tag{6}
\]
For the equal-sign chain, subtracting the two endpoint poles from \(u_\delta*u_\delta\) gives the same logarithmic coefficient. Equivalently, both renormalized Fourier products tend to the square of the same Fourier logarithm. Terms supported entirely on the external diagonal must still receive their overall local extension; they do not change (6).

Thus the contact and noncontact openings in the table acquire the same renormalized nonlocal chain. This restores the two scalar and one auxiliary openings that were lost in a separated-point evaluation of the three-unique regulator. The raw \(\kappa_S\) term in (4) cannot be retained independently after the endpoint poles multiplying its star coefficient have been subtracted.

An independent detuning \(\eta\) makes the distributional limit explicit:
\[
\begin{aligned}
V_c(\delta,\eta)
={}&\pi^{d/2}
\frac{\Gamma(-\delta)\Gamma(\delta+\eta)
\Gamma(d/2-\eta)}
{\Gamma(d/2+\delta)\Gamma(d/2-\delta-\eta)\Gamma(\eta)}
\,r^{-d+2\eta}.
\end{aligned}
\tag{7}
\]
As \(\eta\to0\), this tends to \(\mathcal K_\delta\) as a distribution. Multiplication by a scalar-opening star factor produces the Fourier Riesz factor \(\mathcal R(d-a-\delta-\eta)\), whose local pole is at \(s+\delta+\eta=0\). This is why setting the separated \(O(\eta)\) coefficient to zero before forest subtraction is unsafe.

## Finite coupling normalization

The required finite endpoint convention is fixed by a one-auxiliary-line vertex, rather than fitted to the stress coefficient. With the momentum-normalized auxiliary regulator,
\[
\Gamma_\delta(p)=16\mu^{2\delta}
\int_q\frac1{(q^2)^{1/2+\delta}(q+p)^2},
\]
the Riesz chain gives
\[
\boxed{
\Gamma_\delta(p)=\frac4{\pi^2}
\left[\frac1\delta+2-\log\frac{p^2}{\mu^2}
+O(\delta)\right].}
\tag{8}
\]
For the finite-coupling auxiliary line \(D_u(k)=16Mk/(M+k)\), the logarithmic hard radial moment is
\[
\int_0^\infty dk\,k^{-1-2\delta}\frac{M}{M+k}
=-\frac{\pi M^{-2\delta}}{\sin2\pi\delta}
=-\frac1{2\delta}+\log M+O(\delta).
\tag{9}
\]
There is no additional constant at \(\mu=M=u/8\). Minimal subtraction of (8) therefore fixes the endpoint kernel
\[
\boxed{
S_{\rm ren}(p)
=\frac{\Gamma_{\rm ren}(p)}{128}
=\frac{2-\log(p^2/M^2)}{32\pi^2}.}
\tag{10}
\]
This differs by \(1/(16\pi^2)\) times the identity kernel from the pure-log convention used in the earlier strict tetrahedron reduction.

Let \(U=S_{\rm ren}*S_{\rm ren}\). Its separated coordinate-space value gives
\[
F:=\frac UG
=\frac{H}{4\pi^2}[\log(Mr)+\gamma_{\rm E}]
=-\frac{\dot H}{16\pi^2}.
\tag{11}
\]
Consequently,
\[
S_{\rm x}=128F=\frac{32}{\pi^2}H[\log(Mr)+\gamma_{\rm E}],
\]
whose Fourier transform obeys
\[
\frac{\widehat S_{\rm x}(p)}{\widehat H(p)}
=\frac{32}{\pi^2}\log\frac M{|p|}.
\tag{12}
\]
Equation (12) agrees, including its zero finite constant, with the exact finite-coupling subintegral in [the common self-energy prescription](stress-finite-coupling.md). This checks the endpoint normalization independently of any stress Hessian.

## Common finite coupling functional gradient

The endpoint kernel in (10) is not the outer kernel \(D_u/G\). The [common-subtraction calculation](stress-tetrahedron-common-subtraction.md) obtains two distinct finite contacts:
\[
S_{\Gamma,u}(p)=\frac{2-\log(p^2/M^2)}{32\pi^2}+o(1),
\qquad
S_{D,u}(p):=\frac1\alpha\left[\frac{D_u}{G}\right](p)
=\frac{-1-\log(p^2/M^2)}{32\pi^2}+o(1),
\]
\[
\alpha=-4096\pi^2,\qquad
S_{D,u}-S_{\Gamma,u}=-\frac3{32\pi^2}I+o(1).
\tag{13}
\]
Their separated critical powers agree, but their finite operator contacts do not. The common inner-star subtraction fixes the endpoint \(+2\) convention: its ultraviolet-divergent summands must be combined before the regulator is removed. The other hard endpoint contraction vanishes only after retaining the identity \((D_u/G)G=D_u\), including the contact contribution.

After that inner subtraction, the scalar opening still contains \(S_{D,u}\) on its outer line. Keeping (13) gives
\[
\boxed{
U_G=\frac DG S_{\rm x}-\frac{12}{\pi^2}K,\qquad K=G\odot D.}
\tag{14}
\]
The term omitted by identifying the outer kernel with the endpoint kernel is \( -12K/\pi^2\) per scalar opening. Its derivation, including the exact convergent endpoint difference and the contact-retaining zero of the other hard cluster, is given in equations (7)–(13) of the common-subtraction note.

The formal replacement \(U_G=(D/G)S_{\rm x}\), together with (11), would give
\[
-\frac{16}{\pi^2}(2D\odot\dot G+G\odot\dot D)
=\frac{96}{\pi^2}K.
\]
That is the naive endpoint identification, not the finite-coupling result. There are four scalar openings, so (14) changes the actual gradient to
\[
\boxed{
J_{\rm direct}
=4U_G-2G\odot(DS_{\rm x}D)
=\left(96-4\cdot12\right)\frac K{\pi^2}
=\frac{48}{\pi^2}K.}
\tag{15}
\]
This agrees with the strict \(B_0+C_0\) scalar gradient. The factor-of-two discrepancy therefore does not require an additional \(48K/\pi^2\) defect residue. The former assignment of such a residue, and the inferred positive theta contribution, are withdrawn.

The endpoint-chain forest identities (5)–(7) remain valid. They do not identify every reduced graph factor with \(S_{\Gamma,u}\); the explicit counterexample to that identification is the outer profile (13). Local scalar mass and wavefunction extensions must still be kept in the same prescription.

## Theta Mellin identity and its limitation

A logarithmic \(\sigma\phi\phi\) triangle contracts to the original local vertex. Its remaining unmarked vacuum cograph is the two-vertex theta graph,
\[
\Theta_u[g]=\int G_g^2D_{u,g}
=2\operatorname{Tr}(H_gD_{u,g}),
\qquad D_{u,g}=(H_g+I/(2u))^{-1}.
\tag{16}
\]
At a common finite operator regulator,
\[
\Theta_u=2\operatorname{Tr}I
+4\partial_{\log u}\mathcal F_{1,u}.
\]
Spectral calculus also proves, for \(0<\operatorname{Re}\eta<1\),
\[
\boxed{
\int_0^\infty du\,u^{-1-\eta}\Theta_u[g]
=\frac{2\pi}{\sin\pi\eta}\operatorname{Tr}(2H_g)^\eta.}
\tag{17}
\]
The nonlocal finite part of this deliberately integrated expression is
\(2\operatorname{Tr}\log H_g=4\mathcal F_1[g]\).

Equation (17) is an identity for its specified Mellin weight. It does **not** show that the actual fixed-\(u\) forest supplies that weight. An ordinary local vertex counterterm multiplying \(\Theta_u\) is a different object; its critical nonlocal Hessian can vanish even though the finite part of the integrated family in (17) is nonzero. Neither a flat-gradient normalization nor the presence of a theta cograph determines the required integration over \(u\). The earlier proposed lift to \(96\mathcal F_1/\pi^2\) used precisely this unsupported step.

## Pair contraction and marked region

The unmarked auxiliary-edge pair contraction remains a useful exact identity. For example,
\[
D_{13}\to2u\delta_{13}
\quad\Longrightarrow\quad
2u\int G_{12}^2G_{14}^2D_{24}
=8u\operatorname{Tr}(HD_uH).
\tag{18}
\]
With \(c=1/(2u)\),
\[
HD_uH=H-cI+c^2D_u.
\]
The first two terms belong to the critically tuned coincidence and local contact sector. The last term is
\[
8uc^2\operatorname{Tr}D_u
=\frac2u\operatorname{Tr}D_u
=-8\partial_{\log u}\mathcal F_{1,u}.
\tag{19}
\]
These identities do not exhaust the regions of a graph containing two physical metric insertions.

In particular, [the opposite-reference calculation](stress-opposite-reference.md) proves a nonlocal logarithm in the mixed reference–remainder term:
\[
\boxed{
I_{LE}\supset
\frac{Q^3}{90\,2^{30}\pi^6}
\log\frac1{\rho_{\rm UV}}.}
\tag{20}
\]
The physical first vertex already contains a nonanalytic \(Q^3\) soft term. Its insertion in an all-vertex collapse produces (20), even though an unmarked primitive hard expansion is local. Thus unmarked superficial-degree counting cannot establish quadratic forest exhaustion. The finite part of (20), its endpoint normalization, and the other marked regions must be matched in the original finite-coupling graph.

## Finite norm and remaining scope

The isolated quadratic defect norm retains the established expression
\[
(A_{\rm finite})''=-16384\pi^2\mathcal N_{\rm x},
\qquad \mathcal N_{\rm x}\geq0.
\]
Its separated finite-coupling kernel is controlled by
\[
D_u(r)=D_0(r)W_1(Mr),\qquad
W_1(t)=\int_0^\infty
\frac{v e^{-v}}{(1+v^2/t^2)^2}\,dv,
\]
with \(0<W_1\leq1\), \(W_1\to1\), and \(0<D_u(p)\leq D_0(p)\). The outer contact vanishes in this isolated norm using \(R'=O(r)\) and \(1/G^2=O(r^2)\). This controls that finite piece; it does not identify the full marked defect contribution.

There is no established \(160/(3\pi^4)\) upper bound on the completed defect sector from this calculation, and no additional positive theta term should be added to it. The actual progress is the common finite-coupling scalar-gradient resolution (15), the explicit distinction between endpoint and outer contacts (13), and the retained contact/Mellin identities. The full quadratic tetrahedron matching, including the mixed logarithm (20), remains open.

The subsequent [marked finite-coupling ledger](stress-adjacent-matching.md) supplies the actual two-parameter operator Mellin representation. A logarithmic vertex pole generates the ordinary fixed-coupling theta cograph multiplied by its logarithm, whose completed nonlocal critical Hessian vanishes. It does not generate the previously proposed scale-integrated theta functional. That note also proves cancellation of the complete local scalar-wavefunction hard class and identifies the remaining momentum-dependent logarithmic matching.
