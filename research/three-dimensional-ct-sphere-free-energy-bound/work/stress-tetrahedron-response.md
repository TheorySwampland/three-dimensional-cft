# First vertex reduction of the tetrahedron response

Status, 2026-11-15: the strict critical-kernel expression for \(B_0''+C_0''\) reduces to scalar self-energy traces and first metric vertices. Its explicit second auxiliary metric vertex cancels. The later [common finite-coupling subtraction](stress-tetrahedron-common-subtraction.md) resolves the apparent factor of two in the scalar functional gradient: the outer \(D_u/G\) profile and the inner-star endpoint must be matched together, giving \(48K/\pi^2\). The strict derivation below is retained. Its full quadratic metric completion and the opposite-edge reference/cross finite parts remain necessary before assigning a physical tetrahedron coefficient or sign bound.

## Convention

Use the completion in [the self-energy note](stress-selfenergy.md),
\[
Q_{\rm x}=A_{\rm def}+B_0+C_0,
\]
\[
B_0=128\int_{xyz}\frac{D_{xy}}{G_{xy}}G_{xz}^3G_{yz}^3,
\qquad
C_0=512\int_{xyz}\frac{D_{xy}}{G_{xy}^2}H_{xz}H_{yz}R_{xyz}.
\]
At the separated flat critical point,
\[
H=G^2/2,\quad D=H^{-1},\quad
D=\alpha G^4,\quad D'=4\alpha G^3G',
\qquad \alpha=-4096\pi^2.
\tag{1}
\]
Products in \(D=\alpha G^4\) are pointwise. The inverse relation \(D=H^{-1}\) is an operator relation. Primes denote the TT metric variations at momenta \(q,-q\); a dot is the scalar spectral-family derivative. The calculations below retain both types of products.

Define
\[
S=G^3,\qquad U=S*S,\qquad F=\frac UG,
\]
with convolution in \(U\). Fix the finite flat contact convention by
\[
S(p)=-\frac1{32\pi^2}\log\frac{p^2}{\mu^2}.
\tag{2}
\]
This specifies the logarithmically singular \(r^{-3}\) distribution, not a separate change to the sphere normalization.

## Logarithmic convolution

Away from the origin, the Fourier convention of the stress notes gives
\[
\mathcal F^{-1}\log(p^2/\mu^2)
=-\frac1{2\pi r^3},
\]
\[
\mathcal F^{-1}\log^2(p^2/\mu^2)
=\frac2{\pi r^3}[\log(\mu r)+\gamma_{\rm E}-1].
\]
These follow by twice differentiating the Riesz transform of \((p^2/\mu^2)^z\). Hence (2) implies
\[
U(r)=\frac{\log(\mu r)+\gamma_{\rm E}-1}{512\pi^5r^3},
\]
\[
\boxed{
F=\frac1{4\pi^2}H[\log(\mu r)+\gamma_{\rm E}-1]
=-\frac{\dot H+4H}{16\pi^2}.}
\tag{3}
\]
The separated spectral derivatives are
\[
\dot H=-4H[\log(\mu r)+\gamma_{\rm E}],
\qquad
\dot D=D[4\log(\mu r)+4\gamma_{\rm E}-6].
\]
Another useful form of (3) is
\[
\boxed{UG=\frac{\dot D+2D}{32\alpha\pi^2}.}
\tag{4}
\]

The convolution in (3) is the product of the two consistently subtracted Fourier logarithms. Multiplying two unrenormalized Riesz poles and then keeping only their final finite part does not perform this subgraph subtraction and gives a different logarithmic coefficient. Multiplication of \(F\) by \(128\) gives the logarithmic term \(32H\log(\mu r)/\pi^2\), matching the flat tetrahedron self-energy logarithm in the earlier note.

## Graph reduction

