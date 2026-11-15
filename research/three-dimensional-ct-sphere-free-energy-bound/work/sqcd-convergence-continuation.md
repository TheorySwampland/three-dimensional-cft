# SQCD bound with preserved convergence

Status, 2026-11-15: the ordinary \(\mathcal N=2\), compact \(U(N)_0\) SQCD bound now extends to every finite rank with \(n\geq37N/20\) vectorlike flavors. The new comparison preserves the matrix-integral tail below \(n=2N\), and the physical charge interval is proved in the enlarged range. The standard localization and infrared SCFT interpretation is retained; the new derivation awaits independent review.

## Result

Set

\[
T=\frac{733}{2500},\qquad
L=\log2-\frac{17\pi^2}{3000}-\frac{29\pi^4}{2880000},\qquad
h=\log\frac76,\qquad x_0=\frac{37}{20}.
\]

For all integers \(N\geq1\), \(n\geq37N/20\), ordinary SQCD with zero masses, zero FI parameter, no superpotential, and the standard full compact gauge normalization satisfies

\[
\boxed{
F\geq c_{\rm conv}C_T,
\qquad
c_{\rm conv}=\frac{\pi^4(x_0L+h)}{3(1+x_0\pi^2T)}
=6.803116447596\ldots>\frac{34}{5}>k_s.
}
\]

A separate uniform estimate is

\[
\boxed{F-k_sC_T>0.016784\,N^2.}
\]

For the new band \(37N/20\leq n\leq2N\), put \(\gamma=n/(2N)\). The more informative sphere lower bound is

\[
\boxed{
F\geq LnN+hN^2+N\log\frac{36}{35}
+\log\frac{\sqrt\pi\,\Gamma(\gamma+1/2)}{\Gamma(\gamma)}.
}
\]

Every displayed correction after the homogeneous terms is positive. The previous [ordinary-SQCD theorem](ordinary-sqcd-bound.md) has a stronger coefficient and gap for \(n\geq2N\), so the two results combine without a remaining rank threshold in the stated range.

## Input and strategy

Use the potential, chiral function, and normalized integral from [the ordinary-SQCD note](ordinary-sqcd-bound.md):

\[
a=1-r,\qquad f(a)=-\ell(a),\qquad
V(a,x)=-\ell(a+ix)-\ell(a-ix),
\]

\[
Z(a)=\frac1{N!}\int d^Nx\,
\prod_{i<j}4\sinh^2\pi(x_i-x_j)
e^{-n\sum_iV(a,x_i)}.
\]

The earlier center-of-mass identity proves strict concavity of \(F(a)=-\log Z(a)\) on the connected convergence domain \(na>N-1\), \(0<a<1\). Its scaled determinant comparison is

\[
V(a,x)\geq2f(a)+\log\cosh(2a\pi x).
\]

Replacing the rescaled root determinant by the original power of the Vandermonde loses convergence when \(n\leq2N-2\). Here a fractional Vandermonde power retains the exponential suppression. A fully normalized Selberg estimate controls that comparison integral.

The physical stress estimate remains

\[
C_T\leq\frac3{\pi^4}\left[N^2+\pi^2TnN\right]
\]

whenever the physical maximum obeys \(1/2<a_*<3/4\). The exact tangent certificate for \(t_0(a)<T\) was established in the previous note and is not rescanned here. The physical interval and monopole unitarity in the enlarged flavor range are proved below.

## Fractional root comparison

For \(b\geq1\), the elementary inequalities

\[
2\sinh(u/b)\leq b^{-1}(2\sinh u),\qquad
2\sinh(u/b)\leq(2\sinh u)^{1/b},\qquad u>0,
\]

give an initial interpolation family. If \(1/b\leq\gamma\leq1\), then

\[
2\sinh(u/b)\leq b^{-\theta}(2\sinh u)^\gamma,
\qquad \theta=\frac{b\gamma-1}{b-1}.
\]

The second inequality follows because the logarithm of the ratio has derivative \(b^{-1}[\coth(u/b)-\coth u]>0\), with limiting ratio one at infinity. This already preserves convergence after rescaling, and a sharper fixed comparison gives the coefficient used here:

\[
\boxed{
2\sinh(5u/6)\leq\frac67(2\sinh u)^\gamma,
\qquad \frac{11}{12}\leq\gamma\leq1.
}
\]

