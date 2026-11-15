# Paused research checkpoint

Date: 2026-11-15. Owner ended the compute budget for this batch and requested a pause after recording, committing, and syncing the work. Do not resume exploration until Owner resumes the goal.

## Goal

Determine the full proposition in [the authoritative input](../input/107-three-dimensional-ct-sphere-free-energy-bound.md):

\[
F(\mathcal T)\geq k_s C_T(\mathcal T)
\]

for every admitted full local unitary three-dimensional CFT, with its specified global normalization and all sectors retained. The universal proposition is **unresolved**. No admissible counterexample has been established. A subclass theorem or a leading large-rank calculation does not complete this goal.

## Established state

The last completed research batch before this wrap-up was commit 44e3a80, already pushed. The [report](report.md) is the cumulative record; its linked notes contain assumptions, derivations, certificates, and failed approaches.

The principal results available for continuation are:

* Finite-rank localization bounds for the stated Wess–Zumino, Abelian/classical gauge, balanced-tail, ADHM, SQCD, and quiver classes. The most recent certificate proves all lengths of balanced uniform-rank-two chains and anchored uniform-rank-two cycles.
* Leading sphere/stress bounds for the stated Hermitian complete-melon scalar cubic/quartic/quintic and Yukawa classes, including sign-independent constituent results in their restricted dimension range. Finite-rank conformal existence, saddle dominance, and remainders remain separate.
* A finite thermal-handlebody sewing inequality for a nonround sphere, with an exact convergent free-scalar formula. The finite comparison to the round sphere is missing.
* A conditional critical scalar-QED sphere/current relation \(f_1=P/4-2/(3\pi^2)\), and a matched leading gap. The next stress coefficient and finite-flavor remainder are unknown. The newer numerical current input has a focused subgraph check, with remaining diagrams accepted as specified source inputs.
* Matched critical-vector pillow response, complete cancellation of two local marked hard-region classes, and an actual outer-opposite partial sum. The full tetrahedron/prism coefficient \(c_2\) is not determined.
* Global-normalization restrictions, a statistical-phase lower budget under a specified massive flow, and conditional intrinsic-monopole/line/dual constraints. These do not establish the proposed intrinsic critical theory.

The two papers supplied by Owner, arXiv:2610.33179 and arXiv:2610.37449, remain reference inputs. They are not treated as solutions, and no repeated broad audit is needed.

## Current continuation

This short continuation began from a clean 44e3a80 worktree and was stopped at Owner's request. Only current-step results and honest partial derivations are being retained; no further research calculation is authorized during wrap-up.

The rank-three transfer diagnostic in [the variational note](../work/tilted-link-variational.md) found no operator violation in its tested compact trial. Its approximate Rayleigh quotient is \(0.2800454\), and the compact Nyström eigenvalue is approximately \(0.4625876\). Neither is an upper bound on the full operator or a proof of contraction. The [Fock comparison](../work/tilted-link-fock.md) records an exact positive-operator compression, its rank-dependent amplification limitation, and a zero-tilt density-mode identity.

The [sextic continuation](../work/melonic-sextic-remainder.md) records a new dominant-graph sector and the nonuniform \(\epsilon N\) limitation of an earlier expansion. Its exactly-three-dimensional truncated beta-function reduction identifies a necessary density-pillow candidate, not a controlled fixed point. Higher coupling orders, nonuniform rank scalings, sphere/stress completion, and finite-rank remainders remain open.

The [higher-cumulant model](../work/melonic-higher-cumulant.md) is a bounded random-frame construction with a new leading collective functional beyond the complete two-vertex melon ansatz. Its conformal saddle, sphere value, and stress response are unevaluated; an interacting one-field four-point function is required. The [restricted sextic counting](../work/melonic-sextic-pillow-count.md) and [enhanced-stabilization note](../work/melonic-enhanced-stabilization.md) retain provisional positive-gap arguments with uncomputed coefficients or stress/source completion. These are candidate directions, not new finite-rank sign theorems.

