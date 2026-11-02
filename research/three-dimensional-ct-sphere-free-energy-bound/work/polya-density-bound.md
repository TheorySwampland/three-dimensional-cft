# Hardy estimate for the logistic Pólya density

## Status

This note proves a sufficient large-rank bound for the balanced tail, using the [elementary hyperbolic integral estimate](hyperbolic-ratio-bound.md). Within the positive localization framework,

\[
\boxed{\liminf_{q\to\infty}
\frac{F(T[SU(q)])}{C_T(T[SU(q)])}
\geq\frac{\pi^4}{3e}>k_s.}
\]

Consequently every sufficiently large rank in this tail family obeys the target inequality. No assertion for every finite tail rank follows from an unspecified asymptotic error constant. The derivation has not undergone separate independent review, and no literature novelty claim is made.

The [Pólya representation](tail-polya.md) fixes the rank \(r\), convolution power \(p\), and one-point intensity \(\rho_{r,p}\). The [Fourier variance identity](polya-fourier-variance.md) gives the relevant positive coefficients. All ranks and convolution powers here are positive integers.

## Inner function and exact norm

Put \(v=\pi\omega\), and define

\[
C_{p,v}(z)=\left[
\frac1z\frac{\sinh(vz/(1-z))}{\sinh(v/(1-z))}
\right]^p=\sum_{d\geq0}c_d^{(p)}(v)z^d.
\]

The apparent singularity at \(z=0\) is removable. The product

\[
C_{p,v}(z)=\prod_{n\geq1}
\left[
\frac{(1-z)^2+(vz/(\pi n))^2}
{(1-z)^2+(v/(\pi n))^2}
\right]^p
\]

is an inner function of \(z\) in the unit disk. Each factor is the product of two Blaschke factors, with zeros \((1\pm iv/(\pi n))^{-1}\); its poles are outside the disk. The infinite product converges locally uniformly. In particular \(|C_{p,v}(z)|\leq1\) and \(\sum_d|c_d^{(p)}(v)|^2=1\) for \(v>0\).

The coefficients in the Fourier sum of squares are exactly these \(c_d\). The characteristic function of the intensity is

\[
\widehat\rho_{r,p}(v/\pi)
=[z^{r-1}]\frac{C_{p,v}(z)}{(1-z)^2}
=\sum_{d=0}^{r-1}(r-d)c_d^{(p)}(v).
\]

The integrated trace and integrated squared characteristic function agree:

\[
\int_{\mathbb R}|\widehat\rho_{r,p}(\omega)|^2\,d\omega
=\int_{\mathbb R}\mathcal S_{r,p}(\omega)\,d\omega.
\]

One direct reason is Fourier inversion in the kernel identity
\(\mathcal S(\omega)=\iint e^{i\omega(t-s)}K(t,s)K(s,t)\,dt\,ds\): integration in \(\omega\) restricts to \(s=t\), leaving \(\rho(t)^2\). Exponential decay and the finite Appell sum justify this identity, or it can first be applied with a Gaussian Fourier cutoff and then passed to the limit.

Consequently, on defining

\[
J_d^{(p)}=\frac1{\pi^2}\int_0^\infty|c_d^{(p)}(v)|^2\,dv\geq0,
\]

we obtain the exact formula

\[
\boxed{\|\rho_{r,p}\|_2^2
=\sum_{d=0}^{r-1}(r-d)J_d^{(p)}.}
\]

This formula, rather than a pointwise bound on \(\rho\), is what the stress estimate needs.

## Hyperbolic estimate

For \(|z|=\eta<1\), write

\[
s=\eta^2,\qquad
\tau=\frac{1-s}{|1-z|^2}>0.
\]

The two arguments of the hyperbolic sine in \(C\) have the same imaginary part and real parts \((\tau-1)v/2\) and \((\tau+1)v/2\). The identity \(|\sinh(x+iy)|^2=(\cosh 2x-\cos2y)/2\), maximized over the common cosine, gives

\[
|C_{p,v}(z)|^2\leq
s^{-p}
\left[
\frac{\cosh(|\tau-1|v/2)}{\cosh((\tau+1)v/2)}
\right]^{2p}.
\]

The [hyperbolic ratio lemma](hyperbolic-ratio-bound.md) supplies the universal constant \(C_0=3\sqrt2/2\) in

\[
\tag{I}
\int_0^\infty
\left[
\frac{\cosh(|\tau-1|v/2)}{\cosh((\tau+1)v/2)}
\right]^{2p}dv
\leq\frac1{2p\min(\tau,1)}
+\frac{C_0}{\sqrt{p\tau}}
\]

