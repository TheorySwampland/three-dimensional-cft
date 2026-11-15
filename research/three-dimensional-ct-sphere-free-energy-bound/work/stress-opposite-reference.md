# Reference and mixed term in the opposite tetrahedron vertex

Status, 2026-11-15: the midpoint reference has a positive convergent projective representation after its overall local power subtraction. The mixed reference–remainder term has a nonzero nonlocal logarithmic residue, evaluated exactly below. Consequently it is not a finite Gram pairing to which the remainder bound can be applied without an additional common subtraction. The finite mixed coefficient and its finite-coupling matching remain open.

## Split and local residue

Write \(H(r)=C_H/r^2\), \(C_H=1/(32\pi^2)\), and take \(q=Qe_3\). For \(r=x-y\), \(X=(x+y)/2\), and \(n=r/|r|\), the physical first vertex is
\[
H'_q(x,y)=-2H(r)n_1n_2e^{iqX}V(Q|r|,n_3),
\]
\[
V(R,c)=\int_0^1dt\,[1+R\sqrt{t(1-t)}]\,
e^{-R\sqrt{t(1-t)}}\cos[(t-\tfrac12)Rc].
\]
Define the midpoint extension of the constant-metric vertex and its remainder by
\[
L_q(x,y)=-2H(r)n_1n_2e^{iqX},\qquad E_q=H'_q-L_q.
\tag{1}
\]
Then
\[
I_{\rm opp}=I_{LL}+2I_{LE}+I_{EE},
\]
where, for example,
\[
I_{LE}=\int_{1234}L_q(1,2)E_{-q}(3,4)
H_{13}H_{14}H_{23}H_{24}.
\tag{2}
\]
The translation volume is stripped. The finite bound on \(I_{EE}\) is established in [the opposite-remainder note](stress-tetrahedron-opposite.md).

The exact short-distance expansion is
\[
V(R,c)=1-\left(\frac1{12}+\frac{c^2}{24}\right)R^2
+\frac{\pi}{128}R^3+O(R^4).
\tag{3}
\]
Thus the first nonanalytic term in the remainder is
\[
E_{q,\mathrm{soft}}(x,y)
=-\frac{\pi C_H Q^3}{64}
\frac{r_1r_2}{|r|}e^{iqX}.
\tag{4}
\]

Every three-vertex cluster of the tetrahedron contains precisely one of the opposite marked edges. A cluster containing a remainder edge is power-improved by (3). A cluster containing only the reference edge has a zero leading logarithmic residue: its common rotational integral contains the traceless angular factor \(n_1n_2\). This cancellation is at the level of the tensor integral; taking absolute values before the angular subtraction loses it. A covariant extension subtracting this zero-average local term leaves no triangle logarithmic pole in \(I_{LL}\) or \(I_{LE}\).

The all-vertex collapse is different. The \(R^2\) term in (3) gives a local \(Q^2\) power divergence. The \(R^3\) term gives a nonlocal \(Q^3\) logarithm, whose coefficient is computed next. Terms linear in the midpoint phase are odd under simultaneous coordinate inversion and do not change that coefficient.

## Positive Schwinger period

Use pair coordinates
\[
r=x_1-x_2,\quad s=x_3-x_4,\quad
R=\frac{x_1+x_2-x_3-x_4}{2}.
\]
The Jacobian after stripping translation is one. Assign Schwinger parameters \(a,b,c,d,e,f\) to edges \(12,34,13,14,23,24\), respectively. The quadratic form is
\[
\mathsf A=
\begin{pmatrix}
S&U/2&V/2\\
U/2&a+S/4&W/4\\
V/2&W/4&b+S/4
\end{pmatrix},
\]
\[
S=c+d+e+f,\quad
U=c+d-e-f,\quad V=-c+d-e+f,\quad W=-c+d+e-f.
\tag{5}
\]
Put
\[
\Delta=\det\mathsf A,\qquad \delta=cf-de.
\]
Then \((\mathsf A^{-1})_{rs}=\delta/\Delta\).

