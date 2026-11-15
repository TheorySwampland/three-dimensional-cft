# Charge five monopole and the minimal Abelian dual

Status, 2026-11-15: the allowed charge-five scalar gives a new conditional test of the proposed residual spin theory. In \(U(1)_{-5}\) coupled only to one unit-charge bosonic scalar, every operator of odd topological charge has half-integer spin. Thus a surviving bosonic charge-five operator of the non-Abelian candidate is incompatible with the simplest Abelian identification if the faithful phase current maps to the primitive topological current. This test does not use the uncertain negative-mass phase diagram. It also does not prove that the non-Abelian monopole survives at the critical point.

## The local operator to be matched

The [dressing calculation](intrinsic-monopole-dressing.md) constructs allowed \(Q=5,J=0\) quantum numbers in the full \(SU(10)_2\) theory, with \(Q(\Phi)=1\). Its genuine infrared existence remains a hypothesis. The scalar's center charge is two, so the order-five subgroup of phase rotations is a gauge transformation. In the corresponding faithful phase normalization,

\[
q_B(\Phi)=\frac15,\qquad q_B(\mathcal M_5)=1,
\qquad q_B(\det\Phi)=2.
\]

Suppose that \(\mathcal M_5\) has a nonzero finite-dimension scalar image in the critical theory \(X\), and that the specified exceptional condensation and compatible fermionic gauging actually exist. The [local-line argument](intrinsic-local-deformation.md) shows that the operator passes through the bosonic condensation as an inherited local operator with the same spin and correlators. Under fermionization, original bosonic bulk local operators belong to the even local sector. Therefore the residual spin theory

\[
R=(X/A)_{f_A}
\]

would contain a bosonic scalar inherited from \(\mathcal M_5\). If these operations preserve the specified ordinary phase background, it retains charge \(q_B=1\).

This charge-preservation condition must be included when comparing complete theories with backgrounds. A different extension or covering of the global symmetry is additional data, not something determined by the sphere amplitude or a pointed quadratic form.

## Abelian spin selection rule

Consider the proposed minimal description

\[
Y=U(1)_{-5}+\text{one bosonic scalar of gauge charge }1,
\]

with no additional gapless matter and the standard compact \(U(1)\) flux lattice. Write

\[
q=\frac1{2\pi}\int_{S^2}da\in\mathbb Z
\]

for the topological charge. Let \(p\) and \(r\) count positively and negatively charged scalar modes in a dressing. Gauss law is

\[
-5q+p-r=0,
\qquad p-r=5q.
\]

Every scalar harmonic in this flux has

\[
j=|q|/2+\ell,\qquad\ell\in\mathbb Z_{\geq0}.
\]

Consequently the central element of the spatial rotation group acts on the entire dressing by

\[
(-1)^{2J}=(-1)^{(p+r)|q|}
=(-1)^{(p-r)q}
=(-1)^{5q^2}
=(-1)^q.
\]

Thus

\[
\boxed{q\text{ odd}\quad\Longrightarrow\quad J\in\mathbb Z+\frac12.}
\tag{1}
\]

Adding neutral scalar–antiscalar pairs, higher harmonics, integer-spin derivatives, or neutral gauge-field operators cannot change this parity. The statement concerns all possible rotation representations in the given scalar-mode sector, not merely the lowest harmonic. Equivalently, the theory has the familiar local spin–charge relation \((-1)^F=(-1)^{Q_{\rm top}}\). The harmonic derivation uses the same bare-monopole and Gauss-law conventions explained in [Assel, arXiv:1811.11111v2, Sections 1–2](https://arxiv.org/html/1811.11111v2); no separate statistical spin is added to the result.

For example, the charge-one monopole needs net five scalars. Its simplest dressing uses five \(j=1/2\) modes, whose symmetric product has spin \(5/2\). More complicated dressings can produce other half-integer spins, but never a scalar. This obstruction is independent of the value of the interacting scaling dimension.

## Faithful current matching

The pointed correspondence that motivated the Abelian candidate identifies the symmetric-tensor anyon \(J\) with the charge-one Wilson line of \(U(1)_{-5}\), up to charge conjugation and the already specified spin conventions. The usual background implementation uses a primitive BF coupling

\[
\frac{t}{2\pi}\int B\wedge da,\qquad t=\pm1.
\]

It gives the Wilson line fractional phase charge of magnitude \(1/5\), and maps unit topological charge to faithful phase charge of magnitude one. Under this identification the inherited \(\mathcal M_5\) would have \(|q|=1\) in \(Y\), while remaining a bosonic scalar. Equation (1) forbids that combination.

Therefore the following three claims cannot all hold:

1. The non-Abelian charge-five dressing survives as a nonzero finite-dimension genuine scalar \(\mathcal M_5\).
2. The exceptional condensation and fermionization preserve its inherited local sector and the specified faithful ordinary phase symmetry.
3. The residual full spin theory is the minimal one-scalar \(U(1)_{-5}\) theory with primitive current identification.

This is a local-operator obstruction to the third claim under the first two hypotheses. It is independent of the separate mismatch of gapped mass-deformation endpoints in [the original intrinsic-condensation note](intrinsic-condensation.md).

Stacking an invertible spin TQFT changes framing data but does not supply a finite-dimension charged spinor that could repair the mismatch. In the conformal setting its local sector has only the identity. Adding an actual gapless fermion or another dynamical sector would instead change the proposed dual theory and could alter the selection rule. Likewise, replacing the primitive current by a nonprimitive one or specifying a different spin/global-symmetry extension requires an explicit full-theory map; a match of fractional anyon charges alone does not establish it.

## Consequence

The test does not exclude the non-Abelian candidate or establish a violation of the sphere bound. The allowed ultraviolet scalar sector may fail to survive at the putative critical point, and the proposed topological algebra may fail in the full disorder spectrum. Alternatively, the residual theory may be more complicated than one Abelian gauge field and one scalar.

What changes is the next dynamical observable: a finite-dimension bosonic state of unit faithful phase charge in \(R\) would rule out the minimal Abelian description with the stated current map, without computing \(F\), \(C_T\), or a Higgs-phase flow. Determining that state's existence is still necessary. The new derivation awaits independent review.
