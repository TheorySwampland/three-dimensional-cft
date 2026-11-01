# Stress tensor and sphere free energy bound

Research status, 2026-11-01: **active and unresolved**. Two exploration batches have produced analytic bounds for several theory classes, positive leading gaps on scalar large-rank branches, a global-gauging search mechanism, and a precise obstruction to one proposed proof strategy. Neither a universal proof nor an admissible counterexample has been obtained. The new derivations below await independent review; no claim of literature novelty is made.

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

## Continuation

The central obstacle is a universal relation between an absolute sphere functional and its local stress response. Neither positivity of the latter nor the ordinary F theorem supplies that relation.

The next useful calculations are:

1. Seek a CFT-specific global inequality that controls the low-temperature replica response or absolute sphere functional. The finite-spectrum obstruction shows why ordinary thermodynamic positivity is insufficient.
2. Move gauge-theory searches beyond the proved Abelian Yang–Mills, Wess–Zumino, and diagonal S-fold families, especially to non-Abelian or less supersymmetric theories. Retain the full global form; a positive result before one-form gauging alone is insufficient.
3. For nonsupersymmetric scalar candidates close to saturation, control a finite-rank calculation or a higher-order remainder on an actual conformal branch. The leading critical, mixed, and sextic vector corrections now favor the bound, so repeating those limits would not add evidence about the remaining gap.

The research goal remains active. Settling a subclass or documenting an obstruction is substantive progress, but does not complete the universal quantifier in the target.

## Reproduction

From the repository root, the numerical illustrations are executable with:

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/wess-zumino.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/rank-zero.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/abelian-localization.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/sextic-vector.py
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/s-fold.py
```

All five programs were executed successfully during their respective batches. The subclass signs follow from analytic derivations, rather than numerical scans. The scalar large-rank results and the proposed universal thermal route retain the explicit qualifications described above.