The reference edge in (4)'s contraction has denominator \(r_{12}^4\), while the soft edge has denominator \(|r_{34}|\); both have numerator \(r_i r_j\). Gaussian transverse contractions give
\[
\int d^9x\,r_1r_2s_1s_2e^{-x\mathsf A x}
=\frac{\pi^{9/2}}4\Delta^{-3/2}
[(\mathsf A^{-1})_{rs}]^2.
\]
The soft-edge Schwinger normalization is \(1/\Gamma(1/2)\). Separating the common Schwinger scale leaves the dimensionless period
\[
\mathcal P=
\int_{\sum a_i=1}da\,db\,dc\,dd\,de\,df\,
a b^{-1/2}\frac{\delta^2}{\Delta^{7/2}}.
\tag{6}
\]
Its integrand is positive. The integral is finite, and its exact value follows from the explicit reduction below rather than a numerical extrapolation.

The coefficient multiplying \(\int d\lambda/\lambda\) is \(C_H^6\pi^5Q^3\mathcal P/128\). Since Schwinger scale \(\lambda\) is the inverse square of coordinate scale \(\rho\), the coefficient of \(\log(1/\rho)\) is twice this.

## Evaluation of the period

Use projective invariance to set \(c+d+e+f=1\), with \(a,b\in(0,\infty)\). Define
\[
A=(c+e)(d+f),\qquad B=(c+d)(e+f),\qquad
C=cde+cdf+cef+def.
\]
Then
\[
\Delta=ab+Aa+Bb+C,\qquad AB-C=\delta^2.
\tag{7}
\]
The first two integrations are elementary beta integrals:
\[
\int_0^\infty da\,a\,\Delta^{-7/2}
=\frac4{15}(Bb+C)^{-3/2}(b+A)^{-2},
\]
\[
\int_0^\infty db\,b^{-1/2}(Bb+C)^{-3/2}(b+A)^{-2}
=\frac{16}{15A^2\sqrt B\,C}
{}_2F_1\left(2,\frac12;\frac72;\frac{\delta^2}{AB}\right).
\tag{8}
\]
Therefore
\[
\mathcal P=\frac{64}{225}
\int_{\substack{c,d,e,f>0\\c+d+e+f=1}}
\frac{\delta^2}{A^2\sqrt B\,C}
{}_2F_1\left(2,\frac12;\frac72;\frac{\delta^2}{AB}\right)
\,dc\,dd\,de.
\tag{9}
\]

To complete the cross-edge integral, regard \(c,d,e,f\) as a positive \(2\times2\) table. Set
\[
x=c+d,\qquad y=c+e,\qquad
\eta=\frac{c-xy}{\sqrt{x(1-x)y(1-y)}}.
\]
Here \(A=y(1-y)\), \(B=x(1-x)\), \(C=AB(1-\eta^2)\), and \(\delta=\eta\sqrt{AB}\). The Jacobian is \(\sqrt{AB}\). For \(\eta\geq0\), positivity of the table gives
\[
\frac{\eta^2y}{1-y+\eta^2y}\leq x
\leq \frac{y}{\eta^2(1-y)+y}.
\]
The interval width is
\[
\frac{y(1-y)(1-\eta^4)}
{\eta^2+(1-\eta^2)^2y(1-y)}.
\]
Negative \(\eta\) gives the same integral by \(y\mapsto1-y\). The remaining \(y\) integral is
\[
\int_0^1\frac{dy}
{\sqrt{y(1-y)}[\eta^2+(1-\eta^2)^2y(1-y)]}
=\frac{2\pi}{\eta(1+\eta^2)}.
\]
Consequently
\[
\mathcal P=\frac{256\pi}{225}\int_0^1d\eta\,\eta\,
{}_2F_1\left(2,\frac12;\frac72;\eta^2\right).
\]
After \(z=\eta^2\), integration cancels the upper parameter \(2\) against the new denominator:
\[
\int_0^1dz\,{}_2F_1(2,1/2;7/2;z)
={}_2F_1(1,1/2;7/2;1)=\frac54.
\]
Thus
\[
\boxed{\mathcal P=\frac{32\pi}{45}.}
\tag{10}
\]

## Nonlocal logarithm and prescription

Equations (4), (6), and (10) give the exact nonlocal ultraviolet logarithm
\[
\boxed{
I_{LE}\supset
\frac{Q^3}{90\,2^{30}\pi^6}\log\frac1{\rho_{\rm UV}}.}
\tag{11}
\]
The dimensionless logarithm requires a reference scale in its finite part; (11) states its ultraviolet coefficient. Both mixed terms contribute, so the logarithm in the full \(I_{\rm opp}\) is twice (11).

