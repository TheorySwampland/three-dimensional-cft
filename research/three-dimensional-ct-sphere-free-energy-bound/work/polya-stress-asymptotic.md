# Exact leading stress asymptotic of the balanced tail

## Result

For the standard massless, zero-FI \(T[SU(q)]\) family, the positive localization framework and the [proved Pólya remainder estimate](polya-density-remainder.md) give the matching asymptotic

\[
\boxed{H_q:=\frac{\pi^4}{3}C_T(T[SU(q)])
=q^2\log q+O(q^2).}
\]

Together with the full sphere value,

\[
F_q=\frac{q(q-1)}2\log(2\pi)+\sum_{j=1}^{q-1}\log(j!)
=\frac12q^2\log q+O(q^2),
\]

this proves an actual limit:

\[
\boxed{\lim_{q\to\infty}\frac{F_q}{C_T(T[SU(q)])}
=\frac{\pi^4}{6}.}
\]

Equivalently, the target slack satisfies

\[
\boxed{\lim_{q\to\infty}
\frac{F_q-k_sC_{T,q}}{q^2\log q}
=\frac12-\frac{3k_s}{\pi^4}>0.}
\]

Every sufficiently large rank therefore obeys the target. This result does not certify every finite rank or resolve the universal proposition. The derivation has not undergone separate independent review; no novelty claim is made. An explicit finite error bound is given below, so the error term does not assume a large-rank expansion of the CFT.

## Mean and remainder

Use dimensionless frequency \(v=\pi\omega\), and index the gauge levels by \(p=q-r\), \(1\leq p<q\). Write

\[
A_p(v)=\int_{\mathbb R}e^{ivt/\pi}\rho_{q-p,p}(t)dt,
\qquad M_p(v)=q e^{-pv},
\qquad R_p=A_p-M_p.
\]

The intensity is real and even, so \(A_p\) is real. The [Cauchy remainder theorem](polya-density-remainder.md) gives, with the same universal \(C=1000\),

\[
\|R_p\|_{L^2(0,\infty;dv)}\leq E_p,
\qquad
E_p=C\sqrt q\left(1+\frac{L_q}{\sqrt p}\right),
\qquad L_q=\log(e q).
\]

Also

\[
m_p:=\|M_p\|_2=\frac{q}{\sqrt{2p}}.
\]

The Fourier kernels in [the exact stress formula](tail-stress-kernel.md) are those of

\[
a(t)=\frac{\pi^2+t^2}{4\cosh^2(t/2)},
\qquad
b(t)=\frac{t^2}{4\sinh^2(t/2)}.
\]

They are nonnegative, have nonnegative Fourier transforms, and satisfy

\[
0\leq\widehat a(\omega)\leq\widehat a(0)=\frac{4\pi^2}{3},
\qquad
0\leq\widehat b(\omega)\leq\widehat b(0)=\frac{2\pi^2}{3},
\]

\[
a(0)=\frac{\pi^2}{4},\qquad b(0)=1.
\]

The upper Fourier bounds follow directly from \(a,b\geq0\) and their integrals. Nonnegativity of the Fourier transforms was established in the exact tail formula.

## Fluctuation contribution

At level \(p\), the ordered same-node pair characteristic function is

\[
B_p(v)=A_p(v)^2-S_p(v),
\qquad 0\leq S_p(v)\leq q-p.
\]

The two inequalities are the sum-of-squares identity and nonnegativity of the Fourier variance, respectively, from [the variance theorem](polya-fourier-variance.md). The integrated subtraction is therefore bounded by

\[
0\leq\frac1{\pi^2}\int_0^\infty
\widehat b(v/\pi)S_p(v)dv\leq(q-p)b(0)=q-p.
\]

Thus its sum and the explicit rank term in \(H_q\) combine into a quantity between zero and \(q(q-1)/2\).

For adjacent levels \(p,p+1\), let \(V_p(v)\) denote the covariance correction to the product of means. The separate variance bounds and Cauchy–Schwarz give

\[
|V_p(v)|\leq\sqrt{(q-p)(q-p-1)}.
\]

After integration against \(\widehat a\), the total absolute covariance correction is at most

\[
\frac{\pi^2}{4}\sum_{r=1}^{q-2}\sqrt{r(r+1)}.
\]

Finally, the top fundamental term is nonnegative and at most \(\pi^2q(q-1)/4\), by \(a(t)\leq\pi^2/4\). Hence all contributions other than the products of one-point means differ from zero by at most

\[
\boxed{P_q=
q(q-1)\left(\frac12+\frac{\pi^2}{4}\right)
+\frac{\pi^2}{4}\sum_{r=1}^{q-2}\sqrt{r(r+1)}.}
\]

This is an absolute bound, so it controls the lower as well as the upper stress estimate. In particular \(P_q=O(q^2)\).

## Replacement of the mean products

For each same-node mean product,

\[
\int_0^\infty|A_p^2-M_p^2|dv
\leq2m_pE_p+E_p^2.
\]

For adjacent means,

