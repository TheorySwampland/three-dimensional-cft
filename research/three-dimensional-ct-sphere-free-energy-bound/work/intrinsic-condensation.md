# Intrinsic exceptional condensation

Status: 2026-11-01, fourth exploration batch. The \(PSU(2)_{-10}\) candidate is substantially more constrained than its original sphere-shift description suggested. The relevant spin TQFT and its free energy can be identified exactly at the gapped Chern–Simons endpoint. Full decoupling at the proposed critical point is not established. A specific punctured-sphere sector and an unspecified scalar-potential deformation are the remaining physical obstacles; no expensive sphere calculation is justified before resolving them. The new deductions below await independent review.

## Category calculation

Let \(C\) be the even-label subcategory of \(SU(2)_{-10}\). Its simple objects have labels \(j=0,2,4,6,8,10\), dimensions

\[
d_j=\frac{\sin[(j+1)\pi/12]}{\sin(\pi/12)},
\]

and spins conjugate to those in positive-level \(SU(2)_{10}\). The object \(f=j=10\) has dimension one, order two, and spin \(-1\). Its double braiding with \(j\) is \((-1)^j\), so it is transparent inside \(C\). The Müger center of \(C\) is precisely \(\mathrm{sVec}=\{1,f\}\); \(C\) is supermodular, not modular as a bosonic category.

The exceptional connected bosonic algebra is

\[
A=0\oplus6,
\qquad d_A=3+\sqrt3.
\]

The \(E_6\) conformal embedding \(SU(2)_{10}\subset\operatorname{Spin}(5)_1\) has local-module branches

\[
\mathbf1\longleftrightarrow0\oplus6,
\qquad \psi\longleftrightarrow4\oplus10,
\qquad \sigma\longleftrightarrow3\oplus7.
\]

Their module dimensions are \(1,1,\sqrt2\). Restricting to the even-label category removes the last branch. Therefore

\[
\boxed{C_A^0\simeq\mathrm{sVec},}
\]

with surviving fermion \(f_A=4\oplus10\). Equivalently,

\[
\operatorname{Dim}C=24+12\sqrt3=2d_A^2,
\qquad \operatorname{Dim}C_A^0=2.
\]

