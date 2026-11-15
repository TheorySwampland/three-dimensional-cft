# Sphere curvature and stress recombination

Status, 2026-11-15: a local-to-nonlocal crossover gives an exact leading conformal-perturbation identity relating the local theory's physical $C_T$ to two derivatives of a canonically normalized sphere functional. The beta-function coefficient and the scalar two-point normalization cancel. This is a new differential formulation of the target for theories admitting the stated crossover, not a bound on the absolute sphere value. The derivation awaits independent review.

## Crossover and normalization

Let $\mathcal T$ be a local unitary three-dimensional CFT with one translation-generating stress tensor in the interacting sector under consideration. Choose a real scalar primary $\phi$ of dimension $\Delta$, and adjoin a generalized free scalar $\chi$ with

\[
\Delta_\chi=3-\Delta-\epsilon,
\qquad \mathcal O=\phi\chi,
\qquad \langle\mathcal O(x)\mathcal O(0)\rangle
=\frac{C_{\mathcal O}}{|x|^{6-2\epsilon}},
\quad C_{\mathcal O}>0.
\]

Deform the product by $g\mu^\epsilon\int\mathcal O$. Assume the relevant sources are critically tuned, there is no additional near-marginal mixing requiring a multicomponent flow, and an infrared conformal branch exists with

\[
\beta(g)=-\epsilon g+\beta_3g^3+O(g^5,\epsilon g^3),
\qquad \beta_3>0,
\qquad g_*^2=\frac\epsilon{\beta_3}+O(\epsilon^2).
\tag{1}
\]

The cubic OPE coefficient of $\mathcal O$ vanishes because the Gaussian $\chi$ has zero odd correlators. The existence and positivity assumptions in (1) are substantive: they do not follow for every scalar of every CFT merely from its unitarity bound.

Define the auxiliary reduced sphere functional by

\[
\mathscr F(\epsilon)
=F_{\mathrm{IR}(\mathcal T+\chi,g_*)}(S^3)
-F_\chi(S^3;3-\Delta-\epsilon).
\tag{2}
\]

The full coupled partition function and the known Gaussian factor use the same conformal path-integral prescription. At the endpoint,

\[
\mathscr F(0)=F(\mathcal T).
\]

