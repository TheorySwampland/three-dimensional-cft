# Ward identity and the tetrahedron metric contact

Status, 2026-11-15: the matched flat scalar gradient does not, by itself, determine the tetrahedron Hessian. The proposed scalar–scalar–stress uniqueness argument would apply to a genuine local scalar correlator with its complete source Ward identities. The tetrahedron gradient is instead a bilocal functional derivative, and a concrete covariant contribution on its principal-symbol domain is invisible to the flat gradient while changing the TT Hessian. The actual regulated diagram must determine this contribution. No value of the physical tetrahedron coefficient, including \(160/(3\pi^4)\), is inferred here.

## Conditional Ward argument

The [common finite-coupling calculation](stress-tetrahedron-common-subtraction.md) fixes
\[
J_Q:=\frac{\delta Q_{\rm x}}{\delta G}
=\frac{48}{\pi^2}K,\qquad K=G\odot D
\]
at separated flat points, with the local extensions retained in the common prescription. Formally, \(G\) has conformal endpoint weight \(1/2\), \(D\) has weight \(2\), and \(J_Q\) has the dual endpoint weight \(5/2\).

If its metric variation were the complete local-scalar three-point function and obeyed
\[
J'_{Q,h}=\frac{48}{\pi^2}K'_h
\]
as a renormalized trace identity, including all contacts and explicit metric counterterms, then
\[
Q_{\rm x}''
=\frac{48}{\pi^2}\operatorname{Tr}(K'G'+KG'')
=\frac{96}{\pi^2}\mathcal F_1''.
\tag{1}
\]
The issue is the premise, not the last algebraic equality.

