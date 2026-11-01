# Mixed scalar vector channel

Status: analytic large-rank derivation, 2026-11-01; awaiting independent review. The order-one correction to the **total, separated-point** $C_T$ is rank-counted under the ordinary critical double-trace construction described below. The unresolved issue in [scalar-near-saturation.md](scalar-near-saturation.md) can therefore be bypassed by computing $C_T$ directly in flat space. The result does not establish existence of a finite-rank CFT for every mixing matrix, and does not control a small-rank remainder.

## Claim and scope

Take $m$ real scalar vectors with ranks $N_i=Nn_i$, where $m$ is fixed and $n_i>0$ are fixed as $N\to\infty$. Normalize their free singlet bilinears as

\[
O_i=\frac{\phi_i^2}{\sqrt{N_i}},\qquad
\langle O_i(x)O_j(y)\rangle_{0,c}=\delta_{ij}K(x,y).
\]

An overall common normalization of $O_i$ is immaterial. Let $Q$ be an $m\times r$ real matrix with $Q^TQ=1_r$, let $P=QQ^T$, and change the quantization of the $r$ combinations $O_a=\sum_iQ_{ia}O_i$ through a critical quartic interaction. Assume:

* The theory has the conventional homogeneous, massless large-$N$ conformal saddle in flat space; all relevant mass sources are critically tuned.
* The $r$ auxiliary propagators at leading order are the common inverse bubble kernel, $G_{ab}=\delta_{ab}G_\sigma$, with the standard critical auxiliary contour.
* A local conformal QFT branch exists with this limiting data and a controlled expansion at fixed $m,r,n_i,Q$. Extra light sectors or additional leading interactions that change these kernels are absent.
* The stress tensor is the total translation-generating tensor, obtained from one common metric source. Its normalization and counterterms satisfy the Ward identities.

Then

\[
\boxed{
C_T=C_{T,s}\left(N_{\rm tot}-r\frac{40}{9\pi^2}\right)
+O(N_{\min}^{-1}),\qquad N_{\rm tot}=\sum_iN_i.
}
\]

Together with the already derived sphere determinant,

\[
F=N_{\rm tot}F_s-r\frac{\zeta(3)}{8\pi^2}+O(N_{\min}^{-1}),
\]

this gives

\[
F-k_sC_T=r\left[\frac{40F_s}{9\pi^2}-\frac{\zeta(3)}{8\pi^2}\right]
+O(N_{\min}^{-1})
=0.013509132869274\ldots\,r+O(N_{\min}^{-1}).
\]

Consequently mixing does not create a leading order-one violation in this class. For any fixed-rank-channel branch with $r>0$ and a remainder tending to zero, the gap is positive for sufficiently large ranks. No numerical threshold on those ranks is obtained here.

## Flat-space derivation

Let $T=\sum_iT_i$ denote the total free stress insertion before the auxiliary integration. The potential part of the local interaction contributes only a metric trace to the bare stress tensor; the scalar improvement is treated separately below.

For a free scalar vector, a connected loop with two normalized $O_i$ insertions and any fixed number of unnormalized stress insertions has the multiplicity $N_i/N_i=1$. All species have identical massless propagators. Thus there are universal spacetime kernels $U,V$ such that

\[
\langle T(x)T(y)O_a(z_1)O_b(z_2)\rangle_{0,c}
=\sum_iQ_{ia}Q_{ib}U(x,y;z_1,z_2)
=\delta_{ab}U,
\]

\[
\langle T(x)O_a(z_1)O_b(z_2)\rangle_{0,c}
=\sum_iQ_{ia}Q_{ib}V(x;z_1,z_2)
=\delta_{ab}V.
\]

Disconnected $\langle TT\rangle\langle OO\rangle$ terms cancel against the partition-function normalization. A factor $\langle TO_a\rangle$ vanishes by conformal covariance, including the transverse-traceless contact completion.

The standard order-one double-trace expansion has two connected classes:

\[
\frac12\int G_{ab}\langle TTO_aO_b\rangle_{0,c},
\qquad
\frac12\int G_{ac}G_{bd}
\langle TO_aO_b\rangle_{0,c}
\langle TO_cO_d\rangle_{0,c}.
\]

The second is the Aslamazov–Larkin class. Both acquire exactly a factor $r$ after auxiliary-index contraction. In species language their factors are respectively

