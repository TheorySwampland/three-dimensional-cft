# Fourier variance bound for a derivative-type ensemble

## Result

Let a valid real additive derivative-type polynomial ensemble have rank \(r\), normalized base weight \(g\), and characteristic function

\[
\phi(\omega)=\int_{\mathbb R}e^{i\omega t}g(t)\,dt.
\]

Assume the moments, derivatives and boundary decay needed for its Appell kernel and the finite multiplication matrix below exist. Then its Fourier linear statistic satisfies the exact bound

\[
\boxed{\operatorname{Var}\left(\sum_{a=1}^r e^{i\omega t_a}\right)\leq r
\qquad (\omega\in\mathbb R),}
\]

where variance means \(\mathbb E|X-\mathbb EX|^2\). In particular this applies to every logistic Pólya ensemble in [the tail representation](tail-polya.md), for every positive integer \(r,p\).

The proof does not assume that the correlation kernel is Hermitian or that its pointwise off-diagonal product is nonnegative. Instead, the integrated Fourier trace has an explicit sum-of-absolute-squares representation. The derivation is new within this exploration and has not undergone separate independent review; no literature novelty claim is made.

## Exact sum of squares

Define the finite Taylor coefficients

\[
a_j(\omega)=[v^j]\frac{\phi(\omega+v)}{\phi(v)},
\qquad 0\leq j<r.
\]

The denominator is nonzero near \(v=0\), since \(\phi(0)=1\). Only the indicated finite jet is required. Put \(b_j=\omega^j a_j\). The Fourier trace entering the determinantal variance is

\[
\boxed{
\mathcal S_r(\omega)
=r|\phi(\omega)|^2
+\sum_{d=1}^{r-1}(r-d)
\left|\sum_{j=1}^{d}\binom{d-1}{j-1}\omega^j a_j(\omega)\right|^2.
}
\]

Consequently

\[
\operatorname{Var}\left(\sum_a e^{i\omega t_a}\right)
=r-\mathcal S_r(\omega)\leq r.
\]

For a symmetric weight, all \(a_j(\omega)\) are real, so the absolute squares become ordinary squares. Logistic convolution powers have

\[
\phi(\omega)=\left(\frac{\pi\omega}{\sinh\pi\omega}\right)^p.
\]