Introduce the two scalar graph functionals
\[
\mathcal T_3=\operatorname{Tr}S^3,\qquad
\mathcal U_6=\int_{1234}\prod_{1\leq i<j\leq4}H_{ij}.
\]
Let \(E=D-\alpha G^4\). Then \(E_0=E'_0=0\) at separated flat points in the TT channel. Through the quadratic variation,
\[
B_0''=128\alpha\mathcal T_3''
+128\operatorname{Tr}(E''F),
\]
\[
C_0''=128\alpha(\mathcal T_3''-4096\mathcal U_6'').
\tag{5}
\]
The second equation follows by inserting \(R=G_{12}G_{23}G_{31}-512H^{\otimes3}\delta_3\). The omitted \(E\,R\) term begins beyond quadratic order only in this strict separated-kernel calculation; possible regulator residues are discussed below.

Write
\[
P_S=\operatorname{Tr}(SS'S'),\qquad
I_{\rm opp}=\int_{1234}H'_{12}H'_{34}H_{13}H_{14}H_{23}H_{24}.
\tag{6}
\]
The six edges of the \(H\)-tetrahedron have twelve adjacent and three opposite unordered pairs. Therefore its two-first-vertex terms are \(24I_{\rm adj}+6I_{\rm opp}\). The unvaried vertex in an adjacent pair can be integrated by star–triangle:
\[
I_{\rm adj}=
\frac1{1024}\int_{xyz}
G_{xy}^2G'_{xy}G_{xz}^2G'_{xz}G_{yz}^3
=\frac{P_S}{9216}.
\tag{7}
\]
The single second-vertex term uses
\[
\int_{zw}H_{xz}H_{xw}H_{yz}H_{yw}H_{zw}
=\frac{G_{xy}U_{xy}}{2048}.
\tag{8}
\]
Using \(S''=3GH''+3G(G')^2\), equations (5)–(8) give
\[
\begin{aligned}
(B_0+C_0)''
={}&128\operatorname{Tr}(D''F)
+256\alpha\int UG\,H''
+1280\alpha\int UG\,(G')^2\\
&+\frac{512}{3}\alpha P_S
-3145728\alpha I_{\rm opp}.
\end{aligned}
\tag{9}
\]

## Cancellation of the second auxiliary vertex

The inverse-kernel identities give
\[
D''=2DH'DH'D-DH''D,\qquad
\dot D=-D\dot H D.
\]
Define
\[
\begin{aligned}
A_{\rm sc}&=\operatorname{Tr}(KG''),&
T&=\operatorname{Tr}[D(G'\odot G')],\\
N&=\operatorname{Tr}(DH'DH'),&
T_d&=\operatorname{Tr}[\dot D(G'\odot G')],\\
M&=\operatorname{Tr}(\dot D H'DH').&&
\end{aligned}
\tag{10}
\]
Then
\[
\operatorname{Tr}(D''H)=2N-\operatorname{Tr}(DH''),
\qquad
\operatorname{Tr}(D''\dot H)=\operatorname{Tr}(\dot D H'')-2M.
\tag{11}
\]
Insert (3)–(4) into (9). The two \(\operatorname{Tr}(\dot D H'')\) terms cancel exactly. Since \(\operatorname{Tr}(DH'')=A_{\rm sc}+T\), the result is
\[
\boxed{
\begin{aligned}
(B_0+C_0)''
={}&\frac{48A_{\rm sc}+128T-64N+40T_d+16M}{\pi^2}\\
&+\frac{512}{3}\alpha P_S
-3145728\alpha I_{\rm opp}.
\end{aligned}}
\tag{12}
\]
Thus no unevaluated second auxiliary metric vertex remains in this strict expression. The only second scalar vertex is in the already reduced self-energy trace \(A_{\rm sc}\). The other quantities use first vertices or explicit logarithmic weights.

For example, \(h'_s|_0=0\) gives \(\dot D(p)/D(p)=-2\log(p^2/\mu^2)\), so \(M\) is a logarithmically weighted version of the known quadratic first-vertex integral. Also \(\dot D=2\partial_\epsilon D_{0,\epsilon}|_0\) for the momentum regulator of the preceding trace-residue note; \(T_d\) is therefore accessible from the fixed-order Bessel master with an independent Mellin exponent. These identifications require the counterterms of the same prescription.

The scalar trace and two single-loop quantities may also be organized using \(2\mathcal F_1''=A_{\rm sc}+T-N\). The first line of (12) becomes
\[
\frac{96\mathcal F_1''+80T-16N+40T_d+16M}{\pi^2}.
\]
Neither \(P_S\) nor \(I_{\rm opp}\) is assigned a sign here. In particular, the Fourier logarithm in \(S\) is not a positive multiplier, and the individual first-vertex graphs still require their common subtractions.

## Factor of two matching condition

A direct functional differentiation of the original tetrahedron gives
\[
\frac{\delta Q_{\rm x}}{\delta G}
=4U_G-2G\odot(DS_{\rm x}D).
\tag{13}
\]
The naive flat star–triangle replacements are
\[
S_{\rm x}=\frac{128U}{G}=128F,\qquad
U_G=\frac DG S_{\rm x}.
\]
They turn (13) into
\[
J_{\rm direct}
=512\alpha G^2U-256G\odot(DFD).
\tag{14}
\]
By contrast, differentiating the strict \(B_0+C_0\) completion before making the logarithmic replacements gives
\[
J_{\rm completion}
=256\alpha G^2U-128G\odot(DFD)
=\frac12J_{\rm direct}.
\tag{15}
\]
With (3), the direct expression reduces to \(96K/\pi^2\), while the completion reduces to \(48K/\pi^2\), precisely the scalar second-vertex coefficient in (12).

The finite-regulator completion identity is algebraically exact, so (14)–(15) cannot both be its fully matched continuum gradient. This isolates a specific matching issue: a finite residue from the nominally vanishing \(A_{\rm def}\) linear term, from the star–triangle replacement of a divergent subgraph, or from their common counterterm completion must reconcile the factor of two. The separated identities \(R_0=0\) and \(E_0=E'_0=0\) do not settle that question because regulator-suppressed kernels can multiply logarithmic subgraph poles.

The subsequent [common finite-coupling calculation](stress-tetrahedron-common-subtraction.md) identifies the missing finite term in the naive replacement \(U_G=(D/G)S_{\rm x}\): it is \(-12K/\pi^2\). Including it changes (14)'s coefficient from \(96\) to \(48\), agreeing with (15). This resolves the scalar-gradient discrepancy without adding an integrated theta functional to the defect sector. The [endpoint-forest record](stress-tetrahedron-residue.md) distinguishes the valid contact-opening analysis from that unsupported functional lift.

Equation (12) remains a first-vertex reduction requiring quadratic metric matching. It does not justify declaring the entire \(A_{\rm def}\) contribution nonpositive merely because its finite \(R'DR'\) part has that sign. In particular, [the mixed opposite-edge reference term](stress-opposite-reference.md) has an explicit nonlocal ultraviolet logarithm from a soft region inside an already expanded metric vertex; a primitive unmarked-graph locality argument does not remove it. The two logarithmic traces below now have explicit [finite-coupling matching shifts](stress-tetrahedron-trace-matching.md), while the remaining sewings still require a common subtraction.

## Fixed vertex logarithmic norm

Set \(Q=\mu=1\). Keep the critical first metric vertex fixed and replace each of the two auxiliary lines by \(D_\epsilon(p)=D(p)(p^2/\mu^2)^{-\epsilon}\). Prolate coordinates give the one-dimensional meromorphic family
\[
N_\epsilon=
\frac{(4\mu^2)^{2\epsilon}}{240\pi^2}
\int_1^\infty du\, f(u)u^{-4\epsilon}
{}_2F_1\!\left(2\epsilon,\frac12;\frac72;u^{-2}\right),
\]
\[
f(u)=u^2-4+\frac4{u+1}+\frac4{(u+1)^2}.
\tag{16}
\]
Since \(\dot D/D=-2\log(p^2/\mu^2)\), symmetry of the two auxiliary lines implies \(M=\operatorname{FP}_{\epsilon=0}\partial_\epsilon N_\epsilon\) in this specified fixed-vertex prescription.

Subtract the three large-\(u\) terms before differentiating:
\[
\begin{aligned}
R(\epsilon)=\int_1^\infty du\,\bigg[
&f(u)u^{-4\epsilon}{}_2F_1(2\epsilon,1/2;7/2;u^{-2})\\
&-u^{2-4\epsilon}-(-4+2\epsilon/7)u^{-4\epsilon}
-4u^{-1-4\epsilon}\bigg].
\end{aligned}
\]
Then
\[
N_\epsilon=
\frac{(4\mu^2)^{2\epsilon}}{240\pi^2}
\left[R(\epsilon)+\frac1{4\epsilon-3}
+\frac{-4+2\epsilon/7}{4\epsilon-1}+\frac1\epsilon\right].
\tag{17}
\]
The convergent coefficients are
\[
R(0)=2-4\log2,
\qquad
R'(0)=\frac{8\pi^2}{3}+8\log^22
-\frac{68}{3}\log2-\frac{6836}{525}.
\tag{18}
\]
An elementary derivation of the second identity uses \(x=1/u\):
\[
\begin{aligned}
F_1(x)
:={}&\left.\partial_\epsilon{}_2F_1(2\epsilon,1/2;7/2;x^2)\right|_0\\
={}&-2\log(1-x^2)
-\frac{3-10x^2+15x^4}{4x^5}\log\frac{1+x}{1-x}
+\frac3{2x^4}-\frac9{2x^2}+\frac{92}{15}.
\end{aligned}
\]
Writing \(f_x=(1-x)^2(1+2x)^2/[x^2(1+x)^2]\), the derivative separates into
\[
R'(0)=
\int_0^1\frac{f_xF_1(x)-2/7}{x^2}\,dx
-16\int_0^1\frac{x\log x}{(1+x)^2}\,dx.
\]
The first integral is \(-6836/525-(20/3)\log2+8\log^22+4\pi^2/3\); the second is \(4\pi^2/3-16\log2\). Expanding the displayed rational coefficients into partial fractions establishes these values using elementary logarithmic integrals. Terms at zero must use a shared lower cutoff before summation; their singularities cancel. A direct convergent quadrature also agrees with (18) to 50 displayed digits.

The logarithms cancel when (18) is inserted into (17):
\[
\boxed{
N_\epsilon=
\frac1{240\pi^2\epsilon}+\frac{17}{720\pi^2}
+\epsilon\left[\frac1{90}+\frac{253}{27000\pi^2}\right]
+O(\epsilon^2),}
\]
\[
\boxed{
M_{\rm mom}=\frac1{90}+\frac{253}{27000\pi^2}
=0.01206052812820412800649\ldots.}
\tag{19}
\]
This is the fixed-vertex Mellin coefficient, not the derivative of the full spectral-family norm \(N_s\), whose metric vertex also changes with \(s\).

## Crossed logarithmic vertex

The crossed master at fixed Bessel order \(3/2\) has an elementary radial integral. Define
\[
a=\sqrt{t(1-t)},\quad b=\sqrt{v(1-v)},\quad
A=a+b,\quad z=A-i(t-v)c.
\]
For a position-normalized regulator \(D(r)\mapsto(\mu r)^{2\epsilon}D(r)\), the meromorphic crossed term at \(\mu=Q=1\) is
\[
\begin{aligned}
T_\epsilon^{\rm pos}
=-\frac1{4\pi^3}\int_0^1dt\,dv\int_{-1}^1dc\,(1-c^2)^2
\operatorname{Re}\big[
&\Gamma(2\epsilon-3)z^{3-2\epsilon}\\
&+A\Gamma(2\epsilon-2)z^{2-2\epsilon}\\
&+ab\Gamma(2\epsilon-1)z^{1-2\epsilon}\big].
\end{aligned}
\tag{20}
\]
To derive (20), use the elementary normalized Bessel function \((1+ar)e^{-ar}\). The two cosine products in the squared vertex give identical integrals after \(v\mapsto1-v\), leaving \(\cos[(t-v)cr]\). The three radial powers then give the displayed Gamma functions.

For each \(n=1,2,3\),
\[
\begin{aligned}
\Gamma(2\epsilon-n)z^{n-2\epsilon}
=\frac{(-1)^nz^n}{n!}\bigg[
\frac1{2\epsilon}+H_n-\gamma_{\rm E}-\log z
\\
+\epsilon\left((H_n-\gamma_{\rm E}-\log z)^2
+\zeta(2)+H_n^{(2)}\right)\bigg]+O(\epsilon^2).
\end{aligned}
\tag{21}
\]
Thus both finite coefficients are integrals of elementary polynomials and logarithms; no Bessel-order derivative or radial cutoff is needed. The pointwise residue simplifies to \((a^3+b^3)/6\), yielding the exact integrated pole \(-1/(480\pi^2\epsilon)\).

The numerical integral uses \(t=(1-\cos\theta)/2\), \(v=(1-\cos\phi)/2\), and Gauss–Legendre quadrature for \(\theta,\phi,c\). Increasing the order from \(48\) to \(96\) gives
\[
T_\epsilon^{\rm pos}
=-\frac1{480\pi^2\epsilon}
-0.00082933541960926\ldots
-0.00234884774868531\ldots\,\epsilon+O(\epsilon^2),
\tag{22}
\]
with changes below \(10^{-13}\) in the displayed finite and linear coefficients. This is a convergence observation, not an interval certificate.

The position-normalized insertion of the actual \(\dot D\) is
\[
(T_d)_{\rm pos}
=2[T_\epsilon^{\rm pos}]_{\epsilon^1}
+(4\gamma_{\rm E}-6)[T_\epsilon^{\rm pos}]_{\epsilon^0}
=-0.00163650456233966\ldots.
\tag{23}
\]
The momentum-normalized derivative has an additional finite residue. Write
\[
T_\epsilon^{\rm mom}=p(\epsilon)T_\epsilon^{\rm pos},
\quad p(0)=1,\quad
(\log p)'_0=2\gamma_{\rm E}-3,\quad
(\log p)''_0=-5-\frac{\pi^2}{3}.
\]
It follows that
\[
\boxed{
\begin{aligned}
(T_d)_{\rm mom}
:={}&2\operatorname{FP}_{\epsilon=0}
\partial_\epsilon T_\epsilon^{\rm mom}\\
={}&(T_d)_{\rm pos}
-\frac{(2\gamma_{\rm E}-3)^2-5-\pi^2/3}{480\pi^2}\\
={}&-0.000605615468660745\ldots.
\end{aligned}}
\tag{24}
\]
The explicit normalization-residue shift is \(+0.00103088909367892\ldots\). Keeping it is essential: an insertion evaluated after continuation and a derivative of the continued family differ when the unvaried graph has a pole.

The [companion calculation](stress-tetrahedron-first-vertex.py) reproduces (19) and the crossed coefficients:

    uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-tetrahedron-first-vertex.py --orders 32,64,96

Equations (19) and (24) use the same momentum normalization for their auxiliary lines, but they remain individual meromorphic subgraphs. A common finite-coupling calculation must still match their subdivergence counterterms before they are combined with \(P_S\), \(I_{\rm opp}\), and the factor-of-two residue condition (14)–(15). Those two first-vertex sewings and the completion residue are the remaining tetrahedron tasks identified by this reduction.
