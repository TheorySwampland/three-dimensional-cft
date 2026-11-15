# Adjoint-hyper Fermi gas and sphere bound

## Result

Consider the standard massless, zero-FI \(\mathcal N=4\) \(U(N)\) theory with one adjoint hypermultiplet and \(M\geq1\) fundamental hypermultiplets, with no Chern–Simons coupling. Assume the usual localization description of its infrared SCFT, retaining every neutral or decoupled free sector and the full \(U(N)\) normalization. Then

\[
\boxed{F-k_sC_T>0.069\,N\qquad(N\geq8,\ M\geq1).}
\]

This finite-rank analytic result uses a bounded positive-Fourier minorant of the pair repulsion, together with concavity in the pair coupling. It does not need a large-rank Fermi-gas expansion, a kinetic Lieb–Thirring estimate, or a canonical determinantal negative-association theorem. The derivation awaits independent review. The complementary [kernel bound](fermi-gas-bound.md) covers the low ranks and completes the target inequality for every \(N\geq1\), \(M\geq1\) in this family.

## Canonical normalization

Write \(k(x)=(2\cosh\pi x)^{-1}\). The adjoint hypermultiplet includes \(N\) zero weights and both signs of every root. Combining it with the vector multiplet gives the exact round integral

\[
Z_{N,M}=\frac{2^{-N}}{N!}\int_{\mathbb R^N}
\prod_{i=1}^N k(x_i)^M
\prod_{i<j}\tanh^2\!\bigl(\pi(x_i-x_j)\bigr)\,d^Nx.
\tag{1}
\]

Equivalently, the Cauchy determinant identity gives

\[
Z_{N,M}=\frac1{N!}\int_{\mathbb R^N}
\det[k(x_i-x_j)]_{i,j=1}^N
\prod_i k(x_i)^M\,d^Nx.
\]

The Fourier transform of \(k\), with phase \(e^{2\pi ipx}\), is \(k(p)>0\). Thus the corresponding one-particle kernel \(k(x)^{M/2}k(x-y)k(y)^{M/2}\) is positive and trace class. The argument below nevertheless uses the explicit pair form (1), not an approximation to its spectrum.

Define \(t_i=2\pi x_i\) and

\[
V(t)=-2\log\tanh(|t|/2)
=4\sum_{\substack{n\geq1\\n\ {m odd}}}\frac{e^{-n|t|}}n,
\qquad
E_{\rm pair}=\sum_{i<j}V(t_i-t_j).
\]

The series follows from the power series for \(\log(1\pm e^{-|t|})\). It is positive for \(t\ne0\), and its logarithmic singularity at zero is locally integrable. Equation (1) becomes the canonical integral with pair weight \(e^{-E_{\rm pair}}\).

## Pair-coupling concavity

For \(0\leq\lambda\leq1\), keep the same one-body measure and normalization and define

\[
Z_\lambda=\frac{2^{-N}}{N!}\int
\prod_i k(x_i)^M e^{-\lambda E_{\rm pair}}\,d^Nx,
\qquad F_\lambda=-\log Z_\lambda.
\]

Exponential one-body decay and the locally integrable logarithmic pair singularity justify differentiation on this interval. In particular,

\[
F_\lambda'=\langle E_{\rm pair}\rangle_\lambda,
\qquad
F_\lambda''=-\operatorname{Var}_\lambda(E_{\rm pair})\leq0.
\]

The tangent inequality at \(\lambda=1\) gives

\[
\boxed{F\geq F_0+\langle E_{\rm pair}\rangle,}
\tag{2}
\]

where

\[
F_0=N\log2-N\log I_M+\log(N!),
\qquad
I_M=\int_{\mathbb R}k(x)^Mdx.
\]

Since \(k\leq1/2\) and \(\int k=1/2\),

\[
I_M\leq2^{-M},
\qquad
\boxed{F_0\geq N(M+1)\log2+\log(N!).}
\tag{3}
\]

One can retain the exact beta integral

\[
I_M=\frac{\Gamma(M/2)}{2^M\sqrt\pi\,\Gamma((M+1)/2)}
\]

when a sharper small-rank estimate is needed. The simple bound (3) suffices below.

## Stress insertion

Use the logarithmic-coordinate insertions from [the tail stress representation](tail-stress-kernel.md),

\[
a(t)=\frac{\pi^2+t^2}{4\cosh^2(t/2)},
\qquad
b(t)=\frac{t^2}{4\sinh^2(t/2)},
\qquad K(t)=a(t)+b(t).
\]

Their coincident values are \(a_0=a(0)=\pi^2/4\), \(b(0)=1\), and \(K(0)=1+a_0\). The dilation Ward identity used in [the non-Abelian localization bound](nonabelian-localization.md) cancels the unbounded root terms. Including the \(N\) zero weights of the adjoint, it gives

