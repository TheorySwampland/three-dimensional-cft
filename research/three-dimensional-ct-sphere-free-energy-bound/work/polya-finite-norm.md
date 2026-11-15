# Finite logistic Pólya norm bound

## Result

Within the positive localization framework of [the balanced-tail representation](tail-stress-kernel.md), every standard massless, zero-FI \(T[SU(q)]\) theory satisfies the target:

\[
\boxed{F_q-k_sC_{T,q}>0\qquad(q\geq2).}
\]

The proof combines the existing exact \(q=2,3\) results, an elementary \(q=4\) endpoint bound, an outward-interval certificate of explicit analytic inequalities for \(5\leq q\leq511\), and the following analytic bound for all larger ranks:

\[
\boxed{F_q-k_sC_{T,q}>0.0654\,q^2\qquad(q\geq512).}
\]

The large-rank argument gives a finite cutoff for the previous eventual-positivity result without an assumed asymptotic remainder. The finite certificate evaluates only elementary bounds; it does not approximate the high-dimensional localization integral or the Appell stress integral. The new estimate and derivation await independent review. This completes the balanced-tail subclass, not the universal CFT proposition.

The main improvement is an elementary hyperbolic integral inequality whose remainder is bounded by \(\log2\), rather than a singular Gaussian estimate. It also supplies a substantially tighter finite density envelope at arbitrary rank and convolution power.

## Hyperbolic integral

For \(\tau>0\), put \(m=\min(\tau,1)\), \(M=\max(\tau,1)\). Then for every \(p>0\),

\[
\boxed{
\int_0^\infty
\left[\frac{\cosh(|\tau-1|v/2)}
{\cosh((\tau+1)v/2)}\right]^{2p}dv
\leq\frac1{2pm}+\frac{\log2}{M}.}
\tag{1}
\]

To prove this, fix \(x\geq0\) and define

\[
f_x(a)=\log\cosh((1+a)x/2)-\log\cosh((1-a)x/2),
\qquad 0\leq a\leq1.
\]

Its second derivative is

\[
f_x''(a)=\frac{x^2}{4}
\left[\operatorname{sech}^2((1+a)x/2)
-\operatorname{sech}^2((1-a)x/2)\right]\leq0.
\]

Since \(f_x(0)=0\), \(f_x(1)=\log\cosh x\), concavity gives \(f_x(a)\geq a\log\cosh x\). Apply this with \(x=Mv\), \(a=m/M\). The integral in (1) is at most

\[
\frac1M J(pm/M),\qquad
J(t)=\int_0^\infty\operatorname{sech}^{2t}x\,dx.
\]

The change of variables \(u=2\log\cosh x\) yields

\[
J(t)=\frac12\int_0^\infty
e^{-tu}(1-e^{-u})^{-1/2}du.
\]

Consequently

\[
0\leq J(t)-\frac1{2t}
\leq\frac12\int_0^\infty
\left[(1-e^{-u})^{-1/2}-1\right]du
=\log2.
\]

For the last integral, set \(y=\sqrt{1-e^{-u}}\); its integrand times \(du/2\) becomes \(dy/(1+y)\). This proves (1). The argument applies to all positive real \(p\), although the tail uses integer \(p\).

One may also retain the complementary bound

\[
J(t)\leq\frac1{2t}+\frac{\sqrt\pi}{2\sqrt t}.
\]

Indeed \((1-e^{-u})^{-1}\leq1+u^{-1}\), and therefore \((1-e^{-u})^{-1/2}\leq1+u^{-1/2}\). The smaller of the two remainders can be used in finite optimization; only (1) is needed for the cutoff below.

## Generating envelope

Use the coefficient identity already proved in [the Hardy norm note](polya-density-bound.md):

\[
C_{p,v}(z)=\left[\frac1z
\frac{\sinh(vz/(1-z))}{\sinh(v/(1-z))}\right]^p
=\sum_{d\geq0}c_d^{(p)}(v)z^d,
\]

