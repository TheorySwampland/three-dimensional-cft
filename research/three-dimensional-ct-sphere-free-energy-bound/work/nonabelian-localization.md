# Non-Abelian SQCD localization bound

## Result

For standard three-dimensional \(\mathcal N=4\), \(U(N)\) Yang–Mills SQCD with \(M\geq2N\) fundamental hypermultiplets, zero mass and FI parameter, and no Chern–Simons or BF coupling,

\[
\boxed{F\geq c_U C_T,\qquad
c_U=\frac{4\pi^4\log2}{3(\pi^2+2)}
=7.58450852329\ldots>k_s.}
\]

This is an analytic result for arbitrary finite \(N\geq1\) and integer \(M\geq2N\), within the usual good-theory localization/SCFT framework. It preserves the full \(U(N)\) measure and Weyl normalization. The derivation does not rely on a numerical scan, a large-rank expansion, an RG comparison, or a Fourier transformation to an Abelian mirror.

More explicitly,

\[
F\geq NM\log2+\log\frac\pi2,
\qquad
C_T\leq\frac3{\pi^4}\left(N^2+\frac{NM\pi^2}{4}\right),
\]

which imply

\[
F-k_sC_T\geq
0.0792506413158\ldots\,NM+\log\frac\pi2>0.
\]

The claim does not cover arbitrary global quotients, bad-theory presentations, other matter representations, or general good quivers. The universal nonsupersymmetric proposition remains unresolved. This derivation awaits separate review, and no claim of literature novelty is made.

## Localization input and normalization

Use fundamental eigenvalues \(\sigma_i\in\mathbb R\), \(i=1,\ldots,N\), with the standard \(U(N)\) charge lattice. The exact round-sphere integral is

\[
Z_{N,M}=\frac1{N!}\int_{\mathbb R^N}d^N\sigma\,
\frac{\prod_{i<j}4\sinh^2\!\bigl(\pi(\sigma_i-\sigma_j)\bigr)}
{\prod_i(2\cosh\pi\sigma_i)^M}.
\]