\[
\boxed{H:=\frac{\pi^4}{3}C_T
=N+Na_0+M\left\langle\sum_i a(t_i)\right\rangle
+\left\langle\sum_{i\ne j}K(t_i-t_j)\right\rangle.}
\tag{4}
\]

The pair sum here is ordered. The adjoint weights supply \(a\), and the ordered roots supply \(b\). Boundary terms vanish because the \(\tanh^2\) pair factors are bounded and the fundamental determinants give exponential decay; near a collision the original measure vanishes quadratically.

## Positive-Fourier comparison

Use \(\widehat f(\omega)=\int e^{i\omega t}f(t)dt\), and put \(v=\pi\omega\). Adding the two exact transforms in the tail note simplifies to

\[
\widehat K(\omega)=\pi^2\operatorname{sech}^2(v/2)
\left(1+\frac{v}{\sinh v}\right).
\]

Since \(v/\sinh v\leq1\) and \(\cosh^2(v/2)\geq1+v^2/4\geq1+\omega^2\),

\[
0\leq\widehat K(\omega)\leq\frac{2\pi^2}{1+\omega^2}.
\]

For \(0\leq\eta\leq1\), choose the bounded minorant

\[
W_\eta(t)=4\left(e^{-|t|}+\frac\eta3 e^{-3|t|}\right)\leq V(t).
\]

Its Fourier transform obeys

\[
\widehat W_\eta(\omega)=\frac8{1+\omega^2}
+\frac{8\eta}{9+\omega^2}
\geq\frac{8(1+\eta/9)}{1+\omega^2}.
\]

Consequently, with

\[
c_\eta=\frac{\pi^2}{4(1+\eta/9)},
\]

the function \(c_\eta W_\eta-K\) has a nonnegative Fourier transform. Therefore, for every finite configuration,

\[
\sum_{i,j}(c_\eta W_\eta-K)(t_i-t_j)
=\frac1{2\pi}\int
(c_\eta\widehat W_\eta-\widehat K)(\omega)
\left|\sum_i e^{i\omega t_i}\right|^2d\omega\geq0.
\]

The Fourier transform is integrable, so this identity applies directly. Subtracting the diagonal and using \(W_\eta\leq V\) yields

\[
\boxed{
\sum_{i\ne j}K(t_i-t_j)
\leq2c_\eta E_{\rm pair}
+N[c_\eta W_\eta(0)-K(0)].}
\tag{5}
\]

This is a pointwise configuration inequality. No probabilistic negative-association assumption appears.

The diagonal subtraction exactly cancels the first two terms of (4). Since \(a(t)\leq a_0\),

\[
\boxed{
H\leq2c_\eta\langle E_{\rm pair}\rangle
+N\left[Ma_0+c_\eta W_\eta(0)\right].}
\tag{6}
\]

## Finite comparison

Put \(\alpha=3k_s/\pi^4\), so the target slack is \(D=F-\alpha H\). Combining (2), (3), and (6) gives

\[
D\geq\log(N!)+N\left[(M+1)\log2
-\alpha\left(Ma_0+c_\eta W_\eta(0)\right)\right]
+(1-2\alpha c_\eta)\langle E_{\rm pair}\rangle.
\]

Choose \(\eta=1/5\). Then

\[
c_{1/5}=\frac{45\pi^2}{184},
\qquad
c_{1/5}W_{1/5}(0)=\frac{24\pi^2}{23}.
\]

The bounds \(\alpha<207/1000\) and \(\pi^2<987/100\) imply

\[
2\alpha c_{1/5}<0.9993375<1.
\]

Dropping the positive pair-energy contribution therefore proves the uniform finite inequality

\[
\boxed{D\geq\log(N!)+N\left[(M+1)\log2
-\alpha\pi^2\left(\frac M4+\frac{24}{23}\right)\right].}
\tag{7}
\]

For a transparent rational cutoff, use \(\log2>6931/10000\) and \(\alpha\pi^2<2.04309\). The coefficient of \(M\) on the right of (7) is greater than \(0.1823275>0\), so its weakest flavor value is \(M=1\). At that value its linear coefficient is greater than \(-1.2564925\). Finally,

\[
\frac{\log(8!)}8>\frac{10.604}{8}=1.3255.
\]

The geometric mean \((N!)^{1/N}\) increases with \(N\). Thus, for every \(N\geq8\), \(M\geq1\),

\[
\frac DN>1.3255-1.2564925=0.0690075>0.069,
\]

which proves the stated result. The normalization factors \(2^{-N}\), \(1/N!\), and the fundamental one-body integral all enter this argument and are not removed.
