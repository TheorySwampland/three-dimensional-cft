# Anomalous line algebra and torus sewing

Status: exploration, 2026-11-15. A nondegenerate finite Abelian one-form anomaly forces an exact finite matrix algebra on every positive-genus spatial Hilbert space, even when the remaining theory is gapless. This gives all-energy degeneracy and an absolute smooth-manifold sewing inequality. It does not require, or prove, factorization of the full CFT into a TQFT and a residual CFT. The round-sphere target still requires a finite metric comparison absent from the line algebra. The deduction below awaits independent review.

## Assumption

Let a full bosonic unitary three-dimensional QFT carry topological invertible lines \(L_a\), indexed by a finite Abelian group \(A\), with \(n=|A|\). Write their mutual braiding as the bicharacter

\[
b:A\times A\longrightarrow U(1),
\qquad
b(a,c)=1\ \text{for every }c\ \Longrightarrow\ a=0.
\tag{1}
\]

Thus the pointed braided subcategory is nondegenerate. The lines need not be gaugeable: their quadratic spin data can be anomalous. Require the usual positive Hilbert spaces on closed spatial surfaces, unitary action of the topological lines and diffeomorphisms, and compatible state preparation and sewing. These are assumptions about the full surface theory, not deductions from flat-space local reflection positivity alone. Fix framing phases consistently; they will not affect the modulus inequality.