It suffices to prove the endpoint \(\gamma=11/12\), then interpolate with \(2\sinh(5u/6)\leq(5/6)(2\sinh u)\). Since \(5/6<6/7\), the latter interpolation never increases the constant.

At the first endpoint put \(q=e^{-u/3}\in(0,1)\), and write \(S_j(q)=1+q+\cdots+q^j\). Raising the comparison to the twelfth power reduces it exactly to positivity of the integer polynomial

\[
P(q)=6^{12}S_5(q)^{11}
-7^{12}q^3(1-q)S_4(q)^{12}.
\]

This degree-55 polynomial has a compact exact certificate: on each of \([0,1/2]\) and \([1/2,1]\), all 56 Bernstein coefficients are at least \(6^{12}>0\). The [companion program](sqcd-convergence-continuation.py) constructs these coefficients with rational arithmetic. For clarity, if \(P(q)=\sum_{k=0}^{55}p_kq^k\), its certificate on \([A,A+H]\) uses

\[
d_j=H^j\sum_{k=j}^{55}p_k\binom{k}{j}A^{k-j},\qquad
B_j=\sum_{k=0}^j d_k\frac{\binom jk}{\binom{55}k}.
\]

The Bernstein basis functions are nonnegative and sum to one, so the finite rational inequalities \(B_j\geq6^{12}\) prove \(P>0\) on the entire interval. This is a polynomial certificate, not a sample of the hyperbolic inequality.

## Balanced fractional Selberg bound

Define

\[
Z_N^{(\gamma)}=
\frac1{N!(2\pi)^N}\int_{[0,1]^N}
\prod_i[x_i(1-x_i)]^{\gamma-1}
|\Delta(x)|^{2\gamma}\,d^Nx.
\]

Selberg's integral, including the Weyl factor, simplifies to

\[
Z_N^{(\gamma)}=(2\pi)^{-N}
\prod_{k=1}^N
\frac{\Gamma(k\gamma)^3}{\Gamma((N+k)\gamma)\Gamma(\gamma)}.
\]

For every \(3/4\leq\gamma\leq1\) and every \(N\geq1\),

\[
\boxed{
Z_N^{(\gamma)}\leq2^{-2\gamma N^2}
\frac{\Gamma(\gamma)}{\sqrt\pi\,\Gamma(\gamma+1/2)}.
}
\]

Here is a finite-rank proof. Put \(B_N=2^{2\gamma N^2}Z_N^{(\gamma)}\) and \(z=(N+1)\gamma\). Gamma duplication gives

\[
\frac{B_{N+1}}{B_N}
=\frac{2^{1-\gamma}\Gamma(z)^3}
{\Gamma(\gamma)\Gamma(z+1/2)\Gamma(z-\gamma/2)
\Gamma(z+(1-\gamma)/2)}.
\]

