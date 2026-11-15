# Positivity of complete melonic interaction weights

Status, 2026-11-15: a complete two-vertex melon built from Hermitian local interaction tensors and positive physical conformal two-point matrices has a nonnegative on-shell weight. This remains true with interference, correlated disorder, and correctly inherited Hubbard–Stratonovich contours. It removes the need to assume independent Gaussian couplings merely to obtain the sign. The result requires grouping all contractions with the same conformal kinematics; it does not assign a positive sign to every individual graph or arbitrary term in an effective action. A strictly positive quartic that is not a sum of squares identifies the precise limitation of inferring a positive auxiliary Gaussian representation from microscopic stability. The derivation awaits independent review.

## Complete melon assumption

Consider finitely many species blocks of physical conformal scalar or spinor fields. Assume:

* The leading separated-point two-point functions have positive semidefinite flavor matrices in the reflection-positive convention. Null fields are removed. Fields with different dimensions or inequivalent representations have vanishing mixed two-point functions; equal-dimension blocks may mix and may be whitened by a constant change of basis.
* The interactions are derivative-free Hermitian Lorentz scalars. Complex vertices occur together with their adjoints. Their leading conformal dimensions are sums of the constituent dimensions, as in the usual melonic marginality constraints.
* The relevant leading two-particle-irreducible interaction is the complete two-vertex melon: all cross contractions of that interaction with its adjoint are retained, with the proper Bose/Fermi symmetry factors. No additional leading nonlocal vertex or higher interaction cumulant is being silently replaced by a signed coefficient of this melon.
* The sphere and metric responses use the same physical fields, regulator, source contacts, and normalization. An auxiliary integration coordinate is not declared Hermitian merely because its contour parameter is real.

These assumptions concern the leading conformal calculation. They do not establish a stable replica saddle, finite-rank conformal existence, or a remainder estimate. The statement applies at any interaction valency; cubic scalar and Yukawa vertices are the cases used in [the scalar network theorem](melonic-scalar-network.md) and [the mixed Yukawa theorem](melonic-multispecies.md).

## Wick Gram form

Within one common kinematic block, choose normal-ordered scalar interaction monomials $\mathcal O_A$ and write the Hermitian interaction as a real linear combination, or equivalently use complex coefficients paired with their adjoints. The leading two-vertex contraction has the form

\[
\left\langle\mathcal O_A(x)\mathcal O_B(y)^\dagger\right\rangle_{\rm Wick}
=\frac{H_{AB}}{|x-y|^{2\Delta_e}}.
\tag{1}
\]

Here $\Delta_e$ is the common sum of dimensions. The matrix $H$ is positive semidefinite. One proof is to construct the generalized-free Fock space of the constituent unitary two-point representations: $H$ is the radial inner product of their normal-ordered product states, projected onto Lorentz scalars. Equivalently, diagonalizing the physical two-point matrices turns the contraction into the norm of the symmetrized bosonic and antisymmetrized fermionic coefficient tensor. Antisymmetrization can produce a null tensor, but not a negative norm.

For coupling vector $g$, the full coefficient is therefore

\[
\boxed{C_e=g^\dagger H g\geq0.}
\tag{2}
\]

All couplings, propagator amplitudes, and positive symmetry factors may be included in $C_e$. A nonzero projection of the interaction onto the physical Wick space gives strict positivity. A null projection means that this block is inactive.

Individual interference terms in (2), such as $2\operatorname{Re}(g_A^*H_{AB}g_B)$, can be negative. They are not separately normalized interaction weights. The sign assertion applies after completing the Gram block. A decomposition of a squared norm into signed cross terms does not produce a signed physical melon.

## Explicit scalar and Yukawa forms

For a symmetric real scalar tensor $g_{ijk}$ and physical scalar covariance matrix $S\succeq0$, a cubic vertex normalized as $\mathcal O=g_{ijk}\phi_i\phi_j\phi_k/3!$ gives

\[
C_e=\frac1{3!}
g_{ijk}S_{ii'}S_{jj'}S_{kk'}g_{i'j'k'}
=\frac1{3!}\left\|(S^{1/2})^{\otimes3}g\right\|^2\geq0.
\tag{3}
\]

The same argument gives a positive factorial multiple of the squared tensor norm for any scalar valency. Distinct species use their separate positive covariance factors; repeated species require the usual symmetrization.

For a Yukawa block $\sigma_a\bar\psi_i(Y_a)_{ij}\chi_j$ and its adjoint, let $S$, $F$, and $G$ be the positive flavor matrices of the scalar and the two fermion spaces. Up to the positive spinor and orientation multiplicity,

\[
\begin{aligned}
C_e
&\propto\sum_{a,b}S_{ab}\,
\operatorname{tr}(F Y_a G Y_b^\dagger)\\
&=\sum_\alpha
\left\|F^{1/2}\left(\sum_a(S^{1/2})_{\alpha a}Y_a\right)G^{1/2}\right\|_{\rm HS}^2
\geq0.
\end{aligned}
\tag{4}
\]