For comparison, [Hsin–Lam–Seiberg, arXiv:1812.04716](https://arxiv.org/html/1812.04716), section 2.3 and appendix F, prove factorization for a TQFT with a nondegenerate Abelian subtheory. The argument here extracts a weaker statement directly from the line operators, allowing an arbitrary infinite-dimensional multiplicity space and a nonzero Hamiltonian.

## Torus matrix algebra

Place the theory on a spatial torus. Let \(U_a\) and \(V_c\) be the symmetry lines wrapped along its two primitive cycles, with the zero surface framing and a fixed orientation convention. Fusion and one crossing give

\[
U_aU_c=U_{a+c},\qquad
V_aV_c=V_{a+c},\qquad
U_aV_c=b(a,c)V_cU_a.
\tag{2}
\]

Define

\[
P_x=\frac1n\sum_{a\in A}b(a,x)^*U_a.
\tag{3}
\]

Nondegeneracy of \(b\) makes its characters a complete Fourier basis. Therefore the \(P_x\) are orthogonal projections with \(\sum_xP_x=1\), and

\[
V_cP_xV_c^{-1}=P_{x+c}.
\tag{4}
\]

All their ranges are unitarily equivalent. Putting \(\mathcal K=P_0\mathcal H(T^2)\), the map

\[
|x\rangle\otimes v\longmapsto V_xv
\tag{5}
\]

is an isometry onto the full Hilbert space. In particular,

\[
\boxed{\mathcal H(T^2)\simeq\ell^2(A)\otimes\mathcal K.}
\tag{6}
\]

The operators \(U_a,V_c\) generate \(M_n(\mathbb C)\otimes1\), with \(U_a|x\rangle=b(a,x)|x\rangle\) and \(V_c|x\rangle=|x+c\rangle\). Their being topological lets them slide past any Euclidean evolution slab with the same spatial metric. Hence the Hamiltonian commutes with this whole matrix algebra, and

\[
H=1\otimes H_{\mathcal K},\qquad
Z(S^1_\beta\times T^2)=n\operatorname{Tr}_{\mathcal K}e^{-\beta H_{\mathcal K}}
\tag{7}
\]

whenever the ordinary thermal trace exists. Every discrete energy eigenspace has multiplicity divisible by \(n\); for a continuous spectrum the same statement is the tensor multiplicity in its spectral decomposition. This is an exact constraint at all energies, not merely a ground-state degeneracy.

On a spatial genus-\(g\) surface, pick \(g\) pairs of cycles with the canonical intersection form. Different pairs commute, and the same Fourier argument gives

\[
\mathcal H(\Sigma_g)\simeq\ell^2(A)^{\otimes g}\otimes\mathcal K_g,
\qquad
H_{\Sigma_g}=1\otimes H_{\mathcal K_g}.
\tag{8}
\]

Thus finite thermal traces carry the exact factor \(n^g\).

## Handlebody overlap

Choose a smooth solid-torus metric on \(X=D^2\times S^1\) that is a product near its boundary, with an induced square flat torus. Let \(|X\rangle\in\mathcal H(T^2)\) be the prepared state. Choose the \(U\) cycle to be the meridian. A meridian line contracts inside the solid torus to an unknotted zero-framed loop, whose dimension is one, so

\[
U_a|X\rangle=|X\rangle\quad\text{for all }a.
\tag{9}
\]

Equation (6) then puts the whole state in one finite-factor vector:

\[
|X\rangle=|0\rangle\otimes|x\rangle.
\tag{10}
\]

The meridian–longitude exchange \(S\) is an isometry of the square boundary torus. Its unitary action implements the exchange automorphism of (2). The finite Fourier matrix

\[
(\mathsf S_A)_{xy}=\frac1{\sqrt n}b(x,y)^*
\tag{11}
\]

implements the same automorphism, up to the fixed orientation convention. Consequently \((\mathsf S_A^{-1}\otimes1)\mathsf U(S)\) commutes with the full finite matrix algebra. By its commutant,

\[
\mathsf U(S)=\mathsf S_A\otimes\mathsf R
\tag{12}
\]

for a unitary operator \(\mathsf R\) on \(\mathcal K\), up to an irrelevant overall framing phase.

Identity gluing of \(X\) to its reflected copy produces a smooth \(S^2\times S^1\), denoted \(M_{\rm id}\). Gluing after the exchange produces a smooth \(S^3\), denoted \(M_S\). Both use the same product collars and regulator. Their amplitudes obey

\[
Z(M_{\rm id})=\langle X|X\rangle=\|x\|^2,
\qquad
Z(M_S)=\frac1{\sqrt n}\langle x|\mathsf R|x\rangle.
\tag{13}
\]

Cauchy–Schwarz therefore gives the normalization-sensitive result

\[
\boxed{
|Z(M_S)|\leq\frac1{\sqrt{|A|}}Z(M_{\rm id}),
\qquad
F[M_S]\geq\frac12\log|A|-\log Z(M_{\rm id}).
}
\tag{14}
\]

The bracket in \(F[M_S]\) emphasizes its specific smooth metric. Nothing in (13) normalizes the state \(|X\rangle\) to unit norm. The factor \(|A|^{-1/2}\) is fixed by the line algebra, not assigned independently to a sphere.

For a TQFT with \(\dim\mathcal H(S^2)=1\), the double amplitude in (13) is \(Z(S^2\times S^1)=1\). Then (14) recovers the familiar stronger inequality \(F\geq\tfrac12\log|A|\). In a gapless theory the norm is a nontrivial metric-dependent amplitude and cannot be replaced by one.

## Round sphere gap

The torus seam in \(M_S\) is totally geodesic because the metric is a product there. This metric cannot be Weyl-equivalent to the round sphere. Vanishing traceless second fundamental form is conformally invariant, whereas a closed totally umbilic surface in the round \(S^3\) is a sphere, not a torus. Thus conformal Ward identities do not identify \(F[M_S]\) with the target \(F(S^3_{\rm round})\).

Starting from a round-sphere torus cut instead restores the reflected seam problem analyzed in [the Heegaard note](heegaard-seam.md): its smoothing contains a stress-controlled logarithmic term and an uncontrolled finite remainder. The exact topological factor in (14) does not bound that finite metric remainder.

Nor does (6) assert a full QFT factorization. It factors one surface Hilbert space and the operators commuting with its line algebra. A residual standalone QFT would also require compatible assignments for every cobordism, puncture, defect endpoint and metric variation. The present argument does not supply those assignments. In particular, it does not remove the dynamical endpoint issue in [the intrinsic-condensation candidate](intrinsic-condensation.md).

The result provides two concrete constraints on future candidates: nondegenerate anomalous lines must produce the exact all-energy multiplicity (8), and their smooth torus sewing must contain the Fourier factor in (14). An affirmative sphere-bound proof through this channel still needs an independently controlled finite comparison between the nonround handlebody metric, its double and the round sphere.