\[
J_d^{(p)}=\frac1{\pi^2}\int_0^\infty
|c_d^{(p)}(v)|^2dv\geq0,
\qquad
\|\rho_{r,p}\|_2^2=\sum_{d=0}^{r-1}(r-d)J_d^{(p)}.
\tag{2}
\]

On the circle \(|z|=\sqrt s<1\), put

\[
\tau=\frac{1-s}{|1-z|^2}.
\]

The established hyperbolic modulus bound and (1) give

\[
\int_0^\infty|C_{p,v}(z)|^2dv
\leq s^{-p}\left[
\frac1{2p\min(\tau,1)}
+\frac{\log2}{\max(\tau,1)}\right].
\]

Both angular averages are elementary. With \(a=\arccos\sqrt s\), define

\[
A(s)=1+\frac{2s(1-a/\pi)+2\sqrt{s(1-s)}/\pi}{1-s},
\]

\[
B(s)=1-\frac{2\sqrt{s(1-s)}-2sa}{\pi(1-s)}.
\]

They equal respectively \(\langle1/\min(\tau,1)\rangle\) and \(\langle1/\max(\tau,1)\rangle\). In particular,

\[
A(s)\leq\frac2{1-s},\qquad 0<B(s)\leq1.
\]

Circle Parseval and Tonelli now prove

\[
\boxed{
\sum_{d\geq0}J_d^{(p)}s^d
\leq\frac{s^{-p}}{\pi^2}
\left[\frac{A(s)}{2p}+(\log2)B(s)\right].}
\tag{3}
\]

Thus for any \(0<s<1\), a fully explicit finite envelope is

\[
\boxed{
\|\rho_{r,p}\|_2^2\leq
\frac{s^{-p}M_r(s)}{\pi^2}
\left[\frac{A(s)}{2p}+(\log2)B(s)\right],
\quad
M_r(s)=\max_{0\leq d<r}(r-d)s^{-d}.}
\tag{4}
\]

An infimum over \(s\) can tighten (4), but no optimization is required to make it a rigorous bound: every chosen \(s\) gives one. This separates a proved analytic envelope from any numerical minimization used to illustrate it.

## Common contour for the full tail

Set \(q=r+p\) and choose \(s=e^{-2/q}\). For every \(h>0\),

\[
M_r(e^{-h})\leq\frac{e^{hr-1}}h.
\]

This follows by writing \((r-d)e^{hd}=e^{hr}y e^{-hy}\) with \(y=r-d>0\), and maximizing over all \(y>0\). It holds also when \(hr<1\). Hence

\[
s^{-p}M_r(s)\leq\frac{eq}{2}.
\]

Use \(A(s)\leq2/(1-s)\) and \(B(s)\leq1\). Equation (4) gives

\[
\boxed{
\|\rho_{q-p,p}\|_2^2
\leq\frac{eq}{2\pi^2}
\left[\frac1{p(1-e^{-2/q})}+\log2\right],
\qquad 1\leq p<q.}
\tag{5}
\]

The sharper angular averages in (4) remain available if needed. Summing (5),

\[
2\pi^2\sum_{p=1}^{q-1}\|\rho_{q-p,p}\|_2^2
\leq eq\left[
\frac{\mathsf H_{q-1}}{1-e^{-2/q}}+(q-1)\log2\right],
\]

where \(\mathsf H_n=\sum_{j=1}^n1/j\).

The positive-Fourier stress estimate already derived in [the Hardy note](polya-density-bound.md) is

\[
H_q:=\frac{\pi^4}{3}C_{T,q}
\leq P_q+2\pi^2\sum_{p=1}^{q-1}\|\rho_{q-p,p}\|_2^2,
\]

\[
P_q=q(q-1)\left(\frac12+\frac{\pi^2}{4}\right)
+\frac{\pi^2}{4}\sum_{r=1}^{q-2}\sqrt{r(r+1)}.
\]

Since \(\sqrt{r(r+1)}\leq r+1/2\),

\[
P_q\leq\left(\frac12+\frac{3\pi^2}{8}\right)q^2
-\left(\frac12+\frac{\pi^2}{2}\right)q.
\]

