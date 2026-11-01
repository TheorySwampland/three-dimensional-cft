# Abelian gauge theory localization bound

Status, 2026-11-01: analytic subfamily result, awaiting independent review. The universal nonsupersymmetric proposition remains unresolved. This argument treats arbitrary integer charge matrices in the specified Abelian Yang–Mills family, rather than a numerical list of quivers.

## Result and scope

Consider a three-dimensional \(\mathcal N=4\) theory with gauge group \(U(1)^r\), \(n\) hypermultiplets, no Chern–Simons or BF coupling, and integer charge matrix \(Q\in\mathbb Z^{n\times r}\) of rank \(r\). Work at zero mass and FI parameter, at the conformal origin, with the standard localization measure and all free or topological sectors retained. Assume the infrared theory has the usual superconformal R symmetry used by the localization formula. Neutral hypermultiplets are allowed. The statement concerns the admissible SCFTs so described; it is not an independent existence theorem for every possible ultraviolet presentation.

In the target stress-tensor convention,

\[
\boxed{F\geq c_{\mathrm{Ab}}C_T,\qquad
c_{\mathrm{Ab}}=\frac{4\pi^4\log2}{3(\pi^2+2)}
=7.58450852329211\ldots>k_s.}
\]

More explicitly,

\[
F\geq n\log2,\qquad
C_T\leq\frac{3n}{4\pi^2}+\frac{3\min(r,n-r)}{\pi^4},
\]

so that

\[
F-k_sC_T\geq
n\left[\log2-k_s\left(\frac3{4\pi^2}+\frac3{2\pi^4}\right)\right]
=0.0792506413158655\ldots\,n.
\]

The weaker universal target is therefore strict for every nonempty theory in this family. The coefficient \(c_{\mathrm{Ab}}\) is a convenient bound, not a proposed sharp endpoint.

## Localization input

Write \(q_i\) for the rows of \(Q\), \(x_i=q_i\cdot\sigma\), and

\[
f(x)=\frac1{2\cosh\pi x},\qquad
Z_Q=\int_{\mathbb R^r}d^r\sigma\prod_{i=1}^n f(x_i).
\]

