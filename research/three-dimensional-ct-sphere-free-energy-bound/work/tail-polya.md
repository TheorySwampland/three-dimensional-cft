# Logistic Pólya ensemble for a balanced tail

## Result and limitation

Every single-node marginal of the round, massless, zero-FI \(T[SU(N)]\) localization measure has an explicit polynomial-ensemble form. At gauge rank \(r\), put \(p=N-r\) and \(t_i=2\pi\sigma_i\). Define the logistic density and its convolution powers by

\[
g_1(t)=\frac1{4\cosh^2(t/2)},\qquad
g_p=g_1^{*p},\qquad
\widehat g_p(\omega)=\left(\frac{\pi\omega}{\sinh\pi\omega}\right)^p.
\]

Then the normalized marginal is

\[
\boxed{\mathbb P_{r,p}(t_1,\ldots,t_r)
=\frac{\Delta(t)}{r!\prod_{j=0}^{r-1}j!}
\det\left[(-\partial_{t_i})^j g_p(t_i)\right]_{
j=0,\ldots,r-1;\ i=1,\ldots,r}.}
\]

Here \(\Delta(t)=\prod_{i<j}(t_j-t_i)\), with consistent determinant orientation. This is a Pólya ensemble, also called a polynomial ensemble of derivative type. Its elementary Appell kernel, characteristic function, and matrix construction are given below. These formulas retain all gauge-node cancellations and apply at every finite rank.

This supplies a new representation for the tail calculation, not yet a bound on its complete stress response. In particular, the kernel is generally non-Hermitian, and a proposed shortcut based on negative pair correlations fails explicitly. No universal \(F/C_T\) claim follows from this note. The derivation has not undergone separate independent review.

## Cauchy-chain reduction

The later [stress asymptotic](polya-stress-asymptotic.md) resolves the large-rank density-estimate gap left by this representation. It does not establish the target at every finite rank.

Use \(\lambda_i^{(k)}=e^{2\pi\sigma_i^{(k)}}\) at node \(k\), and regard the final flavor node as \(\lambda_j^{(N)}=1\). The factors of \(\lambda\) from the Cartan measure, the two incident bifundamental determinants, and the vector determinant cancel exactly. Up to the fixed normalization,

\[
\mathbb P(\lambda)\prod_{k,i}d\lambda_i^{(k)}
\propto
\frac{\prod_{k=1}^{N-1}\Delta(\lambda^{(k)})^2}
{\prod_{k=1}^{N-1}\prod_{i=1}^k\prod_{j=1}^{k+1}
(\lambda_i^{(k)}+\lambda_j^{(k+1)})}
\prod_{k,i}d\lambda_i^{(k)}.
\]

For adjacent ranks \(k,k+1\), the rectangular Cauchy identity is

\[
\det\begin{pmatrix}
[(x_i+y_j)^{-1}]_{i=1,\ldots,k;\ j=1,\ldots,k+1}\\
1\ \cdots\ 1
\end{pmatrix}
=\pm\frac{\Delta(x)\Delta(y)}{\prod_{i,j}(x_i+y_j)}.
\]

The confluent final flavor node is harmless when taken before division by its vanishing Vandermonde. The exact lower-tail kernel in [the balanced-quiver note](quiver-kernel.md) supplies \(\Delta(\log\lambda)/\Delta(\lambda)\). The upper integrated wave can be written as

\[
U_r(\lambda)=\frac{\det[F_i^{(r)}(\lambda_j)]}{\Delta(\lambda)}.
\]

At the final gauge rank \(R=N-1\),

\[
\operatorname{span}\{F_i^{(R)}\}
=\operatorname{span}\left\{\frac{x^j}{(1+x)^N}:0\leq j\leq N-2\right\}.
\]

The Cauchy identity and Andréief integration show that going down one rank replaces the upper-wave space \(V_{r+1}\) by

