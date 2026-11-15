# Local monopole deformation and exceptional lines

Status, 2026-11-15: there is a conditional local-line compatibility result. If the charge-five scalar monopole is a genuine finite-dimension bulk operator of a CFT that actually contains the proposed topological line category, it cannot explicitly break that one-form symmetry by being added as a local deformation. The same operator can pass through the specified exceptional condensation. The unresolved question is whether the operator and the full critical topological category coexist in the first place; ultraviolet dressing and a massive-phase category do not establish that coexistence.

## Hypothesis

Let \(X\) be a full local unitary three-dimensional CFT with the one-dimensional dimension-zero local-operator space required by the research input. Assume that it contains genuine framed topological lines and topological junctions realizing

\[
\mathcal C=PSU(2)_{-10},\qquad A=0\oplus6,
\]

and that the normalized bosonic condensation by \(A\) exists with compatible sewing data. These are hypotheses about defects of the critical theory, not just the fusion category of a neighboring gapped phase.

Assume also that the ultraviolet charge-five dressing identified in [the monopole note](intrinsic-monopole-dressing.md) has a nonzero finite-dimension infrared image \(\mathcal M_5\) that is a genuine scalar bulk point operator. In particular, its definition does not require an observable ray, line, or surface extending from the insertion. This is stronger than cancellation of a Cartan charge in a regulated mode calculation.

## A topological line cannot link a bulk point

Let \(L_a(C)\) be a zero-framed contractible unknot, with categorical dimension \(d_a\), in a correlator of genuine bulk local operators at finitely many distinct points. In three dimensions a closed loop has no linking number with an isolated point: \(\pi_1(\mathbb R^3\setminus\{p\})=0\). The unknot can be moved into a small ball containing no insertion and shrunk there without changing its framing. Its short-distance limit is a dimension-zero bulk operator. Uniqueness of the identity therefore gives

\[
\boxed{
\left\langle L_a(C)\prod_i\mathcal O_i(x_i)\right\rangle_X
=d_a\left\langle\prod_i\mathcal O_i(x_i)\right\rangle_X.
}
\tag{1}
\]

This is not the action of a zero-form symmetry line in two dimensions, where a point can obstruct moving the line. Noninvertibility changes the loop coefficient from a group phase to \(d_a\); it does not change the dimension of the linking problem.

The same reasoning applies to a compact closed network of topological lines and topological junctions in a ball. Keeping its internal linking and framing fixed, its shrinking limit is its topological evaluation times the identity. On \(S^3\), a finite such network can be moved away from any finite collection of genuine point insertions before shrinking it. This is a local statement; it does not assert that all networks on a manifold with nontrivial cycles evaluate to constants independent of global states.