For example, the formula at rank two reduces to \(\mathcal S_2=2\phi^2+\omega^2(\phi')^2\). At fixed logistic \(r,p\), \(\mathcal S_r(\omega)\to0\) as \(|\omega|\to\infty\); thus the frequency-uniform constant \(r\) is sharp.

## Original multiplication matrix

Write \(M(z)=\int e^{zt}g(t)dt\), or use its required finite derivatives at imaginary arguments. With the normalization of [the Appell kernel](tail-polya.md), the matrix for multiplication by \(e^{zt}\) is

\[
E_{ij}(z)=\frac{i!}{j!}[w^i](z+w)^j\frac{M(z+w)}{M(w)},
\qquad 0\leq i,j<r.
\]

The usual finite-rank determinantal covariance identity gives

\[
\operatorname{Var}\left(\sum_a e^{i\omega t_a}\right)
=r-\operatorname{Tr}\bigl[E(i\omega)E(-i\omega)\bigr].
\]

We prove that this trace is exactly \(\mathcal S_r(\omega)\).

Let \(L(a)\) be the lower-triangular Toeplitz matrix

\[
L(a)_{ij}=\begin{cases}a_{i-j},&i\geq j,\\0,&i<j,\end{cases}
\]

and let \(P(\omega)\) be the upper Pascal translation matrix

\[
P(\omega)_{ij}=\begin{cases}\binom ji\omega^{j-i},&j\geq i,\\0,&j<i.\end{cases}
\]

Substituting \(w=iv\) in the coefficient formula gives

\[
E_{ij}(i\omega)=\frac{i!}{j!}i^{j-i}
[v^i](\omega+v)^j\frac{\phi(\omega+v)}{\phi(v)}.
\]

Thus, with \(D_{ii}=i!\,i^{-i}\),

\[
E(i\omega)=D B(\omega)D^{-1},
\qquad B(\omega)=L(a)P(\omega).
\]

Here the factorial and the imaginary unit use their ordinary meanings; the index \(i\) in \(i!\) is an integer, whereas the powers of \(i\) in the same display denote the imaginary unit.

## Reality and reflection

Because \(g\) is real, \(\phi(-x)=\overline{\phi(x)}\) on the real axis. Therefore

\[
a_j(-\omega)=(-1)^j\overline{a_j(\omega)}.
\]

Let \(\Pi=\operatorname{diag}(1,-1,1,-1,\ldots)\). Then

\[
B(-\omega)=\Pi\,\overline{B(\omega)}\,\Pi.
\]

Putting \(C_\omega=P(\omega)\Pi\), the trace becomes

\[
\operatorname{Tr}[E(i\omega)E(-i\omega)]
=\operatorname{Tr}[L(a)C_\omega\overline{L(a)}C_\omega].
\]

For \(\omega\ne0\), conjugation by the real diagonal matrix \(S_{ii}=\omega^{-i}\) sends \(P(\omega)\) to \(P(1)\) and sends \(L(a)\) to \(L(b)\), with \(b_j=\omega^j a_j\). Hence it suffices to analyze

\[
\operatorname{Tr}[L(b)C\overline{L(b)}C],\qquad C=P(1)\Pi.
\]

## Bernstein basis

View these matrices as operators on the vector space of polynomials of degree less than \(r\), expressed initially in the monomial basis. Let \(J\) denote multiplication by \(w\), followed by truncation modulo \(w^r\). Then

\[
L(b)=\sum_{j=0}^{r-1}b_jJ^j.
\]

The involution \(C=P(1)\Pi\) acts as

\[
(Cf)(w)=f(-1-w).
\]

Now use the unnormalized Bernstein-type basis

\[
\beta_j(w)=w^j(1+w)^{r-1-j},\qquad 0\leq j<r.
\]

It is a basis because its coefficient matrix is lower triangular with unit diagonal. Reflection gives

\[
C\beta_j=(-1)^{r-1}\beta_{r-1-j}.
\]

Multiplication modulo \(w^r\) gives

\[
w\beta_j\equiv\sum_{k=j+1}^{r-1}\beta_k\pmod{w^r}.
\]

Indeed, the difference between the left side and the displayed finite sum is exactly \(w^r\). Thus in this basis \(C\) becomes \((-1)^{r-1}R\), where \(R\) reverses coordinates, and \(J\) becomes the strictly lower-triangular Toeplitz matrix

\[
N_{ij}=\begin{cases}1,&i>j,\\0,&i\leq j.\end{cases}
\]

In particular \(RNR=N^T\). With \(A=\sum_j b_jN^j\), this implies

\[
\operatorname{Tr}[L(b)C\overline{L(b)}C]
=\operatorname{Tr}[AR\overline A R]
=\operatorname{Tr}[A\overline A^{\,T}]
=\|A\|_F^2\geq0.
\]

The scalar sign from the two copies of \(C\) cancels. This is a similarity argument followed by an ordinary Frobenius norm; it does not require the original correlation projection to be orthogonal.

## Expanding the norm and zero frequency

For \(j\geq1\), the entries of \(N^j\) count compositions of a positive integer:

\[
(N^j)_{i\ell}=\binom{i-\ell-1}{j-1}
\quad\text{if }i-\ell\geq j,
\]

and vanish otherwise. Therefore \(A\) has diagonal entry \(b_0=a_0=\phi(\omega)\), and every entry at subdiagonal distance \(d\) is

\[
\sum_{j=1}^{d}\binom{d-1}{j-1}b_j.
\]

There are \(r-d\) such entries. Summing their absolute squares gives the boxed formula.

At \(\omega=0\), one can bypass the diagonal rescaling: \(E(0)=I_r\), so the trace is \(r\) and the variance is zero. The sum-of-squares formula has the same continuous value, since \(a_0(0)=1\) and all terms carrying \(\omega^j\), \(j\geq1\), vanish.

## Positive-Fourier pair estimate

Let \(q\) be a real even test function with nonnegative Fourier transform, using the convention \(q(t)=(2\pi)^{-1}\int e^{i\omega t}\widehat q(\omega)d\omega\). The variance bound implies the integrated same-level estimate

\[
\boxed{\mathbb E\sum_{i\ne j}q(t_i-t_j)
\leq\int_{\mathbb R^2}\rho_r(t)\rho_r(s)q(t-s)\,dt\,ds.}
\]

Indeed, the Fourier integrand on the left is \(\mathbb E|L_r(\omega)|^2-r\), where \(L_r=\sum_i e^{i\omega t_i}\). Subtracting the mean-product term leaves \(\operatorname{Var}L_r-r\leq0\). This conclusion holds after integration against a positive-Fourier test function even though the corresponding pointwise pair-density inequality fails.

For two possibly dependent levels of ranks \(r,s\), Cauchy–Schwarz and the separate variance bounds give

\[
\left|\operatorname{Cov}(L_r(\omega),L_s(\omega))\right|
\leq\sqrt{rs}.
\]

Consequently, for a real even \(g\) with \(\widehat g\geq0\),

\[
\boxed{\mathbb E\sum_{i,j}g(t_i-u_j)
\leq\int_{\mathbb R^2}\rho_r(t)\rho_s(u)g(t-u)\,dt\,du
+\sqrt{rs}\,g(0).}
\]

No independence or sign condition on the extended inter-level kernel is used here.

For the stress kernels in [the tail representation](tail-polya.md),

\[
q(t)=\frac{t^2}{4\sinh^2(t/2)},\qquad
g(t)=\frac{\pi^2+t^2}{4\cosh^2(t/2)},
\]

the required Fourier transforms are nonnegative, and

\[
\int_{\mathbb R}q(t)dt=\frac{2\pi^2}{3},
\qquad g(0)=\frac{\pi^2}{4}.
\]

In particular, the same-level right side is at most \((2\pi^2/3)r\|\rho_r\|_\infty\). Summing the cross-level covariance error over adjacent ranks \(r,r+1\) in a \(T[SU(N)]\) tail produces only \(O(N^2)\), since \(\sum_{r=1}^{N-2}\sqrt{r(r+1)}=O(N^2)\).

## Scope for the tail problem

The algebraic identity proves nonnegativity for any finite coefficient vector compatible with the stated reality relation. A valid ensemble is still needed to identify the trace with a covariance and to conclude additionally that \(\mathcal S_r\leq r\). This proof does not assert that every analytic function \(M\) defines a positive derivative-type ensemble.

For the logistic Pólya marginals positivity and normalization were established separately in [the tail representation](tail-polya.md), so all hypotheses are available. The result controls their Fourier fluctuation term and the adjacent-level covariance error. A sufficiently sharp one-point density estimate remains necessary to complete the proposed uniform tail bound.