\[
\int_0^\infty|A_pA_{p+1}-M_pM_{p+1}|dv
\leq m_pE_{p+1}+m_{p+1}E_p+E_pE_{p+1}.
\]

Both \(m_p\) and \(E_p\) decrease with \(p\). Consequently

\[
m_pE_{p+1}+m_{p+1}E_p
\leq m_pE_p+m_{p+1}E_{p+1},
\]

and \(E_pE_{p+1}\leq(E_p^2+E_{p+1}^2)/2\). On summing adjacent pairs, the replacement error is at most

\[
Q_q:=\sum_{p=1}^{q-1}(2m_pE_p+E_p^2).
\]

The same-node sum has the same bound. Multiplying by the respective Fourier maxima and the factor \(\pi^{-2}\) in the stress integral gives the combined error

\[
\frac23Q_q+\frac43Q_q=2Q_q.
\]

For an explicit finite expression, set

\[
\mathsf H_n=\sum_{p=1}^n\frac1p,
\qquad
\mathsf S_n=\sum_{p=1}^n\frac1{\sqrt p}.
\]

Then

\[
\boxed{Q_q=
\sqrt2 Cq^{3/2}
\left(\mathsf S_{q-1}+L_q\mathsf H_{q-1}\right)
+C^2q\left[(q-1)+2L_q\mathsf S_{q-1}
+L_q^2\mathsf H_{q-1}\right].}
\]

Using \(\mathsf S_n\leq2\sqrt{n+1}\), \(\mathsf H_n\leq1+\log(n+1)\), and boundedness of \(\log^k(e q)/q^\epsilon\) on \(q\geq2\), one obtains \(Q_q=O(q^2)\) with an absolute constant.

## Freezing the Fourier kernels

The second moments needed here are exact:

\[
\int_{\mathbb R}t^2a(t)dt=\frac{4\pi^4}{5},
\qquad
\int_{\mathbb R}t^2b(t)dt=\frac{8\pi^4}{15}.
\]

For \(a\), use the logistic moments \(\int t^2g_1(t)dt=\pi^2/3\), \(\int t^4g_1(t)dt=7\pi^4/15\), and \(a=(\pi^2+t^2)g_1\). They also follow by differentiating \(\widehat g_1(\omega)=\pi\omega/\sinh\pi\omega\) at zero. For \(b\), expand \((4\sinh^2(t/2))^{-1}=\sum_{n\geq1}n e^{-n|t|}\); the second moment is \(48\zeta(4)=8\pi^4/15\).

Since \(0\leq1-\cos x\leq x^2/2\), these imply

\[
0\leq\widehat a(0)-\widehat a(v/\pi)
\leq\frac{2\pi^2}{5}v^2,
\]

\[
0\leq\widehat b(0)-\widehat b(v/\pi)
\leq\frac{4\pi^2}{15}v^2.
\]

After replacing all means by \(M_p\), freezing the kernels at zero therefore changes the answer by at most

\[
\boxed{K_q=q^2\left[
\frac1{15}\sum_{p=1}^{q-1}\frac1{p^3}
+\frac45\sum_{p=1}^{q-2}\frac1{(2p+1)^3}
\right]=O(q^2).}
\]

This uses \(\int_0^\infty v^2e^{-\lambda v}dv=2/\lambda^3\). In fact the freezing error has a fixed sign, but the absolute estimate is sufficient.

## Explicit matching estimate

The resulting reference expression is

\[
\Lambda_q=q^2\left[
\frac13\mathsf H_{q-1}
+\frac43\sum_{p=1}^{q-2}\frac1{2p+1}
\right].
\]

The first term comes from the root means \(M_p^2=q^2e^{-2pv}\), and the second from adjacent means \(M_pM_{p+1}=q^2e^{-(2p+1)v}\). Combining the preceding bounds proves, for every \(q\geq2\),

\[
\boxed{|H_q-\Lambda_q|\leq P_q+2Q_q+K_q.}
\]

All quantities on the right are explicit finite sums, with \(C=1000\). Empty sums at \(q=2\) are zero. This inequality is the finite statement behind both sides of the asymptotic result; its large constant is not used to launch a finite-rank scan.

For the leading coefficient,

\[
\mathsf H_{q-1}=\log q+O(1),
\qquad
\sum_{p=1}^{q-2}\frac1{2p+1}=\frac12\log q+O(1),
\]

so

\[
\Lambda_q=q^2\log q+O(q^2).
\]

Together with the explicit error estimate, this proves \(H_q=q^2\log q+O(q^2)\). The exact sphere formula gives \(F_q=\tfrac12q^2\log q+O(q^2)\), for example by writing \(\sum_{j<q}\log(j!)=\sum_{k<q}(q-k)\log k\) and applying elementary integral estimates. Dividing the two asymptotics gives the ratio limit stated at the beginning.

The positive slack coefficient requires no numerical premise: \(k_s<7\) and \(\pi>3\) already imply \(\tfrac12-3k_s/\pi^4>0\).