The general fact that one-form symmetries do not act on bulk local operators is discussed in [Córdova–Koren, arXiv:2212.13193, Section 2](https://arxiv.org/abs/2212.13193). The same blindness to local operators is used explicitly for noninvertible topological lines in [Córdova–García-Sepúlveda–Ohmori, arXiv:2504.03614, Section II.4](https://arxiv.org/html/2504.03614#S2.SS4). Equation (1) gives the required geometric argument for the present setting without assuming modular factorization.

## Local perturbation

Consider a Hermitian deformation

\[
\delta S=\int d^3x\sqrt g\,
\left[\lambda(x)\mathcal M_5(x)+\bar\lambda(x)\mathcal M_5^\dagger(x)\right].
\]

At separated insertion points, every coefficient in its conformal-perturbation expansion obeys (1) and the corresponding line-network identities. The operator's nonzero charge under the ordinary phase symmetry is immaterial to this one-form argument. It can break that zero-form symmetry while preserving the topological lines.

For a deformation actually defined in the same local theory, use local counterterms compatible with these identities. Bulk collision counterterms are again genuine bulk local operators. The topological representatives may require a corresponding renormalized definition, but no charge of \(\mathcal M_5\) under the one-form category is available to generate an explicit symmetry-breaking term. This is the precise local-operator sense in which the deformation preserves the category.

The assertion is conditional on the existence of the renormalized deformation. It does not prove a desired infrared endpoint, continuity of a transition, or that every line remains distinct and faithful in the eventual infrared description. Nor does the perturbation series by itself establish convergence at a finite coupling.

## Passing through condensation

Write the supplied condensation operation as a normalized sum of \(A\)-line networks. Each network is insensitive to the locations of genuine point insertions, by the preceding argument. On \(S^3\), the same factor that multiplies the empty amplitude therefore multiplies correlators of operators inherited from \(X\). With the sphere normalization already used for this candidate,

\[
Z_{X/A}(S^3)=d_A Z_X(S^3),\qquad d_A=3+\sqrt3,
\]

one obtains for the inherited local operators

\[
\boxed{
Z_{X/A}\left[S^3;\prod_i\overline{\mathcal O}_i(x_i)\right]
=d_A\,Z_X\left[S^3;\prod_i\mathcal O_i(x_i)\right].
}
\tag{2}
\]

The bar denotes the operator induced by condensation, not complex conjugation. Consequently normalized sphere correlators, local dimensions, and untwisted local OPE data are unchanged. In particular, a nonzero two-point norm of \(\mathcal M_5\) remains nonzero after this operation. Condensation may add other local sectors; equation (2) does not classify those sectors or prove the quotient's unique-vacuum condition.

Expanding the same local perturbation on the two sides proves coefficient by coefficient that condensation commutes with the deformation of the inherited local sector. Where both regulated constructions and their matched renormalized limits exist, this is the corresponding full-operation statement. It supplies no constant-factor formula on arbitrary higher-topology manifolds and no new proof that a merely proposed algebra has a full gapless realization.

Thus, if \(\mathcal M_5\) and \(A\) are genuinely present in \(X\), incompatibility of their one-form quantum numbers is not an additional obstruction. The sphere shift remains the already fixed \(-\log d_A\); its value is not adjustable by the deformation.

## The full SU10 Dirac-string check

There is also a microscopic consistency check before taking the critical limit. The allowed flux

\[
m=(1,1,-1,-1,0^6)
\]

lies in the coroot lattice of full \(SU(10)\). For every genuine Wilson representation with weight \(\nu\), moving a Dirac string changes the putative Wilson phase by

\[
\exp\bigl(2\pi i\langle\nu,m\rangle\bigr)=1,
\]

because the weight–coroot pairing is integral. The compact-centralizer character cancellation proved in the monopole note also removes the Chern–Simons gauge charge. Hence neither an observable Dirac string nor an uncanceled Wilson ray is required by those ultraviolet quantum numbers.

This calculation concerns Dirac-string invisibility. It is not an evaluation of a non-Abelian Chern–Simons Hopf-link invariant and does not prove that a massive Wilson line remains topological at criticality. In particular, the same integral pairing holds for all full-\(SU(10)\) Wilson representations, so it cannot distinguish which of them survive as topological defects.

## Endpoint exception and actual missing datum

A point at the end of a specified line is a defect endpoint operator, not a genuine bulk point operator of the kind used in (1). A topological loop can link the attached line, and the resulting monodromy can be nontrivial. Similarly, a disorder insertion that requires a physically observable ray or surface is outside the hypothesis. The adjective “monopole” alone does not decide which case applies.

The nine-mode calculation proves that the full-\(SU(10)\) charge-five insertion passes the explicit ultraviolet gauge and spin tests. It does not show that its strong-coupling limit is a finite-dimension genuine local operator. Conversely, a category inferred from a massive phase is not yet a topological category of the complete critical theory, including all its disorder sectors. If a future dynamical calculation finds nontrivial line linkage with the proposed \(\mathcal M_5\), at least one of these identifications has failed: the infrared insertion is not a genuine bulk point, the proposed line is not topological in that sector, or the ultraviolet-to-infrared identification is incomplete.

The relevant uncertainty is therefore the coexistence and identification of the actual critical operator and lines. Conditional on that coexistence, locality already supplies compatibility with the exceptional condensation. Nothing here determines \(\Delta(\mathcal M_5)\), the sign of its RG eigenvalue, the existence of the critical theory, or the target sphere-bound gap.
