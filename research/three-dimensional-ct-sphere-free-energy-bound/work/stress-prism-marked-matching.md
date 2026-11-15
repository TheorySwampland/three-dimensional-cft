# Marked finite coupling completion of the prism

Status, 2026-11-15: partial continuation stopped at Owner's batch cutoff. The finite-coupling prism has an exact completion and an explicit residual functional whose TT Hessian is the remaining matching problem. The proper hard subgraphs are enumerated, and a five-vertex subgraph reduces to an ordinary one-loop finite-coupling integral. Its critical reduction has no primitive logarithmic kernel. The marked residual has not been evaluated or proved to vanish; the full prism upper bound remains conditional.

## Exact finite coupling identity

In the common covariant auxiliary Hilbert space, define
\[
H_0=\frac12G\odot G,\quad
H_u=H_0+cI,\quad D_u=H_u^{-1},\quad
W=H_0D_u=I-cD_u,\quad c=\frac1{2u}.
\]
Let \(\delta_3\) be the diagonal trilinear distribution and set
\[
V_{123}=G_{12}G_{23}G_{31},\qquad
R=V-512H_0^{\otimes3}\delta_3.
\]
The prism is \(P_u=V\cdot D_u^{\otimes3}\cdot V\). At a common finite kernel regulator, ordinary operator algebra gives
\[
\boxed{
P_u=
R\cdot D_u^{\otimes3}\cdot R
+1024R\cdot W^{\otimes3}\delta_3
+512^2\delta_3\cdot(H_0W)^{\otimes3}\delta_3.}
\tag{1}
\]
The tensor powers in (1) act on three different auxiliary legs; they are not ordinary cubes of one operator.

Write
\[
J[g]=\int_{xy}G_g(x,y)^6,\qquad
A_u=H_0W=H_0-cI+c^2D_u.
\]
Then (1) can be rearranged exactly as
\[
\boxed{
P_u=
R D_u^{\otimes3}R-32768J
+1024\int_xG(x,x)^3+\mathcal E_u,}
\tag{2}
\]
\[
\boxed{
\mathcal E_u=
1024R\cdot(W^{\otimes3}-I)\delta_3
+512^2\delta_3\cdot
(A_u^{\otimes3}-H_0^{\otimes3})\delta_3.}
\tag{3}
\]
The cubic coincidence term is subject to the same critical mass/saddle subtraction as the original regulated graph. It is not discarded by an independent sphere prescription.

Equation (3) isolates the mismatch left by replacing the finite-coupling smearing operators with their fixed-momentum limits. Pointwise \(W\to I\) does not prove that \(\mathcal E_u''\) has a vanishing nonlocal limit.

## Metric marks

The exact first and second variations are
\[
W_a'=-cD_{u,a}',\qquad W_{ab}''=-cD_{u,ab}'',
\]
\[
A_{u,a}'=H_{0,a}'+c^2D_{u,a}',\qquad
A_{u,ab}''=H_{0,ab}''+c^2D_{u,ab}''.
\tag{4}
\]
The inverse-kernel derivatives include both ordered first-vertex products and the second metric seagull, as in [the adjacent matching ledger](stress-adjacent-matching.md).

After organizing the flat critical kernels so that \(R_0=0\), the nonlocal TT part of (3) has the formal residual
\[
\begin{aligned}
\mathcal E_u''={}&1024\left[
R''(W^{\otimes3}-I)\delta_3
+2R'(W^{\otimes3})'\delta_3\right]\\
&+512^2\delta_3
\left[(A_u^{\otimes3})''-(H_0^{\otimes3})''\right]\delta_3.
\end{aligned}
\tag{5}
\]
At the original finite ultraviolet regulator, terms containing the regulated \(R_0\) must also be retained until their forests have been subtracted. Equation (5) specifies the critical-kernel organization; it does not assume that those regulator remnants vanish.

For a symmetric kernel \(A\),
\[
\delta_3(A^{\otimes3})''\delta_3
=3\int A^2A''+6\int A A_a'A_b'.
\tag{6}
\]
Thus (4)–(6) provide a direct source-aware expression for the final term, without differentiating a fixed flat cutoff profile.

The isolated finite norm has a controlled limit:
\[
2R'D_u^{\otimes3}R'\longrightarrow
2R'D_0^{\otimes3}R'.
\tag{7}
\]
In flat momentum space \(0<D_u\leq D_0\), and the already established convergent critical sewn norm dominates this quadratic form. Equation (7) concerns only that finite piece; it does not evaluate (5).

## Proper hard subgraph

The triangular prism has scalar edges \(12,23,31,45,56,64\) and auxiliary bridges \(14,25,36\). Its superficially divergent proper connected subgraphs are:

| Subgraph | Number | Degree | Local vertex type |
| --- | --- | --- | --- |
| One auxiliary bridge pair | \(3\) | \(1\) | \(\phi^4\) |
| Rectangle with two scalar edges and two bridges | \(3\) | \(1\) | \(\phi^4\) |
| Complement of one vertex | \(6\) | \(0\) | \(\sigma\phi^2\) |

The scalar triangles themselves are ultraviolet finite. Each five-vertex complement contains two bridge pairs and their rectangular box, so those power forests must be subtracted before a primitive vertex-log residue is assigned. This is more specific than treating every proper divergence as a mass tadpole.

For a five-vertex complement, integrate the finite scalar triangle first. If \(p\neq0\) is the external auxiliary momentum and \(q\) is a scalar momentum, its exact finite-coupling amplitude is
\[
\boxed{
\mathcal V_u(p,q)=
\frac{32M^2}{|p|}
\int_k\frac1{(M+|k|)(M+|p+k|)(q-k)^2},
\qquad M=\frac u8.}
\tag{8}
\]
This follows from the scalar triangle
\(1/(8|p||k||p+k|)\) and the two factors
\(D_u(k)=16M|k|/(M+|k|)\). With critical auxiliary kernels, it becomes
\[
\mathcal V_0(p,q)=\frac{32}{|p|}
\int_k\frac1{(q-k)^2},
\tag{9}
\]
a power tadpole rather than a primitive logarithmic kernel.

The leading finite-\(u\) hard term is
\[
\frac{16M}{\pi^2|p|},
\]
using
\[
\int_k\frac{M^2}{k^2(M+|k|)^2}
=\frac{M}{2\pi^2}.
\]
Angular parity removes the hard expansion terms linear in the external momenta. These facts support the vanishing primitive vertex logarithm after the power forests, but a uniform soft/hard remainder estimate and the precise common pair/box subtraction have not been completed.

They are consistent with the established auxiliary subintegral
\[
S_{{\rm pr},u}(p)=
\frac{u}{4\pi^2p^2}
-\frac1{\pi^2|p|}+O(u^{-1}),
\tag{10}
\]
and its vanishing logarithmic residue \(\Gamma_{\rm pr}=0\); see [the finite-coupling self-energy calculation](stress-finite-coupling.md). Equation (10) is not substituted for the two-metric matching.

## Nonlocal marked region

The completed local scalar-wavefunction and constant auxiliary-normalization cographs cancel by the exact Ward ledgers already established in the adjacent graph. Their cancellation includes finite coefficients and therefore applies whenever the prism hard expansion produces those same local cographs.

That does not settle (5). A physical scalar TT vertex has the short-distance soft term
\[
G'_q(X+r/2,X-r/2)\big|_{\rm soft}
=-\frac{Q^3}{512}r_1r_2\,e^{iqX}.
\tag{11}
\]
In a simultaneously small scalar triangle, this term multiplied by the other two scalar lines has degree zero in the common separation. The corresponding term in the star subtraction has the same degree. Hence a \(Q^3\) soft term in \(R'\), paired with a constant-metric mark on \(W\), can have a finite hard radial moment rather than an inverse-\(M\) suppression. Such a term must be included in \(2R'(W^{\otimes3})'\delta_3\), together with \(R''\) and the last line of (5).

The scalar-coincidence term previously isolated in [the prism saddle analysis](stress-prism-saddle.md) is more restricted: it factors into \(w''\int H_0\) and belongs to critical mass tuning. Removing it does not, without a calculation, remove every soft-metric term of the type (11).

The unfinished calculation is therefore explicit: subtract the pair/box and vertex forests of (8), insert the soft metric expansion in all terms of (5), and combine the induced \(W'\), \(W''\), scalar seagull, and critical-saddle pieces before taking \(Q/M\to0\). Only their sum can establish that the finite offset vanishes, or determine a surviving offset. Unmarked primitive locality and \(\Gamma_{\rm pr}=0\) alone do not establish that conclusion.

## Current scope

Let
\[
\Delta_{\rm pr}
=\lim_{Q/M\to0}\frac1{12}\mathcal C[\mathcal E_u]
\]
denote the remaining matched nonlocal contribution, including any regulated-\(R_0\) forest remainder not already absorbed in the critical mass prescription. The existing finite norm and algebraic sextic term give
\[
c_{2,\rm pr}=
-\frac{1024}{45\pi^4}
-\frac{512}{6Q^3}
R'D_0^{\otimes3}R'
+\Delta_{\rm pr}.
\tag{12}
\]
The new work fixes the exact finite-coupling functional behind \(\Delta_{\rm pr}\) and reduces one relevant vertex subgraph. It does not prove \(\Delta_{\rm pr}=0\), calculate its value, or establish a sign for it. No strengthened prism bound or finite-rank CFT conclusion follows from this partial checkpoint.
