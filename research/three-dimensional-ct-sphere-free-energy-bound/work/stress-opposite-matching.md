# Matching the outer marked opposite edge sector

Status, 2026-11-15: the opposite-edge first-pair terms of the distinguished outer \(D_u/G^2\) factor are matched to the finite-coupling prescription, including its different hard-marked and soft-marked profiles. The exact finite offset is
\[
C_{\rm out}=2\log2-\frac{3\pi^2}{8}.
\]
The reference and mixed finite integrals have also been evaluated numerically in a specified endpoint scheme. Their matched known finite partial sum is approximately \(-0.01604\) in the strict tetrahedron coefficient normalization, in addition to an explicit logarithm and the bounded positive remainder. This is **one actual outer-opposite first-pair sector**, not the full \(C_0''\), full tetrahedron, or \(c_2\). The inner \(W_u\) completion and the other marked placements remain separate.

## Actual finite coupling factor

Let \(H_0=G^2/2\), \(c=1/(2u)\), \(D_u=(H_0+cI)^{-1}\), and
\[
W_u=H_0D_u=I-cD_u,\qquad M=u/8.
\]
The outer factor in the tetrahedron completion is
\[
P_u(x,y)=\frac{D_u(x,y)}{G(x,y)^2}.
\]
At separated points,
\[
P_u=2\alpha H_0W_1(Mr),\qquad \alpha=-4096\pi^2,
\]
where
\[
W_1(z)=\int_0^\infty\frac{v e^{-v}}{(1+v^2/z^2)^2}\,dv.
\tag{1}
\]
This is the outer profile whose Fourier finite contact is \(-1\), not the endpoint vertex profile with contact \(+2\). Their distinction was established in [the common subtraction](stress-tetrahedron-common-subtraction.md).

