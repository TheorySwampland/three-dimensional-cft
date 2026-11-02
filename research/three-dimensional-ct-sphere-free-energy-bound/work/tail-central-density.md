# Logistic Pólya central density

## Result and limitation

For the rank-\(r\), convolution-power-\(p\) logistic Pólya ensemble appearing at a node of \(T[SU(q)]\),

\[
\boxed{\rho_{r,p}(0)\leq\frac1{\pi^2}\left(\frac rp+2\right),
\qquad r,p\in\mathbb N.}
\]

Here \(\int\rho_{r,p}(t)dt=r\). The coefficient of \(r/p\) has the scale needed for a uniform balanced-tail stress estimate. This is only a bound at the center. It is not yet a bound on \(\|\rho_{r,p}\|_\infty\) or \(\|\rho_{r,p}\|_2\), and does not settle the all-rank CFT inequality. The derivation below is analytic and awaits separate review.

## Positive central representation

Use the definitions in [the Pólya note](tail-polya.md): \(g_p\) is the \(p\)-fold convolution of \(g_1(t)=1/[4\cosh^2(t/2)]\), and

\[
\phi_p(\omega)=\left(\frac{\pi\omega}{\sinh\pi\omega}\right)^p,
\qquad
\rho_{r,p}(t)=\sum_{j=0}^{r-1}
A_j^{(p)}(t)\frac{(-\partial_t)^j g_p(t)}{j!}.
\]

Let \(S_p\) be the sum of \(p\) independent uniform variables on \([-\pi,\pi]\). Its moment generating function is

\[
\mathbb E e^{uS_p}=\left(\frac{\sinh\pi u}{\pi u}\right)^p
=\phi_p(u)^{-1}.
\]

The Appell generating function at zero gives \(A_j^{(p)}(0)=i^j\mathbb ES_p^j\). Odd terms vanish, while the signs of the even Appell values and the even Fourier derivatives cancel. Therefore

\[
\rho_{r,p}(0)=\frac1\pi\int_0^\infty du\,
\phi_p(u)
\sum_{2j<r}\frac{\mathbb ES_p^{2j}}{(2j)!}u^{2j}.
\]

Every term in this representation is nonnegative.

## Poisson interpretation

Put \(v=\pi u\). For \(v>0\), let \(X_v\) be a Poisson variable of mean \(v\), conditioned to be odd. Then

\[
\mathbb P(X_v=2j+1)
=\frac{v^{2j+1}}{(2j+1)!\sinh v}.
\]

Thus the Taylor coefficients of \((\sinh v/v)^p\), normalized by that same function, are the probability distribution of

\[
K_v=\sum_{a=1}^p(X_v^{(a)}-1),
\]

with independent conditioned variables. The central representation becomes exactly

\[
\rho_{r,p}(0)=\frac1{\pi^2}\int_0^\infty
\mathbb P(K_v<r)\,dv.
\]

## Stochastic bound

An odd-conditioned Poisson variable satisfies

\[
X_v\ \succeq_{\rm st}\ Y_v-1,
\qquad Y_v\sim\operatorname{Poisson}(v).
\]

To prove this, set \(E_L(v)=\sum_{j=0}^{L}v^j/j!\). At an odd threshold \(L-1\), with \(L\) even, the required CDF comparison is equivalent to

\[
E_L(-v)\geq e^{-2v}E_L(v).
\]

The even Taylor remainder gives \(E_L(-v)\geq e^{-v}\), while positivity of the exponential series gives \(E_L(v)\leq e^v\). These prove the comparison. An even threshold follows from the preceding odd threshold and monotonicity of the unconditioned CDF.

Independent stochastic couplings and Poisson additivity now yield

\[
K_v\succeq_{\rm st}\operatorname{Poisson}(pv)-2p.
\]

Consequently

\[
\rho_{r,p}(0)
\leq\frac1{\pi^2}\int_0^\infty
\mathbb P\!\left(\operatorname{Poisson}(pv)\leq r+2p-1\right)dv
=\frac{r+2p}{p\pi^2}.
\]

The last equality follows by integrating each Poisson probability: \(\int_0^\infty e^{-pv}(pv)^j/j!\,dv=1/p\). This proves the stated bound.

## Why a center bound is insufficient

Even the elementary rank-two, \(p=1\) density has a local minimum at zero:

\[
\rho_{2,1}(t)=g_1(t)-t g_1'(t)
=\frac14+\frac{t^2}{16}+O(t^4).
\]

It is therefore invalid to replace \(\|\rho\|_\infty\) by \(\rho(0)\). The separately established [Fourier-variance bound](polya-fourier-variance.md) controls the covariance correction to stress observables. What remains is a uniform intensity or integrated \(L^2\) estimate with a comparably controlled leading \(r/p\) coefficient.

## Exact partial-fraction continuation

A further exact representation isolates the natural Cauchy profile. Define

\[
a_n=\pi(p+2n),\quad b_k=\pi(p-2k),\quad
c_n=\binom{n+p-1}{p-1},\quad e_k=(-1)^k\binom pk,
\]

\[
R_{n,k}(t)=\frac{t+i b_k}{t+i a_n}.
\]

The Fourier expansion

\[
\phi_p(\omega)=(2\pi)^p\omega^p
\sum_{n\geq0}c_n e^{-a_n\omega}\quad(\omega>0)
\]

and the finite-difference expression

\[
A_j^{(p)}(t)=\frac{j!}{(j+p)!}
\frac1{(2\pi i)^p}\sum_{k=0}^{p}e_k(t+i b_k)^{j+p}
\]

allow the finite Appell sum to be evaluated geometrically. The result is

\[
\boxed{\rho_{r,p}(t)=\frac{rp}{t^2+p^2\pi^2}
+\frac1{2\pi^2}\operatorname{Re}
\sum_{\substack{n\geq0,\ 0\leq k\leq p\\n+k>0}}
\frac{c_ne_k}{n+k}
R_{n,k}(t)^p\bigl[1-R_{n,k}(t)^r\bigr].}
\]

The term \((n,k)=(0,0)\) gives the displayed leading profile. For all other terms \(|R_{n,k}(t)|\leq1\). At fixed \(r,p,t\), the remaining sum over \(n\) converges absolutely, with large-\(n\) terms of order \(n^{-2}\).

This formula is a possible route from the central estimate to a uniform bound. Its alternating finite difference in \(k\) is essential: replacing it by the sum of absolute values introduces an uncontrolled \(2^p\) factor. No uniform bound on that remainder is claimed here.
