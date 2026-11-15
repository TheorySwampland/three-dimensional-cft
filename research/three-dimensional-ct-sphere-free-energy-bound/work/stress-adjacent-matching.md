# Marked finite coupling ledger for the adjacent stress graph

Status, 2026-11-15: two classes of nonlocal hard-soft matching terms cancel after all metric marks are retained. A hard scalar wavefunction coefficient \(z_uL\) gives opposite contributions \(+z_uQ^3/32\) and \(-z_uQ^3/32\). A hard auxiliary normalization \(c_uH\) completes to the theta cograph, whose nonlocal metric Hessian vanishes in the ordered critical limit. These cancellations include finite coefficients, not only poles. The remaining logarithmic soft kernel and opposite-edge cross term are still required for the complete tetrahedron response.

## Metric variation of the smearing operator

Keep the same finite coupling and covariant ultraviolet prescription as in [the common subtraction](stress-tetrahedron-common-subtraction.md). In the covariant auxiliary Hilbert space set
\[
D_0=H^{-1},\qquad D_u=(H+cI)^{-1},\qquad
c=\frac1{2u},\qquad W_u=HD_u=I-cD_u.
\tag{1}
\]
The scalar mass and coincident subtractions are fixed before taking the massless critical limit. A local measure-seagull term contributes only local metric polynomials in the present TT projection; it is retained in the common regulator rather than assigned an independent nonlocal finite part.

For two metric marks \(a,b\), inverse differentiation gives
\[
D_{u,a}'=-D_uH_a'D_u,
\]
\[
D_{u,ab}''=
D_uH_a'D_uH_b'D_u+
D_uH_b'D_uH_a'D_u-D_uH_{ab}''D_u.
\]
Consequently
\[
\boxed{
W_{u,a}'=cD_uH_a'D_u,\qquad
W_{u,ab}''=-cD_{u,ab}''.}
\tag{2}
\]
Equivalently,
\[
D_{u,a}'=W_uD_{0,a}'W_u,
\]
\[
\boxed{
D_{u,ab}''
=W_uD_{0,ab}''W_u
-c\left[
W_uD_{0,a}'W_uD_{0,b}'W_u+
W_uD_{0,b}'W_uD_{0,a}'W_u
\right].}
\tag{3}
\]
The second line in (3) is absent if the flat smearing factor is held fixed while the metric is varied.

These terms need not vanish merely because \(W_u\to I\) at fixed momentum. For a constant off-diagonal shear, let \(x=|p|/M\), \(w=(1+x)^{-1}\), \(M=u/8\). Then
\[
W'_u(p,p)=w(1-w)\frac{p_1p_2}{p^2},
\]
and the hard radial moment is finite:
\[
\int_0^\infty\frac{dp}{p}w(1-w)=1.
\tag{4}
\]
The related moment \(\int(dp/p)w(1-w)(1-2w)=0\) is another useful check, but is not by itself the complete second-metric identity.

## Assignment of the adjacent graph

