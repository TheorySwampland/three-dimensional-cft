# Intrinsic candidate and the critical endpoint sector

Status, 2026-11-15: a focused dynamical continuation has not supplied the missing conformal fixed point or punctured-sphere spectrum for \(SU(10)_2\) with one symmetric scalar. A recent primary source clarifies the role of continuous symmetry and additional light modes in a nearby family. The explicit scalar completion now also exposes the mass scale of a Higgs fluctuation that couples to the disputed adjoint endpoint. These results sharpen the required dynamical calculation; they do not establish or exclude the proposed CFT.

## New source and its scope

The original proposal now has a published version, [Córdova–García-Sepúlveda–Ohmori, *Physical Review D* **114**, 025020 (2026)](https://journals.aps.org/prd/abstract/10.1103/2m5x-x5dd). Its original [Hamiltonian discussion, Section II.2.2](https://arxiv.org/html/2504.03614#S2.SS2.SSS2), makes the relevant dynamical restriction explicit: the restricted coset construction omits some microscopic Wilson-line endpoint sectors; additional sectors carrying Higgs-phase lines are introduced to restore them, and their irrelevance to the transition is assumed. No critical energy for the one-adjoint-puncture sector is supplied there.

A newer paper by one of the same authors, [García-Sepúlveda–Lu, arXiv:2610.00452v1](https://arxiv.org/html/2610.00452v1), analyzes \(SU(N)_1\) with a symmetric scalar. It explicitly keeps the determinant order parameter and spontaneous continuous-symmetry breaking in the Higgs regime. The scalar representation is nonintegrable at level one, and its proposed adjoint-screening identification is heuristic. The paper also leaves the order of the transition and possible intermediate phases undetermined, and warns that additional light modes may break candidate topological lines. These are useful nearby dynamical qualifications, not a duality or fixed-point construction for the level-two, rank-ten candidate.

Thus neither replacing the preprint citation by its journal publication nor importing the newer level-one construction resolves the exceptional-condensation test. The latter changes both the Chern–Simons level and the integrability of the microscopic scalar representation.

## Specified scalar completion

The [potential continuation](intrinsic-potential-search.md) supplies three concrete results independent of categorical factorization:

* Every phase-breaking polynomial of one \(SU(10)\) symmetric scalar has degree at least ten, including mixed scalar/conjugate terms.
* A stabilized determinant potential can select a single gauge-inequivalent \(SO(10)\) Higgs vacuum. The apparent ten phase minima are gauge equivalent.
* For the classical equal-singular-value branch, the determinant-induced phase mass is \(m_\theta^2=10\kappa\rho^8\).

The same note evaluates the available ungauged small-\(\epsilon\) renormalization-group comparison. Its lack of a stable \(N=10\) quartic fixed point in that expansion does not control the three-dimensional, level-two gauge theory. In particular, it is not an admissibility exclusion.

## Adjoint endpoint channel in the Higgs regime

There is an additional physical fluctuation scale in the specified completion. Use the potential from the linked note,

\[
V=m^2\operatorname{tr}X+\lambda(\operatorname{tr}X)^2
+v\left[\operatorname{tr}X^2-\frac1N(\operatorname{tr}X)^2\right]
+\eta(\operatorname{tr}X)^N
-\kappa(\det\Phi+\det\Phi^\dagger),
\qquad X=\Phi^\dagger\Phi,
\]

with positive \(\lambda,v,\eta,\kappa\) and an equal-singular-value minimum \(\Phi=\rho\mathbf1\). Expand a real symmetric traceless fluctuation,

\[
\Phi=\rho\mathbf1+S,\qquad S=S^T=S^*,\qquad\operatorname{tr}S=0.
\]

The imaginary symmetric traceless fluctuation lies along the broken \(SU(N)/SO(N)\) gauge orbit and is eaten. The real field \(S\) instead transforms in the symmetric traceless representation of the unbroken \(SO(N)\). At \(N=10\) it has dimension 54.

To quadratic order,

\[
\operatorname{tr}X=N\rho^2+\operatorname{tr}S^2,
\qquad
\operatorname{tr}X^2=N\rho^4+6\rho^2\operatorname{tr}S^2,
\]

\[
\det(\rho\mathbf1+S)=\rho^N-\frac12\rho^{N-2}\operatorname{tr}S^2+O(S^3).
\]

The radial stationary equation is

\[
m^2+2\lambda N\rho^2+\eta N^N\rho^{2N-2}-\kappa\rho^{N-2}=0.
\]

Using it in the quadratic potential gives

\[
V^{(2)}=(4v\rho^2+2\kappa\rho^{N-2})\operatorname{tr}S^2.
\]

With \(\operatorname{tr}T_AT_B=\delta_{AB}/2\), the kinetic term is canonical for \(S=S_AT_A\), and therefore

\[
\boxed{m_S^2=4v\rho^2+2\kappa\rho^{N-2},
\qquad m_S^2=4v\rho^2+2\kappa\rho^8\quad(N=10).}
\]

The adjoint covariant bilinear singled out in [the original endpoint obstruction](intrinsic-condensation.md) has the expansion

\[
\mathcal O=\Phi\Phi^\dagger-\frac1N\operatorname{tr}(\Phi\Phi^\dagger)\mathbf1
=2\rho S+O(S^2).
\]

This is consistent with the restriction of the \(SU(10)\) adjoint to \(SO(10)\), \(\mathbf{99}=\mathbf{45}\oplus\mathbf{54}\). The 54 channel is a real propagating Higgs fluctuation before taking the strict topological infrared limit. It can appear at the end of the corresponding unbroken-gauge Wilson line; it is not by itself a gauge-invariant local state.

At fixed classical couplings and small \(\rho\), the phase mode has \(m_\theta\propto\rho^4\), while \(m_S\propto\rho\). Both scales collapse as the classical Higgs branch approaches its origin, with parametrically different rates. Consequently, integrating these sectors out in a fixed massive phase does not give a uniform argument for their absence at a critical point. The vanishing overlap factor \(2\rho\) in the displayed bilinear also does not prove disappearance of a normalized critical endpoint state.

These are tree-level Higgs-branch statements, not quantum critical exponents or pole masses at Chern–Simons level two. Strong renormalization could change the flow, and the transition could be first order. The calculation identifies the degree of freedom whose decoupling would need to be demonstrated rather than inferred from the gapped category.

## Consequence for the sphere-bound search

The existing topological sphere shift \(\log(3+\sqrt3)\) remains conditional on a genuine critical realization of the exceptional algebra. The new potential data remove an artificial discrete-vacuum objection but do not supply that realization. No primary source located in this focused continuation gives the determinant scaling dimension, the infrared adjoint-line endpoint spectrum, or a dual full CFT with computable \(F\) and \(C_T\).

The next decisive calculation is therefore dynamical: determine the fate of the 54 endpoint channel and of \(\det\Phi\) in a specified critical branch, or identify a duality that fixes both. A gapped conformal-embedding identity, a scalar's nonrelativistic anyon label, or a semiclassical pure-TQFT phase diagram cannot substitute for those data. The intrinsic proposal remains a conditional candidate and supplies no counterexample to the universal bound.

A subsequent [disorder-operator continuation](intrinsic-monopole-dressing.md) supplies one new option for phase breaking: full-\(SU(10)\) cocharacters and level-two Gauss law permit a \(Q=5,J=0\) monopole dressing with nine scalar modes. Its compact-centralizer and Bose-symmetry checks are explicit. Whether this sector survives as a finite-dimension critical operator and whether it is relevant remain dynamical questions. The [local-line result](intrinsic-local-deformation.md) shows that, conditional on coexistence as a genuine point operator and genuine critical topological lines, locality already supplies compatibility of its deformation with the exceptional condensation.