The trigamma series implies \(\psi'(y)\geq1/y\). Taylor's formula for each of the three denominator factors therefore gives

\[
\log\frac{B_{N+1}}{B_N}
\leq(1-\gamma)[\log2-\psi(z)]-\log\Gamma(\gamma)
-\frac{\gamma^2-\gamma+1}{4z+2}.
\]

Convexity also gives \(\log\Gamma(\gamma)\geq\gamma_E(1-\gamma)\). If \(z\geq2\), use \(\psi(z)\geq1-\gamma_E\); the result is strictly negative. If \(3/2\leq z\leq2\), use \(\psi(z)\geq2-\gamma_E-2\log2\). Then

\[
\log\frac{B_{N+1}}{B_N}
\leq(1-\gamma)(3\log2-2)-\frac{\gamma^2-\gamma+1}{10}
<\frac1{40}-\frac3{40}<0.
\]

These two cases cover \(z\geq2\gamma\geq3/2\). Hence \(B_N\leq B_1\), and duplication gives \(B_1=\Gamma(\gamma)/[\sqrt\pi\Gamma(\gamma+1/2)]\). This last expression decreases from one at \(\gamma=1/2\), so its negative logarithm is positive in the range used here.

## Sphere estimate in the new band

Take \(b=6/5\), hence trial \(a_0=3/5\), and \(\gamma=n/(2N)\in[37/40,1]\). Rescale the Cartan variables by \(y_i=bx_i\). Applying the determinant comparison and the sharper root inequality gives

\[
Z(a_0)\leq e^{nN[\log2-2f(a_0)]}
b^{-N}\left(\frac67\right)^{N(N-1)}
\frac1{N!}\int d^Ny\,
\frac{\prod_{i<j}[4\sinh^2\pi(y_i-y_j)]^\gamma}
{\prod_i(2\cosh\pi y_i)^n}.
\]

The last integral is exactly \(Z_N^{(\gamma)}\). Indeed, the compact variable \(x=e^{2\pi y}/(1+e^{2\pi y})\) gives exponent \(n/2-\gamma(N-1)-1=\gamma-1\) at both endpoints. Thus its convergence is retained even though \(n<2N-2\) may hold.

Since \(2\gamma N^2=nN\), the powers of two cancel, and the normalized Selberg bound implies

\[
F(a_0)\geq2f(a_0)nN+N^2\log\frac76
+N\log\frac{36}{35}
+\log\frac{\sqrt\pi\Gamma(\gamma+1/2)}{\Gamma(\gamma)}.
\]

To bound the chiral value analytically, the partial-fraction expansion of \(\tan\) gives

\[
\tan x\leq x+\frac{x^3}{3(1-4x^2/\pi^2)},\qquad0\leq x<\pi/2.
\]

Apply this in

\[
f(3/5)=\frac{\log2}{2}
-\int_0^{1/10}\pi(1/2+u)\tan(\pi u)\,du.
\]

It gives \(2f(3/5)\geq L\), with the constant stated at the beginning. Strict concavity and the physical interval proved next imply \(F_{\rm physical}\geq F(a_0)\).

## Physical charge and monopole wall

The endpoint test at \(a=3/4\) from the previous note can be strengthened by retaining its negative quadratic moment. Use

\[
s(x)=\operatorname{sech}(2\pi x),\qquad
P(x)=V_a(3/4,x)=2\pi[x\tanh(2\pi x)-(3/4)s(x)].
\]

The exact identity

\[
|x|=\frac{P(x)}{2\pi}+\frac34s(x)
+|x|e^{-2\pi|x|}s(x)
\]

and the earlier dilation identity give, with \(a=3/4\),

\[
(na-N+1)\left\langle\sum_iP_i\right\rangle
\leq N^2-2\pi[na^2-(N-1)a]\left\langle\sum_i s_i\right\rangle
+2\pi\left\langle\sum_i[(N-1)|x_i|e^{-2\pi|x_i|}-nx_i^2]s_i\right\rangle.
\]

For \(\rho\geq37/20\),

\[
\boxed{x e^{-2\pi x}-\rho x^2<\frac1{25},\qquad x\geq0.}
\]

A short rational certificate suffices. Since \(\pi>31/10\), use \(e^{2\pi x}\geq1+(31/5)x+(961/50)x^2\). The claim follows from positivity of

\[
Q(x)=\frac1{25}-\frac{94}{125}x+\frac{6547}{2500}x^2
+\frac{1147}{100}x^3+\frac{35557}{1000}x^4.
\]

Its Bernstein coefficients are positive on \([0,1/20]\) and \([1/20,1/10]\). For \(x\geq1/10\), \(Q'(1/10)=32261/125000>0\) and \(Q''(x)>0\), so positivity continues to infinity. The companion program certifies both finite coefficient lists.

For \(N>1\), apply the bound with \(\rho=n/(N-1)\); the \(N=1\) negative moment can simply be dropped. The resulting effective coefficient is

\[
K=na^2-(N-1)(a+1/25).
\]

The unchanged tanh Ward identity gives \(\langle\sum_i s_i\rangle\geq N-N^2/(2an)\). For \(n\geq37N/20\),

\[
K\geq\frac{401}{1600}N+\frac{79}{100},\qquad
\left\langle\sum_i s_i\right\rangle\geq\frac{71}{111}N.
\]

Hence \(2\pi K\langle\sum_i s_i\rangle>N^2\), because \(28471\pi/88800>1\), already following from \(\pi>25/8\). Therefore \(F'(3/4)<0\) throughout the new band.

The lower endpoint must also respect monopole unitarity. Define \(a_v=(N-1/2)/n\), where the electric monopole charge is \(1/2\). If \(a_v\leq1/2\), the explicit charge derivative of the potential is nonnegative and gives \(F'(a_v)>0\). For \(1/2<a<1\), put

\[
q_a(x)=\frac{-\sin(2\pi a)}{\cosh(2\pi x)-\cos(2\pi a)}.
\]

One has

\[
xV_x=aV_a+2\pi(a^2+x^2)q_a(x),\qquad
(a^2+x^2)q_a(x)\leq a^2\tan\pi(a-1/2).
\]

The last bound follows from \(\cosh(2\pi x)-1\geq2\pi^2x^2\) and \(2\pi^2a^2\geq1-\cos(2\pi a)\). Dilation and \(u\coth u\geq1\) then give

\[
\boxed{aF'(a)\geq N^2-2\pi nNa^2\tan\pi(a-1/2).}
\]

At \(a=a_v\), use \(na_v<N\) and \(a_v\leq20/37<11/20\). The elementary estimate

\[
2\pi a_v\tan\pi(a_v-1/2)
\leq\frac{11\pi^2}{200(1-\pi^2/800)}<1
\]

proves \(F'(a_v)>0\).

Strict concavity now locates the unique maximum at \(a_v<a_*<3/4\). It also has \(a_*>1/2\): either \(a=1/2\) converges and its derivative is positive, or the lower convergence boundary itself is at least \(1/2\). Thus the standard mesons and monopoles are strictly above their unitarity bounds, and the usual SQCD extremization has no corresponding accidental-field correction in this range. This establishes the physical branch used in the sphere comparison.

## Target comparison

Write \(x=n/N\in[37/20,2]\). Combining the sphere estimate with the stress bound gives

\[
D\geq N^2\left[x\left(L-\frac{3k_sT}{\pi^2}\right)
+h-\frac{3k_s}{\pi^4}\right]
+N\log\frac{36}{35}
+\log\frac{\sqrt\pi\Gamma(\gamma+1/2)}{\Gamma(\gamma)}.
\]

The coefficient of \(x\) is positive. At \(x=37/20\), the bracket is \(0.016784701588\ldots>0.016784\). The homogeneous ratio

\[
\frac{\pi^4(xL+h)}{3(1+x\pi^2T)}
\]

increases with \(x\), since \(L>\pi^2Th\); its minimum is \(c_{\rm conv}\). Exact rational certificates prove the stated decimal margins and compare the coefficient with the stronger earlier \(n\geq2N\) result. No matrix-integral scan enters these signs.

## General comparison and remaining interval

The mechanism is not tied to the fixed parameters above. For a trial \(a>1/2\), set \(b=2a\), choose \(1/b\leq\gamma\leq1\), and supply a valid constant \(K\) in

\[
2\sinh(u/b)\leq K(2\sinh u)^\gamma.
\]

The compact comparison is then an ordinary Selberg integral with

\[
\alpha=\frac n2-\gamma(N-1)>0,
\]

and its exact normalization is

\[
Z(a)\leq
\frac{e^{nN[\log2-2f(a)]}b^{-N}K^{N(N-1)}}{N!(2\pi)^N}
\prod_{j=0}^{N-1}
\frac{\Gamma(\alpha+j\gamma)^2\Gamma(1+(j+1)\gamma)}
{\Gamma(2\alpha+(N+j-1)\gamma)\Gamma(1+\gamma)}.
\]

In particular, choosing \(\gamma=1/(2a)\) makes \(\alpha>0\) exactly equivalent to the original convergence condition \(na>N-1\). The previously lost convergence is therefore a weakness of the comparison, not an obstruction to a finite normalized bound.

The current constants and physical endpoint proof do not settle the remaining ordinary-SQCD range \(N<n<37N/20\). The matched Aharony branches already covered in [the previous note](ordinary-sqcd-bound.md) remain valid there. A continuation can optimize the comparison parameters or sharpen the integrated stress estimate; pointwise stress maxima still lose information about the eigenvalue distribution in the lower-flavor regime. No counterexample to the universal proposition has been found.

## Reproduction

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/sqcd-convergence-continuation.py
```

The program certifies the two polynomial inequalities and the numerical constant separations using exact rational arithmetic. The fractional Selberg estimate, global concavity, and Ward identities have the analytic derivations above. The proof assumes the same standard SQCD localization/SCFT framework as the earlier theorem and does not extend to Chern–Simons phases, another global gauge form, or a superpotential deformation.