\[
V_r=\mathcal C\left\{f\in V_{r+1}:\int_0^\infty f(x)dx=0\right\},
\qquad
(\mathcal Cf)(x)=\int_0^\infty\frac{f(y)}{x+y}dy.
\]

One can see the zero-integral condition by retaining the last, constant row of the rectangular Cauchy determinant and eliminating it by row operations. It is essential: applying \(\mathcal C\) to arbitrary basis functions and ignoring their leading \(1/x\) tail would produce divergent intermediate moments.

## Mellin closure

Let \(\mathcal Mf(s)=\int_0^\infty x^{s-1}f(x)dx\), and write

\[
\chi(s)=\Gamma(s)\Gamma(2-s).
\]

At the final node,

\[
\mathcal M\left[\frac{x^j}{(1+x)^N}\right](s)
=\frac{\chi(s)}{\Gamma(N)}
(s)_j(2-s)_{N-j-2}.
\]

The polynomials on the right span all degrees at most \(N-2\). The Cauchy transform acts in Mellin space as multiplication by \(\pi/\sin\pi s\). Since \(\chi(1)=1\), the zero-integral condition is exactly the requirement that the polynomial contain \((s-1)\). The identity

\[
(s-1)\frac\pi{\sin\pi s}=-\chi(s)
\]

therefore closes the recursion:

\[
\boxed{\mathcal M V_r
=\chi(s)^{N-r}\,\mathbb C_{\leq r-1}[s-1].}
\]

The Mellin calculation is initially justified in \(0<\operatorname{Re}s<1\); the zero-integral subtraction extends the transformed functions across \(s=1\), with their integrable logarithmic tails retained.

Now \(\chi(1+z)=\pi z/\sin\pi z\), which is the moment-generating function of \(g_1\). Consequently a basis of the upper-wave space is

\[
F_j^{(r)}(x)=x^{-1}(-\partial_t)^j g_{N-r}(t)\big|_{t=\log x},
\qquad 0\leq j\leq r-1.
\]

The factors \(x^{-1}\) cancel the Jacobian \(dx=e^t dt\). Combining with the lower-tail polynomial Vandermonde proves the marginal density stated above.

## Appell kernel

Define

\[
M_p(z)=\left(\frac{\pi z}{\sin\pi z}\right)^p,
\qquad
\sum_{j\geq0}A_j^{(p)}(t)\frac{z^j}{j!}
=\frac{e^{tz}}{M_p(z)}.
\]

These are Appell polynomials: \(\partial_tA_j=jA_{j-1}\). Integration by parts and the generating function give

\[
\int_{\mathbb R} A_j^{(p)}(t)(-\partial_t)^k g_p(t)dt
=j!\,\delta_{jk}.
\]

This proves both the normalization and an explicit correlation kernel. In the density-first orientation,

\[
\boxed{K_{r,p}(t,s)=\sum_{j=0}^{r-1}
\frac{(-\partial_t)^j g_p(t)}{j!}A_j^{(p)}(s).}
\]

Thus \(\rho_1(t)=K(t,t)\) and

\[
\rho_2(t,s)=K(t,t)K(s,s)-K(t,s)K(s,t).
\]