Finally,

\[
\frac1{1-e^{-2/q}}\leq\frac q2+\frac12+\frac1{6q}.
\]

For example, the partial-fraction expansion of \(\coth x\) gives \(\coth x\leq x^{-1}+x/3\), and \((1-e^{-2x})^{-1}=(1+\coth x)/2\). We have proved the convenient finite stress bound

\[
\boxed{
H_q\leq
\left(\frac12+\frac{3\pi^2}{8}\right)q^2
-\left(\frac12+\frac{\pi^2}{2}\right)q
+eq\left[
\left(\frac q2+\frac12+\frac1{6q}\right)\mathsf H_{q-1}
+(q-1)\log2\right].}
\tag{6}
\]

## Four-flavor endpoint

The exact stress insertion also has the elementary particle-count bound

\[
H_q\leq\sum_{r=1}^{q-1}r^2+\frac{\pi^2}{4}n_{\mathrm{hyp}},
\]

because \(a(t)\leq\pi^2/4\), \(b(t)\leq1\), and the explicit rank term plus the number of ordered roots is \(\sum_r[r+r(r-1)]=\sum_r r^2\). Here \(n_{\mathrm{hyp}}\) counts hypermultiplet weights. For \(T[SU(4)]\), the two bifundamentals and the four fundamentals at rank three give \(n_{\mathrm{hyp}}=2+6+12=20\). Hence

\[
H_4\leq14+5\pi^2,
\qquad
F_4=6\log(2\pi)+\log12.
\]

Using \(\alpha=3k_s/\pi^4<0.207\), \(\pi^2<9.87\), \(\log(2\pi)>1.837\), and \(\log12>2.484\),

\[
\boxed{F_4-k_sC_{T,4}>13.506-0.207\cdot63.35=0.39255.}
\]

This is an analytic finite-rank check from bounded insertions, without evaluating the Appell integral.

## Uniform cutoff

The full sphere value is

\[
F_q=\frac{q(q-1)}2\log(2\pi)+\sum_{j=1}^{q-1}\log(j!).
\]

Monotonicity of \(\log x\) and then of \(x\log x\), for \(x\geq1\), gives

\[
\log(j!)\geq j\log j-j+1,
\qquad
\sum_{j=1}^{q-1}j\log j\geq\int_1^{q-1}x\log x\,dx.
\]

Therefore

\[
F_q\geq\frac{q(q-1)}2\log(2\pi)
+\frac{(q-1)^2}{2}\log(q-1)
-\frac{(q-1)^2}{4}-\frac{q(q-1)}2+q-\frac34.
\tag{7}
\]

For \(n\geq6\), \(\mathsf H_n-\log n\) decreases and \(\mathsf H_6-\log6<2/3\), so

\[
\mathsf H_{q-1}\leq\log q+\frac23\qquad(q\geq7).
\]

Set \(N=512\) and define the rational constants

\[
a=\frac12\left(\frac{511}{512}\right)^2,
\qquad
c=\frac12\frac{511}{512}\frac{1837}{1000}
-\frac34-\frac1{1022},
\]

\[
b=\frac{2719}{2000}
\left(1+\frac1{512}+\frac1{3\cdot512^2}\right),
\]

\[
d=\frac12+\frac38\frac{987}{100}
+\frac{2719}{1000}\frac{694}{1000}+\frac23b.
\]

For all \(q\geq512\), equation (7) implies

\[
\frac{F_q}{q^2}\geq a\log q+c.
\]

Here use \(\log(q-1)\geq\log q-1/511\), \(\log(2\pi)>1.837\), retain the positive coefficient of \(\log q\), and lower-bound the two negative quadratic terms by \(-1/4\) and \(-1/2\). The remaining term \((q-3/4)/q^2\) is positive and may be discarded.

Likewise (6), after discarding its negative linear term, implies

\[
\frac{H_q}{q^2}\leq b\log q+d.
\]

