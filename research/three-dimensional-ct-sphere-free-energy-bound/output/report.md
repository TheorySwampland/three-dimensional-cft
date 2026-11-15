# Stress tensor and sphere free energy bound

Research status, 2026-11-15: **paused at Owner's request; unresolved**. This batch reached its compute budget. The [resume checkpoint](checkpoint.md) records the current state, completed results, provisional continuation, remaining gaps, and shutdown state. The last full batch proves the bound for arbitrary-length balanced rank-two chains and anchored rank-two cycles by a certified positive transfer contraction. Its leading melonic comparison covers scalar cubic/quartic/quintic and Yukawa networks, with additional sign-independent and Hermitian-weight results. A finite handlebody sewing construction supplies an absolute nonround-sphere amplitude controlled by thermal traces. Critical scalar QED has a matched asymptotic gap and sphere/current relation, with source dependencies and finite-flavor gaps retained. Further results constrain weak compact statistics and the intrinsic candidate's proposed dual, while marked finite-coupling stress calculations remove two complete local matching classes. The short continuation's additional Abelian Chern–Simons bound and partial research directions are indexed in the checkpoint. Neither a universal proof nor an admissible counterexample has been obtained. The new derivations retain their review and physical-scope qualifications; no claim of literature novelty is made.

## Target

The target remains the full proposition in [Physics Atlas 107](../input/107-three-dimensional-ct-sphere-free-energy-bound.md): for every admissible full, local, unitary three-dimensional CFT,

\[
D(\mathcal T):=F(\mathcal T)-k_sC_T(\mathcal T)\geq0,
\qquad
k_s=\frac{4\pi^2\log2-6\zeta(3)}3.
\]

The sphere observable is \(-\log|Z^{\mathrm{ren}}(S^3)|\), with its full global normalization and all topological factors. Direct sums, independent sphere rescalings, and nonlocal theories without a local stress tensor do not supply admissible counterexamples.

## Analytic result

For ungauged polynomial \(\mathcal N=2\) Wess–Zumino SCFTs described by the standard chiral localization formula with physical charges \(r_i\in[1/2,1]\),

\[
\boxed{F\geq\frac{4\pi^2\log2}{3}C_T
=(k_s+2\zeta(3))C_T.}
\]

Free chiral multiplets saturate this stronger bound. The proof establishes a pointwise one-chiral inequality \(f(r)\geq(\log4)\tau_{RR}(r)\), using exact series coefficients and concavity; additivity then supplies the model-wide inequality. The charge range follows from chiral unitarity and superpotential marginality in the usual polynomial description after massive fields are removed and free fields retained. This is a theorem within the stated localization framework, not a statement about all supersymmetric theories. The complete derivation, normalization, and source are in [the Wess–Zumino note](../work/wess-zumino.md); [the companion program](../work/wess-zumino.py) provides numerical illustrations without serving as the proof.

The target also holds throughout the \(\mathcal N=5\) family denoted \(SU(2)_k^{\frac12\oplus\frac12}\), for every integer \(|k|\geq2\), with the full global form and localization normalization specified in the source. For positive \(k\), its exact sphere value and an analytic stress bound are

\[
F_k=-\log\left[\sqrt{\frac2k}\sin\frac\pi{4k}\right],
\qquad C_{T,k}\leq\frac3{8\pi k\sin(\pi/(4k))}.
\]

These imply the target for \(k\geq3\). An exact Mordell integral supplies \(C_{T,2}=3/\pi^2-3(1+\sqrt2)/\pi^3\), proving the remaining level. Parity supplies negative levels. The argument also covers two specified low-level quotient theories through published dualities; it does not cover all Class R theories. See [the computable-family derivation](../work/computable-family.md) and [its calculation](../work/rank-zero.py).

## Abelian gauge family

For the standard \(\mathcal N=4\), \(U(1)^r\) Yang–Mills family with \(n\) hypermultiplets, an arbitrary full-rank integer charge matrix, and no Chern–Simons or BF coupling, the second batch gives

\[
\boxed{F\geq\frac{4\pi^4\log2}{3(\pi^2+2)}C_T
=7.58450852329\ldots\,C_T>k_sC_T\quad(C_T>0).}
\]

The proof uses the positive localization measure to obtain \(F\geq n\log2\). A dilation identity bounds the stress insertion in rank \(r\); Fourier transformation gives the complementary rank \(n-r\) bound. Both the hyperbolic-secant determinant and its stress insertion are Fourier invariant, so the argument equates the stress responses directly. The integer lattice factor is retained: a nonprimitive charge embedding shifts \(F\) upward by \(\log d\), with \(d\) the greatest common divisor of its maximal minors.

This proves a uniform gap of at least \(0.0792506413\ldots n\) in this localization framework. The [Abelian derivation](../work/abelian-localization.md) states the infrared and global-normalization assumptions and provides the complete Fourier and lattice argument. The [companion calculation](../work/abelian-localization.py) illustrates it for several charge vectors.

## Classical gauge family

The sixth batch extends the positive localization method to good \(\mathcal N=4\) fundamental SQCD. With \(M\) full defining-representation hypermultiplets, no Chern–Simons or BF coupling, zero masses and FI parameters, and the full group normalization specified in the corresponding notes, the analytic result is

\[
\boxed{
F\geq\frac{4\pi^4\log2}{3(\pi^2+2)}C_T
=7.58450852329\ldots\,C_T>k_sC_T.
}
\]

The covered ranges are:

| Gauge group | Flavor range |
| --- | --- |
| \(U(N)\) | \(M\geq2N\) |
| \(SU(N)\), \(N\geq2\) | \(M\geq2N-1\) |
| \(SO(2n)\) | \(M\geq2n-1\) |
| \(SO(2n+1)\) | \(M\geq2n\) |
| \(USp(2n)\) | \(M\geq2n+1\) |

A dilation identity cancels the unbounded root terms in the stress insertion. Selberg integrals and gamma inequalities then control the absolute sphere normalization. The \(SU(N)\) endpoint and symplectic family additionally require a hyperbolic-tangent moment; their weaker raw sphere bounds cannot be replaced by a free-matter count. The derivations are in [the unitary note](../work/nonabelian-localization.md), [the special unitary note](../work/special-unitary-localization.md), and [the orthogonal and symplectic note](../work/classical-gauge-localization.md).

This does not prove the same statement for all good quivers. The exact \(T[SU(4)]\) sphere value already violates the intermediate estimate \(F\geq n_{\rm hyp}\log2\), while remaining consistent with the target. A general quiver argument needs to control the integrated stress response more accurately.

The eighth batch supplies an all-rank reduction for the balanced \(T[SU(q)]\) tail: each node has an explicit logistic-convolution Pólya ensemble, and the full stress response reduces to one-dimensional integrals of finite Appell matrices, including adjacent-node correlations. The [kernel derivation](../work/tail-stress-kernel.md) gives the recurrence and the exact \(q=3\) value \(C_T=27/(10\pi^4)+11/(2\pi^2)-8/75\). A [Fourier variance theorem](../work/polya-fourier-variance.md) controls a useful integrated correlation even though pointwise negative association fails. The [protected axial locus](../work/special-axial-locus.md) alone leaves the required curvature undetermined.

The ninth batch supplies the missing global density estimate and proves

\[
\boxed{
C_T(T[SU(q)])=\frac3{\pi^4}q^2\log q+O(q^2),
\qquad
\frac{F_q}{C_{T,q}}\longrightarrow\frac{\pi^4}{6}.
}
\]

The [stress asymptotic](../work/polya-stress-asymptotic.md) gives an explicit finite error inequality, using the [Cauchy remainder estimate](../work/polya-density-remainder.md). This is a consequence of the exact localization measure, with no holographic approximation. A separate [shorter Hardy bound](../work/polya-density-bound.md) already suffices for eventual positivity. The exact leading slack is

\[
\frac{F_q-k_sC_{T,q}}{q^2\log q}
\longrightarrow\frac12-\frac{3k_s}{\pi^4}
=0.293119797931012\ldots>0.
\]

The new [finite Pólya norm bound](../work/polya-finite-norm.md) completes this family at every rank. It first makes eventual positivity explicit:

\[
\boxed{F_q-k_sC_{T,q}>0.0654q^2\qquad(q\geq512).}
\]

Its hyperbolic-integral estimate replaces a coarse Gaussian remainder by \(\log2\), followed by a rational uniform comparison. A separate bounded-insertion estimate proves \(D_4>0.39255\). For \(5\leq q\leq511\), retaining the positive Fourier diagonal subtraction sharpens the finite response envelope. The [outward-interval certificate](../work/polya-finite-certificate.py) proves that envelope positive at all 507 remaining ranks, using only elementary finite sums, with [recorded worst lower bounds](../work/polya-finite-certificate.json) \(D_q>0.662727809555\) and \(D_q/F_q>0.013476563920\). Together with the existing exact \(q=2,3\) cases, this proves

\[
\boxed{F(T[SU(q)])>k_sC_T(T[SU(q)])\qquad\text{for every integer }q\geq2.}
\]

The scope is the standard full unitary quiver normalization at zero masses and FI parameters, within its localization/SCFT framework. The finite certificate bounds analytic expressions; it does not approximate a multidimensional stress integral. The all-rank result awaits independent review.

## Successive gauge integration

The [new quiver theorem](../work/quiver-finite-bound.md) covers standard massless \(\mathcal N=4\) product-unitary quivers with fundamentals and bifundamentals, provided the nodes have an ordering satisfying

\[
M_i+\sum_{j>i}e_{ij}N_j\geq2N_i.
\]

