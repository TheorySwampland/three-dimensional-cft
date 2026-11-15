# Fock compression of the tilted transfer kernel

## Status

The general-rank stress-tilted kernel admits an exact contraction into an exterior power of a modified one-particle kernel. This gives a valid operator comparison, but its one-particle coupling is amplified by the particle number. The immediate norm bound therefore does not prove the desired contraction. A universal argument using only independent Gram features cannot remove this amplification.

The separate [focused rank-three variational test](tilted-link-variational.md) found no operator violation near the configuration that defeated the scalar permanent majorant. Its values are numerical diagnostics, not upper bounds on the full operator. The rank-two theorem remains established; general rank remains unresolved. These new derivations await independent review.

## Gram feature

Use the notation of [the stress-tilted transfer construction](quiver-stress-tilt.md). There are Hilbert-space vectors \(u_x\in\mathcal H\) and \(v_x\in\mathcal J\) such that

\[
\langle u_x,u_y\rangle=k(x-y),
\qquad
\langle v_x,v_y\rangle=a(2\pi(x-y)).
\]

Their existence follows from the positive Fourier transforms already established in this unit. For a configuration \(x=(x_1,\ldots,x_N)\), set

\[
U_x=u_{x_1}\wedge\cdots\wedge u_{x_N},
\qquad V_x=\sum_{i=1}^Nv_{x_i}.
\]

In bosonic Fock space, use the unnormalized exponential vector

\[
\operatorname{Exp}(f)=\bigoplus_{m\geq0}\frac{f^{\otimes m}}{\sqrt{m!}},
\qquad
\langle\operatorname{Exp}(f),\operatorname{Exp}(g)\rangle=e^{\langle f,g\rangle}.
\]

The middle factor of the tilted kernel is the Gram kernel of

\[
U_x\otimes\operatorname{Exp}(\sqrt\alpha V_x):
\qquad
\mathcal G_{\alpha,N}(x,y)
=D_N(x,y)e^{\alpha\sum_{i,j}a(2\pi(x_i-y_j))}.
\]

The full transfer operator is

\[
T_{\alpha,N}=e^{\alpha N}M_\alpha\mathcal G_{\alpha,N}M_\alpha,
\qquad
(M_\alpha f)(x)=e^{\alpha B(x)}f(x),
\quad
B(x)=\sum_{i<j}b(2\pi(x_i-x_j)).
\]

## Common-mode compression

Take \(N\) copies of the bosonic feature space. A unitary change of modes sends their normalized sum to the first mode. Project the other \(N-1\) modes onto the vacuum. The resulting map has norm at most one and acts on exponential vectors by

\[
\bigotimes_{i=1}^N\operatorname{Exp}(w_i)
\longmapsto
\operatorname{Exp}\left(\frac1{\sqrt N}\sum_iw_i\right).
\]

This map is invariant under permutations of the input modes. Apply it after separating the \(\mathcal H\) and bosonic factors in the exterior product

\[
\bigwedge_{i=1}^N
\left[u_{x_i}\otimes\operatorname{Exp}(\sqrt{N\alpha}\,v_{x_i})\right].
\]

Antisymmetrization remains entirely in \(\mathcal H\), and the output is exactly \(U_x\otimes\operatorname{Exp}(\sqrt\alpha V_x)\). With the usual wedge convention, both wedge Gram kernels are determinants, so no extra factorial occurs. Comparison of the input and output Gram matrices proves

\[
\boxed{
\mathcal G_{\alpha,N}\preceq
\bigwedge^N\mathcal K_{N\alpha},
\qquad
\mathcal K_\beta(x,y)=k(x-y)e^{\beta a(2\pi(x-y))}.}
\tag{1}
\]

This is a Loewner comparison, not a pointwise comparison with a permanent. It holds first for finite Gram matrices and then for the corresponding bounded integral operators by integrating quadratic forms. The scalar kernel \(\mathcal K_\beta\) is positive semidefinite, nonnegative and integrable.

## Limitation of the direct norm bound

Since \(0\leq b\leq1\), equation (1) yields

\[
\boxed{
\|T_{\alpha,N}\|
\leq e^{\alpha N^2}
\left[\int_{\mathbb R}k(x)e^{N\alpha a(2\pi x)}dx\right]^N.}
\tag{2}
\]

The scalar convolution norm equals its integral. The crude bound on that integral reduces (2) to

\[
\|T_{\alpha,N}\|\leq2^{-N}e^{\alpha(1+a_0)N^2},
\]

which is insufficient for contraction. Thus (1) gives additional structure but does not itself improve the decisive large-rank estimate.

The amplified coupling has an intrinsic explanation for a feature-only comparison. Suppose the fermionic vectors are orthonormal while all bosonic vectors equal the same nonzero \(v\). The collective output then has squared bosonic norm \(e^{\alpha N^2\|v\|^2}\). An exterior input with one-particle coupling \(\beta\) has squared norm \(e^{\beta N\|v\|^2}\). A universal contraction between these inputs and outputs requires \(\beta\geq N\alpha\).

This argument concerns unrestricted Gram features. It does not rule out a better bound using the specific relationship between the Cauchy features \(u_x\) and stress features \(v_x\). In the physical kernel, near-coincident features also suppress the fermionic exterior product; that joint information is lost by the universal compression.

## Zero-tilt density-mode identity

The same structure gives an exact starting point that avoids a finite-\(\alpha\) estimate. Let \(D_N=\bigwedge^N\mathcal K_0\), and let \(\rho_p\) be multiplication by \(\sum_i e^{2\pi ipx_i}\) on the ordered chamber. Define the positive Fourier measures

\[
d\nu_a(p)=\frac{\widehat a(p)}{2\pi}\,dp,
\qquad d\nu_b(p)=\frac{\widehat b(p)}{2\pi}\,dp.
\]

Thus \(\int d\nu_a=a_0\) and \(\int d\nu_b=b(0)=1\). Direct differentiation of the exact transfer kernel gives

\[
T'_{0,N}=ND_N+BD_N+D_NB
+\int d\nu_a(p)\,\rho_pD_N\rho_p^*.
\]

The root multiplier is

\[
B=\frac12\int d\nu_b(p)(\rho_p\rho_p^*-N I).
\]

Consequently the explicit rank term cancels, leaving

\[
\boxed{
T'_{0,N}
=\frac12\int d\nu_b(p)\,\{\rho_p\rho_p^*,D_N\}
+\int d\nu_a(p)\,\rho_pD_N\rho_p^*.}
\tag{3}
\]

All density modes are bounded at fixed particle number, and the Fourier measures are finite, so the displayed operator integrals are well defined. Under the antisymmetric full-space representation, \(D_N\) is diagonal in the free-fermion momentum basis and \(\rho_p\) is the second-quantized one-particle momentum shift. Equation (3) retains the exact exchange structure that scalar permanent bounds discard.

The next useful step is to control the density-mode insertions in (3) under the actual boundary or anchored trace, or to combine (1) with a fermionic exclusion estimate before taking a scalar norm. The completed rank-three variational test does not justify either a contraction theorem or a claim that contraction fails. No further rank or configuration scan has been performed.