The source for the vector and hypermultiplet determinants, their squashing response, and the Weyl measure is [Chang–Fluder–Lin–Shao–Wang, arXiv:1910.03600v2, Appendix A.1–A.2](https://arxiv.org/html/1910.03600v2#A1). Its stress coefficient includes an overall \((4\pi)^{-2}\) in the defining correlator; dividing that coefficient by \(16\pi^2\) gives the target convention. Equivalently a free hypermultiplet here has \(C_T=3/(4\pi^2)\).

The proof uses the general root determinant in source equation (A.11), differentiated directly. No specialized rank-one stress formula or normalization convention is imported.

The hypermultiplet determinant for one weight \(x\) is \(f(x)=(2\cosh\pi x)^{-1}\). Its contribution to \(F''(b)|_{b=1}\) is

\[
h(x)=g(x)+\pi x\tanh\pi x,
\qquad
g(x)=\frac{\pi^2}{4}(1+4x^2)\operatorname{sech}^2\pi x.
\]

For a positive root, put \(u=\pi\alpha(\sigma)\). Differentiating \(4\sinh(bu)\sinh(u/b)\) gives the vector contribution

\[
-2u\coth u+2u^2\operatorname{csch}^2u.
\]

All first squashing derivatives vanish pointwise at \(b=1\), so there is no omitted covariance of first derivatives. The full stress response is

\[
C_T=\frac3{\pi^4}\left\langle
M\sum_i h(\sigma_i)
-2\sum_{i<j}u_{ij}\coth u_{ij}
+2\sum_{i<j}u_{ij}^2\operatorname{csch}^2u_{ij}
\right\rangle,
\qquad u_{ij}=\pi(\sigma_i-\sigma_j).
\]

The expectation uses the positive normalized round-sphere measure above. The full partition function, rather than that normalized expectation alone, is used to compute \(F=-\log Z_{N,M}\).

## Root cancellation in the stress bound

Write the unnormalized density as \(W(\sigma)\). Its logarithmic dilation derivative is

\[
\sum_i\sigma_i\partial_{\sigma_i}\log W
=2\sum_{i<j}u_{ij}\coth u_{ij}
-M\sum_i\pi\sigma_i\tanh\pi\sigma_i.
\]

Integrating \(\sum_i\partial_{\sigma_i}(\sigma_iW)\) gives

\[
\left\langle M\sum_i\pi\sigma_i\tanh\pi\sigma_i
-2\sum_{i<j}u_{ij}\coth u_{ij}\right\rangle=N.
\]

The boundary terms vanish. Indeed, \(\sum_{i<j}|\sigma_i-\sigma_j|\leq(N-1)\sum_i|\sigma_i|\), so the density decays at least as \(\exp[-\pi(M-2N+2)\sum_i|\sigma_i|]\), up to constants. Here \(M-2N+2\geq2\). At eigenvalue coincidences the Vandermonde vanishes quadratically, so no internal boundary term appears.

Substitution cancels the unbounded root terms exactly:

\[
C_T=\frac3{\pi^4}\left[
N+\left\langle M\sum_i g(\sigma_i)
+2\sum_{i<j}u_{ij}^2\operatorname{csch}^2u_{ij}\right\rangle
\right].
\]

The elementary inequalities

\[
g(x)\leq\frac{\pi^2}{4},\qquad
u^2\operatorname{csch}^2u\leq1
\]

follow from \(\sinh^2\pi x\geq\pi^2x^2\geq4x^2\) and \(|\sinh u|\geq|u|\), respectively. Therefore

\[
\boxed{C_T\leq\frac3{\pi^4}\left(N^2+\frac{NM\pi^2}{4}\right).}
\]

More generally, the same argument gives \(C_T\leq3[\dim G+n_{\rm hyp}\pi^2/4]/\pi^4\) whenever a convergent positive \(\mathcal N=4\) localization integral has gauge group \(G\) and \(n_{\rm hyp}\) hypermultiplet weight factors. The sphere estimate below uses special additional structure of \(U(N)\) fundamental SQCD.

## Exact balanced sphere integral

First take \(M=2N\). Set

\[
\lambda_i=e^{2\pi\sigma_i},\qquad
x_i=\frac{\lambda_i}{1+\lambda_i}\in(0,1).
\]

The Jacobians, all hyperbolic factors, and the full Weyl factor combine to give

\[
Z_{N,2N}=\frac1{N!(2\pi)^N}
\int_{[0,1]^N}d^Nx\,\prod_{i<j}(x_i-x_j)^2.
\]

This is the simplest Selberg integral, but its evaluation needs only a finite determinant. Expand the Vandermonde as a determinant, multiply two copies, and integrate the monomials. Permutation symmetry gives

\[
\frac1{N!}\int_{[0,1]^N}\Delta(x)^2d^Nx
=\det_{0\leq i,j<N}\frac1{i+j+1}.
\]

The Cauchy determinant formula evaluates this Hilbert-matrix determinant:

\[
\det\frac1{i+j+1}
=\frac{\prod_{0\leq i<j<N}(j-i)^2}{\prod_{i,j=0}^{N-1}(i+j+1)}
=\frac{G(N+1)^4}{G(2N+1)},
\]

where \(G(z+1)=\Gamma(z)G(z)\) and \(G(1)=1\). Thus

\[
\boxed{Z_{N,2N}=\frac{G(N+1)^4}{(2\pi)^N G(2N+1)}.}
\]

For example \(Z_{1,2}=1/(2\pi)\) and \(Z_{2,4}=1/(48\pi^2)\). These factors are physical sphere normalizations; neither the Weyl factor nor a rank-dependent multiplicative constant is dropped.

## Sphere inequality by a Wallis estimate

Define \(B_N=2^{2N^2}Z_{N,2N}\) and \(B_0=1\). The exact determinant gives

\[
\frac{B_{N+1}}{B_N}
=\frac{2^{4N+1}}{\pi(2N+1)\binom{2N}{N}^{\!2}}.
\]

Cauchy–Schwarz applied to the gamma integral gives strict logarithmic convexity:

\[
\Gamma(N+1)^2<\Gamma(N+1/2)\Gamma(N+3/2)
=(N+1/2)\Gamma(N+1/2)^2.
\]

Using the gamma duplication formula,

\[
\binom{2N}{N}
=\frac{4^N}{\sqrt\pi}\frac{\Gamma(N+1/2)}{\Gamma(N+1)}
>\frac{4^N}{\sqrt{\pi(N+1/2)}}.
\]

It follows that \(B_{N+1}/B_N<1\). Since \(B_1=2/\pi\), for every \(N\geq1\),

\[
F_{N,2N}\geq2N^2\log2+\log\frac\pi2.
\]

For \(M\geq2N\), each additional fundamental hypermultiplet contributes \(\prod_i f(\sigma_i)\leq2^{-N}\). Positivity permits this bound inside the same integral:

\[
Z_{N,M}\leq2^{-N(M-2N)}Z_{N,2N},
\]

which proves

\[
\boxed{F_{N,M}\geq NM\log2+\log\frac\pi2.}
\]

## Comparison with the target

The good-theory condition gives \(N^2\leq NM/2\), so

\[
C_T\leq NM\left(\frac3{4\pi^2}+\frac3{2\pi^4}\right).
\]

Combining this with the sphere inequality proves the stated coefficient \(c_U\), which equals the convenient coefficient previously obtained for the Abelian family. Its separation from the scalar endpoint is analytic:

\[
c_U-k_s=2\zeta(3)-\frac{8\pi^2\log2}{3(\pi^2+2)}>0.
\]

For example, \(\zeta(3)>1\) and \(\log2<3/4\) already suffice. The additive \(\log(\pi/2)\) gives the slightly stronger explicit gap recorded above.

## Scope and continuation

Fundamental matter fixes the usual faithful \(U(N)\) gauge action, and the integral uses that full global form. This is not an instruction to divide out the central \(U(1)\), replace \(U(N)\) by \(SU(N)\), or remove a topological factor. Such operations can alter the sphere value. The proof also assumes the standard superconformal R symmetry of the good theory; it does not extend the ultraviolet localization integral through a bad-theory divergence.

The general stress bound survives for many positive-measure quivers, but the sphere inequality \(F\geq n_{\rm hyp}\log2\) does not. For example, the exact \(T[SU(4)]\) tail has \(n_{\rm hyp}=20\) and \(F=6\log(2\pi)+\log12<20\log2\). Thus a general quiver extension needs a stronger integrated stress estimate or a different sphere lower bound. The non-Abelian SQCD result does not resolve that obstacle.

The [companion program](nonabelian-localization.py) evaluates the exact SQCD partition function and analytic upper/lower bounds. Its illustrative values are not the proof; the finite determinant, gamma inequality, and dilation identity establish the result for all ranks and all \(M\geq2N\).