For a genuine local scalar \(O\) of dimension \(\Delta=5/2\) in \(d=3\), the separated \(\langle TOO\rangle\) structure and coefficient are fixed by the scalar two-point normalization and the Ward identity. This dimension has an ultralocal source anomaly, represented by a degree-two scalar-source counterterm; it does not have the stress-tensor source beta-function contact that first occurs at \(\Delta=d+1\). Thus an unspecified ordinary semilocal ambiguity is not an adequate objection in this particular dimension. These statements follow from [Bzowski–McFadden–Skenderis, arXiv:1805.12100, section 3.2.1, equations (3.60)–(3.70)](https://arxiv.org/html/1805.12100).

However, the dual weight \(5/2\) of an opened self-energy graph does not construct a local operator \(O\) or its local source functional. In particular, a distributional formula for \(J_Q\) on smooth bilocal variations need not determine its renormalized trace on metric variations of the Green operator, which change its leading high-momentum symbol.

## Explicit covariant obstruction

Consider positive elliptic Green operators whose inverse has the conformal-scalar principal symbol. Let \(g[G]\) denote the metric extracted from the quadratic principal symbol of \(G^{-1}\). On this domain, diffeomorphisms and conformal rescalings of \(G\) induce the corresponding transformations of \(g[G]\).

Let \(F_s[g]\) be the renormalized free conformal-scalar determinant, with its flat vacuum constant removed, and define the auxiliary functional
\[
\Delta Q[G]=\lambda F_s[g[G]].
\tag{2}
\]
It has a diffeomorphism- and Weyl-covariant completion: the complete free-scalar determinant itself supplies it. At the flat Green operator, its first variation vanishes because the conformal vacuum has \(\langle T_{\mu\nu}\rangle=0\):
\[
D\Delta Q|_{G_0}=0.
\tag{3}
\]
This holds for every variation in the stated elliptic-symbol domain, not merely for separated endpoint variations. Yet its physical TT Hessian is
\[
\boxed{\Delta Q''_{\rm TT}(q)=-\frac{\lambda|q|^3}{512}.}
\tag{4}
\]
Thus a covariant functional can have zero complete flat first variation and a nonzero metric Hessian.

The contact sector in (4) is explicit. For \(q=Qe_3\), use \(g_{12}=g_{21}=h\). The free metric variation is
\[
G'_h(k+q,k)=\frac{2k_1k_2}{k^2(k+q)^2}h(q).
\]
Define the principal-symbol projection
\[
\mathcal P_h[\delta G](q)=
\frac{15}{2}\lim_{R\to\infty}R^2
\left\langle n_1n_2\,
\delta G(Rn+q,Rn)\right\rangle_{S^2}.
\tag{5}
\]
Since \(\langle n_1^2n_2^2\rangle_{S^2}=1/15\),
\(\mathcal P_h[G'_h]=h\). The quadratic form is therefore
\[
D^2\Delta Q[\delta G_1,\delta G_2]
=-\frac{\lambda}{512}\int_q |q|^3
\mathcal P_h[\delta G_1](q)\mathcal P_h[\delta G_2](-q).
\tag{6}
\]
It vanishes on smoothing kernel variations, which have rapidly decreasing momentum symbols, but not on physical metric variations. It is invisible to the ordinary separated three-point kernel.

The same quadratic metric functional has the gauge-invariant form
\[
\Delta Q^{(2)}
=-\frac{\lambda}{512}
\int C^{(1)}_{ij}(-\partial^2)^{-3/2}C^{(1)}_{ij},
\tag{7}
\]
where \(C^{(1)}\) is the linearized Cotton–York tensor. For the specified TT source,
\(C^{(1)}_{ij}(q)C^{(1)}_{ij}(-q)=Q^6h(q)h(-q)/2\), reproducing (4).

Equation (2) is **not** an allowed local counterterm and is not a demonstrated ambiguity of the already fixed tetrahedron diagram. It is a counterexample to the proposed inference from flat-gradient data and formal covariance alone. Locality and the actual regulator must determine or exclude its coefficient; conformal covariance does not do so.

## Metric completion of a local gradient

There is a simpler illustration of why an explicit metric completion matters. At \(G_0=L_0^{-1}\), the functionals
\[
\mathcal A[G]=-\frac{\lambda}{2}\operatorname{Tr}\log G,
\qquad
\mathcal B[G,g]=-\frac{\lambda}{2}\operatorname{Tr}(L_gG)
\]
have the same flat \(G\)-gradient, \(-\lambda L_0/2\). Along the physical family \(G=L_g^{-1}\), however, \(\mathcal A=\lambda F_s[g]\), whereas \(\mathcal B=-\lambda\operatorname{Tr}I/2\) is local. Their difference has zero flat \(G\)-gradient and retains the free-scalar Hessian.

This does not authorize adding either functional arbitrarily. It shows that the statement “the difference is a local \(L\) kernel” does not fix its metric response unless one also specifies whether \(L_g\) is an explicit source-dependent counterterm or the inverse of the varied bilocal kernel. The local underlying-action wavefunction counterterm has the former completion.

## Actual anomaly datum fixed by the opening

The matched self-energy normalization is
\[
K_{\rm ren}(p)=-\frac4{3\pi^2}p^2
\log\frac{p^2}{\mu^2}
\quad\text{modulo a local multiple of }p^2.
\]
Consequently the tetrahedron opening fixes
\[
J_{Q,\rm ren}(p)=-\frac{64}{\pi^4}p^2
\log\frac{p^2}{\mu^2}+\text{local},
\]
\[
\boxed{\mu\partial_\mu J_{Q,\rm ren}
=\frac{128}{\pi^4}L.}
\tag{8}
\]
This is a concrete local wavefunction anomaly coefficient. It constrains the running local contact and its Ward completion; it does not determine the scale-independent homogeneous metric functional in (6).

The relevant mechanism is already present in the auxiliary calculation. A regulated local wavefunction insertion has the form
\[
W_\epsilon[g]=-\frac{a}{2\epsilon}
\operatorname{Tr}(L_g/\mu^2)^\epsilon.
\tag{9}
\]
After the local pole proportional to \(\operatorname{Tr}I\) is removed, its finite part is \(-aF_s[g]\), with TT Hessian \(+aQ^3/512\). In [the continuum auxiliary response](stress-spectral-auxiliary.md), the actual residue \(a=4/(3\pi^2)\) yields the finite \(Q^3/(384\pi^2)\) correction and restores the known leading stress response. This is an evaluated example of a traced contact contribution surviving even though a separated flat kernel does not display it.

For the tetrahedron, (8) fixes its local RG coefficient, but identifying an analogue of (9) requires the complete common hard-subgraph profile, its metric marks, and the relation between the physical family parameter and the regulator. One cannot replace that calculation by inserting \(128/\pi^4\), or half that number, into a one-parameter trace pole: the regulator exponent and overlapping forests must also match. In fact, the purely local scalar hard region cancels when all its marks are retained, as shown next. No tetrahedron finite trace coefficient is asserted here.

## Matched local self energy

The [adjacent matching calculation](stress-adjacent-matching.md) implements these cancellations with the actual finite-coupling marked cographs. Suppose a hard scalar opening reduces to \(U_{G,\rm hard}=z_uL\). The constant-metric Ward identity requires its first source insertion to be \(z_uL'\), rather than a fixed flat \(p^2\) kernel with no metric variation. Together with the metric seagull this is the local cograph \(\operatorname{Tr}(L_gG_g)\), whose exact mixed Hessian is
\[
\operatorname{Tr}(LG''+2L'G'+L''G)
=[\operatorname{Tr}I]''.
\tag{10}
\]
The right-hand side has no nonlocal TT coefficient. In the normalization of this unit,
\[
[\operatorname{Tr}(LG'')]_{\rm nonlocal}=\frac{Q^3}{128},
\qquad
[\operatorname{Tr}(L'G')]_{\rm nonlocal}=-\frac{Q^3}{256},
\]
while \(L''G\) supplies local terms. Four equivalent scalar openings therefore give \(+z_uQ^3/32\), and the summed crossed marks give \(-z_uQ^3/32\). The finite local wavefunction coefficient cancels. This actual marked hard region does not generate an additional \(F_s\) term.

The analogous constant auxiliary normalization obeys
\[
\operatorname{Tr}(D''H+2D'H'+DH'')
=[\operatorname{Tr}(DH)]''=0
\tag{11}
\]
in the critical kernel algebra. At finite coupling,
\[
\operatorname{Tr}(D_uH)
=\operatorname{Tr}I-\frac1{2u}\operatorname{Tr}D_u.
\]
The second term is proportional to \(\partial_{\log u}\mathcal F_{1,u}\); its nonlocal Hessian vanishes in the already matched critical limit. Hence a constant multiple of \(H\), with all of its induced metric marks, cannot supply the missing finite coefficient either.

These identities are imposed before removing the common ultraviolet regulator and taking the critical limit; they do not authorize replacing a separately continued \(\operatorname{Tr}(LG_\epsilon)\) by \(\operatorname{Tr}I\) inside a pole. The cancellations reduce the actual task to the logarithmic auxiliary opening, its marked endpoint profile, and overlapping regions. The abstract obstruction (2) shows what Ward covariance alone permits; it must not be mistaken for a contribution from either local cograph (10) or (11).

## Remaining Ward test

The proposed shortcut would become valid only after proving both of the following for the actual renormalized graph:

* Its opened kernel obeys the local scalar-source Ward identities, rather than only the formal dual endpoint weights, with the required anomalous contact fixed.
* The difference \(J'_{Q,h}-48K'_h/\pi^2\), together with explicit metric counterterm variations, has zero renormalized pairing with \(G'_h\) in the TT channel.

The second item is precisely where the contribution (6) can survive. The known nonlocal \(Q^3\) logarithm in [the marked opposite-edge cross term](stress-opposite-reference.md) is direct evidence that this pairing requires a common subtraction; separated uniqueness does not carry out that subtraction.

Thus the Ward analysis identifies a specific contact coefficient to be computed, rather than a universal formula for the tetrahedron Hessian. The remaining marked-graph work can target
\[
\left[Q_{\rm x}''-\frac{96}{\pi^2}\mathcal F_1''\right]_{\rm nonlocal}
=\chi\,|q|^3,
\]
with all local scalar and metric counterterms fixed. The available flat-gradient and symmetry data do not establish \(\chi=0\).
