# Modular nuclearity and sphere normalization

Research date: 2026-11-01. This is a new proof-route investigation. It gives an exact normalization obstruction and a repaired information-theoretic estimate. It proves neither the universal sphere bound nor a CFT counterexample. The derivations below await independent review.

## Source

The operator-algebra route was checked against three primary sources:

- [Panebianco–Wegener, arXiv:2110.05823v3](https://arxiv.org/html/2110.05823v3), especially Theorem 25: modular nuclearity controls finite separated-region mutual information. This theorem does not identify the renormalized sphere amplitude.
- [Chen–Lashkari–Leung, arXiv:2512.25062v2](https://arxiv.org/html/2512.25062v2), equations (6), (8), (10), and Section 4: characteristic operators of ball inclusions recover the cylinder conformal Hamiltonian. Their traces are thermal traces on the radial Hilbert space.
- [Ceyhan–Faulkner, arXiv:2510.24042v1](https://arxiv.org/html/2510.24042v1), equations (2), (7)–(13), and (21)–(30): a nuclear decomposition gives a separable positive functional dominating the vacuum. Their equation (26), used to obtain the stronger stated bound (30), has the elementary defect described below. The conclusion (30) is not disproved here; that argument does not establish it.

## Normalization

Let the physical hemisphere state be

\[
 |\Psi_B\rangle=Z(S^3)^{1/2}|\Omega\rangle,
 \qquad \langle\Omega|\Omega\rangle=1,
\]

with phases fixed on the reflection double, so that the squared norm is the positive sphere amplitude. In the notation relevant to the target, this norm is \(e^{-F}\).

For a local algebra \(\mathcal A\), the Tomita operator is defined by

\[
 S_\Omega(a\Omega)=a^*\Omega.
\]

Replacing \(\Omega\) by any positive scalar multiple leaves this densely defined operator unchanged: both its domain vectors and its assigned values acquire the same scalar. Consequently \(\Delta_\mathcal A=S_\Omega^*S_\Omega\), its modular conjugation, every characteristic operator built from modular operators of nested balls, and all their trace norms are unchanged.

For example, whenever the indicated product is closable and trace class,

\[
 \mathcal X_{A,B}
 =\overline{\Delta_A^{-1/4}\Delta_{B'}^{1/4}},
 \qquad
 \operatorname{Tr}|\mathcal X_{A,B}|
\]

contains no hemisphere normalization. A Banach-to-Hilbert nuclearity map \(a\mapsto\Delta_B^{1/4}a\Psi_B\) does scale with \(\|\Psi_B\|\), but dividing by the norm to define a vacuum state removes exactly that factor. It does not give an independent estimate of the factor.

The cylinder trace has the same feature:

\[
 Z_{\mathrm{rad}}(\beta)
 =\operatorname{Tr}_{\mathcal H(S^2)}e^{-\beta D}
 =1+\sum_{i>0}e^{-\beta\Delta_i}.
\]

The coefficient one of the unique vacuum follows from the Hilbert-space trace, and is not \(Z(S^3)\). Recovering \(D\) from nested-ball modular operators therefore does not recover the hemisphere norm.

This observation does not license an independent change of sphere normalization in an admissible full CFT. The omitted gluing data remain constrained by full sewing. It also does not rule out a lower bound on \(F\) from normalized local data: different global completions can have a common lower envelope. It identifies why the nuclearity identities alone do not already supply that bound.

## Product domination lemma

The following elementary estimate is useful for correctly transporting nuclearity data into an information bound. Suppose a normalized bipartite state \(\omega\) admits a separable positive domination

\[
 \omega\leq\sigma
 =\sum_j w_j\,\alpha_j\otimes\beta_j,
 \qquad w_j\geq0,
\]

where \(\alpha_j,\beta_j\) are normalized positive functionals and
\(W=\sum_j\sqrt{w_j}<\infty\). Define

\[
 \alpha=W^{-1}\sum_j\sqrt{w_j}\alpha_j,
 \qquad
 \beta=W^{-1}\sum_j\sqrt{w_j}\beta_j.
\]

All off-diagonal product terms are positive, hence

\[
 W^2\alpha\otimes\beta
 =\sum_{j,k}\sqrt{w_jw_k}\,\alpha_j\otimes\beta_k
 \geq\sigma\geq\omega.
\]

It follows directly that

\[
 \boxed{
 I(\omega)\leq I_{\max}(\omega)\leq2\log W.
 }
\]

Here \(I_{\max}\) minimizes max-relative entropy over product states. The ordinary mutual-information bound follows because relative entropy is no greater than max-relative entropy and its product-state minimizer is the product of the marginals. The argument works first for finite sums and extends by convergence of the positive functionals; the standard split setting supplies the tensor product of the separated algebras.

## A defect in the proposed sharper estimate

For the perfectly correlated classical state

\[
 R=\sum_i p_i|ii\rangle\langle ii|,
 \qquad p_i>0,\quad\sum_i p_i=1,
\]

the exact value under the definition used above is

\[
 \boxed{I_{\max}(R)=2\log\sum_i\sqrt{p_i}.}
\]

To prove the lower bound, dephase any candidate product state, with diagonal probabilities \(a_i,b_i\). The order inequality \(R\leq\lambda a\otimes b\) implies \(p_i\leq\lambda a_i b_i\). Therefore

\[
 \sum_i\sqrt{p_i}
 \leq\sqrt\lambda\sum_i\sqrt{a_ib_i}
 \leq\sqrt\lambda.
\]

Equality is obtained with
\(a_i=b_i=\sqrt{p_i}/\sum_k\sqrt{p_k}\).

This is not bounded above by \(-\log\max_i p_i\). For example, for \(p=(0.99,0.01)\), the exact value is \(\log(1+2\sqrt{0.0099})\), which exceeds \(-\log0.99\). For the duplicated flags in equation (26) of the Ceyhan–Faulkner source, take probabilities \(q_{i,\pm}=p_i/2\). The exact value becomes

\[
 \log2+2\log\sum_i\sqrt{p_i},
\]

whereas their proposed upper bound is \(\log2-\log\max_i p_i\). The same example violates that intermediate step. This finite classical example diagnoses a proof step; it is not offered as a CFT counterexample or as a counterexample to their final thermal inequality.

## Repaired nuclearity estimate

Keep the nuclear decomposition and polar-decomposition domination of equations (7)–(13) in that source. Write the singular values as

\[
 \lambda_i=e^{-\beta\Delta_i},\qquad
 a_i=\|\eta_i\|^2\|\xi_i\|^2\leq1.
\]

Its dominating functional has two product terms of weight \(\lambda_i a_i/2\) for each \(i\). Applying the product-domination lemma gives

\[
 W=\sqrt2\sum_i\sqrt{\lambda_i a_i}
 \leq\sqrt2\,Z_{\mathrm{rad}}(\beta/2),
\]

and thus the valid replacement

\[
 \boxed{
 I(A:B)\leq\log2+2\log Z_{\mathrm{rad}}(\beta/2).
 }
\]

This requires trace-class control at \(\beta/2\), which is available whenever the CFT thermal trace is finite at every positive inverse temperature. It differs from the proposed equation (30) by the essential factor two in temperature.

The unique vacuum improves the estimate. Its singular vectors are \(\Omega\), its two polar terms coincide, \(a_0=1\), and \(\lambda_0=1\). Merge these equal product terms before applying the lemma. Then

\[
 W\leq1+\sqrt2\,[Z_{\mathrm{rad}}(\beta/2)-1],
\]

so that

\[
 \boxed{
 I(A:B)\leq
 2\log\{1+\sqrt2\,[Z_{\mathrm{rad}}(\beta/2)-1]\}.
 }
\]

Unlike the estimate with an additive \(\log2\), this upper bound vanishes when the thermal trace tends to its vacuum contribution. Neither version contains an absolute sphere normalization.

## Remaining datum

The useful information in these methods is the spectrum, inclusion geometry, normalized correlations, and finite separated-region information. To obtain the desired universal statement, one must additionally control the norm of the ball preparation map

\[
 B:\mathbb C\longrightarrow\mathcal H(S^2),
 \qquad B(1)=\Psi_B,
 \qquad \|B\|^2=e^{-F}.
\]

The required direction is an upper bound on this norm in terms of the stress normalization. Normalized modular operators and cylinder traces do not supply such an upper bound. Sphere-boundary sewing also leaves a common homogeneous factor, as recorded in the companion sphere-sewing note. A further relation sensitive to the full completion is needed, rather than another identity recovering the conformal Hamiltonian from modular flow.