The hypermultiplet determinant and its squashing derivative follow from [Chang–Fluder–Lin–Shao–Wang, arXiv:1910.03600v2, equations (A.7), (A.10)–(A.13), and (A.17)](https://arxiv.org/html/1910.03600v2#A1). In the same paper, (2.1) includes a factor \((4\pi)^{-2}\), so its central charge must be divided by \(16\pi^2\) to obtain the target convention. Abelian vector multiplets have no roots or Vandermonde determinant. The exact result is

\[
C_{T,Q}=\frac3{\pi^4}\left\langle\sum_{i=1}^n h(x_i)\right\rangle_Q,
\]

\[
h(x)=\frac{\pi^2}{4}(1+4x^2)\operatorname{sech}^2(\pi x)
+\pi x\tanh(\pi x).
\]

The first squashing derivative vanishes for each hypermultiplet determinant at the round sphere, so no covariance of first derivatives is omitted. The expectation uses the positive normalized measure defining \(Z_Q\). A free hypermultiplet has \(F=\log2\), \(C_T=3/(4\pi^2)\), and \(h(0)=\pi^2/4\), fixing the normalization directly.

Because \(Q\) has full rank, \(\sum_i|q_i\cdot\sigma|\) is a norm on \(\mathbb R^r\). The measure decays exponentially in every direction. The integrations by parts and differentiated integrals below consequently have vanishing boundary contributions.

## Sphere bound

Choose \(r\) linearly independent rows, forming an integer matrix \(Q_B\) with determinant nonzero. Bound every other factor by \(f(x)\leq1/2\), then change variables to \(Q_B\sigma\):

\[
Z_Q\leq 2^{-(n-r)}\frac1{|\det Q_B|}
\prod_{a=1}^r\int_{\mathbb R} f(x_a)\,dx_a
=\frac{2^{-n}}{|\det Q_B|}\leq2^{-n}.
\]

Here \(\int f=1/2\), and the nonzero integer determinant has modulus at least one. This proves \(F_Q\geq n\log2\), without assuming that the gauge action is faithful. For \(r=0\), the same statement is equality for free hypermultiplets.

## Stress response

The dilation integration-by-parts identity gives

\[
0=\int d^r\sigma\,\nabla_\sigma\cdot
\left(\sigma\prod_i f(x_i)\right),
\qquad
\left\langle\sum_i\pi x_i\tanh\pi x_i\right\rangle_Q=r.
\]

Moreover,

\[
(1+4x^2)\operatorname{sech}^2(\pi x)\leq1,
\]

since \(\cosh^2\pi x=1+\sinh^2\pi x\geq1+\pi^2x^2\geq1+4x^2\). Thus

\[
C_{T,Q}\leq\frac3{\pi^4}\left(r+\frac{n\pi^2}{4}\right).
\]

This estimate alone is sufficient when the gauge rank is not too large relative to \(n\). An exact Fourier reduction gives the complementary estimate and removes that restriction.

## Fourier reduction

Use the Fourier convention \(\widehat g(y)=\int dx\,e^{2\pi ixy}g(x)\). The elementary hyperbolic-secant transform obeys \(\widehat f=f\). Crucially, its stress insertion is also self-dual:

\[
\widehat{hf}=hf.
\]

This can be checked analytically without a claim about non-BPS mirror symmetry. The identities

\[
f'=-\pi\tanh(\pi x)f,\qquad
f''=\pi^2f-2\pi^2\operatorname{sech}^2(\pi x)f
\]

give

\[
hf=\left[\frac{\pi^2}{8}
+\frac18(-\partial_x^2+4\pi^2x^2)
-\frac12\partial_x x^2\partial_x\right]f.
\]

The displayed differential operator commutes with this Fourier transform. In particular, \(-\partial_x^2+4\pi^2x^2\) is invariant, while \(\partial_x x^2\partial_x\) transforms to \(y\partial_y^2y=\partial_y y^2\partial_y\). All functions involved are Schwartz, so the integrations by parts are legitimate.

Let \(K\in\mathbb Z^{n\times(n-r)}\) be a basis matrix for the integer kernel of \(Q^T\), and let \(d\) be the positive greatest common divisor of the \(r\)-by-\(r\) minors of \(Q\). Fourier transformation of each factor gives

\[
Z_Q=\int d^ny\,\delta^r(Q^Ty)\prod_i f(y_i)
=\frac{\sqrt{\det K^TK}}{\sqrt{\det Q^TQ}}Z_K
=\frac1d Z_K.
\]

The lattice factor is essential. To see the last equality, complementary maximal minors of an integer kernel basis are the maximal minors of \(Q\), up to signs and a common division by \(d\); the Cauchy–Binet formula then gives \(\det K^TK=\det Q^TQ/d^2\). Equivalently it follows from Smith normal form and primitive lattice covolumes. Empty determinants are one at rank zero.

Performing exactly the same transformation on one factor \(h f\) and summing over its position gives

\[
\int d^r\sigma\sum_i h(x_i)\prod_j f(x_j)
=\frac1d\int d^{n-r}t\sum_i h((Kt)_i)\prod_j f((Kt)_j).
\]

Consequently

\[
C_{T,Q}=C_{T,K},\qquad F_Q=F_K+\log d.
\]

This is an identity for both localized observables, including their global sphere normalization. It is compatible with Abelian mirror symmetry, whose charge-lattice construction is reviewed in [Bullimore–Dimofte–Gaiotto, arXiv:1503.04817v2, §3.3](https://arxiv.org/html/1503.04817v2#S3.SS3), but the bound only needs the integral identities just proved. No equality of round partition functions alone is being used to infer equality of stress coefficients.

Applying the stress estimate to \(K\), of rank \(n-r\), and also to \(Q\) yields the stated bound with \(\min(r,n-r)\). The integer \(d>1\) associated with an ineffective finite gauge kernel increases \(F_Q\); it is never divided away in the claimed result.

## Final comparison

Since \(\min(r,n-r)\leq n/2\), combining the two inequalities proves \(F_Q\geq c_{\mathrm{Ab}}C_{T,Q}\). Its coefficient is strictly larger than the target coefficient because

\[
c_{\mathrm{Ab}}-k_s
=2\zeta(3)-\frac{8\pi^2\log2}{3(\pi^2+2)}>0.
\]

Even \(\zeta(3)>1\) and \(\log2<3/4\) suffice for the last sign. The argument is analytic for arbitrary full-rank integer charges and finite \(n,r\); no large-rank expansion or numerical quadrature enters its sign.

## Scope of continuation

The positivity and root-free Abelian measure are used essentially. Chern–Simons phases, non-Abelian vector determinants, arbitrary \(\mathcal N=2\) charge assignments, and nonsupersymmetric theories are not covered. The constant is also not sharp: unit-charge SQED satisfies a stronger bound, but that refinement is unnecessary for excluding this whole family as a counterexample source.

The companion [program](abelian-localization.py) evaluates one-dimensional examples and the exact constants. It illustrates the normalization, including a nonprimitive charge vector, rather than replacing the proof.