The [Abelian Chern–Simons note](../work/abelian-cs-gaussian-bound.md) records an analytic all-level result for the stated standard \(\mathcal N=3\), \(U(1)_k\) theory with one hypermultiplet:

\[
F-k_sC_T\geq0.026203703212\ldots>0,
\qquad |k|\geq1.
\]

Its positive Gaussian-mixture and Fourier arguments are preserved for later review. The separate [rank-zero minimal series](../work/rankzero-minimal-series.md) reduces the Bethe equations to a degree-\(r+1\) Chebyshev polynomial. Physical fibering phases and singular-root regularization must be matched before computing \(F\) or \(C_T\); no sign conclusion is recorded for that family.

The [thermal handlebody note](../work/thermal-handlebody-sewing.md) now includes a toric conformal reduction and identifies the interface Cotton jump separating the plumbing geometry from the round conformal class. Its new aspect-ratio observations are numerical and uncertified. No round-sphere inequality was obtained.

Three stress checkpoints retain the unfinished finite-coupling work: [inner opposite-edge matching](../work/stress-inner-opposite-matching.md), [shared logarithmic matching](../work/stress-shared-log-matching.md), and [marked prism matching](../work/stress-prism-marked-matching.md). Their exact kernel identities and mark ledgers are saved. The finite inner offsets, shared logarithm cancellation, and physical total \(c_2\) remain unresolved.

The bosonic-QED branch produced no new validated result or file change in this continuation. Its previous gap and remainder requirements remain unchanged.

Every branch stopped at the budget cutoff and finalized only its current-step record. No additional calculation or new subagent was started by the coordinator after Owner's stop instruction.

## Next step

When the goal is explicitly resumed:

1. Read [ENTRY.md](../ENTRY.md) in full, inspect the worktree and remote state, and use this checkpoint with the cumulative report. Do not read AGENTS2.md for this exploration.
2. For a universal route, prioritize the finite round-versus-handlebody metric comparison or a new normalization-sensitive principle. The known Gaussian, replica, regular-null, and full-fidelity shortcuts have explicit limitations; do not reintroduce them without new input.
3. For the critical-vector calculation, finish the inner-\(W_u\) and shared logarithmic marked forests. The actual outer sector retains \(256\log(M/Q)/(15\pi^4)\); its cancellation is required before a full \(c_2\) can be assigned. The negative marked component is not a total bound, and the withdrawn theta-completion bound must not be reused.
4. For higher-rank quivers, retain the exterior-power structure or use direct zero-tilt correlations. The uniform scalar-permanent strategy already fails at rank three. The new compact variational diagnostic does not settle the operator norm.
5. For scalar QED, obtain the matching next stress coefficient or controlled finite-flavor data. A sphere-only correction and a negative low-order extrapolation do not determine the target sign.
6. For a genuinely different melonic candidate, the bounded higher-cumulant collective functional is a concrete starting point. Determine its conformal saddle and metric response before attempting a gap. The sextic and rectangular alternatives additionally need closure and joint-rank control. The standard positive Hermitian complete-melon polynomial class is already leading-gap safe under its assumptions.
7. For the new rank-zero gauge series, first match the physical \(T_1\) background and fibering phases, then regulate singular Bethe coordinates before differentiating. The intrinsic \(SU(10)_2\) route still requires new dynamical data; further category-only matching does not supply it.

Unchanged checked results should not be rerun merely to restart the session. Preserve the explicit physical and normalization conditions when combining notes.

## Execution

All subagents and descendants were confirmed completed by the agent-status tool before the wrap-up commit. Every branch reported no live numerical process, tool session, or job handle. No computation is intended to continue during the pause.

The closing message records the wrap-up commit, remote sync, goal-pause result, and final agent-status check. The pause is at Owner's request because this batch reached its compute budget; it is not a completion claim or a claim that further research is impossible.
