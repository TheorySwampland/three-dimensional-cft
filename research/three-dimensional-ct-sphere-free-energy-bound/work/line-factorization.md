# Pointed modular symmetry and full metric factorization

Status: exploration, 2026-11-15. The positive-genus Hilbert-space splitting in [the line-sewing note](anomalous-line-sewing.md) can be extended constructively to the full metric QFT, provided the symmetry is an actual coherent finite topological line action with the usual local anomaly-free gauging operation. The residual theory is a diagonal quotient, not a pointwise quotient of partition functions. This settles a conditional normalization question for nondegenerate Abelian line symmetry; it does not prove the universal sphere inequality or the proposed non-Abelian critical-line identifications. The construction below awaits independent review.

## Statement and premise

Let \(\mathcal T\) be a full bosonic unitary metric QFT in three dimensions. Suppose it contains an actual pointed modular topological line category \(\mathcal A\), with simple lines \(L_a\) indexed by a finite Abelian group \(A\), \(n=|A|\), and nondegenerate mutual braiding \(b(a,c)\). The premise includes the unitary fusion, junction, framing and local network relations, realized inside amplitudes of \(\mathcal T\) on arbitrary collared cobordisms. It is stronger than matching fusion and spin labels at a gapped endpoint.

Let \(\mathcal Q_A\) be the unitary pointed TQFT specified by this category, with the standard surgery normalization and compatible invertible framing convention. Assume the standard local finite one-form gauging construction for the anomaly-free diagonal symmetry in \(\mathcal T\otimes\overline{\mathcal Q_A}\). Namely, the finite background sum is defined on bordisms, its boundary gauge transformations and gauge-of-gauge normalization are retained, and the construction is compatible with metric sewing and reflection positivity. This is the usual finite symmetry operation, rather than an assumption of factorization.

Define

\[
\mathcal R:=(\mathcal T\otimes\overline{\mathcal Q_A})/A_{\rm diag}.
\tag{1}
\]

Then the construction below gives

\[
\boxed{\mathcal T\simeq\mathcal Q_A\otimes\mathcal R}
\tag{2}
\]

as metric QFTs on closed spatial surfaces and smooth three-dimensional cobordisms, including ordinary local insertions. The assertion is not an equivariant splitting for every additional optional global-symmetry background. Such a symmetry can act jointly on the two factors. Equation (2) supplies the compact-manifold and sewing data required for the present zero-source sphere observable.

For a CFT satisfying the target's finite-sphere and unique-vacuum conditions, \(\mathcal R\) satisfies those conditions as well, and

\[
\boxed{
F(\mathcal T)=F(\mathcal R)+\frac12\log|A|,
\qquad C_T(\mathcal T)=C_T(\mathcal R).
}
\tag{3}
\]