The Pólya-ensemble terminology and additive-convolution framework are developed in [Förster–Kieburg–Kösters, arXiv:1710.08794](https://arxiv.org/abs/1710.08794) and [Kieburg, arXiv:1710.09481](https://arxiv.org/abs/1710.09481). The identification of the particular logistic powers here follows from the explicit tail recursion above.

## Finite residue for the one-point response

The spectral characteristic function is

\[
\mathcal A_{r,p}(\omega)
:=\left\langle\sum_i e^{i\omega t_i}\right\rangle.
\]

Using the Appell kernel and integration by parts,

\[
\mathcal A_{r,p}(\omega)=
\sum_{\ell=0}^{r-1}\binom r{\ell+1}(i\omega)^\ell
[z^\ell]\frac{M_p(i\omega+z)}{M_p(z)}.
\]

Since \(r+p=N\), the finite sum also has the compact residue form

\[
\boxed{\mathcal A_{r,p}(\omega)
=\frac1{i\omega}\operatorname{Res}_{z=0}
\left[\left(\frac{z+i\omega}{z}\right)^N
\left(\frac{\sin\pi z}{\sin\pi(z+i\omega)}\right)^p\right].}
\]

The apparent singularity at \(\omega=0\) is removable, giving \(\mathcal A(0)=r\). This expression requires a finite residue of order \(r\), not a multidimensional eigenvalue integral.

For the stress kernels in the log coordinate,

\[
g(t)=\frac14(\pi^2+t^2)\operatorname{sech}^2(t/2),
\qquad q(t)=\frac14t^2\operatorname{csch}^2(t/2),
\]

put \(\phi(\omega)=\pi\omega/\sinh\pi\omega\). Their Fourier transforms have the useful closed relations

\[
\widehat g=\pi^2\phi-\phi'',
\qquad
\widehat q=-\frac{(\phi^2)'}\omega.
\]

Both are nonnegative and even, with removable values at zero. Together with the Appell kernels, these identities reduce the same-node contribution to the stress response to one-dimensional Fourier integrals and finite derivatives. Adjacent-node contributions require the corresponding extended kernel, rather than multiplying independent node marginals.

## Matrix realization and exact moment

The density is also the eigenvalue law of a concrete Hermitian matrix. Let \(X_j,Y_j\) be independent \(r\)-by-\(p\) standard complex Gaussian matrices, with \(\mathbb E|X_{ab}|^2=1\). Then

\[
A_{r,p}=\sum_{j=1}^\infty
\frac{X_jX_j^\dagger-Y_jY_j^\dagger}{j}
\]

converges in mean-square Frobenius norm. For a Hermitian source \(S\),

\[
\mathbb E e^{i\operatorname{Tr}(SA_{r,p})}
=\prod_{j\geq1}\det(1+S^2/j^2)^{-p}
=\prod_{a=1}^r\left(\frac{\pi s_a}{\sinh\pi s_a}\right)^p,
\]

where \(s_a\) are the eigenvalues of \(S\). The Harish–Chandra integral and the derivative determinant give the same matrix characteristic function for the Pólya density, proving the realization.

In particular,

\[
\mathbb E\operatorname{Tr}A_{r,p}^2=\frac{\pi^2}{3}pr^2,
\qquad
\mathbb E(\operatorname{Tr}A_{r,p})^2=\frac{\pi^2}{3}pr,
\]

\[
\mathbb E\sum_{i<j}(t_i-t_j)^2
=\frac{\pi^2}{3}pr(r^2-1).
\]

These moments capture spectral spreading but do not bound the probability of small separations, which is what the localized stress kernels probe.

## Obstruction to a simple correlation bound

The determinantal kernel above is generally not Hermitian. Its off-diagonal product need not be nonnegative. For \(r=2,p=1\),

\[
K(t,s)=g_1(t)\,[1+s\tanh(t/2)].
\]

At \((t,s)=(5,-1/2)\), one factor in \(K(t,s)K(s,t)\) is
\(1-\tfrac12\tanh(5/2)>0\), while the other is
\(1-5\tanh(1/4)<0\). Hence

\[
\rho_2(5,-1/2)>\rho_1(5)\rho_1(-1/2).
\]

Thus the Hermitian-projection shortcut \(\rho_2\leq\rho_1\rho_1\) cannot be used here. The positivity of the original gauge-theory measure still guarantees \(\rho_2\geq0\), but it does not give that stronger upper bound.

An analytic completion of the tail bound now needs a controlled estimate of these explicit short-distance pair correlations, including adjacent levels, or cancellation after the Fourier integrals are assembled. The representation above removes the unknown marginal measure from that problem; it does not yet provide the needed \(O(N^2\log N)\) stress bound.
