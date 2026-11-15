# Scalar melonic auxiliary completion

Status, 2026-11-15: the disordered scalar-vector model has an exact finite-cutoff realization with a nonnegative quartic potential. Its imaginary auxiliary contour does not reverse the sign of the auxiliary sphere determinant. Boundedness alone does not establish the physical conformal branch, and the reported small stability window is a condition on the melonic saddle. The distinctions below are needed before converting a sphere/stress calculation into a counterexample search. The derivation awaits independent review.

## Source and local action

[Chang–Colin-Ellerin–Peng–Rangamani, arXiv:2112.09157v2](https://arxiv.org/html/2112.09157v2), equations (1)–(3), uses $N$ real scalar fields $\phi^i$, $M$ auxiliary fields $\sigma^a$, and real symmetric random matrices $g_a$:

\[
\mathcal L=\frac12(\partial\phi)^2
+\frac12\sum_a\sigma^a Q_a(\phi)-\frac14\sum_a(\sigma^a)^2,
\qquad Q_a(\phi)=\phi^Tg_a\phi.
\tag{1}
\]

The covariance is

\[
\overline{g_{aij}g_{bkl}}
=\frac{2J}{N^2}\delta_{ab}\delta_{i(k}\delta_{l)j},
\qquad \lambda=\frac MN.
\]

The couplings are fixed numbers in each sample, not spacetime-dependent noise. The physical scalar potential is

\[
\boxed{V(\phi)=\frac14\sum_a Q_a(\phi)^2\geq0.}
\tag{2}
\]

At a finite lattice cutoff this gives an ordinary local scalar path integral with a positive Boltzmann weight. A nearest-neighbor kinetic term and a real on-site potential give the usual reflection-positive regulator. The random average is a separate operation; it must not be substituted for the full sewing functional of one selected sample.

## Exact auxiliary contour

The minus sign of $\sigma^2$ in (1) requires an imaginary contour. This is fixed by the elementary identity

\[
\boxed{e^{-Q^2/4}
=\int_{\mathbb R}\frac{ds}{2\sqrt\pi}
\exp\left(-\frac{s^2}{4}-\frac{i}{2}sQ\right),
\qquad \sigma=is.}
\tag{3}
\]

Using this normalized identity at every regulated spacetime point produces (1) without changing the original scalar theory's sphere normalization. The Gaussian normalization is part of this local change of variables; it is not permission to attach a new constant to $Z(S^3)$.

An auxiliary source also fixes the operator interpretation:

\[
\int\frac{ds}{2\sqrt\pi}
e^{-s^2/4-isQ/2+J_\sigma is}
=e^{-Q^2/4+J_\sigma Q-J_\sigma^2}.
\]

Consequently,

\[
\langle\sigma(x)\rangle=\langle Q(x)\rangle,
\qquad
\langle\sigma(x)\sigma(y)\rangle_c
=\langle Q(x)Q(y)\rangle_c-2\delta(x-y),
\tag{4}
\]

with the regulator's metric delta distribution understood. In particular, separated-point auxiliary correlators are those of a real scalar composite. The negative bare momentum-space auxiliary propagator is an ultralocal contour/contact feature, not evidence for a negative-norm physical particle.

After expanding about a tuned saddle in the real variable $s$, its quadratic integration gives $Z_s\propto(\det H)^{-1/2}$, hence

\[
F_s=+\frac12\operatorname{Tr}\log H.
\]

Writing the same response in terms of $\sigma=is$ changes the overall covariance by a minus sign and a contour phase; it does not make the field fermionic or change the real determinant's statistics sign.

## Sphere sign

Let $B(\Delta)$ be the one-real-scalar conformal determinant function used in [the cubic Yukawa calculation](melonic-candidate.md). On the branch with $\Delta_\sigma=3-2\Delta_\phi$, the leading sphere expression is therefore

\[
\boxed{\frac{F}{N}
=B(\Delta_\phi)+\lambda B(\Delta_\sigma),}
\tag{5}
\]

under the same leading melonic and conformal normalization assumptions. There is no additional minus sign multiplying the auxiliary contribution. This is also the result of the general constrained melonic determinant formula in [arXiv:2412.10499v1](https://arxiv.org/html/2412.10499v1).

An exact endpoint diagnoses the sign. At $\lambda\to0$, $\Delta_\phi\to1/2$ and $\Delta_\sigma\to2$. Since

\[
B(2)=-B(1)=-\frac{\zeta(3)}{8\pi^2},
\]

the auxiliary sector gives the usual negative critical-scalar sphere correction. The opposite sign would fail this known endpoint and would correspond to changing the determinant statistics, not to implementing the imaginary contour correctly. Contact terms in (4) must still be retained during metric differentiation before the physical nonlocal stress response is extracted.

## Semidefinite versus coercive potential

Equation (2) proves boundedness below for every sample, but not coercivity. The potential vanishes away from the origin whenever the quadratic forms have a common nonzero zero. Already at $M=1$, an indefinite matrix $g_1$ supplies a null cone. For example, $g_1=\operatorname{diag}(1,-1)$ gives $V=(\phi_1^2-\phi_2^2)^2/4$.

A real $\mathrm{GL}(N)$ change of variables acts on $g_1$ by congruence and preserves its positive and negative inertia. It can reduce a positive-definite $g_1$ to the identity, but cannot do so for a generic indefinite sample. Thus the source's $M=1$ connection to the critical vector model should not be used as an exact finite-sample equivalence for every matrix drawn from the centered Gaussian ensemble. This observation does not alter the covariance-defined large-rank saddle or its critical-vector endpoint.

A concrete strictly confining ultraviolet completion is obtained by adding

\[
V_\epsilon(\phi)=\frac14\sum_a Q_a(\phi)^2
+\frac{\epsilon}{4N}(\phi^T\phi)^2,
\qquad \epsilon>0.
\tag{6}
\]

Then $V_\epsilon\geq\epsilon\|\phi\|^4/(4N)$, so the origin is the unique classical zero and the potential is coercive. The added term can itself be represented by one additional ordinary singlet Hubbard–Stratonovich field, with $Q_0=\sqrt{\epsilon/N}\,\phi^T\phi$.

This construction proves a stable local finite-cutoff theory, not that its critical infrared limit equals the desired melonic branch. At the leading averaged saddle below the scalar collision, the lowest singlet scalar has dimension $\Delta_+>3/2$, so a double-trace perturbation built from this singlet has leading dimension $2\Delta_+>3$. This makes (6) a plausible ultraviolet stabilizer that can be irrelevant at that saddle after mass tuning. The statement depends on projecting onto the physical singlet eigenoperator: the engineering estimate $4\Delta_\phi$ is not its scaling dimension.

There is also a formal leading-rank counting reason why this completion need not change the computed extensive observables. At fixed $\epsilon$ and fixed $M/N$, the additional singlet vertex scales as $N^{-1/2}$. Its mass tadpole must be tuned; after that tuning, a direct singlet exchange changes the fundamental self-energy at order $1/N$, and its Gaussian determinant contributes at order one rather than order $N$. Mixing with a random auxiliary field has a one-loop flavor factor proportional to $N^{-1/2}\operatorname{tr}g_a$. The stated covariance gives $\overline{(\operatorname{tr}g_a)^2}=2J/N$, so each mixing is $O(N^{-1})$ and the sum of its squared magnitudes over $M=\lambda N$ fields is $O(N^{-1})$. This counting assumes the ordinary stable saddle without an enhancement from a new collective zero mode. It supports using the same leading sphere/stress functions for the stabilized ultraviolet model, but is not a uniform infrared remainder bound.

At finite rank, the fixed sample has anisotropies absent from the averaged symmetry, and additional relevant couplings can mix into this deformation. Their tuning, the existence of a second-order transition, and the persistence of the same leading saddle require their own argument. The source explicitly assumes in footnote 3 that the nonsupersymmetric RG flow does not generate operators invalidating the melonic iteration; (6) does not resolve that assumption.

## Spectral window

The branch connected to the critical-vector endpoint has

\[
\Delta_\phi\in(1/2,3/4),\qquad
\Delta_\sigma=3-2\Delta_\phi.
\]

The source reports a collision of the lowest singlet scalar with its shadow at $h=3/2$, near $\Delta_\phi=0.52765$, or $\lambda\simeq0.222$. Beyond it the pair is complex. A claim that the same symmetric conformal saddle is an admissible unitary CFT must therefore stop before this collision. The positive microscopic potential does not prevent a different infrared phase or instability of a proposed saddle.

Conversely, absence of that complex pair is not a proof of all reflection-positivity, replica, vacuum, and finite-rank requirements. The reported interval is best used as the necessary candidate window for the sphere/stress calculation, with the remaining full-theory conditions kept explicit.

For that calculation, the source already provides the complete bosonic $C_T(\Delta_\phi)$ in appendix A.3, equation (33), with its residue normalization in equation (32). Its free-scalar convention is $C_T=3/2$, so the target convention requires division by $16\pi^2$. The small-$\lambda$ result becomes

\[
\frac{C_T}{NC_{T,s}}
=1-\frac{40}{9\pi^2}\lambda+O(\lambda^2).
\]

These data can be combined with (5) without an additional choice of auxiliary determinant sign. Any eventual negative leading gap would still need a fixed-sample or quenched-mean argument and finite-rank control before it could refute the target.
