# Orthogonal and symplectic localization bound

## Result and scope

The positive-localization method extends analytically to good three-dimensional \(\mathcal N=4\) fundamental SQCD with gauge groups \(SO(2n)\), \(SO(2n+1)\), and \(USp(2n)\). Here \(M\) counts **full** hypermultiplets in the defining representation, with no Chern–Simons or BF coupling, and all masses and FI parameters set to zero. The conformal origin and the standard superconformal R symmetry are understood. The good ranges treated below are

\[
\begin{array}{c|c|c|c}
G& M\text{ range}&H:=\dim_{\mathbb C}R_{\rm hyper}&\dim G\\
\hline
SO(2n)&M\geq2n-1&2nM&n(2n-1)\\
SO(2n+1)&M\geq2n&(2n+1)M&n(2n+1)\\
USp(2n)&M\geq2n+1&2nM&n(2n+1)
\end{array}
\]

For every finite rank in these ranges, within this localization/SCFT framework,

\[
\boxed{F\geq c_{\rm Ab}C_T\qquad
\text{for all three stated classical-group families},}
\]

\[
c_{\rm Ab}=\frac{4\pi^4\log2}{3(\pi^2+2)}
=7.58450852329\ldots>k_s.
\]

Thus these whole good-SQCD families obey the target. This is a subfamily result, not a proof for arbitrary quivers or all CFTs. The derivation has not undergone independent review, and no novelty claim is made. It does not establish existence of a new SCFT from its matrix integral alone.

## Stress input

The general positive-measure stress identity is derived in [the non-Abelian localization note](nonabelian-localization.md). In the target normalization it gives

\[
C_T\leq\frac3{\pi^4}\left(\dim G+\frac{H\pi^2}{4}\right).
\]

The cancellation of the root \(u\coth u\) terms against the dilation identity is essential; simply dropping the vector determinant would not give this result. At the good thresholds in the table, \(H=2\dim G\), and above threshold \(H\geq2\dim G\). Hence all three classes satisfy

\[
C_T\leq H\left(\frac3{4\pi^2}+\frac3{2\pi^4}\right)=:Ha.
\]

The remaining question is an absolute sphere bound with the correct group measure.

## Full sphere integral

Write \(f(x)=(2\cosh\pi x)^{-1}\). Use standard orthogonal torus coordinates with defining weights \(\pm e_i\), and, for odd orthogonal groups, one additional zero weight. The positive roots are \(e_i\pm e_j\), together with \(e_i\) for \(SO(2n+1)\) or \(2e_i\) for \(USp(2n)\). The Weyl orders are

\[
|W_{SO(2n)}|=2^{n-1}n!,\qquad
|W_{SO(2n+1)}|=|W_{USp(2n)}|=2^n n!.
\]

With

\[
\mathcal V(\sigma)=\prod_{i<j}
\bigl[2\sinh\pi(\sigma_i-\sigma_j)\,
2\sinh\pi(\sigma_i+\sigma_j)\bigr]^2,
\]

the connected-group partition functions are

\[
Z_{SO(2n)}=\frac1{2^{n-1}n!}\int_{\mathbb R^n}d^n\sigma\,
\mathcal V(\sigma)\prod_i f(\sigma_i)^{2M},
\]

\[
Z_{SO(2n+1)}=\frac{2^{-M}}{2^nn!}\int_{\mathbb R^n}d^n\sigma\,
\mathcal V(\sigma)\prod_i4\sinh^2(\pi\sigma_i)f(\sigma_i)^{2M},
\]

\[
Z_{USp(2n)}=\frac1{2^nn!}\int_{\mathbb R^n}d^n\sigma\,
\mathcal V(\sigma)\prod_i4\sinh^2(2\pi\sigma_i)f(\sigma_i)^{2M}.
\]