For \(L\) gauge nodes and \(n_{\rm hyp}\) hypermultiplet weights, it proves

\[
\boxed{F\geq7.58450852329\ldots\,C_T+L\log(\pi/2).}
\]

Hölder's inequality makes each conditional SQCD integral no larger than its zero-mass value, uniformly in the remaining eigenvalues. Successive integration bounds the full sphere amplitude; the dilation identity bounds the stress response in the original quiver. The class includes rooted trees, suitable cycles, repeated edges, and additional hypermultiplets, with the full product gauge normalization. It is stronger than ordinary nodewise goodness and does not include the balanced tails above.

## ADHM interaction comparison

The [ADHM theorem](../work/fermi-gas-bound.md) proves

\[
\boxed{F-k_sC_T>0\qquad
\text{for every }U(N)\text{ ADHM theory with }N\geq1,\ M\geq1,}
\]

where \(M\) counts fundamental hypermultiplets and the standard adjoint hypermultiplet, full gauge normalization, and free factors are retained. This includes fixed flavor number at arbitrarily large rank, outside the elimination theorem.

The new mechanism writes the matrix integral with a positive pair energy \(E\). Concavity in an auxiliary pair-coupling parameter gives \(F\geq F_0+\langle E\rangle\), while Fourier and pointwise kernel inequalities bound the stress insertion by the same mean energy. An analytic comparison covers every \(N\geq8\); an [outward interval certificate](../work/fermi-gas-bound.json) for a one-variable kernel closes \(N=1,\ldots,7\). No matrix integral or large-rank remainder is approximated numerically.

The proof extends to product-unitary quivers with at least one adjoint at every node, whenever the remaining integer matter weights span the full Cartan space. A connected bifundamental quiver needs only one fundamental anchor. Keeping the other determinants in the auxiliary reference integral, an integer charge basis bounds its absolute normalization; the same node certificates then supply a positive gap. This is a bound on the coupled theory, not an assumption that its observables add.

## Graph reference comparison

The [graph comparison](../work/good-quiver-comparison.md) extends the interaction argument to loop-free \(\mathcal N=4\) quivers with full gauge group \(\prod_iU(N_i)\), integer bifundamental multiplicities \(e_{ij}\), at least one fundamental hypermultiplet at each node, and no Chern–Simons or BF coupling. A sufficient condition is a symmetric real allocation

\[
\boxed{0\leq f_{ij}\leq e_{ij},\qquad
\sum_j f_{ij}N_j=2N_i.}
\]

The matrix \(2I-f\) is positive semidefinite and annihilates the rank vector. Fractional determinant powers define only an auxiliary positive reference integral; the theorem concerns the original integer-matter CFT. The reference retains the full Weyl normalization and the growing part of the vector determinant. Its sphere bound and a Fourier comparison of the actual stress insertion reduce the gap to a sum of the established positive ADHM bounds. Leftover edges and added conventional hypermultiplets each improve the estimate.

This proves the target at all ranks for affine ADE graphs with ranks proportional to their positive null vector, and for every regular graph of degree at least two with common rank, subject to the stated fundamental condition. In the latter case \(f_{ij}=2e_{ij}/k\) is explicit. For a general rank assignment, feasibility is a finite linear problem with edge capacities \(e_{ij}N_iN_j\) and vertex demands \(2N_i^2\). An [independent positive-kernel argument](../work/quiver-reference.md) gives the same sphere reference for equal-rank cycles.

For every good quiver with a fundamental anchor in each connected component, the note also proves positivity and convergence of the stripped-root reference through an exact graph identity. The next [graph-energy continuation](../work/quiver-stress-energy.md) removes the Cartan and fractional-allocation restrictions from the stress comparison itself. The exact insertion has the form

\[
\frac{\pi^4C_T}{3}
=\left\langle\sum_i\sum_{a,b}K(t_{ia}-t_{ib})
+\frac{\pi^2}{4}h-\mathscr G\right\rangle,
\qquad \mathscr G\geq0,
\qquad h=n_h-\sum_iN_i^2\geq0.
\]

The positive graph quantity controlling the reference action thus also suppresses the physical stress response. Combined with the existing ADHM interaction bound, it proves the target at all ranks whenever the weighted pinned graph matrix obeys \(P\succeq\operatorname{diag}(N_i)\) and every non-Abelian node has positive excess. Balanced rank-one nodes and some nodes without fundamentals are allowed. In particular, this includes every good quiver with a fundamental and positive excess at every node, with arbitrary graph shape and ranks.

The remaining general-good-quiver task is the absolute reference bound, potentially strengthened by the retained \(\langle\mathscr G\rangle\). A balanced non-Abelian node has an exact traceless direction with reference cost \(8L(u)-2L(2u)=u^4/8+O(u^6)\); this rules out extracting a strictly positive product quadratic confinement at the same normalization. A separate [Cauchy-kernel transport bound](../work/quiver-reference-propagation.md) permits normalized propagation through unframed equal-rank nodes with cost at most \(B^N\), \(B<6/5\), but does not alone close their target gap. The usual localization/SCFT interpretation and full global normalization remain hypotheses.

The [balanced-reference calculation](../work/balanced-reference-normalization.md) now disproves the stronger auxiliary volume bound \(\int e^{-(S_0-S_0(0))}\leq1\). A fully balanced chain of 300 \(U(2)\) nodes has a rigorously larger reference volume, through an analytic separated-particle lower bound. This does not violate the physical target.

Retaining the root interaction instead gives a new [stress-tilted transfer theorem](../work/quiver-stress-tilt.md). Jensen bounds the target gap by the negative logarithm of the fully normalized auxiliary integral with insertion \(e^{(3k_s/\pi^4)\mathscr H}\). Its equal-rank Cauchy transfer kernel is positive semidefinite. A [complete outward-interval certificate](../work/tilted-link-majorant.md) proves the rank-two contraction

\[
0\leq T_{\alpha,2}\leq0.983373\,I.
\]

The endpoint norms are already bounded by the ADHM and balanced-SQCD proofs. Consequently the target holds for every length of uniform-rank-two balanced linear chains, and every uniform-rank-two cycle with at least one fundamental anchor, including arbitrarily many unframed nodes. Additional conventional hypermultiplets preserve the bound. The certificate covers all configurations and gives a length-independent operator estimate; the corresponding operator contraction at higher rank remains open.

An exact rank-three configuration also rules out extending this particular uniform scalar-permanent majorant strategy: even its best possible constant, combined with the one-particle mass, exceeds one. This does not refute contraction of the rank-three operator; it identifies where a genuinely stronger operator estimate is needed.

## Diagonal S-fold family

The diagonal \(T[SU(2)]\) S-fold theory and its specified \(\text{``PSU(2)''}\) global quotient satisfy the target for every integer \(|k|\geq3\), within the source's SCFT and localization framework. The calculation retains the anomaly-canceling topological factor at odd levels. It reduces the axial Hessian to a one-dimensional Fresnel integral, rotates to a positive-weight representation, and proves a uniform insertion bound giving \(C_T<21/\pi^4\).

For \(|k|\geq5\), the full quotient free energy obeys \(F>\log8>2>k_sC_T\); the earlier exact and duality results cover levels three and four. Thus this continuation is an all-level analytic result, rather than a scan of examples. See [the derivation](../work/global-form-continuation.md) and [the calculation](../work/s-fold.py).

## Global structure

A decoupled unitary three-dimensional TQFT with a one-dimensional \(S^2\) state space satisfies \(|Z(S^3)|\leq1\). A solid torus prepares a unit-norm state because its identity double is \(S^2\times S^1\); the sphere amplitude is its overlap after a unitary meridian–longitude exchange. Cauchy–Schwarz proves the claim, including the appropriate spin case. This closes the decoupled topological-factor loophole beyond the modular examples in the input, assuming full Hilbert-space unitarity.

Finite anomaly-free one-form gauging has the opposite sign from ordinary zero-form gauging:

\[
F(\mathcal T/A)=F(\mathcal T)-\log|A|,
\qquad C_T(\mathcal T/A)=C_T(\mathcal T).
\]

Thus the universal conjecture would require \(D(\mathcal T)\geq\log|A|\) whenever the quotient is also admissible. This is a concrete counterexample search criterion. A trivially acting one-form symmetry does not work: its gauging creates additional dimension-zero vacua. The proof, finite-gauge measure, anomaly-cancellation accounting, and Class R candidate are recorded in [the global-structure note](../work/global-structure.md).

The third batch also excludes an entire noninvertible construction: every connected commutative separable algebra in the quantum \(\operatorname{Rep}(G)\) lines of a finite orbifold \(\mathcal T/G\) is \(\operatorname{Fun}(G/H)\). Condensing it gives the full subgroup orbifold \(\mathcal T/H\), by an equivalence of bundle groupoids compatible with sewing. Its gap is \(D(\mathcal T)+\log|H|\), so it cannot create a violation from an original theory satisfying the bound.

An intrinsic braided candidate remains outside that argument: the proposed critical \(SU(10)_2\) theory with a symmetric-tensor scalar and an exceptional \(E_6\) condensation of dimension \(3+\sqrt3\). It could lower \(F\) by \(\log(3+\sqrt3)\) at fixed \(C_T\), but the required physical observables, fixed-point data, and full admissibility are missing. This is a concrete research candidate, not a counterexample. See [the generalized-gauging note](../work/generalized-global-structure.md).