For one explicit analytic convention, multiply all six edge kernels in (2) by \((\mu r_{ij})^{2\epsilon}\), keeping the vertex ratio in (1) fixed. The all-vertex collapse then has radial power \(\rho^{-1+12\epsilon}\). After the local \(Q^2\) subtraction and the zero-average triangle subtractions,
\[
\boxed{
I_{LE,\epsilon}=
\frac{Q^3}{1080\,2^{30}\pi^6}\frac1\epsilon
+O(\epsilon^0).}
\tag{12}
\]
A regulator acting on a different number of edges has a different pole denominator; the coordinate logarithm (11) is the invariant comparison.

In the strict coefficient multiplying \(I_{\rm opp}\) in [the tetrahedron reduction](stress-tetrahedron-response.md), namely \(3\,2^{38}\pi^2\), the coefficient of this logarithm is \(128/(15\pi^4)\) per mixed term. This is not a physical \(c_2\) contribution: its cancellation and finite remainder belong to the full common-regulator expression.

In particular, the finite remainder \(I_{EE}\) and the power-subtracted reference \(I_{LL}\) do not make \(I_{LE}\) a finite Gram entry. Applying Cauchy–Schwarz to their finite coefficients while omitting (11) would discard a nonlocal subtraction. The residual bound therefore cannot by itself bound the full opposite-edge graph.

## Reference integral

The reference-only term has a useful positive projective representation. In the same pair coordinates, its source is \(e^{iqR}\). Its Gaussian integration and the common Schwinger-scale continuation give
\[
\boxed{
I_{LL}^{\rm nonlocal}
=\frac{Q^3}{6\,2^{30}\pi^7}
\int_{\sum a_i=1} da_i\,
a b\,[(\mathsf A^{-1})_{rs}]^2
[(\mathsf A^{-1})_{RR}]^{3/2}\Delta^{-3/2}.}
\tag{13}
\]
The scale factor is \(\Gamma(-3/2)>0\). The triangle logarithms vanish by the TT argument above; their vanishing is also visible as extra powers of the covariance \((\mathsf A^{-1})_{rs}\) at the corresponding projective faces. The overall local power terms are excluded from (13).

Formula (13) gives a direct finite projective calculation of the reference coefficient. Its positivity does not remove the mixed pole (11). No numerical value of (13), no finite value of (12), and no bound on the complete tetrahedron are asserted here.

## Explicit finite cross integral in a dimensionless parameter scheme

