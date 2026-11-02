# Partial meson-flip continuation

## Current outcome

The equal two-block partial-flip family has a physical candidate Veneziano branch with genuinely negative electric flip determinants. The present work does not show a negative total \(F-k_sC_T\). A controlled endpoint is positive, and a new stress upper bound is available. The middle of the Veneziano interval remains unresolved.

This batch was stopped at Owner's requested resource threshold. No expensive scan was started. The derivations are exploration results awaiting separate independent review.

## Concrete family

Take compact \(U(N_c)_0\) SQCD with \(n\) vectorlike flavors, where \(n\) is even. Split both flavor spaces into two equal blocks and flip the two diagonal meson blocks:

\[
W=X_{11}Q_1\widetilde Q_1+X_{22}Q_2\widetilde Q_2.
\]

There are \(n^2/2\) flip singlets. The equal-block permutation symmetry permits a common electric quark R charge \(r\), with \(R_X=2-2r\). The intended negative-determinant interval is \(1/4\leq r<1/2\).

Set \(c=(n-N_c)/n\). Aharony duality leaves a magnetic \(U(cn)_0\) gauge theory with quark charge \(s=1-r\), \(n^2/2\) off-diagonal meson singlets of charge \(2-2s\), and the electric monopole singlets \(V_\pm\). On the generic convergent magnetic branch \(s<1-c\), the magnetic monopoles have positive order-\(n\) dimensions. The \(V_\pm v_\mp\) couplings are irrelevant and the two \(V\) fields are free; their determinants must remain in the full partition function. The raw electric common-R extremization is not valid after this accidental symmetry appears.

The detailed duality and accidental-field record is [partial-flip-duality.md](partial-flip-duality.md). The physical common-charge saddle analysis is [partial-flip-saddle.md](partial-flip-saddle.md).

## Completed analytic ingredient

The magnetic description puts all ordinary singlet charges in \([1/2,1)\), although its electric flip representatives have charges in \((1,3/2]\). The negative electric terms therefore cannot be treated as independently removable tensor factors.

In the magnetic weak-rank endpoint \(c\to0\), the \(n^2/2\) mesons become nearly free and dominate the extensive observables. Their leading positive gap excludes a counterexample at that endpoint. The duality note gives the controlled charge displacement and gap.

For the convergent positive gauge integral and any common \(s\in[1/2,1)\), [the stress bound](partial-flip-stress-bound.md) proves

\[
\tau_{RR}^{\rm gauge}\leq\frac{2N^2}{\pi^2}+2nN\,t(s),
\qquad N=cn,
\]

where \(t(s)\) is the zero-mass chiral stress insertion. Including the surviving mesons and two free monopole singlets gives

\[
C_T\leq\frac3{2\pi^2}
\left[\frac{2N^2}{\pi^2}+2nN\,t(s)
+\frac{n^2}{2}t(2-2s)+\frac12\right].
\]

The proof uses an exact dilation Ward identity and a nonnegative Fourier kernel for the residual matter insertion. It is not a bound obtained by deleting the negative vector contribution or the global normalization.

## Remaining gap

No sufficiently sharp lower bound on the physical maximized sphere free energy has yet been paired with this stress upper bound throughout \(0<c<1/2\). Nor has a negative physical saddle been found. The intermediate partial-flip branch is therefore still a candidate test family, not a counterexample and not an excluded family.

A focused next route would evaluate the trial free energy at the critical full-support eigenvalue density on the convergence boundary, then use F maximization to obtain a lower bound. The saddle note records that density. This evaluation and its comparison with the stress bound were not carried out before stopping; no finite-rank scan or new global-normalization assumption is implied.

The interrupted [self-dual endpoint calculation](partial-flip-endpoint.md) separately records a finite-support endpoint equation under a symmetric one-cut assumption. Its proposed scaling of the optimizer's distance from the convergence wall is explicitly unproved and is not used in any completed conclusion above.


## Final batch synthesis

The subsequent [vectorlike charge-interval bound](vectorlike-charge-bound.md) supplies the previously missing sphere lower bound. Combined with the positive Fourier stress estimate, it proves the target on the strict-interior magnetic branch with 1/4 ≤ 1−s ≤ 1/2 and n(1−s) ≥ N. Earlier statements here leaving that middle interval unresolved describe the preceding saddle-only approach. The finite-rank convergence strip N−1 < n(1−s) < N and other infrared prescriptions remain outside the new proof. This update does not validate the explicitly unproved endpoint-optimizer scaling.