For a diagonal fermion species, use $F=G$ and the Hermitian Yukawa matrices in the corresponding real operator basis. The minus sign of a closed fermion Wick loop is already present in (1). It combines with the reflected spinor two-point functions to give the positive scalar-operator norm; it is not an additional minus sign to be applied to (4).

## From the norm to the on-shell multiplier

The complete two-vertex contribution to the sphere functional has the normalization

\[
\Gamma_{2,e}=-\frac12 C_e I_2(\Delta_e),
\qquad
I_2(\Delta)=\int_{S^3\times S^3}
\frac{dV_xdV_y}{s(x,y)^{2\Delta}}.
\]

For the unit sphere,

\[
I_2(\Delta)=2^{4-2\Delta}\pi^{7/2}
\frac{\Gamma(3/2-\Delta)}{\Gamma(3-\Delta)},
\qquad
I_2(3+m)=-\frac{\pi^4}{3}m+O(m^2).
\tag{5}
\]

This is the same conformal continuation underlying the constrained melonic sphere functional in [Fraser-Taliente–Wheater, arXiv:2412.10499v1](https://arxiv.org/html/2412.10499v1), section 5. A positive symmetry factor may be moved between the definition of $C_e$ and the displayed coefficient, without affecting the sign. Writing $m=\sum_i\nu_{ie}\Delta_i-3$ gives

\[
\boxed{
\Gamma_{2,e}=p_e\left(\sum_i\nu_{ie}\Delta_i-3\right)+O(m^2),
\qquad p_e=\frac{\pi^4}{6}C_e\geq0.}
\tag{6}
\]

If $C_e$ also depends on the dimensions, its derivative multiplies $I_2(3)=0$, so it does not change (6). This explains why the signed bare vacuum-diagram coefficient and the positive on-shell marginality multiplier must not be conflated.

At finite rank each complete norm is nonnegative. Any finite leading large-rank limit of that norm, divided by a positive rank power, is also nonnegative. A leading coefficient may vanish because a block becomes null or subleading. A negative coefficient cannot arise solely from taking that limit while retaining the stated complete Gram block.

## Correlated disorder and grouping

Let the coupling vector have mean $\mu$ and covariance

\[
\Sigma=\mathbb E[(g-\mu)(g-\mu)^\dagger]\succeq0.
\]

For the standard replica-diagonal saddle in which the physical two-point matrices used in $H$ are fixed by the averaged saddle,

\[
\boxed{
\mathbb E[C_e]
=\operatorname{tr}(H\Sigma)+\mu^\dagger H\mu\geq0.}
\tag{7}
\]

Independence of the couplings is unnecessary. If the propagator amplitudes depend on the sample, the factorization in (7) need not hold, but the pointwise norm (2) still implies $\mathbb E[C_e]\geq0$ whenever the expectation exists. Gaussianity is also unnecessary for this sign; non-Gaussian higher cumulants may, however, generate additional leading diagrams outside the complete-two-vertex ansatz.

Cross contractions can only pair matching constituent two-point blocks. If different apparent vertices overlap, first diagonalize the positive equal-dimension covariance blocks, then combine all terms with the same species-incidence and Lorentz-contraction content. Equivalently, retain the whole PSD covariance block rather than declaring each off-diagonal covariance entry an interaction weight. A unitary change of basis can change the graph description without changing (2).

The network gap argument continues to apply when these grouped terms have the same marginality constraint and spacetime kernel as one network edge. If a correlated block mixes genuinely different kinematic structures that cannot be represented by that edge, positivity of its aggregate norm is still true, but the existing edge-allocation formula must be rederived. This is a structural limitation, not permission to keep a negative interference term while dropping its positive partners.

## Auxiliary contour

For either sign $\epsilon=\pm1$, the local quartic factor $e^{-\epsilon Q^2/4}$ has the normalized auxiliary representation

\[
\int_{\mathcal C_\epsilon}d\mu_\epsilon(\sigma)\,
\exp\left(\frac\epsilon4\sigma^2-\frac12\sigma Q+J\sigma\right)
=\exp\left(-\frac\epsilon4Q^2+\epsilon JQ-\epsilon J^2\right).
\tag{8}
\]

For $\epsilon=+1$, set $\sigma=is$; for $\epsilon=-1$, set $\sigma=s$. In both cases $d\mu_\epsilon$ is inherited from the real normalized Gaussian $ds/(2\sqrt\pi)$. The identity is defined by performing this Gaussian at fixed physical fields. For an indefinite quartic decomposition, interchanging all oscillatory auxiliary integrations with the physical-field integration is not automatic.

The source identity proves

\[
\langle\sigma(x)\rangle=\epsilon\langle Q(x)\rangle,
\qquad
\langle\sigma(x)\sigma(y)\rangle_c
=\langle Q(x)Q(y)\rangle_c-2\epsilon\delta(x-y).
\tag{9}
\]

For several channels, the separated covariance is $E C_Q E$, where $E=\operatorname{diag}(\epsilon_a)$, and is PSD whenever the physical composite covariance $C_Q$ is PSD. Thus the physical auxiliary operator is $\epsilon Q$ up to contacts, regardless of the sign of its bare Gaussian term.

In the imaginary-contour case, the real integration variable $s=-i\sigma$ is not a Hermitian physical scalar with the same adjoint as $\sigma$. Its nonlocal covariance acquires the opposite sign, while its cubic vertex acquires a factor of $i$. The phases cancel in a complete melon. Applying a squared-real-coupling rule to the vertex while keeping a propagator from the other convention would create a spurious negative weight.

These conclusions agree with [the scalar completion note](melonic-scalar-completion.md). They also show that introducing both real and imaginary auxiliary contours does not by itself create a negative physical $p_e$. One must still establish that the desired physical composite propagators, local cubic description, and complete-melon limit survive in the actual infrared saddle.

## Stability does not imply a positive quartic Gram matrix

Write a scalar quartic using the vector $q(\phi)$ of all quadratic monomials as $V=q^T A q$. Nonnegativity of $V(\phi)$ tests $A$ only on the rank-one quadratic image $q(\phi)$; it does not require $A\succeq0$ on the full quadratic space. Moreover the Gram representation is not unique. A positive Gaussian auxiliary representation exists precisely when some Gram matrix in that affine representation class is PSD, equivalently when the quartic is a sum of squares of real quadratic forms.

The classical Choi–Lam quartic is

\[
P(x,y,z,w)=x^2y^2+y^2z^2+z^2x^2+w^4-4xyzw.
\tag{10}
\]

It is nonnegative by the arithmetic–geometric mean inequality. Its provenance and Gram-matrix context are described by [Choi–Lam–Reznick, *Sums of squares of real polynomials*](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/ReznickBruce/choilamreznicksosrealgrammatrix.pdf). The following explicit separating functional also gives a strictly positive example, without relying on a limiting argument.

Define a linear functional $L$ on homogeneous quartics by

\[
L(x^4)=L(y^4)=L(z^4)=8,\qquad L(w^4)=1,
\]

\[
L(x^2y^2)=L(y^2z^2)=L(z^2x^2)
=L(x^2w^2)=L(y^2w^2)=L(z^2w^2)=2,
\qquad L(xyzw)=2,
\]

and set all remaining monomial values to zero. In a quadratic monomial basis, its moment matrix is a direct sum of

\[
\begin{pmatrix}
8&2&2&2\\2&8&2&2\\2&2&8&2\\2&2&2&1
\end{pmatrix}
\quad\text{and three copies of}\quad
\begin{pmatrix}2&2\\2&2\end{pmatrix}.
\]

The eigenvalues of the first block are $13,6,6,0$; those of each second block are $4,0$. Hence $L(Q^2)\geq0$ for every real quadratic $Q$. But

\[
L(P)=-1,\qquad
L(x^4+y^4+z^4+w^4)=25.
\]

Therefore the explicit potential

\[
\boxed{
V=P+\frac1{50}(x^4+y^4+z^4+w^4)
}
\tag{11}
\]

is not a sum of quadratic squares, since $L(V)=-1/2$. It is nevertheless coercive:

\[
V\geq\frac1{50}(x^4+y^4+z^4+w^4)
\geq\frac1{200}(x^2+y^2+z^2+w^2)^2.
\]

Thus an ordinary local scalar theory with this interaction admits the usual positive lattice regulator and has a unique classical minimum, yet it has no all-positive quartic Gram matrix. No melonic large-rank embedding or conformal fixed point is asserted for (11).

This is the exact limitation of the shortcut “stable quartic implies a positive auxiliary Gaussian Gram.” It does not refute (2) or (6). An indefinite Gram decomposition requires mixed auxiliary signs, but (9) still makes the separated physical composite Gram positive in a unitary conformal phase. To escape the positive network result, such a theory must fail an actual network hypothesis, for example complete local-melon closure or the assumed physical saddle, rather than merely possess a negative eigenvalue in one ultraviolet auxiliary quadratic form.

## Consequence for the remaining search

Inside a Hermitian local complete-melon ansatz with positive physical propagators and matching kinematics, signed active on-shell weights are unavailable. Correlated disorder and interference enlarge the allowable covariance data without changing that conclusion. The positive-network gap theorems can therefore be applied to the grouped weights whenever their remaining assumptions hold.

The unresolved alternatives are concrete: additional leading effective vertices or non-melonic diagrams; a correlated block requiring a different stress-kernel reduction; a non-Hermitian or nonunitary saddle; failure of replica/symmetry-preserving saddle dominance; or a failure to realize the proposed infrared theory at finite rank. The last two can invalidate an approximation without violating unitarity of the original microscopic model. None is settled merely by a positive quartic potential or by the sign of an isolated auxiliary propagator.