Here \(\operatorname{Dim}\) denotes the sum of squared simple-object dimensions. The presence and spin of \(f_A\), not its total dimension alone, identify the remaining category as \(\mathrm{sVec}\). The exceptional algebra is discussed in [*Internal Levin–Wen models*, arXiv:2309.05755](https://arxiv.org/abs/2309.05755); the proposed critical realization of \(C\) is in [Córdova–García-Sepúlveda–Ohmori, arXiv:2504.03614, §III.1](https://arxiv.org/html/2504.03614).

## Exact topological factor

Consider first the genuinely topological positive-mass endpoint \(G=SU(10)_2\), rather than its putative critical scalar theory. The symmetric-tensor representation \(2\omega_1\) becomes a simple current \(J\) with

\[
J^{10}=1,
\qquad h_{J^n}=\frac{n(10-n)}{10},
\qquad f=J^5,
\qquad h_f=\frac52.
\]

The subcategory \(P_5=\langle J^2\rangle\) is a nondegenerate pointed \(\mathbb Z_5\) category. Indeed

\[
q(J^{2m})=e^{-4\pi i m^2/5}
\]

has nondegenerate associated bilinear pairing. Ordinary modular-category factorization therefore applies at this endpoint:

\[
SU(10)_2\simeq P_5\boxtimes G_0,
\]

where \(G_0\) is a minimal modular extension of \(C\), and \(f\in G_0\). No extrapolation to a bosonic gapless theory is needed for this statement.

Fermionic one-form gauging of \(f\) produces a spin TQFT \(Q_C\) from \(G_0\). Its sphere amplitude is fixed by the gauge measure. On \(S^3\), there is only the trivial two-form background and the fermionic spin kernel equals one, while the higher-gauge measure contributes two. Thus

\[
|Z_{Q_C}(S^3)|=\frac2{\mathcal D_{G_0}}
=\frac2{\mathcal D_{SU(2)_{10}}}
=\frac1{3+\sqrt3}.
\]

Consequently,

\[
\boxed{F(Q_C)=\log(3+\sqrt3).}
\]

The total physical quantum dimensions of the two spin factors are \(\sqrt5\) and \(3+\sqrt3\). Fermionic completion choices may change an invertible spin factor, but do not change this modulus. Condensing \(A\) in \(Q_C\) leaves an invertible spin theory: the bosonic \(E_6\) operation first leaves \(\operatorname{Spin}(5)_{-1}\), and gauging its fermion removes its noninvertible topological order. Its remaining framing phase has zero real \(F\).

The bosonic-shadow/fermionic-condensation construction, including its spin-structure dependence, is developed in [Bhardwaj–Gaiotto–Kapustin, arXiv:1605.01640, §2 and §3.7](https://arxiv.org/abs/1605.01640). The sphere factor above also follows from the inverse ordinary gauging of fermion parity, whose sphere weight is \(1/2\).

## What lifts to a full theory

There is a precise conditional dynamical construction. Start from a regulated anyon-network Hamiltonian in which every dynamical charge and every interaction intertwiner belongs to the pointed subcategory \(P=\langle J\rangle\). Since

\[
J=fJ^6,
\qquad h_{J^6}=\frac25\pmod1,
\]

fermionizing \(f\) makes the \(Q_C\) component of the matter charge a local physical fermion, leaving an order-five pointed charge. The topological conformal-block spaces factor on every closed spatial surface, including their marked-point data. If all Hamiltonian vertices act only on this residual charged sector, the resulting operator has the form

\[
\mathcal H_{X_f}(\Sigma)
\cong\mathcal H_{Q_C}(\Sigma)\otimes\mathcal H_Y(\Sigma),
\qquad H_{X_f}=1\otimes H_Y.
\]

The same factorization of local transfer maps makes the path integrals compatible with sewing. In that restricted construction,

\[
X_f\simeq Q_C\otimes Y
\]

as a full spin theory, and exceptional condensation removes only the identified topological factor, up to an invertible spin theory.

The required restriction is not proved for the microscopic relativistic theory \(SU(10)_2+\Phi_{\mathrm{sym}}\). In particular, categorical factorization of its gapped endpoint does not establish that every finite-energy critical sector and every contact interaction is captured by the restricted network. The primary proposal explicitly introduces additional sectors to model microscopic Chern–Simons matter and assumes their irrelevance for the transition in §II.2.2; its general gapless-decoupling discussion in §II.6 is an expectation.

## Concrete endpoint obstruction

The missing microscopic information has a simple operator manifestation. Classically,

\[
\operatorname{Sym}^2\mathbf{10}\otimes
\overline{\operatorname{Sym}^2\mathbf{10}}
\supset\mathbf{99},
\]

and the gauge-covariant adjoint bilinear

\[
\mathcal O^i{}_j
=\Phi^{ik}\Phi^\dagger_{jk}
-\frac{\delta^i{}_j}{10}\Phi^{\ell k}\Phi^\dagger_{\ell k}
\]

can be attached to an adjoint Wilson-line endpoint. It is not a gauge-invariant local operator by itself; the relevant datum is the Hilbert space on a sphere punctured by that line.

In the semisimplified topological category, by contrast,

\[
J\otimes J^{-1}=\mathbf1.
\]

The adjoint channel has disappeared even though the adjoint representation itself is integrable at level two. Its topological data are

\[
h_{\mathrm{adj}}=\frac{10}{12}=\frac56,
\qquad d_{\mathrm{adj}}=1+\sqrt3,
\]

matching \(j=2\) in \(PSU(2)_{-10}\). A decoupled \(Q_C\) factor would have

\[
\mathcal H_{Q_C}(S^2;j=2)
=\operatorname{Hom}(\mathbf1,j=2)=0.
\]

Thus the proposed critical factorization must establish that the corresponding microscopic endpoint sector has no surviving finite-dimension infrared state, or demonstrate that the actual emergent topological line differs from this naive flowed Wilson line. The calculation does not assume the endpoint survives; it identifies a necessary spectral/sewing condition whose truth is unknown.

A formal relativistic worldline expansion does not settle it. Replacing classical scalar contact intertwiners by their semisimplified Chern–Simons images requires control of regulator removal, contact renormalization, and precisely these endpoint sectors. The nonrelativistic or restricted-network replacement has already removed the adjoint channel and therefore cannot prove its disappearance at a massless interacting fixed point.

## Fermionization without factorization

Some useful normalization information needs no full decoupling theorem. Suppose the bosonic critical theory \(X\), its topological algebra \(A\), and its compatible fermionic one-form gauging are all actually supplied. Since \(f\) centralizes \(A\) and is not condensed by \(A\), the two operations commute, with the surviving fermion denoted \(f_A\):

\[
R:=(X/A)_{f_A}\simeq(X_f)/\bar A.
\]

The induced algebra \(\bar A\) has the same dimension \(d_A\). The corresponding sphere shifts are

\[
\begin{array}{c|c|c}
\text{Theory}&F&C_T\\ \hline
X_f&F(X)-\log2&C_T(X)\\
X/A&F(X)-\log d_A&C_T(X)\\
R&F(X)-\log(2d_A)&C_T(X).
\end{array}
\]

These identities use a compatible spin kernel and the same normalized condensation data throughout. The first and last entries cannot be obtained by declaring the hemisphere state to have unit norm.

Equivalently, \(X/A\) is the bosonic shadow of \(R\), with

\[
\boxed{D(X/A)=D(R)+\log2.}
\]

Under standard unitary fermionization, a unique bosonic conformal vacuum remains unique: the unchanged even sector retains its one vacuum, while the new odd local sector obeys fermionic spin-statistics and cannot contain a dimension-zero state. If the full gauging construction is not available, this admissibility conclusion must not be inferred from a fusion table alone.

Therefore any negative gap in this particular bosonic exceptional quotient would imply a stronger negative gap \(D(R)<-\log2\) in a spin CFT. This is a genuine reduction of the candidate, but not an affirmative proof of the bound: \(R\) has not been identified with a covered theory, and its \(F,C_T\) remain unknown. Even the stronger hypothetical factorization \(X_f=Q_C\otimes Y\) would identify \(R\) only up to an invertible spin factor; it would not by itself determine the sign of \(D(Y)\).

## Pointed candidate and phase check

The pointed data suggest a tempting residual description. The spin of \(J^a\) is

\[
h_{J^a}=a-\frac{a^2}{10}\equiv-\frac{a^2}{10}\pmod1,
\]

which agrees with charge-\(a\) Wilson lines of spin \(U(1)_{-5}\), retaining its local charge-five fermion. Its sphere free energy \(\tfrac12\log5\) agrees with the residual positive-mass endpoint above. This motivates investigating an Abelian charged-scalar description, but a quadratic-form match does not establish its interactions or its relevant deformations.

There is already a useful obstruction to the simplest proposed duality \(R=U(1)_{-5}+\text{one unit-charge complex scalar}\), if the ordinary scalar mass is supposed to match the source's Higgs transition. Retain, for this test, the source's assumed negative-mass endpoint \(SO(10)_4\) and the hypothesis that the condensations commute with that flow. Its total quantum dimension is

\[
\mathcal D_{SO(10)_4}
=\frac{\mathcal D_{SU(2)_{10}}^2}{2}
=2(3+\sqrt3)^2.
\]

This follows, for example, from the conformal-embedding condensation in §III.1.2 of the primary source: \((SO(10)_4\times SU(2)_{10})/\mathcal D_{10}=Sp(20)_1\), with \(d(\mathcal D_{10})=\mathcal D_{SU(2)_{10}}^2/2\) and \(\mathcal D_{Sp(20)_1}=\mathcal D_{SU(2)_{10}}\).

After the exceptional and fermionic condensations, the residual negative-mass phase must therefore have

\[
\mathcal D_{R,-}
=\frac{\mathcal D_{SO(10)_4}}{2d_A}
=3+\sqrt3>1,
\]

whereas its positive-mass phase has \(\mathcal D_{R,+}=\sqrt5\). An ordinary unit-charge scalar fully Higgses \(U(1)_{-5}\), leaving an invertible negative-mass phase with total dimension one. These endpoints do not match. An extra sector, a different relevant-deformation map, or a failure of the assumed \(SO(10)_4\) flow would be required. Thus the simple Abelian scalar Lagrangian is not justified by the pointed data alone, even conditionally on the existing mass-flow diagram.

## Scalar potential and existence

The notation \(SU(10)_2+\Phi_{\mathrm{sym}}\) does not specify a unique conformal branch. The scalar is a complex symmetric \(10\times10\) matrix. The usual quartic potential is

\[
V=m^2\operatorname{tr}(\Phi^\dagger\Phi)
+u[\operatorname{tr}(\Phi^\dagger\Phi)]^2
+v\operatorname{tr}[(\Phi^\dagger\Phi)^2].
\]

For \(v>0\) and \(u+v/10>0\), the negative-mass minimum has equal singular values and can be written \(\Phi=\rho e^{i\theta}\mathbf1\), modulo gauge transformations. It Higgses the gauge group to \(SO(10)\). However, this potential has an exact continuous phase symmetry \(\Phi\mapsto e^{i\alpha}\Phi\), and \(\det\Phi\) is a gauge-invariant order parameter. The phase mode is not removed by the traceless \(SU(10)\) gauge field. Consequently this potential gives a Goldstone mode in addition to the \(SO(10)_4\) topological sector, rather than the pure TQFT endpoint used in the proposed transition diagram.

A deformation \(\kappa\det\Phi+\bar\kappa\det\Phi^\dagger\) can fix the phase; stabilizing higher-order terms may also be needed. It is degree ten and has Gaussian engineering dimension five in three dimensions. Its coupling is therefore irrelevant at the Gaussian point. Its scaling dimension at the proposed strongly coupled level-two fixed point is not known here. It could be relevant there or dangerously irrelevant; neither possibility establishes the assumed pure-TQFT relevant flow without further information.

The source itself allows first-order transitions and explicitly assumes that the desired potential flows remain relevant and commute with the flow to the critical point. No controlled fixed-point construction, stability result, or exclusion theorem for this particular \(SU(10)_2\) scalar model was located. The potential observation is a concrete missing specification, not a proof that no admissible fixed point exists.

## Continuation decision

The bosonic parent cannot currently be declared a product with a decoupled TQFT. The gapped spin factor, its exact normalization, and the restricted-network factorization are established; the full critical factorization requires information about an explicit endpoint sector that the available construction does not control.

The next useful datum is either a derivation of the infrared one-adjoint-puncture Hilbert space, or an explicit conformal branch and scalar potential for which the proposed topological lines and mass flows are known to survive. An independently established duality identifying the residual spin theory \(R\) would also resolve the search direction. Until then, the exceptional quotient remains conditional and is a lower-priority candidate than a fully defined CFT with computable observables.
