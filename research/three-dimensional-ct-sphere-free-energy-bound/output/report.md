# Stress tensor and sphere free energy bound

Research status, 2026-11-01: **active and unresolved**. The full entry and authoritative problem statement have been read. The first exploration batch produced analytic results for restricted theory classes, a global-gauging search mechanism, and a precise obstruction to one proposed proof strategy. It produced neither a universal proof nor an admissible counterexample. The new derivations below await independent review; no claim of literature novelty is made.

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

## Global structure

A decoupled unitary three-dimensional TQFT with a one-dimensional \(S^2\) state space satisfies \(|Z(S^3)|\leq1\). A solid torus prepares a unit-norm state because its identity double is \(S^2\times S^1\); the sphere amplitude is its overlap after a unitary meridian–longitude exchange. Cauchy–Schwarz proves the claim, including the appropriate spin case. This closes the decoupled topological-factor loophole beyond the modular examples in the input, assuming full Hilbert-space unitarity.

Finite anomaly-free one-form gauging has the opposite sign from ordinary zero-form gauging:

\[
F(\mathcal T/A)=F(\mathcal T)-\log|A|,
\qquad C_T(\mathcal T/A)=C_T(\mathcal T).
\]

Thus the universal conjecture would require \(D(\mathcal T)\geq\log|A|\) whenever the quotient is also admissible. This is a concrete counterexample search criterion. A trivially acting one-form symmetry does not work: its gauging creates additional dimension-zero vacua. The proof, finite-gauge measure, anomaly-cancellation accounting, and Class R candidate are recorded in [the global-structure note](../work/global-structure.md).

## Proof obstruction

When the hyperbolic thermal prescription is matched to the full sphere observable, define \(\Psi(1)=6F/(\pi^4C_T)\) and normalize \(\Psi'(1)=1\). The conjecture is equivalent to

\[
\Psi(0)+\int_0^1[\Psi'(x)-\Psi'_s(x)]\,dx\geq0.
\]

This identifies the missing information as an integrated low-temperature response, including residual entropy and any phase transition. A recently proposed high-temperature scalar envelope does not provide that information.

An explicit family of positive finite spectra has a unique ground state, ordinary Rényi positivity, the normalized slope, a collider-compatible local curvature, and even the proposed high-temperature envelope, while its entropy-to-heat-capacity ratio tends to zero. These are **not CFT counterexamples**. They prove that those thermodynamic inputs alone cannot force the desired intercept bound. The construction, free-fermion and classical-Einstein checks, and the obstruction to a naive critical-vector replica saddle are in [the entropic note](../work/entropic-route.md).

## Scalar precision

The standard critical \(O(N)\) expansion gives

\[
D_{O(N)}=0.013509132869274\ldots+O(N^{-1}),
\]

so its controlled large-rank limit favors the bound. It cannot establish the sign at a specified small rank without a remainder estimate. For Ising, the approximate required value \(F\gtrsim0.0604\) lies below the published fuzzy-sphere estimate \(0.0612(5)\), but the latter is not a rigorous enclosure of all extrapolation errors.

A possible extension to mixed scalar double-trace channels has a simple rank-counting sphere determinant. Its stress response still requires control of the moving conformal saddle and the auxiliary tadpole; it is recorded as a conditional calculation, not a proved general result. See [the scalar note](../work/scalar-near-saturation.md).

## Continuation

The central obstacle is a universal relation between an absolute sphere functional and its local stress response. Neither positivity of the latter nor the ordinary F theorem supplies that relation.

The next useful calculations are:

1. Determine the stress-coefficient correction at the ultraviolet sextic vector fixed point with a controlled large-rank expansion. Its possible flow to free scalars gives an F-theorem handle, but does not determine the needed \(C_T\) inequality.
2. Continue global-form tests in genuinely interacting gauge theories, retaining the complete one-form-gauging normalization and verifying the unique vacuum. A positive result before gauging alone is insufficient.
3. Resolve the auxiliary-saddle term in the mixed-vector stress response, or obtain a physical low-temperature replica inequality that survives phase transitions and global-sector matching.

The research goal remains active. Settling a subclass or documenting an obstruction is substantive progress, but does not complete the universal quantifier in the target.

## Reproduction

From the repository root, the two numerical illustrations are executable with:

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/wess-zumino.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/rank-zero.py
```

Both were executed successfully during this batch. The signs in the two subclass results follow from their analytic derivations, rather than a numerical scan. The scalar mixing extension and universal thermal inequality retain the explicit gaps described above.