for all \(p\geq1\), \(\tau>0\). Its proof uses convexity of \(\log\cosh\) to compare the ratio with a power of \(\operatorname{sech}\), followed by elementary small- and large-exponent estimates. The leading coefficient \(1/2\) is retained.

Parseval on the circle and Tonelli give

\[
\sum_{d\geq0}J_d^{(p)}s^d
=\frac1{\pi^2}\frac1{2\pi}
\int_0^{2\pi}\!d\theta\int_0^\infty
|C_{p,v}(\sqrt s e^{i\theta})|^2dv.
\]

The elementary angular estimates

\[
\left\langle\tau^{-1}\right\rangle_\theta
=\frac{1+s}{1-s},\quad
\left\langle\frac1{\min(\tau,1)}\right\rangle_\theta
\leq\frac2{1-s},\quad
\left\langle\tau^{-1/2}\right\rangle_\theta
\leq\frac2{\sqrt{1-s}}
\]

therefore imply

\[
\boxed{
\sum_{d\geq0}J_d^{(p)}s^d
\leq s^{-p}\left[
\frac1{\pi^2p(1-s)}
+\frac{2C_0}{\pi^2\sqrt{p(1-s)}}
\right].}
\]

## Discrete coefficient estimate

For \(0<s<1\), positivity of the \(J_d\) gives

\[
\|\rho_{r,p}\|_2^2
\leq M_r(s)\sum_{d\geq0}J_d^{(p)}s^d,
\qquad
M_r(s)=\max_{0\leq d<r}(r-d)s^{-d}.
\]

Writing \(s=e^{-h}\), continuous maximization yields

\[
M_r(e^{-h})\leq\frac{e^{hr-1}}h
\quad\text{if }hr\geq1,
\qquad
M_r(e^{-h})\leq er\quad\text{if }hr\leq1.
\]

Suppose first \(p\leq r\), and choose \(h=2/r\). Then \(M_r\leq er/2\), \(s^{-p}=e^{2p/r}\), and

\[
\frac1{1-e^{-2/r}}\leq\frac r2+1.
\]

Using \(e^{2p/r}\leq1+(e^2-1)p/r\), valid on this range, proves

\[
\boxed{
\|\rho_{r,p}\|_2^2
\leq\frac{e}{4\pi^2}\frac{r^2}{p}
+C_1\left(r+\frac{r^{3/2}}{\sqrt p}\right),
\qquad p\leq r,}
\]

with a universal \(C_1\) determined by \(C_0\). The terms \(r/p\) produced during expansion are at most \(r\). The displayed coefficient is \(e/4=0.679570\ldots\), so the estimate has room below coefficient one despite not being asymptotically sharp.

For \(p\geq r\), choose \(h=1/p\). Then \(s^{-p}=e\), \(M_r\leq er\), and \(1/(1-s)\leq p+1\leq2p\). The generating bound becomes a universal constant, yielding

\[
\boxed{\|\rho_{r,p}\|_2^2\leq C_2r,\qquad p\geq r.}
\]

Both estimates include their overlapping boundary \(p=r\); either may be used there.

## Explicit finite envelope

A useful refinement retains an explicit bound before asymptotic notation. Put \(q=r+p\). If \(p\leq r\), choose \(h=2/q\) instead. Then \(hr\geq1\), and the exponential factors cancel exactly:

\[
s^{-p}M_r(s)\leq\frac{e^{h(r+p)-1}}h=\frac{eq}{2}.
\]

Consequently define

\[
U_{r,p}=\frac{e(r+p)}{2\pi^2}
\left[
\frac1{p(1-e^{-2/(r+p)})}
+\frac{3\sqrt2}{\sqrt{p(1-e^{-2/(r+p)})}}
\right],\qquad p\leq r.
\]

For \(p>r\), use \(h=1/p\). Now \(hr<1\), so the exact maximum is \(M_r(e^{-h})=r\). Define

\[
U_{r,p}=\frac{er}{\pi^2}
\left[
\frac1{p(1-e^{-1/p})}
+\frac{3\sqrt2}{\sqrt{p(1-e^{-1/p})}}
\right],\qquad p>r.
\]

The fully explicit inequality is

\[
\boxed{\|\rho_{r,p}\|_2^2\leq U_{r,p}.}
\]

