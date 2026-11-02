# L2 comparison: Gaussian model and a logistic obstruction

## Scope

The proposed logistic estimate is

\[
\|\rho_{r,p}\|_2^2\leq r\rho_{2r-1,2p}(0).
\]

This note does not prove that estimate at all logistic ranks. It supplies an all-rank proof of the analogous Gaussian derivative-type inequality, proves the logistic estimate at rank two through a Gaussian-mixture argument, and identifies why a simple pointwise argument at higher logistic rank fails. These are analytic comparison mechanisms, not a numerical rank scan.

## Gaussian comparison

Let the base weight be the centered Gaussian of variance \(s^2\), with characteristic function \(\phi(\omega)=e^{-s^2\omega^2/2}\). Let \(\rho_r^{(s)}\) be its rank-\(r\) derivative-type density. Then

\[
\boxed{\|\rho_r^{(s)}\|_2^2
\leq r\rho_{2r-1}^{(\sqrt2s)}(0)\qquad(r\geq1).}
\]

The right-side weight is the convolution of two copies of the original Gaussian, exactly matching the proposed doubling of the logistic convolution parameter.

Put \(n=r-1\), \(c_j=(1/2)_j/j!=4^{-j}\binom{2j}{j}\), and \(I_0=\|g_s\|_2^2=1/(2\sqrt\pi s)\). The Appell formula gives the mean Fourier statistic

\[
\widehat\rho_r^{(s)}(\omega)
=e^{-s^2\omega^2/2}L_n^{(1)}(s^2\omega^2).
\]

The Laguerre connection formula

\[
L_n^{(1)}(x)=\sum_{m=0}^n
\frac{(3/2)_m}{m!}L_{n-m}^{(-1/2)}(x)
=\sum_{m=0}^n(2m+1)c_m L_{n-m}^{(-1/2)}(x)
\]

and orthogonality with weight \(x^{-1/2}e^{-x}\) yield

\[
\frac{\|\rho_r^{(s)}\|_2^2}{I_0}
=\sum_{m=0}^n(2m+1)^2c_m^2c_{n-m}.
\]

Meanwhile the central density is

\[
\frac{\rho_{2r-1}^{(\sqrt2s)}(0)}{I_0}
=\sum_{j=0}^n c_j=(2n+1)c_n.
\]

The weights \(w_m=c_mc_{n-m}\) are nonnegative, sum to one, and satisfy \(w_m=w_{n-m}\). Define \(h_m=(2m+1)^2c_m\). Its forward differences obey

\[
\Delta h_m=\frac{(2m+1)(6m+7)}{2m+2}c_m,
\qquad
\frac{\Delta h_{m+1}}{\Delta h_m}
=\frac{(2m+3)(6m+13)}{(2m+4)(6m+7)}>1.
\]

Thus \(h_m\) is discretely convex. Its chord bound and the symmetry of \(w_m\) imply

\[
\sum_{m=0}^n w_mh_m
\leq\frac{h_0+h_n}{2}
=\frac{1+(2n+1)^2c_n}{2}
\leq(n+1)(2n+1)c_n.
\]

The last inequality is equivalent to \((2n+1)c_n\geq1\), already clear from the positive sum \(\sum_{j=0}^n c_j\). The \(n=0\) case is equality. This proves the Gaussian bound for every rank.

The useful mechanism is a positive connection expansion followed by a symmetric beta-binomial average and discrete convexity. A logistic proof would need a corresponding positive connection or comparison principle. The Gaussian variance-mixture representation of \(g_p\) does not by itself permit averaging this proof: the Appell polynomials depend on \(1/M_p\), which is nonlinear in the mixing distribution.

## Rank-two Gaussian-mixture bound

Let \(g=\mathbb E\gamma_V\) be any centered Gaussian variance mixture, with positive random variance \(V\), finite \(\mathbb EV\), and the derivative norms below finite. Put \(\sigma^2=\mathbb EV=\operatorname{Var}(g)\). Then

\[
\boxed{\frac{\int t^2g'(t)^2dt}{\int g'(t)^2dt}
\leq\frac32\sigma^2.}
\]