Equation (2) does not remove a factor belonging to the target theory $\mathcal T$. It removes the auxiliary field added to define this particular family. It is the normalization used in [Fraser-Taliente, *Local CFTs extremise $F$*, arXiv:2604.15420v1](https://arxiv.org/html/2604.15420v1), equations (25), (51), and (107). The nonlocal theories away from zero are not members of the target class.

The coordinate $\epsilon$ is fixed by the engineering dimension of $\mathcal O$, not chosen arbitrarily along a curve. In the standard shadow construction it also equals the displacement of the interacting scalar dimension from its local value. Rescaling this coordinate would change the ratio of derivatives below.

## Sphere curvature

Conformal perturbation theory in the canonical sphere normalization gives

\[
\delta F(g)=\frac{\pi^4 C_{\mathcal O}}3
\left[-\frac\epsilon2g^2+\frac{\beta_3}{4}g^4\right]
+O(\epsilon^3)
\]

when evaluated at $g=O(\sqrt\epsilon)$. This is the $d=3$ specialization of equation (106) in the preceding source, including its four-point counterterm. Substituting (1),

\[
\boxed{
\mathscr F(\epsilon)
=F(\mathcal T)-\frac{\pi^4C_{\mathcal O}}{12\beta_3}\epsilon^2
+O(\epsilon^3),
\qquad
-\mathscr F''(0)=\frac{\pi^4C_{\mathcal O}}{6\beta_3}.}
\tag{3}
\]

The derivative is one-sided if only the infrared branch at $\epsilon>0$ is supplied. A smooth analytic continuation near the endpoint gives the same coefficient. In particular, the local sphere functional is a local maximum along this normalized family.

## Stress multiplet

Let $\widetilde T$ be the spin-two primary that continues the local stress tensor, and write

\[
\Delta_{\widetilde T}=3+\gamma_T(\epsilon).
\]

At the product point, the vector primary that can recombine with its divergence is

\[
V_\nu=\Delta\phi\partial_\nu\chi-(3-\Delta)\chi\partial_\nu\phi.
\]

Its radial norm follows from the two independent scalar factors and $\|P_\nu|\phi\rangle\|^2=2\Delta\langle\phi|\phi\rangle$:

\[
\langle V_\nu|V_\rho\rangle
=6\Delta(3-\Delta)C_{\mathcal O}\,\delta_{\nu\rho}.
\tag{4}
\]

The translation Ward identity fixes $\partial^\mu\widetilde T_{\mu\nu}=\pm(g/3)V_\nu+O(g^2)$ after the scalar descendant has been removed; the sign is irrelevant for the norm. This is the multiplet-recombination calculation of [Behan–Rastelli–Rychkov–Zan, arXiv:1703.05325v3](https://arxiv.org/html/1703.05325v3), section 3.1.3. Their coefficient $c_T$ satisfies $c_T=16\pi^2C_T$ in the present three-dimensional convention.

For completeness, the factor from the spin-two descendant can be read directly from the target projector. In $d$ dimensions,

\[
\sum_\mu\langle T_{\mu\nu}|T_{\mu\rho}\rangle
=C_T\frac{(d+2)(d-1)}{2d}\delta_{\nu\rho}.
\]

The conformal commutator cancels the norm at $\Delta_T=d$; its first dimension derivative is twice this trace. Hence at $d=3$,

\[
\|\partial\cdot\widetilde T\|^2
=\frac{10}{3}C_T\gamma_T+O(\gamma_T^2).
\]

Equating with $(g^2/9)$ times (4), and then using (1), yields

\[
\boxed{
\gamma_T(g)=\frac{\Delta(3-\Delta)C_{\mathcal O}}{5C_T}g^2+O(g^4),
\qquad
\gamma_T'(0)=\frac{\Delta(3-\Delta)C_{\mathcal O}}
{5C_T\beta_3}.}
\tag{5}
\]

Here $C_T$ is that of the local endpoint. Its order-$g^2$ change affects the divergence norm only at the next order. A product theory with several conserved stress tensors requires the corresponding mixing matrix; a perturbation of one factor cannot be used to infer the total $C_T$ of unperturbed spectator factors.

## Differential bridge

Eliminating $C_{\mathcal O}/\beta_3$ between (3) and (5) gives

\[
\boxed{
C_T(\mathcal T)=
\frac{6\Delta(3-\Delta)}{5\pi^4}
\frac{-\mathscr F''(0)}{\gamma_T'(0)}.}
\tag{6}
\]

Thus the target, for this crossover class, is equivalent to

\[
\boxed{
\mathscr F(0)\,\gamma_T'(0)
\geq\frac{6k_s\Delta(3-\Delta)}{5\pi^4}
[-\mathscr F''(0)].}
\tag{7}
\]

This form does not divide by the unknown sphere value, and keeps its full endpoint normalization. Since $\gamma_T'(0)>0$, cross multiplication preserves the inequality. It expresses the desired statement as a bound on a curvature relative to an intercept and a spectral slope, without an unknown four-point beta coefficient.

There is a useful normalization check in the ordinary critical-vector limit. The leading long-range sphere functional has $\mathscr F''=-N\pi^2/8+O(1)$ near $\Delta=1/2+O(1/N)$, and the leading spin-two bilinear has $\Delta_{\widetilde T}=2\Delta+2+O(1/N)$, giving $\gamma_T'=2+O(1/N)$. Equation (6) reproduces $C_T=3N/(32\pi^2)+O(1)$. This is a large-rank check through interacting theories, not a direct application to the exactly free scalar: the latter may have $\beta_3=0$ and lies outside (1).

## Remaining global input

The new extremization theorem supplies $\mathscr F'(0)=0$ and $\mathscr F''(0)<0$, but gives no relation of either derivative to the additive endpoint value $\mathscr F(0)$. Equation (6) makes that limitation quantitative. For example, adjoining a permitted topological tensor factor to $\mathcal T$ shifts the whole reduced sphere curve by its fixed positive free energy while leaving both derivatives and the local stress data unchanged. This is an actual theory operation, not an arbitrary sphere rescaling.

A proof via (7) therefore needs a global estimate on the canonically normalized crossover curve, such as a controlled comparison with another endpoint together with a bound on its curvature and spin-two slope. Local maximality, the sign of $\beta_3$, and multiplet recombination alone do not give such an estimate. The finite-coupling spectral-power parameter used in the pillow calculation is also a different family and cannot be substituted for $\epsilon$ without matching the actions and auxiliary normalization.

The useful new information is the cancellation in (6): future long-range sphere and bootstrap computations can target precisely the dimensionless combination in (7), with no separate determination of $\beta_3$. The universal proposition remains unresolved, and not every admissible CFT is known to possess the required crossover.

The subsequent [global crossover comparison](crossover-global-comparison.md) supplies the absolute integral when the branch reaches a specified Gaussian endpoint. It also proves that positive monotone two-point normalization, Gaussian domination, the leading endpoint perturbative coefficient, and elementary spin-two bounds do not alone imply the required slope-to-integral estimate. This sharpens the missing global input without constructing a violating CFT.