The finite-coupling first metric variation is an operator identity:
\[
D_u'=W_uD_0'W_u.
\tag{2}
\]
It cannot be replaced by pointwise multiplication of \(D_0'\) by \(W_1\).

For clarity about the omitted sector, write
\[
F_{13}(z)=G_{1z}G_{3z},\quad
B_{13}(z)=\frac{512}{G_{13}}H_{1z}H_{3z},\quad
F_{13}=R_{13}/G_{13}+H_0B_{13}.
\]
Completing the quadratic form with \(D_u\) gives
\[
\begin{aligned}
Q_{{\rm x},u}={}&A_u+B_{0,u}+C_{0,u}\\
&-1024c\int_{13zw}\frac{D_{u,13}}{G_{13}^2}
R_{13z}D_{u,zw}H_{1w}H_{3w}\\
&-c\int_{13}D_{u,13}\langle B_{13},W_uB_{13}\rangle .
\end{aligned}
\tag{3}
\]
Here \(B_{0,u},C_{0,u}\) retain their displayed outer \(D_u\). Equation (3) follows from \(D_uH_0=W_u\) and \(H_0D_uH_0=H_0-cW_u\). The last two terms are not included in the outer first-pair calculation below. In particular, the separate second-\(D_u\)-vertex correction in the parent calculation must not be added again to an expression that already differentiates (3).

## Hard and soft marked profiles

Use \(q=Qe_3\). In the common hard region \(r\sim M^{-1}\), a reference metric vertex is a constant shear to the needed order. Since \(\delta r/r=n_1n_2\) and \(H'_{\rm loc}/H=-2n_1n_2\), differentiating (1) gives the actual hard-marked outer profile
\[
\boxed{W_h(z)=W_1(z)-\frac z2W_1'(z).}
\tag{4}
\]

The physical first vertex also has the nonanalytic soft term
\[
G'_{\rm soft}(r;q)=-\frac{Q^3r_1r_2}{512}.
\]
The corresponding \(D_0'\) term is proportional to \(r^{-1}n_1n_2\). In the hard momentum region, (2) multiplies its spin-two Fourier transform by
\[
\left[\frac{M}{M+|p|}\right]^2.
\]
Let \(W_2(z)\) be the resulting coordinate-space profile relative to \(r^{-1}n_1n_2\). The spin-two Riesz transform gives its Mellin function
\[
\boxed{
\int_0^\infty dz\,z^{t-1}W_2(z)
=
\frac{2^t\Gamma(\frac32+t/2)}
{\Gamma(\frac32)\Gamma(2-t/2)}
\Gamma(-t)\Gamma(2+t).}
\tag{5}
\]
The factor preceding the two Gamma functions is the ratio of the harmonic Riesz transforms of \(r^{-1}\) and \(r^{-1-t}\); the last two Gamma functions are the Mellin transform of \((1+p)^{-2}\).

The denominator \(G^2\) in \(P_u\) must also be differentiated. Its soft variation gives
\[
\boxed{W_s(z)=2W_2(z)-W_1(z).}
\tag{6}
\]
Thus \(W_h\) and \(W_s\) are derived from the actual marked outer kernel. They are not optional regulator choices.

Write each continued Mellin transform as
\[
\int_0^\infty dz\,z^{t-1}W_e(z)
=-\frac1t+m_e+O(t).
\]
The exact finite constants are
\[
\boxed{
m_1=\gamma_E-\frac32,\qquad
m_h=\gamma_E-2,\qquad
m_s=\gamma_E-\frac72.}
\tag{7}
\]
For example, (5) has constant \(\gamma_E-5/2\), while integration by parts in (4) multiplies the Mellin transform of \(W_1\) by \(1+t/2\).

Corrections in (2) from expanding the hard shifted momentum \(p+q\) are suppressed by \(Q/M\). The analytic hard terms generate local even powers of \(q\); the unsuppressed nonlocal matching is precisely the \(Q^3\) soft term retained in (5)–(6). This is a marked-region statement, not an argument that every hard contribution is local.

## Endpoint finite part and normalized pole measure

The reference split is \(I_{\rm opp}=I_{LL}+2I_{LE}+I_{EE}\), as in [the opposite remainder](stress-tetrahedron-opposite.md). The mixed graph has
\[
r_x:=\operatorname{Res}_{\eta=0}I_{LE,\eta}
=\frac{Q^3}{180\,2^{30}\pi^6}
\tag{8}
\]
in the dimensionless \(x^\eta\) scheme of [the reference calculation](stress-opposite-reference.md).

In that representation, use Schwinger parameters \(a,b\) on the two marked edges and \(c,d,e,f\) on the four cross edges. Fix the projective gauge \(c+d+e+f=1\). Put
\[
B_t=\frac{t(1-t)}b.
\]
The exact soft period is \(\mathcal P=32\pi/45\). Normalizing its positive measure, including the physical \(t\sim{\rm Beta}(5/2,5/2)\), gives the logarithmic moments
\[
\begin{aligned}
\mathbb E\log B_t&=\frac{3\pi^2}{4}-\frac52,\\
\mathbb E\log a&=-2-2\log2,\\
\mathbb E\log b&=\frac{11}{3}-4\log2-\frac{3\pi^2}{4},\\
\mathbb E\log c
=\mathbb E\log d
=\mathbb E\log e
=\mathbb E\log f
&=\frac{11}{6}-2\log2-\frac{3\pi^2}{8}.
\end{aligned}
\tag{9}
\]
These are analytic evaluations, not fits to samples. Their conditional \(2\times2\)-table derivations and exact sampler are in [the projective calculation](stress-opposite-projective.md). In particular,
\[
4\mathbb E\log c+\mathbb E\log a+\mathbb E\log b
=9-14\log2-\frac{9\pi^2}{4}.
\]

## Matching one distinguished outer edge

Multiplication of edge \(e\) by \((\mu r_e)^t\) gives a joint pole at \(\eta+t/2=0\). Its Schwinger exponent in the soft period is
\[
\nu_e=
\begin{cases}
1,&\text{an unmarked cross edge},\\
2,&\text{the hard marked edge }a,\\
1/2,&\text{the soft marked edge }b.
\end{cases}
\]
Changing from the endpoint finite part to this coordinate-power continuation shifts the finite coefficient by
\[
r_x\left[
\psi(-\tfrac32)+\log\frac{4\mu^2}{Q^2}
-\mathbb E\log B_t-\mathbb E\log\alpha_e+\psi(\nu_e)
\right].
\tag{10}
\]
Here \(\alpha_e\) is the Schwinger parameter of that edge. This formula keeps both the overall scale Gamma function and the edge normalization \(1/\Gamma(\nu_e-t/2)\).

For the soft marked edge, an independent check follows directly from the regulated vertex. Its soft coefficient is proportional to
\[
b_{\rm soft}(\eta)=
\frac2\pi\,4^{-3/2-\eta}
\Gamma(-\tfrac32-\eta)\Gamma(\tfrac12-\eta)
B(\tfrac52+\eta,\tfrac52+\eta),
\]
whose logarithmic derivative at zero is
\[
2\gamma_E-2\log2-\frac32.
\]
Along the pole divisor \(\eta+t/2=0\), its effective soft-edge exponent stays \(1/2\). This gives the same soft-edge version of (10); no unmarked scalar edge normalization has been substituted for it.

Replacing the coordinate-power regulator by an actual profile \(W_e(Mr_e)\) adds
\[
2r_x[\log(M/\mu)+m_e].
\]
Combining with (7) and (10), the matched mixed term for that distinguished edge is
\[
I_{LE,e}^{\rm out}
=
\operatorname{FP}_{\eta=0}I_{LE,\eta}
+r_x\left[
2\log\frac MQ+C_e
-\mathbb E\log B_t-\mathbb E\log\alpha_e
\right]+o(Q^3),
\tag{11}
\]
where
\[
\boxed{
C_1=-\frac13,\qquad
C_h=-\frac13,\qquad
C_s=-2\log2-\frac{13}{3}.}
\tag{12}
\]

The \(\mu\) and Euler constants cancel. Using the endpoint \(+2\) profile in place of the actual outer factor would change (7) and therefore change the finite answer. That replacement is not allowed by the finite-coupling graph.

## Actual outer first-pair ledger

In the \(K_4\) term of \(C_{0,u}\), one edge is the distinguished \(P_u=D_u/G^2\) factor. Of the three opposite pairs, two do not include this edge and one does. Each mixed reference–soft pair has two orientations. Thus the six mixed orientations have profile counts
\[
4W_1,\qquad W_h,\qquad W_s.
\]
The average is exactly
\[
\boxed{\frac{4W_1+W_h+W_s}{6}.}
\tag{13}
\]
This is an actual first-pair sector of \(C_{0,u}''\). It is not the profile of the complete \(C_{0,u}''\), which also includes other metric placements, nor of the extra terms in (3).

Using (9) and (12), the finite matching constant of this average is
\[
\begin{aligned}
C_{\rm out}
={}&-1-\frac{\log2}{3}-\mathbb E\log B_t\\
&-\frac{4\mathbb E\log c+\mathbb E\log a+\mathbb E\log b}{6},
\end{aligned}
\]
\[
\boxed{C_{\rm out}=2\log2-\frac{3\pi^2}{8}.}
\tag{14}
\]
The reference graph has no nonlocal logarithmic marked region, and the doubly subtracted remainder is absolutely convergent. Their nonlocal limits therefore retain the critical reference and remainder values. After the local power terms are removed, the normalized outer-opposite first-pair sector is
\[
\boxed{
\overline I_{\rm opp,u}^{\,\rm out}
=
I_{LL}
+2\operatorname{FP}_{\eta=0}I_{LE,\eta}
+I_{EE}
+2r_x\left[2\log\frac MQ+C_{\rm out}\right]+o(Q^3).}
\tag{15}
\]
This equation keeps the logarithm needed for combination with the other marked sectors. It is not a finite total CFT observable by itself.

## Numerical finite integrals

The mixed endpoint finite part can be written as a normalized pole expectation:
\[
\frac{\operatorname{FP}I_{LE,\eta}}{r_x}
=
\mathbb E\left[
2\log2+\mathcal I(Y_t)-\frac\pi2Y_{\rm ref}^{3/2}
\right],
\]
\[
\mathcal I(y)=y-\log(1+y)+(3\sqrt y+y^{3/2})\arctan\sqrt y.
\tag{16}
\]
The positive period measure is sampled exactly by the factorization in the projective note. For numerical conditioning, the program reweights the physical \(t\) to a uniform variable and pairs \(t\) with \(1-t\). This removes the unbounded endpoint growth of the naive pole sampler. The reference expectation over its final beta variable is evaluated by an exact \({}_2F_1\), rather than sampled.

Let
\[
\mathscr K=3\,2^{38}\pi^2/Q^3
\]
be the coefficient used for \(I_{\rm opp}\) in the strict tetrahedron reduction. Three independent scrambled Sobol runs with \(2^{20}\) points give:

| Seed | \(\mathscr K I_{LL}\) | \(\mathscr K\operatorname{FP}I_{LE,\eta}\) | Known finite part after outer matching |
| --- | --- | --- | --- |
| 3 | 0.01303138 | 0.08685714 | -0.01603851 |
| 5 | 0.01303021 | 0.08685690 | -0.01604016 |
| 11 | 0.01301945 | 0.08685738 | -0.01604996 |

The exact matching shift of both mixed terms at \(M=Q\) is
\[
2\mathscr K r_x C_{\rm out}
=-0.202784175401394\ldots.
\]
The actual partial sum is therefore
\[
\boxed{
\mathscr K\overline I_{\rm opp,u}^{\,\rm out}
=
\frac{256}{15\pi^4}\log\frac MQ
-0.01604\ldots+\mathscr K I_{EE}+o(1).}
\tag{17}
\]
The logarithmic coefficient is \(0.175206097146613\ldots\). Scramble variation is not an interval certificate for the known finite term.

The existing analytic remainder result remains
\[
0\leq\mathscr K I_{EE}
\leq\frac{(64/5)(1-\log2)+83/105}{\pi^2}
=0.478052826391716\ldots.
\tag{18}
\]
It does not turn the numerical entries above into a certified total bound, and it does not cover the other terms in (3).

The [calculation](stress-opposite-matching.py) and [saved output](stress-opposite-matching.json) reproduce this partial sum:

~~~sh
uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-opposite-matching.py --power 20 --seeds 3,5,11 --output research/three-dimensional-ct-sphere-free-energy-bound/work/stress-opposite-matching.json
~~~

## Remaining common matching

The distinguished outer factor has now been matched with its actual marked profiles. The endpoint \(+2\) versus outer \(-1\) distinction has not been erased or adjusted freely. The inner \(W_uB\) terms in (3), adjacent scalar-trace placements, second auxiliary variations, and their shared endpoint counterterms must still be assembled with (15). Their logarithms must cancel the explicit logarithm in (17).

The marked soft term in (1) cannot be dismissed as part of a local primitive hard expansion: it is precisely what produces the mixed pole and the profile-dependent finite constants. The present result supplies an actual weighted partial sum for that region, while retaining the rest of the marked-graph problem. No complete tetrahedron coefficient, bound on full \(c_2\), or finite-rank sphere-bound conclusion is asserted. The new matching derivation awaits independent review.