The fourth batch identifies the corresponding spin TQFT at the gapped endpoint, with exactly \(F=\log(3+\sqrt3)\), but does not establish its decoupling at criticality. A concrete adjoint Wilson-line endpoint sector must disappear for that factorization. The usual quartic scalar potential also leaves a Goldstone mode in the proposed Higgs phase; obtaining the asserted pure-TQFT endpoint needs additional potential data whose critical relevance is unknown. Compatible fermionization reduces the exceptional quotient's gap to \(D(R)+\log2\) for a residual spin theory \(R\), whose observables remain unknown. A tempting \(U(1)_{-5}\) scalar dual matches pointed data but fails the stated negative-mass phase test. The [intrinsic-condensation note](../work/intrinsic-condensation.md) therefore lowers this candidate's priority until its physical branch and endpoint sector are specified.

The new [potential analysis](../work/intrinsic-potential-search.md) proves that every phase-breaking polynomial of one \(SU(10)\) symmetric scalar has degree at least ten, including mixed conjugate terms. A stabilized determinant potential can select one gauge-inequivalent Higgs vacuum; its apparent ten minima are gauge equivalent. The [endpoint calculation](../work/intrinsic-spectrum-continuation.md) then gives the classical phase mass \(m_\theta^2=10\kappa\rho^8\) and a real \(SO(10)\) symmetric-traceless fluctuation with \(m_S^2=4v\rho^2+2\kappa\rho^8\). The disputed adjoint bilinear couples to that 54-dimensional channel as \(2\rho S+\cdots\). Both gaps collapse toward the classical branch origin, so integrating them out in a fixed massive phase does not prove their critical decoupling. Recent primary sources still do not provide the level-two fixed point or endpoint spectrum; an ungauged small-\(\epsilon\) instability is explicitly kept separate from that question.

The polynomial obstruction does not exclude disorder deformations. An [explicit monopole dressing](../work/intrinsic-monopole-dressing.md) has phase charge five and spin zero in the allowed full-\(SU(10)\) flux \((1,1,-1,-1,0^6)\), using seven scalar and two conjugate-scalar modes. The compact-centralizer character cancels the level-two Gauss-law charge, and an exact character calculation verifies the rotational singlets. Nine is minimal within scalar-mode dressings without independent gauge letters. Its infrared survival, scaling dimension, relevance, and critical coexistence with the proposed lines remain unproved; it supplies no sphere or stress data by itself.

The [local-deformation continuation](../work/intrinsic-local-deformation.md) sharpens the compatibility condition: if this monopole survives as a genuine local operator and the proposed lines genuinely exist at criticality, its local perturbation preserves those lines and passes through their condensation. Coexistence remains unproved. A separate [spin–charge test](../work/intrinsic-spin-charge.md) then excludes the minimal residual \(U(1)_{-5}\) theory with one charge-one bosonic scalar under the primitive phase-current identification: that theory obeys \((-1)^{2J}=(-1)^{Q_{\rm top}}\), while the inherited monopole would be a bosonic scalar of unit faithful charge. This is a conditional local-operator obstruction to that specific dual, independent of its earlier mass-phase mismatch.

The apparent noncompact \(\mathbb R\) Chern–Simons normalization loophole is also excluded in its proposed decoupled form. Its empty solid-torus state is a delta distribution, incompatible with the finite identity gluing required by \(\mathcal H(S^2)=\mathbb C\). Normalized Hilbert-space states restore \(|Z(S^3)|\leq1\) even when \(\mathcal H(T^2)\) is infinite dimensional. See [the explicit construction](../work/alternative-mechanism.md).

The abstract invertible-bulk construction has a separate resolution. A real four-dimensional Euler TFT is genuinely invertible and reflection-positive; rejecting it merely because its amplitudes are not phases would be incorrect. Its unitary three-dimensional anomaly truncation is nevertheless trivial. The bulk-ball factor therefore cancels when one extracts the intrinsic standalone boundary amplitude, and cannot shift the target \(F\). The [Euler-anomaly note](../work/euler-anomaly.md) distinguishes this from normalizing the CFT hemisphere state and gives the fully extended source.

The new [anomalous line-sewing result](../work/anomalous-line-sewing.md) works directly in a gapless theory: nondegenerate finite Abelian one-form braiding forces exact \(|A|^g\) spectral multiplicity on every genus-\(g\) spatial surface. It also fixes a factor \(|A|^{-1/2}\) in a smooth solid-torus overlap inequality. This factors the line algebra and its commuting Hamiltonian, but does not construct a residual standalone CFT. The resulting sphere metric is nonround; converting its inequality to the target still requires the uncontrolled finite metric comparison.

With the stronger premise of an actual coherent pointed modular line action and the standard local gauging operation, the [factorization continuation](../work/line-factorization.md) now constructs the residual theory:

\[
\mathcal R=(\mathcal T\otimes\overline{\mathcal Q_A})/A_{\rm diag},
\qquad \mathcal T\simeq\mathcal Q_A\otimes\mathcal R,
\qquad F(\mathcal T)=F(\mathcal R)+\tfrac12\log|A|.
\]

It factors the metric cobordism maps, retains the finite gauging normalization and preserves the radial local spectrum and \(C_T\). The quotient construction avoids dividing by possibly vanishing TQFT amplitudes. The proof does not infer a critical topological symmetry from gapped endpoint labels, and does not cover the degenerate or supermodular intrinsic candidate. The residual gap remains an independent dynamical question.

## Statistical phase comparison

The [statistical-phase bound](../work/statistical-phase-bound.md) gives another absolute comparison when the CFT has a specified relevant flow to a full unitary modular TQFT. For an invertible line subgroup \(H\) of that endpoint, with braiding radical \(R\), modular orthogonality and the endpoint F theorem give

\[
\boxed{F_{\rm CFT}\geq\frac12\log|H/R|+\log|R|.}
\]

The nondegenerate image \(H/R\) can be computed from the rational statistical matrix by Smith form. A tracked phase of order \(n\) implies \(F\geq\tfrac12\log n\); neutral anomaly-free global quotients preserve that lower budget. Hence weak nontrivial compact statistics cannot give a bounded-\(C_T\) sequence with bounded or negative target gap. The actual massive endpoint and its full normalization are hypotheses, and sequences with growing \(C_T\) remain outside this exclusion. No critical topological factorization is assumed.

## Holographic completion

A formal four-dimensional Euler term changes \(F\) without changing the graviton stress coefficient and appears to permit violations. The third batch isolates a boundary consistency constraint: if the thermal \(S^2\) ensemble is exhausted by the usual thermal-AdS and Schwarzschild–AdS saddles, too large an Euler coefficient produces a finite jump in the leading \(\log Z\) when the black-hole branch appears. A finite pointwise large-central-charge limit of canonical \(\log\operatorname{Tr}e^{-\beta H}\) must instead be convex and continuous.

Under that explicit saddle hypothesis, the allowed coefficient implies \(F/C_T\geq4\pi^4/27>k_s\). Additional leading phases could evade the hypothesis, so this is a conditional completion obstruction, not a theorem about all holographic CFTs. The [same note](../work/generalized-global-structure.md) gives the exact normalization, a separate compact-hyperbolic entropy test, and the limitations of an unrestricted entropy-surface argument.

The [Einstein–Weyl continuation](../work/einstein-weyl-normalization.md) reduces a seemingly different higher-curvature proposal exactly to this Euler-weight problem on Einstein fillings. Pure Weyl-squared gravity can formally raise \(C_T\) at fixed sphere action, but its extra spin-two mode obstructs untruncated unitarity. A proposed boundary truncation retains the thermal-normalization issue. Keeping the compensating Euler term in the cited source's actual action instead restores \(F/C_T=\pi^4/6\).

## Gaussian sphere comparison

The [Gaussian comparison](../work/normalization-comparison.md) gives a scalar-sharp nonperturbative inequality at finite spherical-mode cutoff. Let \(q\) parametrize the Berger metric and set

\[
\mathcal G[F]=F(1)+\eta F''(1),\qquad
\eta=\frac{3k_s}{\pi^4}=0.206880202068\ldots.
\]

At a conformal fixed point, the physical relation \(F''(1)=-\pi^4C_T/3\) makes \(\mathcal G[F]=D\). For a nonnegative even convex homogeneous interaction \(V\) of degree \(p\), the actual Berger eigenvalues and the strong Gaussian B theorem instead yield an exact finite-cutoff comparison with the free Gaussian measure:

\[
\Delta\mathcal G
=D_{\rm KL}(\mu\Vert\gamma)
+\left[1-\frac{\eta(p+2)}4\right]\mathbb E_\mu V
+\eta s'^T\nabla^2\Phi\,s'
+\eta\sum_iw_i\Phi_i.
\]

Here \(\nabla^2\Phi\succeq0\), \(\Phi_i\geq0\), and \(w_i\geq0\). For sextic interactions the coefficient of \(\mathbb E V\) is \(1-2\eta>0\), and equality holds at the free scalar. The identity controls the absolute partition ratio as well as its metric curvature, at arbitrary coupling and component count within these cutoff assumptions.

This is not yet a continuum CFT theorem. The critical Wick counterterms for \(\phi^6\) destroy convexity, and local vacuum and curvature subtractions survive \(\mathcal G\). A positive cutoff relative entropy need not have a positive finite part after those subtractions. The note calculates both obstructions explicitly. A useful continuation must preserve a comparison through critical renormalization rather than simply discard the divergent terms.

The [continuum repair analysis](../work/renormalized-comparison.md) now excludes several specific shortcuts. Changing to any positive Gaussian precision cannot convexify a total action that already has a negative Hessian direction. Optimizing over covariance restores an explicit negative susceptibility, \(-v^TM^{-1}v\), in the metric Hessian. A finite continuum Wick-square determinant has the opposite logarithmic-dilation curvature from the unrenormalized B theorem.

