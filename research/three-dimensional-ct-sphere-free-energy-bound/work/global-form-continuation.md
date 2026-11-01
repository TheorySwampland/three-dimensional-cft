# Diagonal S-fold continuation

Status: 2026-11-01. This continuation derives an elementary axial Hessian integral and proves the target bound for every diagonal \(T[SU(2)]\) S-fold quotient with \(|k|\geq3\), using the physical SCFT identification and localization framework specified below. The new uniform estimate handles \(|k|\geq5\); the two lower levels were covered in [the previous note](computable-family.md). Numerical values illustrate the theorem but are not its proof. The derivation awaits separate independent review, and no claim of literature novelty is made.

## Theory and observable

Take the rank-zero \(\mathcal N=4\) theory

\[
\mathcal S_k=T[SU(2)]/SU(2)^{\mathrm{diag}}_k,
\qquad |k|>2.
\]

The primary localization input is [Gang–Kim–Lee–Shim–Yamazaki, arXiv:2103.09283v3, §3.4–3.5](https://arxiv.org/html/2103.09283v3), especially the formulas numbered (116), (118), (129)–(130), and (139) in the HTML rendering. It supplies the axial deformation of the \(T[SU(2)]\) kernel, the full gauge measure, the one-form anomaly, and the exact physical round-sphere value. The discussion below uses \(k>2\); parity gives negative levels.

For the quoted \(\text{``PSU(2)''}\) quotient \(\widehat{\mathcal S}_k\), the complete normalization is

\[
F(\widehat{\mathcal S}_k)
=-\log\left[\frac1{\sqrt{8(k-2)}}-\frac1{\sqrt{8(k+2)}}\right]-s_k,
\qquad
s_k=\begin{cases}\log2,&k\text{ even},\\\tfrac12\log2,&k\text{ odd}.\end{cases}
\]

For odd \(k\), the definition includes the anomaly-canceling \(U(1)_2\) topological factor before diagonal gauging. This is why the subtraction is only \(\tfrac12\log2\). The axial and metric Hessians are unchanged by either constant factor. The source's rank-zero superconformal index has vacuum coefficient one for \(|k|>2\), including these quotients; this distinguishes the interacting branch from the exceptional levels with free sectors or gapped limits. Their infrared SCFT identification is the physical input of this calculation, rather than a constructive mathematical existence proof.

## Hessian reduction

Use dimensionless real scalar coordinates \(x,y,z\) and \(\omega=4\pi y\). At the physical axial charge \(\nu=0\), the \(T[SU(2)]\) kernel, up to a constant phase, is

\[
K(x,\omega)=\int_{\mathbb R}dz\,
\frac{e^{i\omega z}}{4\cosh\pi(z+x)\cosh\pi(z-x)}
=\frac{\sin(\omega x)}{2\sinh(2\pi x)\sinh(\omega/2)}.
\]

The axial deformation can be represented with the chiral determinant \(\ell\), where \(\ell'(v)=-\pi v\cot\pi v\): the four charged chirals have trial R charge \((1-\nu)/2\), and the neutral chiral has charge \(1+\nu\). Reversing the sign of \(\nu\) changes no second derivative. Define \(u=z+x\), \(v=z-x\), and

\[
f(z,x)=\frac1{4\cosh\pi u\cosh\pi v}.
\]

The first and second logarithmic derivatives of the chiral integrand at zero mixing are

\[
L_1=1-\pi u\tanh\pi u-\pi v\tanh\pi v,
\qquad
L_2=\frac{\pi^2}{4}\big[\operatorname{sech}^2\pi u+\operatorname{sech}^2\pi v\big].
\]

The constant in \(L_1\) comes from the neutral chiral. Its omission would give the wrong response. The second derivative of the integrand is \(N=(L_1^2+L_2)f\). Using \(\partial_u^2f=\pi^2(1-2\operatorname{sech}^2\pi u)f\), and similarly for \(v\), gives the elementary differential identity

\[
N=\left[
\left(\frac{3z^2-x^2}{4}-\frac1{16}\right)\partial_z^2
+\left(\frac{3x^2-z^2}{4}-\frac1{16}\right)\partial_x^2
+zx\partial_z\partial_x+2z\partial_z+2x\partial_x
+1+\pi^2\left(z^2+x^2+\frac14\right)
\right]f.
\]

Fourier transformation in \(z\), with the derivatives integrated by parts, therefore yields

\[
\begin{aligned}
\mathscr H K={}&\left[\frac12+\pi^2x^2+\frac{\pi^2}{4}
+\omega^2\left(\frac{x^2}{4}+\frac1{16}\right)\right]K
+\omega K_\omega+xK_x\\
&+\left(\frac{3\omega^2}{4}-\pi^2\right)K_{\omega\omega}
+\left(\frac{3x^2}{4}-\frac1{16}\right)K_{xx}
+\frac14K_{xx\omega\omega}-x\omega K_{x\omega}.
\end{aligned}
\]

Set \(y=x\), hence \(\omega=4\pi x\), and multiply by the \(SU(2)\) vector measure \(2\sinh^2(2\pi x)\). Direct differentiation simplifies this entire expression to

\[
\boxed{
A(x)=\frac{\pi^2\sin(4\pi x^2)}{\sinh^4(2\pi x)}
+\pi\left[\coth^2(2\pi x)
-4\pi x\coth(2\pi x)\operatorname{csch}^2(2\pi x)\right]\cos(4\pi x^2).
}
\]

The apparent pole at \(x=0\) is removable. In contrast, the undeformed integrand simplifies to \(\sin(4\pi x^2)\). Mirror symmetry exchanges \(x,y\) and flips \(\nu\), so the diagonal partition function has vanishing first axial derivative in this convention. Mixing-dependent local phases do not affect the real logarithmic Hessian.

Define the Fresnel-continuation integrals

\[
I_k=\int_{\mathbb R}dx\,e^{-2\pi ikx^2}\sin(4\pi x^2),
\qquad
J_k=\int_{\mathbb R}dx\,e^{-2\pi ikx^2}A(x).
\]

The same \(\mathcal N=4\) axial-to-stress Ward identity used in the previous batch now gives the target normalization

\[
\boxed{C_{T,k}=\frac3{\pi^4}\operatorname{Re}\frac{J_k}{I_k}.}
\]

The Gaussian denominator is exact:

\[
I_k=\frac{e^{-i\pi/4}}{2i\sqrt2}
\left[\frac1{\sqrt{k-2}}-\frac1{\sqrt{k+2}}\right].
\]

Rotating \(x=e^{-i\pi/4}t\) crosses no poles. The Gaussian becomes \(e^{-2\pi kt^2}\), while the trigonometric terms grow at most as \(e^{4\pi t^2}\), so the transformed integral converges absolutely for every \(k>2\). This produces a one-dimensional calculation with elementary functions, avoiding numerical differentiation of quantum dilogarithms.

## Uniform bound

Set \(w=e^{-i\pi/4}\) and

\[
B(t)=\frac{\operatorname{Re}[iA(wt)]}{\sinh(4\pi t^2)}.
\]

The exact integral ratio is a positive-weight average:

\[
C_{T,k}=\frac3{\pi^4}
\frac{\int_0^\infty dt\,e^{-2\pi kt^2}\sinh(4\pi t^2)B(t)}
{\int_0^\infty dt\,e^{-2\pi kt^2}\sinh(4\pi t^2)}.
\]

We prove \(B(t)<7\) for all \(t\geq0\), yielding

\[
\boxed{C_{T,k}<\frac{21}{\pi^4},\qquad k>2.}
\]

Write \(a=\sqrt2\pi t\), \(q=a(1-i)\), \(u=2a^2/\pi\), and \(c=\operatorname{csch}^2q\). Direct substitution in \(A\) gives

\[
B=\pi^2\operatorname{Re}(c^2)
-\pi\frac{d}{da}\big[a\operatorname{Im}c\big]\coth u.
\]

For \(0<a\leq3/2\), set \(c=i/(2a^2)+r\) and \(\delta=\operatorname{Im}r\). Expanding the preceding identity separates its cancellation at zero:

\[
B=\frac{\pi^2}{4a^4}(u\coth u-1)
+\pi^2\left[-\frac{\delta}{a^2}+\operatorname{Re}(r^2)\right]
-\pi(\delta+a\delta')\coth u.
\]

The convergent partial-fraction series for \(\operatorname{csch}^2q\) implies

\[
-\frac13\leq\operatorname{Re}r\leq0,
\qquad -\frac{2a^2}{15}\leq\delta\leq0,
\qquad \delta+a\delta'\geq-\frac{2a^2}{5}.
\]

For completeness, put \(\xi=4a^4/\pi^4<1/4\). The relevant series are

\[
\begin{aligned}
\operatorname{Re}r&=-\frac13+\frac2{\pi^2}
\sum_{j\geq1}(-1)^{j+1}(4j+1)\zeta(4j+2)\xi^j,\\
\delta&=-\frac{4a^2}{\pi^4}
\sum_{j\geq0}(-1)^j(4j+3)\zeta(4j+4)\xi^j,\\
\delta+a\delta'&=-\frac{4a^2}{\pi^4}
\sum_{j\geq0}(-1)^j(4j+3)^2\zeta(4j+4)\xi^j.
\end{aligned}
\]

In the first series the ratio of consecutive magnitudes is below \(9/20\); hence \(0\leq\operatorname{Re}r+1/3\leq8a^4/189\leq3/14\). In the second it is below \(7/12\), giving the stated interval for \(\delta\). In the third, only the alternating tail starting at \(j=1\) is required: its ratios are below \(121/196\), and it starts with a negative term inside the sum, so the sum is at most \(9\zeta(4)\). No claim that its first ratio is below one is needed.

Finally \(\coth u\leq u^{-1}+u/3\), which follows immediately from its positive partial-fraction expansion. Also \(\operatorname{Re}(r^2)\leq(\operatorname{Re}r)^2\leq1/9\). Thus

\[
B\leq\frac13+\frac{4\pi^2}{9}+\frac{4a^4}{15}
\leq\frac13+\frac{4\pi^2}{9}+\frac{27}{20}<7.
\]

For \(a\geq3/2\), use \(|c|\leq\operatorname{csch}^2a\), \(|\coth q|\leq\coth a\), and \(|dc/da|\leq2\sqrt2\operatorname{csch}^2a\coth a\). They give the envelope

\[
B\leq R(a):=\pi^2\operatorname{csch}^4a
+\pi\operatorname{csch}^2a(1+2\sqrt2a\coth a)\coth u.
\]

Every summand decreases on this interval. In particular

\[
\frac{d}{da}\log[a\operatorname{csch}^2a\coth a]
=\frac1a-2\coth a-\frac{\operatorname{csch}^2a}{\coth a}<\frac1a-2<0.
\]

At \(a=3/2\), elementary exponential or Taylor bounds give \(\sinh a>2\), \(\coth a<9/8\), \(\sqrt2<3/2\), and \(\coth u<5/4\). With \(\pi<22/7\), this yields the explicit rational enclosure

\[
R(a)\leq R(3/2)
<\frac{121}{196}+\frac{5335}{896}
=\frac{41217}{6272}<7.
\]

The limiting value \(B(0)=1/3+4\pi^2/9\) obeys the same bound by continuity. This completes the uniform estimate.

## All-level consequence

For fixed parity, the quotient sphere amplitude decreases with \(k\). At the first even level in the new range,

\[
|Z(\widehat{\mathcal S}_6)|=\frac{\sqrt2-1}{4}<\frac18.
\]

At the first odd level,

\[
|Z(\widehat{\mathcal S}_5)|
=\frac12\left(\frac1{\sqrt3}-\frac1{\sqrt7}\right)
<\frac12\left(\frac35-\frac38\right)=\frac9{80}<\frac18.
\]

Therefore every \(k\geq5\) has \(F(\widehat{\mathcal S}_k)>\log8>2\). On the other hand, using \(k_s<7\) and \(\pi>3\),

\[
k_sC_{T,k}<\frac{147}{\pi^4}<\frac{147}{81}<2.
\]

The desired gap is strictly positive for every \(k\geq5\). The exact minimal-theory product at \(k=3\) and the \(\mathcal N=5\) duality at \(k=4\), already established in [the previous batch](computable-family.md), cover the remaining levels. Since \(F(\mathcal S_k)=F(\widehat{\mathcal S}_k)+s_k\) and their stress coefficients agree, the unquotiented family also satisfies the target. Parity extends the result to all \(|k|\geq3\).

## Numerical result

The companion [s-fold.py](s-fold.py) implements the rotated integral and a Taylor expansion near the removable singularity. Run it with

```sh
uv run research/three-dimensional-ct-sphere-free-energy-bound/work/s-fold.py
```

The values below use the full quotient free energy. Levels three and four reproduce the existing duality values and fix a single normalization check; levels five and higher extend that earlier calculation.

| \(k\) | \(F(\widehat{\mathcal S}_k)\) | \(C_{T,k}\) | \(F-k_sC_T\) |
| --- | ---: | ---: | ---: |
| 5 | 2.30566083735 | 0.116242537064 | 1.52482048649 |
| 6 | 2.26766794814 | 0.124474742481 | 1.43152909530 |
| 7 | 2.86575489500 | 0.129685459508 | 1.99461389739 |
| 8 | 2.73231722528 | 0.133181200582 | 1.83769415513 |
| 10 | 3.08181634023 | 0.137420764665 | 2.15871468738 |
| 20 | 4.14074493841 | 0.143321545442 | 3.17800574969 |
| 100 | 6.56093164119 | 0.145278550505 | 5.58504658902 |

These values illustrate the preceding all-level proof. No certified quadrature remainder is claimed; the script prints extra digits to make continuation reproducible, without treating those digits as rigorous error bars. The sign for the full family follows from the uniform analytic estimate, not from this table.

## Controlled asymptotic

The insertion has the local expansion

\[
\begin{aligned}
A(x)={}&\left(\frac{4\pi}{3}+\frac{16\pi^3}{9}\right)x^2
-\left(\frac{256\pi^5}{135}+\frac{32\pi^3}{9}\right)x^4\\
&+\left(-\frac{1216\pi^5}{135}-\frac{32\pi^3}{15}
+\frac{22528\pi^7}{14175}\right)x^6+O(x^8).
\end{aligned}
\]

Gaussian moments on the rotated contour, together with the exact denominator, give

\[
C_{T,k}=\frac4{3\pi^2}+\frac1{\pi^4}
+\frac1{k^2}\left[-\frac{352}{315}-\frac1{\pi^4}+\frac3{\pi^2}\right]
+O(k^{-4}).
\]

Only even inverse powers contribute to the real part. This is an ordinary large-level expansion around an analytic integrand at the Gaussian saddle; the pole-free rotated contour and its exponential suppression justify the asymptotic expansion by splitting off a fixed neighborhood of zero. In particular \(C_T\) has a finite limit, whereas

\[
F(\widehat{\mathcal S}_k)
=\frac32\log k+\frac12\log2-s_k-\frac5{2k^2}+O(k^{-4}).
\]

Therefore \(F-k_sC_T\to+\infty\). The asymptotic explains why the actual margin grows far beyond the coarse uniform bound; the preceding argument separately covers every finite integer level in the interacting branch.

## General constraint from ungauging

The finite one-form shift does not by itself yield an additional gapless inequality: \(F(\mathcal T)\geq\log|A|\) is exactly \(F(\mathcal T/A)\geq0\), and \(F(\mathcal T)-k_sC_T\geq\log|A|\) is exactly the original target for the quotient.

Nor does ungauging imply \(\mathcal T=(\mathcal T/A)\otimes D(A)\). As an explicit obstruction, take \(\mathcal T\) to be the free scalar with its ordinary sign symmetry gauged and \(A\) its quantum one-form \(\mathbb Z_2\). Ungauging returns the free scalar. The gauged theory lacks the dimension-\(1/2\) odd scalar local operator, while a tensor product of the free scalar with a unique-vacuum TQFT retains it. Matching sphere factors cannot establish a factorization of full theories.

A restricted affirmative statement does follow when an actual suitable RG flow exists. If \(\mathcal T\) flows to a unitary TQFT \(\mathcal Q\), preserving a faithful anomaly-free \(A\), and \(\mathcal Q/A\) has a unique sphere vacuum, then

\[
F(\mathcal T)\geq F(\mathcal Q)
=F(\mathcal Q/A)+\log|A|\geq\log|A|.
\]

This combines the F theorem with the established topological sewing lemma. It does not control \(C_T\), and no universal symmetry-preserving gapped flow is assumed.