\[
\sum_iP_{ii}=\operatorname{tr}P=r,
\qquad
\sum_{ij}P_{ij}^{2}=\operatorname{tr}P^2=r.
\]

The second identity is essential: keeping only diagrams with both scalar loops in the same species would replace $\operatorname{tr}P^2$ by $\sum_iP_{ii}^2$ and produce a spurious dependence on mixing.

[Diab–Fei–Giombi–Klebanov–Tarnopolsky, arXiv:1601.07198v2](https://arxiv.org/html/1601.07198), equations (2.19)–(2.26), supplies this double-trace expansion and its stress Ward-identity renormalization. Their scalar result, equation (1.9), fixes the common one-channel correction to $-40C_{T,s}/(9\pi^2)$. The extension here consists of the explicit flavor contractions and the treatment of the possible extra tadpole class below; no new spacetime integral is needed.

A common regulator preserves the displayed flavor contractions before removing divergences. A noncovariant analytic regulator may require the stress renormalization described in that source. Using the common metric generating functional incorporates the Ward-normalized tensor from the start. Pure local metric counterterms affect contact terms, not the nonlocal spin-two coefficient defining $C_T$.

## Saddle shift and tadpole

The potential loophole is real before critical renormalization. It is useful to display it rather than simply invoke leading stationarity.

Introduce auxiliary mass coordinates $s_a$ whose component masses are

\[
u_i=\frac{1}{\sqrt{n_i}}\sum_aQ_{ia}s_a.
\]

Writing $w[g,u]$ for the one-real-scalar determinant, the large-rank effective action has the form

\[
\Gamma[g,s]=N S_0[g,s]+S_1[g,s]+O(N^{-1}),\qquad
S_0=\sum_i n_iw[g,u_i],
\]

\[
S_1=\frac12\operatorname{Tr}\log H+\text{counterterm},\qquad
H_{ab}=\frac{\delta^2S_0}{\delta s_a\delta s_b}.
\]

Let $s_0(g)$ solve the leading saddle equation. Around flat space and zero source, $s_0=0$ and $s_{0,h}=0$ for a metric perturbation $h$, because $\langle O_iT\rangle_0=0$. The on-shell free energy through order one is

\[
W[g]=N S_0[g,s_0(g)]+S_1[g,s_0(g)]+O(N^{-1}).
\]

Its order-one Hessian includes

\[
\frac{d^2}{dh^2}S_1[g,s_0(g)]
=S_{1,hh}+S_{1,a}s_{0,hh}^{a}.
\]

The second term is not removed by $S_{0,a}=0$. It is precisely an external $TTO_a$ vertex attached to an auxiliary one-loop tadpole.

For explicit flavor bookkeeping define

\[
v_a=\sum_i\sqrt{n_i}Q_{ia},\qquad
C_{abc}=\sum_i\frac{Q_{ia}Q_{ib}Q_{ic}}{\sqrt{n_i}},\qquad
t_c=\sum_aC_{aac}=\sum_i\frac{P_{ii}Q_{ic}}{\sqrt{n_i}}.
\]

At zero mass, $H_{ab}=\delta_{ab}K_0$. The mixed vertex $S_{0,a hh}$ is $v_a$ times a common kernel, while the Gaussian tadpole $S_{1,c}$ is $t_c/2$ times the common contraction $\operatorname{Tr}(K_0^{-1}V_3)$. Therefore the dangerous chain carries

\[
\chi=v\cdot t
=\sum_{ij}\sqrt{\frac{n_i}{n_j}}P_{ij}P_{jj},
\]

which is **not** generally $r$. For $m=2,r=1,n_1=n_2=1$ and $Q=(\cos\theta,\sin\theta)^T$,

\[
\chi=(\cos\theta+\sin\theta)(\cos^3\theta+\sin^3\theta).
\]

At $\theta=\pi/8$, $\chi=(3+\sqrt2)/4\neq1$; at $\theta=-\pi/4$, $\chi=0$. Thus flavor symmetry alone does not cancel this class.

In the flat conformal vacuum, however, the coefficient is a zero-momentum one-point function. It has no physical scale and vanishes in the conformally renormalized massless theory. Equivalently, it is removed by the same critical relevant-source tuning required to keep the chosen massless saddle. One must impose that condition before attaching the tadpole to the external stress insertion; an unrenormalized product of zero-momentum kernels is not meaningful. A finite, nonzero residual tadpole would define a theory away from the assumed conformal critical point.

After that subtraction $S_{1,a}=0$ at the flat background, so the chain vanishes. This completes the order-one counting: the explicit Gaussian metric Hessian gives the two classes above, while higher auxiliary loops begin at $O(N^{-1})$ after the vanishing linear metric response is used.

## Stress improvement

An allowed scalar improvement has flat-space form

\[
\delta T_{\mu\nu}=(\partial_\mu\partial_\nu-\delta_{\mu\nu}\partial^2)X.
\]

Let $\pi_{\mu\nu}=\delta_{\mu\nu}-p_\mu p_\nu/p^2$ and

\[
\Pi^{(2)}_{\mu\nu,\rho\sigma}
=\frac12(\pi_{\mu\rho}\pi_{\nu\sigma}+\pi_{\mu\sigma}\pi_{\nu\rho})
-\frac1{d-1}\pi_{\mu\nu}\pi_{\rho\sigma}.
\]

Then $\Pi^{(2)}\delta T=0$ identically, regardless of the improvement coefficient or the mixing of scalar operators. The spin-two separated-point coefficient therefore cannot acquire an extra order-one contribution from stress improvement. Trace interaction terms are likewise annihilated. The remaining normalization is fixed by translations, not by a choice of one species tensor.

## Why the bare sphere shortcut remains unsafe

The direct flat-space argument avoids an off-shell curved-background ambiguity. A zero one-point function for a conformal primary does not automatically imply a zero tadpole in the original auxiliary mass coordinate. A curvature-dependent redefinition can move a term between the tadpole and the explicit Hessian without changing the full on-shell response.

There is a concrete diagnostic on a unit round $S^3$. With conformal scalar mass coordinate $M^2$,

\[
G(\theta)=\frac1{8\pi\sin(\theta/2)},\qquad K(\theta)=2G(\theta)^2.
\]

The eigenvalues on harmonics of degree $n-1$, with degeneracy $n^2$, are

\[
K_n=\frac1{4n}.
\]

The massive scalar Green function can be written

\[
G_\nu(\theta)=\frac{\sin[\nu(\pi-\theta)]}{4\pi\sin\theta\sin\pi\nu},
\qquad \nu^2=\frac14-M^2.
\]

Differentiating at $M^2=0$ gives

\[
\partial_{M^2}\log G=-(\pi-\theta)\tan(\theta/2),\qquad
\partial_{M^2}K=-\frac{\pi-\theta}{8\pi^2\sin\theta}.
\]

The radial convolution formula

\[
K_n=\frac{4\pi}{n}\int_0^\pi d\theta\,\sin\theta\sin(n\theta)K(\theta)
\]

then yields $\partial_{M^2}K_n=-1/(2n^2)$. The bare spectral-zeta determinant consequently has

\[
\left.\partial_{M^2}\frac12\log\det K\right|_0
=-\sum_{n=1}^\infty n\bigg|_{\zeta}=\frac1{12}.
\]

More explicitly, $\partial_{M^2}\zeta_K(s)=2s4^s\zeta_R(-1-s)$ gives the same answer without informally summing the divergent series. This diagnostic is a statement about that bare off-shell spectral prescription. It does not establish a nonzero one-point function of the physical conformal primary, or a change of physical $C_T$.

In particular, it disproves the shortcut “the round-sphere Gaussian tadpole vanishes automatically.” Conformal source/contact completion and the auxiliary saddle must be combined before interpreting such a sphere Hessian. [Fraser-Taliente, arXiv:2507.16896v2](https://arxiv.org/html/2507.16896v2), section 4.1 and Appendix B, discusses critical tadpole tuning and zero-one-point conventions; it should not be read as authorizing an arbitrary sphere normalization.

The flat-space derivation establishes the physical $C_T$ without solving that off-shell problem. For an admissible conformal completion, its round-sphere metric Hessian must reproduce this same coefficient by the stress-tensor Ward identities. If a bare sphere calculation gives a mixing-dependent answer at this order, the curved source/contact prescription must be completed before using it as a CFT observable.

## Remaining condition

The algebraic rank result does not imply that the leading large-$N$ fixed manifold survives at finite $N$. Its mixing angles can be lifted, stability can restrict the allowed projector, and the $1/N$ gap can depend on mixing. A future counterexample search must identify an actual finite-rank conformal branch and compute the next correction; simply rotating otherwise identical critical scalar channels cannot change the order-one sign found here.