The physical first vertex has a useful Schwinger representation derived directly from the product of the scalar Green function and its resolvent variation. Besides its edge parameter \(b\), it introduces \(t\in[0,1]\) and \(x\sim\mathrm{Beta}(3/2,1/2)\), with
\[
\exp\!\left[-\frac{Q^2t(1-t)}{4bx}\right].
\]
Its source position on edge \(34\) is displaced from the midpoint by \((t-\tfrac12)(x_3-x_4)\). In the pair coordinates of (5), define
\[
j_t=(1,0,\tfrac12-t),\qquad
R_t=j_t^{\mathsf T}\mathsf A^{-1}j_t,\qquad
B_t=\frac{t(1-t)}b.
\]
Put \(R_{\rm ref}=(\mathsf A^{-1})_{RR}=R_{t=1/2}\). The common-scale integration in \(I_{L,H'}\) therefore replaces the factor \(R_{\rm ref}^{3/2}\) in (13) by
\[
\mathbb E_{t,x}\,[R_t+B_t/x]^{3/2}.
\tag{14}
\]

Keeping the beta normalization \(2/\pi\) fixed, regulate the endpoint by \(x^\eta\). The \(x\) integral is
\[
\frac2\pi B^{3/2}\int_0^1dx\,
x^{\eta-1}(1-x)^{-1/2}(1+Rx/B)^{3/2}.
\]
Its pole and finite part are elementary:
\[
\frac2\pi B^{3/2}\left[\frac1\eta+2\log2+
\mathcal I(R/B)\right]+O(\eta),
\]
\[
\boxed{
\mathcal I(y)=y-\log(1+y)
+(3\sqrt y+y^{3/2})\arctan\sqrt y.}
\tag{15}
\]
For a direct derivation, differentiate the subtracted integral with respect to \(y\):
\[
\mathcal I'(y)=\frac32+
\frac{3(1+y)}{2\sqrt y}\arctan\sqrt y,\qquad \mathcal I(0)=0.
\]

Thus one fully specified dimensionless-parameter finite part of \(I_{LE}\) is the six-dimensional projective integral
\[
\boxed{
\begin{aligned}
\operatorname{FP}_{\eta=0}I_{LE,\eta}
={}&\frac{Q^3}{6\,2^{30}\pi^7}
\int_{\sum a_i=1}da_i\,
ab\,[(\mathsf A^{-1})_{rs}]^2\Delta^{-3/2}\\
&\times\left\{
\int_0^1dt\,
\frac2\pi B_t^{3/2}
\left[2\log2+\mathcal I(R_t/B_t)\right]
-R_{\rm ref}^{3/2}\right\}.
\end{aligned}}
\tag{16}
\]
This removes the logarithmic endpoint explicitly, rather than assigning it a finite norm. A numerical evaluation still needs to resolve the projective boundary regions.

The residue of (14) provides an independent normalization check on (11). Using
\[
\int_0^1[t(1-t)]^{3/2}dt=\frac{3\pi}{128},
\qquad \mathcal P=\frac{32\pi}{45},
\]
one obtains
\[
\operatorname{Res}_{\eta=0}I_{LE,\eta}
=\frac{Q^3}{180\,2^{30}\pi^6}.
\tag{17}
\]
The small endpoint has \(x\sim Q^2\rho^2\), so twice (17) is the coordinate logarithm (11). The uniform six-edge regulator in (12) has the corresponding pole relation \(\eta=6\epsilon\). This relates the residues only: its finite part also differentiates its edge weights and scale prefactor, and cannot be obtained by merely replacing the parameter in (16).

Equation (16) is a computable finite part in its explicitly defined scheme. It has not yet been matched to the finite-coupling tetrahedron, and it must not be combined with differently continued subgraphs without that matching.

## Conversion to the finite coupling endpoint forest

The endpoint convention supplied by [the finite-coupling residue calculation](stress-tetrahedron-residue.md) is
\[
S_{\rm endpoint}(p)=\frac{2-\log(p^2/M^2)}{32\pi^2},
\qquad M=u/8.
\tag{18}
\]
The outer \(D/G\) kernel has a different finite contact. In position space,
\[
\frac{D_u(r)}{\alpha G(r)}=G(r)^3W_1(Mr),
\qquad \alpha=-4096\pi^2,
\]
with \(W_1\) from [the finite-coupling matching kernel](stress-spectral-matching.md). Its radial Mellin moment is
\[
\int_0^\infty dz\,z^{2\epsilon-1}W_1(z)
=-\frac{\pi\Gamma(3+2\epsilon)}{4\sin(\pi\epsilon)}
=-\frac1{2\epsilon}-\psi(3)+O(\epsilon).
\]
The corresponding critical sinc transform is
\[
\int_0^\infty dz\,z^{2\epsilon-1}\frac{\sin z}{z}
=-\Gamma(2\epsilon-1)\cos(\pi\epsilon)
=\frac1{2\epsilon}+1-\gamma_{\rm E}+O(\epsilon).
\]
Combining them at \(p/M\to0\) gives \(\log(M/p)-1/2\), hence
\[
\boxed{
\left[\frac{D_u}{\alpha G}\right]_{\rm ren}(p)
=\frac{-1-\log(p^2/M^2)}{32\pi^2}+o(1).}
\tag{19}
\]
The difference between (18) and (19) is a contact kernel. It must be retained when the reference and mixed graph are combined with the scalar trace and other tetrahedron terms.

The dimensionless endpoint subtraction in (16), the uniform distance regulator in (12), and the finite-coupling profiles (18)–(19) are therefore not interchangeable finite prescriptions. The exact cross residue fixes their logarithmic comparison, but the remaining finite conversion must include these endpoint and outer-profile contacts in the full forest. That conversion, rather than another positivity assumption, is the unfinished step for the reference-plus-cross contribution.