In particular, the odd orthogonal zero-weight determinant \(2^{-M}\) is retained. These are the full measures used in the proof. [Tierz, arXiv:1804.10845v2](https://arxiv.org/abs/1804.10845v2), Section 3.2, discusses the related Selberg evaluations. That paper explicitly drops a Weyl factorial in its subsequent matrix-model convention; its displayed free energies must therefore not be imported without restoring normalization. The formulas here are obtained directly from the integrals above.

On the positive chamber substitute \(t_i=\tanh^2(\pi\sigma_i)\). The useful factors are

\[
d\sigma_i=\frac{dt_i}{2\pi\sqrt{t_i}(1-t_i)},\quad
f(\sigma_i)=\frac{\sqrt{1-t_i}}2,
\]

\[
\bigl[2\sinh\pi(\sigma_i-\sigma_j)\,
2\sinh\pi(\sigma_i+\sigma_j)\bigr]^2
=\frac{16(t_i-t_j)^2}{(1-t_i)^2(1-t_j)^2}.
\]

Define

\[
S_n(\alpha,\beta)=\int_{[0,1]^n}\prod_i
t_i^{\alpha-1}(1-t_i)^{\beta-1}dt_i
\prod_{i<j}(t_i-t_j)^2
=\prod_{j=0}^{n-1}
\frac{\Gamma(\alpha+j)\Gamma(\beta+j)\Gamma(j+2)}
{\Gamma(\alpha+\beta+n+j-1)}.
\]

The full sphere amplitudes become

\[
\boxed{
Z_{USp(2n),M}=\frac{2^{n(2n+1-2M)}}{\pi^n n!}
S_n\left(\frac32,M-2n\right),}
\]

\[
\boxed{
Z_{SO(2n+1),M}=\frac{2^{n(2n-1-2M)-M}}{\pi^n n!}
S_n\left(\frac32,M-2n+1\right),}
\]

\[
\boxed{
Z_{SO(2n),M}=\frac{2^{1+n(2n-3-2M)}}{\pi^n n!}
S_n\left(\frac12,M-2n+2\right).}
\]

The good thresholds make the second Selberg parameter equal to one. All parameters are positive throughout the stated ranges, so the integral transformations require no analytic regularization.

## Gamma-function bound

Let \(B_G=2^H Z_G\) at the appropriate good threshold. For the symplectic case write

\[
P_n=\frac{2^{n(2n+1)}}{\pi^n n!}S_n\left(\frac32,1\right).
\]

The Selberg product, followed by the gamma duplication formula, gives

\[
\frac{P_{n+1}}{P_n}
=2\frac{\Gamma(2n+2)^2}
{\Gamma(2n+3/2)\Gamma(2n+5/2)}<2.
\]

The strict inequality is midpoint log-convexity of the gamma function. Since \(P_0=1\), \(P_n<2^n\). Therefore

\[
F_{USp}\geq(H-n)\log2
\]

at threshold. Every additional full fundamental hypermultiplet multiplies the integrand by at most \(2^{-2n}\), extending the same inequality to all \(M\geq2n+1\).

For odd orthogonal groups the normalized threshold amplitude is exactly

\[
B_{SO(2n+1)}=2^{-2n}P_n<2^{-n}.
\]

For even orthogonal groups set

\[
D_n=\frac{2^{1+n(2n-3)}}{\pi^n n!}S_n\left(\frac12,1\right).
\]

Its recurrence is

\[
\frac{D_{n+1}}{D_n}
=\frac12\frac{\Gamma(2n+1)^2}
{\Gamma(2n+1/2)\Gamma(2n+3/2)}<\frac12,
\qquad D_1=\frac2\pi<1.
\]

Thus \(D_n<1\) for every physical rank \(n\geq1\). Adding flavors, including the odd-group zero weight, proves

\[
F_{SO(2n)}\geq H\log2,\qquad
F_{SO(2n+1)}\geq(H+n)\log2.
\]

Combining either with \(C_T\leq Ha\) proves \(F_{SO}\geq c_{\rm Ab}C_T\).

## Symplectic completion

The symplectic sphere bound loses \(n\log2\) relative to \(H\log2\). The exact first moment of its Jacobi measure supplies the corresponding improvement of the stress estimate.

The hypermultiplet contribution after the dilation cancellation is

\[
g(x)=\frac{\pi^2}{4}(1+4x^2)\operatorname{sech}^2(\pi x).
\]

With \(u=\pi x\), the elementary inequality \(u^2\leq\sinh^2u\) implies the stronger pointwise estimate

\[
g(x)\leq\frac{\pi^2}{4}
-\left(\frac{\pi^2}{4}-1\right)\tanh^2(\pi x).
\]

For a Jacobi density with parameters \((\alpha,\beta)\), integrating
\(\sum_i\partial_{t_i}[t_i(1-t_i)\rho]\) gives

\[
\left\langle\sum_i t_i\right\rangle
=\frac{n(\alpha+n-1)}{\alpha+\beta+2n-2}.
\]

Indeed, the logarithmic derivative of the Vandermonde contributes
\(2\sum_{i<j}[1-t_i-t_j]\), and all boundary terms vanish. For the symplectic parameters \(\alpha=3/2\), \(\beta=M-2n\), this becomes

\[
\left\langle\sum_i\tanh^2(\pi\sigma_i)\right\rangle
=\frac{n(2n+1)}{2M-1}.
\]

There are \(2M\) hypermultiplet weights at each \(\sigma_i\), while the root part is bounded by \(2n^2\). The stress identity therefore gives

\[
\boxed{C_T\leq\frac{3n}{\pi^4}
\left[(2n+1)+\frac{M\pi^2}{2}
-\left(\frac{\pi^2}{2}-2\right)
\frac{M(2n+1)}{2M-1}\right].}
\]

Combine this with \(F\geq n(2M-1)\log2\). After multiplication by the positive denominator \((\pi^2+2)(2M-1)\), the comparison with \(c_{\rm Ab}\) reduces to positivity of

\[
P(n,M)=8M^2+(4\pi^2n-32n-24)M+8n+6+\pi^2.
\]

More explicitly, the lower bound for \(F\) minus \(c_{\rm Ab}\) times the upper bound for \(C_T\) equals

\[
\frac{n\log2}{(\pi^2+2)(2M-1)}P(n,M).
\]

Set \(M=2n+1+q\), with \(n\geq1\), \(q\geq0\). Then

\[
P=8q^2+(4\pi^2n-8)q
+8(\pi^2-4)n^2+4(\pi^2-10)n+\pi^2-10>0.
\]

The linear coefficient is positive. Using only \(\pi^2>9\), the constant is greater than \(40n^2-4n-1>0\). This proves the full coefficient \(c_{\rm Ab}\) for every good symplectic rank and flavor count, including \(n=1,M=3\), without a separate low-rank exception.

The strict comparison \(c_{\rm Ab}>k_s\) is established in [the Abelian localization note](abelian-localization.md). Thus the common classical-group coefficient also proves the target.

## Rank-one illustration

The exact \(USp(2)=SU(2)\) theory with three full fundamental hypers illustrates why the simpler sphere estimate \(F\geq H\log2\) cannot be assumed for symplectic groups:

\[
Z=\frac1{12\pi},\qquad F=\log(12\pi)<6\log2.
\]

Its stress coefficient can be evaluated exactly. Put \(z=\pi\sigma\); the positive measure is proportional to

\[
w(z)=\frac{\sinh^2(2z)}{\cosh^6z}
=4\left(\operatorname{sech}^2z-\operatorname{sech}^4z\right),
\qquad\int_{\mathbb R}w(z)dz=\frac83.
\]

The dilation-reduced stress insertion is

\[
1+\frac{3\pi^2}{2}\operatorname{sech}^2z
+6z^2\operatorname{sech}^2z
+8z^2\operatorname{csch}^2(2z).
\]

Using

\[
\int_{\mathbb R}z^2\operatorname{sech}^p z\,dz
=\frac12\left[\int_{\mathbb R}\operatorname{sech}^p z\,dz\right]
\psi_1(p/2)
\]

at \(p=4,6\) gives the average \(16\pi^2/15-1\), hence

\[
\boxed{C_T=\frac{16}{5\pi^2}-\frac3{\pi^4}
=0.29342984089\ldots.}
\]

This case has \(F-k_sC_T=1.65856926801\ldots\). It is a normalization illustration of the general analytic theorem above; its numerical values are not used to prove the sign.

## Global convention

The displayed orthogonal integrals use the connected groups \(SO(N_c)\), whose defining vector representation is well-defined. Passing to the standard \(Spin(N_c)\) cover with vector matter divides the sphere amplitude by two and leaves the local stress coefficient unchanged, increasing \(F\) by \(\log2\). Standard finite zero-form gauging, including the usual disconnected orthogonal completion when admissible, likewise increases \(F\) on the simply connected sphere. These operations preserve the inequalities.

No arbitrary topological factor is divided out. Quotients that would make the defining matter representation ill-defined, relative theories requiring extra bulk data, and other discrete constructions are not inferred from the Lie algebra calculation. The symplectic result uses the standard simply connected \(USp(2n)\) theory with full fundamentals; half-hypermultiplet theories require their own flavor counting and anomaly analysis.

The [companion calculation](classical-gauge-localization.py) reproduces the gamma products, the refined symplectic comparison, and the exact rank-one illustration. The inequalities above are analytic and do not depend on a numerical scan.