This uses \(e<2.719\), \(\pi^2<9.87\), \(\log2<0.694\), and \(q^{-1}\leq512^{-1}\). Put \(\alpha=3k_s/\pi^4<0.207\). These elementary numerical enclosures can all be obtained from convergent series with one-sided remainders; their precision is deliberately loose. The resulting comparison is purely rational except for \(\log q\):

\[
\frac{F_q-k_sC_{T,q}}{q^2}
\geq(a-0.207b)\log q+c-0.207d.
\]

The coefficient \(a-0.207b>0.2160822\) is positive. Since \(\log512>6.238\), exact rational arithmetic yields

\[
(a-0.207b)\frac{6238}{1000}+c-0.207d
>0.0654063>0.0654.
\]

This proves the stated result simultaneously for every \(q\geq512\). The cutoff is conservative. Optimizing (4), keeping the endpoint contributions separately, or using the adjacent products instead of Young's inequality can lower it, but those improvements are not required for the theorem proved here.

## Refined finite envelope

A further estimate keeps an explicit part of the Fourier fluctuation subtraction. This closes the remaining finite interval using only elementary scalar expressions, without evaluating the Appell stress integrals.

Write \(\varphi(v)=v/\sinh v\), and set

\[
\mathcal L_b(p)=\frac{\sqrt{3\pi}}{2\sqrt p}
\left(\frac23-\frac{2}{5p}\right),
\qquad
\mathcal L_a(p)=\frac{\sqrt{3\pi}}{2\sqrt p}
\left(\frac43-\frac{3}{5p}\right),
\qquad p\geq1.
\tag{8}
\]

The sum-of-squares representation in [the Fourier variance theorem](polya-fourier-variance.md) gives \(\mathcal S_{r,p}(v)\geq r\varphi(v)^{2p}\). The product formula for \(\sinh\) and \(\log(1+x)\leq x\) give

\[
\varphi(v)\geq e^{-v^2/6}.
\]

The positive Fourier kernels have the global lower bounds

\[
\frac{\widehat b(v/\pi)}{\pi^2}\geq\frac23-\frac4{15}v^2,
\qquad
\frac{\widehat a(v/\pi)}{\pi^2}\geq\frac43-\frac25v^2.
\]

These follow from \(\cos x\geq1-x^2/2\) and the exact second moments stated in [the stress asymptotic](polya-stress-asymptotic.md). Since the kernels are nonnegative, each can first be bounded below by the positive part of its quadratic bound. Multiplying by \(\varphi^{2p}\geq e^{-pv^2/3}\), then dropping the positive-part operation only in the final Gaussian integral, proves

\[
\frac1{\pi^2}\int_0^\infty
\widehat b(v/\pi)\varphi(v)^{2p}dv\geq\mathcal L_b(p),
\]

\[
\frac1{\pi^2}\int_0^\infty
\widehat a(v/\pi)\varphi(v)^{2p}dv\geq\mathcal L_a(p).
\tag{9}
\]

Both right sides are positive for all positive integer \(p\).

For each node of rank \(r\), put \(p=q-r\) and choose any upper bound \(U_r\geq\|\rho_{r,p}\|_2^2\) from (4). The same-node contribution is bounded above by

\[
\mathcal R_r=
\min\left\{r(r-1),\frac{2\pi^2}{3}U_r-r\mathcal L_b(p)\right\}.
\tag{10}
\]

For an adjacent pair of ranks \(r,r+1\), the separate variances and Cauchy–Schwarz give

\[
|\operatorname{Cov}(L_r,L_{r+1})|
\leq\sqrt{r(r+1)}
\sqrt{(1-\varphi^{2p})(1-\varphi^{2(p-1)})}.
\]

The arithmetic-geometric mean inequality bounds the final square root by \(1-(\varphi^{2p}+\varphi^{2(p-1)})/2\). Integrating and using (9), the adjacent contribution is therefore bounded by

\[
\mathcal E_r=\min\left\{
\frac{\pi^2}{4}r(r+1),
\frac{4\pi^2}{3}\sqrt{U_rU_{r+1}}
+\sqrt{r(r+1)}
\left[\frac{\pi^2}{4}
-\frac{\mathcal L_a(p)+\mathcal L_a(p-1)}2\right]
\right\}.
\tag{11}
\]

