# Abelian Chern Simons bound from Gaussian mixtures

Status, 2026-11-15: the intrinsic \(SU(10)_2\) candidate still has no controlled critical expansion, so this continuation moved to a distinct complex-measure family with fixed physical R charges. An analytic argument proves the target for standard compact \(\mathcal N=3\), \(U(1)_k\) Chern–Simons theory with one unit-charge hypermultiplet, at every integer \(|k|\geq1\). It uses a positive Gaussian-mixture representation and a Fourier identity for the actual stress insertion, rather than positivity of the localization measure. The new derivation awaits independent review.

## Physical integral

The family has one charge-\(+1\) and one charge-\(-1\) chiral, with physical charges \(r=1/2\) fixed by \(\mathcal N=3\) supersymmetry. The usual neutral adjoint chiral in the \(\mathcal N=3\) construction is integrated out by its Chern–Simons mass; at charge one its determinant and stress insertion do not add a real contribution. Use zero real masses and FI parameter and the full compact \(U(1)\) normalization.

Set

\[
f(x)=\frac1{2\cosh\pi x},\qquad
h(x)=\frac{\pi^2}{4}(1+4x^2)\operatorname{sech}^2(\pi x)
+\pi x\tanh(\pi x).
\]

The round partition function and dimensionless stress numerator are

\[
Z(k)=\int_{\mathbb R}e^{i\pi kx^2}f(x)\,dx,\qquad
N(k)=\int_{\mathbb R}e^{i\pi kx^2}h(x)f(x)\,dx,
\]

\[
F_k=-\log|Z(k)|,
\qquad
H_k:=\frac{\pi^4}{3}C_{T,k}
=\operatorname{Re}\frac{N(k)}{Z(k)}.
\tag{1}
\]

The hypermultiplet squashing insertion is the same directly differentiated determinant used in [the Abelian localization proof](abelian-localization.md); no \(\mathcal N\geq4\) axial-current identity is assumed here. The Chern–Simons Gaussian has no squashing derivative in the fixed-Coulomb-variable convention. Negative levels complex-conjugate both integrals.

The physical interpretation assumes the conventional unitary \(\mathcal N=3\) infrared theory. In its one-hypermultiplet presentation the quartic superpotential fixes the chiral charges, and there is no independent topological R mixing compatible with that supersymmetry. No topological factor is divided out and no one-form quotient is introduced. The \(k=1\) theory is already an exact anchor in [the rank-zero family calculation](computable-family.md#exact-low-level-value), which identifies it with the indicated \(\mathcal N=5\) example. The argument below covers the remaining levels without numerical scans.

## Fourier reduction of both observables

With Fourier phase \(e^{2\pi ipx}\), the identities already proved in [the Abelian note](abelian-localization.md#fourier-reduction) are

\[
\widehat f=f,\qquad \widehat{hf}=hf.
\]

Fresnel transformation therefore gives, for real \(k>0\),

\[
Z(k)=\frac{e^{i\pi/4}}{\sqrt{k}}Z(-1/k),\qquad
N(k)=\frac{e^{i\pi/4}}{\sqrt{k}}N(-1/k).
\]

These follow with a Gaussian regulator and its limit; the original integrands are absolutely integrable. In particular,

\[
\boxed{H_k=H_{1/k}.}
\tag{2}
\]

Thus every physical positive integer level can be estimated through the auxiliary interval \(0<t=1/k\leq1\). Noninteger \(t\) is only an integral parameter in this proof, not a new compact gauge theory.

## Gaussian mixture and monotone modulus

The product formula for \(\cosh\) gives a positive Gaussian mixture:

\[
f(x)=\frac12\prod_{n=0}^\infty
\left(1+\frac{x^2}{(n+1/2)^2}\right)^{-1}
=\frac12\mathbb E[e^{-Sx^2}],
\]

\[
S=\sum_{n=0}^\infty\frac{E_n}{(n+1/2)^2},
\]

where the \(E_n\) are independent unit-rate exponential variables. The positive sum is almost surely finite since its expectation is finite. Integrating gives

\[
Z(t)=\frac{\sqrt\pi}{2}\mathbb E[(S-i\pi t)^{-1/2}].
\]

Fubini is justified by \(\int f<\infty\), equivalently by finiteness of \(\mathbb E S^{-1/2}\).

In fact the modulus of this Gaussian transform decreases with \(|t|\). To see the sign directly, let \(s,r>0\), \(u=(\pi t)^2\), and define

\[
R=\sqrt{(s^2+u)(r^2+u)},\qquad A=sr+u.
\]

The positive real part of the paired kernel satisfies

\[
\left[\operatorname{Re}\frac1{\sqrt{s-i\pi t}\sqrt{r+i\pi t}}\right]^2
=\frac{R+A}{2R^2}.
\]

Its derivative with respect to \(u\) has the sign of

\[
R-R'(R+2A),\qquad
R'=\frac{s^2+r^2+2u}{2R}\geq1.
\]

Since \(A>0\), this sign is strictly negative. Averaging the positive paired kernel over two independent copies of \(S\) proves

\[
\boxed{|Z(t)|\text{ decreases with }|t|.}
\tag{3}
\]

The argument applies to any integrable positive Gaussian mixture of this form. It does not require the oscillatory measure itself to be positive.

## Uniform stress and sphere estimate

The exact Mordell integral at level one, already normalized in the rank-zero note, gives

\[
|Z(1)|=\sin(\pi/8).
\]

Hence (3) implies \(|Z(t)|\geq\sin(\pi/8)\) for \(0\leq t\leq1\). Since \(h(x)f(x)\geq0\), Fourier self-duality also gives

\[
|N(t)|\leq\int hf=\widehat{hf}(0)
=h(0)f(0)=\frac{\pi^2}{8}.
\]

Together with (2),

\[
\boxed{C_{T,k}\leq\frac3{8\pi^2\sin(\pi/8)}
=0.099286879578\ldots,\qquad |k|\geq1.}
\tag{4}
\]

The absolute sphere value is controlled independently, with its full gauge normalization:

\[
|Z(k)|\leq\int f=\frac12,
\qquad F_k\geq\log2.
\]

Consequently

\[
\boxed{
F_k-k_sC_{T,k}
\geq\log2-\frac{3k_s}{8\pi^2\sin(\pi/8)}
=0.026203703212\ldots>0.
}
\tag{5}
\]

The sign does not depend on the displayed decimals. For example, the elementary bounds \(\log2>0.69\), \(k_s<6.72\), \(\pi^2>9.8\), and \(\sin(\pi/8)>0.38\) make the subtracted term less than \(0.677\), leaving a gap greater than \(0.013\). These constant bounds follow from the elementary intervals already used elsewhere in the unit.

## Scope and continuation

This is an all-level analytic exclusion of a distinct complex-measure family. It is not an estimate of the \(SU(10)_2\) monopole dimension, and it does not transfer through an unproved scalar duality. The Fourier identity is applied to the stress insertion as well as the partition function, so equality of sphere values alone is not used to identify \(C_T\).

The Gaussian-mixture modulus lemma remains valid for positive powers of \(\operatorname{sech}\), but the simple self-dual numerator/denominator reduction used in (2) is special to the one-hypermultiplet calculation. No all-flavor theorem is asserted here. More general Abelian Chern–Simons matrices or non-Abelian oscillatory integrals require additional control of the transformed insertion and absolute sphere normalization.

The batch ended at Owner's compute cutoff after this derivation. No numerical process remains running. The intrinsic critical spectrum is still unknown, and the universal proposition remains unresolved.