To prove this, take an independent copy \(W\) of \(V\). The product of the two Gaussian densities is a Gaussian with variance \(VW/(V+W)\), multiplied by \([2\pi(V+W)]^{-1/2}\). Therefore

\[
\int g'^2=\frac1{\sqrt{2\pi}}\mathbb E(V+W)^{-3/2},
\]

\[
\int t^2g'^2=\frac3{\sqrt{2\pi}}
\mathbb E\frac{VW}{(V+W)^{5/2}}.
\]

Using \(VW\leq(V+W)^2/4\), and then the nonpositive covariance of \(X\) and \(X^{-3/2}\) for \(X=V+W>0\), gives

\[
\frac{\int t^2g'^2}{\int g'^2}
\leq\frac34\frac{\mathbb EX^{-1/2}}{\mathbb EX^{-3/2}}
\leq\frac34\mathbb EX=\frac32\sigma^2.
\]

At rank two the derivative-type density is \(\rho_{2,g}=g-tg'\), so integration by parts gives

\[
\|\rho_{2,g}\|_2^2=2\|g\|_2^2+\int t^2g'^2.
\]

For the doubled base weight \(g*g\), its rank-three central density is

\[
\rho_{3,g*g}(0)=\|g\|_2^2+\sigma^2\|g'\|_2^2.
\]

The boxed bound is stronger than the factor \(2\sigma^2\) needed to conclude \(\|\rho_{2,g}\|_2^2\leq2\rho_{3,g*g}(0)\).

Logistic convolution powers satisfy the Gaussian-mixture hypothesis directly from

\[
\phi_p(\omega)=\prod_{n\geq1}(1+\omega^2/n^2)^{-p}
=\mathbb E e^{-V\omega^2/2},
\quad
V=2\sum_{n\geq1}Y_n,
\quad Y_n\sim\operatorname{Gamma}(p,\text{rate }n^2),
\]

with independent \(Y_n\). Here \(\mathbb EV=p\pi^2/3\). Thus this proves the proposed logistic inequality for \(r=2\) and every positive integer \(p\), without a numerical scan. It does not lift the all-rank Gaussian proof through mixing, for the nonlinear Appell reason explained above.

## Logistic rank-three reduction

For a general even characteristic function write

\[
\phi(v)^{-1}=1+av^2+bv^4+\cdots,
\qquad
I_{mj}=\frac1{2\pi}\int_{\mathbb R}
\omega^m\bigl(\phi^{(j)}(\omega)\bigr)^2d\omega.
\]

At rank three,

\[
\widehat\rho_3=3\phi+3\omega\phi'
+\frac12\omega^2\phi''+a\omega^2\phi.
\]

Integrating cross terms by parts gives the exact normal form

\[
\|\rho_3\|_2^2
=3I_{00}+3aI_{20}+a^2I_{40}
+\frac32I_{21}-aI_{41}+\frac14I_{42}.
\]

The proposed comparison difference is consequently

\[
3\rho_{5,g*g}(0)-\|\rho_3\|_2^2
=3aI_{20}+(2a^2+6b)I_{40}
-\frac32I_{21}+aI_{41}-\frac14I_{42}.
\]

For the logistic power \(\phi_p(\omega)=(\pi\omega/\sinh\pi\omega)^p\),

\[
a=\frac{p\pi^2}{6},\qquad
b=\pi^4\left(\frac{p^2}{72}-\frac p{180}\right).
\]

Substituting the logarithmic derivatives of \(\phi_p\) into this particular integrated normal form does not make its integrand pointwise positive. As \(\omega\to+\infty\), its leading coefficient multiplying \(\omega^4\phi_p(\omega)^2\) is

\[
\pi^4\left(\frac{5p^2}{36}-\frac p{30}
+\frac{p^3}{6}-\frac{p^4}{4}\right),
\]

which is negative already at \(p=2\). Therefore a proof cannot simply declare this canonical integrand nonnegative; it must use further integration identities, positive connection coefficients, or a genuine weighted estimate. This is an obstruction to that shortcut, not a counterexample to the integrated inequality.