Here \(p\geq2\), so (8) covers both arguments. Finally, the top fundamental contribution admits the bound

\[
\mathcal T_q=q\min\left\{
\frac{\pi^2}{4}(q-1),\|a\|_2\sqrt{U_{q-1}}\right\},
\qquad
\|a\|_2^2=\frac{16\pi^4}{45}-\frac{4\pi^2}{3}.
\tag{12}
\]

The last norm follows by expanding \((\pi^2+t^2)^2g_1(t)^2\) and differentiating
\(\int e^{i\omega t}g_1(t)^2dt=(1+\omega^2)\pi\omega/[6\sinh(\pi\omega)]\) at zero. The complete refined envelope is

\[
\boxed{
H_q\leq\frac{q(q-1)}2
+\sum_{r=1}^{q-1}\mathcal R_r
+\sum_{r=1}^{q-2}\mathcal E_r+\mathcal T_q.}
\tag{13}
\]

Every inequality in (13) is analytic. Numerical optimization of the one-dimensional parameter in (4) illustrates its strength at representative ranks:

| \(q\) | \(F_q/(\alpha H_q^{\mathrm{bound}})\), optimized contour | Same ratio with \(s=e^{-2/q}\) |
| --- | --- | --- |
| 5 | 1.05112 | 1.04493 |
| 10 | 1.02977 | 1.00528 |
| 20 | 1.07433 | 1.03906 |
| 50 | 1.13856 | 1.09715 |
| 100 | 1.18221 | 1.14092 |

Here \(\alpha=3k_s/\pi^4\); the finite maximum \(M_r\) in (4) may safely be replaced by \(r\) when \(hr\leq1\) and by \(e^{hr-1}/h\) otherwise, with \(h=-\log s\). The displayed evaluations use floating-point arithmetic and illustrate the bound; the outward-interval calculation below supplies the certificate.

## Finite certificate

The [certificate program](polya-finite-certificate.py) evaluates (13) at every integer \(5\leq q\leq511\), using \(50\)-decimal-digit `mpmath.iv` arithmetic. At each node it uses the five explicitly prescribed contour choices

\[
hq\in\left\{1,\frac32,2,\frac52,3\right\},\qquad s=e^{-h},
\]

and selects the least outward upper endpoint of the five valid density bounds. It does not rely on a floating-point optimizer. The condition \(hr\leq1\) is tested as an exact integer inequality. For \(hr>1\), the combined factor in (4) is bounded directly by \(e^{hq-1}/h\).

Every minimum in (10)–(12) is implemented by selecting an outward upper endpoint. The Fourier subtractions use outward lower endpoints of (8). All subsequent response contributions are added with interval arithmetic, and their upper endpoint is multiplied by the rational upper bound \(\alpha<207/1000\). The program separately verifies this last inequality using the positive partial sum \(\sum_{k=1}^{32}k^{-3}<\zeta(3)\), the interval value of \(\pi\), and the interval logarithm of two. Finally it subtracts the response upper bound from the sphere-energy interval and requires a strictly positive lower endpoint at every rank; an uncertified rank raises an error.

The [saved result](polya-finite-certificate.json) certifies all \(507\) ranks. Its smallest bounds are:

| Quantity | Rank attaining the weakest certificate | Certified lower bound |
| --- | --- | --- |
| \(F_q-k_sC_{T,q}\) | 6 | 0.662727809555 |
| \((F_q-k_sC_{T,q})/q^2\) | 7 | 0.015298683875 |
| \((F_q-k_sC_{T,q})/F_q\) | 7 | 0.013476563920 |

The printed bounds are rounded downward using integer arithmetic on the exact dyadic interval endpoint, rather than ordinary decimal rounding. The full finite certificate is reproduced from the repository root by

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/polya-finite-certificate.py
```

Combining these finite bounds with the earlier exact endpoints, the elementary four-flavor bound, and the analytic \(q\geq512\) estimate proves the all-rank result stated at the start. No rank interval is left uncovered.