The familiar TQFT-only factorization and the quotient (1) appear in [Hsin–Lam–Seiberg, arXiv:1812.04716](https://arxiv.org/html/1812.04716), section 2.3, especially equation (2.22), with the finite-Abelian generalization in appendix F. [Córdova–García-Sepúlveda–Ohmori, arXiv:2504.03614](https://arxiv.org/html/2504.03614), section II.6, describes gapless modular decoupling as an expectation. The argument here supplies an explicit sufficient premise and a construction for the pointed case. The general framework for local symmetry quotients acting on a non-topological theory is [Freed–Moore–Teleman, arXiv:2209.07471v4](https://arxiv.org/html/2209.07471v4), sections 3.4–3.5 and appendix A; that framework is not cited as already proving (2).

## Surface factor

For a connected genus-\(g\) surface, the symmetry loops along a symplectic basis satisfy

\[
U_{a,i}V_{c,j}=b(a,c)^{\delta_{ij}}V_{c,j}U_{a,i},
\tag{4}
\]

with the usual group multiplication within each cycle. Nondegeneracy makes this finite algebra a full matrix algebra. As established directly by Fourier projections in the preceding note,

\[
\mathcal H_{\mathcal T}(\Sigma_g,h)
\cong V_A(\Sigma_g)\otimes\mathcal K(\Sigma_g,h),
\qquad \dim V_A(\Sigma_g)=n^g.
\tag{5}
\]

Here \(V_A\) is the Hilbert space of \(\mathcal Q_A\), while all metric dependence resides in the multiplicity space \(\mathcal K\) and its maps. Parallel transport of the metric commutes with the topological loop algebra. Diffeomorphisms implement the same automorphism of (4) in both theories; removing their finite \(V_A\) action leaves an operator on \(\mathcal K\). The same statement applies to disjoint unions by tensor product.

The finite matrix algebra alone does not define compatible \(\mathcal K\)-maps for every cobordism. The next two steps do so.

## Elementary handle map

Decompose a smooth three-dimensional cobordism into metric cylinders, mapping cylinders, and elementary Morse handle attachments. Line isotopy is independent of the metric, so no topological approximation to the gapless propagation is being made.

For a nonseparating one-handle \(e:\Sigma_g\to\Sigma_{g+1}\), all old-cycle loops slide through the cobordism. Schur's lemma therefore fixes its action on the old finite factor to the identity. The new meridian bounds a disk in the cobordism, and an invertible zero-framed loop has value one. Thus the image is invariant under every \(U_{a,g+1}\). In the new \(n\)-dimensional factor, that common invariant subspace is one-dimensional. Consequently

\[
Z_{\mathcal T}(e)
=\bigl(1_{V_A(\Sigma_g)}\otimes|0\rangle_{\rm new}\bigr)
\otimes k_e
\tag{6}
\]

up to the fixed nonzero normalization of the corresponding \(\mathcal Q_A\) handle map. Absorb that normalization into \(k_e\), so the equation is written intrinsically as

\[
Z_{\mathcal T}(e)=Z_{\mathcal Q_A}(e)\otimes k_e.
\tag{7}
\]

A one-handle joining two connected components similarly intertwines the full matrix algebras from both components, and its finite map is fixed up to a scalar. A two-handle is the reflection adjoint of the corresponding one-handle. For zero- and three-handles the finite sphere Hilbert space is one-dimensional, so (7) is immediate. Cylinders and mapping cylinders were already treated in (5). Thus every elementary map has the form (7), with a nonzero finite map \(Z_{\mathcal Q_A}(e)\).

Ordinary local insertions cause no obstruction to the line slides: a point cannot carry a one-form charge, and the symmetry loops can be moved past it. The same argument applies to the associated generating functional with local sources.

For a chosen Morse presentation \(\mathfrak p\), composition gives

\[
Z_{\mathcal T}(W)=Z_{\mathcal Q_A}(W)\otimes k_{\mathfrak p}(W).
\tag{8}
\]

One cannot establish presentation independence by canceling \(Z_{\mathcal Q_A}(W)\): it can vanish. The residual theory (1) is needed precisely here.

## Residual state space from gauging

The spatial sectors of the finite one-form quotient are labelled by

\[
B\in H^2(\Sigma_g,A)\cong A.
\tag{9}
\]

In the spectator \(\overline{\mathcal Q_A}\), sector \(B=a\) is its state space with a temporal line of charge \(a\), or one marked point on \(\Sigma_g\). For a pointed modular theory the Verlinde dimension is

\[
\dim V_A(\Sigma_g;a)
=\sum_{x\in A}S_{ax}S_{0x}^{1-2g}
=n^{g-1}\sum_{x\in A}b(a,x)
=n^g\delta_{a,0}.
\tag{10}
\]

All nonzero spatial flux sectors therefore vanish already in the spectator, irrespective of the corresponding sector of \(\mathcal T\).

In the untwisted sector, the finite factors are \(V_A\otimes\overline{V_A}\). The anomaly cancels in their diagonal action. Averaging over the \(A^{2g}\) cycle transformations projects onto the unique normalized invariant vector

\[
|\Omega_g\rangle=n^{-g/2}\sum_{\boldsymbol x\in A^g}
|\boldsymbol x\rangle\otimes\overline{|\boldsymbol x\rangle}.
\tag{11}
\]

For example, the projector is

\[
\frac1{n^{2g}}\sum_{\boldsymbol a,\boldsymbol c\in A^g}
(U_{\boldsymbol a}V_{\boldsymbol c})
\otimes\overline{(U_{\boldsymbol a}V_{\boldsymbol c})}
=|\Omega_g\rangle\langle\Omega_g|.
\tag{12}
\]

Thus the actual gauged theory has positive state space

\[
\boxed{\mathcal H_{\mathcal R}(\Sigma_g,h)\cong\mathcal K(\Sigma_g,h).}
\tag{13}
\]

The state-space identification uses the quotient's standard boundary measure. Using an unnormalized Bell vector would shift the elementary handle coefficients and obscure the sphere factor.

## Residual map and normalization

On an elementary handle cobordism, every inserted symmetry network can be moved to its boundary loops or evaluated by the category's local relations. Therefore (7) remains valid with the network inserted, with all network dependence in the \(\mathcal Q_A\) factor. In (1), its finite part is consequently the diagonal quotient

\[
(\mathcal Q_A\otimes\overline{\mathcal Q_A})/A_{\rm diag}.
\tag{14}
\]

This is the trivial TQFT: the diagonal algebra \(\bigoplus_a a\otimes\bar a\) is Lagrangian, and (10)–(12) leave one state on every connected surface. The absolute normalization is also fixed. On the sphere the one-form gauge sum has weight \(n\), while the two spectator sphere amplitudes have product \(n^{-1}\). Hence

\[
Z_{(14)}(S^3)=n\left(n^{-1/2}\right)^2=1.
\tag{15}
\]

The opposite framing anomalies cancel. With these conventions the finite quotient maps are the identity maps of the trivial theory, rather than an extra Euler normalization. Thus the elementary map of \(\mathcal R\) is exactly \(k_e\).

By the local-gauging premise, \(\mathcal R\) is already a well-defined metric QFT, so its maps are independent of the Morse presentation. Composing the elementary equality now yields

\[
Z_{\mathcal T}(W)
=Z_{\mathcal Q_A}(W)\otimes Z_{\mathcal R}(W)
\tag{16}
\]

for every cobordism. This argument never divides by a possibly zero TQFT amplitude. Reflection positivity and the local Ward identities of the residual are inherited respectively from the positive quotient and from the fact that the finite topological gauge operation introduces no local stress tensor.

The zero issue is concrete. For the semion theory,

\[
S=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad T=\begin{pmatrix}1&0\\0&i\end{pmatrix}
\tag{17}
\]

up to a common framing phase, and \((ST^2S)_{00}=0\). Its amplitude on \(L(2,1)\) vanishes. Defining \(\mathcal R\) by \(Z_{\mathcal T}/Z_{\mathcal Q_A}\) would therefore fail on an ordinary closed manifold. Equation (1) remains defined there; (16) instead predicts the corresponding zero of \(Z_{\mathcal T}\).

## CFT consequence

The sphere normalization can be read off directly from (1), without first using (16): only the trivial two-form background exists on \(S^3\), so

\[
Z_{\mathcal R}(S^3,g)=n\,Z_{\mathcal T}(S^3,g)
Z_{\overline{\mathcal Q_A}}(S^3)
=\sqrt n\,Z_{\mathcal T}(S^3,g)
\tag{18}
\]

up to the fixed phase. This holds for arbitrary smooth sphere metrics and local stress sources. Consequently all normalized separated-point stress correlators are unchanged and (3) follows.

On the radial sphere, (10) kills all nonzero flux sectors and \(V_A(S^2)=\mathbb C\). Thus \(\mathcal R\) has the same radial spectrum, local correlators and one-dimensional dimension-zero subspace as \(\mathcal T\). Its sphere amplitude is finite and nonzero whenever that of \(\mathcal T\) is. The finite quotient therefore preserves the target's relevant admissibility conditions under the stated full-gauging premise.

For the sphere-bound gap,

\[
D(\mathcal T)=D(\mathcal R)+\frac12\log|A|.
\tag{19}
\]

This identifies the anomaly-canceling extraction as removal of a forced topological factor, not a change in the gapless dynamics. If \(\mathcal R\) is in a covered subclass, the factor cannot create a violation. Without information about \(D(\mathcal R)\), (19) does not prove the bound: a parent with positive gap can still conceal an unknown negative residual gap.

The pointed nondegeneracy premise is essential to the present proof. A transparent nontrivial line prevents the Fourier matrix algebra and the flux cancellation (10). In particular, the supermodular \(PSU(2)_{-10}\) candidate in [the intrinsic-condensation note](intrinsic-condensation.md) is not covered. Nor does this theorem establish that a proposed emergent category is an actual coherent topological symmetry of a microscopic critical theory. That dynamical identification remains a separate requirement.