There is also an exact test using a local massive conformal scalar. The usual vacuum/Einstein subtraction filter \(\mathcal P=(1-x\partial_x)(1-x\partial_x/3)\), with \(x=mR\), applied to the actual Berger gap gives

\[
\boxed{\mathcal P\mathcal G(x)
=-\frac{\eta\pi^2}{120}x^2+O(x^4)<0}
\]

arbitrarily near the free ultraviolet endpoint, and approaches the trivial infrared endpoint from below. Both conformal endpoint gaps are zero. This disproves positivity of that proposed RG interpolant, not the fixed-point conjecture; a viable repair needs a different continuum functional or an additional susceptibility bound.

## Crossover curvature

The [crossover calculation](../work/crossover-curvature.md) combines canonical sphere conformal perturbation theory with stress multiplet recombination. For a local CFT admitting a perturbative shadow-field crossover with scalar dimension \(\Delta\), cubic beta coefficient \(\beta_3>0\), and a single relevant interacting stress tensor, let \(\mathscr F(\epsilon)\) be the coupled sphere value minus the specified auxiliary Gaussian factor, so \(\mathscr F(0)=F\). Let \(\gamma_T(\epsilon)\) be the anomalous dimension of the continued stress primary. The normalization and beta coefficient cancel in

\[
\boxed{C_T=
\frac{6\Delta(3-\Delta)}{5\pi^4}
\frac{-\mathscr F''(0)}{\gamma_T'(0)}.}
\]

Thus, for this crossover class, the target is equivalent to

\[
\mathscr F(0)\gamma_T'(0)
\geq\frac{6k_s\Delta(3-\Delta)}{5\pi^4}
[-\mathscr F''(0)].
\]

The known local maximum of \(\mathscr F\) supplies the curvature sign, but no estimate relating it to the absolute endpoint value. A global bound on the normalized crossover curve remains necessary, and not every admissible CFT is known to possess such a crossover. The nonlocal intermediate theories are auxiliary and do not furnish counterexamples to the stated local-CFT target.

For a scalar branch reaching its Gaussian quartic endpoint \(h=3/4\), the [global continuation](../work/crossover-global-comparison.md) supplies the absolute integral

\[
F=NB(h)+N\int_\delta^h b(x)R(x)\,dx,
\qquad
C_T=\frac{6\delta(3-\delta)}{5\pi^4}
\frac{Nb(\delta)R'(\delta)}{\gamma_T'(\delta)},
\]

where \(b=-B'>0\) and \(R=C_\phi/C_{\phi,0}\) uses the fixed kinetic normalization. An explicit analytic family shows that even a positive increasing \(R\leq1\), the fixed Gaussian endpoint, its leading quartic perturbative correction, local sphere maximality, and elementary spin-two dimension bounds do not force the needed slope-to-integral estimate. The constructed functions are not CFTs. They isolate a missing dynamical restriction without exploiting an arbitrary sphere rescaling.

## Proof obstruction

When the hyperbolic thermal prescription is matched to the full sphere observable, define \(\Psi(1)=6F/(\pi^4C_T)\) and normalize \(\Psi'(1)=1\). The conjecture is equivalent to

\[
\Psi(0)+\int_0^1[\Psi'(x)-\Psi'_s(x)]\,dx\geq0.
\]

This identifies the missing information as an integrated low-temperature response, including residual entropy and any phase transition. A recently proposed high-temperature scalar envelope does not provide that information.

An explicit family of positive finite spectra has a unique ground state, ordinary Rényi positivity, the normalized slope, a collider-compatible local curvature, and even the proposed high-temperature envelope, while its entropy-to-heat-capacity ratio tends to zero. These are **not CFT counterexamples**. They prove that those thermodynamic inputs alone cannot force the desired intercept bound. The construction, free-fermion and classical-Einstein checks, and the obstruction to a naive critical-vector replica saddle are in [the entropic note](../work/entropic-route.md).

The obstruction survives adding a nonzero conformal high-temperature power law. A positive mixture with a free-scalar thermal sector can retain eighty percent of the scalar high-temperature growth, the normalized slope and Einstein-like curvature, and the scalar upper envelope, while its intercept approaches eighty percent of the scalar value. The missing condition is therefore more than the high-temperature scaling exponent; the constructed mixture is still not a local conformal theory.

## Metric sewing

The seventh batch examines genus-one metric sewing. A torus cut of the round sphere cannot become totally geodesic by a Weyl transformation. Its reflected double develops

\[
F[g_\epsilon]=-\frac{\pi C_T}{12}
\int_\Sigma\widehat K^2\log(L/\epsilon)+O(1).
\]

The Willmore theorem gives \(\int_\Sigma\widehat K^2\geq4\pi^2\) for every embedded torus, with the Clifford torus minimizing it. Thus optimizing the cut cannot remove this stress-controlled divergence. A finite overlap inequality requires an additional matched prescription and finite-remainder estimate. See [the Heegaard-seam derivation](../work/heegaard-seam.md), including the actual free-scalar check.

A distinct [metric-fidelity obstruction](../work/metric-fidelity-divisibility.md) now rules out imposing infinite divisibility on the complete smooth-source reflection kernel. Even the actual free scalar's kernel has nonpositive entrywise \(\rho\)-powers for every \(0<\rho<1\). The separated \(TT\) OPE contains \(\phi^2\), so metric-source states generate a four-particle singlet determinant whose continued norm is exactly \(6\rho(\rho-1)<0\). Ordered smearing and finite differences convert this into a finite family of arbitrarily small smooth metric sources. The test uses at most eight stress insertions and is invisible to the positive \(TT\) Fisher metric. Integer tensor products and ordinary reflection positivity remain valid; the new deduction excludes a stronger proof hypothesis, not scalar saturation or the target.

A different [thermal handlebody construction](../work/thermal-handlebody-sewing.md) now gives finite absolute control. Gluing \(S^2_{+,a}\times S^1_b\) to \(S^2_{+,b}\times S^1_a\) by cycle exchange produces a nonround \(S^3\) with a totally geodesic torus seam. Its two identity doubles are ordinary radial thermal traces, so

\[
F[g_{a,b}]\geq-\frac12\left[
\log Z_{\rm rad}(\beta)+\log Z_{\rm rad}(4\pi^2/\beta)\right],
\qquad\beta=2\pi b/a.
\]

The common smooth-collar inequality is exact; the limiting general-CFT statement retains its stated metric-regularity premise. For the free scalar, an absolutely convergent gamma-function Dirichlet-to-Neumann sum constructs the finite limit independently. At equal radii it gives the numerical illustration \(F_s[g_{1,1}]\simeq-0.0293664\). This is not the round-sphere \(F_s\). A finite comparison between these two metrics, including the thermal and overlap terms, remains the missing target-specific step.

The [null-cone continuation](../work/null-cone-comparison.md) also identifies what the regular null alternative does and does not retain. Smooth cuts of one cone have the same finite sphere constant, which cancels in every regular Markov SSA cell. A uniformly controlled approach to a null shape suppresses its quadratic stress signal. Adding a distant region gives a leading isolated stress-exchange coefficient \(2560/3003\), independent of \(C_T\) because operator norms cancel. Singular null contact amplitudes and higher connected data remain open; regular null saturation alone supplies neither required observable comparison.

## Replica normalization

The tenth batch tracks the fixed sphere normalization through all spherical-boundary sewing graphs. For \(M_g=\#^g(S^2\times S^1)\), it gives \(Z(M_g)=e^{(g-1)F}\widehat Z_g\). Every channel crossing equation cancels this factor, and reflection Gram matrices cancel it by positive diagonal congruence even when their entries have different sewn topologies. The [sphere-sewing note](../work/sphere-sewing-normalization.md) identifies the missing datum as an independently controlled absolute finite remainder involving positive-genus spatial sewing.

The [modular-nuclearity note](../work/modular-nuclearity-normalization.md) explains why normalized modular operators and cylinder traces do not recover the ball-preparation norm. It also repairs a specific intermediate max-information estimate in a recent source, yielding a valid thermal-trace bound under that source's nuclear decomposition. This diagnoses a proof step; it does not refute the source's final inequality or the target.

For the canonically sewn circular twist amplitude \(a(n)=\log\langle\tau_n(S^1)\rangle_{\mathrm{univ}}\), the third batch derives

\[
a(n)=(n-1)F-4\pi\int_1^n\frac{h_q}{q}\,dq,
\qquad a''(1)=-\frac{\pi^4}{6}C_T.
\]

Thus even complete local twist-weight data \(h_n\) leave \(F\) as an integration constant. Relative entropies between replica-weighted states cancel that constant exactly. Their universal quadratic term is negative, so positivity of the full regulated relative entropy cannot be imposed on the constant term alone. Analytic continuation below replica number one also gives a negative displacement coefficient; it is not a two-sided unitary line-defect family.

These are CFT-specific restrictions on prospective proof methods. Defect RG preserves permutation monodromy, and generic unitary line defects need not satisfy a positive entropy-to-displacement bound. The focused remaining target is an inequality for the finite normalization of **unnormalized canonical twist fusion**, rather than another normalized response inequality. See [the replica-defect derivation](../work/replica-defect.md).

## Finite twist sewing

The fourth batch constructs a topology-changing four-puncture Gram matrix whose perimeter factors cancel by positive diagonal congruence. Its von Neumann limit has an independent strong-subadditivity proof and retains the sphere constant:

\[
F(C)\leq2F+\frac12\bigl(I_{\mathrm{disjoint}}+I_{\mathrm{nested}}\bigr).
\]

The two diagonal channels have complementary cross ratios, so their interactions cannot both be discarded by a separation limit. Approaching a round circle also forces a degenerating sewing geometry. Thus the inequality is a concrete starting point, but the stress-controlled shape excess cannot yet be isolated from the two mutual-information terms.

The general shortcut of analytically continuing all integer-replica Gram inequalities is ruled out exactly. For six punctures in the admissible toric-code TQFT, the five-pairing matrix has

\[
\det G(d)=d^5(d^2-1)^4(d^2-2),\qquad d=2^{n-1}.
\]

It is positive at every physical integer replica number but has negative determinant for \(1<n<3/2\). The continuation is fixed by the theory's flat Rényi spectrum. Tensoring enough such factors into a nontrivial CFT extends the obstruction to \(C_T>0\), while increasing its sphere-bound gap. This is a counterexample to an auxiliary positivity assumption, not to the target. The [twist-fusion note](../work/twist-fusion.md) gives both the surviving inequality and the exact obstruction; [the symbolic program](../work/twist-gram.py) constructs the matrix.

The fifth batch evaluates the correlated thin-geometry limit. The strip divergences cancel, leaving

\[
e_{\mathrm{cap}}=b_{\mathrm{cap}}-\tfrac12 b_{\mathrm{ann}}\leq F.
\]

Every order of the displacement expansion contributes at order one to this finite cap term, so it cannot be truncated to the \(C_T\) Hessian. A conformal map exchanges the two geometric degenerations; neither avoids this issue. The [asymptotic derivation](../work/fusion-asymptotic.md) includes an exact EMI-model cap calculation and an actual classical-Einstein annulus subtraction. The EMI model is explicitly not an admissible CFT.

The sixth batch rules out the previously proposed bridge \(e_{\mathrm{cap}}\geq k_sC_T\). In the actual free scalar vacuum, local channels in two fixed scaled cap neighborhoods extract an entangled finite-dimensional marginal. Faithfulness of squashed entanglement then bounds the full conditional mutual information below by a constant \(\gamma_s>0\), independently of the conditioning region and thinness. Consequently

\[
\limsup e_s\leq F_s-\frac{\gamma_s}{2}
<F_s=k_sC_{T,s}.
\]

The conclusion does not assume that the cap limit exists. It refutes the auxiliary bridge, while the scalar still saturates the original sphere bound. Compactness and the conformal exchange extend the positive scalar slack throughout this four-puncture family.

The [free-scalar cap note](../work/free-scalar-cap.md) also shows why many separated contacts cannot dilute the slack: a chain-rule argument gives an extensive lower bound without assuming independent vacuum outputs. Ordinary weak deformations of one round disk cancel the \(F\) term in each SSA cell. Crowded, conformally degenerating, and null constructions remain outside the resulting obstruction.

The null alternative is constrained differently. Regular positive cuts on one cone are Markov, but both the absolute \(F\) term and its universal null-shape Hessian cancel. Letting the radius vanish at one angle collapses the bulk domain onto the cone; it does not create several ordinarily normalized disks. The [null-Markov note](../work/null-markov.md) gives this geometric estimate, a multiple-cone test, and a targeted OPE obstruction: the resummed two-copy mutual-information sector has a volume collision divergence requiring higher-copy cancellations, while its isolated stress contribution loses the overall \(C_T\) normalization. No positive sum rule for the desired finite constant follows from that sector alone.

## Less supersymmetric gauge search

The center quotient of \(\mathcal N=2\), \(SU(2)_2\) with one adjoint chiral initially looked favorable: its elementary R charge is below \(1/2\), and gauging lowers \(F\). Orthogonal duality identifies the full quotient with the two-chiral theory \(W=Mq^2\), which is already covered by the analytic Wess–Zumino bound. Other tested adjoint and chiral \(U(1)\) theories have positive numerical gaps; those checks are explicitly uncertified and do not establish an all-family theorem.

The calculation produced an elementary squashing insertion for a general \(\mathcal N=2\) chiral, valid by meromorphic continuation on justified complex Coulomb contours. Topological R mixing and its imaginary-FI Hessian are retained in the chiral-Abelian examples. This provides a reusable tool for a more targeted finite-rank search. See [the gauge search](../work/less-supersymmetric-gauge.md), [the squashing derivation](../work/n2-squashing.md), and [the chiral-Abelian result](../work/chiral-abelian.md).

The [meson-flip analysis](../work/meson-flip.md) treats a separate cancellation mechanism. Exact Aharony duality reduces full meson flips to magnetic SQCD with monopole flips; the confining boundary is covered by free chiral fields. A proposed finite-\(F\), large-flavor branch has exactly one stationary trial-R point, proved by a perspective-convexity argument to be a strict \(F\) minimum. It therefore cannot be a unitary superconformal saddle. This excludes that scaling branch, without claiming a classification of all partial flips or finite-rank endpoints.

The tenth batch identifies a physical partial-flip branch with a magnetic vectorlike description. A positive Fourier representation bounds its stress insertion, and the final determinant comparison proves a more general result. For compact \(U(N)_0\) with \(n\) vectorlike pairs of common charge \(s\), put \(a=1-s\). Whenever \(1/4\leq a\leq1/2\) and \(an\geq N\),

\[
\boxed{
F_{\rm gauge}\geq c_{\rm V}C_{T,{\rm gauge}}+\log(\pi/2),
\qquad
c_{\rm V}=
\frac{2\pi^4\log2}{3(1+5\pi^2/4-13\pi/6)}
=6.89296043561\ldots>k_s.
}
\]

The [charge-interval proof](../work/vectorlike-charge-bound.md) compares the positive chiral determinant with a hyperbolic-secant integral of real flavor exponent. Adding physical singlets of charges in \([1/2,1]\) preserves the target. This closes the strict-interior magnetic branch of the half-block partial-flip candidate, including its middle Veneziano interval; no saddle scan is needed for the sign. The distinction between effective goodness \(an\geq N\) and mere convergence \(an>N-1\) remains essential. The thin finite-rank strip, other charge assignments, and complex gauge measures are not covered. The [partial-flip record](../work/partial-flip-status.md) preserves the duality, saddle analysis, and earlier endpoint attempt.

The new [unequal-charge continuation](../work/gauge-charge-continuation.md) substantially enlarges this result. For vectorlike pairs with \(a_j=1-s_j\), \(S=\sum_j a_j\), it proves:

| Charge condition | Result for the gauge contribution |
| --- | --- |
| \(a_j\in[1/12,1/2]\), \(S\geq N\) | \(F\geq6.719308400079\ldots C_T+\log(\pi/2)\) |
| \(a_j\in(0,1/2]\), \(S\geq51N/50\) | \(F\geq6.718075301258\ldots C_T+\log(\pi/2)\) |
| \(a_j\in[1/4,1/2]\), \(S\geq N-1/2\), \(N\geq23\) | An explicit positive polynomial lower bound for \(F-k_sC_T\) |

Exact rational certificates place both displayed coefficients above \(k_s\). The strip result follows from an exact arcsine Selberg endpoint. Singlets with physical charges in \([1/2,1]\) may be added, but relevant monopole-flip singlets outside that interval still require separate accounting. Fourier positivity also extends the stress estimate to \(0<a\leq3/4\); a matching sphere lower bound in \(a>1/2\) is still missing.

The [weighted quiver extension](../work/vectorlike-quiver-bound.md) combines this charge estimate with successive gauge integration. For positive vectorlike \(\mathcal N=2\) product-unitary quivers, replace each remaining flavor count by its charge-weighted sum \(S_i\). The conditions \(S_i\geq N_i\), \(a_A\in[1/12,1/2]\), or alternatively \(S_i\geq51N_i/50\), \(a_A\in(0,1/2]\), give the same respective coefficients and an additive \(L\log(\pi/2)\). Weighted Hölder handles unequal charges and masses. Physical R assignments, accidental sectors and the full gauge global form remain explicit hypotheses.

The same argument transfers the convergence-strip bound node by node: \(a_A\in[1/4,1/2]\), \(S_i\geq N_i-1/2\), and every \(N_i\geq23\) give a positive sum of the certified rank polynomials. This closes another stated quiver class without evaluating its matrix integral.

The [ordinary SQCD continuation](../work/ordinary-sqcd-bound.md) closes the standard \(U(N)_0\) family with \(n\geq2N\) vectorlike flavors at every finite rank:

\[
\boxed{F\geq6.825141269832\ldots\,C_T+\log(\pi/2),
\qquad F-k_sC_T>0.022981N^2+\log(\pi/2).}
\]

A center-of-mass Ward identity proves strict concavity of the entire convergent trial-R functional. Endpoint derivative bounds locate its unique physical maximum in \(1/2<a_*<3/4\), without assuming a global F-max comparison. A scaled determinant inequality then produces the needed rank-squared sphere gain. Exact rational certificates also cover \(n=2N-1\) for \(N\geq12\), and a matched Aharony branch with monopole-singlet charge in \([1/2,3/2]\), retaining its mesons and singlets. Branch selection and the remaining intermediate flavors are still open.

The [convergence-preserving extension](../work/sqcd-convergence-continuation.md) now proves

\[
\boxed{F\geq6.803116447596\ldots\,C_T,
\qquad F-k_sC_T>0.016784N^2,
\qquad n\geq37N/20.}
\]

The result covers every finite rank. A fractional Vandermonde comparison retains the original matrix-integral convergence below \(n=2N\), while a fully normalized Selberg estimate supplies the sphere bound. Exact rational Bernstein certificates prove the required hyperbolic inequality and the improved charge-endpoint estimate. Ward identities locate the maximum strictly above the monopole unitarity wall and below \(a=3/4\), so the standard mesons and monopoles do not require accidental-field corrections in this range. The earlier stronger coefficient remains available for \(n\geq2N\); the lower flavor range outside the already matched magnetic branches remains open.

For [rooted gauge trees](../work/rooted-quiver-concavity.md) with fundamentals only at the root, cut-subtree translations isolate every independent edge charge. They prove joint concavity and transfer the same coefficient to unequal physical charges when the charge-\(1/2\) tree meets the elimination condition. This extension assumes the raw stationary SCFT branch, no unaccounted accidental sector, and allowed trial flavor-R directions. Pointwise convexity of the determinant potential would be false; the collective Ward identities supply the comparison.

## Bosonic gauge comparison

The [critical scalar-QED calculation](../work/bosonic-qed-gap.md) supplies a new matched nonsupersymmetric test. For \(N\) charge-one complex scalars with the full compact \(U(1)\) normalization and no monopole deformation, the critical large-flavor expansion gives

\[
\boxed{F-k_sC_T
=\frac12\log\frac{\pi N}{8}
-0.2162058185457429\ldots+O(N^{-1}).}
\]

The constant combines the normalized sphere gauge determinant with the new subleading stress result of Guo–Li, arXiv:2606.26623v1. It favors the target asymptotically, but its truncation changes sign near \(N=3.924\). The negative values at two and three flavors are not controlled CFT counterexamples; the same low-order current extrapolation fails positivity at two flavors.

A [Maxwell-boundary interpolation](../work/bosonic-qed-boundary-free-energy.md) also derives the next sphere coefficient from the proper-photon-polarization correction \(P\):

\[
f_1=\frac P4-\frac{2}{3\pi^2},\qquad
F-k_sC_T=d_0(N)+\frac{f_1-2F_sc_2}{N}+O(N^{-2}),
\]

where \(C_T=2NC_{T,s}[1+c_1/N+c_2/N^2+\cdots]\). Using the newer current input gives \(f_1=22/\pi^2-1\). The note tracks its material disagreement with an older current calculation; the relation in terms of \(P\) separates that source issue from the interpolation. A [direct Riesz evaluation of the disputed subgraph](../work/bosonic-qed-current-subgraph.md) supports the newer appendix and identifies a main-text sign typo, while the other current diagrams remain stated primary-source inputs. The unknown next stress coefficient and the finite-flavor remainder still prevent using the sphere term alone to determine a small-\(N\) gap. Candidate deconfined-critical stress values likewise require a matched, controlled sphere value and a genuine conformal branch.

## Scalar precision

The standard critical \(O(N)\) expansion gives

\[
D_{O(N)}=0.013509132869274\ldots+O(N^{-1}),
\]

so its controlled large-rank limit favors the bound. It cannot establish the sign at a specified small rank without a remainder estimate. For Ising, the approximate required value \(F\gtrsim0.0604\) lies below the published fuzzy-sphere estimate \(0.0612(5)\), but the latter is not a rigorous enclosure of all extrapolation errors.

For \(r\) mixed critical scalar double-trace channels, the second batch derives the same leading gap multiplied by \(r\), under explicit conformal-branch and large-rank assumptions. The physical separated-point stress calculation counts both connected diagram classes and removes the critical flat-space tadpole. A bare sphere tadpole is demonstrably nonzero, so the original shortcut is unsafe. See [the mixed-vector derivation](../work/mixed-vector.md), which resolves the stress calculation identified in [the earlier scalar note](../work/scalar-near-saturation.md), while retaining the finite-rank existence and remainder qualifications.

The sextic Pisarski ultraviolet branch also moves toward positive gap at leading large \(N\):

\[
C_T=NC_{T,s}-\frac{96}{5\pi^6N}+O(N^{-2}),\qquad
F=NF_s+O(N^{-2}),
\]

\[
F-k_sC_T=\frac{0.134152620453\ldots}{N}+O(N^{-2}).
\]

The [sextic derivation](../work/sextic-vector.md) extracts a perturbative diagram coefficient without identifying the infrared and ultraviolet fixed-point branches. Its [index-counting argument](../work/sextic-counting.md) excludes higher powers of the coupling from the same leading stress term. The sphere term follows from a vanishing conformally renormalized marginal two-point integral. This conclusion is conditional on the physical conformal expansion; no nonperturbative existence proof or finite-\(N\) error threshold is claimed.

For the ordinary critical vector model, the known next sphere term is \(4/(9\pi^2N)\). The matched next gap still requires the normalized stress coefficient \(c_2/N^2\):

\[
D_{O(N)}=0.013509132869274\ldots
+\frac{4/(9\pi^2)-F_sc_2}{N}+O(N^{-2}).
\]

No primary determination of that singlet stress coefficient was located; the known next-order non-singlet and current results do not supply it. A sphere-only correction cannot be used as a gap correction or as a controlled Ising estimate. The [next-order record](../work/alternative-mechanism.md) gives the exact coefficient threshold and source distinction.

The fifth batch fixes the next stress-OPE normalization,

\[
c_2=\frac{1024}{81\pi^4}-b_2,
\]

and identifies an explicit nonzero higher-twist contribution to the required order-\(N^{-3}\) crossed double discontinuity. The [bootstrap calculation](../work/stress-bootstrap.md) shows why retaining only leading-twist data misses it: unresolved mixing second moments remain necessary. The [auxiliary-field calculation](../work/stress-next-order.md) supplies a two-loop master functional and a partial shadow-kernel reduction. Its remaining metric-response and regulator terms prevent interpreting the isolated contribution as the full \(c_2\) or a sign bound.

The seventh batch evaluates the previously unresolved first-variation sewing as an explicitly convergent positive momentum integral. Its stress contribution is strictly negative, with the numerical estimate \(c_{2,R}\approx-0.0049\); the sign is analytic, while the numerical magnitude has no certified tail enclosure. The [prism continuation](../work/stress-prism-continuation.md) gives evaluated tensor subvertices, the integral, and corrected high-precision sample records.

The [self-energy reduction](../work/stress-selfenergy.md) also obtains the finite prism kernel \(-1/(\pi^2|p|)\) and the tetrahedron pole. The [finite-coupling calculation](../work/stress-finite-coupling.md) reproduces the nonlocal limits through ordinary convergent integrals in the original local scalar completion, retaining the explicit mass subtraction. These fix additional ingredients of a common prescription. They do not determine the full off-round metric response: the pillow, tetrahedron, seagull, and counterterm contributions must still be combined before assigning a physical \(c_2\) or a bound on it.

The [pillow reduction](../work/stress-pillow-norm.md) isolates a finite positive contribution, numerically \(+0.0141607656663\), and expresses its remaining term as a specified spectral-power derivative of an auxiliary determinant. The [metric prescription and dependency map](../work/stress-metric-prescription.md) now supplies explicit finite-coupling, covariant-regulator vertices, including the second metric seagull. It identifies exactly which remaining terms obstruct an upper bound on \(c_2\); positivity or negativity of the isolated norms does not determine them.

The next continuation supplies the rigorous finite-piece upper bound \(c_{2,{\rm a,norm}}\leq64/(3\sqrt{15}\pi^4)\), evaluates the flat scalar spectral residual, and fixes the finite-coupling critical linear counterterm and its spectral-power derivative. The [residual note](../work/stress-pillow-residual.md) and [critical-subtraction note](../work/stress-critical-linear.md) retain their common-prescription dependence. A [direct Fourier-grid prototype](../work/stress-auxiliary-flat-grid.md) reproduces the free scalar normalization but fails the known interacting leading coefficient; its output is not used to infer \(c_2\). The remaining task includes the identified physical stress/Ward normalization, rather than merely increasing the grid size.

The subsequent [Ward calculation](../work/stress-ward-matching.md) determines that normalization through a direct constant-metric identity, retaining the noncommuting regulator boundary terms. Its [lattice evaluation](../work/stress-lattice-ward-direct.md) gives an unfitted regulator-specific correction near \(-0.113\), with an unresolved mass extrapolation. This is useful matching data, not a restored validation of the interacting prototype or a value of \(c_2\).

The [flat critical-saddle calculation](../work/stress-response-continuation.md) evaluates the scalar-coincidence spectral Hessian exactly and removes the residual matched saddle from its nonlocal response in the stated order of limits. Local seagulls remain explicitly retained. The subsequent [continuum auxiliary calculation](../work/stress-spectral-auxiliary.md) evaluates the three direct-response pieces in one meromorphic prescription: their poles cancel analytically, and a wavefunction term fixed by the self-energy restores the known leading stress Hessian numerically, \(0.0008795246415\) versus \(5/(576\pi^2)=0.0008795241636\ldots\).

Its spectral derivative is approximately \(-0.00542283Q^3\) at \(Q=\mu\). The new [finite-coupling spectral matching](../work/stress-spectral-matching.md) resolves the prior prescription ambiguity independently: the self-energy, momentum-norm tail, and coordinate-space crossed tail have separately controlled Mellin coefficients, their poles cancel, and the finite wavefunction term removes the crossover scale. The result agrees with the meromorphic local-\(L\) prescription without fitting the known leading stress coefficient. The [trace-residue account](../work/stress-trace-residue.md) retains why strict separated kernels alone would miss this finite correction.

This supplies the complete matched pillow contribution,

\[
c_{2,{\rm a}}=c_{2,{\rm a,norm}}+c_{2,{\rm a,residual}}
\approx0.01416077+0.3224131=0.3365739.
\]

The numerical derivative and integral estimates have no certified upper enclosure. The full \(c_2\) still requires the tetrahedron and complete prism combination; this isolated positive value is neither a total coefficient nor an upper bound on it.

The [tetrahedron response reduction](../work/stress-tetrahedron-response.md) expresses the strict critical-kernel completion through the scalar self-energy, first metric vertices, logarithmic traces, and two remaining graph contractions. All explicit second auxiliary metric vertices cancel. The new [common finite-coupling subtraction](../work/stress-tetrahedron-common-subtraction.md) resolves its flat-gradient factor of two: the endpoint vertex and the outer \(D_u/G\) kernel have finite contacts differing by \(-3/(32\pi^2)\). Retaining that difference and the inner-star subtraction gives \(48K/\pi^2\), agreeing with the strict completion. An apparent extra theta-cograph contribution is therefore not established; the [endpoint-forest record](../work/stress-tetrahedron-residue.md) retains the failed lift and the additional marked-graph matching it would require.

The two logarithmic traces are now [matched to finite coupling](../work/stress-tetrahedron-trace-matching.md), and the [scalar first-vertex trace](../work/stress-tetrahedron-scalar-trace.md) is evaluated with its contact conversion explicit. The opposite-edge graph has a [positive finite remainder with an analytic upper bound](../work/stress-tetrahedron-opposite.md). Its [mixed reference term](../work/stress-opposite-reference.md), however, has the exact nonlocal logarithm

\[
I_{LE}\supset\frac{Q^3}{90\,2^{30}\pi^6}\log(1/\rho_{\rm UV}).
\]

It is not a finite Gram pairing. A Cauchy inequality applied only to the finite coefficients would omit this subtraction. The finite mixed term, the full marked-metric completion, and the remaining prism combination still prevent assigning a physical total \(c_2\) or an upper bound on it.

The next [finite-coupling marked-line calculation](../work/stress-marked-auxiliary.md) explicitly differentiates the auxiliary resolvent twice. Its extra term has a convergent positive one-dimensional representation and a corresponding negative component bound, \(\Delta c_{2,x}\leq-0.8380137020\ldots\). This component can be redistributed among graph reductions and cannot be added twice or used as a total bound. The [complete mark ledger](../work/stress-adjacent-matching.md) also cancels both finite scalar-wavefunction hard terms and constant auxiliary-normalization hard terms after every required placement is included. It gives a two-parameter operator Mellin prescription that retains the metric derivatives of the actual cutoff.

The unresolved matching is now the momentum-dependent logarithmic soft sector and its overlapping marked regions, rather than arbitrary local normalization constants. A [Ward analysis](../work/stress-tetrahedron-ward.md) explains why the flat gradient does not determine that remaining Hessian. The [projective pole measure](../work/stress-opposite-projective.md) supplies exact logarithmic moments for comparing the opposite-edge regulators; its partial finite coefficients are not yet the physical tetrahedron coefficient.

The [outer-opposite matching](../work/stress-opposite-matching.md) now uses the actual unmarked, hard-marked, and soft-marked profiles. It fixes their finite conversion \(2\log2-3\pi^2/8\) and evaluates the known finite partial sum numerically. That sector still contains \(256\log(M/Q)/(15\pi^4)\), in addition to the bounded positive remainder. Inner-\(W_u\) terms and other marked placements must cancel this logarithm before a full coefficient can be assigned. The recorded scramble variation is not an error enclosure.

The [direct massless Ward evaluation](../work/stress-ward-mass-evaluation.md) also estimates the earlier [mass-slope integral](../work/stress-ward-mass.md), giving evidence for a linear coefficient near \(-0.012\). It does not fit positive-mass data, but its mesh and subtraction dependence have no certified error bound. This diagnostic does not turn the old interacting grid output into physical \(c_2\) data.

## Melonic Yukawa comparison

A new nonsupersymmetric calculation tests the flavor-disordered cubic Gross–Neveu–Yukawa saddle of [Prakash, arXiv:2207.13983v2](https://arxiv.org/abs/2207.13983v2), with \(M\) real scalars, \(N\) Dirac fermions, and fixed \(\lambda=M/N>0\). The [complete derivation](../work/melonic-candidate.md) obtains the physical spin-two residue of its three-component ladder, retaining both fermion orientations and the scalar projector. It produces an elementary closed expression for the leading total \(C_T\), rather than estimating stress data from the sphere determinant alone.

The [multispecies continuation](../work/melonic-multispecies.md) extends the result to every finite network of positive cubic melonic vertices \(\sigma_a\bar\psi_i\psi_j+\mathrm{h.c.}\), with arbitrary fixed positive scalar and Dirac multiplicity ratios. At the stated symmetry-preserving replica-diagonal saddle, the full matrix ladder gives the additive total-stress identity

\[
\frac{C_T^{(0)}}{C_{T,s}}
=\sum_aM_aT_b(\eta_a)+\sum_iN_iT_f(x_i),
\qquad 0\leq T_b\leq1,\quad0\leq T_f\leq2.
\]

The [constituent inequalities](../work/melonic-constituent-bound.md) are analytic on the full unitary dimension intervals. A positive allocation of the sphere functional over interaction vertices then compares each vertex with a free-scalar boundary trial point. The [mixed-vertex proof](../work/melonic-mixed-saddle.md) establishes the needed global maximum without assuming global concavity of the scalar determinant. Together these give

\[
\boxed{F^{(0)}-k_sC_T^{(0)}
\geq[D(5/4)-2F_s]N_{\rm tot}
>\frac{21}{1000}N_{\rm tot}>0,}
\]

where \(N_{\rm tot}\) counts Dirac fields. The exact first coefficient is \(0.0243044579179221\ldots\); an elementary chord estimate proves the weaker rational margin without sphere quadrature. The full matrix stress projector and vertex marginality constraints are essential: \(T_b,T_f\) are terms in the local interacting response, not separate stress tensors assigned to nonlocal Gaussian fields.

The earlier one-species model is included and has a stronger bound than its original [interval certificate](../work/melonic-gny.json). Write its leading observables as \(\overline F=N\mathcal F(\lambda)+o(N)\), \(\overline C_T=NC_{T,s}\mathcal C(\lambda)+o(N)\). At the initially promising scalar-dominated endpoint, the exact stress remainder remains

\[
\mathcal C(\lambda)-\lambda\longrightarrow
\frac{345\pi-758}{120\pi}=0.864342552272389\ldots,
\]

well below the violating threshold \(D(5/4)/F_s=2.38090549709855\ldots\).

This is a theorem about the stated leading replica-diagonal melonic saddles with positive active weights and a common sphere/metric prescription. The disorder average itself is not a standalone theory in the target class. Saddle existence and dominance, a conformal finite-sample completion, and finite-rank remainders remain separate conditions. The result excludes these controlled leading branches as violating mechanisms; it does not assert the universal bound for every finite random sample or for other leading interactions.

## Scalar melonic comparison

The [scalar network theorem](../work/melonic-scalar-network.md) proves a different positive leading gap, including a bounded sum-of-squares quartic model with an extensive number of auxiliary channels. Its raw scalar stress response is \(C_T^{(0)}/C_{T,s}=\sum_i n_iS_b(\Delta_i)\). The quotient \(E=(B-F_sS_b)/(-B')\) is odd under shadow reflection and positive decreasing on \([1/2,3/2]\). A [controlled-series certificate](../work/melonic-scalar-series.py) proves this comparison on the entire interval, with explicit tail bounds and outward arithmetic.

Allocating the sphere and stress functionals over positive cubic melon weights \(p_e\) gives

\[
\boxed{F^{(0)}-k_sC_T^{(0)}
>\frac{117}{2000}\sum_e p_e>0.}
\]

The scalar and Yukawa response shifts cancel vertex by vertex, so mixed positive scalar-cubic and Yukawa networks obey the combined lower bound \(117\sum_{e\,\mathrm{scalar}}p_e/2000+21N_{\mathrm{Dirac}}/1000\).

The concrete scalar candidate has \(V=\tfrac14\sum_a(\phi^Tg_a\phi)^2\geq0\). The [auxiliary completion](../work/melonic-scalar-completion.md) fixes its normalized imaginary Hubbard–Stratonovich contour and the positive-statistics auxiliary sphere contribution. The total stress expression matches the published primary-source formula. The new bound holds throughout its formal fixed-ratio branch, including the candidate unitary window before the known singlet collision near \(M/N=0.222\). Microscopic boundedness and a real leading spectrum do not prove a finite-rank conformal completion, stable replica saddle, or remainder bound. Neither this candidate nor the general auxiliary network is promoted to an admissible full CFT solely from its leading data.

The [general-valency extension](../work/melonic-general-valency.md) proves that the same Ward-normalized scalar response holds for arbitrary complete scalar melons. Quartic and quintic marginality force every incident scalar dimension into \([1/2,3/2]\), where its gap is nonnegative term by term. Thus these leading scalar networks obey the target even with signed effective weights, provided their completed 2PI functional and simple physical stress pole exist. An [analytic raw-fermion bound](../work/melonic-fermion-raw-gap.md) extends this sign-independent result to Yukawa mixtures with the same scalar dimension restriction. Positive cubic/quartic/quintic/Yukawa networks retain the stronger vertex-allocation gap. Sextic vertices force the free scalar endpoint and cannot be active with positive extensive weights; subleading sextic effects are separate.

Within the physical complete-melon assumptions, the [weight-positivity argument](../work/melonic-weight-positivity.md) further identifies each grouped Hermitian two-vertex coefficient as a positive Wick Gram norm. Correlated disorder, interference, and consistently inherited auxiliary contours do not create negative physical weights. Microscopic stability is a different condition: the note gives a coercive quartic with an explicit witness proving that it is not a sum of quadratic squares. For the standard real tetrahedral tensor model, an [explicit rank-four witness](../work/melonic-quartic-stability.md) shows that fixed-size pillow and double-trace stabilizers cannot bound the interaction at large rank; enhancing them changes the standard scaling. Retaining the usual quartic kernel independently forces a complex singlet pair. These results close specific leading melonic escape routes, while finite-rank completion and remainders remain unresolved.

## Collider-weighted comparison

A sharper candidate organizes a different local test:

\[
F\geq F_{\rm ref}:=n_sF_s+n_MF_M
=\left[\frac{4\pi^2\log2}{3}-\frac{\zeta(3)}2t_4\right]C_T.
\]

Here \(n_s,n_M\geq0\) are the parity-even scalar and Majorana weights in \(\langle TTT\rangle\). This would imply the target and saturate on all finite free-field products, but it is not established universally. The [focused comparison](../work/collider-free-reference.md) shows that Gross–Neveu passes its leading large-rank test without requiring the unknown tensor-structure split.

The eighth batch evaluates the critical \(O(N)\) test. The energy-flux polarization that vanishes for the free scalar isolates a finite four-scalar cut at order \(N^0\). Including the induced \(Tss\) source vertex, its complete angular and mass integrations give

\[
\boxed{
n_M=b+O(N^{-1}),\qquad
b=\frac{20320}{9\pi^2}-\frac{686}{3}
=0.094050179144835\ldots ,
}
\]

\[
t_4=4-\frac{8b}{N}+O(N^{-2}).
\]

The [collider derivation](../work/collider-vector-cut.md) matches this cut to the fixed-order Wightman detector in a local finite-coupling completion. It does not assume an exact finite-\(N\) particle pole. The resulting stronger leading gap is

\[
F-F_{\rm ref}=0.0092136086077354\ldots+O(N^{-1}),
\qquad
d_{\rm ref}>\frac{89}{1728\pi^2}>0.
\]

Both \(b\) and this leading gap multiply by the number \(r\) of mixed critical scalar channels under the earlier projector and conformal-branch assumptions. This is an analytic asymptotic result awaiting independent review; no finite-rank threshold is claimed without a remainder estimate.

[Guo–Li, arXiv:2611.07394v1](https://arxiv.org/abs/2611.07394v1), posted after the previous checkpoint, obtains exactly the same critical-scalar coefficient. Its Gross–Neveu scalar weight gives the new explicit stronger gap

\[
F_{\rm GN}-F_{\rm ref}=0.0219999437356792\ldots+O(N^{-1}).
\]

The [source continuation](../work/collider-source-continuation.md) tracks the matching conventions and an exact cancellation between the two critical endpoints. For a [complementary boson–fermion double-trace interpolation](../work/complementary-double-trace.md), the Gaussian determinant and Ward-completed shadow kernels then give

\[
F-F_{\rm ref}
=\frac{4\log2}{9\pi^2}\frac{t^2}{1+t^2}+O(N_{\min}^{-1}).
\]

This conditional large-rank result assumes the physical conformal branch and common source/metric prescription. It does not assert that every finite \(t\) survives as a finite-rank CFT. The order-one sphere change vanishes, while the total stress response decreases.

A second near-free test also has an analytic answer. For a real symmetric sextic coupling tensor at quadratic order, the [six-particle collider bound](../work/sextic-collider.md) proves

\[
n_M={\cal R}_6\,\operatorname{tr}\gamma_\phi,\qquad
0\leq{\cal R}_6\leq\frac{92}{105}+\frac{24\sqrt2}{35}
<\frac{40}{21}.
\]

Combined with the preceding sphere and stress diagram coefficients, this gives a strictly positive leading stronger-gap correction for nonzero coupling,

\[
\delta(F-F_{\rm ref})>
\frac{29}{1260}\operatorname{tr}\gamma_\phi>0.
\]

The inequality follows from analytic phase-space estimates, without a high-dimensional numerical scan. A separate flavor-counting argument transfers it to the leading proposed Pisarski-branch term; that application retains the branch-existence and remainder qualifications. It is not a construction of a new finite-\(N\) CFT.

## Continuation

The central obstacle is a universal relation between an absolute sphere functional and its local stress response. Neither positivity of the latter nor the ordinary F theorem supplies that relation.

The next useful calculations are:

1. Seek a finite round-metric comparison for the new thermal handlebody amplitude, retaining its actual thermal norms and overlap. Regular null Markov cuts and leading stress exchange do not provide the needed normalization; singular null contact amplitudes remain open. The global crossover route likewise needs a dynamical slope-to-integral bound. Any Gaussian optimization still needs its explicit susceptibility budget; the excluded Wick, filtered-RG, and full-kernel infinite-divisibility assumptions must not be reintroduced.
2. Complete the next singlet stress calculation in the common finite-coupling prescription. The pillow contribution is matched, and the complete scalar-wavefunction and constant auxiliary-normalization hard classes now cancel. The remaining task is the momentum-dependent logarithmic soft sector, shared marked endpoint profiles, finite opposite-edge combination, and prism completion. The evaluated negative marked component is not a total bound. Bootstrap mixing moments remain an alternative, and a finite-order coefficient still needs a remainder estimate at a specified rank.
3. Determine the infrared survival and scaling of the charge-five scalar monopole, determinant coupling, or adjoint-line endpoint sector in the intrinsic \(SU(10)_2\)/\(PSU(2)_{-10}\) construction. If a genuine local monopole and the critical lines coexist, its perturbation is compatible by locality. Its inherited spin–charge data exclude the simplest proposed Abelian residual dual under the stated current map. Neither coexistence nor the actual residual CFT is established.
4. Extend the physical stress-tilted transfer method beyond rank two or find another collective bound for balanced quivers. The stronger stripped-reference volume estimate is false, and a uniform scalar-permanent majorant cannot certify the rank-three contraction. The exact exterior-power structure and retained graph energy remain available. Other gauge opportunities include ordinary SQCD below \(37N/20\), controlled critical scalar-QED data, and complex-measure candidates consistent with their full topological phase budget.
5. For scalar QED, the next stress coefficient or a direct finite-flavor sphere/stress enclosure is required; the new sphere/current relation alone does not fix the next gap. For melonic models, the positive Hermitian complete-melon polynomial class is now leading-gap safe within its stated assumptions. Useful alternatives require finite-rank control, additional leading diagrams, a different physical saddle, or a genuinely new interaction structure. The stronger collider-weighted inequality remains a distinct open mechanism beyond its tested subclasses.

The research goal is paused at Owner's explicit budget cutoff and remains incomplete. Resume only when Owner requests it; then read `ENTRY.md` in full and start from [the checkpoint](checkpoint.md) and the explicit gaps above. Settling a subclass or documenting an obstruction does not complete the universal quantifier in the target.

The newer [Kusuki–Tang thermal-entropy proposal, arXiv:2610.37449v1, equation (14)](https://arxiv.org/html/2610.37449v1), posted after the input's assessment date, still treats the target as an independent conjecture. Its thermal upper bound does not provide the missing sphere-to-stress implication.

## Reproduction

From the repository root, the numerical illustrations are executable with:

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/wess-zumino.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/rank-zero.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/abelian-localization.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/sextic-vector.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/s-fold.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/n2-squashing.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/less-supersymmetric-gauge.py --level 2
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/chiral-abelian.py --compare-degree 56
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/twist-gram.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/fusion-asymptotic.py
uv run --with sympy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-next-order.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/nonabelian-localization.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/classical-gauge-localization.py
uv run --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/special-unitary-localization.py
uv run --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/stress-selfenergy.py
uv run --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/stress-finite-coupling.py
uv run --with sympy --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/collider-vector-exact.py
uv run --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/stress-pillow-residual.py
uv run --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/stress-critical-linear.py
uv run --with sympy --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/sextic-collider.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/gauge-charge-continuation.py
uv run --with sympy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-response-continuation.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/polya-finite-certificate.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/ordinary-sqcd-bound.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/fermi-gas-bound.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/melonic-gny.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/melonic-multispecies.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/melonic-scalar-series.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/intrinsic-monopole-dressing.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/bosonic-qed-gap.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/tilted-link-majorant.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/thermal-handlebody-sewing.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/sqcd-convergence-continuation.py
uv run --with sympy --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/stress-spectral-matching.py
uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-tetrahedron-first-vertex.py --orders 32,64,96
uv run --with sympy --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/stress-tetrahedron-common-subtraction.py
uv run --with sympy --with mpmath research/three-dimensional-ct-sphere-free-energy-bound/work/stress-tetrahedron-trace-matching.py
uv run --with mpmath --with sympy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-marked-auxiliary.py
uv run --with sympy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-adjacent-matching.py
uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-tetrahedron-opposite.py --orders 32,64,128 --cutoff 64
uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-spectral-auxiliary.py --combined --cutoff 64 --nx 512 --nt 128 --nv 80 --nu 40 --step .0005
uv run --with numpy --with scipy research/three-dimensional-ct-sphere-free-energy-bound/work/stress-ward-mass-evaluation.py --meshes 32,48,64,96,128
```

The programs above were executed successfully during their respective batches. The longer prism and pillow quadrature commands and raw records are linked from their individual notes. The subclass theorems, Gram obstruction, and cap obstruction follow from analytic derivations; the additional finite-rank \(\mathcal N=2\) values are numerical search results. The next-stress program reproduces algebraic constants, while the new programs evaluate the specified subintegrals. None computes the full \(c_2\) or a finite-rank remainder. The scalar large-rank results and universal proof routes retain the explicit qualifications described above.
