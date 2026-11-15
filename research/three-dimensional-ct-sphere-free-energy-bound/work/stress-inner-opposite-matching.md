# Inner smearing checkpoint for the marked tetrahedron

Status, 2026-11-15: unfinished working reduction at Owner's batch cutoff. No coefficient or finite offset for the completed inner-\(W_u\) sector was obtained in this continuation. The exact finite-coupling completion and a reduced flat functional gradient are recorded below, together with a simple unmarked inner-kernel identity. These formulas do not cancel the logarithm in the already matched outer-opposite sector.

## Exact finite coupling completion

Use the common prescription of [the adjacent marked ledger](stress-adjacent-matching.md):
\[
H_0=G^2/2,\qquad
D_u=(H_0+cI)^{-1},\qquad
c=\frac1{2u},\qquad
W_u=H_0D_u=I-cD_u.
\]
For each pair \(1,3\), define
\[
F_{13}(z)=G_{1z}G_{3z},\qquad
B_{13}(z)=\frac{512}{G_{13}}H_{1z}H_{3z},
\]
\[
F_{13}=R_{13}/G_{13}+H_0B_{13}.
\]
Completing the original quadratic form with \(D_u\), without replacing \(W_u\) by the identity, gives
\[
\begin{aligned}
Q_{{\rm x},u}={}&A_u+B_{0,u}+C_{0,u}+X_{1,u}+X_{2,u},\\
X_{1,u}={}&-1024c
\int_{13zw}\frac{D_{u,13}}{G_{13}^2}
R_{13z}D_{u,zw}H_{1w}H_{3w},\\
X_{2,u}={}&-c\int_{13}D_{u,13}
\langle B_{13},W_uB_{13}\rangle .
\end{aligned}
\tag{1}
\]
This uses only \(D_uH_0=W_u\) and \(H_0D_uH_0=H_0-cW_u\). It is the same finite-\(u\) completion used to delimit the sector in [the outer-opposite matching](stress-opposite-matching.md).

The metric variations remain
\[
W'_u=cD_uH'D_u,\qquad W''_u=-cD''_u,
\]
\[
D_u''=WD_0''W-c\left(WD'_{0,q}WD'_{0,-q}W+
WD'_{0,-q}WD'_{0,q}W\right).
\tag{2}
\]
In particular, differentiating (1) includes the extra second-auxiliary-vertex contribution evaluated in [the marked auxiliary note](stress-marked-auxiliary.md). Its value \(-1.07830547\ldots\) in the specified component normalization must not be added again to a result obtained by fully differentiating (1).

## Flat functional gradient reduction

Set
\[
S=G^3,\qquad U=S*S,\qquad F=U/G,\qquad
P_{1,u}=D_u/G,\qquad P_{2,u}=D_u/G^2.
\]
At the massless flat scalar kernel, the star integration in the first variation of \(B_{0,u}+C_{0,u}\) reduces the separated expression to
\[
\boxed{
J_{BC,u}
=
512G^2(S*P_{1,u})
-128G\odot(D_u F D_u)
-262144G\,L_{2,u},}
\tag{3}
\]
where
\[
L_{2,u}(x,y)=
\int dz\,dw\,P_{2,u}(z,w)
H(z,x)H(w,x)H(z,y)H(w,y).
\tag{4}
\]
The pointwise and operator products in (3) are distinct. For example, \(D_uFD_u\) is operator composition; the final factor \(G\) is multiplied pointwise.

One way to obtain (3) is to keep the variation of \(R\) in \(C_0\) rather than setting it to zero. The term with a varied central leg of \(H^{\otimes3}\) supplies (4). The other two varied star legs collapse by the critical scalar star identity. Their contribution combines with the explicit variation of \(B_0\), leaving (3).

The direct opening of the original graph is instead
\[
J_{Q,u}=4U_{G,u}-2G\odot(D_uS_{{\rm x},u}D_u).
\tag{5}
\]
The difference between (5) and (3) is a useful target for the inner completion and defect-sector forest. It has not been assigned a renormalized quadratic metric response here. In particular, products involving the logarithmic kernel \(S\) still require their common endpoint subtraction before a finite contact comparison is made.

## Simple inner kernel

The unmarked kernel in (4) has an exact flat Fourier representation. Since \(G(r)^2=1/(16\pi^2r^2)\),
\[
P_{2,u}(p)=-16\pi^2\Delta_pD_u(p).
\]
For \(D_u(p)=16Mp/(M+p)\), \(M=u/8\), this gives
\[
\boxed{
P_{2,u}(p)
=-\frac{512\pi^2M^3}{p(M+p)^3}
=2\alpha H(p)\left(\frac M{M+p}\right)^3,
\qquad \alpha=-4096\pi^2.}
\tag{6}
\]
The contact \(2u\delta(x-y)\) is annihilated by the coordinate factor \(r^2\) in this unmarked identity. Equation (6) reduces (4) to a five-\(H\) graph with one cubic momentum filter.

This is a flat-kernel identity, not an off-flat definition of \(P_{2,u}\). Its physical metric variation still comes from \(D_u/G^2\), including (2) and the denominator variation. Differentiating only the right-hand flat multiplier in (6) while freezing its source completion would repeat the error already excluded by the marked ledger.

## What remains

The factor-of-two scalar-gradient discrepancy was already resolved by the endpoint \(+2\) and outer \(-1\) contacts in [the common subtraction](stress-tetrahedron-common-subtraction.md). That unchanged result is not reproved here. It does not imply that the fully marked inner terms in (1) vanish.

In particular, a proposed shortcut based only on their explicit factor \(c\) is insufficient. The physical first vertex contains a nonanalytic \(Q^3\) soft term. When it is inserted into a hard region of size \(M^{-1}\), the inverse power of \(M\) can be compensated by the hard integration. The exact mixed logarithm in [the opposite reference](stress-opposite-reference.md) demonstrates this mechanism. A statement that the remaining hard region is entirely local would omit this overlap.

The next concrete calculation is to retain independent auxiliary Mellin parameters in (1), or evaluate the corresponding finite-\(u\) marked kernel, and combine its residues with the logarithmic part of (5). The local scalar-wavefunction and constant auxiliary-normalization cographs already cancel under their completed metric marks; the momentum-dependent \(H\log p^2\) part remains. Equation (6) makes one inner box simpler, but does not fix its full marked finite constant.

The current outer-opposite sector remains
\[
\frac{256}{15\pi^4}\log(M/Q)
-0.01604\ldots+\mathscr K I_{EE},
\qquad
0\leq\mathscr K I_{EE}\leq0.4780528264\ldots,
\]
with its source placement and normalization specified in the outer-matching note. No cancellation of its logarithm by (1) has been established in this continuation, and no total \(c_2\) bound follows from this checkpoint.

No numerical process or nested research job was left running at the batch cutoff.