The original graph with two scalar marks is
\[
I_{\mathrm{adj},u}
=\int_{1234}G'_{12}G'_{23}G_{34}G_{41}D_{u,13}D_{u,24}.
\tag{5}
\]
Both auxiliary lines in (5) are unmarked. At the flat background,
\[
F_{13}(x)=G_{1x}G_{3x},\qquad
B_{13}(x)=\frac{128}{G_{13}}G_{1x}^2G_{3x}^2,
\]
and the exact finite-coupling star rewrite is
\[
\boxed{
I_{\mathrm{adj},u}
=\int_{123}D_{u,13}G'_{12}G'_{23}[W_uB_{13}](2).}
\tag{6}
\]
The inner \(W_u\) in this equation is unmarked. Thus replacing it by \(I\) is an approximation requiring a matching term; adding \(W'_u\) to (6) would instead change the assignment of metric marks.

For a general metric the critical star defect also remains:
\[
D_uF_{13}
=W_uB_{13}+D_u(R_{13\cdot}/G_{13}).
\tag{7}
\]
Differentiating (7), rather than first setting \(R_0=0\), gives
\[
(D_uF)'=W_uB'+W_u'B+D_uR'/G
\]
at the separated flat point. Its second variation contains
\[
W_uB''+W_a'B_b'+W_b'B_a'+W_{ab}''B
\]
and the corresponding \(D_uR''/G\), \(D_u'R'/G\), and denominator-variation terms. These \(W'\) and \(W''\) contributions represent auxiliary-marked graphs already present in a direct differentiation of \(Q_{\mathrm x}\). They must not be added a second time if the correction (3) has already been included.

This ledger distinguishes the fixed two-\(G'\) graph (5) from the full Hessian. A finite value assigned to \(P_S\) alone cannot replace both.

## Scalar wavefunction hard region

Open a scalar edge of the original tetrahedron. The remaining flat two-loop self-energy is
\[
U_{G,u}(p)=\int_{k,l}
D_u(k)D_u(l)
G(p-k)G(p-l)G(p-k-l).
\tag{8}
\]
At fixed positive infrared regulator, its complete constant-metric variation obeys
\[
U_{G,u}'(p,p)
=-2p_1p_2\frac{\partial U_{G,u}(p^2)}{\partial p^2}.
\tag{9}
\]
This is a change-of-variables Ward identity for the original finite-\(u\) integral. The right side contains the sum of two adjacent scalar marks, one opposite scalar mark, and two auxiliary marks. Retaining only the scalar marks does not satisfy (9).

Suppose a hard region supplies the local scalar wavefunction coefficient
\[
U_{G,u}(p)\big|_{\rm hard}=z_u p^2
\]
after its mass term is tuned. The coefficient can contain regulator logarithms and a finite part. For a nonzero TT momentum \(q=(0,0,Q)\), the nonlocal soft term in the scalar first vertex is
\[
G_q'(r)\big|_{\rm soft}
=-\frac{Q^3}{512}r_1r_2.
\tag{10}
\]
For example, Fourier expansion gives the coefficient
\[
\int_k k_1k_2G_q'(k,k+q)
=2\int_k\frac{k_1^2k_2^2}{k^2(k+q)^2}
=\frac{Q^3}{512}.
\]
The center phase can be Taylor expanded in the hard region; extra powers of its size are suppressed.

There are four choices of the soft scalar edge and two orderings of the metric marks. Combining (9)–(10) therefore gives the hard-soft contribution of all crossed marks:
\[
\begin{aligned}
Q_{\mathrm x}''\big|_{\rm crossed,\;scalar\ hard}
&=8\int G_{\rm soft}'\,U_{G,u}'\\
&=\frac{8Q^3}{512}
\partial_{p_1}\partial_{p_2}
(-2z_up_1p_2)\big|_{p=0}\\
&=-\frac{z_uQ^3}{32}.
\end{aligned}
\tag{11}
\]
The four single second-scalar-vertex terms give
\[
Q_{\mathrm x}''\big|_{\rm second\ scalar,\;hard}
=4z_u\operatorname{Tr}(LG'')
=\frac{z_uQ^3}{32},
\tag{12}
\]
using the nonlocal free-scalar identity \(\operatorname{Tr}(LG'')=Q^3/128\). Thus
\[
\boxed{
Q_{\mathrm x}''\big|_{\rm completed\ scalar\ wavefunction\ region}=0.}
\tag{13}
\]

Equivalently, the completed local cograph is \(4z_u\operatorname{Tr}(L_gG_g)\). Its TT nonlocal terms are
\[
4z_u\left[
\operatorname{Tr}(LG'')+
2\operatorname{Tr}(L'G')+
\operatorname{Tr}(L''G)
\right],
\]
where \(\operatorname{Tr}(L'G')=-Q^3/256\) and the last term is local. This gives (13) with the same multiplicities.

The cancellation is a finite-coupling, fully marked statement. It does not authorize replacing \(\operatorname{Tr}(LG_\epsilon)\) by \(\operatorname{Tr}I\) before continuing an analytic pole. Such an evanescent trace can carry a finite metric term. Rather, a meromorphic computation must reproduce (11)–(13) when it is matched to the common covariant regulator, including its regulator-source vertices and wavefunction counterterm. The already identified scalar wavefunction hard region therefore cannot supply an additional arbitrary finite stress coefficient.

## Auxiliary normalization hard region

The analogous constant part of the auxiliary opening has
\[
S_{\mathrm x,u}(p)\big|_{\rm constant}=c_uH(p).
\tag{14}
\]
There are two auxiliary openings, so its completed vacuum cograph is
\[
c_u\Theta_u,\qquad
\Theta_u=2\operatorname{Tr}(HD_u).
\]
Its full metric-mark ledger is
\[
\boxed{
(c_u\Theta_u)''=
2c_u\operatorname{Tr}(H''D_u)
+4c_u\operatorname{Tr}(H'D_u')
+2c_u\operatorname{Tr}(HD_u'').}
\tag{15}
\]
The mixed term includes both mark orderings. Using (1)–(2),
\[
\Theta_u=2\operatorname{Tr}I-2c\operatorname{Tr}D_u,
\]
\[
\boxed{
\Theta_u''=-2c\operatorname{Tr}D_u''
=4\partial_{\log u}\mathcal F_{1,u}''.}
\tag{16}
\]
This identity retains the second auxiliary vertex in (3); freezing \(W_u\) spoils it.

The matched finite-coupling auxiliary Hessian tends to the finite critical value with corrections suppressed by positive powers of \(Q/M\), including logarithms; see [the spectral matching](stress-spectral-matching.md). Hence
\[
\boxed{
\lim_{Q/M\to0}
(c_u\Theta_u'')_{\rm nonlocal}=0}
\tag{17}
\]
for the endpoint coefficients \(c_u=O(\log M)\) appearing here. Ultraviolet endpoint subtraction and critical mass tuning precede this limit. A divergent unrenormalized \(\log\Lambda\) coefficient must not be multiplied by an already taken infrared limit.

Equations (13) and (17) concern distinct local counterterm types. They are a ledger for their completed cographs, not a prescription to count overlapping forests twice.

## Common operator Mellin regulator

There is an exact way to retain the actual finite-\(u\) profile and all its metric marks in one meromorphic functional. At a finite positive operator regulator,
\[
\boxed{
D_u=\int_{\gamma-i\infty}^{\gamma+i\infty}
\frac{d\epsilon}{2\pi i}\,
\Gamma(\epsilon)\Gamma(1-\epsilon)c^{-\epsilon}
D_0^{\,1-\epsilon},\qquad 0<\gamma<1.}
\tag{18}
\]
This is the scalar inverse Mellin transform of \(x/(1+cx)\), applied by spectral calculus. The two auxiliary lines of the tetrahedron receive independent parameters \(\epsilon_1,\epsilon_2\). The resulting double Mellin integral represents the original finite-coupling graph, not a new cutoff profile.

The metric derivatives act on the operator powers. For \(f_\epsilon(x)=x^{1-\epsilon}\), their matrix elements are
\[
[f_\epsilon(D_0)]'_{ij}
=f_\epsilon^{[1]}(d_i,d_j)(D_0')_{ij},
\]
\[
\begin{aligned}
[f_\epsilon(D_0)]''_{ij}
={}&f_\epsilon^{[1]}(d_i,d_j)(D_0'')_{ij}\\
&+\sum_k f_\epsilon^{[2]}(d_i,d_k,d_j)
\left[(D'_{0,a})_{ik}(D'_{0,b})_{kj}
+(D'_{0,b})_{ik}(D'_{0,a})_{kj}\right].
\end{aligned}
\tag{19}
\]
The second divided difference is \(O(\epsilon)\), so it can leave a finite contribution against a subgraph pole. Changing a flat momentum multiplier while holding its metric vertex fixed omits these terms. Integrating (19) with (18) reproduces the \(W'\) and \(W''\) ledger (2)–(3).

A logarithmic triangle illustrates the required order. Let its pole be \(a/\epsilon_1\), with \(a\) including the graph multiplicity. Its remaining cograph is proportional to
\[
\operatorname{Tr}(H D_0^{1-\epsilon_2})
=\operatorname{Tr}D_0^{-\epsilon_2}.
\]
The first Mellin kernel obeys
\[
\operatorname*{Res}_{\epsilon_1=0}
\left[
\Gamma(\epsilon_1)\Gamma(1-\epsilon_1)c^{-\epsilon_1}
\frac{a}{\epsilon_1}
\right]
=a\log(1/c).
\tag{20}
\]
The second Mellin integral then gives the ordinary fixed-\(u\) theta cograph. Thus the pole counterterm is proportional to \(\log(1/c)\Theta_u\), with the normalization of the chosen cograph; it is not an integral \(\int du\,\Theta_u/u\). Its completed critical metric response is covered by (15)–(17).

The absence of a constant term in \(\pi\csc(\pi\epsilon)=1/\epsilon+\pi^2\epsilon/6+\cdots\) is essential in (20). Higher poles can use the \(\pi^2\epsilon/6\) term, so the two Mellin parameters and proper forests must remain independent until the marked functional has been subtracted. Setting \(\epsilon_1=\epsilon_2\) at the outset does not preserve this bookkeeping.

Equations (18)–(20) specify a common source-aware continuation for the adjacent and opposite-edge graphs. They explain why independently normalized finite parts of \(P_S\) and \(I_{\ell E}\) are insufficient, even when each individual integral has been evaluated accurately.


## Remaining logarithmic soft term

The auxiliary opening also contains
\[
\frac{S_{\mathrm x,u}(p)}{H(p)}
=\frac{32}{\pi^2}\log\frac M{|p|}+o(1).
\]
With contact scale \(\mu\), separate it as
\[
S_{\mathrm x,u}
=\frac{32}{\pi^2}\log(M/\mu)\,H
-\frac{16}{\pi^2}H\log(p^2/\mu^2)+o(H).
\tag{21}
\]
Equation (17) removes the first, local multiplicative-normalization cograph. The second is a genuine momentum-dependent soft kernel.

At flat metric, \(\dot H=2H\log(p^2/\mu^2)\) for the scalar spectral family. This flat identity does not prove that the full two-metric completion of the second term in (21) is just a spectral derivative of \(\mathcal F_1\). Its actual marked endpoint and star-defect terms are precisely where the remaining opposite-edge cross integral enters. They must be retained when the evaluated \(P_S\), logarithmic norm, and crossed vertex are combined.

The cancellations above therefore reduce the matching problem: finite scalar-wavefunction constants and finite auxiliary-normalization constants cancel when their actual finite-\(u\) metric marks are completed. The [outer-opposite first-pair sector](stress-opposite-matching.md) has now been matched with its actual profile weights, but its remaining logarithm must be combined with the inner-\(W_u\) and other marked sectors. The momentum-dependent logarithmic soft kernel and its shared endpoint forest remain. No numerical physical value for the full tetrahedron or \(c_2\) follows yet.

## Reproduction

The companion calculation checks the ordered inverse-kernel ledger with exact noncommuting matrices, the two radial moments following (4), and the scalar nonlocal coefficient cancellation:

~~~sh
uv run --with sympy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-adjacent-matching.py
~~~

The matrix calculation checks ordering and multiplicity; the continuum conclusions additionally use the stated covariance, common subtraction, and critical-limit arguments. These new reductions await independent review.