In the second range \(p(1-e^{-1/p})\geq1/2\), so \(U_{r,p}\leq8er/\pi^2\). For a whole tail put

\[
m=\lfloor q/2\rfloor,\quad k=q-m-1,\quad
\delta_q=1-e^{-2/q},\quad
H_m=\sum_{p=1}^m\frac1p,\quad
S_m=\sum_{p=1}^m\frac1{\sqrt p}.
\]

Then the simpler explicit sum bound is

\[
\boxed{\sum_{p=1}^{q-1}\|\rho_{q-p,p}\|_2^2
\leq V_q:=
\frac{eq}{2\pi^2}
\left[\frac{H_m}{\delta_q}
+\frac{3\sqrt2 S_m}{\sqrt{\delta_q}}\right]
+\frac{4e}{\pi^2}k(k+1).}
\]

Thus \(V_q\), or the tighter finite sum \(\sum_p U_{q-p,p}\), provides a directly evaluable bound without an unspecified constant.

## Tail sum and stress consequence

Set \(r=q-p\). The preceding estimates imply

\[
\boxed{\sum_{p=1}^{q-1}\|\rho_{q-p,p}\|_2^2
\leq\frac{e}{4\pi^2}q^2\log q+O(q^2).}
\]

Indeed, \(\sum_{p<q}(q-p)^2/p=q^2\log q+O(q^2)\), while

\[
\sum_{p\leq q/2}\frac{(q-p)^{3/2}}{\sqrt p}
\leq q^{3/2}\sum_{p\leq q/2}p^{-1/2}=O(q^2),
\qquad
\sum_{p<q}(q-p)=O(q^2).
\]

For the stress kernels \(a,b\) in [the exact tail formula](tail-stress-kernel.md), \(\|a\|_1=4\pi^2/3\) and \(\|b\|_1=2\pi^2/3\). Young's inequality and the Fourier variance estimate imply that all same-node mean terms are at most \(\|b\|_1\sum_r\|\rho_r\|_2^2\). For adjacent nodes,

\[
\iint a(t-s)\rho_r(t)\rho_{r+1}(s)dt\,ds
\leq\frac{\|a\|_1}{2}
\left(\|\rho_r\|_2^2+\|\rho_{r+1}\|_2^2\right).
\]

The total adjacent mean term is thus at most \(\|a\|_1\sum_r\|\rho_r\|_2^2\). The covariance error on edge \(r,r+1\) is at most \(\sqrt{r(r+1)}a(0)\), where \(a(0)=\pi^2/4\). The top fundamental term is at most \(q(q-1)\pi^2/4\), by \(a\leq\pi^2/4\). Therefore the explicit finite stress bound is

\[
\boxed{
H_q\leq q(q-1)\left(\frac12+\frac{\pi^2}{4}\right)
+\frac{\pi^2}{4}\sum_{r=1}^{q-2}\sqrt{r(r+1)}
+2\pi^2\sum_{p=1}^{q-1}U_{q-p,p}.}
\]

Replacing the last sum by \(V_q\) gives a slightly weaker expression involving only two elementary finite sums. One may also use
\(\sum_{r=1}^{q-2}\sqrt{r(r+1)}\leq q(q-2)/2\).
In particular,

\[
\boxed{H_q:=\frac{\pi^4}{3}C_T(T[SU(q)])
\leq\frac e2q^2\log q+O(q^2).}
\]

Together with \(F_q=\tfrac12q^2\log q+O(q^2)\), this establishes

\[
\liminf_{q\to\infty}\frac{F_q}{C_T(T[SU(q)])}
\geq\frac{\pi^4}{3e}=11.9\ldots>k_s.
\]

Equivalently, in a form that avoids dividing by a possibly small stress coefficient, the target slack \(D_q=F_q-k_sC_T\) satisfies

\[
\boxed{\liminf_{q\to\infty}\frac{D_q}{q^2\log q}
\geq\frac12-\frac{3k_s e}{2\pi^4}>0.}
\]

Strict positivity already follows from the coarse analytic bounds \(k_s<7\), \(e<3\), and \(\pi>3\).

This excludes violations along all sufficiently large ranks of this tail family. The explicit finite inequalities above do not by themselves claim positivity at every rank; no enormous finite-rank scan has been performed. A finite-rank completion and the universal CFT proposition remain open.

The longer [Cauchy remainder estimate](polya-density-remainder.md) sharpens the leading stress coefficient from \(e/2\) to one. The shorter theorem here stands on the elementary hyperbolic estimate and its own explicit finite envelope.
