# Replica defect route

Status: third exploration batch, 2026-11-01. The universal proposition is unresolved. This note derives a replica identity retaining the sphere normalization, then isolates why several CFT-specific positivity and defect-RG arguments do not yet constrain it. The derivations await independent review. No new theory counterexample is asserted.

## Circular normalization

Use the canonical replica sewing of the full theory, matched to the sphere convention of the problem. Write the universal circular Rényi term as $S_n^{\rm univ}=-F_n$, with $F_1=F$, and define the renormalized circular twist amplitude

\[
a(n):=\log\langle\tau_n(S^1)\rangle_{\rm univ}=(n-1)F_n.
\]

At integer $n>1$, $\tau_n$ is a permutation monodromy line in the replicated theory. Analytic continuation near one is required for the derivatives below; it is not automatically a unitary defect CFT at noninteger $n$.

The universal Rényi derivative and the twist stress/displacement identities give

\[
a(1)=0,\qquad a'(1)=F,\qquad
a''(1)=-\frac{\pi^4}{6}C_T,
\]

\[
h_1=C_D(1)=0,\qquad
h'_1=\frac{\pi^3}{24}C_T,\qquad
C_D'(1)=\frac{\pi^2}{2}C_T.
\]

Here $h_n$ is defined using the total replicated stress tensor and $\langle D_i(t)D_j(0)\rangle_n=C_D(n)\delta_{ij}/|t|^4$. The sources are [Perlmutter, 1308.1083v3](https://arxiv.org/abs/1308.1083v3), [Hung–Myers–Smolkin, 1407.6429](https://arxiv.org/html/1407.6429), equations (23)–(24), and [Bianchi–Meineri–Myers–Smolkin, 1511.06713](https://arxiv.org/html/1511.06713), equations (2.15)–(2.16). Only the derivative relation at $n=1$ is used; the proposed proportionality between $C_D(n)$ and $h_n$ at general $n$ is not assumed.

The original conjecture is therefore exactly

\[
\boxed{a'(1)\geq-\frac{6k_s}{\pi^4}a''(1)}
\]

or, equivalently, $a'(1)\geq(2k_s/\pi^2)C_D'(1)$. The quantity needing control is the first replica derivative of an absolute circular amplitude, not merely a positive displacement norm.

## An identity with an integration constant

The thermal representation allows an exact relation between the whole circular Rényi function and the twist weight. Let $W(n)$ denote the universal part of $-\log Z(S^1_{2\pi Rn}\times H^2_R)$ in the matched replica prescription. The universal hyperbolic volume is $-2\pi R^2$. With energy density $\mathcal E_n=\mathcal E(T_0/n)$ and $T_0=(2\pi R)^{-1}$,

\[
W'(n)=-4\pi^2R^3\mathcal E_n,
\qquad
h_n=\pi nR^3(\mathcal E_1-\mathcal E_n).
\]

Consequently

\[
W'(n)-W'(1)=4\pi\frac{h_n}{n}.
\]

Since $a(n)=nW(1)-W(n)$ and $a'(1)=F$ in the matched prescription, integration gives

\[
\boxed{
a(n)=(n-1)F-4\pi\int_1^n\frac{h_q}{q}\,dq,
\qquad
F_n=F-\frac{4\pi}{n-1}\int_1^n\frac{h_q}{q}\,dq.
}
\]

Differentiating reproduces $a''(1)=-4\pi h'_1$. This derivation uses the energy identity in equation (23) of Hung–Myers–Smolkin and elementary thermodynamic differentiation; no bound on the thermal response is assumed.

The relation exposes a limitation: even complete knowledge of the local twist stress weight $h_n$ determines the circular amplitude only up to the linear term $(n-1)F$. A value of the canonical amplitude at another replica index, or another global sewing condition, is still needed. If boundary or topological contributions are omitted from the thermal prescription, this identity must first be completed to the full sphere convention; an apparent integration constant must not be assigned arbitrarily.

For example, a decoupled modular TQFT changes $F_n$ by the constant $\log\mathcal D$ for the standard simply connected replica region, while leaving the local stress and displacement responses unchanged. It changes $a(n)$ by $(n-1)\log\mathcal D$, exactly the undetermined linear term. This is a consistency check on the identity, not a counterexample: such factors increase the target gap.

## Relative entropy removes that constant

At a common ultraviolet cutoff let

\[
a_\epsilon(n)=\log\operatorname{Tr}\rho^n,
\qquad \rho_n=\frac{\rho^n}{\operatorname{Tr}\rho^n}.
\]

Direct evaluation of the logarithms of the density matrices gives

\[
S(\rho_n\Vert\rho_m)
=(n-m)a_\epsilon'(n)-a_\epsilon(n)+a_\epsilon(m).
\]

Every linear shift $a(n)\mapsto a(n)+(n-1)c$ cancels in this expression. Thus taking its universal part and using the twist identity yields

\[
S(\rho_n\Vert\rho_1)_{\rm univ}
=4\pi\left[\int_1^n\frac{h_q}{q}\,dq
-\frac{n-1}{n}h_n\right],
\]

with no $F$. This is an exact obstruction to deriving the desired sphere normalization from relative-entropy inequalities among these replica-weighted states alone.

There is a second issue with such an argument: positivity is an inequality for the full regulated relative entropy, not automatically for its constant term. Expanding the universal part near one gives

\[
S(\rho_{1+\delta}\Vert\rho_1)_{\rm univ}
=-\frac{\pi^4}{12}C_T\delta^2+O(\delta^3),
\]

which is negative in every nontrivial unitary CFT. The positive perimeter divergence compensates it. This sign follows from actual CFT Ward identities and prevents treating the renormalized constant as an independently positive relative entropy.

More generally, normalized modular operators, relative entropies, and connected local defect correlators are insensitive to the same circular normalization. A successful modular-inclusion argument would need an additional operation that fixes it, rather than another inequality among quantities in which it already cancels.

## Replica continuation is not two-sided defect unitarity

For a nontrivial unitary bulk theory, $C_T>0$ and

\[
C_D(1+\delta)=\frac{\pi^2}{2}C_T\delta+O(\delta^2).
\]

Therefore $C_D(n)<0$ for real $n<1$ sufficiently close to one. A reflection-positive line defect would require a nonnegative displacement two-point coefficient. Hence the analytic replica continuation cannot be a two-sided family of reflection-positive line-defect CFTs around $n=1$.

This does not contradict positivity of a thermal density matrix at temperature $T_0/n$: the continued cone construction and a local line defect in a fixed replicated flat-space CFT are different descriptions with different positivity domains. It does rule out importing ordinary unitary-defect bootstrap inequalities to both sides of $n=1$ and differentiating them as though the same unitary defect family existed there. Integer-replica unitarity by itself does not establish that continuation.

## Why the line defect theorem does not supply the bound

For an ordinary line-defect RG flow in a fixed ambient CFT, the defect entropy obeys a gradient formula of the form

\[
\frac{ds_D}{d\log R}
=-R^2\int d\phi_1d\phi_2\,[1-\cos(\phi_1-\phi_2)]
\langle\Theta_D(\phi_1)\Theta_D(\phi_2)\rangle_c\leq0,
\]

where $\Theta_D=\beta^I\widehat O_I$ is the defect trace. At a fixed point $s_D=\log g_D$. This is the line-defect theorem of [Cuomo–Komargodski–Raviv-Moshe, 2108.01117](https://arxiv.org/html/2108.01117), equations (15)–(19).

Two distinct obstructions prevent identifying this formula with the desired replica derivative:

* The displacement $D_i$ is a transverse vector of protected dimension two. The trace $\Theta_D$ is the scalar measuring an RG beta function. At a conformal twist defect $\Theta_D=0$ while $C_D(n)$ can be nonzero. Substituting displacement for the trace changes the theorem.
* At fixed integer $n$, the twist line obeys $\mathcal O_k(\theta+2\pi)=\mathcal O_{k+1}(\theta)$. A defect-local RG flow retains this permutation monodromy. It cannot end at the ordinary identity line, which has trivial monodromy, while preserving the same ambient replica theory and holonomy. Varying $n$ changes the ambient theory and the monodromy; it is not a line RG coupling.

The second statement follows by transporting a bulk insertion around a loop that stays outside the support of the defect perturbation. Its permutation action is unchanged by local counterterms on the core.

### A genuine defect counterexample to the generic auxiliary bound

The tempting intermediate inequality $\log g_D\geq\alpha C_D$, with positive universal $\alpha$, is false for general unitary conformal line defects. A nontrivial RG flow from the identity line gives $\log g_{\rm IR}<0$ by the gradient formula. If the endpoint has a nonzero scalar one-point profile, translation of the line gives the integrated Ward identity

\[
\int dt\,\langle D_i(t)\mathcal O(x)\rangle_D
=\pm\partial_{x_i}\langle\mathcal O(x)\rangle_D\neq0.
\]

The displacement is therefore non-null, so reflection positivity implies $C_D>0$.

The three-dimensional critical $O(N)$ pinning line realizes this mechanism. [Cuomo–Komargodski–Mezei, 2112.10634v2](https://arxiv.org/html/2112.10634v2), equations (1.7)–(1.8), finds a nonzero order-parameter profile and $\log g=-0.153673N+O(1)$; its flow starts from the identity line. Finite-Ising calculations independently give $g=0.602(2)$ in [Zhou–Gaiotto–He–Zou, 2401.00039v3](https://arxiv.org/abs/2401.00039v3). These support the same sign mechanism in actual three-dimensional defect CFTs. They do not violate the sphere proposition, which concerns the bulk theory and the canonical replica construction.

Thus a proof through defects must use a property specific to replica sewing, beyond general line-defect unitarity and RG monotonicity.

## Fusion and conformal concavity

Fusing a twist with its inverse removes net monodromy, but that alone does not fix the finite fusion normalization or select the identity as the dominant endpoint. The singular interaction must be subtracted consistently. The general treatment [Diatlyk–Khanchandani–Popov–Wang, 2404.05815](https://arxiv.org/html/2404.05815) does not establish the required replica statement; its main construction excludes monodromy defects and discusses them as a further direction.

A recent, genuinely conformal Hilbert-space inequality is the cusp concavity of [Lanzetta–Moult–Wang, 2609.04302v1](https://arxiv.org/html/2609.04302v1): the affine ground-state energy $\sqrt u\,\Gamma(\theta(u))$, with $u=\tan^2(\theta/4)$, is concave. The smooth cusp coefficient is controlled by displacement data. However, extracting a cusp energy from an eye amplitude of the form

\[
Z_{\rm eye}(T,\theta)\sim A(\theta)e^{-2T\Gamma(\theta)}
\]

discards the finite factor $A(\theta)$ as $T\to\infty$. The variational inequality therefore controls energies and fusion singularities, rather than the finite circular amplitude needed for $F$. An amplitude estimate in the canonical replica normalization would be additional information.

## Next target

The most focused remaining possibility is a sewing or fusion inequality for **unnormalized canonical permutation-twist amplitudes**, retaining their finite normalization and relating it to displacement response. In the notation above it must constrain the coefficient of $(n-1)$, not merely $h_n$, $C_D(n)$, cusp energies, or relative entropies. A replica-specific identity-channel normalization or a positive finite amplitude sum rule could supply such an ingredient. No such inequality has been derived in this batch.
